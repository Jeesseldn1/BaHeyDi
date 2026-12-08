import sys, time, json, itertools, hashlib, hmac, subprocess
sys.path.insert(0,'/workspace/gemfinder/tools')
import common_gf as C

rows, cols, meta = C.load_grid()
R, Wc = 21, 50
N = C.N_ORDER
stats = {"decimal_windows":0,"hex_windows":0,"b58_windows":0,"ec_calls":0,"token_passes":0,"hash_privs":0}
HITS = []

def ec_check_priv(priv32, tag):
    stats["ec_calls"] += 1
    if C.priv_matches(priv32):
        HITS.append(("priv", priv32.hex(), tag))
        return True
    return False

def consider_priv(priv32, tag):
    # universal: derive compressed WIF, require token twice, then EC
    if not (1 <= int.from_bytes(priv32,"big") < N):
        return False
    wif = C.priv_to_wif_c(priv32)
    if C.wif_has_token_twice(wif):
        stats["token_passes"] += 1
        return ec_check_priv(priv32, tag+"|tok")
    return False

# ---------- build streams ----------
def colmajor(strings):
    return "".join(strings[r][c] for c in range(Wc) for r in range(R))

flat_row = "".join(rows)                       # 1050
flat_col = colmajor(rows)
rows_mir = ["".join(reversed(x)) for x in rows]
flat_rowmir = "".join(rows_mir)                # each row reversed
flat_rev = flat_row[::-1]

def digits_of(s):
    return "".join(ch for ch in s if ch.isdigit())

# digit sequences (various)
def odd_positions(strings):
    return "".join(strings[r][c] for r in range(R) for c in range(1,Wc,2))
def odd_positions_col(strings):
    return "".join(strings[r][c] for c in range(1,Wc,2) for r in range(R))

digit_seqs = {
  "d_odd_row": odd_positions(rows),
  "d_odd_col": odd_positions_col(rows),
  "d_all_row": digits_of(flat_row),
  "d_all_col": digits_of(flat_col),
  "d_all_rowmir": digits_of(flat_rowmir),
  "d_all_rev": digits_of(flat_rev),
}
# add reverses
for k in list(digit_seqs):
    digit_seqs[k+"_rev"] = digit_seqs[k][::-1]

# ---------- G3 decimal windows ----------
def skip_subseqs(seq, maxN=26):
    out = []
    for n in range(1, maxN+1):
        for off in range(n):
            sub = seq[off::n]
            if len(sub) >= 76:
                out.append(("N%d.o%d"%(n,off), sub))
    return out

t0 = time.time()
for name, seq in digit_seqs.items():
    for subtag, sub in skip_subseqs(seq, 26):
        L = len(sub)
        for wl in (76,77,78):
            for st in range(0, L-wl+1):
                ds = sub[st:st+wl]
                v = int(ds)
                if v == 0 or v >= N:
                    continue
                stats["decimal_windows"] += 1
                priv = v.to_bytes(32,"big")
                if consider_priv(priv, "dec:%s:%s:w%d:s%d"%(name,subtag,wl,st)):
                    pass
    if HITS: break
print("decimal done", stats["decimal_windows"], "tokpass", stats["token_passes"], "ec", stats["ec_calls"], "t=%.1f"%(time.time()-t0))

# ---------- G2 hex windows ----------
HEXCH = set("0123456789ABCDEF")
def hexfilter(s):
    return "".join(ch for ch in s if ch in HEXCH)
hex_seqs = {
  "h_row": hexfilter(flat_row),
  "h_col": hexfilter(flat_col),
  "h_rowmir": hexfilter(flat_rowmir),
  "h_rev": hexfilter(flat_rev),
}
for k in list(hex_seqs):
    hex_seqs[k+"_rev"] = hex_seqs[k][::-1]
t0=time.time()
for name, seq in hex_seqs.items():
    for subtag, sub in [("N1.o0", seq)] + [("N%d.o%d"%(n,o), seq[o::n]) for n in range(2,9) for o in range(n)]:
        if len(sub) < 64: continue
        for st in range(0, len(sub)-64+1):
            hs = sub[st:st+64]
            stats["hex_windows"] += 1
            priv = bytes.fromhex(hs)
            if consider_priv(priv, "hex:%s:%s:s%d"%(name,subtag,st)):
                pass
    if HITS: break
print("hex done", stats["hex_windows"], "tokpass", stats["token_passes"], "ec", stats["ec_calls"], "t=%.1f"%(time.time()-t0))

# ---------- G4 hash route (new inputs) ----------
def add_hash_privs(inp: bytes, tag):
    cands = [
        ("sha256", hashlib.sha256(inp).digest()),
        ("dsha", C.dsha(inp)),
        ("sha512a", hashlib.sha512(inp).digest()[:32]),
        ("sha512b", hashlib.sha512(inp).digest()[32:]),
        ("sha3", hashlib.sha3_256(inp).digest()),
        ("blake2b", hashlib.blake2b(inp, digest_size=32).digest()),
    ]
    for salt in (b"9vwo4", b"\xf0\x9f\x8c\x88", b"GemFinder", b""):
        cands.append(("hmac_"+salt.hex(), hmac.new(salt, inp, hashlib.sha256).digest()))
    for a, d in cands:
        stats["hash_privs"] += 1
        if consider_priv(d, "hash:%s:%s"%(tag,a)):
            return
hash_inputs = {
  "flat_row": flat_row.encode(), "flat_col": flat_col.encode(),
  "flat_rowmir": flat_rowmir.encode(),
  "grey": meta["grey_sequence"].encode(),
  "d_all_row": digit_seqs["d_all_row"].encode(),
  "d_odd_row": digit_seqs["d_odd_row"].encode(),
  "hex_row": hex_seqs["h_row"].encode(),
  "order": meta["letter_order"].encode(),
  "post": open("/workspace/gemfinder/clues/post_2024-12-21.txt").read().encode(),
}
for tag, inp in hash_inputs.items():
    add_hash_privs(inp, tag)
    if HITS: break
print("hash done", stats["hash_privs"], "tokpass", stats["token_passes"], "ec", stats["ec_calls"])

# ---------- G1 direct base58 WIF windows (case-mapped) ----------
# map grid char -> base58 legal under several schemes, then slide 52-windows
def map_stream(s, lower_vw=False, zero_to_o=False, drop_illegal=True, lower_all=False):
    out = []
    for ch in s:
        c = ch
        if zero_to_o and c == '0':
            c = 'o'
        if lower_all and c.isalpha():
            c = c.lower()
        if lower_vw and c in 'VW':
            c = c.lower()
        if c not in C.B58SET:
            if drop_illegal:
                continue
            else:
                c = ''  # drop anyway
        if c:
            out.append(c)
    return "".join(out)

base_streams = {"row":flat_row, "col":flat_col, "rowmir":flat_rowmir, "rev":flat_rev}
schemes = [
  dict(zero_to_o=True, lower_vw=True),
  dict(zero_to_o=True, lower_all=True),
  dict(zero_to_o=True),
  dict(zero_to_o=True, lower_vw=True, lower_all=False),
]
t0=time.time()
for bname, bs in base_streams.items():
    for sc in schemes:
        ms = map_stream(bs, **sc)
        # contiguous + skip up to 6
        subs = [("N1", ms)] + [("N%d.o%d"%(n,o), ms[o::n]) for n in range(2,7) for o in range(n)]
        for subtag, sub in subs:
            for st in range(0, len(sub)-52+1):
                w = sub[st:st+52]
                if w[0] not in "KL":
                    continue
                stats["b58_windows"] += 1
                # cheap token prefilter then checksum then EC
                if not C.wif_has_token_twice(w):
                    continue
                stats["token_passes"] += 1
                if C.wif_candidate_matches(w):
                    HITS.append(("wif", w, "b58:%s:%s:%s:s%d"%(bname,sc,subtag,st)))
            if HITS: break
        if HITS: break
    if HITS: break
print("b58 done", stats["b58_windows"], "tokpass", stats["token_passes"], "ec", stats["ec_calls"], "t=%.1f"%(time.time()-t0))

print("STATS", json.dumps(stats))
print("HITS", HITS)
json.dump({"stats":stats,"hits":[h[2] for h in HITS]}, open("/workspace/gemfinder/clues/pass_next_summary.json","w"), indent=2)
if HITS:
    print("WRITING SOLUTION via check.py")
    h = HITS[0]
    cand = h[1] if h[0]=="wif" else None
    with open("/workspace/gemfinder/_hit.txt","w") as f:
        f.write(repr(HITS))
