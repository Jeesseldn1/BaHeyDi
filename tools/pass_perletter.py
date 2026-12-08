import sys, json, time
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R, Wc = 21, 50
ORDER = meta["letter_order"]           # TUVWYZROBMJKHLXQNPACDEFGIS
N = C.N_ORDER
# flat pair order: letter at pair i = ORDER[i%26]; digit = pair digit
pair_letters=[]; pair_digits=[]
for r in range(R):
    for k in range(25):
        pair_letters.append(rows[r][2*k]); pair_digits.append(rows[r][2*k+1])
NP=len(pair_digits)  # 525
# verify letter==ORDER[i%26] (O shows as '0')
ok=all((pair_letters[i]=='0' and ORDER[i%26]=='O') or pair_letters[i]==ORDER[i%26] for i in range(NP))
# group digits by letter (i%26)
groups={ORDER[j]:"".join(pair_digits[i] for i in range(NP) if i%26==j) for j in range(26)}
# write the 26 per-letter digit strings (public grid data, not secrets)
with open("/workspace/gemfinder/clues/per_letter_digit_strings.txt","w") as f:
    f.write("# Gem Finder: 525 pair-digits grouped by letter (letter = ORDER[i mod 26])\n")
    f.write("# ORDER = %s ; O-group is the grey string\n"%ORDER)
    f.write("# letter_at_i==ORDER[i%%26] verified: %s\n\n"%ok)
    for L in ORDER:
        f.write("%s (%2d): %s\n"%(L,len(groups[L]),groups[L]))
    f.write("\n# A-Z order:\n")
    for L in sorted(groups):
        f.write("%s: %s\n"%(L,groups[L]))

stats={"ec":0,"b58enc":0,"cksum":0,"csvalid":0,"windows":0}
HITS=[]; CS=[]
def ecp(priv32,tag):
    if not (1<=int.from_bytes(priv32,'big')<N): return False
    stats["ec"]+=1
    if C.priv_matches(priv32): HITS.append(("priv",priv32.hex(),tag)); return True
    return False
def dec_to_priv_windows(s,tag):
    for wl in (76,77,78):
        for st in range(0,len(s)-wl+1):
            v=int(s[st:st+wl])
            if 0<v<N:
                stats["windows"]+=1
                if ecp(v.to_bytes(32,'big'),tag+":w%d.s%d"%(wl,st)): return True
    return False
def b58enc_check(s,tag):
    # treat selected decimal integer as full WIF payload+checksum bytes, base58-encode, verify
    if not s: return False
    v=int(s)
    if v==0: return False
    for nbytes in (37,38,39):
        try: b=v.to_bytes(nbytes,'big')
        except OverflowError: continue
        w=C.b58encode(b)
        stats["b58enc"]+=1
        if w and w[0] in 'KL5':
            pl=C.b58check_valid(w)
            if pl is not None and pl[0]==0x80:
                stats["csvalid"]+=1; CS.append((w,tag))
                if C.wif_candidate_matches(w): HITS.append(("wif",w,tag)); return True
    return False

t0=time.time()
orders={
 "ORDER":list(ORDER),
 "revORDER":list(ORDER[::-1]),
 "AZ":sorted(ORDER),
 "token":list("9VWO4")+[L for L in ORDER if L not in "VWO"],  # V,W,O first
 "VWfirst":['V','W']+[L for L in ORDER if L not in 'VW'],
}
# (a) individual letter-strings as priv (short -> small int)
for L,s in groups.items():
    if s:
        ecp(int(s).to_bytes(32,'big'),"single:%s"%L)
# (a) concatenations in each order -> decimal windows + b58enc(~91-digit selections)
for oname,order in orders.items():
    cat="".join(groups.get(L,"") for L in order if L in groups)
    dec_to_priv_windows(cat,"cat:%s"%oname)
    # ~91-digit selections for b58enc: sliding 90/91/92 windows
    for wl in (90,91,92):
        for st in range(0,len(cat)-wl+1):
            if b58enc_check(cat[st:st+wl],"b58:%s:w%d.s%d"%(oname,wl,st)): break
    if HITS: break
print("per-letter a) ec=%d windows=%d b58enc=%d csvalid=%d t=%.1f"%(stats["ec"],stats["windows"],stats["b58enc"],stats["csvalid"],time.time()-t0))

# (a) digit-indices: use one string's digits to index into ORDER or another string
if not HITS:
    for oname,order in orders.items():
        cat="".join(groups.get(L,"") for L in order if L in groups)
        # map each digit d -> ORDER[d] (0-9) building a letter stream -> b58 (lowercase vw, 0->o)
        def b58(ch,low=True):
            if ch=='0':return 'o'
            if ch=='I':return 'i'
            if ch.isdigit():return ch
            lc=ch.lower() if low else ch
            return 'L' if lc=='l' else lc
        ls="".join(b58(ORDER[int(d)%26]) for d in cat)
        for st in range(0,len(ls)-52+1):
            w=ls[st:st+52]
            if w[0] in 'KL5':
                pl=C.b58check_valid(w)
                if pl is not None and pl[0]==0x80 and C.wif_candidate_matches(w):
                    HITS.append(("wif",w,"didx:%s:s%d"%(oname,st)))
    print("digit-index done")

print("HITS",HITS); print("CSVALID",CS[:8])
json.dump({"phase":"per-letter","verified_order":ok,"group_lens":{L:len(groups[L]) for L in ORDER},
           "stats":stats,"csvalid":[c[1] for c in CS[:50]],"hits":[h[2] for h in HITS],
           "per_letter_file":"/workspace/gemfinder/clues/per_letter_digit_strings.txt"},
          open("/workspace/gemfinder/clues/pass_perletter_summary.json","w"),indent=2)
print("wrote per_letter_digit_strings.txt, verified_order=",ok)
