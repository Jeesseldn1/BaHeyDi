#!/usr/bin/env python3
"""HYP-020 concrete legend procedures (+ HYP-023 plaintext->hash framing).

Legend (author's deliberate misspellings, Jan 2025 posts):
  hint -> hit      : the letter N is dropped (also 'an' -> 'a'; 'image' -> 'imagine' adds I,N)  = SELECT
  brain -> Brian   : adjacent transposition of positions 3,4 of a 5-letter word (ai <-> ia)     = TRANSPOSE
  shanks -> Shanks : initial capital; Shanks = BSGS, giant step m = ceil(sqrt(len))             = RECASE

A procedure = BASE x SELECT x READ-ORDER x TRANSPOSE x CASE, applied in clue order
(select -> transpose -> case). No tuned parameters: every constant is fixed by the legend or
by the grid shape (21x25 pairs; token length 5; m = ceil(sqrt(stream length))).

Each output string is tested for:
  (1) mask windows: token 9vw04 at offsets 6 and 31 of a 36-window (case-insens, O==0), and
      weaker counts (single token, dual gap-25);
  (2) Base58Check-valid WIF windows (52 starting K/L, 51 starting 5), digit 0 mapped to 'o';
      address/pubkey match;
  (3) HYP-023: sha256 / dsha256 of the whole string and of each source row segment, as a
      private key; address match.
Offline. Hits -> SOLUTION.txt (0600). Never prints key material.
"""
from __future__ import annotations
import json, math, os, re, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, "/workspace/gemfinder/tools")
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon
from coincurve import PrivateKey

ROOT = Path("/workspace/gemfinder")
SOLUTION = ROOT / "SOLUTION.txt"
OUT = ROOT / "research/legend_2026-12-11"
N = C.N_ORDER
NR, NC = 21, 25
letters = canon.letters(); digits = canon.digits()
WRITE = True
HITS = []
seen_scalar = set()
EC = 0

def write_sol(kind, material, tag):
    if not WRITE:
        HITS.append({"kind": kind, "tag": tag, "selftest": True}); return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n"); f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600); HITS.append({"kind": kind, "tag": tag})

def ec_bytes(k: bytes, tag):
    global EC
    v = int.from_bytes(k, "big")
    if not (1 <= v < N) or k in seen_scalar: return
    seen_scalar.add(k); EC += 1
    if C.priv_matches(k): write_sol("priv32hex", k.hex(), tag)

B58 = C.B58SET
def canon_up(s): return s.upper().replace("O", "0")
TOK, TOK_T = "9VW04", "9V0W4"

def scan_string(s: str, tag: str, stats: dict):
    """mask + WIF-window scan of one string."""
    if len(s) < 5: return
    cu = canon_up(s)
    for name, tok in (("tok", TOK), ("tokT", TOK_T)):
        pos = [m.start() for m in re.finditer(f"(?={tok})", cu)]
        stats[name + "_pos"] += len(pos)
        ps = set(pos)
        dual = [p for p in pos if p + 25 in ps]
        stats[name + "_dual25"] += len(dual)
        stats[name + "_mask36"] += sum(1 for p in dual if p >= 6 and p + 25 + 5 + 0 <= len(cu) and p - 6 + 36 <= len(cu))
        if name == "tok" and re.search(r"9vw[0oO]4", s): stats["tok_exact_case"] += 1
    # WIF windows: digit 0 -> 'o'
    t = s.replace("0", "o")
    run_start = None
    n = len(t)
    i = 0
    while i < n:
        if t[i] in B58:
            j = i
            while j < n and t[j] in B58: j += 1
            if j - i >= 51:
                for st in range(i, j - 50):
                    c0 = t[st]
                    for L, ok in ((52, "KL"), (51, "5")):
                        if c0 in ok and st + L <= j:
                            stats["wif_cand"] += 1
                            w = t[st:st + L]
                            if C.b58check_valid(w) is not None:
                                stats["wif_checksum_valid"] += 1
                                if C.wif_candidate_matches(w):
                                    write_sol("wif", w, tag + "|wif")
            i = j
        else:
            i += 1

def hash_framing(s: str, rows_seg: list[str], tag: str, stats: dict):
    for name, seg in [("whole", s)] + [(f"row{i}", x) for i, x in enumerate(rows_seg)]:
        if len(seg) < 3: continue
        b = seg.encode()
        stats["hash_keys"] += 4
        for hn, h in (("sha", C.sha256(b)), ("dsha", C.dsha(b))):
            ec_bytes(h, f"{tag}|{name}|{hn}")
            # also hash of lowercased / uppercased plaintext (case is the open question)
        for v in (seg.lower(), seg.upper()):
            if v != seg:
                bb = v.encode(); stats["hash_keys"] += 2
                ec_bytes(C.sha256(bb), f"{tag}|{name}|sha|case")
                ec_bytes(C.dsha(bb), f"{tag}|{name}|dsha|case")

# ----------------------------------------------------------------- procedure components
def cells_in_order(order):
    rm = [(r, c) for r in range(NR) for c in range(NC)]
    if order == "RM": return rm
    if order == "CM": return [(r, c) for c in range(NC) for r in range(NR)]
    if order == "BSGS":
        m = math.ceil(math.sqrt(len(rm)))            # 23
        idx = sorted(range(len(rm)), key=lambda i: (i % m, i // m))   # baby residue first, then giant steps
        return [rm[i] for i in idx]
    raise ValueError

SELECTS = {
    "X0_none": lambda l: True,
    "X1_drop_N_cells": lambda l: l != "N",
    "X3_keep_only_N": lambda l: l == "N",
    "X5_drop_N_and_I": lambda l: l not in ("N", "I"),
}
# X2 (drop N letter glyph only, keep its digit) handled in symbolise for base SG

def symbolise(cells, base, x2=False):
    out = []  # (char, kind, r, c)
    for (r, c) in cells:
        L, D = letters[r][c], str(digits[r][c])
        if base == "SL": out.append((L, "L", r, c))
        elif base == "SD": out.append((D, "D", r, c))
        else:
            if not (x2 and L == "N"): out.append((L, "L", r, c))
            out.append((D, "D", r, c))
    return out

def transpose(sym, mode):
    s = list(sym)
    if mode == "T0": return s
    if mode == "T1":   # literal ai -> ia
        i = 0
        while i < len(s) - 1:
            if s[i][0].upper() == "A" and s[i + 1][0].upper() == "I":
                s[i], s[i + 1] = s[i + 1], s[i]; i += 2
            else: i += 1
        return s
    if mode == "T2":   # brain->Brian shape: in each aligned group of 5, swap 3rd and 4th
        for g in range(0, len(s) - 4, 5):
            s[g + 2], s[g + 3] = s[g + 3], s[g + 2]
        return s
    if mode == "T4":   # every adjacent pair swapped (even alignment)
        for g in range(0, len(s) - 1, 2):
            s[g], s[g + 1] = s[g + 1], s[g]
        return s
    raise ValueError

def apply_case(sym, mode):
    n = len(sym); m = math.ceil(math.sqrt(n)) if n else 1
    out = []
    for i, (ch, kind, r, c) in enumerate(sym):
        if kind == "D" or not ch.isalpha(): out.append((ch, kind, r, c)); continue
        if mode == "K0_upper": up = True
        elif mode == "K1_lower": up = False
        elif mode == "K2_first_upper": up = (i == 0)
        elif mode == "K3_row_initial_upper": up = (c == 0)
        elif mode == "K4_giant_upper": up = (i % m == 0)
        elif mode == "K5_giant_lower": up = (i % m != 0)
        else: raise ValueError
        out.append((ch.upper() if up else ch.lower(), kind, r, c))
    return out

CASES = ["K0_upper", "K1_lower", "K2_first_upper", "K3_row_initial_upper", "K4_giant_upper", "K5_giant_lower"]
TRANS = ["T0", "T1", "T2", "T4"]
BASES = ["SL", "SD", "SG"]
ORDERS = ["RM", "CM", "BSGS"]

def new_stats():
    return {k: 0 for k in ("tok_pos", "tok_dual25", "tok_mask36", "tok_exact_case", "tokT_pos", "tokT_dual25",
                           "tokT_mask36", "wif_cand", "wif_checksum_valid", "hash_keys")}

def run_all():
    stats = new_stats()
    seen_strings = set(); n_proc = 0; n_unique = 0
    per_family = {}
    for order in ORDERS:
        cells_all = cells_in_order(order)
        for xname, pred in list(SELECTS.items()) + [("X2_drop_N_letter_keep_digit", None)]:
            if xname.startswith("X2"):
                cells = cells_all; x2 = True
            else:
                cells = [(r, c) for (r, c) in cells_all if pred(letters[r][c])]; x2 = False
            for base in BASES:
                if x2 and base != "SG": continue
                sym0 = symbolise(cells, base, x2)
                for tm in TRANS:
                    sym1 = transpose(sym0, tm)
                    for cm in CASES:
                        n_proc += 1
                        sym2 = apply_case(sym1, cm)
                        s = "".join(x[0] for x in sym2)
                        if s in seen_strings: continue
                        seen_strings.add(s); n_unique += 1
                        tag = f"{order}|{xname}|{base}|{tm}|{cm}"
                        # per-source-row segments (original row of each symbol)
                        segs = {}
                        for ch, _k, r, _c in sym2: segs.setdefault(r, []).append(ch)
                        rows_seg = ["".join(v) for _, v in sorted(segs.items())]
                        st = new_stats()
                        scan_string(s, tag, st)
                        hash_framing(s, rows_seg, tag, st)
                        fam = f"{xname}|{base}|{order}"
                        pf = per_family.setdefault(fam, new_stats())
                        for k in st: pf[k] += st[k]; stats[k] += st[k]
    return stats, per_family, n_proc, n_unique

if __name__ == "__main__":
    t0 = time.time()
    # ---------------- self-test of detectors (planted key, temporary oracle) ----------------
    WRITE = False
    planted = C.dsha(b"hyp020-legend-selftest")
    _real = (C.TARGET_PUB, C.TARGET_HASH160)
    pk = PrivateKey(planted)
    C.TARGET_PUB = pk.public_key.format(compressed=True); C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
    st = {}
    w = C.priv_to_wif_c(planted)
    b4 = len(HITS); scan_string("xx" + w + "yy", "t", new_stats()); st["wif_window_detected"] = len(HITS) > b4
    seen_scalar.clear(); b4 = len(HITS)
    hash_framing("planted", [], "t", new_stats())   # not planted -> must NOT hit
    st["hash_negative_ok"] = len(HITS) == b4
    plain = "abc-plain"
    pk2 = PrivateKey(C.sha256(plain.encode()))
    C.TARGET_PUB = pk2.public_key.format(compressed=True); C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
    seen_scalar.clear(); b4 = len(HITS); hash_framing(plain, [], "t", new_stats())
    st["hash_framing_detected"] = len(HITS) > b4
    ms = new_stats(); scan_string("A" * 6 + "9vw04" + "B" * 20 + "9vw04", "t", ms)
    st["mask_detected"] = ms["tok_mask36"] == 1
    ms = new_stats(); scan_string("A" * 6 + "9vw04" + "B" * 19 + "9vw04", "t", ms)
    st["mask_negative_gap24"] = ms["tok_mask36"] == 0
    st["T2_brain_to_brian_shape"] = "".join(c[0] for c in transpose([(x, "L", 0, 0) for x in "brain"], "T2")) == "brian"
    st["giant_m_for_525"] = math.ceil(math.sqrt(525)) == 23
    C.TARGET_PUB, C.TARGET_HASH160 = _real
    HITS.clear(); seen_scalar.clear(); EC = 0; WRITE = True
    ok = all(st.values()); print("SELF-TEST", "PASS" if ok else "FAIL", json.dumps(st))
    if not ok: sys.exit(1)

    stats, per_family, n_proc, n_unique = run_all()
    sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
    res = {
        "hyp": "HYP-020/023-legend", "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
        "offline": True, "self_test": st, "n_procedures": n_proc, "n_unique_strings": n_unique,
        "components": {"orders": ORDERS, "selects": list(SELECTS) + ["X2_drop_N_letter_keep_digit"], "bases": BASES,
                       "transposes": TRANS, "cases": CASES},
        "totals": stats, "ec_unique": EC, "hits": len(HITS), "solution_file_nonempty": sol,
        "seconds": round(time.time() - t0, 1),
        "best_token_families": sorted(((v["tok_pos"], k) for k, v in per_family.items()), reverse=True)[:8],
        "verdict": "HIT" if sol else "MISS",
    }
    OUT.mkdir(exist_ok=True)
    (OUT / "hyp020_legend_procedures.json").write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps(res, indent=2))
