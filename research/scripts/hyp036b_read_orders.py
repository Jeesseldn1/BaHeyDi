#!/usr/bin/env python3
"""HYP-036b: Claude's 'BSGS combine' maps + the whole HYP-036 f-family under alternative read orders.
Maps: M1 = B58[(10*I + D) % 58], M2 = B58[(26*D + I) % 58] (digit*26 + ORDER index). Targets 9vwo4 (o for 0).
Orders (permutations of the 525 pairs): RM, RM_rev, CM, CM_rev, BSGS (m=23, baby residue first), BSGS_rev,
ORDER_row (per row, cells sorted by ORDER index), ORDER_col (all cells sorted by (ORDER index, row)),
ZZ_row (boustrophedon rows), ZZ_col (boustrophedon columns).
For every order: token occurrences, dual gap-25, mask36, WIF windows, address; and for the full f-family the
strict / partial (best of 10) dual-anchor solve in that stream order (gap 25 symbols), vs shuffled-grid null.
"""
import sys, json, math, time
from pathlib import Path
import numpy as np
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import hyp036_pair_symbol_solve as H
C = H.C
NR, NC = H.NR, H.NC
cells = [(r, c) for r in range(NR) for c in range(NC)]
def orders():
    o = {}
    o["RM"] = cells
    o["RM_rev"] = cells[::-1]
    cm = [(r, c) for c in range(NC) for r in range(NR)]
    o["CM"] = cm; o["CM_rev"] = cm[::-1]
    m = math.ceil(math.sqrt(525))
    idx = sorted(range(525), key=lambda i: (i % m, i // m))
    o["BSGS"] = [cells[i] for i in idx]; o["BSGS_rev"] = o["BSGS"][::-1]
    o["ORDER_row"] = [(r, c) for r in range(NR) for c in sorted(range(NC), key=lambda c: H.I0[r, c])]
    o["ORDER_col"] = sorted(cells, key=lambda rc: (H.I0[rc], rc[0]))
    o["ZZ_row"] = [(r, c) for r in range(NR) for c in (range(NC) if r % 2 == 0 else range(NC - 1, -1, -1))]
    o["ZZ_col"] = [(r, c) for c in range(NC) for r in (range(NR) if c % 2 == 0 else range(NR - 1, -1, -1))]
    return o
ORD = orders()
assert all(len(v) == 525 and len(set(v)) == 525 for v in ORD.values())
ORDER_ARR = {k: (np.array([r for r, c in v]), np.array([c for r, c in v])) for k, v in ORD.items()}

def stream_vals(I, D, coef, order):
    rr, cc = ORDER_ARR[order]
    a, b, g, h = coef
    return a * I[rr, cc] + b * D[rr, cc] + g * H.MROW[rr, cc] + h * H.CCOL[rr, cc]

PL = np.arange(0, 525 - 25 - 4)
def solve_orders(I, D):
    best = {}; strict = []
    for od in ORD:
        bo = 0
        for coef in H.COEF:
            e = stream_vals(I, D, coef, od)
            for A in H.ALPH:
                same, k0, b = H.window_scores(e, A, PL)
                bo = max(bo, int(b.max()))
                if same.any(): strict.append({"order": od, "coef": coef, "alph": A, "n": int(same.sum()), "k0": int(k0.sum())})
        best[od] = bo
    return best, strict

if __name__ == "__main__":
    t0 = time.time(); rng = np.random.default_rng(7)
    # self-test: order perms + planted map under a non-RM order
    st = {}
    st["orders_are_perms"] = all(len(set(v)) == 525 for v in ORD.values())
    st["bsgs_m23"] = ORD["BSGS"][1] == cells[23]
    Ip = rng.integers(0, 26, (NR, NC)); Dp = rng.integers(0, 10, (NR, NC))
    al = H.C.BASE58; tgt = "9vwo4"
    # plant under CM: positions p..p+4 and p+25.. in CM stream
    cm = ORD["CM"]; p = 40
    for base in (p, p + 25):
        for j, ch in enumerate(tgt):
            r, c = cm[base + j]; want = al.index(ch)
            for Ii in range(26):
                Dd = (want - 10 * Ii) % 58
                if Dd < 10: Ip[r, c] = Ii; Dp[r, c] = Dd; break
    e = stream_vals(Ip, Dp, (10, 1, 0, 0), "CM"); same, k0, b = H.window_scores(e, "B58", PL)
    st["planted_CM_found"] = bool(k0[p]) and int(b[p]) == 10
    print("SELF-TEST", "PASS" if all(st.values()) else "FAIL", st)
    if not all(st.values()): sys.exit(1)

    # ---- Claude maps under every order: full read
    res_claude = {}
    for mname, coef in (("M1_10I+D", (10, 1, 0, 0)), ("M2_26D+I", (1, 26, 0, 0))):
        res_claude[mname] = {}
        for od in ORD:
            rr, cc = ORDER_ARR[od]
            e = (coef[0] * H.I0[rr, cc] + coef[1] * H.D0[rr, cc]) % 58
            s = "".join(C.BASE58[x] for x in e)
            ncount = sum(1 for i in range(len(s) - 4) if s[i:i + 5] == "9vwo4")
            ncount_ci = sum(1 for i in range(len(s) - 4) if s[i:i + 5].lower() == "9vwo4")
            ps = [i for i in range(len(s) - 4) if s[i:i + 5] == "9vwo4"]
            fr = {"tok": 0, "mask36": 0, "wif_cand": 0, "wif_valid": 0, "hits": 0}
            H.full_read(s, s, f"claude|{mname}|{od}", fr)
            # partial: best of 10 under k solved & k=0
            ee = (coef[0] * H.I0[rr, cc] + coef[1] * H.D0[rr, cc])
            same, k0, b = H.window_scores(ee, "B58", PL)
            res_claude[mname][od] = {"tok_exact": ncount, "tok_ci": ncount_ci, "best_of10_dual_k_free": int(b.max()),
                                     "strict_dual": int(same.sum()), "wif_cand": fr["wif_cand"] // 2, "wif_valid": fr["wif_valid"], "hits": fr["hits"]}
    # ---- whole family under all orders: real vs null
    real_best, real_strict = solve_orders(H.I0, H.D0)
    print("real best per order", real_best, "strict", len(real_strict), f"{time.time()-t0:.0f}s", flush=True)
    NN = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    nullmax = {"digit_shuffle": [], "pair_shuffle": []}; nullstrict = {"digit_shuffle": 0, "pair_shuffle": 0}
    for n in range(NN):
        for typ in nullmax:
            if typ == "digit_shuffle": I, D = H.I0, rng.permutation(H.D0.ravel()).reshape(NR, NC)
            else:
                perm = rng.permutation(525); I, D = H.I0.ravel()[perm].reshape(NR, NC), H.D0.ravel()[perm].reshape(NR, NC)
            b, s = solve_orders(I, D)
            nullmax[typ].append(max(b.values())); nullstrict[typ] += len(s)
    real_max = max(real_best.values())
    sol = H.SOLUTION.exists() and H.SOLUTION.stat().st_size > 0
    out = {"hyp": "HYP-036b", "self_test": st, "orders": list(ORD), "claude_maps": res_claude,
           "family_real_best_per_order": real_best, "family_real_strict": real_strict, "real_max_best_of10": real_max,
           "null_n": NN, "null_max_best_of10": {k: {"mean": float(np.mean(v)), "max": int(max(v)), "frac_ge_real": float(np.mean([x >= real_max for x in v]))} for k, v in nullmax.items()},
           "null_strict_total": nullstrict, "solution_file_nonempty": sol, "seconds": round(time.time() - t0, 1),
           "verdict": "HIT" if sol else "MISS"}
    (H.OUT / "hyp036b_read_orders.json").write_text(json.dumps(out, indent=2, default=str) + "\n")
    print(json.dumps(out, indent=2, default=str))
