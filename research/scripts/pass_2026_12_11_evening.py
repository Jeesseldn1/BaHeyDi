#!/usr/bin/env python3
"""Evening 2026-12-11 Gem Finder push: digit-lag generator reverse, missing-slot WIF
anchor, two-token mask XOR mixes, shallow rainbow of 9vw04 WIF patterns.

Does NOT redo HYP-034..039 / case rules / Claude BSGS-as-sole. Offline.
Hits -> SOLUTION.txt chmod 600. Never print secrets.
"""
from __future__ import annotations
import hashlib, itertools, json, os, sys, time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
from coincurve import PrivateKey

sys.path.insert(0, "/workspace/gemfinder/tools")
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon

ROOT = Path("/workspace/gemfinder")
SOLUTION = ROOT / "SOLUTION.txt"
OUT_DIR = ROOT / "research/legend_2026-12-11"
OUT_DIR.mkdir(parents=True, exist_ok=True)
REPORT_JSON = OUT_DIR / "pass_2026_12_11_evening.json"
NR, NC = 21, 25
ORDER = canon.order()
BASE58 = C.BASE58
B58SET = C.B58SET
N = C.N_ORDER
TZ = ZoneInfo("Asia/Singapore")

LETTERS = canon.letters()
DIGITS = np.array(canon.digits(), dtype=np.int64)
LI = np.array([[ORDER.index(LETTERS[r][c]) for c in range(NC)] for r in range(NR)], dtype=np.int64)
MISSING = "".join(ORDER[(25 - r) % 26] for r in range(NR))  # SIGFEDCAPNQXLHKJMBORZ
MISSING_IDX = [ORDER.index(ch) for ch in MISSING]
MISSING_DIGIT_CANDS = list(range(10))  # no digit at missing slot; we may invent

seen: set[bytes] = set()
STATS = {
    "ec": 0, "ec_raw": 0, "wif_cand": 0, "wif_valid": 0,
    "mask36": 0, "tok": 0, "streams": 0, "rainbow_built": 0,
    "lcg_best": None, "lfsr_best": None, "rowseed_best": None,
    "families": {},
}
HITS: list[dict] = []
WRITE = True
T0 = time.time()


def write_sol(kind: str, material: str, tag: str):
    if not WRITE:
        HITS.append({"kind": kind, "tag": tag, "selftest": True})
        return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    HITS.append({"kind": kind, "tag": tag})


def ec_check(tag: str, k32: bytes) -> bool:
    STATS["ec_raw"] += 1
    if len(k32) != 32:
        return False
    if k32 in seen:
        return False
    seen.add(k32)
    STATS["ec"] += 1
    v = int.from_bytes(k32, "big")
    if not (1 <= v < N):
        return False
    if C.priv_matches(k32):
        write_sol("priv32hex", k32.hex(), tag)
        return True
    return False


def try_bytes_as_key(tag: str, b: bytes):
    if len(b) >= 32:
        for i in range(0, len(b) - 31, 1 if len(b) < 64 else 8):
            ec_check(tag + f"|slice{i}", b[i:i + 32])
    ec_check(tag + "|sha", C.sha256(b))
    ec_check(tag + "|dsha", C.dsha(b))
    # pad/trunc
    if len(b) < 32:
        ec_check(tag + "|pad0", b.ljust(32, b"\x00"))
        ec_check(tag + "|padr", b.rjust(32, b"\x00"))


def try_stream(tag: str, s: str):
    STATS["streams"] += 1
    b = s.encode()
    try_bytes_as_key(tag, b)
    try_bytes_as_key(tag + "|pipe", b"9vw04|" + b)
    # also scan for WIF windows
    scan_wif_windows(s, tag)


def scan_wif_windows(s: str, tag: str):
    # replace digit 0 with o for Base58 scan (author: 0 appears as is — also keep raw)
    for variant, label in ((s, "raw"), (s.replace("0", "o"), "0to_o"), (s.replace("O", "0").replace("0", "o"), "Onorm")):
        t = variant
        n = len(t)
        i = 0
        while i < n:
            if t[i] in B58SET:
                j = i
                while j < n and t[j] in B58SET:
                    j += 1
                for stt in range(i, max(i, j - 50)):
                    for L, okc in ((52, "KL"), (51, "5")):
                        if t[stt] in okc and stt + L <= j:
                            STATS["wif_cand"] += 1
                            w = t[stt:stt + L]
                            payload = C.b58check_valid(w)
                            if payload is not None:
                                STATS["wif_valid"] += 1
                                if C.wif_candidate_matches(w):
                                    write_sol("wif", w, tag + f"|wif|{label}")
                i = j
            else:
                i += 1
        # token / mask count
        cu = t.upper().replace("O", "0")
        pos = [i for i in range(len(cu) - 4) if cu[i:i + 5] == "9VW04"]
        STATS["tok"] += len(pos)
        STATS["mask36"] += sum(1 for p in pos if (p + 25) in pos and p >= 6)


def fam(name: str):
    if name not in STATS["families"]:
        STATS["families"][name] = {"ec0": STATS["ec"], "wif0": STATS["wif_cand"], "streams0": STATS["streams"]}
    return name


def fam_end(name: str):
    f = STATS["families"][name]
    f["ec"] = STATS["ec"] - f.pop("ec0")
    f["wif_cand"] = STATS["wif_cand"] - f.pop("wif0")
    f["streams"] = STATS["streams"] - f.pop("streams0")
    f["hits"] = [h for h in HITS if name in h.get("tag", "")]


# ---------------------------------------------------------------------------
# 1. Digit-lag generator reverse
# ---------------------------------------------------------------------------
def score_pred(pred: np.ndarray) -> float:
    """Fraction of cells where pred matches DIGITS (all 525)."""
    return float(np.mean(pred == DIGITS))


def fit_lcg_family():
    """digit[r,c] = (a*state + b) mod 10; state advances with (r,c).
    Try several state encodings and small (a,b,seed) grids.
    Maximize agreement; if >>10%, use state as keystream.
    """
    fam("digit_lcg")
    best = {"acc": 0.0, "params": None, "pred": None}
    # state encodings: linear index, row-major with stride, col-major, with lag-28/29 steps
    encodings = {
        "rm": lambda r, c: 25 * r + c,
        "cm": lambda r, c: 21 * c + r,
        "lag28": lambda r, c: (25 * r + c) * 28,  # step like lag
        "lag29": lambda r, c: (25 * r + c) * 29,
        "r_c": lambda r, c: 31 * r + 17 * c,
        "r3c4": lambda r, c: 3 * r + 4 * c,  # matches lag offsets
        "r1c3": lambda r, c: r + 3 * c,
        "r1c4": lambda r, c: r + 4 * c,
    }
    # Small LCG param grid (mod M then mod 10). M in {10, 100, 256, 1000, 2**16, 2**31-1-ish truncated}
    # For mod 10 output we can just do (a*s+b) % 10 directly with a,b in 0..9 and seed 0..9,
    # but also try larger moduli truncated.
    candidates = []
    # Pure mod-10 LCG on state
    for enc_name, enc in encodings.items():
        for a in range(10):
            for b in range(10):
                for seed in range(10):
                    pred = np.zeros((NR, NC), dtype=np.int64)
                    for r in range(NR):
                        for c in range(NC):
                            s = (seed + enc(r, c)) % 10
                            pred[r, c] = (a * s + b) % 10
                    acc = score_pred(pred)
                    if acc > best["acc"]:
                        best = {"acc": acc, "params": ("mod10", enc_name, a, b, seed), "pred": pred.copy()}
                    if acc >= 0.18:
                        candidates.append((acc, "mod10", enc_name, a, b, seed))
    # Affine on full index then mod 10: digit = (a * idx + b) % 10  (seed absorbed in b)
    for enc_name, enc in encodings.items():
        for a in range(1, 50):
            for b in range(10):
                pred = np.zeros((NR, NC), dtype=np.int64)
                for r in range(NR):
                    for c in range(NC):
                        pred[r, c] = (a * enc(r, c) + b) % 10
                acc = score_pred(pred)
                if acc > best["acc"]:
                    best = {"acc": acc, "params": ("affine", enc_name, a, b, None), "pred": pred.copy()}
                if acc >= 0.18:
                    candidates.append((acc, "affine", enc_name, a, b, None))
    # Row-seeded: digit[r,c] = (a * (seed_r + c) + b) % 10; seed_r fitted per row to max agreement
    for a in range(10):
        for b in range(10):
            pred = np.zeros((NR, NC), dtype=np.int64)
            seeds = []
            for r in range(NR):
                best_s, best_h = 0, -1
                for seed in range(10):
                    h = sum(1 for c in range(NC) if (a * ((seed + c) % 10) + b) % 10 == DIGITS[r, c])
                    if h > best_h:
                        best_h, best_s = h, seed
                seeds.append(best_s)
                for c in range(NC):
                    pred[r, c] = (a * ((best_s + c) % 10) + b) % 10
            acc = score_pred(pred)
            if acc > best["acc"]:
                best = {"acc": acc, "params": ("rowseeds_mod10", a, b, tuple(seeds)), "pred": pred.copy()}
            if acc >= 0.25:
                candidates.append((acc, "rowseeds_mod10", a, b, tuple(seeds)))
    # Per-row arithmetic progression: digit[r,c] = (s_r + k_r * c) % 10; fit s,k per row
    pred_ap = np.zeros((NR, NC), dtype=np.int64)
    row_params = []
    for r in range(NR):
        best_s, best_k, best_h = 0, 0, -1
        for s in range(10):
            for k in range(10):
                h = sum(1 for c in range(NC) if (s + k * c) % 10 == DIGITS[r, c])
                if h > best_h:
                    best_h, best_s, best_k = h, s, k
        row_params.append((best_s, best_k, best_h))
        for c in range(NC):
            pred_ap[r, c] = (best_s + best_k * c) % 10
    acc_ap = score_pred(pred_ap)
    if acc_ap > best["acc"]:
        best = {"acc": acc_ap, "params": ("row_ap", row_params), "pred": pred_ap.copy()}
    candidates.append((acc_ap, "row_ap", None, None, None, None))

    # Also: copy-from-(r-1,c-3) / (r-1,c-4) with additive shift, seed row 0 free
    for off in (3, 4):
        for shift in range(10):
            pred = DIGITS.copy()
            # recompute from row0 using copy rule
            for r in range(1, NR):
                for c in range(NC):
                    pc = c - off
                    if pc >= 0:
                        pred[r, c] = (pred[r - 1, pc] + shift) % 10
                    # else leave as actual (unpredictable)
            # score only on predictable cells for reporting, but also full
            acc = score_pred(pred)
            # predictable agreement
            mask = np.zeros((NR, NC), dtype=bool)
            for r in range(1, NR):
                for c in range(off, NC):
                    mask[r, c] = True
            acc_pred = float(np.mean(pred[mask] == DIGITS[mask])) if mask.any() else 0
            if acc_pred > best["acc"]:
                best = {"acc": acc_pred, "params": ("copy_shift", off, shift, "pred_only"), "pred": pred.copy()}
            if acc_pred >= 0.18:
                candidates.append((acc_pred, "copy_shift", off, shift, None, None))

    STATS["lcg_best"] = {
        "acc": best["acc"],
        "params": str(best["params"])[:200],
        "n_candidates_ge_18": sum(1 for c in candidates if c[0] >= 0.18),
        "top5": sorted([(round(c[0], 4),) + c[1:3] for c in candidates], reverse=True)[:5],
    }

    # If best >> chance, emit keystreams from state / residual
    if best["pred"] is not None and best["acc"] >= 0.15:
        pred = best["pred"]
        residual = (DIGITS - pred) % 10
        # streams
        for name, arr in (("pred", pred), ("resid", residual), ("digits", DIGITS)):
            flat = "".join(str(int(x)) for x in arr.reshape(-1))
            try_stream(f"digit_lcg|{name}|rm", flat)
            # row-concat with separators
            rows = ["".join(str(int(x)) for x in arr[r]) for r in range(NR)]
            try_stream(f"digit_lcg|{name}|rows", "|".join(rows))
            # map digit->Base58 char
            b58s = "".join(BASE58[int(x)] for x in arr.reshape(-1))
            try_stream(f"digit_lcg|{name}|b58", b58s)
            # digit as nibble stream packed
            packed = bytes((int(arr.reshape(-1)[i]) << 4) | int(arr.reshape(-1)[i + 1])
                           for i in range(0, 524, 2))
            try_bytes_as_key(f"digit_lcg|{name}|nib", packed)
        # also use LCG state sequence itself if params known
        p = best["params"]
        if isinstance(p, tuple) and p[0] == "affine":
            _, enc_name, a, b, _ = p
            enc = encodings[enc_name]
            state = [(a * enc(r, c) + b) for r in range(NR) for c in range(NC)]
            try_stream("digit_lcg|state|mod58", "".join(BASE58[s % 58] for s in state))
            packed = bytes(s & 0xFF for s in state)
            try_bytes_as_key("digit_lcg|state|bytes", packed[:64])
    fam_end("digit_lcg")
    return best


def fit_lfsr():
    """Tiny LFSR over GF(2) bits of digits, or mod-10 recurrence d[i]=d[i-p]+d[i-q] mod 10."""
    fam("digit_lfsr")
    flat = DIGITS.reshape(-1)  # 525
    best = {"acc": 0.0, "params": None}
    # Linear recurrence mod 10: d[i] = (a*d[i-p] + b*d[i-q] + c) % 10
    # Focus on lags 28, 29 (the signal) and small p,q
    for p, q in [(28, 29), (28, 1), (29, 1), (3, 4), (25, 28), (25, 29), (1, 3), (1, 4), (28, 28), (29, 29)]:
        if p == q:
            continue
        for a, b, c0 in itertools.product(range(10), repeat=3):
            hits = tot = 0
            for i in range(max(p, q), 525):
                pred = (a * int(flat[i - p]) + b * int(flat[i - q]) + c0) % 10
                tot += 1
                if pred == int(flat[i]):
                    hits += 1
            acc = hits / tot if tot else 0
            if acc > best["acc"]:
                best = {"acc": acc, "params": (p, q, a, b, c0, hits, tot)}
    # Single-lag: d[i] = (a*d[i-L] + b) % 10
    for L in (28, 29, 25, 3, 4, 1, 50, 53):
        for a, b in itertools.product(range(10), repeat=2):
            hits = tot = 0
            for i in range(L, 525):
                pred = (a * int(flat[i - L]) + b) % 10
                tot += 1
                if pred == int(flat[i]):
                    hits += 1
            acc = hits / tot if tot else 0
            if acc > best["acc"]:
                best = {"acc": acc, "params": ("single", L, a, b, hits, tot)}
    STATS["lfsr_best"] = {"acc": best["acc"], "params": str(best["params"])}
    # If above chance, build residual keystream
    if best["acc"] >= 0.15 and best["params"] is not None:
        params = best["params"]
        resid = []
        pred_list = []
        if params[0] == "single":
            _, L, a, b, _, _ = params
            for i in range(525):
                if i < L:
                    pred_list.append(int(flat[i]))
                    resid.append(0)
                else:
                    pr = (a * int(flat[i - L]) + b) % 10
                    pred_list.append(pr)
                    resid.append((int(flat[i]) - pr) % 10)
        else:
            p, q, a, b, c0, _, _ = params
            for i in range(525):
                if i < max(p, q):
                    pred_list.append(int(flat[i]))
                    resid.append(0)
                else:
                    pr = (a * int(flat[i - p]) + b * int(flat[i - q]) + c0) % 10
                    pred_list.append(pr)
                    resid.append((int(flat[i]) - pr) % 10)
        for name, arr in (("pred", pred_list), ("resid", resid)):
            s = "".join(str(x) for x in arr)
            try_stream(f"digit_lfsr|{name}", s)
            try_stream(f"digit_lfsr|{name}|b58", "".join(BASE58[x] for x in arr))
    fam_end("digit_lfsr")
    return best


def fit_row_seed_formula():
    """Per-row seed + global formula maximizing (1,+3)/(1,+4) agreement."""
    fam("digit_rowseed")
    # Model: row0 is free (the seed string of 25 digits). Each later cell is
    # preferentially copied from (r-1,c-3) or (r-1,c-4), else free.
    # Measure how well a *deterministic* choice rule (always prefer off=3 if in range,
    # else off=4, else free) reproduces the grid — already known ~21%.
    # NEW: try digit[r,c] = f(seed_r, c) where seed_r = hash/mix of previous row.
    best = {"acc": 0.0, "params": None}
    # seed_r = sum(row) or first digit or rolling
    for mix_name, mix in {
        "sum": lambda row: int(row.sum()) % 10,
        "xor": lambda row: int(np.bitwise_xor.reduce(row.astype(np.int64))) % 10,
        "prod": lambda row: int(np.prod(row.astype(np.int64) + 1)) % 10,
        "first": lambda row: int(row[0]),
        "last": lambda row: int(row[-1]),
    }.items():
        for a, b, k in itertools.product(range(10), repeat=3):
            pred = np.zeros((NR, NC), dtype=np.int64)
            pred[0] = DIGITS[0]  # seed row = actual
            ok = True
            for r in range(1, NR):
                s = mix(pred[r - 1])
                for c in range(NC):
                    pred[r, c] = (a * s + b * c + k) % 10
            acc = score_pred(pred)
            if acc > best["acc"]:
                best = {"acc": acc, "params": (mix_name, a, b, k)}
    # Also: seed advances: s_{r,c} = (A * s_{r,c-1} + B) % M, digit = s % 10; s resets each row
    for A, B in itertools.product(range(1, 17), range(16)):
        for M in (10, 100, 256, 1000):
            pred = np.zeros((NR, NC), dtype=np.int64)
            for r in range(NR):
                # fit best start seed for this row
                best_seed, best_h = 0, -1
                for seed in range(min(M, 50)):  # cap
                    h = 0
                    s = seed
                    for c in range(NC):
                        if (s % 10) == DIGITS[r, c]:
                            h += 1
                        s = (A * s + B) % M
                    if h > best_h:
                        best_h, best_seed = h, seed
                s = best_seed
                for c in range(NC):
                    pred[r, c] = s % 10
                    s = (A * s + B) % M
            acc = score_pred(pred)
            if acc > best["acc"]:
                best = {"acc": acc, "params": ("lcg_row", A, B, M)}
            if acc >= 0.40:  # very strong — stop early for this M
                break
    STATS["rowseed_best"] = {"acc": best["acc"], "params": str(best["params"])}
    if best["acc"] >= 0.20:
        # emit a keystream using the best formula's seeds / digits
        flat = "".join(str(int(x)) for x in DIGITS.reshape(-1))
        try_stream("digit_rowseed|digits", flat)
        # missing-letter + digit-row-seed concat
        try_stream("digit_rowseed|miss+dsum", MISSING + "".join(str(int(DIGITS[r].sum()) % 10) for r in range(NR)))
    fam_end("digit_rowseed")
    return best


# ---------------------------------------------------------------------------
# 2. Missing-slot as WIF anchor
# ---------------------------------------------------------------------------
def missing_slot_anchor():
    fam("missing_slot")
    # MISSING = SIGFEDCAPNQXLHKJMBORZ (21 chars)
    streams = {
        "miss_raw": MISSING,
        "miss_lower": MISSING.lower(),
        "miss_rev": MISSING[::-1],
        "miss_idx": "".join(f"{i:02d}" for i in MISSING_IDX),
        "miss_idx_mod58": "".join(BASE58[i % 58] for i in MISSING_IDX),
        "miss_b58_letter": "".join(ch if ch in B58SET else "" for ch in MISSING),  # drop O? O not in miss
    }
    # missing + digit streams: for each row, pair missing letter with digit at col, or row-sum, etc.
    # No digit at missing slot — invent from neighbours / row stats
    dig_end = [int(DIGITS[r, -1]) for r in range(NR)]
    dig_start = [int(DIGITS[r, 0]) for r in range(NR)]
    dig_sum = [int(DIGITS[r].sum()) % 10 for r in range(NR)]
    dig_xor = [int(np.bitwise_xor.reduce(DIGITS[r].astype(np.int64))) % 10 for r in range(NR)]
    for dname, drow in (("end", dig_end), ("start", dig_start), ("sum", dig_sum), ("xor", dig_xor)):
        streams[f"miss+d_{dname}"] = "".join(MISSING[r] + str(drow[r]) for r in range(NR))
        streams[f"d+miss_{dname}"] = "".join(str(drow[r]) + MISSING[r] for r in range(NR))
        streams[f"miss_didx_{dname}"] = "".join(BASE58[(MISSING_IDX[r] * 10 + drow[r]) % 58] for r in range(NR))
        streams[f"d_missidx_{dname}"] = "".join(BASE58[(drow[r] * 26 + MISSING_IDX[r]) % 58] for r in range(NR))
        # XOR mix (requested new)
        streams[f"xor_miss_d_{dname}"] = "".join(BASE58[(MISSING_IDX[r] ^ (drow[r] << 2)) % 58] for r in range(NR))
        streams[f"xor2_miss_d_{dname}"] = "".join(BASE58[((drow[r] << 2) ^ MISSING_IDX[r]) % 58] for r in range(NR))

    # Expand 21-char to WIF-shaped: pad with mask tokens
    TOKEN = "9vw04"
    for name, s in list(streams.items()):
        try_stream(f"missing_slot|{name}", s)
        # Concat with mask placements: ******9vw04********************9vw04 style
        # Force both tokens at distance 25 into a 51/52 string built from s
        # Build: prefix(6) + TOKEN + mid(20) + TOKEN + suffix  using material from s
        material = (s * 10)[:80]
        for start_char in "5KL":
            for L in (51, 52):
                if start_char == "5" and L != 51:
                    continue
                if start_char in "KL" and L != 52:
                    continue
                # template positions: 0=version, 6:11=token1, 31:36=token2
                buf = ["1"] * L
                buf[0] = start_char
                # fill from material
                mi = 0
                for i in range(L):
                    if 6 <= i < 11:
                        buf[i] = TOKEN[i - 6]
                    elif 31 <= i < 36:
                        buf[i] = TOKEN[i - 31]
                    else:
                        ch = material[mi % len(material)]
                        mi += 1
                        # ensure Base58
                        if ch not in B58SET:
                            ch = BASE58[ord(ch) % 58]
                        # '0' -> 'o'
                        if ch == "0":
                            ch = "o"
                        if ch == "O":
                            ch = "o"
                        buf[i] = ch
                w = "".join(buf)
                STATS["wif_cand"] += 1
                # Direct check even if checksum fails (won't match) + also try checksum-repair
                # of last 4 by reconstructing from priv — we don't have priv. Just validate.
                if C.b58check_valid(w) is not None:
                    STATS["wif_valid"] += 1
                    if C.wif_candidate_matches(w):
                        write_sol("wif", w, f"missing_slot|maskbuild|{name}|{start_char}{L}")
                # Also sha of the 21-stream as key already done via try_stream
        # Seed expand: use s as PBKDF/brainwallet-style
        for rounds_tag, k in (
            ("sha", C.sha256(s.encode())),
            ("dsha", C.dsha(s.encode())),
            ("sha_miss", C.sha256(("missing|" + s).encode())),
            ("sha_token", C.sha256((TOKEN + "|" + s).encode())),
        ):
            ec_check(f"missing_slot|seed|{name}|{rounds_tag}", k)
            # WIF from that key (compressed)
            if 1 <= int.from_bytes(k, "big") < N:
                w = C.priv_to_wif_c(k)
                # check if mask tokens appear
                if w.count("9vw04") + w.count("9vwo4") >= 1:
                    STATS["tok"] += w.count("9vw04") + w.count("9vwo4")
                if C.wif_candidate_matches(w):
                    write_sol("wif", w, f"missing_slot|wif_from_seed|{name}|{rounds_tag}")

    # Full missing+letters face: missing letter inserted at end of each row
    rows_with_miss = []
    for r in range(NR):
        row_pairs = "".join(LETTERS[r][c] + str(int(DIGITS[r, c])) for c in range(NC))
        rows_with_miss.append(row_pairs + MISSING[r])  # 51 chars
    big = "".join(rows_with_miss)
    try_stream("missing_slot|rows_plus_miss", big)
    # only missing letters + all digits interleaved row-wise
    inter = "".join(MISSING[r] + "".join(str(int(DIGITS[r, c])) for c in range(NC)) for r in range(NR))
    try_stream("missing_slot|miss_then_digits", inter)
    fam_end("missing_slot")


# ---------------------------------------------------------------------------
# 3. Two-token mask geometry with NEW formulas
# ---------------------------------------------------------------------------
def mask_geometry_new():
    fam("mask_xor")
    TOKEN = "9vw04"
    # Base58 mixes NOT previously tried: XOR, (digit<<2)^ORDER_idx, filter cells
    # Previously failed: B58[(digit*26+ORDER_idx)%58], B58[(ORDER_idx*10+digit)%58]

    def cell_sym(r, c, mode):
        d = int(DIGITS[r, c])
        oi = int(LI[r, c])
        if mode == "xor":
            return BASE58[(d ^ oi) % 58]
        if mode == "xor_shift":
            return BASE58[((d << 2) ^ oi) % 58]
        if mode == "xor_shift2":
            return BASE58[(oi ^ (d << 2)) % 58]
        if mode == "xor_shift3":
            return BASE58[((oi << 1) ^ d) % 58]
        if mode == "add_xor":
            return BASE58[((d + oi) ^ (d * 3)) % 58]
        if mode == "nib":
            return BASE58[((d << 4) | (oi & 0xF)) % 58]
        if mode == "oi_minus_d":
            return BASE58[(oi - d) % 58]
        if mode == "d_minus_oi":
            return BASE58[(d - oi) % 58]
        if mode == "mul_xor":
            return BASE58[((d * 7) ^ (oi * 3)) % 58]
        if mode == "letter_if_b58_else_digit":
            L = LETTERS[r][c]
            if L in B58SET:
                return L
            return BASE58[d]
        raise ValueError(mode)

    modes = ["xor", "xor_shift", "xor_shift2", "xor_shift3", "add_xor", "nib",
             "oi_minus_d", "d_minus_oi", "mul_xor", "letter_if_b58_else_digit"]

    # Filters: all cells; digit==row%10; digit==col%10; digit== (r+c)%10; oi%2==0; etc.
    def filt(r, c, fname):
        d = int(DIGITS[r, c])
        if fname == "all":
            return True
        if fname == "d_eq_rmod":
            return d == (r % 10)
        if fname == "d_eq_cmod":
            return d == (c % 10)
        if fname == "d_eq_rcmod":
            return d == ((r + c) % 10)
        if fname == "d_eq_rminus":
            return d == ((r - c) % 10)
        if fname == "oi_even":
            return int(LI[r, c]) % 2 == 0
        if fname == "oi_odd":
            return int(LI[r, c]) % 2 == 1
        if fname == "d_even":
            return d % 2 == 0
        if fname == "lag28_follower":
            # cell equals (r-1,c-3) when in range
            if r >= 1 and c >= 3:
                return d == int(DIGITS[r - 1, c - 3])
            return False
        if fname == "lag28_exception":
            if r >= 1 and c >= 3:
                return d != int(DIGITS[r - 1, c - 3])
            return False
        if fname == "lag29_follower":
            if r >= 1 and c >= 4:
                return d == int(DIGITS[r - 1, c - 4])
            return False
        return True

    filters = ["all", "d_eq_rmod", "d_eq_cmod", "d_eq_rcmod", "d_eq_rminus",
               "oi_even", "oi_odd", "d_even", "lag28_follower", "lag28_exception", "lag29_follower"]

    read_orders = {
        "rm": lambda cells: cells,  # already row-major
        "rm_rev": lambda cells: list(reversed(cells)),
        "cm": lambda cells: sorted(cells, key=lambda x: (x[1], x[0])),
    }

    n_built = 0
    for mode in modes:
        for fname in filters:
            cells = [(r, c) for r in range(NR) for c in range(NC) if filt(r, c, fname)]
            if len(cells) < 10:
                continue
            for roname, ro in read_orders.items():
                ordered = ro(cells)
                syms = [cell_sym(r, c, mode) for r, c in ordered]
                stream = "".join(syms)
                n_built += 1
                try_stream(f"mask_xor|{mode}|{fname}|{roname}", stream)

                # Force dual-token mask into a WIF-shaped string using this stream
                # Positions 6 and 31 get TOKEN; other slots from stream
                material = stream
                if not material:
                    continue
                for start_char, L in (("5", 51), ("K", 52), ("L", 52)):
                    buf = ["1"] * L
                    buf[0] = start_char
                    mi = 0
                    for i in range(1, L):
                        if 6 <= i < 11:
                            buf[i] = TOKEN[i - 6]
                        elif 31 <= i < 36:
                            buf[i] = TOKEN[i - 31]
                        else:
                            ch = material[mi % len(material)]
                            mi += 1
                            if ch == "0":
                                ch = "o"
                            if ch not in B58SET:
                                ch = BASE58[ord(ch) % 58]
                            buf[i] = ch
                    w = "".join(buf)
                    STATS["wif_cand"] += 1
                    n_built += 1
                    payload = C.b58check_valid(w)
                    if payload is not None:
                        STATS["wif_valid"] += 1
                        if C.wif_candidate_matches(w):
                            write_sol("wif", w, f"mask_xor|forced|{mode}|{fname}|{roname}|{start_char}{L}")
                    # Also: take raw stream windows of len 51/52 starting with 5/K/L that already
                    # contain two tokens at gap 25 — scanned via try_stream

    STATS["families"]["mask_xor"]["n_built"] = n_built
    fam_end("mask_xor")


# ---------------------------------------------------------------------------
# 4. Shallow forward rainbow of plausible 51-char WIF patterns embedding 9vw04
# ---------------------------------------------------------------------------
def shallow_rainbow(cap_ec: int = 200_000):
    """Build plausible WIF patterns with 9vw04 at known offsets; check pubkey.
    Cap ~200k EC checks. Plant proves path works.
    """
    fam("rainbow_shallow")
    TOKEN = "9vw04"
    # Pattern families:
    # A. Compressed WIF (52): starts K/L, tokens at (6,31)  [mask geometry]
    # B. Uncompressed (51): starts 5, tokens at (6,31)
    # C. Tokens at other offsets that still gap-25: (0,25) impossible (start), (1,26), (2,27), ...
    # D. Fill unknown slots from small alphabets derived from grid (digits, missing, ORDER)
    # Strategy: don't enumerate 58^40. Instead:
    #   - Fix both tokens + version byte
    #   - Fill remaining from a SHORT keystream (grid-derived), varying phase/offset
    #   - Also: random-ish from seeded PRNG with grid seeds (shallow table)
    #   - Check Base58Check; only EC on valid checksum OR skip checksum and treat
    #     reconstructed priv from pattern — actually we need valid WIF OR raw priv.
    # Better approach matching "rainbow table" clue:
    #   plaintext P (grid stream) -> H(P) -> reduce to WIF-shaped -> check
    # We already did reverse rainbows. Forward: for many P, reduce to candidate priv/WIF.

    reductions = []
    # Reduction R: hash -> 32 bytes as priv (already covered heavily). NEW: hash -> WIF pattern fill.
    def reduce_to_wif_fill(h: bytes, start_char: str, L: int, tok_off: int = 6) -> str:
        # Use hash bytes as Base58 digits for non-token slots
        buf = ["1"] * L
        buf[0] = start_char
        tok2 = tok_off + 25
        hi = 0
        for i in range(1, L):
            if tok_off <= i < tok_off + 5:
                buf[i] = TOKEN[i - tok_off]
            elif tok2 <= i < tok2 + 5 and tok2 + 5 <= L:
                buf[i] = TOKEN[i - tok2]
            else:
                buf[i] = BASE58[h[hi % len(h)] % 58]
                hi += 1
        return "".join(buf)

    # Source plaintexts: compact grid-derived strings (not face-value full grid — that was HYP-035+)
    plains = []
    # missing letters
    plains.append(("miss", MISSING))
    plains.append(("miss_l", MISSING.lower()))
    # digit flat
    dflat = "".join(str(int(x)) for x in DIGITS.reshape(-1))
    plains.append(("digits", dflat))
    plains.append(("digits21", dflat[:21]))
    # per-row digit checksums
    plains.append(("dsum", "".join(str(int(DIGITS[r].sum()) % 10) for r in range(NR))))
    # ORDER
    plains.append(("ORDER", ORDER))
    plains.append(("ORDER_rev", ORDER[::-1]))
    # letter lattice first col / last col
    plains.append(("col0", "".join(LETTERS[r][0] for r in range(NR))))
    plains.append(("col24", "".join(LETTERS[r][24] for r in range(NR))))
    # lag followers digits
    foll28 = []
    for r in range(1, NR):
        for c in range(3, NC):
            if DIGITS[r, c] == DIGITS[r - 1, c - 3]:
                foll28.append(str(int(DIGITS[r, c])))
    plains.append(("foll28", "".join(foll28)))
    # XOR cell stream (one mode)
    xor_stream = "".join(BASE58[(int(DIGITS[r, c]) ^ int(LI[r, c])) % 58] for r in range(NR) for c in range(NC))
    plains.append(("xor_cells", xor_stream))
    # row AP seeds from earlier idea
    plains.append(("mask_lit", "******9vw04********************9vw04"))
    plains.append(("token", TOKEN))
    plains.append(("addr", C.TARGET))
    plains.append(("pub", C.TARGET_PUB.hex()))

    # Expanding plains with phases / salts
    salts = ["", "9vw04", "rainbow", "Shanks", "Brian", "brain", "WIF", "gemfinder", "BaHeyDi"]
    ec_before = STATS["ec"]
    built = 0
    for pname, p in plains:
        for salt in salts:
            for phase in range(0, 8):
                raw = f"{salt}|{p}|{phase}".encode() if salt else f"{p}|{phase}".encode()
                for hfun, hname in ((C.sha256, "sha"), (C.dsha, "dsha"),
                                    (lambda b: hashlib.sha512(b).digest(), "sha512"),
                                    (lambda b: hashlib.md5(b).digest(), "md5"),
                                    (lambda b: hashlib.blake2b(b, digest_size=32).digest(), "blake")):
                    h = hfun(raw)
                    # direct as priv
                    if len(h) >= 32:
                        ec_check(f"rainbow|{pname}|{salt}|{hname}|p{phase}", h[:32])
                        built += 1
                    # reduce to WIF fills
                    for start_char, L in (("K", 52), ("L", 52), ("5", 51)):
                        for tok_off in (6, 1, 2, 3, 4, 5, 7, 8, 9, 10):
                            if tok_off + 25 + 5 > L:
                                continue
                            w = reduce_to_wif_fill(h, start_char, L, tok_off)
                            built += 1
                            STATS["wif_cand"] += 1
                            payload = C.b58check_valid(w)
                            if payload is not None:
                                STATS["wif_valid"] += 1
                                if C.wif_candidate_matches(w):
                                    write_sol("wif", w, f"rainbow|{pname}|{salt}|{hname}|off{tok_off}")
                            # Also: interpret hash as priv and emit its real WIF — check token presence
                            if len(h) >= 32:
                                k = h[:32]
                                v = int.from_bytes(k, "big")
                                if 1 <= v < N:
                                    wreal = C.priv_to_wif_c(k)
                                    if "9vw04" in wreal or "9vwo4" in wreal:
                                        # interesting structural hit even if wrong key — still check
                                        if C.wif_candidate_matches(wreal):
                                            write_sol("wif", wreal, f"rainbow|realwif|{pname}|{salt}")
                    if STATS["ec"] - ec_before >= cap_ec:
                        STATS["rainbow_built"] = built
                        fam_end("rainbow_shallow")
                        return built
    # Extra: iterate small integer keys that encode mask positions (Shanks baby steps vibe)
    # baby = 0..2^16, giant-ish from grid integers
    grid_ints = [
        int(dflat[:16]) if dflat[:16].isdigit() else 0,
        int(dflat[16:32]) if dflat[16:32].isdigit() else 0,
        sum(MISSING_IDX),
        138725,  # author block post
        21000001,
        9,  # from 9vw04
    ]
    for giant in grid_ints:
        for baby in range(0, 4096):
            k_int = (giant * 4096 + baby) % N
            if k_int == 0:
                continue
            k = k_int.to_bytes(32, "big")
            ec_check(f"rainbow|bsgsish|{giant}|{baby}", k)
            built += 1
            if STATS["ec"] - ec_before >= cap_ec:
                break
        if STATS["ec"] - ec_before >= cap_ec:
            break

    STATS["rainbow_built"] = built
    fam_end("rainbow_shallow")
    return built


# ---------------------------------------------------------------------------
# Self-test + main
# ---------------------------------------------------------------------------
def selftest() -> bool:
    global WRITE
    WRITE = False
    HITS.clear()
    seen.clear()
    planted = C.dsha(b"evening-2026-12-11-selftest")
    real_pub, real_h = C.TARGET_PUB, C.TARGET_HASH160
    ppk = PrivateKey(planted)
    C.TARGET_PUB = ppk.public_key.format(True)
    C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
    ec_check("self", planted)
    # also plant a WIF path
    w = C.priv_to_wif_c(planted)
    ok_wif = C.wif_candidate_matches(w)
    if ok_wif:
        write_sol("wif", w, "self_wif")
    ok = any(h.get("tag") == "self" for h in HITS) and ok_wif
    C.TARGET_PUB, C.TARGET_HASH160 = real_pub, real_h
    HITS.clear()
    seen.clear()
    STATS["ec"] = STATS["ec_raw"] = STATS["wif_cand"] = STATS["wif_valid"] = 0
    STATS["tok"] = STATS["mask36"] = STATS["streams"] = 0
    WRITE = True
    return ok


def main():
    global WRITE
    ok = selftest()
    print("SELF-TEST", "PASS" if ok else "FAIL")
    if not ok:
        sys.exit(1)

    print("== 1 digit LCG ==")
    fit_lcg_family()
    print("  best", STATS["lcg_best"])
    print("== 1b LFSR ==")
    fit_lfsr()
    print("  best", STATS["lfsr_best"])
    print("== 1c rowseed ==")
    fit_row_seed_formula()
    print("  best", STATS["rowseed_best"])
    print("== 2 missing slot ==")
    missing_slot_anchor()
    print("== 3 mask xor ==")
    mask_geometry_new()
    print("== 4 rainbow ==")
    shallow_rainbow(cap_ec=200_000)

    elapsed = time.time() - T0
    summary = {
        "run_at": datetime.now(TZ).isoformat(),
        "elapsed_s": round(elapsed, 2),
        "selftest": ok,
        "totals": {
            "ec": STATS["ec"],
            "ec_raw": STATS["ec_raw"],
            "wif_cand": STATS["wif_cand"],
            "wif_valid": STATS["wif_valid"],
            "tok": STATS["tok"],
            "mask36": STATS["mask36"],
            "streams": STATS["streams"],
            "rainbow_built": STATS["rainbow_built"],
        },
        "lcg_best": STATS["lcg_best"],
        "lfsr_best": STATS["lfsr_best"],
        "rowseed_best": STATS["rowseed_best"],
        "families": STATS["families"],
        "hit_tags": [h.get("tag") for h in HITS],
        "solution_exists": SOLUTION.exists() and SOLUTION.stat().st_size > 0,
        "author_posts_since_dec8_note": (
            "Repo already archives Dec 8–11 author posts (rainbow reply, privatekeys.pw, "
            "block 138725, Art, 21e6+1). HYP-011/012 user-ruled unrelated. No newer unfiled artifact in clues/sources."
        ),
        "verdict": "HIT" if HITS else "MISS",
    }
    REPORT_JSON.write_text(json.dumps(summary, indent=2, default=str))
    print("VERDICT", summary["verdict"])
    print("TOTALS", summary["totals"])
    print("HITS", summary["hit_tags"])
    print("WROTE", REPORT_JSON)


if __name__ == "__main__":
    main()
