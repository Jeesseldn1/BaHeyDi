#!/usr/bin/env python3
"""Gem Finder 9vw04 - five untested/light families (offline structure research).

 29) Fixed-interval skip cipher (every Nth) over flat grid streams.
 30) BSGS / fixed-geometry lattice walk (incl (1,+3),(1,+4)).
 31) De-rainbowed colour filter -> brainwallet passphrase + WIF scan.
 32) 9vw04-as-literal-zero dual embed into 52-char WIF skeletons.
 33) Mirror reads (hflip/vflip/180) in many orders.

Offline oracle = published pubkey/hash160 in common_gf. Any hit -> SOLUTION.txt (600), never printed.
Char+colour from clues/grid_meta.json only.
"""
from __future__ import annotations
import json, os, sys, itertools
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
SOLUTION = ROOT / "SOLUTION.txt"
LOG = ROOT / "clues/pass_five_families.json"
B58 = C.BASE58
B58SET = C.B58SET

rows, cols, meta = C.load_grid()
R, CC = 21, 50
P = 25
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"

# grey-O letter slot normalisation (stored '0' but is letter O)
def is_grey_O(r, j):
    return (j % 2 == 0) and cols[r][j] == "grey" and rows[r][j] == "0"

def char_at(r, j):
    return "O" if is_grey_O(r, j) else rows[r][j]

def letter(r, p):  # pair p letter
    return char_at(r, 2*p)
def digit(r, p):
    return rows[r][2*p+1]
def pcolour(r, p):
    return cols[r][2*p]

# ---------------- global dedup + hit handling ----------------
seen_priv = set()
seen_wif = set()
HIT = False
hit_info = None
ck_examples = []
EC = 0  # total EC checks

def write_sol(kind, material, tag):
    global HIT, hit_info
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    HIT = True
    hit_info = {"kind": kind, "tag": tag}

def ec_priv(priv32: bytes, tag: str):
    global EC
    v = int.from_bytes(priv32, "big")
    if not (1 <= v < N) or priv32 in seen_priv:
        return
    seen_priv.add(priv32)
    EC += 1
    if C.priv_matches(priv32):
        write_sol("priv32hex", priv32.hex(), tag)

AFFIX = [("", ""), ("9vw04|", ""), ("", "|9vw04")]
def hash_scalars(stream: str, tag: str):
    for pre, suf in AFFIX:
        b = (pre + stream + suf).encode()
        for hf, hn in ((C.sha256, "s"), (C.dsha, "d")):
            h = hf(b)
            for endian in ("big", "little"):
                v = int.from_bytes(h, endian) % N
                if v:
                    ec_priv(v.to_bytes(32, "big"), f"{tag}|{hn}|{endian}|a{pre}{suf}")

def wif_scan(s: str, tag: str):
    global EC
    cnt = {"win": 0, "ck": 0}
    for L in (51, 52):
        if len(s) < L:
            continue
        for i in range(len(s) - L + 1):
            w = s[i:i+L]
            if L == 51 and w[0] != "5":
                continue
            if L == 52 and w[0] not in "KL":
                continue
            if not all(ch in B58SET for ch in w):
                continue
            if w in seen_wif:
                continue
            seen_wif.add(w)
            cnt["win"] += 1
            pl = C.b58check_valid(w)
            if pl is None:
                continue
            cnt["ck"] += 1
            ck_examples.append({"tag": tag, "len": L})
            EC += 1
            if C.wif_candidate_matches(w):
                write_sol("wif", w, tag)
    return cnt

def process(stream: str, tag: str, stats):
    stats["streams"] += 1
    c = wif_scan(stream, tag)
    stats["wif_windows"] += c["win"]
    stats["checksum_valid"] += c["ck"]
    before = EC
    hash_scalars(stream, tag)
    stats["ec"] = stats.get("ec", 0) + (EC - before) + c["ck"]

def new_stats():
    return {"streams": 0, "wif_windows": 0, "checksum_valid": 0, "ec": 0}

# ======================= SELF-TEST =======================
# plant a known WIF + its scalar into streams, confirm verifier fires.
from coincurve import PrivateKey
test_priv = C.dsha(b"gemfinder-selftest-seed")
tpk = PrivateKey(test_priv)
# override target temporarily
_real_pub, _real_h160 = C.TARGET_PUB, C.TARGET_HASH160
C.TARGET_PUB = tpk.public_key.format(compressed=True)
C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
test_wif = C.priv_to_wif_c(test_priv)
selftest = {"wif_ok": False, "priv_ok": False}
# wif window test
seen_wif.clear()
assert C.wif_candidate_matches(test_wif)
selftest["wif_ok"] = True
assert C.priv_matches(test_priv)
selftest["priv_ok"] = True
# confirm negative on random
assert not C.priv_matches(C.dsha(b"wrong"))
# restore
C.TARGET_PUB, C.TARGET_HASH160 = _real_pub, _real_h160
seen_priv.clear(); seen_wif.clear()
SELFTEST_PASS = selftest["wif_ok"] and selftest["priv_ok"]

# ======================= FLAT STREAMS =======================
flat1050 = "".join(char_at(r, j) for r in range(R) for j in range(CC))
letters525 = "".join(letter(r, p) for r in range(R) for p in range(P))
digits525 = "".join(digit(r, p) for r in range(R) for p in range(P))

# ======================= FAMILY 29: skip cipher =======================
F29 = new_stats()
for base, bname in ((flat1050, "flat1050"), (letters525, "letters525"), (digits525, "digits525")):
    for Nn in range(2, 51):
        for off in range(Nn):
            sub = base[off::Nn]
            if len(sub) < 1:
                continue
            process(sub, f"skip|{bname}|N{Nn}|o{off}", F29)
            process(sub[::-1], f"skip|{bname}|N{Nn}|o{off}|rev", F29)

# ======================= FAMILY 30: lattice walk =======================
F30 = new_stats()
STEPS = [(1,1),(1,2),(1,3),(1,4),(1,-3),(1,-4),(0,3),(0,4),(3,0),(4,0)]
starts = [(0,0),(0,P-1),(R-1,0),(R-1,P-1),(R//2,P//2)] + [(0,c) for c in range(P)]
starts = list(dict.fromkeys(starts))
for (dr, dc) in STEPS:
    for (sr, sc) in starts:
        r, c = sr, sc
        seen_cells = set()
        lets, digs, idxs = [], [], []
        while (r, c) not in seen_cells:
            seen_cells.add((r, c))
            lets.append(letter(r, c))
            digs.append(digit(r, c))
            idxs.append(ORDER[(c - r) % 26])
            r = (r + dr) % R
            c = (c + dc) % P
        tagb = f"walk|d{dr}_{dc}|s{sr}_{sc}"
        for nm, seq in (("let", "".join(lets)), ("dig", "".join(digs)), ("idx", "".join(idxs))):
            process(seq, f"{tagb}|{nm}", F30)
            process(seq[::-1], f"{tagb}|{nm}|rev", F30)

# ======================= FAMILY 31: de-rainbow brainwallet =======================
F31 = new_stats()
RAINBOW = {"blue", "grey", "purple"}
# keep only white/pink pairs (letter-slot colour white)
def derainbow_streams():
    out = {}
    kept = [(r, p) for r in range(R) for p in range(P) if pcolour(r, p) not in RAINBOW]
    keptc = [(r, p) for p in range(P) for r in range(R) if pcolour(r, p) not in RAINBOW]
    for oname, cells in (("rowmajor", kept), ("colmajor", keptc)):
        L = "".join(letter(r, p) for r, p in cells)
        D = "".join(digit(r, p) for r, p in cells)
        LD = "".join(letter(r, p) + digit(r, p) for r, p in cells)
        out[f"{oname}|letters"] = L
        out[f"{oname}|digits"] = D
        out[f"{oname}|letterdigit"] = LD
    return out

dr_streams = derainbow_streams()
brain_variants = []
for name, s in dr_streams.items():
    for rev in ("", "|rev"):
        ss = s[::-1] if rev else s
        brain_variants.append((f"derb|{name}{rev}", ss))

def brain_hash(passphrase: str, tag: str):
    # sha256 / dsha256 as scalar directly, plus brainwallet variants
    for mod, variant in ((passphrase, "raw"),
                          (passphrase.lower(), "lower"),
                          (passphrase.replace(" ", ""), "nospace"),
                          ("brain" + passphrase, "brainpre"),
                          (passphrase + "brain", "brainsuf")):
        b = mod.encode()
        ec_priv(C.sha256(b), f"{tag}|{variant}|sha")
        ec_priv(C.dsha(b), f"{tag}|{variant}|dsha")

for tag, s in brain_variants:
    F31["streams"] += 1
    before = EC
    brain_hash(s, tag)
    hash_scalars(s, tag)  # also affix+endian
    c = wif_scan(s, tag)
    F31["wif_windows"] += c["win"]; F31["checksum_valid"] += c["ck"]
    F31["ec"] += (EC - before)

# ======================= FAMILY 32: 9vw04 dual-literal embed =======================
# Base58 alphabet EXCLUDES 0, O, I, l. The literal token "9vw04" contains '0', and the
# variant "9vwO4" contains 'O' -> NEITHER can ever appear in a valid Base58Check WIF.
# So the only Base58-admissible rendering of the token (treating the zero as its base58
# glyph) is "9vwo4". We embed that at two non-overlapping positions, fill the rest from
# base58-filtered trusted streams, and brute a <=3-char wildcard budget. Checksum then EC.
F32 = new_stats()
RAW_TOKENS = ["9vw04", "9vwO4", "9vwo4"]
B58_TOKENS = [t for t in RAW_TOKENS if all(ch in B58SET for ch in t)]  # -> only 9vwo4
helix = "10219675314392290314"
def b58only(s):
    return "".join(ch for ch in s if ch in B58SET)
fillers = {"flat": b58only(flat1050), "letters": b58only(letters525),
           "digits": b58only(digits525), "helix": b58only(helix)}
MAXWILD = 3
WILD_CAP = 3000000           # hard cap on b58check tests for this family
embed_count = 0
embed_ec_start = EC
checksum_tests = 0
capped = False
import random
random.seed(1337)
B58LIST = list(B58)
for tok in B58_TOKENS:
    for prefix in ("K", "L", "5"):
        plen = 52 if prefix in "KL" else 51
        pos_pool = [(a, b) for a, b in itertools.combinations(range(1, plen - 5 + 1), 2)
                    if b >= a + 5]
        for fname, fs in fillers.items():
            free = plen - 1 - 10          # slots to fill after prefix + 2 tokens
            if free <= 0:
                continue
            # choose how many wildcard slots (0..3); fill rest from filler window
            for nwild in range(0, MAXWILD + 1):
                fill_from_stream = free - nwild
                if fill_from_stream < 0:
                    continue
                src = fs if len(fs) >= fill_from_stream else (fs * (fill_from_stream // max(1, len(fs)) + 2))
                if len(src) < fill_from_stream:
                    continue
                offstep = max(1, len(src) // 12)
                for foff in range(0, max(1, len(src) - fill_from_stream + 1), offstep):
                    fillchars = src[foff:foff + fill_from_stream]
                    for (a, b) in pos_pool[::max(1, len(pos_pool)//8)]:
                        # free slot indices (not prefix, not token)
                        skel = [None] * plen
                        skel[0] = prefix
                        for i in range(5):
                            skel[a + i] = tok[i]; skel[b + i] = tok[i]
                        free_idx = [i for i in range(plen) if skel[i] is None]
                        wild_idx = set(random.sample(free_idx, nwild)) if nwild else set()
                        fi = 0
                        base = skel[:]
                        for i in free_idx:
                            if i in wild_idx:
                                continue
                            base[i] = fillchars[fi]; fi += 1
                        # brute wildcard combos
                        wlist = sorted(wild_idx)
                        for combo in itertools.product(B58LIST, repeat=nwild):
                            cand_l = base[:]
                            for idx, ch in zip(wlist, combo):
                                cand_l[idx] = ch
                            cand = "".join(cand_l)
                            embed_count += 1
                            checksum_tests += 1
                            pl = C.b58check_valid(cand)
                            if pl is not None:
                                EC += 1
                                F32["checksum_valid"] += 1
                                if C.wif_candidate_matches(cand):
                                    write_sol("wif", cand, f"embed|{fname}|{tok}|{prefix}|{a}_{b}")
                            if checksum_tests > WILD_CAP:
                                capped = True; break
                        if capped: break
                    if capped: break
                if capped: break
            if capped: break
        if capped: break
    if capped: break
F32["streams"] = embed_count
F32["skeletons_tested"] = embed_count
F32["ec"] = EC - embed_ec_start + F32["checksum_valid"]
F32["capped"] = capped
F32["note"] = ("literal 9vw04 (has '0') and 9vwO4 (has 'O') are impossible in any valid "
               "Base58 WIF; only base58-safe rendering 9vwo4 was embeddable")

# ======================= FAMILY 33: mirror reads =======================
F33 = new_stats()
# work on char matrix 21x50, letter matrix 21x25, digit matrix 21x25
char_m = [[char_at(r, j) for j in range(CC)] for r in range(R)]
let_m = [[letter(r, p) for p in range(P)] for r in range(R)]
dig_m = [[digit(r, p) for p in range(P)] for r in range(R)]

def hflip(m): return [row[::-1] for row in m]
def vflip(m): return m[::-1]
def rot180(m): return [row[::-1] for row in m[::-1]]

# spiral orders reused from pass_spiral_colourdigit
DIRS = {"R": (0, 1), "D": (1, 0), "L": (0, -1), "U": (-1, 0)}
TURN = {"cw": {"R": "D", "D": "L", "L": "U", "U": "R"},
        "ccw": {"R": "U", "U": "L", "L": "D", "D": "R"}}
START_DIR = {("TL","cw"):"R",("TL","ccw"):"D",("TR","cw"):"D",("TR","ccw"):"L",
             ("BR","cw"):"L",("BR","ccw"):"U",("BL","cw"):"U",("BL","ccw"):"R"}
def spiral(H, W, corner, sense):
    start = {"TL":(0,0),"TR":(0,W-1),"BR":(H-1,W-1),"BL":(H-1,0)}[corner]
    d = START_DIR[(corner, sense)]
    seen = [[False]*W for _ in range(H)]
    r, c = start; out = []
    while True:
        out.append((r, c)); seen[r][c] = True
        for _ in range(2):
            dr, dc = DIRS[d]; nr, nc = r+dr, c+dc
            if 0 <= nr < H and 0 <= nc < W and not seen[nr][nc]:
                r, c = nr, nc; break
            d = TURN[sense][d]
        else:
            break
    return out
def all_orders(H, W):
    res = {"rowmajor": [(r, c) for r in range(H) for c in range(W)],
           "colmajor": [(r, c) for c in range(W) for r in range(H)]}
    for corner in ("TL","TR","BR","BL"):
        for sense in ("cw","ccw"):
            path = spiral(H, W, corner, sense)
            res[f"sp_{corner}_{sense}_out"] = path
            res[f"sp_{corner}_{sense}_in"] = path[::-1]
    return res

for mname, mfun in (("hflip", hflip), ("vflip", vflip), ("rot180", rot180)):
    for grid_name, grid, Wd in (("chars", char_m, CC), ("letters", let_m, P), ("digits", dig_m, P)):
        g = mfun(grid)
        orders = all_orders(R, Wd)
        for oname, path in orders.items():
            s = "".join(g[r][c] for r, c in path)
            process(s, f"mirror|{mname}|{grid_name}|{oname}", F33)
            process(s[::-1], f"mirror|{mname}|{grid_name}|{oname}|rev", F33)

# ======================= OUTPUT =======================
now = datetime.now(ZoneInfo("Asia/Singapore")).isoformat()
out = {
    "generated": now,
    "self_test": {"pass": SELFTEST_PASS, **selftest},
    "oracle": {"pubkey": C.TARGET_PUB.hex(), "addr": C.TARGET},
    "families": {
        "29_skip_cipher": F29,
        "30_lattice_walk": F30,
        "31_derainbow_brainwallet": F31,
        "32_9vw04_dual_embed": F32,
        "33_mirror_reads": F33,
    },
    "total_ec_checks": EC,
    "unique_privs": len(seen_priv),
    "unique_wif_windows": len(seen_wif),
    "checksum_valid_total": len(ck_examples),
    "hit": HIT,
    "hit_info": hit_info,
    "solution_written": SOLUTION.exists() and HIT,
}
LOG.write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=1))
