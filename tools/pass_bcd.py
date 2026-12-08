import sys, json, time
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
ORDER=meta["letter_order"]; N=C.N_ORDER
pair_letters=[]; pair_digits=[]
for r in range(21):
    for k in range(25):
        pair_letters.append(rows[r][2*k]); pair_digits.append(rows[r][2*k+1])
NP=len(pair_digits)
groups={ORDER[j]:"".join(pair_digits[i] for i in range(NP) if i%26==j) for j in range(26)}
stats={"ec":0,"cksum":0,"csvalid":0,"wifwin":0}; HITS=[]; CS=[]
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
    if not w or w[0] not in 'KL5':return False
    stats["wifwin"]+=1
    pl=C.b58check_valid(w)
    if pl is None:return False
    stats["cksum"]+=1
    if pl[0]==0x80:
        stats["csvalid"]+=1;CS.append((w,tag))
        if C.wif_candidate_matches(w):HITS.append(("wif",w,tag));return True
    return False
def emit_walk(start,b,g,pick,emit_letter):
    # alternate baby/giant over pair index, emit letter or digit mapped
    i=start;out=[];use=True;steps=0
    while 0<=i<NP and len(out)<60 and steps<500:
        ch=pair_letters[i] if emit_letter else pair_digits[i]
        m=b58map(ch,True)
        if m:out.append(m)
        i+= b if use else g
        use=not use;steps+=1
    return "".join(out)

# ---------- B: token as coordinates / walk ----------
t0=time.time()
tok_vals=[9,0,4]; tok_ord=[ORDER.index('V'),ORDER.index('W'),ORDER.index('O')]  # 2,3,7
cand_steps=sorted(set([9,0,4,2,3,7,1,25,26,5,10,13]))
starts=sorted(set([9,0,4,2,3,7,9*25,ORDER.index('V'),9,25,50,0]+[9]))
for b in cand_steps:
    for g in cand_steps:
        if b==0 and g==0:continue
        for st in range(0,NP,7):
            for emitL in (True,False):
                w=emit_walk(st,max(b,1),max(g,1),None,emitL)
                for wl in (51,52):
                    chk_wif(w[:wl],"B:b%d.g%d.s%d.L%d"%(b,g,st,emitL))
                # two applications 25 apart concatenated
                w2=emit_walk((st+25)%NP,max(b,1),max(g,1),None,emitL)
                chk_wif((w[:26]+w2[:26]),"B2:b%d.g%d.s%d"%(b,g,st))
        if HITS:break
    if HITS:break
print("B done wifwin=%d csvalid=%d t=%.1f"%(stats["wifwin"],stats["csvalid"],time.time()-t0))

# ---------- C: small-modulus Shanks by hand ----------
def bsgs(g,h,n):
    import math
    m=int(math.isqrt(n))+1
    tbl={}; e=1
    for j in range(m):
        tbl.setdefault(e,j); e=(e*g)%n
    factor=pow(g,(n-1)*m if False else m*(n-2),n) if False else pow(pow(g,m,n),n-2,n) if n>2 else 1
    gm=pow(g,m,n); 
    try: inv=pow(gm,-1,n)
    except Exception: return None
    gamma=h%n
    for i in range(m):
        if gamma in tbl: return i*m+tbl[gamma]
        gamma=(gamma*inv)%n
    return None
if not HITS:
    t0=time.time()
    greyO=groups['O']  # 10219675314392290314
    nums=[9,0,4,2,0,2000, int(greyO[:3]), int(greyO[:5])]
    primes=[p for p in range(5,1000) if all(p%d for d in range(2,int(p**.5)+1))]
    xs=set()
    for n in primes:
        g=(int(greyO[:4])%(n-2))+2; h=(int(greyO[4:8])%n)
        x=bsgs(g,h,n)
        if x is not None and 1<=x<256: xs.add(x)
    xs=sorted(xs)
    # use x as skip-N / offset on the full pair-digit decimal stream
    flatdig="".join(pair_digits)
    for x in xs:
        sub=flatdig[::x] if x>1 else flatdig
        for st in range(0,max(1,len(sub)-78)):
            for wl in (76,77,78):
                if st+wl<=len(sub):
                    v=int(sub[st:st+wl])
                    if 0<v<N and ecp(v.to_bytes(32,'big'),"C:x%d.w%d.s%d"%(x,wl,st)):break
    print("C done solved_xs=%d ec=%d t=%.1f"%(len(xs),stats["ec"],time.time()-t0))

# ---------- D: self-referential selectors ----------
if not HITS:
    t0=time.time()
    h160="1d370807509edbc004b999aad16f0665bc071e3f"
    pub="039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b"
    for name,hx in (("h160",h160),("pub",pub)):
        nibbles=[int(c,16) for c in hx]
        # walk pair stream by nibble steps, emit letter/digit
        for emitL in (True,False):
            for base in (1,2):
                i=0;out=[]
                for nb in nibbles*3:
                    i=(i+nb+base)%NP
                    m=b58map(pair_letters[i] if emitL else pair_digits[i],True)
                    if m:out.append(m)
                chk_wif("".join(out[:52]),"D:%s.L%d.b%d"%(name,emitL,base))
                chk_wif("".join(out[:51]),"D:%s.L%d.b%d.51"%(name,emitL,base))
        # bytes as indices picking digits -> decimal
        bys=[int(hx[i:i+2],16) for i in range(0,len(hx),2)]
        dsel="".join(pair_digits[b%NP] for b in bys*4)
        for wl in (76,77,78):
            for st in range(0,len(dsel)-wl+1):
                v=int(dsel[st:st+wl])
                if 0<v<N and ecp(v.to_bytes(32,'big'),"D:%s.declen%d.s%d"%(name,wl,st)):break
    print("D done wifwin=%d ec=%d csvalid=%d t=%.1f"%(stats["wifwin"],stats["ec"],stats["csvalid"],time.time()-t0))

print("HITS",HITS);print("CSVALID",CS[:8])
old=json.load(open("/workspace/gemfinder/clues/pass_post_cipher_summary.json"))
old["phase_BCD"]={"stats":stats,"csvalid":[c for c in CS[:50]],"hits":[h[2] for h in HITS]}
json.dump(old,open("/workspace/gemfinder/clues/pass_post_cipher_summary.json","w"),indent=2)
