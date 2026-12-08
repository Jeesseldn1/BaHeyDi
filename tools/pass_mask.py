import sys, json, time, itertools
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R, Wc = 21, 50
NP = R*25
# pairs[i] = (letter, digit, colourL, colourD) in row-major pair order
pairs=[]
for r in range(R):
    for k in range(25):
        pairs.append((rows[r][2*k], rows[r][2*k+1], cols[r][2*k], cols[r][2*k+1], r, k))

stats={"windows":0,"cksum":0,"csvalid":0,"ec":0,"streams":0}
HITS=[]; CS=[]; TOKLOG=[]

def to_b58(ch, case):   # map a grid char to base58-legal with case policy
    c=ch
    if c=='0': return 'o'          # digit zero or O-letter rendered 0
    if c=='I': return 'i'
    if c.isdigit(): return c       # legal digits 1-9
    # letter A-Z (not I,O handled)
    lower = False
    if case=='upper': lower=False
    elif case=='lowerall': lower=True
    elif case=='lowervw': lower = c in 'VW'
    elif case=='lowervow': lower = c in 'AEIOUY'
    if lower:
        lc=c.lower()
        if lc=='l': return 'L'     # avoid illegal lowercase l
        return lc
    return c                       # upper, but uppercase L ok, O/I already handled

def choose_rule(p, rule):
    L,D,cL,cD,r,k = p
    special = cL in ('grey','blue','purple')
    dv = int(D) if D.isdigit() else 0
    if rule=='allL': return 'L'
    if rule=='allD': return 'D'
    if rule=='grey->D': return 'D' if cL=='grey' else 'L'
    if rule=='grey->L': return 'L' if cL=='grey' else 'D'
    if rule=='spec->D': return 'D' if special else 'L'
    if rule=='spec->L': return 'L' if special else 'D'
    if rule=='pink->D': return 'D' if cL=='white' else 'L'   # white letter has pink digit
    if rule=='deven->L': return 'L' if dv%2==0 else 'D'
    if rule=='dodd->L': return 'L' if dv%2==1 else 'D'
    if rule=='rowpar': return 'L' if r%2==0 else 'D'
    if rule=='kpar': return 'L' if k%2==0 else 'D'
    if rule=='chk': return 'L' if (r+k)%2==0 else 'D'
    return 'L'

RULES=['allL','grey->D','grey->L','spec->D','spec->L','pink->D','deven->L','dodd->L','rowpar','kpar','chk']
CASES=['upper','lowerall','lowervw','lowervow']

def build_stream(rule, case, pair_order):
    out=[]
    for i in pair_order:
        p=pairs[i]
        pick = choose_rule(p, rule)
        ch = p[0] if pick=='L' else p[1]
        out.append(to_b58(ch, case))
    return "".join(out)

# pair orderings
order_row=list(range(NP))
# column-of-pairs major: pair index = r*25+k ; col-major over k then r
order_col=[r*25+k for k in range(25) for r in range(R)]
order_rev=order_row[::-1]
# boustrophedon by row
order_bou=[]
for r in range(R):
    rng=range(25) if r%2==0 else range(24,-1,-1)
    for k in rng: order_bou.append(r*25+k)
ORDERS={'row':order_row,'col':order_col,'rev':order_rev,'bou':order_bou}

def test_window(w, tag):
    if w[0] not in 'KL5': return
    stats["windows"]+=1
    pl=C.b58check_valid(w)
    if pl is None: return
    stats["cksum"]+=1
    if pl[0]==0x80:
        stats["csvalid"]+=1
        CS.append((w,tag))
        if C.wif_candidate_matches(w):
            HITS.append((w,tag))

def scan_stream(s, base_tag):
    stats["streams"]+=1
    # token occurrences (9vwo4 and case variants after our mapping -> lowercase v,w,o)
    for tok in ('9vwo4',):
        idx=s.find(tok); positions=[]
        while idx!=-1:
            positions.append(idx); idx=s.find(tok, idx+1)
        if len(positions)>=2:
            TOKLOG.append((base_tag, tok, positions))
    # slide windows with skip
    for n in [1,2,3,5,7]:
        sub = s[::n] if n>1 else s
        for st in range(0, len(sub)-51):
            test_window(sub[st:st+52], base_tag+":N%d:s%d"%(n,st))
            test_window(sub[st:st+51], base_tag+":N%d:s%d:51"%(n,st))

t0=time.time()
for rule in RULES:
    for case in CASES:
        for oname,order in ORDERS.items():
            s=build_stream(rule,case,order)
            scan_stream(s, "pp:%s:%s:%s"%(rule,case,oname))
            if HITS: break
        if HITS: break
    if HITS: break
print("per-pair done streams=%d windows=%d cksum=%d csvalid=%d t=%.1f"%(stats["streams"],stats["windows"],stats["cksum"],stats["csvalid"],time.time()-t0))
print("TOKEN dual-anchor streams:", len(TOKLOG))
for t in TOKLOG[:20]: print("  TOK", t)
print("CSVALID sample:", CS[:8])
print("HITS", HITS)
json.dump({"phase":"per-pair-single-char","stats":stats,"token_dual_anchors":TOKLOG[:100],
           "csvalid":[c[1] for c in CS[:50]],"hits":[h[1] for h in HITS]},
          open("/workspace/gemfinder/clues/pass_mask_summary.json","w"),indent=2)
