#!/usr/bin/env python3
"""Recompute digit-stream lag / 2D equality rates from the canonical pair matrix.

Input : clues/grid_meta.json (via _canon.py)
Output: research/results/lag_stats.json + human report on stdout.

Representation under test (the ONLY representation this script claims numbers for)
  * Stream S = the 525 digits of the 21 x 25 pair matrix, row-major:
        S[i] = digit(r, c) where i = 25*r + c, r in 0..20, c in 0..24.
  * Linear lag L equality rate = mean(S[i] == S[i+L]) over i with i+L < 525.
  * 2D offset (dr, dc) equality rate = mean(digit(r,c) == digit(r+dr, c+dc)) over
        valid (r,c) with no wrap (r+dr in 0..20, c+dc in 0..24). No wrap-around.

Null models (deterministic seeds)
  * shuffle_rows: permute the 21 rows (seed 0).
  * shuffle_cols: permute the 25 columns identically for every row (seed 1).
  * shuffle_within_rows: independently permute columns inside each row (seed 2).
  * global_shuffle: permute all 525 digits (seed 3).
  Chance level for uniform independent digits is 0.1.

What this does NOT prove: that a lag peak encodes a cipher step, BSGS walk, or key
derivation. An elevated equality rate is a structural observation; geometric coincidence
with (1,+3)/(1,+4) under this flattening is noted separately.
"""
from __future__ import annotations
import json, random, sys
from pathlib import Path
import _canon as C

OUT = C.ROOT / "research" / "results" / "lag_stats.json"
N_R, N_C = C.N_ROWS, C.N_PAIRS
digits = C.digits()  # 21x25 ints


def flatten(mat):
    return [mat[r][c] for r in range(N_R) for c in range(N_C)]


def lag_eq(stream, L):
    n = len(stream) - L
    if n <= 0:
        return None
    hits = sum(1 for i in range(n) if stream[i] == stream[i + L])
    return {"lag": L, "n": n, "hits": hits, "rate": hits / n}


def offset_eq(mat, dr, dc):
    hits = n = 0
    for r in range(N_R):
        for c in range(N_C):
            rr, cc = r + dr, c + dc
            if 0 <= rr < N_R and 0 <= cc < N_C:
                n += 1
                if mat[r][c] == mat[rr][cc]:
                    hits += 1
    return {"dr": dr, "dc": dc, "n": n, "hits": hits, "rate": (hits / n) if n else None}


def nulls(mat, offsets, lags):
    def apply(fn, seed):
        rng = random.Random(seed)
        m2 = fn(mat, rng)
        return {
            "linear": [lag_eq(flatten(m2), L) for L in lags],
            "offsets": [offset_eq(m2, *o) for o in offsets],
        }

    def shuffle_rows(m, rng):
        rows = [list(r) for r in m]
        rng.shuffle(rows)
        return rows

    def shuffle_cols(m, rng):
        perm = list(range(N_C)); rng.shuffle(perm)
        return [[row[c] for c in perm] for row in m]

    def shuffle_within(m, rng):
        out = []
        for row in m:
            r = list(row); rng.shuffle(r); out.append(r)
        return out

    def global_shuffle(m, rng):
        flat = flatten(m); rng.shuffle(flat)
        return [flat[r * N_C:(r + 1) * N_C] for r in range(N_R)]

    return {
        "shuffle_rows_seed0": apply(shuffle_rows, 0),
        "shuffle_cols_seed1": apply(shuffle_cols, 1),
        "shuffle_within_rows_seed2": apply(shuffle_within, 2),
        "global_shuffle_seed3": apply(global_shuffle, 3),
    }


# Within-row hard rule: lag 1,2,3 on the digit stream should be 0 for positions that stay in-row.
# Report both the full linear lag (which also spans row boundaries) and the in-row-only rate.
def inrow_lag(mat, L):
    hits = n = 0
    for r in range(N_R):
        for c in range(N_C - L):
            n += 1
            if mat[r][c] == mat[r][c + L]:
                hits += 1
    return {"lag": L, "scope": "within_row_only", "n": n, "hits": hits, "rate": hits / n}


lags_of_interest = [1, 2, 3, 9, 10, 19, 20, 25, 28, 29, 38, 39, 48, 49]
offsets_of_interest = [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4),
                       (1, -3), (1, -4), (2, 0), (2, 3), (2, 4)]
stream = flatten(digits)

report = {
    "representation": {
        "description": "21x25 digit matrix from pair digit-slots, row-major flatten i=25*r+c",
        "n_rows": N_R, "n_cols": N_C, "n_digits": len(stream),
        "source": "clues/grid_meta.json:chars via research/scripts/_canon.py",
        "note": "Linear lag L maps to (dr, dc) = (1, L-25) ONLY when L is near 25 and the "
                "destination column stays in-range; see boundary_crossings below.",
    },
    "chance_level_uniform": 0.1,
    "within_row_hard_rule": [inrow_lag(digits, L) for L in (1, 2, 3)],
    "linear_lags": [lag_eq(stream, L) for L in lags_of_interest],
    "offsets_2d": [offset_eq(digits, *o) for o in offsets_of_interest],
    "geometric_identity": {
        "claim": "For a 25-column row-major flatten, i+28 = 25(r+1)+(c+3) and "
                 "i+29 = 25(r+1)+(c+4) when c+3 (resp. c+4) < 25.",
        "lag28_equals_offset_1_3_when_no_wrap": True,
        "lag29_equals_offset_1_4_when_no_wrap": True,
        "boundary_crossings": {
            "lag_28_cross_row": {
                "when": "c >= 22 (c+3 >= 25)",
                "count_of_sources": sum(1 for r in range(N_R) for c in range(N_C)
                                       if (25 * r + c + 28) < 525 and c + 3 >= 25),
                "note": "For those sources, i+28 lands on row r+2 (or later), not (r+1,c+3).",
            },
            "lag_29_cross_row": {
                "when": "c >= 21 (c+4 >= 25)",
                "count_of_sources": sum(1 for r in range(N_R) for c in range(N_C)
                                       if (25 * r + c + 29) < 525 and c + 4 >= 25),
            },
        },
        "interpretation": "Geometric identity of index arithmetic. Not proof of a cipher step.",
    },
}
report["null_models"] = nulls(digits, [(1, 3), (1, 4)], [28, 29])
# Also report equality rates on alternate streams for context (not the claimed source).
alt = {}
glyphs = C.glyph_rows()
flat1050 = [int(ch) if ch.isdigit() else -1 for r in glyphs for ch in r]
# digit-only already covered; letter ORDER-index stream:
ORDER = C.order()
Lmat = C.letters()
idx_stream = [ORDER.index(Lmat[r][c]) for r in range(N_R) for c in range(N_C)]
alt["letter_ORDER_index_row_major_525"] = {
    "lag_28": lag_eq(idx_stream, 28),
    "lag_29": lag_eq(idx_stream, 29),
    "offset_1_3": offset_eq([[ORDER.index(Lmat[r][c]) for c in range(N_C)] for r in range(N_R)], 1, 3),
    "offset_1_4": offset_eq([[ORDER.index(Lmat[r][c]) for c in range(N_C)] for r in range(N_R)], 1, 4),
}
# glyph 1050 digit-equality only where both ends are digits (skip letter slots)
def lag_eq_digit_glyphs(flat, L):
    hits = n = 0
    for i in range(len(flat) - L):
        if flat[i] < 0 or flat[i + L] < 0:
            continue
        n += 1
        if flat[i] == flat[i + L]:
            hits += 1
    return {"lag": L, "n": n, "hits": hits, "rate": (hits / n) if n else None}
alt["glyph_1050_digit_slots_only"] = {
    "lag_28": lag_eq_digit_glyphs(flat1050, 28),
    "lag_29": lag_eq_digit_glyphs(flat1050, 29),
    "note": "Different representation; rates here are NOT the claimed lag-28/29 figure.",
}
report["alternate_representations_not_the_claimed_source"] = alt

OUT.write_text(json.dumps(report, indent=2) + "\n")
print("Wrote", OUT)
print("=== Within-row (hard local spacing) ===")
for x in report["within_row_hard_rule"]:
    print(f"  in-row lag {x['lag']}: rate={x['rate']:.4f}  hits={x['hits']}/{x['n']}")
print("=== Linear lags on 525 digit stream ===")
for x in report["linear_lags"]:
    print(f"  lag {x['lag']:2d}: rate={x['rate']:.4f}  hits={x['hits']}/{x['n']}")
print("=== 2D offsets (no wrap) ===")
for x in report["offsets_2d"]:
    print(f"  (dr,dc)=({x['dr']:+d},{x['dc']:+d}): rate={x['rate']:.4f}  hits={x['hits']}/{x['n']}")
print("=== Null models at lag 28/29 and (1,+3)/(1,+4) ===")
for name, blk in report["null_models"].items():
    L28 = next(x for x in blk["linear"] if x["lag"] == 28)
    L29 = next(x for x in blk["linear"] if x["lag"] == 29)
    o13 = next(x for x in blk["offsets"] if x["dr"] == 1 and x["dc"] == 3)
    o14 = next(x for x in blk["offsets"] if x["dr"] == 1 and x["dc"] == 4)
    print(f"  {name}: L28={L28['rate']:.3f} L29={L29['rate']:.3f} "
          f"(1,3)={o13['rate']:.3f} (1,4)={o14['rate']:.3f}")
print("=== Boundary crossings ===")
print(json.dumps(report["geometric_identity"]["boundary_crossings"], indent=2))
print("RESULT: OK (observational; not a cipher proof)")
