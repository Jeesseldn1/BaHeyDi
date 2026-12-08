#!/usr/bin/env python3
"""Colour-filter × dimension-derived skip / baby-giant walks for Gem Finder."""
from __future__ import annotations
import hashlib, json, os, sys, time
from pathlib import Path
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
CAP_WINDOWS = 500_000
CAP_HASH = 100_000
stats = {"windows": 0, "cksum_try": 0, "cksum_valid": 0, "ec": 0, "hash": 0, "hits": 0}
HIT = None
streams_meta = []
SOLUTION = ROOT / "SOLUTION.txt"

def write_sol(kind, material, tag):
    with open(SOLUTION, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\n")
        f.write(f"tag={tag}\n")
        f.write(f"addr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    stats["hits"] = 1

def ecp(priv32, tag) -> bool:
    if len(priv32) != 32:
        return False
    v = int.from_bytes(priv32, "big")
    if not (1 <= v < N):
        return False
    stats["ec"] += 1
    if C.priv_matches(priv32):
        write_sol("hex", priv32.hex(), tag)
        return True
    return False

def chk_wif(w, tag) -> bool:
    if not w or len(w) not in (51, 52) or w[0] not in "5KL":
        return False
    if not all(ch in C.B58SET for ch in w):
        return False
    stats["cksum_try"] += 1
    stats["windows"] += 1
    pl = C.b58check_valid(w)
    if pl is None:
        return False
    stats["cksum_valid"] += 1
    if pl[0] != 0x80:
        return False
    if len(pl) == 34 and pl[-1] == 0x01:
        priv = pl[1:-1]
    elif len(pl) == 33:
        priv = pl[1:]
    else:
        return False
    stats["ec"] += 1
    if C.priv_matches(priv):
        write_sol("wif", w, tag)
        return True
    return False

def b58map(ch):
    if ch == "0":
        return "o"
    if ch == "I":
        return "i"
    if ch.isdigit():
        return ch
    if ch.isalpha():
        # keep uppercase; O already 0
        if ch == "O":
            return "o"
        return ch
    return None

def map_stream(chars):
    return "".join(x for x in (b58map(c) for c in chars) if x)

def hash_privs(s, tag) -> bool:
    b = s.encode("utf-8")
    digs = [
        ("sha", hashlib.sha256(b).digest()),
        ("dsha", C.dsha(b)),
        ("512a", hashlib.sha512(b).digest()[:32]),
        ("512b", hashlib.sha512(b).digest()[32:]),
    ]
    for hname, d in digs:
        stats["hash"] += 1
        if ecp(d, tag + ":" + hname):
            return True
        if stats["hash"] >= CAP_HASH:
            return False
    # digit decimal windows if enough digits
    ds = "".join(ch for ch in s if ch.isdigit())
    if len(ds) >= 64:
        for st in range(0, min(len(ds) - 63, 40)):  # cap per stream
            nib = ds[st : st + 64]
            try:
                priv = bytes(((int(nib[i]) << 4) | int(nib[i + 1])) for i in range(0, 64, 2))
            except Exception:
                continue
            stats["hash"] += 1
            if ecp(priv, tag + f":nib{st}"):
                return True
        if len(ds) >= 76:
            for wl in (76, 77, 78):
                for st in range(0, min(len(ds) - wl + 1, 20)):
                    v = int(ds[st : st + wl])
                    if 0 < v < N:
                        stats["hash"] += 1
                        if ecp(v.to_bytes(32, "big"), tag + f":dec{wl}.{st}"):
                            return True
    return False

def slide_wif(s, tag) -> bool:
    # 51/52 windows + reverse windows
    for direction, ss in (("fwd", s), ("rev", s[::-1])):
        for wl in (52, 51):
            if len(ss) < wl:
                continue
            # limit starts if stream very long
            max_st = len(ss) - wl + 1
            step = 1
            if max_st > 2000:
                step = max(1, max_st // 1500)
            for st in range(0, max_st, step):
                if stats["windows"] >= CAP_WINDOWS:
                    return False
                if chk_wif(ss[st : st + wl], f"{tag}:{direction}:s{st}"):
                    return True
    return False

def skip_extract(s, n, off):
    return s[off::n]

def baby_giant(s, b, g, start, mode="alt"):
    """Walk indices; emit chars. mode alt = baby,giant,baby...; giant_first = g then b."""
    out = []
    i = start
    use_baby = mode != "giant_first"
    steps = 0
    L = len(s)
    while 0 <= i < L and len(out) < 60 and steps < L * 2:
        out.append(s[i])
        if mode == "alt":
            i += b if use_baby else g
            use_baby = not use_baby
        else:
            i += g if (steps % 2 == 0) else b
        steps += 1
    return "".join(out)

def build_streams(rows, colours):
    R, Wc = 21, 50
    cells = [(rows[r][c], colours[r][c], r, c) for r in range(R) for c in range(Wc)]

    def filt(keep_fn, order="row"):
        if order == "row":
            seq = cells
        elif order == "col":
            seq = [cells[r * Wc + c] for c in range(Wc) for r in range(R)]
        elif order == "pair":
            # letter then digit of each pair, row-major, filtered as units if either kept? 
            # pair-major: emit letter+digit if keep applies to letter cell colour family of pair
            out = []
            for r in range(R):
                for k in range(25):
                    Lch, Lc = rows[r][2 * k], colours[r][2 * k]
                    Dch, Dc = rows[r][2 * k + 1], colours[r][2 * k + 1]
                    # keep pair if letter colour matches keep on letter, or digit colour
                    if keep_fn(Lch, Lc, True) or keep_fn(Dch, Dc, False):
                        if keep_fn(Lch, Lc, True):
                            out.append(Lch)
                        if keep_fn(Dch, Dc, False):
                            out.append(Dch)
            return "".join(out)
        else:
            seq = cells
        if order != "pair":
            return "".join(ch for ch, col, r, c in seq if keep_fn(ch, col, c % 2 == 0))

    def keep_colours(*cols):
        s = set(cols)
        return lambda ch, col, isL: col in s

    def keep_not_pink(ch, col, isL):
        return col != "pink"

    def keep_all(ch, col, isL):
        return True

    specs = [
        ("nonrainbow_gw", keep_colours("grey", "white")),
        ("pink", keep_colours("pink")),
        ("blue", keep_colours("blue")),
        ("purple", keep_colours("purple")),
        ("grey", keep_colours("grey")),
        ("white", keep_colours("white")),
        ("drop_pink", keep_not_pink),
        ("full", keep_all),
    ]
    streams = {}
    for name, fn in specs:
        for order in ("row", "col", "pair"):
            raw = filt(fn, order)
            if not raw:
                continue
            mapped = map_stream(raw)
            streams[f"{name}:{order}:raw"] = raw
            streams[f"{name}:{order}:b58"] = mapped
    return streams

def main():
    t0 = time.time()
    rows, colours, meta = C.load_grid()
    streams = build_streams(rows, colours)
    streams_meta.append({"n_streams": len(streams), "names": sorted(streams.keys())})

    # closed stride set
    strides = sorted(set(
        [1, 2, 3, 4, 5, 7, 9, 10, 21, 22, 23, 25, 26, 50, 52, 51]
        + [d for d in range(1, 53) if 1050 % d == 0]
    ))
    # short products of two from core dims
    core = [1, 2, 3, 4, 5, 7, 9, 21, 25, 26]
    for a in core:
        for b in core:
            if a * b <= 52:
                strides.append(a * b)
    strides = sorted(set(strides))
    babies = [1, 2, 3, 4, 5]
    giants = [9, 21, 22, 23, 25, 26]

    print(f"streams={len(streams)} strides={strides}", flush=True)

    stop = False
    families_hit_budget = []

    # Prefer author-dimension: process nonrainbow/drop_pink/grey first
    priority = []
    rest = []
    for name, s in streams.items():
        if name.startswith(("nonrainbow", "drop_pink", "grey", "full")):
            priority.append((name, s))
        else:
            rest.append((name, s))
    ordered_streams = priority + rest

    for name, raw in ordered_streams:
        if stop:
            break
        # work on b58-mapped when available for WIF; also raw for hash
        variants = [(name, raw)]
        if ":raw" in name:
            # skip duplicate if we also have b58 — still hash raw
            pass

        for vname, s in variants:
            if len(s) < 32:
                continue
            # hash whole stream + reverse once
            if stats["hash"] < CAP_HASH:
                if hash_privs(s, vname):
                    stop = True
                    break
                if hash_privs(s[::-1], vname + ":rev"):
                    stop = True
                    break

            # skip every-N
            for n in strides:
                if stop or stats["windows"] >= CAP_WINDOWS:
                    stop = True
                    break
                for off in range(min(n, 8)):  # cap offsets
                    sub = skip_extract(s, n, off)
                    if len(sub) < 51:
                        continue
                    # mirror then skip already via sub; also skip then mirror = reverse sub
                    for label, ss in ((f"skip{n}.o{off}", sub), (f"skip{n}.o{off}.mir", sub[::-1])):
                        if slide_wif(ss, f"{vname}:{label}"):
                            stop = True
                            break
                        if stats["windows"] >= CAP_WINDOWS:
                            stop = True
                            break
                    if stop:
                        break
                if stop:
                    break

            # baby/giant
            if stop:
                break
            for b in babies:
                for g in giants:
                    if stop or stats["windows"] >= CAP_WINDOWS:
                        stop = True
                        break
                    for start in range(min(max(b, g), 12)):
                        for mode in ("alt", "giant_first"):
                            walked = baby_giant(s, b, g, start, mode)
                            if len(walked) < 51:
                                continue
                            for label, ss in ((f"bg.b{b}.g{g}.s{start}.{mode}", walked),
                                              (f"bg.b{b}.g{g}.s{start}.{mode}.mir", walked[::-1])):
                                if slide_wif(ss, f"{vname}:{label}"):
                                    stop = True
                                    break
                                if stats["windows"] >= CAP_WINDOWS:
                                    stop = True
                                    break
                            if stop:
                                break
                        if stop:
                            break
                    if stop:
                        break
                if stop:
                    break
            if stop:
                break
        if stop:
            break

    # Also: mirror FIRST on prioritized streams then skip (explicit)
    if not stop and stats["windows"] < CAP_WINDOWS:
        for name, raw in priority:
            if ":b58" not in name and ":raw" not in name:
                continue
            s = raw[::-1]  # mirror first
            for n in [2, 3, 4, 5, 9, 21, 25, 26]:
                for off in range(min(n, 5)):
                    sub = skip_extract(s, n, off)
                    if len(sub) >= 51:
                        if slide_wif(sub, f"{name}:mir_then_skip{n}.o{off}"):
                            stop = True
                            break
                    if stats["windows"] >= CAP_WINDOWS:
                        stop = True
                        break
                if stop:
                    break
            if stop:
                break

    summary = {
        "streams_tried": len(streams),
        "stream_names": sorted(streams.keys()),
        "strides": strides,
        "baby_giant": {"babies": babies, "giants": giants},
        "window_count": stats["windows"],
        "cksum_try": stats["cksum_try"],
        "checksum_valid_count": stats["cksum_valid"],
        "EC_checks": stats["ec"],
        "hash_digests": stats["hash"],
        "hits": ("see SOLUTION.txt" if stats["hits"] else 0),
        "solution_written": SOLUTION.exists(),
        "elapsed_sec": round(time.time() - t0, 2),
        "capped": stats["windows"] >= CAP_WINDOWS or stats["hash"] >= CAP_HASH,
        "skipped": ["brainwallet re-run", "invented chalkboard numbers", "dense N=all offsets"],
        "top_families": [
            "nonrainbow grey+white row/col/pair",
            "drop_pink row/col/pair",
            "grey-only / full control",
            "skip N in dimension set {1..5,7,9,10,21..23,25,26,50..52}",
            "baby/giant b=1..5 g∈{9,21,22,23,25,26}",
            "mirror-then-skip and skip-then-mirror",
            "stream SHA256/dSHA/SHA512 → priv",
        ],
    }
    json.dump(summary, open(ROOT / "clues/pass_colour_dim_skip.json", "w"), indent=2)
    print(json.dumps(summary, indent=2))
    print("SOLUTION" if stats["hits"] else "NO MATCH")

if __name__ == "__main__":
    main()
