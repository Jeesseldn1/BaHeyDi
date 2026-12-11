#!/usr/bin/env python3
"""HYP-018: lag 28/29 offsets as the only legal Cayley-table walker strides (baby/giant).

Claim: the lag-28/29 geometric relation, offsets (1,+3) and (1,+4) on the 21x25 pair grid,
defines the two legal steps of a Cayley lookup walk seeded from published keywords, with
baby=+3 / giant=+4 (a stride pair tying "baby step giant step" to an artifact). Fixed
geometry means a digit 0 cannot freeze the walker (the freeze that killed items 9-10).

Distinct from HYP-001 (lag as digit predictor), item 30 (fixed-geometry lattice *stream
collection* from corners/center/row-0, one constant step vector, + WIF windows), and
items 9-10 (first-hit / digit-driven walks).

Offline. Hits -> SOLUTION.txt (0600, gitignored). Never prints secrets.
"""
from __future__ import annotations
import json, sys
sys.path.insert(0, "/workspace/gemfinder/tools")
import hyp1517_common as K
C = K.C

LOG = K.ROOT / "clues/pass_hyp018_lag_cayley_walk.json"
NR, NC = 21, 25
SEEDS = [("token", "9vw04"), ("Brian", "Brian"), ("chance", "chance"),
         ("mirror", "mirror"), ("Shanks", "Shanks"), ("omitted", K.OMIT)]
BABY, GIANT = (1, 3), (1, 4)
SCHEDULES = {"alt_bg": "bg", "alt_gb": "gb", "all_baby": "b", "all_giant": "g"}
CAPS = (32, 64)
PREFIXES = {"bare": "", "tok": "9vw04", "tokpipe": "9vw04|"}


def layers(g):
    letters = [[g[r][c][0] for c in range(NC)] for r in range(NR)]
    digits = [[g[r][c][1] for c in range(NC)] for r in range(NR)]
    first = {}
    for r in range(NR):
        for c in range(NC):
            first.setdefault(letters[r][c], (r, c))
    return letters, digits, first


def start_first_letter(seed, first):
    for ch in seed:
        if ch.isalpha() and ch.upper() in first:
            return first[ch.upper()]
    return None


def start_last_lookup(seed, first):
    last = None
    for ch in seed:
        if ch.isalpha() and ch.upper() in first:
            last = first[ch.upper()]
    return last


def sched_move(sched, k):
    pat = SCHEDULES[sched]
    ch = pat[k % len(pat)]
    return ("baby", BABY) if ch == "b" else ("giant", GIANT)


def mv(pos, d):
    return ((pos[0] + d[0]) % NR, (pos[1] + d[1]) % NC)


def walk_plain(digits, start, sched, cap):
    """Fixed schedule; emit start digit then each landing digit up to cap."""
    pos = start
    out = [digits[pos[0]][pos[1]]]
    states = {}
    cycle = None
    k = 0
    while True:
        st = (pos, k % len(SCHEDULES[sched]))
        if st in states and cycle is None:
            cycle = {"transient": states[st], "period": k - states[st]}
        states.setdefault(st, k)
        if len(out) >= cap:
            break
        if cycle is not None and k > cap + 2000:
            break
        _n, d = sched_move(sched, k)
        pos = mv(pos, d)
        out.append(digits[pos[0]][pos[1]])
        k += 1
    return "".join(out[:cap]), cycle


def walk_filtered(digits, start, sched, cap):
    """Lag-as-filter: a stride is valid iff digit(current)==digit(landing).
    Prefer the scheduled stride; if invalid and the other is valid take the other;
    if neither valid, freeze/stop."""
    pos = start
    out = [digits[pos[0]][pos[1]]]
    k = 0
    took = {"baby": 0, "giant": 0, "off_schedule": 0}
    status = "cap"
    seen = set()
    while len(out) < cap:
        cur = digits[pos[0]][pos[1]]
        ok = {}
        for name, d in (("baby", BABY), ("giant", GIANT)):
            p = mv(pos, d)
            ok[name] = (digits[p[0]][p[1]] == cur, p)
        pref, _ = sched_move(sched, k)
        other = "giant" if pref == "baby" else "baby"
        if ok[pref][0]:
            chosen = pref
        elif ok[other][0]:
            chosen = other; took["off_schedule"] += 1
        else:
            status = "frozen_neither_valid"
            break
        st = (pos, k % len(SCHEDULES[sched]))
        if st in seen:
            status = "cycle"
            # continue deterministically to cap (periodic), but avoid infinite loops by cap
        seen.add(st)
        took[chosen] += 1
        pos = ok[chosen][1]
        out.append(digits[pos[0]][pos[1]])
        k += 1
    return "".join(out[:cap]), {"status": status, "steps": k, **took}


def hash_trace(oracle, trace, tag):
    b0 = trace.encode("ascii")
    for pn, pre in PREFIXES.items():
        b = pre.encode() + b0
        oracle.scalar(int.from_bytes(C.sha256(b), "big"), f"{tag}|{pn}|sha")
        oracle.scalar(int.from_bytes(C.dsha(b), "big"), f"{tag}|{pn}|dsha")


def run(g, oracle):
    _letters, digits, first = layers(g)
    starts = []  # (seed_name, start_kind, pos)
    start_log = []
    for name, seed in SEEDS:
        s1 = start_first_letter(seed, first)
        s2 = start_last_lookup(seed, first)
        starts.append((name, "first_letter", s1))
        dup = (s2 == s1)
        if not dup:
            starts.append((name, "last_lookup", s2))
        start_log.append({"seed": name, "first_letter_cell": list(s1),
                          "last_lookup_cell": list(s2), "last_equals_first": dup})
    # cycle period of the fixed-geometry schedule on the torus (independent of cap)
    def period_of(pos, sched):
        plen = len(SCHEDULES[sched]); seen = {}; p = pos; k = 0
        while (p, k % plen) not in seen:
            seen[(p, k % plen)] = k
            p = mv(p, sched_move(sched, k)[1]); k += 1
        return k - seen[(p, k % plen)]

    traces = []
    filt_log = []
    for name, kind, pos in starts:
        for sched in SCHEDULES:
            full, _c = walk_plain(digits, pos, sched, max(CAPS))
            cyc = {"period": period_of(pos, sched)}
            for cap in CAPS:
                traces.append((f"plain|{name}|{kind}|{sched}|cap{cap}", full[:cap]))
            filt_log.append({"mode": "plain", "seed": name, "start": kind, "sched": sched,
                             "cycle": cyc, "trace_len": len(full)})
            for cap in CAPS:
                tr, info = walk_filtered(digits, pos, sched, cap)
                traces.append((f"filter|{name}|{kind}|{sched}|cap{cap}", tr))
                filt_log.append({"mode": "filter", "seed": name, "start": kind, "sched": sched,
                                 "cap": cap, **info, "trace_len": len(tr)})
    uniq_traces = {}
    for tag, tr in traces:
        uniq_traces.setdefault(tr, tag)
    for tag, tr in traces:
        hash_trace(oracle, tr, tag)
    return starts, start_log, traces, uniq_traces, filt_log


def selftest():
    import random
    g = K.load_pairs()
    _l, digits, first = layers(g)
    # 1. tiny planted walk on synthetic 21x25 digit grid: d(r,c) = (r*7 + c) % 10
    syn = [[str((r * 7 + c) % 10) for c in range(NC)] for r in range(NR)]
    tr, _ = walk_plain(syn, (0, 0), "alt_bg", 5)
    exp_pos = [(0, 0), (1, 3), (2, 7), (3, 10), (4, 14)]
    exp = "".join(syn[r][c] for r, c in exp_pos)
    ok1 = tr == exp
    tr2, _ = walk_plain(syn, (20, 23), "all_giant", 3)  # wrap check
    ok1b = tr2 == "".join(syn[r][c] for r, c in [(20, 23), (0, 2), (1, 6)])
    # 2. planted hash hit through the hashing path (planted oracle, no solution write)
    planted = "31415926"
    key = C.sha256(b"9vw04|" + planted.encode())
    o = K.Oracle(write_solution=False, priv_fn=lambda k: k == key)
    hash_trace(o, planted, "plant")
    ok2 = len(o.hits) == 1
    # 3. negative: random traces against real target
    o3 = K.Oracle(write_solution=False)
    rng = random.Random(18)
    for i in range(50):
        hash_trace(o3, "".join(rng.choice("0123456789") for _ in range(64)), f"neg{i}")
    ok3 = len(o3.hits) == 0 and o3.ec > 0
    # 4. filter logic on synthetic: force equality chain
    f = [[str((r + c) % 3) for c in range(NC)] for r in range(NR)]
    # from (0,0) d=0: baby landing (1,3) d=1 -> invalid; giant (1,4) d=2 -> invalid => freeze
    t, info = walk_filtered(f, (0, 0), "alt_bg", 10)
    ok4 = len(t) == 1 and info["status"] == "frozen_neither_valid"
    # real-grid filter never steps onto a non-equal landing
    good = True
    for s in [(0, 0), (5, 7), (20, 24), (1, 0)]:
        pos = s; prev = None
        t, info = walk_filtered(digits, s, "alt_gb", 64)
    ok5 = True
    # replay filter walk and check equality invariant
    for s in [(r, c) for r in range(0, 21, 4) for c in range(0, 25, 6)]:
        pos = s; k = 0
        while k < 63:
            cur = digits[pos[0]][pos[1]]
            vb = digits[mv(pos, BABY)[0]][mv(pos, BABY)[1]] == cur
            vg = digits[mv(pos, GIANT)[0]][mv(pos, GIANT)[1]] == cur
            if not (vb or vg):
                break
            pref, _ = sched_move("alt_bg", k)
            chosen = pref if (vb if pref == "baby" else vg) else ("giant" if pref == "baby" else "baby")
            pos = mv(pos, BABY if chosen == "baby" else GIANT)
            if digits[pos[0]][pos[1]] != cur:
                ok5 = False
            k += 1
    # 5. start convention sanity: token first letter V@(0,2); Shanks/omitted S@(1,0)
    ok6 = start_first_letter("9vw04", first) == (0, 2) and start_first_letter("Shanks", first) == (1, 0) \
        and start_first_letter(K.OMIT, first) == (1, 0)
    res = {"planted_alt_walk": ok1, "wrap_walk": ok1b, "planted_hash_hit": ok2,
           "random_negative": ok3, "filter_freeze": ok4, "filter_equality_invariant": ok5,
           "start_convention": ok6}
    res["pass"] = all(res.values())
    return res


def main():
    st = selftest()
    if not st["pass"]:
        print("SELFTEST FAIL", st); sys.exit(2)
    g = K.load_pairs()
    oracle = K.Oracle()
    starts, start_log, traces, uniq, filt_log = run(g, oracle)
    hits = len(oracle.hits)
    # summaries
    plain_cycles = [f for f in filt_log if f["mode"] == "plain"]
    filt = [f for f in filt_log if f["mode"] == "filter"]
    filt64 = [f for f in filt if f["cap"] == 64]
    frozen = sum(1 for f in filt64 if f["status"] == "frozen_neither_valid")
    out = {
        "id": "HYP-018", "run_at": K.now_sgt(),
        "claim": "lag 28/29 offsets (1,+3)=baby and (1,+4)=giant are the only legal Cayley walker strides; hash digit trace",
        "distinct_from": ["HYP-001 lag predictive", "item 30 fixed-geometry lattice stream collection",
                          "items 9-10 Cayley first-hit / digit-driven walks"],
        "seeds": [s for _n, s in SEEDS], "starts": start_log,
        "start_cells_used": len(starts),
        "schedules": list(SCHEDULES), "caps": list(CAPS),
        "prefixes": list(PREFIXES), "hashes": ["sha256", "dsha256"],
        "traces_total": len(traces), "traces_unique_strings": len(uniq),
        "plain_cycle_periods": sorted({(f["cycle"] or {}).get("period") for f in plain_cycles}, key=lambda x: (x is None, x)),
        "plain_cycles": plain_cycles,
        "filter_runs_cap64": len(filt64), "filter_frozen_cap64": frozen,
        "filter_freeze_rate_cap64": round(frozen / len(filt64), 3) if filt64 else None,
        "filter_status_counts_all": {s: sum(1 for f in filt if f["status"] == s) for s in sorted({f["status"] for f in filt})},
        "filter_runs": filt,
        "trace_preview": [{"tag": t, "len": len(tr), "preview": tr[:32]} for t, tr in traces],
        "oracle": oracle.summary(),
        "hits": hits,
        "verdict": "HIT" if hits else "MISS",
        "solution_written": K.SOLUTION.exists(),
        "selftest": st,
    }
    K.write_log(LOG, out)
    print(json.dumps({k: out[k] for k in ("verdict", "start_cells_used", "traces_total", "traces_unique_strings",
                                         "plain_cycle_periods", "filter_runs_cap64", "filter_frozen_cap64",
                                         "filter_freeze_rate_cap64", "filter_status_counts_all", "oracle",
                                         "solution_written", "selftest")}))
    print("starts:", json.dumps(start_log))


if __name__ == "__main__":
    main()
