#!/usr/bin/env python3
"""HYP-016: '0' as a SKIP instruction (not glyph content, not wildcard fill)."""
from __future__ import annotations
import json, sys
sys.path.insert(0, "/workspace/gemfinder/tools")
import hyp1517_common as K
C = K.C
LOG = K.ROOT / "clues/pass_hyp016_zero_skip.json"

VARIANTS = {
    "V1_skip_digit0": lambda l, d: d == "0",
    "V2_skip_letterO": lambda l, d: l == "O",
    "V3_skip_digit0_or_O": lambda l, d: d == "0" or l == "O",
    "V4_skip_digit0_and_notO": lambda l, d: d == "0" and l != "O",
}


def streams_for(g, name, skip):
    out = {}
    R, Cc = len(g), len(g[0])
    for order in ("row", "col"):
        if order == "row":
            seq = [g[r][c] for r in range(R) for c in range(Cc)]
        else:
            seq = [g[r][c] for c in range(Cc) for r in range(R)]
        kept = [(l, d) for (l, d) in seq if not skip(l, d)]
        L = "".join(l for l, _ in kept); D = "".join(d for _, d in kept)
        I = "".join(l + d for l, d in kept)
        for kind, s in (("letters", L), ("digits", D), ("interleaved", I)):
            out[f"{name}|{order}|{kind}"] = s
            out[f"{name}|{order}|{kind}|rev"] = s[::-1]
    return out


def sweep(oracle, streams):
    for tag, s in streams.items():
        if not s: continue
        oracle.wif_windows_of(s, tag)
        oracle.hash_scalars(s, tag)
        # whole-stream digit-string as decimal scalar
        if s.isdigit():
            oracle.scalar(int(s), tag + "|decint")


def selftest():
    import secrets
    key = bytes.fromhex("11" * 32)
    wif = C.priv_to_wif_c(key)
    o = K.Oracle(write_solution=False, priv_fn=lambda k: k == key,
                 wif_fn=lambda w: w == wif)
    noise = "ZZ" + "2" * 7
    o.wif_windows_of(noise + wif + noise, "plant")
    ok1 = len(o.hits) == 1
    o2 = K.Oracle(write_solution=False, priv_fn=lambda k: k == C.sha256(b"abc"))
    o2.hash_scalars("abc", "plant", prefixes=False)
    ok2 = len(o2.hits) == 1
    o3 = K.Oracle(write_solution=False, priv_fn=lambda k: False, wif_fn=lambda w: False)
    o3.wif_windows_of("5" + "2" * 60, "neg"); ok3 = len(o3.hits) == 0 and o3.wif_windows > 0
    # skip logic: build tiny grid and check
    g = [[("A", "0"), ("O", "5")], [("B", "7"), ("O", "0")]]
    s3 = streams_for(g, "t", VARIANTS["V3_skip_digit0_or_O"])["t|row|digits"]
    s1 = streams_for(g, "t", VARIANTS["V1_skip_digit0"])["t|row|digits"]
    ok4 = s3 == "7" and s1 == "57"
    ok5 = streams_for(g, "t", VARIANTS["V4_skip_digit0_and_notO"])["t|row|letters"] == "OBO"
    return {"wif_window_plant": ok1, "hash_scalar_plant": ok2, "negative": ok3,
            "skip_logic_V3_V1": ok4, "skip_logic_V4": ok5, "pass": all([ok1, ok2, ok3, ok4, ok5])}


def main():
    st = selftest()
    if not st["pass"]:
        print("SELFTEST FAIL", st); sys.exit(2)
    g = K.load_pairs()
    o = K.Oracle()
    info = {}
    all_streams = {}
    for name, skip in VARIANTS.items():
        n_skipped = sum(1 for r in range(21) for c in range(25) if skip(*g[r][c]))
        st_ = streams_for(g, name, skip)
        info[name] = {"pairs_skipped": n_skipped, "pairs_kept": 525 - n_skipped,
                      "streams": len(st_)}
        all_streams.update(st_)
    sweep(o, all_streams)
    out = {"hyp": "HYP-016", "title": "Zero as skip instruction", "run_at": K.now_sgt(), "offline": True,
           "selftest": st, "variants": info, "streams_total": len(all_streams),
           "ec": o.summary(), "verdict": "HIT" if o.hits else "MISS",
           "kill": "0 checksum-valid WIF and 0 EC hits across variants",
           "distinct_from": "Z1-Z4 in pass_mask_public (0 as glyph content / wildcard fill)"}
    K.write_log(LOG, out)
    print(json.dumps({k: out[k] for k in ("verdict", "variants", "streams_total", "ec", "selftest")}))

if __name__ == "__main__":
    main()
