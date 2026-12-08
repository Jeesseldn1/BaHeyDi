import sys, json, time, itertools
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R, Wc = 21, 50
cells=[(rows[r][c], cols[r][c], c%2==0, r, c) for r in range(R) for c in range(Wc)]
stats={"windows":0,"cksum":0,"csvalid":0}
HITS=[]; CS=[]; notes={}
def b58map(ch, lower):
    c=ch
    if c=='0': return 'o'
    if c=='I': return 'i'
    if c.isdigit(): return c
    if lower:
        lc=c.lower(); return 'L' if lc=='l' else lc
    return c
def tw(w,tag):
    if not w or w[0] not in 'KL5': return
    stats["windows"]+=1
    pl=C.b58check_valid(w)
    if pl is None: return
    stats["cksum"]+=1
    if pl[0]==0x80:
        stats["csvalid"]+=1; CS.append((w,tag))
        if C.wif_candidate_matches(w): HITS.append((w,tag))
def scan(s,tag,skips=(1,2,3,5,7)):
    for n in skips:
        sub=s[::n] if n>1 else s
        for st in range(0,len(sub)-51):
            tw(sub[st:st+52],tag); tw(sub[st:st+51],tag)

# ---- #2 Mirror-glyph substitution (b<->d, p<->q) on lowercased streams ----
t0=time.time(); c0=stats["windows"]
MIR=str.maketrans({'b':'d','d':'b','p':'q','q':'p'})
base_lower="".join(b58map(ch,True) for ch,_,_,_,_ in cells)
base_lower_col="".join(b58map(cells[r*Wc+c][0],True) for c in range(Wc) for r in range(R))
for name,s in (("row",base_lower),("col",base_lower_col)):
    for mir in (False,True):
        ss=s.translate(MIR) if mir else s
        scan(ss,"mir:%s:%d"%(name,mir))
        scan(ss[::-1],"mirR:%s:%d"%(name,mir))
notes["mirror_glyph"]={"windows":stats["windows"]-c0,"csvalid":stats["csvalid"],"t":round(time.time()-t0,1)}

# ---- #3 Hue-sorted / colour-priority order ----
c0=stats["windows"]
HUE={'pink':0,'red':0,'purple':1,'blue':2,'grey':3,'white':4}  # a rainbow-ish priority
for lower in (False,True):
    for rev in (False,True):
        hue_order=sorted(range(len(cells)), key=lambda i:(HUE.get(cells[i][1],9), i), reverse=rev)
        s="".join(b58map(cells[i][0],lower) for i in hue_order)
        scan(s,"hue:low%d:rev%d"%(lower,rev))
# inverse drop-pink in hue order
for lower in (False,True):
    s="".join(b58map(c[0],lower) for c in sorted(cells,key=lambda x:HUE.get(x[1],9)) if c[1]!='pink')
    scan(s,"huedrop:low%d"%lower)
notes["hue_sort"]={"windows":stats["windows"]-c0,"csvalid":stats["csvalid"]}

# ---- #4 Digit-as-index into tableau (per-row column picker) ----
c0=stats["windows"]
# per row: letters list (25), digits list (25). Use digit[k] to pick a letter index in row.
for lower in (False,True):
    for mode in ('cum','dir'):
        out=[]
        for r in range(R):
            letters=[rows[r][2*k] for k in range(25)]
            digs=[int(rows[r][2*k+1]) for k in range(25)]
            idx=0
            for k in range(25):
                if mode=='dir': j=digs[k]%25
                else: idx=(idx+digs[k]+1)%25; j=idx
                out.append(b58map(letters[j],lower))
        scan("".join(out),"didx:%s:low%d"%(mode,lower))
# baby/giant two-pass: baby=within row by digit, giant=row step
for lower in (False,True):
    for g in range(1,8):
        out=[]; r=0; seen=0
        while seen<1200:
            letters=[rows[r%R][2*k] for k in range(25)]
            digs=[int(rows[r%R][2*k+1]) for k in range(25)]
            j=digs[seen%25]%25
            out.append(b58map(letters[j],lower))
            r+=g; seen+=1
        scan("".join(out),"bg:g%d:low%d"%(g,lower))
notes["digit_index"]={"windows":stats["windows"]-c0,"csvalid":stats["csvalid"]}

# ---- #5 Column re-index by hue/permutation, read down columns ----
c0=stats["windows"]
perms={'rev':list(range(Wc))[::-1],'oddeven':[c for c in range(Wc) if c%2==0]+[c for c in range(Wc) if c%2==1],
       'evenodd':[c for c in range(Wc) if c%2==1]+[c for c in range(Wc) if c%2==0]}
for lower in (False,True):
    for pn,perm in perms.items():
        s="".join(b58map(rows[r][c],lower) for c in perm for r in range(R))
        scan(s,"colperm:%s:low%d"%(pn,lower))
notes["col_reindex"]={"windows":stats["windows"]-c0,"csvalid":stats["csvalid"]}

print("DONE windows=%d cksum=%d csvalid=%d"%(stats["windows"],stats["cksum"],stats["csvalid"]))
print("notes",json.dumps(notes))
print("CSVALID",CS[:8]); print("HITS",HITS)
json.dump({"phase":"hyp2-5","stats":stats,"notes":notes,"csvalid":[c[1] for c in CS[:50]],
           "hits":[h[1] for h in HITS]}, open("/workspace/gemfinder/clues/pass_mask3_summary.json","w"),indent=2)
