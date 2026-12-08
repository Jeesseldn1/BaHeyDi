import sys, json, time, itertools
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R, Wc = 21, 50
# flat cells: list of (char, colour, is_letter, r, c)
cells=[]
for r in range(R):
    for c in range(Wc):
        cells.append((rows[r][c], cols[r][c], c%2==0, r, c))

stats={"windows":0,"cksum":0,"csvalid":0,"streams":0}
HITS=[]; CS=[]; TOK1=0; TOK2=[]

TOKENS=('9vwo4','9Vwo4','9vwO4')
def b58map(ch, lower):
    c=ch
    if c=='0': return 'o'
    if c=='I': return 'i'
    if c.isdigit(): return c
    if lower:
        lc=c.lower()
        return 'L' if lc=='l' else lc
    return c

def case_decision(cell, scheme):
    ch,col,isL,r,c=cell
    if scheme=='upper': return False
    if scheme=='lowerall': return True
    if scheme=='lowervw': return ch in 'VW'
    if scheme=='lowervow': return ch in 'AEIOUY'
    if scheme=='col_white_up': return not (col=='white')   # white upper, else lower
    if scheme=='col_spec_low': return col in ('grey','blue','purple')
    if scheme=='rowpar': return r%2==1
    return False

def keep_decision(cell, keeprule):
    ch,col,isL,r,c=cell
    if isL:
        if keeprule[0]=='allL': return True
        if keeprule[0]=='Lsub': return col in keeprule[2]
    else:
        if keeprule[1]=='allD': return True
        if keeprule[1]=='Dsub': return col in keeprule[3]
    return False

# keep rules: (letterpolicy, digitpolicy, Lsubset, Dsubset)
Dsubsets=[frozenset({'grey'}),frozenset({'blue'}),frozenset({'purple'}),
          frozenset({'grey','blue','purple'}),frozenset({'grey','blue'}),
          frozenset({'grey','purple'}),frozenset({'blue','purple'}),frozenset({'pink'})]
KEEPRULES=[]
for ds in Dsubsets:
    KEEPRULES.append(('allL','Dsub',None,ds))          # all letters + some digits
Lsubsets=[frozenset({'white'}),frozenset({'grey','blue','purple'}),frozenset({'white','grey'})]
for ls in Lsubsets:
    KEEPRULES.append(('Lsub','allD',ls,None))          # some letters + all digits

CASES=['upper','lowerall','lowervw','lowervow','col_white_up','col_spec_low','rowpar']

def order_cells(oname):
    if oname=='row': return cells
    if oname=='col': return [cells[r*Wc+c] for c in range(Wc) for r in range(R)]
    if oname=='rev': return cells[::-1]
    if oname=='bou':
        out=[]
        for r in range(R):
            row=cells[r*Wc:(r+1)*Wc]
            out += row if r%2==0 else row[::-1]
        return out
    if oname=='diag':
        out=[]
        for s in range(R+Wc-1):
            for r in range(R):
                c=s-r
                if 0<=c<Wc: out.append(cells[r*Wc+c])
        return out
ORDERS=['row','col','rev','bou','diag']

def test_window(w,tag):
    if w[0] not in 'KL5': return
    stats["windows"]+=1
    pl=C.b58check_valid(w)
    if pl is None: return
    stats["cksum"]+=1
    if pl[0]==0x80:
        stats["csvalid"]+=1; CS.append((w,tag))
        if C.wif_candidate_matches(w): HITS.append((w,tag))

def scan(s,tag):
    global TOK1
    for tok in TOKENS:
        n=s.count(tok)
        if n>=1: TOK1+=n
        if n>=2: TOK2.append((tag,tok,n))
    for nskip in (1,2,3,5,7,11,13):
        sub=s[::nskip] if nskip>1 else s
        for st in range(0,len(sub)-51):
            test_window(sub[st:st+52],tag)
            test_window(sub[st:st+51],tag)

t0=time.time()
done=False
for kr in KEEPRULES:
    for case in CASES:
        for oname in ORDERS:
            oc=order_cells(oname)
            out=[]
            for cell in oc:
                if keep_decision(cell,kr):
                    out.append(b58map(cell[0], case_decision(cell,case)))
            s="".join(out)
            stats["streams"]+=1
            scan(s,"c:%s%s%s:%s:%s"%(kr[0],kr[1],sorted(kr[2] or kr[3]),case,oname))
            if HITS: done=True;break
        if done:break
    if done:break
print("colour keep/drop: streams=%d windows=%d cksum=%d csvalid=%d t=%.1f"%(stats["streams"],stats["windows"],stats["cksum"],stats["csvalid"],time.time()-t0))
print("token single-occurrences total:", TOK1, " dual+ streams:", len(TOK2))
for t in TOK2[:20]: print("  TOK2", t)
print("CSVALID sample:", CS[:8])
print("HITS", HITS)
json.dump({"phase":"colour-keep-drop","stats":stats,"token_single_total":TOK1,
           "token_dual":TOK2[:100],"csvalid":[c[1] for c in CS[:50]],"hits":[h[1] for h in HITS]},
          open("/workspace/gemfinder/clues/pass_mask2_summary.json","w"),indent=2)
