import sys, time, json, hashlib, hmac
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C
rows, cols, meta = C.load_grid()
R, Wc = 21, 50
N = C.N_ORDER
EC_CAP = 12_000_000
stats = {"ec":0,"dec_cand":0,"hex_cand":0,"b58_win":0,"b58_cksum":0,"hash_cand":0,"csvalid_wifs":0}
HITS=[]; CSVALID=[]
def ecp(priv32, tag):
    if not (1 <= int.from_bytes(priv32,"big") < N): return False
    stats["ec"]+=1
    if C.priv_matches(priv32):
        HITS.append(("priv",priv32.hex(),tag)); return True
    return False

# streams
def colmajor(s): return "".join(s[r][c] for c in range(Wc) for r in range(R))
flat_row="".join(rows); flat_col=colmajor(rows)
rows_mir=["".join(reversed(x)) for x in rows]; flat_rowmir="".join(rows_mir)
# boustrophedon
bou=[]
for i,x in enumerate(rows):
    bou.append(x if i%2==0 else x[::-1])
flat_bou="".join(bou)
flat_rev=flat_row[::-1]
# diagonals on 21x50
diag=[]
for s in range(R+Wc-1):
    for r in range(R):
        c=s-r
        if 0<=c<Wc: diag.append(rows[r][c])
flat_diag="".join(diag)

def digits_of(s): return "".join(ch for ch in s if ch.isdigit())
base_text={"row":flat_row,"col":flat_col,"rowmir":flat_rowmir,"bou":flat_bou,"rev":flat_rev,"diag":flat_diag}

# ---- decimal (EC all, capped) ----
digit_seqs={}
for k,v in base_text.items():
    digit_seqs["d_"+k]=digits_of(v)
# odd-position digit stream (strict pair digits)
digit_seqs["d_oddrow"]="".join(rows[r][c] for r in range(R) for c in range(1,Wc,2))
digit_seqs["d_oddcol"]="".join(rows[r][c] for c in range(1,Wc,2) for r in range(R))
# colour-filtered digit streams
def col_digits(colour):
    return "".join(rows[r][c] for r in range(R) for c in range(Wc) if cols[r][c]==colour and rows[r][c].isdigit())
for cl in ("pink","white","grey","blue","purple"):
    digit_seqs["dcol_"+cl]=col_digits(cl)
for k in list(digit_seqs): digit_seqs[k+"_rev"]=digit_seqs[k][::-1]

t0=time.time()
for name,seq in digit_seqs.items():
    for n in range(1,27):
        for off in range(n):
            sub=seq[off::n]
            if len(sub)<76: continue
            for wl in (76,77,78):
                for st in range(0,len(sub)-wl+1):
                    v=int(sub[st:st+wl])
                    if v==0 or v>=N: continue
                    stats["dec_cand"]+=1
                    if ecp(v.to_bytes(32,"big"), "dec:%s:N%d.o%d:w%d:s%d"%(name,n,off,wl,st)): break
                    if stats["ec"]>=EC_CAP: break
                if HITS or stats["ec"]>=EC_CAP: break
            if HITS or stats["ec"]>=EC_CAP: break
        if HITS or stats["ec"]>=EC_CAP: break
    if HITS or stats["ec"]>=EC_CAP: break
print("decimal EC done cand=%d ec=%d t=%.1f"%(stats["dec_cand"],stats["ec"],time.time()-t0))

# ---- hex (EC all) ----
HEXCH=set("0123456789ABCDEF")
def hexf(s): return "".join(ch for ch in s if ch in HEXCH)
if not HITS and stats["ec"]<EC_CAP:
    hex_seqs={}
    for k,v in base_text.items(): hex_seqs["h_"+k]=hexf(v)
    for k in list(hex_seqs): hex_seqs[k+"_rev"]=hex_seqs[k][::-1]
    t0=time.time()
    for name,seq in hex_seqs.items():
        subs=[("N1",seq)]+[("N%d.o%d"%(n,o),seq[o::n]) for n in range(2,13) for o in range(n)]
        for subtag,sub in subs:
            if len(sub)<64: continue
            for st in range(0,len(sub)-64+1):
                stats["hex_cand"]+=1
                if ecp(bytes.fromhex(sub[st:st+64]), "hex:%s:%s:s%d"%(name,subtag,st)): break
                if stats["ec"]>=EC_CAP: break
            if HITS or stats["ec"]>=EC_CAP: break
        if HITS or stats["ec"]>=EC_CAP: break
    print("hex EC done cand=%d ec=%d t=%.1f"%(stats["hex_cand"],stats["ec"],time.time()-t0))

# ---- hash route (EC all) ----
if not HITS:
    def addhash(inp,tag):
        outs=[("sha256",hashlib.sha256(inp).digest()),("dsha",C.dsha(inp)),
              ("512a",hashlib.sha512(inp).digest()[:32]),("512b",hashlib.sha512(inp).digest()[32:]),
              ("sha3",hashlib.sha3_256(inp).digest()),("blake",hashlib.blake2b(inp,digest_size=32).digest())]
        for salt in (b"9vwo4",b"\xf0\x9f\x8c\x88",b"GemFinder",b"",b"rainbow"):
            outs.append(("hmac"+salt.hex(),hmac.new(salt,inp,hashlib.sha256).digest()))
            outs.append(("pbkdf2"+salt.hex(),hashlib.pbkdf2_hmac("sha256",inp,salt,2048)))
        for a,d in outs:
            stats["hash_cand"]+=1
            if ecp(d,"hash:%s:%s"%(tag,a)): return
    inputs={}
    for k,v in base_text.items(): inputs["flat_"+k]=v.encode()
    for k,v in digit_seqs.items(): inputs[k]=v.encode()
    inputs["grey"]=meta["grey_sequence"].encode()
    inputs["order"]=meta["letter_order"].encode()
    inputs["post"]=open("/workspace/gemfinder/clues/post_2024-12-21.txt").read().encode()
    inputs["9vwo4"]=b"9vwo4"; inputs["9vw04x2"]=b"9vw049vw04"
    for tag,inp in inputs.items():
        addhash(inp,tag)
        if HITS: break
    print("hash EC done cand=%d ec=%d"%(stats["hash_cand"],stats["ec"]))

# ---- base58 direct (checksum filter + EC) ----
if not HITS:
    def mapstream(s,lower_vw=False,z2o=False,lower_all=False):
        out=[]
        for ch in s:
            c=ch
            if z2o and c=='0': c='o'
            if lower_all and c.isalpha(): c=c.lower()
            if lower_vw and c in 'VW': c=c.lower()
            if c in C.B58SET: out.append(c)
        return "".join(out)
    schemes=[dict(z2o=True,lower_vw=True),dict(z2o=True,lower_all=True),dict(z2o=True),
             dict(lower_vw=True),dict(lower_all=True),dict()]
    t0=time.time()
    for bname,bs in base_text.items():
        for si,sc in enumerate(schemes):
            ms=mapstream(bs,**sc)
            subs=[("N1",ms)]+[("N%d.o%d"%(n,o),ms[o::n]) for n in range(2,7) for o in range(n)]
            for subtag,sub in subs:
                for st in range(0,len(sub)-52+1):
                    for wl in (51,52):
                        w=sub[st:st+wl]
                        if len(w)<wl or w[0] not in "KL5": continue
                        stats["b58_win"]+=1
                        pl=C.b58check_valid(w)
                        if pl is None: continue
                        stats["b58_cksum"]+=1
                        if pl and pl[0]==0x80:
                            stats["csvalid_wifs"]+=1
                            CSVALID.append((w,"b58:%s:s%d:%s:%s"%(bname,st,subtag,sc)))
                            if C.wif_candidate_matches(w):
                                HITS.append(("wif",w,"b58:%s"%bname))
            if HITS: break
        if HITS: break
    print("b58 done win=%d cksum=%d csvalidWIF=%d t=%.1f"%(stats["b58_win"],stats["b58_cksum"],stats["csvalid_wifs"],time.time()-t0))

print("STATS",json.dumps(stats))
print("HITS",HITS)
print("CSVALID sample",CSVALID[:5])
json.dump({"stats":stats,"hits":[h[2] for h in HITS],"csvalid_count":len(CSVALID)},
          open("/workspace/gemfinder/clues/pass_next_summary.json","w"),indent=2)
