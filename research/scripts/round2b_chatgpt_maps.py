#!/usr/bin/env python3
"""Round 2b - ChatGPT cell->symbol maps (A, B, C-claim, m_r variants, A/B combination).
Offline. Deterministic. Hits (Base58Check-valid WIF matching target) -> SOLUTION.txt 0600 only;
checksum-valid-but-non-target 36/51/52 windows counted, not printed.
"""
from __future__ import annotations
import json, os, random, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1] / "tools"))
import _canon as canon
import common_gf as C
import hyp1517_common as K

OUT_JSON = HERE.parents[0] / "ai_consult_2026-12-11" / "round2b_chatgpt_maps.json"
SOLUTION = HERE.parents[1] / "SOLUTION.txt"
N_SHUF = 500
SEED = 20261211
NR, NC = 21, 25
TOK = "9vw04"

def save_hit(material, tag):
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    with os.fdopen(fd, "a") as f:
        f.write(f"{material}\nkind=round2b\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)

def main():
    t0 = time.time()
    O = canon.order()
    order_ok = O == "TUVWYZROBMJKHLXQNPACDEFGIS"
    L0 = canon.letters(); D0 = canon.digits()
    # k matrix
    K0 = [[O.index(x) for x in row] for row in L0]

    # --- missing letter per row ---
    miss = []
    for r in range(NR):
        m = set(O) - set(L0[r])
        assert len(m) == 1 and len(set(L0[r])) == NC
        miss.append(O.index(next(iter(m))))
    claim_C = [(-r) % 26 for r in range(NR)]
    start_idx = [O.index(L0[r][0]) for r in range(NR)]
    missing_info = {
        "missing_letters": [O[i] for i in miss],
        "missing_idx_actual": miss,
        "claim_C_minus_r_mod26": claim_C,
        "claim_C_matches_missing": claim_C == miss,
        "claim_C_matches_row_start": claim_C == start_idx,
        "row_start_idx": start_idx,
        "actual_formula_25_minus_r": [(25 - r) % 26 for r in range(NR)],
        "repo_row_start_rule": canon.load_meta()["row_start_rule"],
    }

    def maps(K_, D_):
        m = miss
        out = {}
        out["A: O[(k+d)%26]"] = ("L", [[O[(K_[r][c] + D_[r][c]) % 26] for c in range(NC)] for r in range(NR)])
        out["B: (d+k)%10"] = ("D", [[str((D_[r][c] + K_[r][c]) % 10) for c in range(NC)] for r in range(NR)])
        out["m1: (d+m_r)%10"] = ("D", [[str((D_[r][c] + m[r]) % 10) for c in range(NC)] for r in range(NR)])
        out["m2: (d-m_r)%10"] = ("D", [[str((D_[r][c] - m[r]) % 10) for c in range(NC)] for r in range(NR)])
        out["m3: (d+k+m_r)%10"] = ("D", [[str((D_[r][c] + K_[r][c] + m[r]) % 10) for c in range(NC)] for r in range(NR)])
        out["m4: O[(k+m_r)%26]"] = ("L", [[O[(K_[r][c] + m[r]) % 26] for c in range(NC)] for r in range(NR)])
        out["m5: O[(k-m_r)%26]"] = ("L", [[O[(K_[r][c] - m[r]) % 26] for c in range(NC)] for r in range(NR)])
        out["m6: O[(k+d+m_r)%26]"] = ("L", [[O[(K_[r][c] + D_[r][c] + m[r]) % 26] for c in range(NC)] for r in range(NR)])
        # reference: face value digits / letters
        out["ref: face digits"] = ("D", [[str(D_[r][c]) for c in range(NC)] for r in range(NR)])
        out["ref: face letters"] = ("L", [[L0[r][c] for c in range(NC)] for r in range(NR)])
        return out

    def windows(G):
        return [["".join(G[r][c:c + 5]).lower() for c in range(NC - 4)] for r in range(NR)]

    def stats_stream(kind, G):
        W = windows(G)
        flat = "".join("".join(row) for row in G).lower()
        s = {}
        if kind == "D":
            s["partial_9xx04_inrow"] = sum(w[0] == "9" and w[3] == "0" and w[4] == "4" for row in W for w in row)
            s["partial_9xx04_flat"] = sum(flat[i] == "9" and flat[i + 3] == "0" and flat[i + 4] == "4" for i in range(len(flat) - 4))
            s["exact_9vw04_inrow"] = 0
        else:
            s["partial_vw_adj_inrow"] = sum(G[r][c] == "V" and G[r][c + 1] == "W" for r in range(NR) for c in range(NC - 1))
            s["partial_vw_adj_flat"] = sum(flat[i] == "v" and flat[i + 1] == "w" for i in range(len(flat) - 1))
            s["exact_9vw04_inrow"] = 0
        s["exact_token_inrow"] = sum(w == TOK for row in W for w in row)
        s["exact_token_dual_samecol"] = sum(W[r][c] == TOK and W[r + 1][c] == TOK for r in range(NR - 1) for c in range(NC - 4))
        s["exact_token_flat"] = flat.count(TOK)
        s["exact_token_flat_gap25_pair"] = sum(flat[i:i + 5] == TOK and flat[i + 25:i + 30] == TOK for i in range(len(flat) - 29))
        return s

    def stats_combo(A, B):
        def w(r, c):
            return B[r][c] + A[r][c + 1].lower() + A[r][c + 2].lower() + B[r][c + 3] + B[r][c + 4]
        W = [[w(r, c) for c in range(NC - 4)] for r in range(NR)]
        return {
            "exact_token_inrow": sum(x == TOK for row in W for x in row),
            "exact_token_dual_samecol": sum(W[r][c] == TOK and W[r + 1][c] == TOK for r in range(NR - 1) for c in range(NC - 4)),
            "partial_9xx04_B": sum(x[0] == "9" and x[3] == "0" and x[4] == "4" for row in W for x in row),
            "partial_vw_A_pos12": sum(x[1] == "v" and x[2] == "w" for row in W for x in row),
        }, W

    def evaluate(K_, D_):
        M = maps(K_, D_)
        res = {name: stats_stream(kind, G) for name, (kind, G) in M.items()}
        res["combo: B@0,3,4 + A@1,2 (extra choice)"], _ = stats_combo(M["A: O[(k+d)%26]"][1], M["B: (d+k)%10"][1])
        return res, M

    obs, M = evaluate(K0, D0)

    # --- shuffle baselines: null 1 = digits permuted within each row; null 2 = letters permuted within each row
    rng = random.Random(SEED)
    nulls = {"digits_within_row": [], "letters_within_row": []}
    for _ in range(N_SHUF):
        D_ = [row[:] for row in D0]
        for row in D_: rng.shuffle(row)
        nulls["digits_within_row"].append(evaluate(K0, D_)[0])
    for _ in range(N_SHUF):
        Lp = [row[:] for row in L0]
        for row in Lp: rng.shuffle(row)
        Kp = [[O.index(x) for x in row] for row in Lp]
        nulls["letters_within_row"].append(evaluate(Kp, D0)[0])

    def summarize(name, metric, vals, o):
        n = len(vals); mean = sum(vals) / n
        sd = (sum((v - mean) ** 2 for v in vals) / n) ** 0.5
        ge = sum(v >= o for v in vals)
        return {"obs": o, "null_mean": round(mean, 3), "null_sd": round(sd, 3), "null_max": max(vals),
                "z": round((o - mean) / sd, 2) if sd > 0 else None,
                "p_upper": round((1 + ge) / (1 + n), 4)}

    table = {}
    for name in obs:
        table[name] = {}
        for metric in obs[name]:
            table[name][metric] = {nl: summarize(name, metric, [x[name][metric] for x in nulls[nl]], obs[name][metric])
                                   for nl in nulls}

    # --- checksum tests ---
    chk = {"mask36_windows": 0, "mask36_b58check_valid": 0, "wif_windows_checked_in_mask_streams": 0,
           "wif_checksum_valid": 0, "all_streams_wif_checksum_valid": 0, "hits": 0}
    hits = 0
    streams = {}
    for name, (kind, G) in M.items():
        streams[name] = "".join("".join(row) for row in G)
        streams[name + " |rev"] = streams[name][::-1]
    # combo stream: not per-cell; build per-position? combined output is window-defined. Instead build
    # 36-char mask windows from combo by evaluating each of 5 positions with the combo rule - ambiguous.
    # Skip combo for mask: combo produces no exact token (see results) -> nothing to test.
    for tag, s in streams.items():
        sl = s.lower()
        for i in range(len(s) - 35):
            if sl[i + 6:i + 11] == TOK and sl[i + 31:i + 36] == TOK:
                chk["mask36_windows"] += 1
                w = s[i:i + 36]
                if C.b58check_valid(w) is not None:
                    chk["mask36_b58check_valid"] += 1
        for L_, pre in ((51, "5"), (52, "KL")):
            for i in range(len(s) - L_ + 1):
                if s[i] in pre and set(s[i:i + L_]) <= C.B58SET:
                    if C.b58check_valid(s[i:i + L_]) is not None:
                        chk["all_streams_wif_checksum_valid"] += 1
                    if C.wif_candidate_matches(s[i:i + L_]):
                        hits += 1; save_hit(s[i:i + L_], f"{tag}|w{L_}@{i}")
    chk["hits"] = hits

    # structure notes: which maps are row-constant
    notes = {}
    for name, (kind, G) in M.items():
        notes[name] = {"distinct_symbols": len(set("".join("".join(r) for r in G))),
                       "rows_constant": sum(len(set(r)) == 1 for r in G),
                       "row_values_if_constant": [r[0] for r in G] if all(len(set(r)) == 1 for r in G) else None,
                       "stream_head": "".join("".join(r) for r in G)[:50]}

    out = {"run_at": K.now_sgt(), "order": O, "order_matches_task": order_ok, "missing": missing_info,
           "n_shuffles": N_SHUF, "seed": SEED, "observed": obs, "table": table, "checksum": chk,
           "structure": notes, "elapsed_s": round(time.time() - t0, 2),
           "solution_exists": SOLUTION.exists()}
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"order_ok": order_ok, "missing": missing_info, "checksum": chk, "elapsed": out["elapsed_s"]}, indent=1))
    for name in table:
        print("==", name, notes.get(name, ""))
        for metric, d in table[name].items():
            print("  ", metric, {nl: (v["obs"], v["null_mean"], v["null_sd"], v["z"], v["p_upper"]) for nl, v in d.items()})

if __name__ == "__main__":
    main()
