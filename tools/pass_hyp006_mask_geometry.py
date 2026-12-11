#!/usr/bin/env python3
"""HYP-006: Mask geometry / 25-gap role — anchors as coordinates, not mask-fill.

Mask ******9vw04********************9vw04; token starts at 6 and 31; gap 25 = pair-row width.

Offline. Hits -> SOLUTION.txt. Never print secrets.
"""
from __future__ import annotations
import json, os, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from coincurve import PrivateKey

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import _canon as canon

ROOT = Path("/workspace/gemfinder")
LOG = ROOT / "clues/pass_hyp006_mask_geometry.json"
SOLUTION = ROOT / "SOLUTION.txt"
N = C.N_ORDER
MASK = "******9vw04********************9vw04"
assert len(MASK) == 36 and MASK[6:11] == "9vw04" and MASK[31:36] == "9vw04"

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
    b = s.encode()
    for suffix, dig in [("|sha", C.sha256(b)), ("|dsha", C.dsha(b)),
                        ("|pipe_sha", C.sha256(b"9vw04|" + b)),
                        ("|pipe_dsha", C.dsha(b"9vw04|" + b))]:
        ec_check(tag + suffix, dig)
    filt = "".join(ch for ch in s if ch in C.B58SET)
    global WIF
    for L in (51, 52):
        if len(filt) < L: continue
        step = max(1, (len(filt) - L + 1) // 100)  # ~100 windows max
        for i in range(0, len(filt) - L + 1, step):
            w = filt[i:i + L]
            WIF += 1
            if C.wif_candidate_matches(w):
                write_sol("wif", w, tag + f"|wif{L}@{i}")


WRITE = False
planted = C.dsha(b"hyp006-selftest")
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

letters = canon.letters()
digits = canon.digits()
rows = canon.glyph_rows()
N_PAIRS, N_ROWS = 25, 21

streams = {}

# 1) Anchors as coordinates into 21x25 pair matrix
for start in (6, 31):
    # stride 25 from start mod 525
    seq_L, seq_D, seq_P = [], [], []
    for k in range(525):
        i = (start + k * 25) % 525
        r, c = divmod(i, 25)
        seq_L.append(letters[r][c])
        seq_D.append(str(digits[r][c]))
        seq_P.append(letters[r][c] + str(digits[r][c]))
    # first 21 steps = one per row-ish
    streams[f"anchor{start}|stride25|letters21"] = "".join(seq_L[:21])
    streams[f"anchor{start}|stride25|digits21"] = "".join(seq_D[:21])
    streams[f"anchor{start}|stride25|pairs21"] = "".join(seq_P[:21])
    streams[f"anchor{start}|stride25|letters525"] = "".join(seq_L)
    streams[f"anchor{start}|stride25|digits525"] = "".join(seq_D)

    # 25 cells between anchors wrapped from start
    between = []
    for k in range(25):
        i = (start + k) % 525
        r, c = divmod(i, 25)
        between.append(letters[r][c] + str(digits[r][c]))
    streams[f"anchor{start}|next25pairs"] = "".join(between)

    # diagonals from (r0,c0) where start = 25*r0+c0
    r0, c0 = divmod(start % 525, 25)
    for dr, dc, name in [(1, 1, "diag"), (1, -1, "antidiag"), (1, 3, "d1_3"), (1, 4, "d1_4")]:
        seq = []
        r, c = r0, c0
        for _ in range(21):
            if 0 <= r < 21 and 0 <= c < 25:
                seq.append(letters[r][c] + str(digits[r][c]))
            r += dr; c += dc
        streams[f"anchor{start}|{name}"] = "".join(seq)

# 2) Split glyph rows by mask structure mapped to 50 positions
# mask 36 chars; map onto 50 glyphs: document scaling
# Mapping A: mask positions 0..35 align to glyph 0..35 (truncate last 14)
# Mapping B: scale 36 -> 50: glyph_i corresponds to mask floor(i*36/50)
# Mapping C: center mask in row (pad 7 each side): mask at glyphs 7..42
# Segments of mask: [0:6]=******, [6:11]=9vw04, [11:31]=****..., [31:36]=9vw04

def mask_segments_on_row(row: str, mapping: str):
    """Return dict of extracted pieces under * vs token for one row."""
    if mapping == "trunc36":
        # use first 36 glyphs
        aligned = list(row[:36])
        mask_chars = list(MASK)
    elif mapping == "scale50":
        aligned = list(row)
        mask_chars = [MASK[min(35, i * 36 // 50)] for i in range(50)]
    elif mapping == "center":
        # pad mask to 50 with '?' (neither * nor token) on sides: 7 + 36 + 7
        pad = "?" * 7 + MASK + "?" * 7
        assert len(pad) == 50
        aligned = list(row)
        mask_chars = list(pad)
    else:
        raise ValueError(mapping)
    under_star, under_tok, under_q = [], [], []
    for g, m in zip(aligned, mask_chars):
        if m == "*":
            under_star.append(g)
        elif m in "9vw04":
            under_tok.append(g)
        else:
            under_q.append(g)
    # also structural slices on 50-glyph using 6+5+20+5 scaled
    return {
        "star": "".join(under_star),
        "tok": "".join(under_tok),
        "other": "".join(under_q),
    }

for mapping in ("trunc36", "scale50", "center"):
    all_star, all_tok = [], []
    for r, row in enumerate(rows):
        parts = mask_segments_on_row(row, mapping)
        all_star.append(parts["star"])
        all_tok.append(parts["tok"])
        streams[f"map:{mapping}|row{r}|star"] = parts["star"]
        streams[f"map:{mapping}|row{r}|tok"] = parts["tok"]
    streams[f"map:{mapping}|all_star"] = "".join(all_star)
    streams[f"map:{mapping}|all_tok"] = "".join(all_tok)

# 3) Overlay on flat 525-pair stream
flat_pairs = [letters[r][c] + str(digits[r][c]) for r in range(21) for c in range(25)]
# repeat mask over pairs: mask is 36 chars but pairs are 2-char — use mask over pair-index
# pair i covered by MASK[i % 36]
star_pairs, tok_pairs = [], []
for i, p in enumerate(flat_pairs):
    m = MASK[i % 36]
    if m == "*":
        star_pairs.append(p)
    else:
        tok_pairs.append(p)
streams["flat525|under_star_pairs"] = "".join(star_pairs)
streams["flat525|under_tok_pairs"] = "".join(tok_pairs)

# 4) every pair-column congruent to start_col (6 or 6%25=6, 31%25=6 — both -> col 6!)
# 31 mod 25 = 6, so both anchors share column class 6
for start_col in sorted({6, 31 % 25, 0, 4, 9}):  # include token digit cols 9,0,4 as extras documented
    col_letters = "".join(letters[r][start_col] for r in range(21) if start_col < 25)
    col_digits = "".join(str(digits[r][start_col]) for r in range(21) if start_col < 25)
    streams[f"colmod|{start_col}|letters"] = col_letters
    streams[f"colmod|{start_col}|digits"] = col_digits
    # all columns ≡ start_col (mod ?) — here exactly column start_col
    # also columns where c % 5 == start_col % 5
    mod = start_col % 5 if start_col >= 5 else start_col
    sel_L = "".join(letters[r][c] for r in range(21) for c in range(25) if c % 5 == (start_col % 5))
    sel_D = "".join(str(digits[r][c]) for r in range(21) for c in range(25) if c % 5 == (start_col % 5))
    streams[f"colmod5|{start_col}|letters"] = sel_L
    streams[f"colmod5|{start_col}|digits"] = sel_D

# Note: both token starts share residue 6 mod 25
streams["note_anchor_cols"] = f"6_and_31mod25={6 % 25}_{31 % 25}"

# Limit EC: only hash full streams + a sample of per-row (first/last/middle)
priority = [k for k in streams if "all_" in k or "flat525" in k or "stride25|letters21" in k
            or "stride25|digits21" in k or "stride25|pairs21" in k or "next25" in k
            or "diag" in k or "d1_" in k or "colmod|" in k or "colmod5|" in k
            or k.endswith("|letters525") or k.endswith("|digits525")]
# also a few row samples
for mapping in ("trunc36", "scale50", "center"):
    for r in (0, 10, 20):
        priority.append(f"map:{mapping}|row{r}|star")
        priority.append(f"map:{mapping}|row{r}|tok")

done = set()
for tag in priority:
    if tag in streams and tag not in done:
        try_stream(tag, streams[tag])
        done.add(tag)

sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
result = {
    "hyp": "HYP-006",
    "title": "Mask geometry / 25-gap as coordinates",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "mask": MASK,
    "anchor_note": "token starts 6 and 31; 31%25=6 so both select pair-column 6",
    "n_streams_built": len(streams),
    "n_streams_tested": len(done),
    "totals": {"ec_unique": EC, "ec_raw": EC_RAW, "wif_windows": WIF, "hits": len(HITS)},
    "hit_tags": HITS,
    "solution_file_nonempty": sol,
    "verdict": "HIT" if HITS else "MISS — mask-geometry streams 0 matches",
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("anchor_note", "n_streams_built", "n_streams_tested", "totals", "solution_file_nonempty", "verdict")}, indent=2))
