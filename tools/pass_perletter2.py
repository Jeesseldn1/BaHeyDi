import sys, json, time
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R, Wc = 21, 50; ORDER=meta["letter_order"]; N=C.N_ORDER
pair_digits=[]
for r in range(R):
    for k in range(25): pair_digits.append(rows[r][2*k+1])
NP=len(pair_digits)
groups={ORDER[j]:[pair_digits[i] for i in range(NP) if i%26==j] for j in range(26)}
stats={"ec":0,"b58":0,"csvalid":0}; HITS=[]; CS=[]
def ecp(s32,tag):
    if not(1<=int.from_bytes(s32,'big')<N):return False
    stats["ec"]+=1
    if C.priv_matches(s32): HITS.append((s32.hex(),tag)); return True
    return False
def decwins(s,tag):
    for wl in (76,77,78):
        for st in range(0,len(s)-wl+1):
            v=int(s[st:st+wl])
            if 0<v<N and ecp(v.to_bytes(32,'big'),tag): return True
def b58wins(s,tag):
    for wl in (90,91,92):
        for st in range(0,len(s)-wl+1):
            v=int(s[st:st+wl]); 
            if v==0: continue
            for nb in (37,38,39):
                try: b=v.to_bytes(nb,'big')
                except OverflowError: continue
                w=C.b58encode(b)
                stats["b58"]+=1
                if w and w[0] in 'KL5':
                    pl=C.b58check_valid(w)
                    if pl is not None and pl[0]==0x80:
                        stats["csvalid"]+=1; CS.append((w,tag))
                        if C.wif_candidate_matches(w): HITS.append((w,tag)); return True

t0=time.time()
# matrix columns: pad all to 21 (use index, missing->skip)
maxlen=max(len(v) for v in groups.values())
# column read in ORDER rows
for colidx in range(maxlen):
    pass
colstream="".join(groups[ORDER[j]][colidx] for colidx in range(20) for j in range(26))
decwins(colstream,"matcol_ORDER"); b58wins(colstream,"matcol_ORDER")
colstream_az="".join(groups[L][colidx] for colidx in range(20) for L in sorted(groups))
decwins(colstream_az,"matcol_AZ"); b58wins(colstream_az,"matcol_AZ")
# round-robin interleave (ORDER)
rr=[]
for colidx in range(maxlen):
    for L in ORDER:
        if colidx<len(groups[L]): rr.append(groups[L][colidx])
rr="".join(rr); decwins(rr,"roundrobin_ORDER"); b58wins(rr,"roundrobin_ORDER")
# reversed each string then concat in ORDER / revORDER
for oname,order in (("ORDER",list(ORDER)),("revORDER",list(ORDER[::-1])),("AZ",sorted(ORDER))):
    cat="".join("".join(groups[L][::-1]) for L in order)
    decwins(cat,"revcat:%s"%oname); b58wins(cat,"revcat:%s"%oname)
# stride-25 read of the whole pair-digit stream (i, i+25, ...) various starts
for start in range(25):
    s="".join(pair_digits[i] for i in range(start,NP,25))
    decwins(s,"stride25:s%d"%start)
# stride-26 (same letter column drift)
for start in range(26):
    s="".join(pair_digits[i] for i in range(start,NP,26))
    decwins(s,"stride26:s%d"%start)
print("variants ec=%d b58=%d csvalid=%d t=%.1f"%(stats["ec"],stats["b58"],stats["csvalid"],time.time()-t0))

# (b) stride-25 token anchor test: letters at i and i+25 differ by one ORDER step.
# Can a pair of 5-cell anchors spell 9vwo4 both at i.. and i+25..? log any single-anchor fits.
def letter_at(i): 
    L=ORDER[i%26]; return L
anchors=[]
for i in range(NP-4):
    seq=[]
    for off in range(5):
        j=i+off
        # cell can contribute its letter (mapped) or its digit
        seq.append((letter_at(j), pair_digits[j]))
    # does 9 v w o 4 fit using letter OR digit at each of the 5 consecutive pairs?
    want=['9','v','w','o','4']
    ok=True
    for off,wch in enumerate(want):
        L,D=seq[off]
        cand=set()
        cand.add(D)                       # digit
        if D=='0': cand.add('o')
        lm=L.lower()
        cand.add(lm); 
        if L=='0': cand.add('o')
        if wch not in cand: ok=False;break
    if ok: anchors.append(i)
print("5-cell anchors spelling 9vwo4 (letter-or-digit per consec pair):", anchors)
# pairs 25 apart
pairs25=[(a,b) for a in anchors for b in anchors if b-a==25]
print("anchor pairs 25 apart:", pairs25)

print("HITS",HITS); print("CSVALID",CS[:8])
json.dump({"phase":"per-letter2","stats":stats,"anchors_9vwo4":anchors,"anchor_pairs_25":pairs25,
           "csvalid":[c[1] for c in CS[:50]],"hits":[h[1] for h in HITS]},
          open("/workspace/gemfinder/clues/pass_perletter2_summary.json","w"),indent=2)
