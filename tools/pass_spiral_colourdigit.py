#!/usr/bin/env python3
"""Gem Finder 9vw04 — two small untried families (offline research).

Family A (exhausted item 27): spiral reading orders (CW/CCW x 4 corners x outside-in/inside-out)
  over (a) 21x50 char grid, (b) 21x25 pair grid (pair=letter+digit / digit / letter),
  (c) 21x25 letter-only and digit-only matrices; streams raw / O-normalised (grey O letter
  slots '0'->'o' and '0'->'O') / Base58-filtered.

Family B (exhausted item 28): colour-code streams (colour per pair = letter-slot colour):
  special-only ternary (grey0 blue1 lavender2), keep-default quaternary (white/pink=3),
  per-slot 5-colour code (white0 pink1 blue2 grey3 purple4), binary special-vs-default.
  Orders: row-major, column-major, row/col serpentine, all spirals; each +- reverse.

Checks: sliding 51/52 WIF windows (prefix 5 / K,L) -> Base58Check -> EC vs published pubkey;
SHA256 / dSHA256 of stream string; int(stream, base) mod n (decimal + native base) -> priv;
bits -> bytes (first / last 256 bits, MSB/LSB-first) -> priv.
Hit -> written ONLY to /workspace/gemfinder/SOLUTION.txt (chmod 600); never printed.
Colours from clues/grid_meta.json only (audited).
"""
from __future__ import annotations
import json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
SOLUTION = ROOT / "SOLUTION.txt"
LOG = ROOT / "clues/pass_spiral_colourdigit.json"

rows, cols, meta = C.load_grid()
R, CC = 21, 50
P = 25

# ---------- grid with O-normalisation bookkeeping ----------
# letter-slot grey O stored as '0' -> true letter O. Only even columns (letter slots).
def is_grey_O_letter(r, j):
    return (j % 2 == 0) and cols[r][j] == "grey" and rows[r][j] == "0"

n_greyO = sum(is_grey_O_letter(r, j) for r in range(R) for j in range(CC))
assert n_greyO == 20, n_greyO

def char_at(r, j, onorm=None):
    ch = rows[r][j]
    if onorm and is_grey_O_letter(r, j):
        return onorm
    return ch

def pair_letter(r, p, onorm=None):
    return char_at(r, 2 * p, onorm)

def pair_digit(r, p):
    return rows[r][2 * p + 1]

def pair_colour(r, p):
    return cols[r][2 * p]  # letter-slot colour

# ---------- reading orders over an HxW lattice ----------
DIRS = {"R": (0, 1), "D": (1, 0), "L": (0, -1), "U": (-1, 0)}
TURN = {"cw": {"R": "D", "D": "L", "L": "U", "U": "R"},
        "ccw": {"R": "U", "U": "L", "L": "D", "D": "R"}}
# first heading when starting at a corner and hugging the border in the given rotational sense
START_DIR = {
    ("TL", "cw"): "R", ("TL", "ccw"): "D",
    ("TR", "cw"): "D", ("TR", "ccw"): "L",
    ("BR", "cw"): "L", ("BR", "ccw"): "U",
    ("BL", "cw"): "U", ("BL", "ccw"): "R",
}

def spiral(H, W, corner, sense):
    start = {"TL": (0, 0), "TR": (0, W - 1), "BR": (H - 1, W - 1), "BL": (H - 1, 0)}[corner]
    d = START_DIR[(corner, sense)]
    seen = [[False] * W for _ in range(H)]
    r, c = start
    out = []
    while True:
        out.append((r, c)); seen[r][c] = True
        for _ in range(2):
            dr, dc = DIRS[d]
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and not seen[nr][nc]:
                r, c = nr, nc
                break
            d = TURN[sense][d]
        else:
            break
    assert len(out) == H * W
    return out

def spiral_orders(H, W):
    res = {}
    for corner in ("TL", "TR", "BR", "BL"):
        for sense in ("cw", "ccw"):
            path = spiral(H, W, corner, sense)
            res[f"spiral_{corner}_{sense}_outin"] = path
            res[f"spiral_{corner}_{sense}_inout"] = path[::-1]
    return res

def linear_orders(H, W):
    res = {}
    res["rowmajor"] = [(r, c) for r in range(H) for c in range(W)]
    res["colmajor"] = [(r, c) for c in range(W) for r in range(H)]
    serp = []
    for r in range(H):
        cs = range(W) if r % 2 == 0 else range(W - 1, -1, -1)
        serp += [(r, c) for c in cs]
    res["serpentine_rows"] = serp
    serp = []
    for c in range(W):
        rs = range(H) if c % 2 == 0 else range(H - 1, -1, -1)
        serp += [(r, c) for r in rs]
    res["serpentine_cols"] = serp
    return res

# sanity: TL cw outside-in starts along top row left->right
_t = spiral(3, 4, "TL", "cw")
assert _t[:4] == [(0, 0), (0, 1), (0, 2), (0, 3)] and _t[4:6] == [(1, 3), (2, 3)], _t
_t = spiral(3, 4, "TL", "ccw")
assert _t[:3] == [(0, 0), (1, 0), (2, 0)] and _t[3:6] == [(2, 1), (2, 2), (2, 3)], _t

# ---------- stats / dedupe / hit handling ----------
stats = {
    "A": {"streams_raw": 0, "streams_unique": 0, "wif_windows_shaped": 0, "checksum_valid": 0,
          "ec_checks": 0, "hash_candidates": 0, "intmodn_candidates": 0},
    "B": {"streams_raw": 0, "streams_unique": 0, "wif_windows_shaped": 0, "checksum_valid": 0,
          "ec_checks": 0, "hash_candidates": 0, "intmodn_candidates": 0, "bit_candidates": 0},
}
seen_streams = {"A": set(), "B": set()}
seen_priv = set()          # dedupe 32-byte candidate privkeys across everything
seen_wif = set()
HIT = False
ck_valid_examples = []

def write_sol(kind, material, tag):
    global HIT
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    HIT = True

def ec_priv(fam, priv32: bytes, tag: str, kind: str):
    v = int.from_bytes(priv32, "big")
    if not (1 <= v < N) or priv32 in seen_priv:
        return
    seen_priv.add(priv32)
    stats[fam]["ec_checks"] += 1
    stats[fam][kind] += 1
    if C.priv_matches(priv32):
        write_sol("priv32hex", priv32.hex(), tag)

def int_to_priv(v: int):
    v %= N
    return v.to_bytes(32, "big")

def wif_windows(fam, s: str, tag: str):
    for L in (51, 52):
        if len(s) < L:
            continue
        for i in range(len(s) - L + 1):
            w = s[i:i + L]
            if L == 51 and w[0] != "5":
                continue
            if L == 52 and w[0] not in "KL":
                continue
            if not all(ch in C.B58SET for ch in w):
                continue
            if w in seen_wif:
                continue
            seen_wif.add(w)
            stats[fam]["wif_windows_shaped"] += 1
            pl = C.b58check_valid(w)
            if pl is None:
                continue
            stats[fam]["checksum_valid"] += 1
            ck_valid_examples.append({"family": fam, "tag": tag, "len": L,
                                      "has_0_O_I_l": any(c in "0OIl" for c in w)})
            if C.wif_candidate_matches(w):
                stats[fam]["ec_checks"] += 1
                write_sol("wif", w, f"{tag}|win{i}|len{L}")
            elif pl[0] == 0x80 and ((len(pl) == 34 and pl[-1] == 1) or len(pl) == 33):
                stats[fam]["ec_checks"] += 1

def hash_cands(fam, s: str, tag: str):
    b = s.encode()
    ec_priv(fam, C.sha256(b), f"{tag}|sha256", "hash_candidates")
    ec_priv(fam, C.dsha(b), f"{tag}|dsha256", "hash_candidates")

# ======================= FAMILY A =======================
A_streams = []  # (tag, string)

def add_A(tag, s):
    A_streams.append((tag, s))

char_spirals = spiral_orders(R, CC)
pair_spirals = spiral_orders(R, P)

for oname, path in char_spirals.items():
    for onorm in (None, "o", "O"):
        s = "".join(char_at(r, j, onorm) for r, j in path)
        suffix = "" if onorm is None else f"|Oslot->{onorm}"
        add_A(f"chars21x50|{oname}{suffix}", s)
        b58 = "".join(ch for ch in s if ch in C.B58SET)
        add_A(f"chars21x50|{oname}{suffix}|b58filter", b58)

for oname, path in pair_spirals.items():
    for mode in ("pair_LD", "pair_DL", "letter", "digit"):
        for onorm in ((None,) if mode == "digit" else (None, "o", "O")):
            parts = []
            for r, p in path:
                L = pair_letter(r, p, onorm); D = pair_digit(r, p)
                parts.append({"pair_LD": L + D, "pair_DL": D + L, "letter": L, "digit": D}[mode])
            s = "".join(parts)
            suffix = "" if onorm is None else f"|Oslot->{onorm}"
            lattice = "pairs21x25" if mode.startswith("pair") else f"{mode}s21x25"
            add_A(f"{lattice}|{mode}|{oname}{suffix}", s)
            b58 = "".join(ch for ch in s if ch in C.B58SET)
            add_A(f"{lattice}|{mode}|{oname}{suffix}|b58filter", b58)

# full string reverse (chars reversed, so letter+digit inside a pair also swaps) — distinct from
# inside-out traversal for 2-char pair emissions
for tag, st in list(A_streams):
    A_streams.append((tag + "|strrev", st[::-1]))

stats["A"]["streams_raw"] = len(A_streams)
A_unique = []
A_strrev_new = 0
for tag, s in A_streams:
    if s in seen_streams["A"]:
        continue
    seen_streams["A"].add(s)
    A_unique.append((tag, s))
    if tag.endswith("|strrev"):
        A_strrev_new += 1
stats["A"]["streams_unique"] = len(A_unique)

for tag, s in A_unique:
    wif_windows("A", s, tag)
    hash_cands("A", s, tag)
    # int(s) mod n when the stream is numeric (digit-only spirals)
    if s.isdigit():
        ec_priv("A", int_to_priv(int(s, 10)), f"{tag}|dec_intmodn", "intmodn_candidates")

# ======================= FAMILY B =======================
SPECIAL = {"grey", "blue", "purple"}
enc_pair = {
    "special_ternary": {"grey": "0", "blue": "1", "purple": "2"},          # white/pink skipped
    "default3_quaternary": {"grey": "0", "blue": "1", "purple": "2", "white": "3", "pink": "3"},
    "paircolour5": {"white": "0", "pink": "1", "blue": "2", "grey": "3", "purple": "4"},
    "binary_special": {"grey": "1", "blue": "1", "purple": "1", "white": "0", "pink": "0"},
}
slot5 = {"white": "0", "pink": "1", "blue": "2", "grey": "3", "purple": "4"}

pair_orders = {}
pair_orders.update(linear_orders(R, P))
pair_orders.update(spiral_orders(R, P))
for k in list(pair_orders):
    pair_orders[k + "|rev"] = pair_orders[k][::-1]

slot_orders = {}
slot_orders.update(linear_orders(R, CC))
slot_orders.update(spiral_orders(R, CC))
for k in list(slot_orders):
    slot_orders[k + "|rev"] = slot_orders[k][::-1]

B_streams = []  # (tag, string, kind) kind in {ternary, quat, base5, bits}
for oname, path in pair_orders.items():
    for ename, mp in enc_pair.items():
        s = "".join(mp[pair_colour(r, p)] for r, p in path if pair_colour(r, p) in mp)
        kind = {"special_ternary": "ternary", "default3_quaternary": "quat",
                "paircolour5": "base5", "binary_special": "bits"}[ename]
        B_streams.append((f"{ename}|pairs21x25|{oname}", s, kind))
for oname, path in slot_orders.items():
    s = "".join(slot5[cols[r][j]] for r, j in path)
    B_streams.append((f"slotcolour5|slots21x50|{oname}", s, "base5"))

# "rev" orders already cover traversal reversal == string reversal for 1-symbol-per-cell encodings

stats["B"]["streams_raw"] = len(B_streams)
B_unique = []
for tag, s, kind in B_streams:
    if s in seen_streams["B"]:
        continue
    seen_streams["B"].add(s)
    B_unique.append((tag, s, kind))
stats["B"]["streams_unique"] = len(B_unique)

lengths = {}
for tag, s, kind in B_unique:
    lengths.setdefault(tag.split("|")[0], set()).add(len(s))
    wif_windows("B", s, tag)
    hash_cands("B", s, tag)
    if not s:
        continue
    ec_priv("B", int_to_priv(int(s, 10)), f"{tag}|as_decimal_intmodn", "intmodn_candidates")
    native = {"ternary": 3, "quat": 4, "base5": 5, "bits": 2}[kind]
    if native != 10:
        ec_priv("B", int_to_priv(int(s, native)), f"{tag}|base{native}_intmodn", "intmodn_candidates")
    if kind == "bits":
        if len(s) >= 256:
            for which, seg in (("first256", s[:256]), ("last256", s[-256:])):
                ec_priv("B", int(seg, 2).to_bytes(32, "big"), f"{tag}|{which}|msb", "bit_candidates")
                ec_priv("B", int(seg[::-1], 2).to_bytes(32, "big"), f"{tag}|{which}|lsb", "bit_candidates")
        # whole stream as bytes, zero-padded on the RIGHT to a byte boundary (leading zero bits kept)
        pad = (-len(s)) % 8
        bb = int(s + "0" * pad, 2).to_bytes((len(s) + pad) // 8, "big")
        ec_priv("B", bb[-32:], f"{tag}|allbits_low32B", "bit_candidates")
        ec_priv("B", bb[:32], f"{tag}|allbits_high32B", "bit_candidates")
        ec_priv("B", C.sha256(bb), f"{tag}|allbits_sha256", "bit_candidates")

# ======================= summary =======================
out = {
    "task": "Family A spiral reading orders (item 27) + Family B colour-code digit/bit streams (item 28)",
    "date": datetime.now(ZoneInfo("Asia/Singapore")).strftime("%Y-%m-%d %H:%M Asia/Singapore"),
    "input": "clues/grid_meta.json (chars + colours; audited 1050/1050)",
    "grey_O_letter_slots_normalised": n_greyO,
    "family_A": {
        "spirals": "CW/CCW x corners TL/TR/BR/BL x outside-in/inside-out = 16 per lattice",
        "lattices": ["chars21x50", "pairs21x25 (letter+digit, digit+letter)", "letters21x25", "digits21x25"],
        "variants": ["raw", "Oslot->o", "Oslot->O", "b58filter"],
        "extra_full_string_reverse_variants": "added; new unique streams contributed by them",
        "strrev_new_unique": A_strrev_new,
        **stats["A"],
    },
    "family_B": {
        "encodings": {
            "special_ternary": "per pair: grey=0 blue=1 lavender=2, white/pink skipped",
            "default3_quaternary": "per pair: grey=0 blue=1 lavender=2 white/pink=3",
            "paircolour5": "per pair: white=0 pink=1 blue=2 grey=3 purple=4",
            "slotcolour5": "per slot (1050): white=0 pink=1 blue=2 grey=3 purple=4",
            "binary_special": "per pair: special(grey/blue/lavender)=1 else 0",
        },
        "orders": "rowmajor, colmajor, serpentine_rows, serpentine_cols, 16 spirals; each + reverse = 40",
        "stream_lengths": {k: sorted(v) for k, v in lengths.items()},
        **stats["B"],
    },
    "checksum_valid_examples": ck_valid_examples,
    "hit": HIT,
    "solution_written": SOLUTION.exists() and HIT,
    "example_streams": {
        "A_chars_TL_cw": next(s for t, s in A_unique if t == "chars21x50|spiral_TL_cw_outin"),
        "B_special_ternary_rowmajor": next(s for t, s, k in B_unique if t == "special_ternary|pairs21x25|rowmajor"),
        "B_binary_rowmajor": next(s for t, s, k in B_unique if t == "binary_special|pairs21x25|rowmajor"),
    },
}
LOG.write_text(json.dumps(out, indent=2))
print(json.dumps({k: v for k, v in out.items() if k != "example_streams"}, indent=1))
print("example A:", out["example_streams"]["A_chars_TL_cw"][:80])
print("example B ternary:", out["example_streams"]["B_special_ternary_rowmajor"])
