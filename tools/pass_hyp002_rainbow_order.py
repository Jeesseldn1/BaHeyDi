#!/usr/bin/env python3
"""HYP-002: Rainbow as ORDERED sequence / permutation (not colour filter).

Map grid colour classes to an explicit rank order; produce rank streams and
reorderings; optionally iterate a fixed transform N times where N = counted
author rainbow references.

Offline. Hits -> SOLUTION.txt. Never print secrets.
"""
from __future__ import annotations
import json, os, re, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from coincurve import PrivateKey

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import _canon as canon

ROOT = Path("/workspace/gemfinder")
LOG = ROOT / "clues/pass_hyp002_rainbow_order.json"
SOLUTION = ROOT / "SOLUTION.txt"
N = C.N_ORDER
ORDER = canon.order()

seen: set[bytes] = set()
EC = EC_RAW = WIF = 0
HITS: list[dict] = []
WRITE = True


def write_sol(kind, material, tag):
    if not WRITE:
        HITS.append({"kind": kind, "tag": tag, "selftest": True}); return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n"); f.write(f"kind={kind}\ntag={tag}\n")
    os.chmod(SOLUTION, 0o600)
    HITS.append({"kind": kind, "tag": tag})


def ec_check(tag, k32: bytes) -> bool:
    global EC, EC_RAW
    if len(k32) != 32: return False
    EC_RAW += 1
    if k32 in seen: return False
    seen.add(k32); EC += 1
    if not (1 <= int.from_bytes(k32, "big") < N): return False
    if C.priv_matches(k32):
        write_sol("priv32hex", k32.hex(), tag); return True
    return False


def try_stream(tag, s: str):
    b = s.encode("utf-8")
    ec_check(tag + "|sha", C.sha256(b))
    ec_check(tag + "|dsha", C.dsha(b))
    ec_check(tag + "|pipe_sha", C.sha256(b"9vw04|" + b))
    ec_check(tag + "|pipe_dsha", C.dsha(b"9vw04|" + b))
    # WIF windows over base58-filtered
    filt = "".join(ch for ch in s if ch in C.B58SET)
    global WIF
    for L in (51, 52):
        if len(filt) < L: continue
        for i in range(0, min(len(filt) - L + 1, 200)):  # cap windows
            w = filt[i:i + L]
            WIF += 1
            if C.wif_candidate_matches(w):
                write_sol("wif", w, tag + f"|wif{L}@{i}")


# self-test
WRITE = False
planted = C.dsha(b"hyp002-selftest")
_real = (C.TARGET_PUB, C.TARGET_HASH160)
ppk = PrivateKey(planted)
C.TARGET_PUB = ppk.public_key.format(True)
C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
ec_check("self", planted)
ok = len(HITS) == 1
C.TARGET_PUB, C.TARGET_HASH160 = _real
HITS.clear(); seen.clear(); EC = EC_RAW = WIF = 0; WRITE = True
print("SELF-TEST", "PASS" if ok else "FAIL")
if not ok: sys.exit(1)

rows = canon.glyph_rows()
cols = canon.colours()
letters = canon.letters()
digits = canon.digits()

# Pair colour = colour of letter glyph (even index)
pair_colour = [[cols[r][2 * c] for c in range(25)] for r in range(21)]
# Actual classes present
classes = sorted({c for row in pair_colour for c in row})
# purple in meta is 'purple' (lavender N)

# Explicit orders (document):
# 1) ROYGBIV-inspired mapped onto our 5 classes (white,pink,blue,grey,purple)
#    Approximate: red->pink, orange->skip, yellow->white?, green->grey?, blue->blue, indigo->purple, violet->purple
orders = {
    "spectrum_light_to_special": ["white", "pink", "blue", "purple", "grey"],
    "spectrum_special_first": ["grey", "purple", "blue", "pink", "white"],
    "author_paint_guess_ROYGB": ["pink", "white", "blue", "grey", "purple"],  # pink~red/orange, white~yellow, blue, grey~green?, purple~indigo/violet
    "freq_asc": [c for c, _ in sorted(((c, sum(1 for row in pair_colour for x in row if x == c)) for c in classes), key=lambda t: t[1])],
    "freq_desc": [c for c, _ in sorted(((c, sum(1 for row in pair_colour for x in row if x == c)) for c in classes), key=lambda t: -t[1])],
    "alpha": sorted(classes),
}

def rank_map(order_list):
    return {c: i for i, c in enumerate(order_list)}

streams = {}
for oname, olist in orders.items():
    rm = rank_map(olist)
    # rank digits stream (pair ranks 0..4 as chars)
    rank_digits = "".join(str(rm[pair_colour[r][c]]) for r in range(21) for c in range(25))
    streams[f"{oname}|rank_digits"] = rank_digits
    # reorder each row by first-cell rank? sort pairs in row by rank
    reordered_letters = []
    reordered_digits = []
    for r in range(21):
        idxs = sorted(range(25), key=lambda c: (rm[pair_colour[r][c]], c))
        reordered_letters.append("".join(letters[r][c] for c in idxs))
        reordered_digits.append("".join(str(digits[r][c]) for c in idxs))
    streams[f"{oname}|row_reorder_letters"] = "".join(reordered_letters)
    streams[f"{oname}|row_reorder_digits"] = "".join(reordered_digits)
    # rank-major read: emit all rank0 pairs, then rank1, ...
    for mode in ("letters", "digits", "pairs"):
        parts = []
        for rank in range(len(olist)):
            for r in range(21):
                for c in range(25):
                    if rm[pair_colour[r][c]] == rank:
                        if mode == "letters":
                            parts.append(letters[r][c])
                        elif mode == "digits":
                            parts.append(str(digits[r][c]))
                        else:
                            parts.append(letters[r][c] + str(digits[r][c]))
        streams[f"{oname}|rank_major_{mode}"] = "".join(parts)
    # permute columns by rank histogram of column
    col_hist_rank = []
    for c in range(25):
        # dominant colour rank in column
        from collections import Counter
        ctr = Counter(pair_colour[r][c] for r in range(21))
        dom = ctr.most_common(1)[0][0]
        col_hist_rank.append((rm[dom], c))
    col_order = [c for _, c in sorted(col_hist_rank)]
    streams[f"{oname}|col_perm_letters"] = "".join(letters[r][c] for r in range(21) for c in col_order)
    streams[f"{oname}|col_perm_digits"] = "".join(str(digits[r][c]) for r in range(21) for c in col_order)

# Inventory author rainbow references from sources
rainbow_refs = []
src = ROOT / "clues/sources"
for p in sorted(src.glob("gemfinderofx-*.md")):
    txt = p.read_text(encoding="utf-8", errors="replace")
    # count emoji and word
    n_emoji = txt.count("🌈")
    n_word = len(re.findall(r"rainbows?", txt, re.I))
    if n_emoji or n_word:
        rainbow_refs.append({"file": p.name, "emoji": n_emoji, "word": n_word})
n_emoji_total = sum(r["emoji"] for r in rainbow_refs)
n_word_total = sum(r["word"] for r in rainbow_refs)
# Distinct posts that are rainbow-themed (from archive titles/known)
# Use n = n_emoji_total, n_word_total, and small fixed set {2,3,5,7} only if inventory supports
iter_counts = sorted(set([n_emoji_total, n_word_total, n_emoji_total + n_word_total] + [2, 3, 5, 7]))
iter_counts = [n for n in iter_counts if 1 <= n <= 20]

# Fixed transform: rotate ORDER by +1 each iteration; apply to reading letters via ORDER
base_stream = "".join(letters[r][c] for r in range(21) for c in range(25))
for n_it in iter_counts:
    o = ORDER
    for _ in range(n_it):
        o = o[1:] + o[0]
    # map each letter through rotated order index -> new letter
    # interpretation: replace letter L with o[ORDER.index(L)]
    mapped = []
    for ch in base_stream:
        mapped.append(o[ORDER.index(ch)])
    streams[f"ORDER_rot_x{n_it}|letters"] = "".join(mapped)
    # also rotate digit matrix rows by n_it
    rot_digits = "".join(str(digits[r][(c + n_it) % 25]) for r in range(21) for c in range(25))
    streams[f"digit_col_rot_x{n_it}"] = rot_digits

for tag, s in streams.items():
    try_stream(tag, s)

sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
result = {
    "hyp": "HYP-002",
    "title": "Rainbow as ordered sequence / permutation",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "colour_classes": classes,
    "orders": orders,
    "rainbow_ref_inventory": rainbow_refs,
    "n_emoji_total": n_emoji_total,
    "n_word_total": n_word_total,
    "iter_counts_used": iter_counts,
    "n_streams": len(streams),
    "totals": {"ec_unique": EC, "ec_raw": EC_RAW, "wif_windows": WIF, "hits": len(HITS)},
    "hit_tags": HITS,
    "solution_file_nonempty": sol,
    "verdict": "HIT" if HITS else "MISS — rainbow-order streams 0 matches",
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("n_streams", "iter_counts_used", "n_emoji_total", "n_word_total", "totals", "solution_file_nonempty", "verdict")}, indent=2))
