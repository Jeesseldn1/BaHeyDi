import sys, time, json
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R,Wc=21,50
flat="".join(rows)
def mapchar(ch,z2o,lvw,lall):
    c=ch
    if z2o and c=='0': c='o'
    if lall and c.isalpha(): c=c.lower()
    if lvw and c in 'VW': c=c.lower()
    return c if c in C.B58SET else None
stats={"walk_win":0,"cksum":0,"skip_win":0,"ec":0}
HITS=[]; CS=[]
schemes=[(True,True,False),(True,False,True),(True,False,False),(False,True,False),(False,False,True)]

def test_wif(w,tag):
    if not w or w[0] not in "KL5": return
    stats["cksum_try"]=stats.get("cksum_try",0)+1
    pl=C.b58check_valid(w)
    if pl is None: return
    stats["cksum"]+=1
    if pl[0]==0x80:
        CS.append((w,tag))
        if C.wif_candidate_matches(w): HITS.append((w,tag))

# 1D BSGS walk over flat index: alternate +b,+g
t0=time.time()
flen=len(flat)
for (z2o,lvw,lall) in schemes:
    mapped=[mapchar(c,z2o,lvw,lall) for c in flat]
    for b in range(1,8):
        for g in range(1,27):
            for start in range(0, flen, 1):
                # build up to 52 chars
                idx=start; w=[]; usebaby=True; steps=0
                while 0<=idx<flen and len(w)<52 and steps<400:
                    ch=mapped[idx]
                    if ch: w.append(ch)
                    idx+= b if usebaby else g
                    usebaby=not usebaby; steps+=1
                if len(w)>=51:
                    stats["walk_win"]+=1
                    test_wif("".join(w[:52]),"walk1d:b%d.g%d.s%d"%(b,g,start))
                    test_wif("".join(w[:51]),"walk1d51:b%d.g%d.s%d"%(b,g,start))
            if HITS: break
        if HITS: break
    if HITS: break
print("walk1d win=%d cksum=%d t=%.1f"%(stats["walk_win"],stats["cksum"],time.time()-t0))

# 2D BSGS walk: (r+=b, c+=g) wrap
t0=time.time()
if not HITS:
    for (z2o,lvw,lall) in schemes:
        grid=[[mapchar(rows[r][c],z2o,lvw,lall) for c in range(Wc)] for r in range(R)]
        for b in range(0,6):
            for g in range(1,12):
                for r0 in range(R):
                    for c0 in range(Wc):
                        r,c=r0,c0; w=[]; steps=0
                        while len(w)<52 and steps<300:
                            ch=grid[r][c]
                            if ch: w.append(ch)
                            c=(c+g)%Wc; r=(r+b)%R if (steps%2==0) else r
                            # giant on col, baby on row every other
                            steps+=1
                        if len(w)>=51:
                            stats["walk2d"]=stats.get("walk2d",0)+1
                            test_wif("".join(w[:52]),"walk2d:b%d.g%d.r%d.c%d"%(b,g,r0,c0))
                if HITS: break
            if HITS: break
        if HITS: break
    print("walk2d win=%d cksum=%d t=%.1f"%(stats.get("walk2d",0),stats["cksum"],time.time()-t0))

# extended skip on direct base58 (N up to 26)
t0=time.time()
if not HITS:
    for (z2o,lvw,lall) in schemes:
        ms="".join(ch for ch in (mapchar(c,z2o,lvw,lall) for c in flat) if ch)
        for n in range(1,27):
            for off in range(n):
                sub=ms[off::n]
                for st in range(0,len(sub)-51):
                    for wl in (51,52):
                        test_wif(sub[st:st+wl],"skip:N%d.o%d.s%d"%(n,off,st))
                        stats["skip_win"]+=1
        if HITS: break
    print("skip win=%d cksum=%d t=%.1f"%(stats["skip_win"],stats["cksum"],time.time()-t0))

print("STATS",json.dumps({k:stats[k] for k in stats}))
print("HITS",HITS)
print("CSVALID",CS[:8], "count",len(CS))
