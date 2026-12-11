#!/usr/bin/env python3
"""HYP-041: grind the USER's adjusted tables (2026-12-11) as the cell->symbol definition.

Two user artifacts:
  - table_diagonal_SIGFED.png : 26-col display grid, red anti-diagonal cell per row = the
    EMPTY/omitted cell, spelling OMITTED = SIGFEDCAPNQXLHKJMBORZ.
  - table_mirror_rightshift.png : header "column index k (p+r) mod 26 - mirror / right-shift".
    Each row r0 (0-indexed) places display slot k at column (k + r0) % 26; hole at (r0+25)%26.

Pipeline: generate streams -> cheap filter (must contain 9vw04 token) -> EC check survivors.
Offline only. Hits -> SOLUTION.txt chmod 600 only. Never print WIF/privkey.
"""
import sys, os, json, itertools
sys.path.insert(0, "/workspace/gemfinder/tools")
from common_gf import (load_grid, priv_matches, wif_candidate_matches, b58check_valid,
                       b58encode, dsha, priv_to_wif_c, BASE58, B58SET, TOKENS)
from coincurve import PrivateKey

ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"   # 21 chars, OMITTED[r0]=ORDER[(25-r0)%26]
ROOT = "/workspace/gemfinder"
OUTDIR = os.path.join(ROOT, "research/user_table_2026-12-11")
TARGET = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
MASK = "******9vw04********************9vw04"   # 36-char mask template
HOLE = ("#", "#")

# ---------------------------------------------------------------- load / parse
rows_raw, colours, meta = load_grid()
chars = meta["chars"]
NR = len(chars)                                   # 21
# per display-row: list of 25 (letter,digit) in display order; letter '0' => 'O'
disp = []
for row in chars:
    pairs = [(row[i], row[i+1]) for i in range(0, len(row), 2)]
    disp.append([("O" if a == "0" else a, b) for a, b in pairs])

# digit lookup digit_of[r0][letter]
digit_of = [{L: d for (L, d) in dr} for dr in disp]

def letter_at_slot(r0, k):
    # display grid: ORDER[(k - r0) % 26] but skipping the omitted letter.
    # disp already stores the 25 present letters in order, so just index.
    return disp[r0][k]            # (letter,digit)

# ---------------------------------------------------------------- build 26-col remapped grids
# Family A/B geometry: mirror grid, cell (r0,col). col=(k+r0)%26, hole at hole_col.
def build_mirror(hole_rule):
    """Return grid[r0] = list length 26 of (letter,digit) or HOLE, per hole_rule."""
    g = []
    for r0 in range(NR):
        rowcells = [HOLE]*26
        hc = hole_rule(r0)
        # place the 25 display slots into the 25 non-hole columns, left-to-right
        cols = [c for c in range(26) if c != hc]
        for k in range(25):
            rowcells[cols[k]] = disp[r0][k]
        g.append(rowcells)
    return g

HOLE_RULES = {
    "h=(r+25)%26":  lambda r0: (r0+25) % 26,     # user's stated wrap-hole
    "h=r%26":       lambda r0: r0 % 26,
    "h=(25-r)%26":  lambda r0: (25-r0) % 26,      # ORDER index of omitted letter
}

mirror_grids = {name: build_mirror(rule) for name, rule in HOLE_RULES.items()}

# ---------------------------------------------------------------- stream helpers
def letters_stream(cells):
    return "".join(c[0] for c in cells if c != HOLE)
def digits_stream(cells):
    return "".join(c[1] for c in cells if c != HOLE)
def mixed_stream(cells):
    return "".join((c[0]+c[1]) for c in cells if c != HOLE)

# ---------------------------------------------------------------- stream generation
streams = {}   # name -> string
def add(name, s):
    if s:
        streams[name] = s

# ---- C: omitted diagonal streams
add("omitted", OMITTED)
add("fedcap", OMITTED[3:9])
# digits along the highlighted anti-diagonal (empty cells) -> they are empty, so use
# the digit that the omitted letter carries elsewhere / neighbour digit:
# neighbour digit = digit of last present cell in that row
add("omitted_rowlastdigit", "".join(disp[r0][-1][1] for r0 in range(NR)))
# digit of the omitted letter as it appears in OTHER rows (first occurrence)
def omit_digit(r0):
    L = OMITTED[r0]
    for rr in range(NR):
        if L in digit_of[rr]:
            return digit_of[rr][L]
    return ""
add("omitted_crossrow_digit", "".join(omit_digit(r0) for r0 in range(NR)))

# ---- A: full-grid reading orders over each hole rule
for gname, g in mirror_grids.items():
    # row-major
    rm_letters = "".join(letters_stream(g[r0]) for r0 in range(NR))
    rm_digits  = "".join(digits_stream(g[r0]) for r0 in range(NR))
    rm_mixed   = "".join(mixed_stream(g[r0]) for r0 in range(NR))
    add(f"A|{gname}|rowmajor|L", rm_letters)
    add(f"A|{gname}|rowmajor|D", rm_digits)
    add(f"A|{gname}|rowmajor|LD", rm_mixed)
    # row-major reversed
    add(f"A|{gname}|rowmajorRev|D", rm_digits[::-1])
    add(f"A|{gname}|rowmajorRev|LD", rm_mixed[::-1])
    # mirror within row (right-to-left)
    rl_mixed = "".join("".join((c[0]+c[1]) for c in g[r0][::-1] if c != HOLE) for r0 in range(NR))
    add(f"A|{gname}|rowRL|LD", rl_mixed)
    rl_digits = "".join("".join(c[1] for c in g[r0][::-1] if c != HOLE) for r0 in range(NR))
    add(f"A|{gname}|rowRL|D", rl_digits)
    # column-major (down each col, skipping holes)
    cm_digits = []
    cm_mixed = []
    for col in range(26):
        for r0 in range(NR):
            cell = g[r0][col]
            if cell != HOLE:
                cm_digits.append(cell[1]); cm_mixed.append(cell[0]+cell[1])
    add(f"A|{gname}|colmajor|D", "".join(cm_digits))
    add(f"A|{gname}|colmajor|LD", "".join(cm_mixed))
    # wrap-hole aware diagonal: read column = (r0 + off)%26 per row, varying offset
    for off in range(26):
        diag = []
        for r0 in range(NR):
            cell = g[r0][(r0+off) % 26]
            if cell != HOLE:
                diag.append(cell[0]+cell[1])
        add(f"A|{gname}|diag{off}|LD", "".join(diag))
        diagd = []
        for r0 in range(NR):
            cell = g[r0][(r0+off) % 26]
            if cell != HOLE:
                diagd.append(cell[1])
        add(f"A|{gname}|diag{off}|D", "".join(diagd))

# ---- B: Vigenere/caesar lookup sheets. For plaintext index p, row r: col=(p +/- r)%26
# Read letter and/or digit at that cell. Use mirror grid h=(r+25)%26 as the "sheet".
sheet = mirror_grids["h=(r+25)%26"]
def cell_or_neighbour(r0, col):
    cell = sheet[r0][col % 26]
    if cell != HOLE:
        return cell
    # take right neighbour non-hole
    for d in range(1, 26):
        c2 = sheet[r0][(col+d) % 26]
        if c2 != HOLE:
            return c2
    return HOLE
B_FORMS = {
    "p+r":   lambda p, r: (p + r),
    "p-r":   lambda p, r: (p - r),
    "r-p":   lambda p, r: (r - p),
    "p+2r":  lambda p, r: (p + 2*r),
    "mir":   lambda p, r: (25 - ((p + r) % 26)),
}
# build 52-length streams by sampling (p,r). p sequence driven by mask-position / running index.
# Several p-sequences; r cycles over rows.
def psec_identity(n): return [i % 26 for i in range(n)]
def psec_order(n):    return [ORDER.index("ABCDEFGHIJKLMNOPQRSTUVWXYZ"[i % 26]) if "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[i%26] in ORDER else 0 for i in range(n)]
P_SEQS = {"ident": psec_identity}
for fname, f in B_FORMS.items():
    for pname, pf in P_SEQS.items():
        pseq = pf(60)
        dstream = []
        lstream = []
        for i, p in enumerate(pseq):
            r0 = i % NR
            col = f(p, r0) % 26
            cell = cell_or_neighbour(r0, col)
            if cell != HOLE:
                dstream.append(cell[1]); lstream.append(cell[0])
        add(f"B|{fname}|{pname}|D", "".join(dstream))
        add(f"B|{fname}|{pname}|LD", "".join(x+y for x,y in zip(lstream,dstream)))

# ---- D: digit lag (1,+3)/(1,+4) on 26-col remapped grid
for gname, g in mirror_grids.items():
    for dr, dc in [(1,3),(1,4),(1,-3),(1,-4)]:
        seq = []
        for r0 in range(NR):
            for col in range(26):
                cell = g[r0][col]
                if cell == HOLE:
                    continue
                r2, c2 = r0+dr, (col+dc) % 26
                if 0 <= r2 < NR:
                    nxt = g[r2][c2]
                    if nxt != HOLE:
                        seq.append(nxt[1])
        add(f"D|{gname}|lag{dr}_{dc}|D", "".join(seq))

# ---------------------------------------------------------------- mask overlay (E) utilities
def mask_windows(stream, mask):
    """Slide mask over stream; where mask has literal chars they must match (token positions).
       Return the full-length windows where literals match (candidate WIF-ish windows)."""
    outs = []
    L = len(mask)
    lit = [(i, ch) for i, ch in enumerate(mask) if ch != "*"]
    for start in range(0, len(stream)-L+1):
        w = stream[start:start+L]
        if all(w[i] == ch for i, ch in lit):
            outs.append(w)
    return outs

# ---------------------------------------------------------------- scanning
def token_in(s):
    return any(t in s for t in TOKENS)

def token_count(s):
    return sum(s.count(t) for t in TOKENS)

# WIF-shaped substring scan: scan a stream for 51/52-char Base58 windows starting '5'/'K'/'L'
def wif_windows(s):
    out = []
    n = len(s)
    for L in (51, 52):
        for i in range(0, n-L+1):
            w = s[i:i+L]
            if w[0] in "5KL" and all(ch in B58SET for ch in w):
                out.append(w)
    return out

# ---------------------------------------------------------------- CONTROL PLANT
def plant_control():
    """Plant a known WIF into a synthetic stream; confirm the extractor+decoder recovers it.
       Uses a throwaway key (NOT the target). Proves the pipeline end-to-end."""
    priv = bytes.fromhex("11"*32)
    wif = priv_to_wif_c(priv)                       # compressed WIF, 52 chars, starts K/L
    synth = "ZZZZZ" + wif + "QQQQQ" + wif + "XXXX"  # token appears twice (control analog)
    found = wif_windows(synth)
    ok_extract = wif in found
    # decode back
    ok_decode = False
    for w in found:
        pl = b58check_valid(w)
        if pl and pl[0] == 0x80:
            pr = pl[1:-1] if (len(pl) == 34 and pl[-1] == 1) else pl[1:]
            if pr == priv:
                ok_decode = True
    return {"wif_len": len(wif), "extracted": ok_extract, "decoded": ok_decode,
            "windows_found": len(found)}

# ---------------------------------------------------------------- RUN
results = {"streams_total": 0, "streams_with_token": [], "wif_windows_checked": 0,
           "ec_checked": 0, "hits": [], "control": None, "token_streams_detail": []}

control = plant_control()
results["control"] = control

# 1) cheap filter: which streams literally contain 9vw04
for name, s in streams.items():
    results["streams_total"] += 1
    tc = token_count(s)
    if tc:
        results["streams_with_token"].append(name)
        results["token_streams_detail"].append({"name": name, "count": tc, "len": len(s)})

# 2) EC-check: survivors = WIF windows from (a) token-bearing streams first, then all streams
checked_privs = set()
def ec_check_stream(name, s, mask_mode=False):
    global results
    wins = wif_windows(s)
    # also mask-overlay windows mapped onto Base58 alphabet positions (E)
    results["wif_windows_checked"] += len(wins)
    for w in wins:
        results["ec_checked"] += 1
        try:
            if wif_candidate_matches(w):
                results["hits"].append({"stream": name, "wif_len": len(w)})
                return w
        except Exception:
            pass
    return None

# priority pass: token streams
hit = None
for name in results["streams_with_token"]:
    h = ec_check_stream(name, streams[name])
    if h: hit = (name, h); break

# full pass: every stream (WIF-shaped windows), if no hit yet
if not hit:
    for name, s in streams.items():
        h = ec_check_stream(name, s)
        if h:
            hit = (name, h); break

# 3) E: mask overlay -> build Base58 streams by substituting digits/letters; check windows
# Overlay mask on digit streams: require the 9vw04 tokens to land, take surrounding window.
mask_hits = 0
for name, s in list(streams.items()):
    if "|D" in name or name.endswith("D"):
        for w in mask_windows(s, MASK):
            mask_hits += 1
            # window already Base58-ish? try as suffix of a WIF — just EC any 51/52 slice
            for sub in wif_windows(w):
                results["ec_checked"] += 1
                try:
                    if wif_candidate_matches(sub):
                        results["hits"].append({"stream": "E|"+name, "wif_len": len(sub)})
                        hit = ("E|"+name, sub)
                except Exception:
                    pass
results["mask_overlay_windows"] = mask_hits

# ---------------------------------------------------------------- OUTPUT
with open(os.path.join(OUTDIR, "results.json"), "w") as f:
    json.dump(results, f, indent=2)

if hit:
    # HIT: write SOLUTION.txt and chmod 600. Do NOT print contents.
    name, wif = hit
    sp = os.path.join(ROOT, "SOLUTION.txt")
    with open(sp, "w") as f:
        f.write(wif + "\n")
    os.chmod(sp, 0o600)
    print("HIT -> SOLUTION.txt written (contents withheld). stream:", name)
else:
    print("NO HIT")

print("streams_total:", results["streams_total"])
print("streams_with_token:", len(results["streams_with_token"]))
print("token streams:", results["streams_with_token"])
print("wif_windows_checked:", results["wif_windows_checked"])
print("ec_checked:", results["ec_checked"])
print("mask_overlay_windows:", results["mask_overlay_windows"])
print("control:", control)
