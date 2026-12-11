#!/usr/bin/env python3
"""HYP-001: Lag 28/29 PREDICTIVE test (rates already verified ~0.21).

Train on rows 0..15, test rows 16..20. Equality and modular models.
If accuracy clearly above base rate, derive keystream -> hash/WIF check.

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
LOG = ROOT / "clues/pass_hyp001_lag_predictive.json"
SOLUTION = ROOT / "SOLUTION.txt"
N = C.N_ORDER
ORDER = canon.order()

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
    ec_check(tag + "|sha", C.sha256(b))
    ec_check(tag + "|dsha", C.dsha(b))
    ec_check(tag + "|pipe_sha", C.sha256(b"9vw04|" + b))
    ec_check(tag + "|pipe_dsha", C.dsha(b"9vw04|" + b))


WRITE = False
planted = C.dsha(b"hyp001-selftest")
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

digits = canon.digits()  # 21x25 ints
letters = canon.letters()
li = [[ORDER.index(letters[r][c]) for c in range(25)] for r in range(21)]

TRAIN_ROWS = range(0, 16)
TEST_ROWS = range(16, 21)
BASE_RATE = 0.21  # observed equality rate


def score_model(name, predict_fn, use_rows):
    """predict_fn(r,c,lag_or_offset) -> predicted digit or None if inapplicable."""
    results = {}
    for label, dr, dc in [("lag28_as_1_3", 1, 3), ("lag29_as_1_4", 1, 4), ("off_1_3", 1, 3), ("off_1_4", 1, 4)]:
        ok_n = tot = 0
        for r in use_rows:
            rr, cc_base = r + dr, None
            if rr >= 21: continue
            for c in range(25):
                cc = c + dc
                if not (0 <= cc < 25):
                    continue
                pred = predict_fn(r, c, rr, cc)
                if pred is None:
                    continue
                tot += 1
                if pred == digits[rr][cc]:
                    ok_n += 1
        results[label] = {"n": tot, "hits": ok_n, "acc": (ok_n / tot if tot else 0.0)}
    return results


models = {}
# Equality model: predict digit[r+dr][c+dc] == digit[r][c]
models["equality"] = score_model("equality", lambda r, c, rr, cc: digits[r][c], TEST_ROWS)
models["equality_train"] = score_model("equality_train", lambda r, c, rr, cc: digits[r][c], TRAIN_ROWS)

# Modular: digit[dest] == digit[src] + k mod 10
for k in range(10):
    models[f"add_k{k}"] = score_model(
        f"add_k{k}",
        lambda r, c, rr, cc, k=k: (digits[r][c] + k) % 10,
        TEST_ROWS,
    )

# digit[dest] == digit[src] + letter_index(src) mod 10
models["add_letter_idx_mod10"] = score_model(
    "add_li",
    lambda r, c, rr, cc: (digits[r][c] + li[r][c]) % 10,
    TEST_ROWS,
)
models["add_letter_idx_dest_mod10"] = score_model(
    "add_li_dest",
    lambda r, c, rr, cc: (digits[r][c] + li[rr][cc]) % 10,
    TEST_ROWS,
)

# digit[dest] == (letter_index(dest) - letter_index(src)) mod 10
models["letter_delta_mod10"] = score_model(
    "ldelta10",
    lambda r, c, rr, cc: (li[rr][cc] - li[r][c]) % 10,
    TEST_ROWS,
)
# mod 26 then last digit / mod 10 already
models["letter_delta_mod26_mod10"] = score_model(
    "ldelta26",
    lambda r, c, rr, cc: ((li[rr][cc] - li[r][c]) % 26) % 10,
    TEST_ROWS,
)

# digit[dest] == letter_index(dest) % 10
models["dest_letter_mod10"] = score_model(
    "dest_li",
    lambda r, c, rr, cc: li[rr][cc] % 10,
    TEST_ROWS,
)

# Leave-one-row-out equality
loo = []
for hold in range(21):
    rows = [r for r in range(21) if r != hold]
    # only score on hold row as destination
    ok_n = tot = 0
    for r in range(21):
        if r + 1 != hold: continue
        for c in range(25):
            for dc in (3, 4):
                cc = c + dc
                if 0 <= cc < 25:
                    tot += 1
                    if digits[r][c] == digits[hold][cc]:
                        ok_n += 1
    loo.append({"hold_row": hold, "n": tot, "hits": ok_n, "acc": ok_n / tot if tot else 0})

# Best model on test
best_name, best_acc = None, -1.0
for name, res in models.items():
    if name.endswith("_train"): continue
    for label, st in res.items():
        if st["acc"] > best_acc and st["n"] >= 50:
            best_acc, best_name = st["acc"], f"{name}/{label}"

# Keystream from equality predictions along (1,+3) and (1,+4) full grid
def keystream_equality(dr, dc):
    ks = []
    for r in range(21 - dr):
        for c in range(25):
            cc = c + dc
            if 0 <= cc < 25:
                # predicted = source digit; record match bit + predicted
                pred = digits[r][c]
                actual = digits[r + dr][cc]
                ks.append(str(pred))
    return "".join(ks)

ks_streams = {
    "ks_eq_1_3": keystream_equality(1, 3),
    "ks_eq_1_4": keystream_equality(1, 4),
}
# residual stream actual-pred mod 10
for dr, dc, lab in [(1, 3, "1_3"), (1, 4, "1_4")]:
    res = []
    for r in range(21 - dr):
        for c in range(25):
            cc = c + dc
            if 0 <= cc < 25:
                res.append(str((digits[r + dr][cc] - digits[r][c]) % 10))
    ks_streams[f"residual_{lab}"] = "".join(res)

# If any model >> base rate, still try keystreams from best modular k
best_k = max(range(10), key=lambda k: models[f"add_k{k}"]["off_1_3"]["acc"])
ks_streams[f"pred_add_k{best_k}_1_3"] = "".join(
    str((digits[r][c] + best_k) % 10)
    for r in range(20) for c in range(25) if c + 3 < 25
)

for tag, s in ks_streams.items():
    try_stream(tag, s)

# Also linear lag-28/29 on flat digit array predictive: digit[i+lag]==digit[i]+k
flat = [digits[r][c] for r in range(21) for c in range(25)]
lag_mod = {}
for lag in (28, 29):
    for k in range(10):
        ok_n = tot = 0
        # test region: indices whose row from dest in TEST_ROWS
        for i in range(len(flat) - lag):
            r_dest = (i + lag) // 25
            if r_dest not in TEST_ROWS: continue
            tot += 1
            if flat[i + lag] == (flat[i] + k) % 10:
                ok_n += 1
        lag_mod[f"lag{lag}_add{k}"] = {"n": tot, "hits": ok_n, "acc": ok_n / tot if tot else 0}

sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
# Mechanism verdict
mech = "weak/open"
if best_acc >= BASE_RATE + 0.10:  # clearly above ~0.21
    mech = "above_chance_candidate"
elif best_acc <= BASE_RATE + 0.02:
    mech = "no_better_than_base_equality_rate"

result = {
    "hyp": "HYP-001",
    "title": "Lag 28/29 predictive models",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "train_rows": "0..15",
    "test_rows": "16..20",
    "base_rate_observed_equality": BASE_RATE,
    "models_test": {k: v for k, v in models.items() if not k.endswith("_train")},
    "equality_train": models.get("equality_train"),
    "leave_one_row_out_equality": loo,
    "lag_modular_on_test_rows": lag_mod,
    "best_model": best_name,
    "best_acc": best_acc,
    "mechanism_reading": mech,
    "totals": {"ec_unique": EC, "ec_raw": EC_RAW, "hits": len(HITS)},
    "hit_tags": HITS,
    "solution_file_nonempty": sol,
    "verdict": (
        "HIT" if HITS else
        f"MISS — predictive models best_acc={best_acc:.3f} ({best_name}); mechanism {mech}; keystream hashes 0 matches"
    ),
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
# compact print
compact_models = {k: {lab: round(st["acc"], 4) for lab, st in v.items()} for k, v in result["models_test"].items()}
print(json.dumps({
    "best_model": best_name, "best_acc": best_acc, "mechanism_reading": mech,
    "equality_test": models["equality"], "totals": result["totals"],
    "solution_file_nonempty": sol, "verdict": result["verdict"],
}, indent=2))
