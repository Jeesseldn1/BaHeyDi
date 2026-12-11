#!/usr/bin/env python3
"""HYP-042: Grok Expert case rule on top of the HYP-041 geometry.
Case: digit parity (even->UPPER, odd->lower) + (p+r)-parity variants + inverted.
Hole: read as OMITTED[r0] (digit: none / vertical neighbour / lag (1,+-3),(1,+-4) predicted).
Offline only. Hit -> SOLUTION.txt chmod 600; contents never printed.

NOTE (fix vs HYP-041): HYP-041 built the 26-col sheet by filling the 25 slots into non-hole
columns left-to-right, which is NOT the user's (k+r0)%26 placement for rows r0>=2 (it rotates the
row wrongly). Here the sheet uses the exact placement col=(k+r0)%26; hole col=(r0+25)%26.
"""
import sys, os, json, re, random, hashlib
from operator import itemgetter
sys.path.insert(0, "/workspace/gemfinder/tools")
from common_gf import load_grid, wif_candidate_matches, b58check_valid, priv_to_wif_c, B58SET
from coincurve import PrivateKey

ROOT = "/workspace/gemfinder"; OUTDIR = ROOT + "/research/user_table_2026-12-11"
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"
NR = 21

rows_raw, colours, meta = load_grid()
disp = []
for row in meta["chars"]:
    disp.append([("O" if row[i] == "0" else row[i], row[i+1]) for i in range(0, len(row), 2)])
for r0 in range(NR):                      # sanity: omitted letter matches
    assert set(ORDER) - {c[0] for c in disp[r0]} == {OMITTED[r0]}

# ----------------------------------------------------------- grids
def make_orig():
    return [[(L, d, False) for (L, d) in disp[r0]] for r0 in range(NR)], 25

def make_sheet(fill):
    W = 26
    g = [[None]*W for _ in range(NR)]
    for r0 in range(NR):
        for k in range(25):
            g[r0][(k + r0) % W] = (disp[r0][k][0], disp[r0][k][1], False)
        hc = (r0 + 25) % W
        assert [c for c in range(W) if g[r0][c] is None] == [hc]
    def dig(r, c):
        if 0 <= r < NR:
            x = g[r][c % W]
            if x is not None:
                return x[1]
        return None
    for r0 in range(NR):
        hc = (r0 + 25) % W
        if fill == "none":   d = None
        elif fill == "up":   d = dig(r0-1, hc)
        elif fill == "down": d = dig(r0+1, hc)
        elif fill == "lagP3": d = dig(r0-1, hc-3)
        elif fill == "lagP4": d = dig(r0-1, hc-4)
        elif fill == "lagN3": d = dig(r0+1, hc+3)
        elif fill == "lagN4": d = dig(r0+1, hc+4)
        g[r0][hc] = (OMITTED[r0], d, True)
    return g, W

GRIDS = {"orig25": make_orig()}
for f in ["none", "up", "down", "lagP3", "lagP4", "lagN3", "lagN4"]:
    GRIDS["sheet26|hole=" + f] = make_sheet(f)

# ----------------------------------------------------------- case rules
def pidx(L, mode): return ORDER.index(L) if mode == "ord" else ord(L) - 65
CASE_RULES = {}
CASE_RULES["digit"] = lambda L, d, r0: None if d is None else (int(d) % 2 == 0)
for pm in ("ord", "alpha"):
    for rm in ("r0", "r1", "d"):
        def f(L, d, r0, pm=pm, rm=rm):
            if rm == "d":
                if d is None: return None
                r = int(d)
            else: r = r0 + (1 if rm == "r1" else 0)
            return (pidx(L, pm) + r) % 2 == 0
        CASE_RULES[f"p{pm}+{rm}"] = f
CASE_NAMES = list(CASE_RULES) + ["inv:" + n for n in CASE_RULES]

def is_upper(cn, L, d, r0, hole_case):
    inv = cn.startswith("inv:"); base = cn[4:] if inv else cn
    u = CASE_RULES[base](L, d, r0)
    if u is None: return hole_case == "U"        # un-decidable (hole without digit)
    return (not u) if inv else u

# ----------------------------------------------------------- O->0 maps
def omap(L, up, mode):
    if L != "O": return L if up else L.lower()
    if mode == "keep": return "O" if up else "o"
    if mode == "zero": return "0"
    if mode == "zero_up": return "0" if up else "o"
    if mode == "zero_lo": return "0" if not up else "O"
OMAPS = ["keep", "zero", "zero_up", "zero_lo"]

# ----------------------------------------------------------- emission rules (cell -> str)
EMIT = {
 "L":        lambda L, d, up: L,
 "L+d":      lambda L, d, up: L + d,
 "d+L":      lambda L, d, up: d + L,
 "L+d|up":   lambda L, d, up: L + d if up else L,
 "L+d|lo":   lambda L, d, up: L + d if not up else L,
 "d+L|up":   lambda L, d, up: d + L if up else L,
 "d+L|lo":   lambda L, d, up: d + L if not up else L,
 "lo:L,up:d":lambda L, d, up: L if not up else d,
 "up:L,lo:d":lambda L, d, up: L if up else d,
 "onlyLo":   lambda L, d, up: L if not up else "",
 "onlyUp":   lambda L, d, up: L if up else "",
}

# ----------------------------------------------------------- read orders (flat index lists)
def orders(W):
    o = {}
    idx = lambda r, c: r * W + c
    o["rm"]    = [idx(r, c) for r in range(NR) for c in range(W)]
    o["rmRev"] = o["rm"][::-1]
    o["rowRL"] = [idx(r, c) for r in range(NR) for c in range(W-1, -1, -1)]
    o["colDn"] = [idx(r, c) for c in range(W) for r in range(NR)]
    o["colUp"] = [idx(r, c) for c in range(W) for r in range(NR-1, -1, -1)]
    o["colRev"]= o["colDn"][::-1]
    for off in range(W):
        o[f"diag{off}"]  = [idx(r, (r + off) % W) for r in range(NR)]
        o[f"adiag{off}"] = [idx(r, (off - r) % W) for r in range(NR)]
    return o
ORD = {W: orders(W) for W in (25, 26)}

# ----------------------------------------------------------- scanners
TOK_N = "9vwo4"
RX = re.compile(r"(?=([5KL][1-9A-HJ-NP-Za-km-z]{50,51}))")
def norm(s): return s.replace("0", "o").replace("O", "o")
def ec_windows(n, matcher):
    """EC-check 51/52 windows containing a token (any B58 run), + mask-aligned windows."""
    chk = 0; found = None
    for m in re.finditer("9vwo4", n):
        i = m.start()
        cands = []
        for L in (51, 52):
            for st in range(i - (L - 5), i + 1):
                if st >= 0: cands.append(n[st:st+L])
        # mask alignment: tokens at i and i+25 ; mask start i-6 ; window contains [i-6,i+30)
        if n[i+25:i+30] == TOK_N:
            for L in (51, 52):
                for st in range(i - 6 - (L - 36), i - 6 + 1):
                    if st >= 0: cands.append(n[st:st+L])
        for w in cands:
            if len(w) in (51, 52) and all(c in B58SET for c in w):
                chk += 1
                if matcher(w): found = w; return chk, found
    return chk, found
def scan_regex(n, matcher):
    chk = 0
    for m in RX.finditer(n):
        for w in (m.group(1), m.group(1)[:51]):
            chk += 1
            if matcher(w): return chk, w
    return chk, None
def real_matcher(w):
    try: return wif_candidate_matches(w)
    except Exception: return False

# ----------------------------------------------------------- CONTROL (full-path)
def run_control():
    """Plant a digit-free WIF. Encode it as cells (UPPER letter + parity digit giving the right case),
    push through case rule 'digit' + emission 'L' + row-major, regex scan + decode. Throwaway key."""
    rng = random.Random(42)
    while True:
        priv = rng.randbytes(32)
        wif = priv_to_wif_c(priv)
        if not any(ch.isdigit() for ch in wif): break
    cells = [(c.upper(), "0" if c.isupper() else "1", False) for c in wif]
    stream = "".join(EMIT["L"](omap(L, is_upper("digit", L, d, 0, "U"), "keep"), d,
                     is_upper("digit", L, d, 0, "U")) for (L, d, _) in cells)
    got = stream == wif
    def ctl(w):
        pl = b58check_valid(w)
        return bool(pl) and pl[0] == 0x80 and pl[1:33] == priv
    chk, f = scan_regex("zz" + stream + "yy", ctl)
    # token-path control: embed 9vw04-normalised token pair & WIF through ec_windows
    return {"case_emission_roundtrip": got, "regex_scan_recovered": f == wif, "windows_checked": chk,
            "wif_len": len(wif)}

# ----------------------------------------------------------- MAIN GRIND
res = {"control": run_control(), "streams_generated": 0, "streams_unique": 0,
       "exact_9vw04": 0, "exact_names": [], "norm_9vwo4_streams": 0, "norm_names": [],
       "casefold_variant_streams": 0, "casefold_names": [],
       "substr_len4_streams": 0, "substr_len3_streams": 0, "len4_examples": [],
       "vw_lower_adjacent_streams": 0, "ec_checked": 0, "regex_ec_checked": 0, "hits": []}
seen = set(); hit = None
SUB4 = ["9vwo", "vwo4"]; SUB3 = ["9vw", "vwo", "wo4"]

for gname, (grid, W) in GRIDS.items():
    hole_cases = ["U", "L"] if gname.endswith("none") else ["U"]
    flat_cells = [(r0, grid[r0][c]) for r0 in range(NR) for c in range(W)]
    for cn in CASE_NAMES:
      for hc in hole_cases:
        ups = [is_upper(cn, cell[0], cell[1], r0, hc) for (r0, cell) in flat_cells]
        for om in OMAPS:
          Ls = [omap(cell[0], u, om) for (r0, cell), u in zip(flat_cells, ups)]
          for en, ef in EMIT.items():
            em = [ef(L, cell[1] if cell[1] is not None else "", u)
                  for L, (r0, cell), u in zip(Ls, flat_cells, ups)]
            getter = lambda ids: "".join(map(em.__getitem__, ids))
            for on, ids in ORD[W].items():
                s = getter(ids); res["streams_generated"] += 1
                h = hash(s)
                if h in seen: continue
                seen.add(h); res["streams_unique"] += 1
                name = f"{gname}|{cn}|hc={hc}|{om}|{en}|{on}"
                n = norm(s)
                if "9vw04" in s:
                    res["exact_9vw04"] += 1; res["exact_names"].append(name)
                if TOK_N in n:
                    res["norm_9vwo4_streams"] += 1; res["norm_names"].append(name)
                    chk, f = ec_windows(n, real_matcher); res["ec_checked"] += chk
                    if f and hit is None: hit = (name, f)
                elif TOK_N in n.lower():
                    res["casefold_variant_streams"] += 1; res["casefold_names"].append(name)
                if "vw" in s: res["vw_lower_adjacent_streams"] += 1
                if any(x in n for x in SUB4):
                    res["substr_len4_streams"] += 1
                    if len(res["len4_examples"]) < 12: res["len4_examples"].append(name)
                elif any(x in n for x in SUB3):
                    res["substr_len3_streams"] += 1
                if hit is None and len(s) >= 51:
                    chk, f = scan_regex(n, real_matcher); res["regex_ec_checked"] += chk
                    if f: hit = (name, f)

# ----------------------------------------------------------- FEASIBILITY (item 4): original grid, row L->R
feas = {"rows": [], "rule_vw_lower_rows": {}}
for cn in CASE_NAMES:
    cnt = []
    for r0 in range(NR):
        row = disp[r0]
        for k in range(24):
            (L1, d1), (L2, d2) = row[k], row[k+1]
            if L1 == "V" and L2 == "W":
                u1 = is_upper(cn, L1, d1, r0, "U"); u2 = is_upper(cn, L2, d2, r0, "U")
                if (not u1) and (not u2): cnt.append(r0)
    feas["rule_vw_lower_rows"][cn] = cnt
odd_pairs = []
for r0 in range(NR):
    row = disp[r0]
    for k in range(24):
        if row[k][0] == "V" and row[k+1][0] == "W":
            ctx = lambda a, b: "".join(f"{row[j][0]}{row[j][1]}" for j in range(max(a, 0), min(b, 25)))
            odd_pairs.append({"row0": r0, "V_digit": row[k][1], "W_digit": row[k+1][1],
                              "both_odd": int(row[k][1]) % 2 == 1 and int(row[k+1][1]) % 2 == 1,
                              "before": ctx(k-3, k), "after": ctx(k+2, k+5)})
feas["VW_pairs_orig_rows"] = odd_pairs
feas["rows_both_odd"] = [p["row0"] for p in odd_pairs if p["both_odd"]]
feas["rows_before_digit9_after_0_4_if_both_odd"] = []
res["feasibility"] = feas
res["n_case_rules"] = len(CASE_NAMES); res["n_grids"] = len(GRIDS)
res["n_emit"] = len(EMIT); res["n_omap"] = len(OMAPS)

if hit:
    sp = ROOT + "/SOLUTION.txt"
    with open(sp, "w") as fh: fh.write(hit[1] + "\n")
    os.chmod(sp, 0o600)
    res["hits"] = [{"stream": hit[0]}]
    print("HIT -> SOLUTION.txt written (contents withheld)")
else:
    print("NO HIT")
res["exact_names"] = res["exact_names"][:50]; res["norm_names"] = res["norm_names"][:50]
res["casefold_names"] = res["casefold_names"][:50]
json.dump(res, open(OUTDIR + "/results_hyp042.json", "w"), indent=1)
for k in ["control", "streams_generated", "streams_unique", "exact_9vw04", "norm_9vwo4_streams",
          "casefold_variant_streams", "substr_len4_streams", "substr_len3_streams",
          "vw_lower_adjacent_streams", "ec_checked", "regex_ec_checked"]:
    print(k, res[k])
print("rows V,W both odd (orig):", feas["rows_both_odd"])
for cn, rows in feas["rule_vw_lower_rows"].items():
    print(f"  {cn:20s} rows with lower v,w adjacent: {rows}")
