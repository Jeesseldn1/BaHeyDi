import sys, json, time
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows,cols,meta=C.load_grid(); R,Wc=21,50
flat="".join(rows)
def mp(ch,z2o=True,lvw=True,lall=False):
    c=ch
    if z2o and c=='0': c='o'
    if lall and c.isalpha(): c=c.lower()
    if lvw and c in 'VW': c=c.lower()
    return c if c in C.B58SET else None
stats={"win":0,"cksum":0}; HITS=[]; CS=[]
def tw(w,tag):
    if not w or w[0] not in "KL5": return
    pl=C.b58check_valid(w)
    if pl is None: return
    stats["cksum"]+=1
    if pl[0]==0x80:
        CS.append((w,tag))
        if C.wif_candidate_matches(w): HITS.append((w,tag))
# letters stream and its digit (the pair digit) for stepping
letters=[flat[i] for i in range(0,len(flat),2)]   # 525 letters (incl O-as-0)
pdigits=[int(flat[i]) for i in range(1,len(flat),2)]  # 525 digits
flatlist=list(flat)
schemes=[(True,True,False),(True,False,True),(True,False,False)]
# walk over letters: step = pair digit (+base), collect mapped letter
for (z2o,lvw,lall) in schemes:
    for base in (0,1,2):
        for direction in (1,-1):
            for start in range(len(letters)):
                i=start; w=[]; steps=0
                while 0<=i<len(letters) and len(w)<52 and steps<600:
                    ch=mp(letters[i],z2o,lvw,lall)
                    if ch: w.append(ch)
                    step=pdigits[i]+base
                    if step==0: step=1
                    i+=direction*step; steps+=1
                if len(w)>=51:
                    stats["win"]+=1
                    tw("".join(w[:52]),"dstepL:b%d.d%d.s%d"%(base,direction,start))
                    tw("".join(w[:51]),"dstepL51:b%d.d%d.s%d"%(base,direction,start))
            if HITS: break
        if HITS: break
    if HITS: break
# walk over full flat stream: step = current char's numeric value if digit else next
if not HITS:
    for (z2o,lvw,lall) in schemes:
        for base in (1,2):
            for start in range(len(flatlist)):
                i=start; w=[]; steps=0
                while 0<=i<len(flatlist) and len(w)<52 and steps<800:
                    ch=mp(flatlist[i],z2o,lvw,lall)
                    if ch: w.append(ch)
                    d=flatlist[i]
                    step=(int(d)+base) if d.isdigit() else base
                    if step==0: step=1
                    i+=step; steps+=1
                if len(w)>=51:
                    stats["win"]+=1
                    tw("".join(w[:52]),"dstepF:b%d.s%d"%(base,start))
            if HITS: break
        if HITS: break
print("stats",json.dumps(stats))
print("HITS",HITS); print("CSVALID",CS[:8],"n",len(CS))
