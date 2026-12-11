#!/usr/bin/env python3
"""HYP-010 (b): REVERSE rainbow-table lookup with MIXED distinct per-column reductions.

Clue (2026-12-08, @GemfinderOfX): the standard Wikipedia rainbow-table diagram shows
3 chains of alternating H (hash) and THREE DISTINCT reductions R1/R2/R3 — and the author
replied "Rainbow table my friend". Prior runs:
  - item 34 (pass_rainbow_depth16.py): FORWARD chains, each chain uses ONE reduction family
    across all columns (R_i parameterised by column i within a single family). TESTED empty.
  - HYP-010 (pass_hyp010_reverse_rainbow.py): reverse endpoint lookup, families A-E, artifact
    space X (post/ORDER/OMIT/helix/mask/figure words). TESTED empty. Did NOT include grid
    rows/columns as starts, and did NOT mix distinct reductions within one chain.

This pass adds the two genuinely-new, clue-grounded pieces:
  1. MIXED per-column reductions: column k uses R_{((k-1) mod 3)}, cycling the 3 DISTINCT
     reductions R1,R2,R3 within a single chain (the diagram's R1/R2/R3), not one family.
  2. Grid-artifact start/endpoint space: the 21 grid rows (letters & digits), the 25 grid
     columns (letters & digits), the per-row missing letters S I G F E D C A P N Q X L H K J
     M B O R Z (index (25-r) mod 26, verified 2026-12-11), plus the 9vw04 mask and token.

Reverse lookup: for each target hash H*, for each column position p where H* might sit,
candidate key = R_p(H*); EC-check it; then walk forward to the chain endpoint and look it up
in the endpoint table built from the starts; on a table hit, regenerate the chain from the
stored start and EC/WIF-check every intermediate. Every reduced value is also WIF-checked
(Base58Check validity) and matched against the mask ******9vw04********************9vw04.

Reductions (3 DISTINCT, the diagram's R1/R2/R3):
  R1  arithmetic : x = ((int_BE(h) + k) mod n) as 32-byte BE
  R2  structural : cyclic left byte-rotation of h by k bytes
  R3  base58/WIF : 52-char window of base58(h) from (k mod len) -> ascii WIF plaintext

Offline. Any hit -> /workspace/gemfinder/SOLUTION.txt (0600, gitignored). Keys never printed.
"""
from __future__ import annotations
import json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
from coincurve import PrivateKey

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
LOG = ROOT / "clues/pass_hyp010b_reverse_mixed.json"
SOLUTION = ROOT / "SOLUTION.txt"
MAX_L = 6
EC_CAP = 400_000
MASK36 = "******9vw04********************9vw04"
assert len(MASK36) == 36

seen_scalar: set[bytes] = set()
seen_wif: set[str] = set()
EC = EC_RAW = WIF_CHECKS = WIF_CHECKSUM_VALID = 0
N_REV_WALKS = N_TABLE_HITS = N_REGEN = 0
HITS: list[dict] = []
WRITE_SOLUTION = True

def write_sol(kind, material, tag):
    if not WRITE_SOLUTION:
        HITS.append({"kind": kind, "tag": tag, "selftest": True}); return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n"); f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600); HITS.append({"kind": kind, "tag": tag})

def ec_int(v: int, tag: str) -> bool:
    global EC, EC_RAW
    v %= N
    if v == 0: return False
    EC_RAW += 1
    k = v.to_bytes(32, "big")
    if k in seen_scalar: return False
    seen_scalar.add(k); EC += 1
    if C.priv_matches(k):
        write_sol("priv32hex", k.hex(), tag); return True
    return False

def test_bytes(b: bytes, tag: str):
    if not b: return
    if len(b) >= 32:
        ec_int(int.from_bytes(b[:32], "big"), tag + "|BE32")
        ec_int(int.from_bytes(b[:32], "little"), tag + "|LE32")
        if len(b) > 32:
            ec_int(int.from_bytes(b[-32:], "big"), tag + "|BEtail")
    else:
        ec_int(int.from_bytes(b, "big"), tag + "|BE")
        ec_int(int.from_bytes(b, "little"), tag + "|LE")

def b58_int(s: str):
    n = 0
    for ch in s:
        if ch not in C.B58SET: return None
        n = n * 58 + C.BASE58.index(ch)
    return n

def mask_match(W: str) -> bool:
    if len(W) != len(MASK36): return False
    for a, b in zip(W, MASK36):
        if b != "*" and a != b: return False
    return True

def check_wif_str(W: str, tag: str):
    global WIF_CHECKS, WIF_CHECKSUM_VALID
    if W in seen_wif: return
    seen_wif.add(W); WIF_CHECKS += 1
    if mask_match(W):
        HITS.append({"kind": "mask_window_match", "tag": tag + "|MASK"})
    if C.b58check_valid(W) is not None:
        WIF_CHECKSUM_VALID += 1
    if C.wif_candidate_matches(W):
        write_sol("wif", W, tag + "|wif")

# ---- 3 DISTINCT reductions R1,R2,R3 ; column k picks R_{(k-1)%3}
def R(idx: int, h: bytes, k: int) -> bytes:
    if idx == 0:   # R1 arithmetic
        return ((int.from_bytes(h, "big") + k) % N).to_bytes(32, "big")
    if idx == 1:   # R2 byte rotation
        r = k % 32
        return h[r:] + h[:r]
    # R3 base58/WIF 52-window
    b = C.b58encode(h) or "1"
    bb = b
    while len(bb) < len(b) + 52: bb += b
    s = k % len(b)
    return bb[s:s + 52].encode("ascii")

RED_NAMES = {0: "R1_arith", 1: "R2_rot", 2: "R3_b58wif"}

def test_reduced(idx: int, x: bytes, tag: str):
    test_bytes(x, tag + "|x")
    if idx == 2:
        try: W = x.decode("ascii")
        except UnicodeDecodeError: return
        check_wif_str(W, tag)
        dv = b58_int(W)
        if dv is not None: ec_int(dv, tag + "|b58int")

ORDERINGS = {"fwd": (0, 1, 2), "rev": (2, 1, 0)}

def red_for_col(order, k):  # k is 1-based column
    return order[(k - 1) % 3]

def run_chain(start: bytes, H, order, inject=None):
    """forward mixed chain; test every h and reduced x; return final reduced value (endpoint)."""
    x = start; endpoint = start
    for k in range(1, MAX_L + 1):
        h = H(x)
        if inject and inject[0] == k and inject[1] == "h": h = inject[2]
        idx = red_for_col(order, k)
        tag = f"{RED_NAMES[idx]}|c{k}"
        test_bytes(h, tag + "|h")
        x = R(idx, h, k)
        if inject and inject[0] == k and inject[1] == "x": x = inject[2]
        test_reduced(idx, x, tag)
        endpoint = x
    return endpoint

def endpoint_key(x: bytes) -> bytes:
    return C.sha256(b"EP|" + x)

# -------------------------------------------------- SELF-TEST
WRITE_SOLUTION = False
planted = C.dsha(b"hyp010b-reverse-mixed-selftest")
ppk = PrivateKey(planted)
_real = (C.TARGET_PUB, C.TARGET_HASH160)
C.TARGET_PUB = ppk.public_key.format(compressed=True)
C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
st = {}
before = len(HITS)
run_chain(b"9vw04", C.sha256, ORDERINGS["fwd"], inject=(2, "h", planted))
st["planted_h_col2_detected"] = len(HITS) > before
seen_scalar.clear(); seen_wif.clear()
before = len(HITS)
run_chain(b"row", C.dsha, ORDERINGS["rev"], inject=(3, "x", planted))
st["planted_x_col3_detected"] = len(HITS) > before
seen_scalar.clear(); seen_wif.clear()
before = len(HITS)
pw = C.priv_to_wif_c(planted)
run_chain(b"wif", C.sha256, ORDERINGS["fwd"], inject=(3, "x", pw.encode()))
st["planted_wif_detected"] = len(HITS) > before
# mask self-test
st["mask_match_pos"] = mask_match("AAAAAA9vw04AAAAAAAAAAAAAAAAAAAA9vw04")
st["mask_match_neg"] = not mask_match("AAAAAA9vw04AAAAAAAAAAAAAAAAAAAAXXXXX")
_h = C.sha256(b"u")
st["R2_is_rotate"] = R(1, _h, 3) == _h[3:] + _h[:3]
st["R3_len52"] = len(R(2, _h, 1)) == 52
st["neg_random_rejected"] = not C.priv_matches(C.dsha(b"nope"))
C.TARGET_PUB, C.TARGET_HASH160 = _real
selftest_hits = len(HITS); HITS.clear()
seen_scalar.clear(); seen_wif.clear()
EC = EC_RAW = WIF_CHECKS = WIF_CHECKSUM_VALID = 0
WRITE_SOLUTION = True
SELFTEST_PASS = all(st.values())
print("SELF-TEST", "PASS" if SELFTEST_PASS else "FAIL", json.dumps(st))
if not SELFTEST_PASS: sys.exit(1)

# -------------------------------------------------- build starts from grid artifacts
rows, _cols, _meta = C.load_grid()
letters = [[r[i] for i in range(0, 50, 2)] for r in rows]   # 21 x 25 letters
digits  = [[r[i] for i in range(1, 50, 2)] for r in rows]   # 21 x 25 digits
ncol = len(letters[0])
col_letters = [[letters[r][c] for r in range(len(letters))] for c in range(ncol)]
col_digits  = [[digits[r][c]  for r in range(len(digits))]  for c in range(ncol)]

STARTS: dict[str, bytes] = {}
def add(name, s):
    if isinstance(s, str): s = s.encode("utf-8")
    STARTS.setdefault(name, s)

for r in range(len(letters)):
    add(f"row{r}_letters", "".join(letters[r]))
    add(f"row{r}_digits", "".join(digits[r]))
for c in range(ncol):
    add(f"col{c}_letters", "".join(col_letters[c]))
    add(f"col{c}_digits", "".join(col_digits[c]))
# per-row missing letters (index (25-r) mod 26 in ORDER), verified today
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
MISSING = "".join(ORDER[(25 - r) % 26] for r in range(21))   # SIGFEDCAPNQXLHKJMBORZ
add("missing_letters", MISSING)
for r in range(21):
    add(f"missing_r{r}", ORDER[(25 - r) % 26])
add("mask36", MASK36)
add("token", "9vw04")
add("token_o", "9vwo4"); add("token_O", "9vwO4")
add("ORDER", ORDER)
add("address", C.TARGET)
add("hash160_hex", C.TARGET_HASH160.hex())
add("pub_hex", C.TARGET_PUB.hex())
# whole-grid letters / digits streams
add("grid_all_letters", "".join("".join(letters[r]) for r in range(len(letters))))
add("grid_all_digits", "".join("".join(digits[r]) for r in range(len(digits))))

HASHES = {"sha256": C.sha256, "dsha256": C.dsha}

# -------------------------------------------------- build endpoint tables (forward) + check intermediates
tables = {}  # (hname, oname) -> {endpoint_key: start_name}
for hname, H in HASHES.items():
    for oname, order in ORDERINGS.items():
        tbl = {}
        for sname, s in STARTS.items():
            ep = run_chain(s, H, order)
            tbl[endpoint_key(ep)] = sname
            if EC > EC_CAP: raise SystemExit("EC cap")
        tables[(hname, oname)] = tbl

# -------------------------------------------------- reverse lookup from target hashes
Hstars = {
    "HASH160": C.TARGET_HASH160,
    "sha256_pub": C.sha256(C.TARGET_PUB),
    "sha256_h160": C.sha256(C.TARGET_HASH160),
    "dsha_pub": C.dsha(C.TARGET_PUB),
    "pub32": C.TARGET_PUB[1:],       # x-coordinate
}
# pad H* to 32 bytes for reductions that need 32-byte input
def pad32(b: bytes) -> bytes:
    if len(b) >= 32: return b[:32]
    return b + b"\x00" * (32 - len(b))

for tname, Hraw in Hstars.items():
    Hstar = pad32(Hraw)
    for hname, H in HASHES.items():
        for oname, order in ORDERINGS.items():
            tbl = tables[(hname, oname)]
            for p in range(1, MAX_L + 1):   # assume H* is the hash at column p
                idx = red_for_col(order, p)
                xcand = R(idx, Hstar, p)
                N_REV_WALKS += 1
                test_reduced(idx, xcand, f"REV|{tname}|{hname}|{oname}|p{p}")
                # walk forward from xcand to endpoint
                x = xcand
                for k in range(p + 1, MAX_L + 1):
                    hk = H(x)
                    test_bytes(hk, f"REV|{tname}|{hname}|{oname}|p{p}|k{k}|h")
                    idx2 = red_for_col(order, k)
                    x = R(idx2, hk, k)
                    test_reduced(idx2, x, f"REV|{tname}|{hname}|{oname}|p{p}|k{k}")
                ekey = endpoint_key(x)
                if ekey in tbl:
                    N_TABLE_HITS += 1
                    # regenerate from stored start and re-check all intermediates
                    N_REGEN += 1
                    run_chain(STARTS[tbl[ekey]], H, order)
                if EC > EC_CAP: raise SystemExit("EC cap")

sol_exists = SOLUTION.exists() and SOLUTION.stat().st_size > 0
mask_hits = [h for h in HITS if h.get("kind") == "mask_window_match"]
result = {
    "hyp": "HYP-010b",
    "title": "Reverse rainbow-table lookup, MIXED distinct per-column reductions R1/R2/R3, grid-artifact starts",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "offline": True,
    "self_test": {"pass": SELFTEST_PASS, **st, "selftest_detections": selftest_hits},
    "reductions": {"R1": "arith (int_BE(h)+k) mod n BE32", "R2": "byte left-rotate by k",
                   "R3": "base58(h) 52-char window from k mod len -> WIF plaintext"},
    "orderings": {k: list(v) for k, v in ORDERINGS.items()},
    "n_starts": len(STARTS),
    "start_names_sample": sorted(STARTS)[:20],
    "hashes": list(HASHES),
    "depth": MAX_L,
    "target_hashes": {k: v.hex() for k, v in Hstars.items()},
    "n_reverse_walks": N_REV_WALKS,
    "n_table_hits": N_TABLE_HITS,
    "n_regenerations": N_REGEN,
    "mask_window_matches": len(mask_hits),
    "totals": {"ec_unique": EC, "ec_raw": EC_RAW, "wif_checksum_checks": WIF_CHECKS,
               "wif_checksum_valid": WIF_CHECKSUM_VALID, "hits": len(HITS)},
    "hit_tags": HITS,
    "solution_file_nonempty": sol_exists,
    "verdict": "HIT" if (sol_exists or any(h.get("kind") in ("priv32hex", "wif") for h in HITS))
               else "MISS — reverse mixed-reduction lookup over grid artifacts produced 0 key/WIF matches",
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("n_starts", "n_reverse_walks", "n_table_hits",
      "n_regenerations", "mask_window_matches", "totals", "solution_file_nonempty", "verdict")}, indent=2))
