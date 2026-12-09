#!/usr/bin/env python3
"""Gem Finder 9vw04 - item 34: shallow rainbow chains (depth 1..6) with DISTINCT per-column
reductions R_1..R_6, in the spirit of the author's Wikipedia rainbow-table diagram (2026-12-08).

Offline research only. Oracle = published compressed pubkey / hash160 in common_gf.
Any hit -> /workspace/gemfinder/SOLUTION.txt (mode 600, gitignored); the key is never printed.

Chain (plaintext start x_0 = S):
    for i = 1..L:   h_i = H(x_{i-1});   x_i = R_i(h_i)
Test every h_i and every x_i as a private scalar (BE and LE byte order, int mod n, reject 0).
Depths L = 1..6 are prefixes of one L=6 chain (R_i depends on column i only), so each
(start, H, family) builds one 6-step chain.

Reduction families (column i, 1-based):
  A  x_i = ((int_BE(h_i) + i) mod n) encoded as 32-byte BIG-endian
  B  x_i = ((int_BE(h_i) + i) mod n) encoded as 32-byte LITTLE-endian
  C  cyclic LEFT rotation of the 32 bytes of h_i by i BYTES: h_i[i:] + h_i[:i]
  D  hex-slice keyed by i: hx = h_i.hex() (64 chars); window (hx+hx)[i : i+64] (wrap), bytes.fromhex -> 32 bytes
     (odd i shifts by nibbles)
  E  Base58-slice keyed by i: b = b58encode(h_i); bb = b repeated until >= len(b)+52;
     window W = bb[i mod len(b) : +52] (52 chars); next plaintext x_i = W.encode('ascii').
     Tested: (e1) W as WIF candidate via common_gf.wif_candidate_matches (Base58Check);
             (e2) int value of base58-decode(W) mod n;
             (e3) W ascii bytes interpreted BE and LE as int mod n.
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
LOG = ROOT / "clues/pass_rainbow_depth16.json"
SOLUTION = ROOT / "SOLUTION.txt"
MAX_DEPTH = 6
EC_CAP = 200_000

# ---------------------------------------------------------------- starts
MASK36 = "******9vw04********************9vw04"
assert len(MASK36) == 36
STARTS = {
    "token": "9vw04",
    "address": C.TARGET,
    "helix": "10219675314392290314",
    "mask36": MASK36,
    # figure start words
    "fig_wikipedia": "wikipedia",
    "fig_abcdefgh": "abcdefgh",
    "fig_passwd": "passwd",
    "fig_pass_wd": "pass wd",
    "fig_password": "password",
    # figure endpoint words (optional starts)
    "fig_rootroot": "rootroot",
    "fig_myname": "myname",
    "fig_linux23": "linux23",
    "fig_secret": "secret",
    "fig_jimbo": "jimbo",
    "fig_bernie": "bernie",
    "fig_zurich": "zurich",
    "fig_culture": "culture",
    "fig_crypto": "crypto",
}
HASHES = {"sha256": C.sha256, "dsha256": C.dsha}
FAMILIES = ["A", "B", "C", "D", "E"]

# ---------------------------------------------------------------- bookkeeping
seen_scalar = set()      # canonical 32-byte BE scalars already EC-checked
seen_wif = set()
EC = 0                   # unique EC scalar checks
EC_RAW = 0               # EC checks before dedup
WIF_CHECKS = 0
WIF_CHECKSUM_VALID = 0
HITS = []                # tags only, never key material
WRITE_SOLUTION = True    # disabled during self-test


def b58_int(s: str):
    n = 0
    for ch in s:
        if ch not in C.B58SET:
            return None
        n = n * 58 + C.BASE58.index(ch)
    return n


def write_sol(kind, material, tag):
    if not WRITE_SOLUTION:
        HITS.append({"kind": kind, "tag": tag, "selftest": True})
        return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    HITS.append({"kind": kind, "tag": tag})


def ec_int(v: int, tag: str) -> bool:
    """EC-check scalar v mod n (reject 0)."""
    global EC, EC_RAW
    v %= N
    if v == 0:
        return False
    EC_RAW += 1
    k = v.to_bytes(32, "big")
    if k in seen_scalar:
        return False
    seen_scalar.add(k)
    EC += 1
    if C.priv_matches(k):
        write_sol("priv32hex", k.hex(), tag)
        return True
    return False


def test_bytes_be_le(b: bytes, tag: str):
    ec_int(int.from_bytes(b, "big"), tag + "|BE")
    ec_int(int.from_bytes(b, "little"), tag + "|LE")


# ---------------------------------------------------------------- reductions
def reduce_(fam: str, h: bytes, i: int) -> bytes:
    if fam == "A":
        return ((int.from_bytes(h, "big") + i) % N).to_bytes(32, "big")
    if fam == "B":
        return ((int.from_bytes(h, "big") + i) % N).to_bytes(32, "little")
    if fam == "C":
        k = i % 32
        return h[k:] + h[:k]
    if fam == "D":
        hx = h.hex()
        s = i % len(hx)
        return bytes.fromhex((hx + hx)[s:s + 64])
    if fam == "E":
        b = C.b58encode(h) or "1"
        bb = b
        while len(bb) < len(b) + 52:
            bb += b
        s = i % len(b)
        return bb[s:s + 52].encode("ascii")
    raise ValueError(fam)


def test_reduced(fam: str, x: bytes, tag: str):
    global WIF_CHECKS, WIF_CHECKSUM_VALID
    test_bytes_be_le(x, tag + "|x")
    if fam == "E":
        try:
            W = x.decode("ascii")
        except UnicodeDecodeError:
            return  # injected raw bytes in self-test only; BE/LE already tested above
        if W not in seen_wif:
            seen_wif.add(W)
            WIF_CHECKS += 1
            payload = C.b58check_valid(W)
            if payload is not None:
                WIF_CHECKSUM_VALID += 1
            if C.wif_candidate_matches(W):
                write_sol("wif", W, tag + "|x|wif")
        dv = b58_int(W)
        if dv is not None:
            ec_int(dv, tag + "|x|b58int")


def run_chain(start: bytes, hname: str, fam: str, inject=None):
    H = HASHES[hname]
    x = start
    for i in range(1, MAX_DEPTH + 1):
        h = H(x)
        if inject and inject[0] == i and inject[1] == "h":
            h = inject[2]
        tag = f"{fam}|{hname}|i{i}"
        test_bytes_be_le(h, tag + "|h")
        x = reduce_(fam, h, i)
        if inject and inject[0] == i and inject[1] == "x":
            x = inject[2]
        test_reduced(fam, x, tag)


# ---------------------------------------------------------------- SELF-TEST
# Plant a known scalar into one chain step (h at column 3, and x at column 2 of family E),
# temporarily point the oracle at that planted key's pubkey, and confirm detection.
WRITE_SOLUTION = False
planted = C.dsha(b"gemfinder-item34-rainbow-depth16-selftest")
ppk = PrivateKey(planted)
_real = (C.TARGET_PUB, C.TARGET_HASH160)
C.TARGET_PUB = ppk.public_key.format(compressed=True)
C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)

selftest = {}
# 1) planted scalar as h_3 in family A chain
before = len(HITS)
run_chain(b"9vw04", "sha256", "A", inject=(3, "h", planted))
selftest["planted_h3_familyA_detected"] = len(HITS) > before
# 2) planted scalar as reduced x_2 in family E chain (32 bytes planted -> treated as next plaintext)
seen_scalar.clear(); seen_wif.clear()  # reset dedup so each planted case is really checked
before = len(HITS)
run_chain(b"wikipedia", "dsha256", "E", inject=(2, "x", planted))
selftest["planted_x2_familyE_detected"] = len(HITS) > before
# 3) planted scalar little-endian encoded as reduced x_4 family C: LE interpretation must catch it
seen_scalar.clear(); seen_wif.clear()
before = len(HITS)
run_chain(b"helix", "sha256", "C", inject=(4, "x", planted[::-1]))
selftest["planted_x4_LE_familyC_detected"] = len(HITS) > before
# 4) planted WIF string as family E window
pw = C.priv_to_wif_c(planted)
seen_scalar.clear(); seen_wif.clear()
before = len(HITS)
run_chain(b"abcdefgh", "sha256", "E", inject=(1, "x", pw.encode()))
selftest["planted_wif_window_familyE_detected"] = len(HITS) > before
# 5) negative: unrelated random scalar is rejected by oracle
selftest["negative_random_rejected"] = not C.priv_matches(C.dsha(b"unrelated"))
# direct unit checks on reduction definitions
_h = C.sha256(b"unit")
selftest["C_rotation_is_byte_left_rotate"] = reduce_("C", _h, 3) == _h[3:] + _h[:3]
selftest["D_hexslice_i0_identity"] = reduce_("D", _h, 0) == _h
selftest["E_window_len_52"] = len(reduce_("E", _h, 1)) == 52

C.TARGET_PUB, C.TARGET_HASH160 = _real
selftest_hits = len(HITS)
HITS.clear()
seen_scalar.clear(); seen_wif.clear()
EC = EC_RAW = WIF_CHECKS = WIF_CHECKSUM_VALID = 0
WRITE_SOLUTION = True
SELFTEST_PASS = all(selftest.values())
print("SELF-TEST", "PASS" if SELFTEST_PASS else "FAIL", json.dumps(selftest))
if not SELFTEST_PASS:
    sys.exit(1)

# ---------------------------------------------------------------- MAIN SWEEP
per = {}
chains = 0
for sname, s in STARTS.items():
    for hname in HASHES:
        for fam in FAMILIES:
            e0, r0, w0, c0, h0 = EC, EC_RAW, WIF_CHECKS, WIF_CHECKSUM_VALID, len(HITS)
            run_chain(s.encode("utf-8"), hname, fam)
            chains += 1
            key = fam
            d = per.setdefault(key, {"chains": 0, "ec_unique": 0, "ec_raw": 0,
                                     "wif_checksum_checks": 0, "wif_checksum_valid": 0, "hits": 0})
            d["chains"] += 1
            d["ec_unique"] += EC - e0       # marginal unique (global dedup across families)
            d["ec_raw"] += EC_RAW - r0
            d["wif_checksum_checks"] += WIF_CHECKS - w0
            d["wif_checksum_valid"] += WIF_CHECKSUM_VALID - c0
            d["hits"] += len(HITS) - h0
            if EC > EC_CAP:
                raise SystemExit("EC cap exceeded")

sol_exists = SOLUTION.exists()
result = {
    "item": 34,
    "title": "Shallow rainbow chains depth 1..6 with distinct per-column reductions R_i (Wikipedia rainbow-table clue)",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "offline": True,
    "oracle": {"pubkey": C.TARGET_PUB.hex(), "hash160": C.TARGET_HASH160.hex()},
    "self_test": {"pass": SELFTEST_PASS, **selftest, "selftest_detections": selftest_hits},
    "starts": STARTS,
    "n_starts": len(STARTS),
    "hashes": list(HASHES),
    "depths": "L=1..6 (prefixes of one 6-step chain)",
    "reduction_families": {
        "A": "((int_BE(h)+i) mod n) as 32-byte BE",
        "B": "((int_BE(h)+i) mod n) as 32-byte LE",
        "C": "cyclic left rotation of h by i bytes",
        "D": "hex(h) cyclic window [i:i+64] -> bytes.fromhex (nibble shift for odd i)",
        "E": "base58(h) cyclic 52-char window from i mod len; WIF Base58Check + base58-int mod n + ascii BE/LE",
    },
    "tested_values": "every h_i and every reduced x_i, BE and LE byte order, int mod n, reject 0",
    "chains": chains,
    "per_family": per,
    "totals": {
        "ec_unique": EC,
        "ec_raw_before_dedup": EC_RAW,
        "wif_checksum_checks": WIF_CHECKS,
        "wif_checksum_valid": WIF_CHECKSUM_VALID,
        "hits": len(HITS),
    },
    "hit_tags": HITS,
    "solution_file_exists": sol_exists,
    "verdict": "HIT" if HITS else "DEAD (UNTESTED -> TESTED empty)",
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("chains", "per_family", "totals", "solution_file_exists", "verdict")}, indent=2))
