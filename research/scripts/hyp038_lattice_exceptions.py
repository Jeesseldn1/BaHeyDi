#!/usr/bin/env python3
"""HYP-038: digit-lattice generator model; read the exceptions (rule-breakers) and followers.

Proven signal (A3): digit(r,c) == digit(r-1,c-3) at ~21.4%, == digit(r-1,c-4) at ~21.0% (vs 10% chance).
Model: each digit is copied from its predecessor at offset (1,+3) or (1,+4), maybe + a constant shift s
(mod 10). Predictable cells = r>=1 and c-off>=0 (no wrap). Exception = predictable cell where digit !=
(pred + s) mod 10. Follower = predictable cell where it matches. Hypothesis: planted info is in the
exceptions (positions or values); followers are filler. (Also read followers, since they are the rarer,
signal-elevated set.)

Rules: R3 off=3, R4 off=4; best shift s* chosen to MAXIMISE followers (so exceptions are minimal);
also s=0. Read EXC and FOLLOW sets row-major and column-major, face-value (letter+digit) and digit-only.
Check: mask 9vw04, Base58Check WIF windows, address; sha256/dsha of each string as key.
Null: shuffle digits (100x), count followers/exceptions under same rule; test clustering of real
exception positions vs null (nearest-neighbour + per-row/col distribution).
Offline; hits only to SOLUTION.txt (0600).
"""
import json, os, re, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
sys.path.insert(0, "/workspace/gemfinder/tools"); sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon
from coincurve import PrivateKey

ROOT = Path("/workspace/gemfinder"); SOLUTION = ROOT / "SOLUTION.txt"; OUT = ROOT / "research/legend_2026-12-11"
NR, NC = 21, 25
LET = canon.letters(); DIG = np.array(canon.digits())
HITS = []; WRITE = True; seen_scalar = set()

def write_sol(kind, mat, tag):
    if not WRITE: HITS.append({"kind": kind, "tag": tag, "selftest": True}); return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f: f.write(mat + f"\nkind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600); HITS.append({"kind": kind, "tag": tag})

def ec_bytes(k, tag):
    v = int.from_bytes(k, "big")
    if not (1 <= v < C.N_ORDER) or k in seen_scalar: return
    seen_scalar.add(k)
    if C.priv_matches(k): write_sol("priv32hex", k.hex(), tag)

def masks_wif(s, tag, st):
    cu = s.upper().replace("O", "0")
    pos = {i for i in range(len(cu) - 4) if cu[i:i + 5] == "9VW04"}
    st["tok"] += len(pos); st["mask36"] += sum(1 for p in pos if p + 25 in pos and p >= 6)
    t = s.replace("0", "o"); n = len(t); i = 0
    while i < n:
        if t[i] in C.B58SET:
            j = i
            while j < n and t[j] in C.B58SET: j += 1
            for stt in range(i, max(i, j - 50)):
                for L, okc in ((52, "KL"), (51, "5")):
                    if t[stt] in okc and stt + L <= j:
                        st["wif_cand"] += 1; w = t[stt:stt + L]
                        if C.b58check_valid(w) is not None:
                            st["wif_valid"] += 1
                            if C.wif_candidate_matches(w): write_sol("wif", w, tag + "|wif")
            i = j
        else: i += 1

def hash_read(s, tag):
    b = s.encode()
    ec_bytes(C.sha256(b), tag + "|sha"); ec_bytes(C.dsha(b), tag + "|dsha")
    ec_bytes(C.sha256(s.lower().encode()), tag + "|shaL"); ec_bytes(C.sha256(s.upper().encode()), tag + "|shaU")

def predict_mask(off):
    M = np.zeros((NR, NC), bool)
    M[1:, off:] = True
    return M

def followers(off, s):
    M = predict_mask(off)
    pred = np.zeros((NR, NC), int)
    pred[1:, off:] = (DIG[:-1, :NC - off] + s) % 10
    follow = M & (DIG == pred)
    return M, follow

def best_shift(off):
    M = predict_mask(off); best = (0, -1)
    for s in range(10):
        _, f = followers(off, s); c = int(f[M].sum())
        if c > best[1]: best = (s, c)
    return best

def cluster_stats(positions):
    if len(positions) < 2: return {"n": len(positions)}
    P = np.array(positions)
    # mean nearest-neighbour (Chebyshev) distance
    d = []
    for i in range(len(P)):
        dd = np.abs(P - P[i]).max(axis=1); dd[i] = 999; d.append(dd.min())
    rper = np.bincount(P[:, 0], minlength=NR); cper = np.bincount(P[:, 1], minlength=NC)
    return {"n": len(P), "mean_nn": float(np.mean(d)), "row_std": float(rper.std()), "col_std": float(cper.std())}

def read_set(mask, tag, st):
    rm_fv = "".join(LET[r][c] + str(DIG[r][c]) for r in range(NR) for c in range(NC) if mask[r][c])
    rm_d = "".join(str(DIG[r][c]) for r in range(NR) for c in range(NC) if mask[r][c])
    cm_fv = "".join(LET[r][c] + str(DIG[r][c]) for c in range(NC) for r in range(NR) if mask[r][c])
    cm_d = "".join(str(DIG[r][c]) for c in range(NC) for r in range(NR) if mask[r][c])
    for nm, s in (("rm_fv", rm_fv), ("rm_d", rm_d), ("cm_fv", cm_fv), ("cm_d", cm_d)):
        masks_wif(s, tag + "|" + nm, st); hash_read(s, tag + "|" + nm)
    return len(rm_d)

def null_counts(off, s, n, rng):
    outs = []
    for _ in range(n):
        d = rng.permutation(DIG.ravel()).reshape(NR, NC)
        M = predict_mask(off); pred = np.zeros((NR, NC), int); pred[1:, off:] = (d[:-1, :NC - off] + s) % 10
        follow = M & (d == pred)
        outs.append(int(follow[M].sum()))
    return outs

if __name__ == "__main__":
    t0 = time.time(); rng = np.random.default_rng(38); NN = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    # self-test
    WRITE = False; st0 = {"hits0": len(HITS)}
    pk = PrivateKey(C.dsha(b"hyp038")); _r = (C.TARGET_PUB, C.TARGET_HASH160)
    C.TARGET_PUB = pk.public_key.format(compressed=True); C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
    sttmp = {"tok": 0, "mask36": 0, "wif_cand": 0, "wif_valid": 0}; masks_wif("xx" + C.priv_to_wif_c(C.dsha(b"hyp038")) + "yy", "t", sttmp)
    chk = {"wif_detect": len(HITS) > 0}
    seen_scalar.clear(); h0 = len(HITS); hash_read("hyp038", "t"); chk["hash_detect"] = len(HITS) > h0
    stm = {"tok": 0, "mask36": 0, "wif_cand": 0, "wif_valid": 0}; masks_wif("A" * 6 + "9vw04" + "B" * 20 + "9vw04", "t", stm); chk["mask_detect"] = stm["mask36"] == 1
    C.TARGET_PUB, C.TARGET_HASH160 = _r; HITS.clear(); seen_scalar.clear(); WRITE = True
    # verify base rates match A3
    _, f3 = followers(3, 0); _, f4 = followers(4, 0)
    chk["rate3_near_0.214"] = abs(f3[predict_mask(3)].mean() - 0.2136) < 0.02
    chk["rate4_near_0.21"] = abs(f4[predict_mask(4)].mean() - 0.2095) < 0.02
    print("SELF-TEST", "PASS" if all(chk.values()) else "FAIL", chk)
    if not all(chk.values()): sys.exit(1)

    res = {"hyp": "HYP-038", "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"), "offline": True,
           "self_test": chk, "rules": {}, "reads": {}}
    for off in (3, 4):
        s_star, fcount = best_shift(off)
        M = predict_mask(off); npred = int(M.sum())
        for s, label in ((s_star, f"s{str(s_star)}_best"), (0, "s0")):
            _, follow = followers(off, s)
            exc = M & ~follow
            fcnt = int(follow.sum()); ecnt = int(exc.sum())
            exc_pos = [(r, c) for r in range(NR) for c in range(NC) if exc[r][c]]
            fol_pos = [(r, c) for r in range(NR) for c in range(NC) if follow[r][c]]
            null = null_counts(off, s, NN, rng)
            na = np.array(null)
            key = f"off{off}_{label}"
            res["rules"][key] = {"offset": off, "shift": s, "n_predictable": npred,
                                 "followers": fcnt, "exceptions": ecnt, "follow_rate": round(fcnt / npred, 4),
                                 "null_followers_mean": float(na.mean()), "null_followers_max": int(na.max()),
                                 "null_followers_p95": float(np.percentile(na, 95)),
                                 "frac_null_follow>=real": float((na >= fcnt).mean()),
                                 "exc_cluster": cluster_stats(exc_pos), "follow_cluster": cluster_stats(fol_pos)}
            ste = {"tok": 0, "mask36": 0, "wif_cand": 0, "wif_valid": 0}
            le = read_set(exc, f"{key}|EXC", ste)
            stf = {"tok": 0, "mask36": 0, "wif_cand": 0, "wif_valid": 0}
            lf = read_set(follow, f"{key}|FOL", stf)
            res["reads"][key] = {"exc_len": le, "exc_read": ste, "fol_len": lf, "fol_read": stf}
    sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
    res["solution_file_nonempty"] = sol; res["n_null"] = NN; res["seconds"] = round(time.time() - t0, 1)
    res["verdict"] = "HIT" if sol else "MISS"
    (OUT / "hyp038_lattice_exceptions.json").write_text(json.dumps(res, indent=2, default=lambda x: bool(x) if isinstance(x, np.bool_) else float(x)) + "\n")
    print(json.dumps({"rules": res["rules"], "reads": res["reads"], "solution_file_nonempty": sol, "verdict": res["verdict"], "seconds": res["seconds"]}, indent=2, default=lambda x: bool(x) if isinstance(x, np.bool_) else float(x)))
