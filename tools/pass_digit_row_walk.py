#!/usr/bin/env python3
"""Digit-chooses-next-row / next-occurrence walks for Gem Finder 9vw04.

New family only: the current cell's digit selects the next row, column, or
occurrence. First-hit Cayley letter-map walks are not repeated.

Offline. On a match write SOLUTION.txt mode 0600; never print the secret.
"""
from __future__ import annotations

import json
import os
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
from coincurve import PrivateKey

ROOT = Path("/workspace/gemfinder")
SOLUTION = ROOT / "SOLUTION.txt"
OUT_JSON = ROOT / "clues/pass_digit_row_walk.json"
PREV_JSON = ROOT / "clues/pass_cayley_rainbow_walk.json"
CAP_DIGESTS = 400
WALK_CAP = 64
NROWS, NCOLS = 21, 25
NCELLS = NROWS * NCOLS
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"

SEEDS = [
    ("token", "9vw04"),
    ("Brian", "Brian"),
    ("chance", "chance"),
    ("rainbow", "rainbow"),
    ("mirror", "mirror"),
    ("Shanks", "Shanks"),
    ("omitted", OMITTED),
    ("post_sents", "TIAIE"),
]

PREFIXES = [("bare", b""), ("tok", b"9vw04"), ("tokpipe", b"9vw04|")]
HASHES = ("sha256", "dsha256")

HIT = None
traces: list[tuple[str, str, str, dict]] = []
results: list[dict] = []
stats = {
    "traces": 0,
    "digests": 0,
    "ec": 0,
    "skipped_R3_prior": 0,
    "by_rule": defaultdict(int),
    "by_seed": defaultdict(int),
}


def build_layers():
    rows, _cols, _meta = C.load_grid()
    assert len(rows) == NROWS and all(len(r) == 50 for r in rows)
    letters, digits = [], []
    for r, row in enumerate(rows):
        lets, digs = [], []
        for c in range(NCOLS):
            L = ORDER[(c - r) % 26]
            d = row[2 * c + 1]
            raw = row[2 * c]
            if L == "O":
                assert raw == "0", (r, c, raw)
            else:
                assert raw == L, (r, c, raw, L)
            assert d.isdigit()
            lets.append(L)
            digs.append(d)
        letters.append(lets)
        digits.append(digs)
    first = {}
    positions = {ch: [] for ch in ORDER}
    row_col_of = {ch: {} for ch in ORDER}  # letter -> {row: col}
    for r in range(NROWS):
        for c in range(NCOLS):
            L = letters[r][c]
            flat = r * NCOLS + c
            if L not in first:
                first[L] = (r, c, digits[r][c], flat)
            positions[L].append(flat)
            row_col_of[L][r] = c
    return letters, digits, first, positions, row_col_of, rows


def first_seed_letter(seed: str) -> str | None:
    for ch in seed:
        if ch.isalpha() and ch.upper() in ORDER:
            return ch.upper()
    return None


def start_cell(seed: str, first: dict) -> tuple[int, int, str, str] | None:
    """First occurrence of the first seed letter."""
    L = first_seed_letter(seed)
    if L is None:
        return None
    r, c, d, _flat = first[L]
    return r, c, L, d


def walk_r1(r: int, c: int, letters, digits, mode: str, cap: int = WALK_CAP) -> tuple[str, dict]:
    """mode='row' → (r+d) mod 21, same c; mode='col' → same r, (c+d) mod 25."""
    out = []
    seen = {}
    stuck = False
    period = None
    for step in range(cap):
        d = digits[r][c]
        out.append(d)
        state = (r, c)
        if state in seen:
            stuck = True
            if period is None:
                period = step - seen[state]
            # fill remaining by continuing the cycle (deterministic)
        else:
            seen[state] = step
        if mode == "row":
            r = (r + int(d)) % NROWS
        else:
            c = (c + int(d)) % NCOLS
    return "".join(out), {"stuck": stuck, "period": period, "start_end": None}


def walk_r2(r: int, c: int, letters, digits, positions, row_col_of, cap: int = WALK_CAP) -> tuple[str, dict]:
    """Append d; r'=(r+d) mod 21; find L in that row, else next L after flat (wrap)."""
    out = []
    seen = {}
    n_fallback = 0
    stuck = False
    period = None
    for step in range(cap):
        L = letters[r][c]
        d = digits[r][c]
        out.append(d)
        state = (r, c)
        if state in seen:
            stuck = True
            if period is None:
                period = step - seen[state]
        else:
            seen[state] = step
        r2 = (r + int(d)) % NROWS
        if r2 in row_col_of[L]:
            r, c = r2, row_col_of[L][r2]
        else:
            n_fallback += 1
            flat = r * NCOLS + c
            locs = positions[L]
            nxt = next((p for p in locs if p > flat), None)
            if nxt is None:
                nxt = locs[0]
            r, c = divmod(nxt, NCOLS)
    return "".join(out), {"stuck": stuck, "period": period, "fallbacks": n_fallback}


def walk_r3(r: int, c: int, letters, digits, positions, cap: int = WALK_CAP) -> tuple[str, dict]:
    """Next row-major occurrence of the same letter (wrap)."""
    out = []
    seen = {}
    stuck = False
    period = None
    for step in range(cap):
        L = letters[r][c]
        d = digits[r][c]
        out.append(d)
        state = (r, c)
        if state in seen:
            stuck = True
            if period is None:
                period = step - seen[state]
        else:
            seen[state] = step
        flat = r * NCOLS + c
        locs = positions[L]
        nxt = next((p for p in locs if p > flat), None)
        if nxt is None:
            nxt = locs[0]
        r, c = divmod(nxt, NCOLS)
    return "".join(out), {"stuck": stuck, "period": period}


def r4_row_indices(seed: str) -> list[int]:
    """Letters: ORDER index mod 21; digits: literal row index."""
    idx = []
    for ch in seed:
        if ch.isdigit():
            idx.append(int(ch) % NROWS)
        elif ch.isalpha() and ch.upper() in ORDER:
            idx.append(ORDER.index(ch.upper()) % NROWS)
    return idx


def r4_traces(seed: str, letters, digits, rows_raw) -> dict[str, str]:
    idxs = r4_row_indices(seed)
    digs, lets, pairs = [], [], []
    for r in idxs:
        digs.append("".join(digits[r]))
        lets.append("".join(letters[r]))  # O is letter O, not '0'
        # pair-string: ORDER letter + digit (O stays 'O'; ASCII zeros only as digits)
        pairs.append("".join(letters[r][c] + digits[r][c] for c in range(NCOLS)))
    return {
        "R4_row_digits": "".join(digs),
        "R4_row_letters": "".join(lets),
        "R4_row_pairs": "".join(pairs),
    }


def load_prior_traces() -> set[str]:
    prior = set()
    if PREV_JSON.is_file():
        prev = json.load(open(PREV_JSON))
        for t in prev.get("trace_preview", []):
            # previews are truncated at 80; also store tag+len as weak key
            prior.add(t.get("preview", ""))
        # We will compare full traces against same-letter rules by
        # reconstructing from the previous script convention when needed.
        # Full traces of len<=80 are complete in preview.
        # For len>80 we only skip if our new trace's first 80 + len match a prior.
    return prior, prev if PREV_JSON.is_file() else {"trace_preview": []}


def r3_is_duplicate(trace: str, seed_name: str, prior_preview: list) -> bool:
    for t in prior_preview:
        if "same_letter" not in t.get("tag", "") and "nexthit_same" not in t.get("tag", ""):
            continue
        # same seed?
        if not t["tag"].endswith(":" + seed_name) and f":{seed_name}" not in t["tag"]:
            continue
        if t["len"] == len(trace) and t["preview"] == trace[:80]:
            return True
    return False


def add_trace(rule: str, seed_name: str, trace: str, meta: dict | None = None) -> None:
    if not trace:
        return
    traces.append((rule, seed_name, trace, meta or {}))
    stats["traces"] += 1
    stats["by_rule"][rule] += 1
    stats["by_seed"][seed_name] += 1


def write_solution(tag: str, payload: bytes, priv32: bytes) -> None:
    wif = C.priv_to_wif_c(priv32)
    with open(SOLUTION, "w") as f:
        f.write(f"tag={tag}\n")
        f.write(f"payload_len={len(payload)}\n")
        f.write(priv32.hex() + "\n")
        f.write(wif + "\n")
        f.write(f"addr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)


def priv_hits(priv32: bytes) -> bool:
    if not (1 <= int.from_bytes(priv32, "big") < C.N_ORDER):
        return False
    stats["ec"] += 1
    pk = PrivateKey(priv32)
    pub_c = pk.public_key.format(compressed=True)
    if pub_c == C.TARGET_PUB:
        return True
    if C.hash160(pub_c) == C.TARGET_HASH160:
        return True
    pub_u = pk.public_key.format(compressed=False)
    if C.hash160(pub_u) == C.TARGET_HASH160:
        return True
    return False


def run_hashes() -> None:
    global HIT
    seen: set[bytes] = set()
    for rule, seed_name, trace, _m in traces:
        body = trace.encode("ascii")
        tag = f"{rule}:{seed_name}"
        for pname, pref in PREFIXES:
            payload = pref + body
            for hname in HASHES:
                if stats["digests"] >= CAP_DIGESTS:
                    return
                key = payload + b"\x00" + hname.encode()
                if key in seen:
                    continue
                seen.add(key)
                digest = C.sha256(payload) if hname == "sha256" else C.dsha(payload)
                stats["digests"] += 1
                rec = {
                    "tag": f"{tag}:{pname}:{hname}",
                    "trace_len": len(trace),
                    "digest_prefix": digest[:8].hex(),
                    "match": False,
                }
                results.append(rec)
                if priv_hits(digest):
                    rec["match"] = True
                    write_solution(rec["tag"], payload, digest)
                    HIT = rec["tag"]
                    return


def main() -> None:
    t0 = time.time()
    letters, digits, first, positions, row_col_of, rows_raw = build_layers()
    _prior_set, prev_obj = load_prior_traces()
    prior_preview = prev_obj.get("trace_preview", [])
    r3_included = []
    r3_skipped = []
    start_log = {}

    for seed_name, seed in SEEDS:
        st = start_cell(seed, first)
        if st is None:
            continue
        r0, c0, L0, d0 = st
        start_log[seed_name] = {
            "seed": seed,
            "start_letter": L0,
            "start": [r0, c0],
            "start_digit": d0,
        }

        tr, meta = walk_r1(r0, c0, letters, digits, "row")
        meta["start"] = [r0, c0]
        add_trace("R1_row", seed_name, tr, meta)

        tr, meta = walk_r1(r0, c0, letters, digits, "col")
        meta["start"] = [r0, c0]
        add_trace("R1_col", seed_name, tr, meta)

        tr, meta = walk_r2(r0, c0, letters, digits, positions, row_col_of)
        meta["start"] = [r0, c0]
        add_trace("R2_rowjump_findL", seed_name, tr, meta)

        tr, meta = walk_r3(r0, c0, letters, digits, positions)
        meta["start"] = [r0, c0]
        if r3_is_duplicate(tr, seed_name, prior_preview):
            stats["skipped_R3_prior"] += 1
            r3_skipped.append({"seed": seed_name, "len": len(tr), "preview": tr[:80]})
        else:
            add_trace("R3_same_letter", seed_name, tr, meta)
            r3_included.append(seed_name)

        for rule, tr in r4_traces(seed, letters, digits, rows_raw).items():
            add_trace(rule, seed_name, tr, {"rows": r4_row_indices(seed)})

    run_hashes()

    out = {
        "family": "digit_chooses_row_or_occurrence",
        "seeds": [{"name": n, "seed": s} for n, s in SEEDS],
        "starts": start_log,
        "R3_policy": "include only if not already present as same-letter cap64 in pass_cayley_rainbow_walk.json (full seed first-hit prefix walks were prior; start-at-first-letter walks are new if traces differ)",
        "R3_included_seeds": r3_included,
        "R3_skipped_as_prior": r3_skipped,
        "traces": stats["traces"],
        "digests": stats["digests"],
        "EC_checks": stats["ec"],
        "by_rule": dict(stats["by_rule"]),
        "by_seed": dict(stats["by_seed"]),
        "hits": 1 if HIT else 0,
        "hit_tag": HIT,
        "solution_written": bool(HIT),
        "zero_rewritten_to_O": False,
        "elapsed_s": round(time.time() - t0, 3),
        "trace_preview": [
            {
                "tag": f"{rule}:{seed}",
                "len": len(tr),
                "preview": tr[:80],
                "meta": {k: v for k, v in meta.items() if k in ("stuck", "period", "fallbacks", "start", "rows")},
            }
            for rule, seed, tr, meta in traces
        ],
        "results": results,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n")
    print(f"traces={stats['traces']}")
    print("by_rule:", dict(stats["by_rule"]))
    print("by_seed:", dict(stats["by_seed"]))
    print(f"R3 included={r3_included} skipped_prior={stats['skipped_R3_prior']}")
    print(f"digests={stats['digests']} EC={stats['ec']} cap={CAP_DIGESTS}")
    print(f"hit={bool(HIT)} solution_written={bool(HIT)}")
    print(f"log={OUT_JSON}")


if __name__ == "__main__":
    main()
