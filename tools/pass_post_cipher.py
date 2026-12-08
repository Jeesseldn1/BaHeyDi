import sys, json, time, re, hashlib, hmac
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
ORDER=meta["letter_order"]; N=C.N_ORDER
post=open('clues/post_2024-12-21.txt').read()
# grid structures
pair_digits=[]; 
for r in range(21):
    for k in range(25): pair_digits.append(rows[r][2*k+1])
groups={ORDER[j]:"".join(pair_digits[i] for i in range(len(pair_digits)) if i%26==j) for j in range(26)}
stats={"ec":0,"cksum":0,"csvalid":0,"wifwin":0,"decwin":0,"hash":0}
HITS=[]; CS=[]
def b58map(ch,low):
    c=ch
    if c=='0':return 'o'
    if c in '0':return 'o'
    if c=='I':return 'i'
    if c.isdigit():return c
    if not c.isalpha():return None
    if low:
        lc=c.lower(); return 'L' if lc=='l' else lc
    return c if c not in 'IO' else ('i' if c=='I' else 'o')
def ecp(p,tag):
    if not(1<=int.from_bytes(p,'big')<N):return False
    stats["ec"]+=1
    if C.priv_matches(p): HITS.append(("priv",p.hex(),tag));return True
    return False
def wif_windows(s,tag):
    for n in (1,2,3,5,7,13):
        sub=s[::n] if n>1 else s
        for st in range(0,len(sub)-51):
            for wl in (51,52):
                w=sub[st:st+wl]
                if not w or w[0] not in 'KL5':continue
                stats["wifwin"]+=1
                pl=C.b58check_valid(w)
                if pl is None:continue
                stats["cksum"]+=1
                if pl[0]==0x80:
                    stats["csvalid"]+=1; CS.append((w,tag))
                    if C.wif_candidate_matches(w): HITS.append(("wif",w,tag));return True
def dec_windows(s,tag):
    s="".join(ch for ch in s if ch.isdigit())
    for wl in (76,77,78):
        for st in range(0,len(s)-wl+1):
            v=int(s[st:st+wl])
            if 0<v<N and ecp(v.to_bytes(32,'big'),tag):return True
def hash_priv(b,tag):
    for a,d in (("sha",hashlib.sha256(b).digest()),("dsha",C.dsha(b)),
                ("512a",hashlib.sha512(b).digest()[:32]),("512b",hashlib.sha512(b).digest()[32:]),
                ("sha3",hashlib.sha3_256(b).digest()),("blake",hashlib.blake2b(b,digest_size=32).digest())):
        stats["hash"]+=1
        if ecp(d,tag+":"+a):return True
    for salt in (b"9vwo4",b"\xf0\x9f\x8c\x88",b""):
        stats["hash"]+=1
        if ecp(hmac.new(salt,b,hashlib.sha256).digest(),tag+":hmac"):return True

words=re.findall(r"\S+",post)
mainwords=words[:50]              # two sentences before amounts? use first 50 tokens
letters_only=[c for c in post if c.isalpha()]
# ---------- build post-derived streams ----------
streams={}
# A1 first/last letters of words
streams["firstletters"]="".join(w[0] for w in words if w[:1].isalpha())
streams["lastletters"]="".join(w[-1] for w in words if w[-1:].isalpha())
# A2 capitals only
streams["capitals"]="".join(c for c in post if c.isupper())
# A3 all letters as-is / lower / reversed / mirror
alpha="".join(letters_only)
streams["alpha"]=alpha
streams["alpha_rev"]=alpha[::-1]
streams["alpha_low"]=alpha.lower()
# glyph-mirror on lowercase
MIR=str.maketrans({'b':'d','d':'b','p':'q','q':'p'})
streams["alpha_glyphmir"]=alpha.lower().translate(MIR)
# A4 post with punctuation removed but digits kept
streams["alnum"]="".join(c for c in post if c.isalnum())
streams["alnum_rev"]=streams["alnum"][::-1]
# word reversed, sentence order kept
streams["wordrev"]="".join(w[::-1] for w in words)
# only the "wrong"/notable words letters: have, Bitcoin, bitcoin, Brian not in post; use have + the amounts
notable=["have","Bitcoin","bitcoin","Everything","message","Address","funds","9vw04"]
streams["notable"]="".join("".join(c for c in w if c.isalnum()) for w in notable)

# map to base58 (as-is and low) and run WIF windows
candstreams={}
for name,s in streams.items():
    for low in (False,True):
        mapped="".join(x for x in (b58map(c,low) for c in s) if x)
        candstreams["%s:%s"%(name,'low' if low else 'up')]=mapped

t0=time.time()
for tag,s in candstreams.items():
    if len(s)>=51: wif_windows(s,"A:"+tag)
    if HITS:break
print("A wif: wifwin=%d cksum=%d csvalid=%d t=%.1f"%(stats["wifwin"],stats["cksum"],stats["csvalid"],time.time()-t0))

# A: word-length / letter-ordinal as indices into per-letter strings & pair stream
if not HITS:
    wl=[len(re.sub(r'\W','',w)) for w in words]
    ordinals=[ord(c.lower())-97 for c in letters_only if c.isalpha()]
    # index into pair_digits
    for idxset,iname in ((wl,"wordlen"),(ordinals,"ordinal")):
        # cumulative walk picking digits
        picks=[]; pos=0
        for step in idxset:
            pos=(pos+step+1)%len(pair_digits); picks.append(pair_digits[pos])
        dec_windows("".join(picks),"A_idx:%s:cum"%iname)
        # direct index
        picks2=[pair_digits[step%len(pair_digits)] for step in idxset]
        dec_windows("".join(picks2),"A_idx:%s:dir"%iname)
        # index into per-letter strings concatenated
        cat="".join(groups[L] for L in ORDER)
        dec_windows("".join(cat[step%len(cat)] for step in idxset),"A_idx:%s:plet"%iname)
    print("A index decwins done ec=%d"%stats["ec"])

# A: post-hash -> priv (NEW post-derived inputs only)
if not HITS:
    for name,s in streams.items():
        hash_priv(s.encode(),"Ahash:"+name)
    hash_priv(post.encode(),"Ahash:fullpost")
    hash_priv(post[::-1].encode(),"Ahash:fullpost_rev")
    print("A hash done hash=%d"%stats["hash"])

print("A HITS",HITS); print("A CSVALID",CS[:8])
json.dump({"phase":"A_post_cipher","stats":stats,"csvalid":[c for c in CS[:50]],
           "hits":[h[2] for h in HITS]},open("/workspace/gemfinder/clues/pass_post_cipher_summary.json","w"),indent=2)
