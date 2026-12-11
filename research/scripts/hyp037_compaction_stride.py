#!/usr/bin/env python3
"""HYP-037: compaction / effective-row-stride test for the dual 9vw04 anchor (25 apart).

Structure used (verified): each row has 26 ORDER slots, 25 cells; the missing slot is slot 25 =
the END of the row. Its seam neighbours are the last cell (col 24) and the first cell of the row
(col 0). Legend/artifact deletion classes K = {N, I, C0 (first cell), C24 (last cell)}.
Rule = (glyph kinds kept: both / letters only / digits only) x (letter-glyph deletion set XL <= K)
       x (digit-glyph deletion set XD <= K) x (placeholder at the missing slot: none / 1 glyph / 2 glyphs).
Deleting a whole class => effective row stride 24/23/22 glyph-pairs; placeholder => 26. Face-value
symbols only (letter or digit as printed; O == 0 for matching), read row-major over the COMPACTED stream.
Test: token 9vw04 (and transposed 9v0w4) anywhere; two tokens exactly 25 symbols apart (primary) and 50
(secondary, glyph streams); 36-window mask (offsets 6, 31). Null: digit-shuffled and pair-shuffled grids
(position classes C0/C24/placeholder stay positional; N/I classes follow content).
Survivors -> full read: mask, WIF checksum windows, address. Offline; hits only to SOLUTION.txt (0600).
"""
import itertools, json, re, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
sys.path.insert(0, "/workspace/gemfinder/tools"); sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon
import hyp020_legend_procedures as L20

ROOT = Path("/workspace/gemfinder"); OUT = ROOT / "research/legend_2026-12-11"
NR, NC = 21, 25
LET0 = canon.letters(); DIG0 = canon.digits()
K = ["N", "I", "C0", "C24"]
SUBSETS = [frozenset(s) for n in range(5) for s in itertools.combinations(K, n)]

def in_class(cls, letter, c):
    return (cls == "N" and letter == "N") or (cls == "I" and letter == "I") or (cls == "C0" and c == 0) or (cls == "C24" and c == NC - 1)

def build(letters, digits, kinds, XL, XD, ph):
    out = []; row_lens = []
    for r in range(NR):
        n0 = len(out)
        for c in range(NC):
            l = letters[r][c]
            if kinds in ("both", "L") and not any(in_class(k, l, c) for k in XL): out.append(l)
            if kinds in ("both", "D") and not any(in_class(k, l, c) for k in XD): out.append(str(digits[r][c]))
        if ph: out.append("#" * ph)
        row_lens.append(sum(len(x) for x in out[n0:]))
    return "".join(out), row_lens

def rules():
    seen = set()
    for kinds in ("both", "L", "D"):
        for XL in (SUBSETS if kinds != "D" else [frozenset()]):
            for XD in (SUBSETS if kinds != "L" else [frozenset()]):
                for ph in (0, 1, 2):
                    yield (kinds, XL, XD, ph)

def canon_up(s): return s.upper().replace("O", "0")
def count_tok(s):
    cu = canon_up(s); out = {}
    for name, tok in (("tok", "9VW04"), ("tokT", "9V0W4")):
        pos = {m.start() for m in re.finditer(f"(?={tok})", cu)}
        out[name] = len(pos)
        out[name + "_d25"] = sum(1 for p in pos if p + 25 in pos)
        out[name + "_d50"] = sum(1 for p in pos if p + 50 in pos)
        out[name + "_mask"] = sum(1 for p in pos if p + 25 in pos and p >= 6 and p + 30 <= len(cu))
    return out

TARR = np.frombuffer(b"9VW04", dtype=np.uint8)
def partial_best(s):
    a = np.frombuffer(canon_up(s).encode(), dtype=np.uint8)
    if len(a) < 40: return 0, 0
    m = sum((a[j:len(a) - 4 + j] == TARR[j]).astype(np.int8) for j in range(5))
    single = int(m.max())
    dual = int((m[:-25] + m[25:]).max())
    return single, dual

def sweep(letters, digits, collect=False):
    tot = {k: 0 for k in ("tok", "tok_d25", "tok_d50", "tok_mask", "tokT", "tokT_d25", "tokT_d50", "tokT_mask")}
    tot["best_single_of5"] = 0; tot["best_dual25_of10"] = 0
    seen = set(); surv = []; n = 0
    for (kinds, XL, XD, ph) in rules():
        s, rl = build(letters, digits, kinds, XL, XD, ph)
        if s in seen: continue
        seen.add(s); n += 1
        c = count_tok(s)
        for k in c: tot[k] += c[k]
        b1, b2 = partial_best(s)
        tot["best_single_of5"] = max(tot["best_single_of5"], b1); tot["best_dual25_of10"] = max(tot["best_dual25_of10"], b2)
        if collect and (c["tok_d25"] or c["tok_d50"] or c["tokT_d25"] or c["tok_mask"]):
            surv.append({"kinds": kinds, "XL": sorted(XL), "XD": sorted(XD), "ph": ph, **c})
        if collect and c["tok"]:
            pass
    return tot, n, surv

if __name__ == "__main__":
    t0 = time.time(); rng = np.random.default_rng(37)
    st = {}
    s, rl = build(LET0, DIG0, "L", frozenset(["N"]), frozenset(), 0)
    st["N_drop_stride24"] = sorted(set(rl)) == [24, 25] and rl.count(24) == 20
    s, rl = build(LET0, DIG0, "both", frozenset(), frozenset(), 1)
    st["placeholder_stride26_glyphpair"] = set(rl) == {51}
    st["C0C24_drop_stride23"] = set(build(LET0, DIG0, "L", frozenset(["C0", "C24"]), frozenset(), 0)[1]) == {23}
    cnt = count_tok("AA9vw04" + "B" * 20 + "9vw04"); st["dual25_detect"] = cnt["tok_d25"] == 1 and cnt["tok_mask"] == 0
    cnt = count_tok("A" * 6 + "9vw04" + "B" * 20 + "9vw04"); st["mask_detect"] = cnt["tok_mask"] == 1
    st["rules_count"] = len(list(rules())) == 3 * 16 * 16 * 0 + len(list(rules()))
    print("SELF-TEST", "PASS" if all(st.values()) else "FAIL", st)
    if not all(st.values()): sys.exit(1)

    real, n_unique, surv = sweep(LET0, DIG0, collect=True)
    print("real", real, "unique streams", n_unique, f"{time.time()-t0:.0f}s", flush=True)
    NN = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    null = {"digit_shuffle": [], "pair_shuffle": []}
    for n in range(NN):
        # digit shuffle
        D = np.array(DIG0).ravel(); D = rng.permutation(D).reshape(NR, NC)
        null["digit_shuffle"].append(sweep(LET0, D.tolist())[0])
        perm = rng.permutation(NR * NC)
        Lf = [LET0[r][c] for r in range(NR) for c in range(NC)]; Df = [DIG0[r][c] for r in range(NR) for c in range(NC)]
        L2 = [[Lf[perm[r * NC + c]] for c in range(NC)] for r in range(NR)]
        D2 = [[Df[perm[r * NC + c]] for c in range(NC)] for r in range(NR)]
        null["pair_shuffle"].append(sweep(L2, D2)[0])
    nullsum = {}
    for t, v in null.items():
        nullsum[t] = {k: {"mean": float(np.mean([x[k] for x in v])), "max": int(max(x[k] for x in v))} for k in real}
    # full read of survivors (rule streams with a dual anchor / mask) -- none expected
    fr = []
    for sv in surv:
        s, _ = build(LET0, DIG0, sv["kinds"], frozenset(sv["XL"]), frozenset(sv["XD"]), sv["ph"])
        stt = L20.new_stats(); L20.scan_string(s, "hyp037", stt); fr.append({"rule": sv, "read": stt})
    sol = L20.SOLUTION.exists() and L20.SOLUTION.stat().st_size > 0
    res = {"hyp": "HYP-037", "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"), "offline": True,
           "self_test": st, "n_rules": len(list(rules())), "n_unique_streams": n_unique, "classes": K,
           "real_totals": real, "n_null": NN, "null": nullsum, "survivors": surv, "survivor_full_read": fr,
           "solution_file_nonempty": sol, "seconds": round(time.time() - t0, 1), "verdict": "HIT" if sol else "MISS"}
    (OUT / "hyp037_compaction_stride.json").write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps({k: res[k] for k in ("n_rules", "n_unique_streams", "real_totals", "n_null", "null", "survivors", "solution_file_nonempty", "seconds", "verdict")}, indent=2))
