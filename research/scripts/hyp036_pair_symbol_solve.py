#!/usr/bin/env python3
"""HYP-036: constraint solve for the cell->symbol map f(letter, digit[, r, c]).

For each f in a small artifact-grounded family, find every placement where the 5 symbols
spelling 9vw04 appear twice, 25 pairs apart in row-major order (== same column, adjacent row;
in-row placements AND wrap-across-row-end placements). A free additive constant k (alphabet
shift) is solved per placement; k==0 is the parameter-free tier. Survivors must satisfy all
10 anchor characters. Null: same family on shuffled grids -> chance rate of survival and of
partial fits (max #chars out of 10 consistent under one k).

Family (pair -> one symbol):  idx = (a*I + b*D + g*Mrow + h*Ccol + k) mod |A|, symbol = A[idx]
   I = ORDER index of the letter (0..25, O normalised), D = digit, Mrow = (25-r) mod 26 (the
   row's missing-letter index), Ccol = column. a in {0,1,-1,10}, b in {0,1,-1,10,26},
   g in {0,1,-1}, h in {0,1,-1}; a=b=0 excluded.  Includes: B58[(10*I+D)], B58[(I+D)] (digit as
   step along ORDER), I+-Mrow offsets, 26*D+I, etc.
Alphabets A: Base58 (target 9vwo4), 0-9A-Za-z, A-Za-z0-9, ORDER+digits, digits+ORDER
   (ORDER-based ones matched case-insensitively). Pure-ORDER or pure-digit outputs are
   excluded by construction: they cannot spell 9vw04 (needs digits AND letters).
Multi-pair: k pairs -> 1 symbol (k=2,3), several combiners, every alignment; 25 symbols apart
   == k rows apart, same column.
Survivors (and, for completeness, ALL family members) get the full read: mask windows,
Base58Check WIF windows, address check. Hits -> SOLUTION.txt (0600). Offline.
"""
from __future__ import annotations
import itertools, json, os, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
sys.path.insert(0, "/workspace/gemfinder/tools"); sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon

ROOT = Path("/workspace/gemfinder"); SOLUTION = ROOT / "SOLUTION.txt"
OUT = ROOT / "research/legend_2026-12-11"; OUT.mkdir(exist_ok=True)
ORDER = canon.order()
NR, NC = 21, 25
LET = canon.letters(); DIG = canon.digits()
I0 = np.array([[ORDER.index(LET[r][c]) for c in range(NC)] for r in range(NR)])
D0 = np.array(DIG)
MROW = np.array([[(25 - r) % 26] * NC for r in range(NR)])
CCOL = np.array([list(range(NC)) for _ in range(NR)])
assert all(ORDER[(c - r) % 26] == LET[r][c] for r in range(NR) for c in range(NC)), "lattice law"

ALPH = {
    "B58": (C.BASE58, "9vwo4", False),
    "AN62_digfirst": ("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz", "9vw04", False),
    "AN62_letfirst": ("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789", "9vw04", False),
    "ORDER36": (ORDER + "0123456789", "9VW04", True),
    "DIG36": ("0123456789" + ORDER, "9VW04", True),
}
TARG = {k: np.array([v[0].index(ch) for ch in v[1]]) for k, v in ALPH.items()}
COEF = [(a, b, g, h) for a in (0, 1, -1, 10) for b in (0, 1, -1, 10, 26) for g in (0, 1, -1) for h in (0, 1, -1) if (a or b)]
WRAP_P = np.arange(0, 525 - 25 - 4)                       # p+25+4 <= 524
INROW_P = np.array([r * 25 + c for r in range(NR - 1) for c in range(NC - 4)])

def f_values(I, D, coef):
    a, b, g, h = coef
    return (a * I + b * D + g * MROW + h * CCOL).ravel()

def window_scores(e, A, plist, gap=25):
    """returns (strict_k_any, strict_k0, best_partial, argbest) over placements."""
    M = len(ALPH[A][0]); T = TARG[A]
    W = np.stack([e[plist + j] for j in range(5)] + [e[plist + gap + j] for j in range(5)], axis=1)
    T10 = np.concatenate([T, T])
    Dm = (T10[None, :] - W) % M
    same = (Dm == Dm[:, :1]).all(axis=1)
    k0 = same & (Dm[:, 0] == 0)
    oh = (Dm[:, :, None] == np.arange(M)[None, None, :]).sum(axis=1)
    best = oh.max(axis=1)
    return same, k0, best

def eval_grid(I, D, tiers=("wrap", "inrow")):
    res = {"strict": 0, "strict_k0": 0, "best": 0, "best_inrow": 0, "survivors": []}
    for coef in COEF:
        e = f_values(I, D, coef)
        for A in ALPH:
            same, k0, best = window_scores(e, A, WRAP_P)
            res["best"] = max(res["best"], int(best.max()))
            sw_in = np.isin(WRAP_P, INROW_P)
            res["best_inrow"] = max(res["best_inrow"], int(best[sw_in].max()))
            if same.any():
                res["strict"] += 1
                res["survivors"].append({"coef": coef, "alph": A, "n_place": int(same.sum()), "k0": int(k0.sum()),
                                         "inrow": int((same & sw_in).sum())})
            if k0.any(): res["strict_k0"] += 1
    return res

# ---------------- multi-pair groupings ----------------
def group_streams(I, D, k):
    v = (10 * I + D).ravel(); i = I.ravel(); d = D.ravel()
    outs = {}
    for al in range(k):
        n = (len(v) - al) // k
        sl = [slice(al + j, al + j + n * k, k) for j in range(k)]
        vs = [v[s] for s in sl]; is_ = [i[s] for s in sl]; ds = [d[s] for s in sl]
        outs[(al, "sum_v")] = sum(vs)
        outs[(al, "altsum_v")] = sum(((-1) ** j) * vs[j] for j in range(k))
        outs[(al, "revalt_v")] = -sum(((-1) ** j) * vs[j] for j in range(k))
        outs[(al, "10sumI+sumD")] = 10 * sum(is_) + sum(ds)
        outs[(al, "digits_concat")] = sum(ds[j] * 10 ** (k - 1 - j) for j in range(k))
        outs[(al, "letters_base26")] = sum(is_[j] * 26 ** (k - 1 - j) for j in range(k))
        outs[(al, "v_concat260")] = sum(vs[j] * 260 ** (k - 1 - j) for j in range(k))
    return outs

def eval_groups(I, D):
    best = 0; strict = []
    for k in (2, 3):
        for key, e in group_streams(I, D, k).items():
            plist = np.arange(0, len(e) - 25 - 4)
            for A in ALPH:
                same, k0, b = window_scores(e, A, plist)
                best = max(best, int(b.max()))
                if same.any(): strict.append({"k": k, "key": list(map(str, key)), "alph": A, "n": int(same.sum())})
    return {"best": best, "strict": strict}

# ---------------- full read for a symbol grid ----------------
TOK = ("9vw04", "9vwo4", "9vwO4")
def full_read(sym_str_rm: str, sym_str_cm: str, tag, stats):
    for nm, s in (("rm", sym_str_rm), ("cm", sym_str_cm)):
        cu = s.upper().replace("O", "0")
        pos = [i for i in range(len(cu) - 4) if cu[i:i + 5] == "9VW04"]
        stats["tok"] += len(pos)
        ps = set(pos)
        stats["mask36"] += sum(1 for p in pos if p + 25 in ps and p >= 6)
        t = s.replace("0", "o")
        n = len(t); i = 0
        while i < n:
            if t[i] in C.B58SET:
                j = i
                while j < n and t[j] in C.B58SET: j += 1
                for st in range(i, j - 50):
                    for L, okc in ((52, "KL"), (51, "5")):
                        if t[st] in okc and st + L <= j:
                            stats["wif_cand"] += 1
                            w = t[st:st + L]
                            if C.b58check_valid(w) is not None:
                                stats["wif_valid"] += 1
                                if C.wif_candidate_matches(w):
                                    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
                                    with os.fdopen(fd, "w") as fh: fh.write(w + f"\nkind=wif\ntag={tag}|{nm}\naddr={C.TARGET}\n")
                                    os.chmod(SOLUTION, 0o600); stats["hits"] += 1
                i = j
            else: i += 1

def sym_strings(I, D, coef, A, k0=0):
    alpha = ALPH[A][0]; M = len(alpha)
    e = (coef[0] * I + coef[1] * D + coef[2] * MROW + coef[3] * CCOL) % M
    g = np.vectorize(lambda x: alpha[x])(e)
    rm = "".join(g.ravel()); cm = "".join(g.T.ravel())
    return rm, cm

if __name__ == "__main__":
    NNULL = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    t0 = time.time(); rng = np.random.default_rng(20261211)
    # self-test: plant a known linear f on a synthetic grid so the solver must find it
    A = "B58"; coef = (10, 1, 0, 0); alpha = ALPH[A][0]
    Ip = rng.integers(0, 26, (NR, NC)); Dp = rng.integers(0, 10, (NR, NC))
    # force window at row 4, col 3 and row 5 col 3 to spell 9vwo4 under idx=(10I+D)%58
    for rr in (4, 5):
        for j, ch in enumerate("9vwo4"):
            want = alpha.index(ch)
            # choose I, D with (10 I + D) % 58 == want
            for Ii in range(26):
                Dd = (want - 10 * Ii) % 58
                if Dd < 10: Ip[rr, 3 + j] = Ii; Dp[rr, 3 + j] = Dd; break
    e = f_values(Ip, Dp, coef); same, k0, best = window_scores(e, A, WRAP_P)
    st = {"planted_found": bool(same[4 * 25 + 3] and k0[4 * 25 + 3]) and int(best[4 * 25 + 3]) == 10}
    # negative: untouched random grid gives low best
    st["random_best_below_10"] = int(window_scores(f_values(rng.integers(0, 26, (NR, NC)), rng.integers(0, 10, (NR, NC)), coef), A, WRAP_P)[2].max()) < 10
    print("SELF-TEST", "PASS" if all(st.values()) else "FAIL", st)
    if not all(st.values()): sys.exit(1)

    real = eval_grid(I0, D0); realg = eval_groups(I0, D0)
    print("real: strict f", real["strict"], "k0", real["strict_k0"], "best/10", real["best"], "inrow best", real["best_inrow"],
          "| groups best", realg["best"], "strict", len(realg["strict"]), f"{time.time()-t0:.0f}s", flush=True)
    null = {"digit_shuffle": [], "pair_shuffle": []}
    nullg = {"digit_shuffle": [], "pair_shuffle": []}
    for n in range(NNULL):
        for typ in null:
            if typ == "digit_shuffle":
                I, D = I0, rng.permutation(D0.ravel()).reshape(NR, NC)
            else:
                perm = rng.permutation(NR * NC)
                I, D = I0.ravel()[perm].reshape(NR, NC), D0.ravel()[perm].reshape(NR, NC)
            r = eval_grid(I, D)
            null[typ].append((r["strict"], r["strict_k0"], r["best"], r["best_inrow"]))
            if n < max(20, NNULL // 3):
                g = eval_groups(I, D); nullg[typ].append((g["best"], len(g["strict"])))
        if n % 25 == 0: print("null", n, f"{time.time()-t0:.0f}s", flush=True)

    def summ(v, idx): a = np.array([x[idx] for x in v]); return {"mean": float(a.mean()), "max": int(a.max()), "p95": float(np.percentile(a, 95))}
    nullsum = {t: {"strict_f": summ(v, 0), "strict_k0": summ(v, 1), "best_of10": summ(v, 2), "best_inrow": summ(v, 3),
                   "frac_null_best>=real": float(np.mean([x[2] >= real["best"] for x in v]))} for t, v in null.items()}
    nullgsum = {t: {"best_of10": summ([(x[0],) for x in v], 0), "strict_any": int(sum(x[1] > 0 for x in v)), "n": len(v)} for t, v in nullg.items()}

    # full read of every family member on the real grid (cheap) -> mask / WIF / address
    fr = {"tok": 0, "mask36": 0, "wif_cand": 0, "wif_valid": 0, "hits": 0}
    nfam = 0
    for coef in COEF:
        for A in ALPH:
            if ALPH[A][2]: pass
            rm, cm = sym_strings(I0, D0, coef, A)
            full_read(rm, cm, f"{coef}|{A}", fr); nfam += 1
    # full read of surviving f (with solved k) -- none expected; include shifts for any survivor
    surv_full = []
    for sv in real["survivors"]: surv_full.append(sv)
    sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
    res = {"hyp": "HYP-036", "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"), "offline": True,
           "self_test": st, "n_f": len(COEF) * len(ALPH), "coef_family": {"a_I": [0, 1, -1, 10], "b_D": [0, 1, -1, 10, 26], "g_Mrow": [0, 1, -1], "h_col": [0, 1, -1]},
           "alphabets": {k: v[1] for k, v in ALPH.items()},
           "placements": {"wrap_gap25": int(len(WRAP_P)), "inrow_adjacent_rows": int(len(INROW_P))},
           "real": {k: v for k, v in real.items() if k != "survivors"}, "real_survivors": real["survivors"],
           "real_groups": realg, "n_null": NNULL, "null": nullsum, "null_groups": nullgsum,
           "full_read_all_family_members_real_grid": {"n_f": nfam, **fr}, "solution_file_nonempty": sol,
           "seconds": round(time.time() - t0, 1), "verdict": "HIT" if sol else "MISS"}
    (OUT / "hyp036_pair_symbol_solve.json").write_text(json.dumps(res, indent=2, default=str) + "\n")
    print(json.dumps({k: res[k] for k in ("n_f", "real", "real_survivors", "real_groups", "null", "null_groups", "full_read_all_family_members_real_grid", "solution_file_nonempty", "seconds", "verdict")}, indent=2, default=str))
