import sys, json, time
from collections import Counter, defaultdict
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
ORDER=meta["letter_order"]; N=C.N_ORDER
# pair grid 21x25
Dg=[[rows[r][2*c+1] for c in range(25)] for r in range(21)]   # digit at (r,c)
Lg=[[rows[r][2*c]   for c in range(25)] for r in range(21)]   # letter (O shown as 0)
digits=[Dg[r][c] for r in range(21) for c in range(25)]       # row-major i-order, 525
letters=[Lg[r][c] for r in range(21) for c in range(25)]
NP=525
# verify k=(c-r)%26
okgeom=all((Lg[r][c]=='0' and ORDER[(c-r)%26]=='O') or Lg[r][c]==ORDER[(c-r)%26] for r in range(21) for c in range(25))
stats={"ec":0,"cksum":0,"csvalid":0,"wifwin":0,"decwin":0}; HITS=[]; CS=[]
def b58map(ch,low=True):
    c=ch
    if c=='0':return 'o'
    if c=='I':return 'i'
    if c.isdigit():return c
    if not c.isalpha():return None
    if low:
        lc=c.lower();return 'L' if lc=='l' else lc
    return c if c not in 'IO' else ('i' if c=='I' else 'o')
def ecp(p,tag):
    if not(1<=int.from_bytes(p,'big')<N):return False
    stats["ec"]+=1
    if C.priv_matches(p):HITS.append(("priv",p.hex(),tag));return True
    return False
def chk_wif(w,tag):
    if not w or len(w)<51 or w[0] not in 'KL5':return False
    stats["wifwin"]+=1
    pl=C.b58check_valid(w)
    if pl is None:return False
    stats["cksum"]+=1
    if pl[0]==0x80:
        stats["csvalid"]+=1;CS.append((w,tag))
        if C.wif_candidate_matches(w):HITS.append(("wif",w,tag));return True
    return False
def wif_windows(s,tag,skips=(1,2,3,5,7,13)):
    for n in skips:
        sub=s[::n] if n>1 else s
        for st in range(0,len(sub)-51):
            chk_wif(sub[st:st+52],tag); chk_wif(sub[st:st+51],tag)
def dec_windows(s,tag):
    s="".join(ch for ch in s if ch.isdigit())
    for wl in (76,77,78):
        for st in range(0,len(s)-wl+1):
            v=int(s[st:st+wl])
            if 0<v<N and ecp(v.to_bytes(32,'big'),tag):return True

# ===== Task 1: repeated 5-digit motifs at offsets 25,26,52 =====
dstr="".join(digits)
def motif_repeats(off):
    hits=[]
    for i in range(0,NP-4-off):
        a=dstr[i:i+5]; b=dstr[i+off:i+off+5]
        if a==b: hits.append((i,i+off,a))
    return hits
motifs={}
for off in (25,26,52):
    h=motif_repeats(off)
    motifs[off]={"count":len(h),"examples":h[:30]}
# also all 5-grams appearing >=2 anywhere
c5=Counter(dstr[i:i+5] for i in range(NP-4))
rep5=[(g,n) for g,n in c5.items() if n>=2]
motifs["any_repeat_5gram"]={"distinct_repeated":len(rep5),"top":sorted(rep5,key=lambda x:-x[1])[:20]}
print("motifs @25=%d @26=%d @52=%d ; repeated5grams=%d"%(motifs[25]["count"],motifs[26]["count"],motifs[52]["count"],len(rep5)))
json.dump({"geom_ok":okgeom,"motifs":motifs},open("/workspace/gemfinder/clues/pass_geom_motifs.json","w"),indent=2)

# ===== Task 3: NEW streams =====
t0=time.time()
# diagonal-by-d: d=c-r from -20..24, cells sorted by r
def diag_order_cells():
    order=[]
    for d in range(-20,25):
        for r in range(21):
            c=d+r
            if 0<=c<25: order.append((r,c))
    return order
def diag_order_cells_rev():
    return list(reversed(diag_order_cells()))
diagcells=diag_order_cells()
# digit stream diagonal-by-d (NEW ordering vs per-letter concat)
diag_digits="".join(Dg[r][c] for r,c in diagcells)
dec_windows(diag_digits,"diag_d_digits")
dec_windows(diag_digits[::-1],"diag_d_digits_rev")
# mapped base58 streams: per cell emit L then D, and D then L
for name,cellorder in (("diag",diagcells),("diagrev",diag_order_cells_rev())):
    sLD="".join(x for rc in cellorder for x in (b58map(Lg[rc[0]][rc[1]]),b58map(Dg[rc[0]][rc[1]])) if x)
    sDL="".join(x for rc in cellorder for x in (b58map(Dg[rc[0]][rc[1]]),b58map(Lg[rc[0]][rc[1]])) if x)
    sL ="".join(y for y in (b58map(Lg[rc[0]][rc[1]]) for rc in cellorder) if y)
    wif_windows(sLD,"%s_LD"%name); wif_windows(sDL,"%s_DL"%name); wif_windows(sL,"%s_L"%name)
print("diagonal streams done wifwin=%d csvalid=%d ec=%d t=%.1f"%(stats["wifwin"],stats["csvalid"],stats["ec"],time.time()-t0))

# helix per letter (follow +26 from start k): = per-letter digits but ordered along helix (by r)
if not HITS:
    helix_digits=""
    for k in range(26):
        # cells with (c-r)%26==k, ordered by i
        cells=[(r,c) for r in range(21) for c in range(25) if (c-r)%26==k]
        cells.sort(key=lambda rc:25*rc[0]+rc[1])
        helix_digits+="".join(Dg[r][c] for r,c in cells)
    dec_windows(helix_digits,"helix_digits")
    dec_windows(helix_digits[::-1],"helix_digits_rev")

# horizontal 5-runs / vertical 5-runs as skip units (baby=within run, giant=next run)
if not HITS:
    # horizontal runs: each row's 25 digits as a run; read run by run (that's row-major=killed)
    # vertical runs: each column's 21 digits; column-major
    colmaj="".join(Dg[r][c] for c in range(25) for r in range(21))
    dec_windows(colmaj,"colmaj_digits")
    # 5-run units: take 5 consecutive, jump by giant
    for giant in (5,10,26,25,13):
        s=""
        for base in range(0,NP,giant):
            s+="".join(digits[base:base+5])
        dec_windows(s,"run5_g%d"%giant)
print("helix/run done ec=%d t=%.1f"%(stats["ec"],time.time()-t0))

# ===== Task 2: offset-25 dual anchors -> build candidates via geometric reads =====
if not HITS:
    anchors25=motifs[25]["examples"]
    for (i,j,mot) in anchors25:
        r0,c0=divmod(i,25)
        # build 52-char reads starting at anchor via horizontal/vertical/diagonal, mapped
        # horizontal from i
        def read_from(start_r,start_c,dr,dc,emit):
            out=[];r,c=start_r,start_c;steps=0
            while 0<=r<21 and 0<=c<25 and len(out)<60 and steps<120:
                ch=Lg[r][c] if emit=='L' else (Dg[r][c] if emit=='D' else None)
                if emit=='LD':
                    for cc in (Lg[r][c],Dg[r][c]):
                        m=b58map(cc)
                        if m:out.append(m)
                else:
                    m=b58map(ch)
                    if m:out.append(m)
                r+=dr;c+=dc;steps+=1
                if c>=25: c=0;r+=1
                if c<0: c=24;r-=1
            return "".join(out)
        for (dr,dc) in ((0,1),(1,0),(1,1)):
            for emit in ('LD','DL' if False else 'L','D'):
                w=read_from(r0,c0,dr,dc,emit)
                chk_wif(w[:52],"anch25:i%d:%s%s:%s"%(i,dr,dc,emit))
                chk_wif(w[:51],"anch25b:i%d"%i)
    print("anchor builds done wifwin=%d csvalid=%d"%(stats["wifwin"],stats["csvalid"]))

print("HITS",HITS); print("CSVALID",CS[:8])
json.dump({"phase":"geom","geom_ok":okgeom,"stats":stats,
           "motifs_25":motifs[25]["count"],"motifs_26":motifs[26]["count"],"motifs_52":motifs[52]["count"],
           "csvalid":[c for c in CS[:50]],"hits":[h[2] for h in HITS]},
          open("/workspace/gemfinder/clues/pass_geom_summary.json","w"),indent=2)
