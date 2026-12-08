#!/usr/bin/env python3
"""Try natural readings of the Gem Finder grid against WIF / address filters."""
from __future__ import annotations
import hashlib, itertools, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from check import check_candidate, BASE58, b58check_decode, TARGET

GRID = Path("/workspace/gemfinder/clues/grid_chars.txt").read_text().splitlines()
META = json.loads(Path("/workspace/gemfinder/clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]

def flat():
    return "".join(GRID)

def by_colour(name):
    out = []
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            col = COLOURS[r][c]
            if name == "pinkwhite" and col in ("white", "pink"):
                out.append(ch)
            elif col == name:
                out.append(ch)
    return "".join(out)

def skip(seq, n, offset=0):
    return seq[offset::n]

def mirror_row(s):
    return s[::-1]

def wif_filter(s):
    """Keep only base58 chars."""
    return "".join(c for c in s if c in BASE58)

def try_wif_candidates(label, seq):
    """Pull plausible WIF windows from a sequence and verify."""
    hits = []
    # compressed WIF: 52 chars starting K/L; uncompressed 51 starting 5
    for start_char, length in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch != start_char:
                continue
            cand = seq[i : i + length]
            if len(cand) < length:
                continue
            if any(c not in BASE58 for c in cand):
                continue
            try:
                b58check_decode(cand)
            except Exception:
                continue
            r = check_candidate(cand)
            hits.append((label, i, cand[:4] + "…" + cand[-4:], r["ok"], r["details"].get("p2wpkh_c")))
            if r["ok"]:
                return hits
    return hits

def checksum_partial_brute():
    """If 9vw04-mask idea: author said ******9vw04********************9vw04 (36 chars mask).
    Real WIF 51/52. Not directly usable. Instead: search grid for '9vw04' variants.
    """
    f = flat()
    print("flat len", len(f))
    print("9vw04 in flat?", "9vw04" in f)
    print("9vw0 in flat?", "9vw0" in f.lower() if False else "9vw0" in f)
    # case: grid is uppercase letters only + digits. 'v','w' are lowercase in token.
    # So token as written cannot appear; uppercase 9VW04?
    print("9VW04 in flat?", "9VW04" in f)
    # positions of 9,V,W,0,4
    return

def main():
    f = flat()
    print("=== grid ===")
    print(f"rows={len(GRID)} cols={len(GRID[0])} flat={len(f)}")
    print("letter_order", ORDER)
    checksum_partial_brute()

    # Colour extracts
    extracts = {
        "flat": f,
        "flat_base58": wif_filter(f),
        "pinkwhite": by_colour("pinkwhite"),
        "pink": by_colour("pink"),
        "white": by_colour("white"),
        "blue": by_colour("blue"),
        "purple": by_colour("purple"),
        "grey": by_colour("grey"),
        "non_rainbow": by_colour("grey") + by_colour("white"),  # dislike rainbows → keep grey/white?
        "letters_only": "".join(c for c in f if c.isalpha()),
        "digits_only": "".join(c for c in f if c.isdigit()),
        "col_major": "".join(GRID[r][c] for c in range(50) for r in range(21)),
        "rows_reversed": "".join(mirror_row(r) for r in GRID),
        "each_row_rev": "".join(r[::-1] for r in GRID),
        "grid_rot180": "".join(r[::-1] for r in GRID[::-1]),
    }
    # skip ciphers on flat
    for n in range(2, 27):
        for off in range(n):
            extracts[f"skip_{n}_off{off}"] = skip(f, n, off)

    # "look in the mirror" on post text
    post = ("Today I wanted to do something special. I’ve been in Bitcoin for many years now. "
            "And I’ve loved it. I want to have you all the chance to win 0.02 bitcoin ≈ $2,000.00 "
            "best of luck to you all. Everything for the private key can be found within this message. "
            "Address⬇️ showing proof of funds. 9vw04")
    extracts["post_alnum"] = "".join(c for c in post if c.isalnum())
    extracts["post_alnum_rev"] = extracts["post_alnum"][::-1]

    print("\n=== extract lengths (selected) ===")
    for k, v in extracts.items():
        if k.startswith("skip_"):
            continue
        print(f"  {k}: len={len(v)} preview={v[:60]!r}")

    print("\n=== WIF window scan (checksum-valid only) ===")
    all_hits = []
    # Limit skip extracts to those with len>=51
    keys = [k for k, v in extracts.items() if len(v) >= 51]
    for k in keys:
        hits = try_wif_candidates(k, extracts[k])
        if hits:
            print(f"  {k}: {len(hits)} checksum-valid WIF(s)")
            for h in hits[:5]:
                print("   ", h)
            all_hits.extend(hits)
            if any(h[3] for h in hits):
                print("MATCH FOUND in", k)
                break
    else:
        print("  no address match among checksum-valid windows")

    # Also: take only non-rainbow colours (author dislikes rainbows)
    # Interpret rainbow as pink/purple/blue → keep white+grey
    nonrain = []
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            if COLOURS[r][c] in ("white", "grey"):
                nonrain.append(ch)
    nr = "".join(nonrain)
    print(f"\nnon-rainbow (white+grey) len={len(nr)}: {nr[:80]}...")
    hits = try_wif_candidates("nonrain_wg", nr)
    print("  checksum WIFs:", hits[:5], "count", len(hits))

    # rainbow only
    rain = []
    for r, row in enumerate(GRID):
        for c, ch in enumerate(row):
            if COLOURS[r][c] in ("pink", "purple", "blue"):
                rain.append(ch)
    rr = "".join(rain)
    print(f"rainbow (pink+purple+blue) len={len(rr)}: {rr[:80]}...")
    hits = try_wif_candidates("rainbow", rr)
    print("  checksum WIFs:", hits[:5], "count", len(hits))

    # Every Nth on non-rainbow / letters
    print("\n=== skip on non-rainbow white+grey ===")
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 17, 19, 25, 26):
        for off in range(min(n, 3)):
            s = skip(nr, n, off)
            if len(s) < 51:
                continue
            hits = try_wif_candidates(f"nr_skip{n}_{off}", s)
            if hits:
                print(f"  n={n} off={off}: {len(hits)} hits", hits[0])

    # Report 9vw04 mask idea with lowercase mapping V->v W->w
    print("\n=== casefold experiments for 9vw04 ===")
    # In WIF, v and w are valid base58. Grid has V,W uppercase.
    # Author: 'yes it appears as is in the WIF' but also 'not taking at face value'
    # and Base58 has no 0. So maybe 9vw04 with 0→o or 0→O or drop 0?
    for token in ("9vw04", "9vwo4", "9vwO4", "9VW04", "9vwo4"):
        print(f"  token {token}: base58_ok={all(c in BASE58 for c in token)}")

    print("\nDone. Address matches: ", sum(1 for h in all_hits if h[3]))

if __name__ == "__main__":
    main()
