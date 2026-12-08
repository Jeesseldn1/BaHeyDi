#!/usr/bin/env python3
"""Cayley-table rainbow-walk / lookup for Gem Finder 9vw04.

The 21×25 letter layer is a lookup table: seed characters select occurrences,
emit paired digits (ASCII 0 kept as zero), then optionally walk a next-key
rule up to a length cap. Hashes are checked against the published compressed
pubkey. Offline only. On a match, write SOLUTION.txt mode 0600; never print
the secret.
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
OUT_JSON = ROOT / "clues/pass_cayley_rainbow_walk.json"
CAP_DIGESTS = 600
CAP_TRACES = 200
WALK_CAPS = (32, 64)

ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"
TOKEN = "9vw04"
S20 = "10219675314392290314"
S18, S_TAIL = S20[:18], S20[18:]
S21_0 = S18 + "0" + S_TAIL
NROWS, NCOLS = 21, 25
NCELLS = NROWS * NCOLS  # 525

PREFIXES = [("bare", b""), ("tokpipe", b"9vw04|"), ("tok", b"9vw04")]
HASHES = ("sha256", "dsha256")

SEEDS = [
    ("token", "9vw04"),
    ("Brian", "Brian"),
    ("brain", "brain"),
    ("chance", "chance"),
    ("rainbow", "rainbow"),
    ("mirror", "mirror"),
    ("Shanks", "Shanks"),
    ("GemFinder", "GemFinder"),
    ("post_sents", "TIAIE"),  # sentence initials of the main paragraph
    ("omitted", OMITTED),
]

HIT = None
traces: list[tuple[str, str, str]] = []  # tag, seed_name, trace
results: list[dict] = []
stats = {"traces": 0, "digests": 0, "ec": 0, "by_rule": defaultdict(int), "by_seed": defaultdict(int)}


def build_layers():
    rows, _cols, _meta = C.load_grid()
    assert len(rows) == NROWS and all(len(r) == 50 for r in rows)
    letters = []
    digits = []
    for r, row in enumerate(rows):
        lets, digs = [], []
        for c in range(NCOLS):
            L = ORDER[(c - r) % 26]
            d = row[2 * c + 1]
            raw_let = row[2 * c]
            # Letter slot of an O-pair is transcribed "0"; ORDER says O.
            if L == "O":
                assert raw_let == "0", (r, c, raw_let)
            else:
                assert raw_let == L, (r, c, raw_let, L)
            assert d.isdigit() and d in "0123456789"
            lets.append(L)
            digs.append(d)
        letters.append(lets)
        digits.append(digs)
    first = {}
    all_hits = {ch: [] for ch in ORDER}
    positions = {ch: [] for ch in ORDER}
    for r in range(NROWS):
        for c in range(NCOLS):
            L = letters[r][c]
            d = digits[r][c]
            flat = r * NCOLS + c
            if L not in first:
                first[L] = (r, c, d, flat)
            all_hits[L].append(d)
            positions[L].append(flat)
    assert set(first) == set(ORDER)
    return letters, digits, first, all_hits, positions


def firsthit_seed(seed: str, first: dict) -> tuple[str, str | None, int | None, str | None]:
    """Lookup each seed char: digits appended as-is; letters use first row-major hit."""
    out = []
    last_L = last_flat = last_d = None
    for ch in seed:
        if ch.isdigit():
            out.append(ch)  # keep ASCII 0
            continue
        if not ch.isalpha():
            continue
        L = ch.upper()
        if L not in ORDER:
            continue
        r, c, d, flat = first[L]
        out.append(d)
        last_L, last_flat, last_d = L, flat, d
    return "".join(out), last_L, last_flat, last_d


def first_letter_start(seed: str, first: dict) -> tuple[str, str | None, int | None, str | None]:
    """Leading digits as-is, then only the first letter as walk start (ignore later seed letters)."""
    out = []
    started = False
    last_L = last_flat = last_d = None
    for ch in seed:
        if not started and ch.isdigit():
            out.append(ch)
            continue
        if ch.isalpha() and ch.upper() in ORDER:
            L = ch.upper()
            r, c, d, flat = first[L]
            out.append(d)
            last_L, last_flat, last_d = L, flat, d
            started = True
            break
    return "".join(out), last_L, last_flat, last_d


def walk_until(trace: str, L, flat, d, cap: int, step_fn) -> str:
    chars = list(trace)
    seen_states = set()
    while len(chars) < cap and L is not None and d is not None:
        state = (L, flat, d, step_fn.__name__)
        # still fill through a cycle up to cap; guard only against a stuck state
        if state in seen_states and len(chars) >= cap:
            break
        seen_states.add(state)
        L, flat, d = step_fn(L, flat, d)
        if L is None or d is None:
            break
        chars.append(d)
    return "".join(chars[:cap])


def make_steppers(letters, digits, first, positions):
    def nextkey_order(L, flat, d):
        nxt = ORDER[(ORDER.index(L) + int(d)) % 26]
        r, c, nd, nflat = first[nxt]
        return nxt, nflat, nd

    def nextkey_succ(L, flat, d):
        nflat = (flat + 1) % NCELLS
        nr, nc = divmod(nflat, NCOLS)
        nxt = letters[nr][nc]
        r, c, nd, fflat = first[nxt]
        return nxt, fflat, nd

    def step_plus1(L, flat, d):
        nflat = (flat + 1) % NCELLS
        nr, nc = divmod(nflat, NCOLS)
        nxt = letters[nr][nc]
        nd = digits[nr][nc]
        return nxt, nflat, nd

    def nexthit_wrap_order(L, flat, d):
        nxt = ORDER[(ORDER.index(L) + int(d)) % 26]
        locs = positions[nxt]
        after = next((p for p in locs if p > flat), None)
        nflat = after if after is not None else locs[0]
        nr, nc = divmod(nflat, NCOLS)
        return nxt, nflat, digits[nr][nc]

    def nexthit_same_letter(L, flat, d):
        """Jump to the next row-major occurrence of the same letter (wrap)."""
        locs = positions[L]
        after = next((p for p in locs if p > flat), None)
        nflat = after if after is not None else locs[0]
        nr, nc = divmod(nflat, NCOLS)
        return L, nflat, digits[nr][nc]

    return {
        "nextkey_order": nextkey_order,
        "nextkey_succ": nextkey_succ,
        "step_plus1": step_plus1,
        "nexthit_wrap_order": nexthit_wrap_order,
        "nexthit_same_letter": nexthit_same_letter,
    }


def allhits_concat(seed: str, all_hits: dict) -> str:
    out = []
    for ch in seed:
        if ch.isdigit():
            out.append(ch)
            continue
        if ch.isalpha() and ch.upper() in ORDER:
            out.extend(all_hits[ch.upper()])
    return "".join(out)


def helix_path(seed: str, helix: str) -> str:
    out = []
    n = len(helix)
    for ch in seed:
        if ch.isdigit():
            out.append(helix[int(ch) % n])
        elif ch.isalpha() and ch.upper() in ORDER:
            out.append(helix[ORDER.index(ch.upper()) % n])
    return "".join(out)


def add_trace(rule: str, seed_name: str, trace: str) -> None:
    if not trace:
        return
    if stats["traces"] >= CAP_TRACES:
        return
    tag = f"{rule}:{seed_name}"
    traces.append((tag, seed_name, trace))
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
    for tag, _seed, trace in traces:
        body = trace.encode("ascii")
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


def cycle_info(letters, first, step_fn) -> dict:
    """Describe the first-hit functional graph (letter → next letter)."""
    periods = {}
    for start in ORDER:
        r, c, d, flat = first[start]
        L, fl, dd = start, flat, d
        seen = {}
        steps = 0
        while L not in seen and steps < 64:
            seen[L] = steps
            L, fl, dd = step_fn(L, fl, dd)
            steps += 1
        periods[start] = {"start": start, "cycle_start": seen.get(L), "period": steps - seen.get(L, 0), "len_to_cycle": seen.get(L, steps)}
    # unique cycle lengths
    uniq = sorted({v["period"] for v in periods.values()})
    return {"periods_seen": uniq, "by_start_sample": {k: periods[k] for k in list(ORDER)[:6]}}


def main() -> None:
    t0 = time.time()
    letters, digits, first, all_hits, positions = build_layers()
    steppers = make_steppers(letters, digits, first, positions)

    for seed_name, seed in SEEDS:
        short, L, flat, d = firsthit_seed(seed, first)
        add_trace("firsthit_seed", seed_name, short)

        for cap in WALK_CAPS:
            add_trace(
                f"nextkey_order_cap{cap}",
                seed_name,
                walk_until(short, L, flat, d, cap, steppers["nextkey_order"]),
            )
            add_trace(
                f"nextkey_succ_cap{cap}",
                seed_name,
                walk_until(short, L, flat, d, cap, steppers["nextkey_succ"]),
            )

        add_trace(
            "nexthit_wrap_order_cap64",
            seed_name,
            walk_until(short, L, flat, d, 64, steppers["nexthit_wrap_order"]),
        )
        add_trace(
            "nexthit_same_letter_cap64",
            seed_name,
            walk_until(short, L, flat, d, 64, steppers["nexthit_same_letter"]),
        )
        add_trace(
            "step_plus1_cap64",
            seed_name,
            walk_until(short, L, flat, d, 64, steppers["step_plus1"]),
        )
        add_trace("allhits_concat", seed_name, allhits_concat(seed, all_hits))
        add_trace("helix_S20", seed_name, helix_path(seed, S20))

    run_hashes()

    # diagnostics: first-hit walk is a map on 26 letters
    cyc_order = cycle_info(letters, first, steppers["nextkey_order"])
    cyc_succ = cycle_info(letters, first, steppers["nextkey_succ"])

    # occurrence counts
    occ = {L: len(all_hits[L]) for L in ORDER}

    out = {
        "seeds": [{"name": n, "seed": s} for n, s in SEEDS],
        "S20": S20,
        "omitted": OMITTED,
        "letter_occurrence_counts": occ,
        "firsthit_cycle_nextkey_order": cyc_order,
        "firsthit_cycle_nextkey_succ": cyc_succ,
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
            {"tag": tag, "len": len(tr), "preview": tr[:80]}
            for tag, _n, tr in traces
        ],
        "results": results,
    }
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n")
    print(f"traces={stats['traces']} (cap {CAP_TRACES})")
    print("by_rule:", dict(stats["by_rule"]))
    print("by_seed:", dict(stats["by_seed"]))
    print(f"digests={stats['digests']} EC={stats['ec']} cap={CAP_DIGESTS}")
    print(f"hit={bool(HIT)} solution_written={bool(HIT)}")
    print(f"log={OUT_JSON}")
    print("firsthit nextkey_order periods:", cyc_order["periods_seen"])
    print("firsthit nextkey_succ periods:", cyc_succ["periods_seen"])


if __name__ == "__main__":
    main()
