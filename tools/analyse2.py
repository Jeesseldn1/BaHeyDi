#!/usr/bin/env python3
"""Second-pass hypotheses: 0→o, casefold, index selection, hashes, Shanks-ish steps."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from check import check_candidate, BASE58, b58check_decode, TARGET, priv_to_addrs, hash160

GRID = Path("/workspace/gemfinder/clues/grid_chars.txt").read_text().splitlines()
META = json.loads(Path("/workspace/gemfinder/clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]
F = "".join(GRID)

def subst0(s, repl="o"):
    return s.replace("0", repl)

def wif_scan(label, seq, max_report=3):
    hits = []
    for start_char, length in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch != start_char:
                continue
            cand = seq[i : i + length]
            if len(cand) < length or any(c not in BASE58 for c in cand):
                continue
            try:
                b58check_decode(cand)
            except Exception:
                continue
            r = check_candidate(cand)
            hits.append((label, i, r["ok"], r["details"].get("p2wpkh_c")))
            if r["ok"]:
                return hits
    if hits:
        print(f"  {label}: {len(hits)} checksum-valid", hits[:max_report])
    return hits

def try_hex_as_key(label, hx):
    hx = "".join(c for c in hx.lower() if c in "0123456789abcdef")
    if len(hx) < 64:
        return
    for i in range(0, len(hx) - 63):
        chunk = hx[i : i + 64]
        r = check_candidate(chunk)
        if r["ok"]:
            print("HEX MATCH", label, i)
            return True
    return False

def sha256_candidates(label, s):
    """Hash string → priv key (raw / double)."""
    for name, data in (
        ("utf8", s.encode()),
        ("ascii_alnum", "".join(c for c in s if c.isalnum()).encode()),
    ):
        h = hashlib.sha256(data).digest()
        r = priv_to_addrs(h)
        if r["match_addr"] or r["match_pub"]:
            print("SHA MATCH", label, name)
            return True
        h2 = hashlib.sha256(h).digest()
        r = priv_to_addrs(h2)
        if r["match_addr"] or r["match_pub"]:
            print("SHA2 MATCH", label, name)
            return True
    return False

def main():
    print("=== 0→o / 0→O / drop0 then WIF scan ===")
    seqs = {
        "flat_0to_o": subst0(F, "o"),
        "flat_0to_O": subst0(F, "O"),  # O not in base58
        "flat_drop0": F.replace("0", ""),
        "flat_0to_o_b58": "".join(c for c in subst0(F, "o") if c in BASE58),
        "pink_0to_o": subst0("".join(
            GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] == "pink"
        ), "o"),
        "white_letters": "".join(
            GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] == "white"
        ),
        # lowercase vowels? map V->v W->w for token
        "flat_Vw_lower_0o": subst0(F.replace("V", "v").replace("W", "w"), "o"),
    }
    # also build: take grey digits as binary / indices
    grey = "".join(
        GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] == "grey"
    )
    print("grey sequence:", grey)

    all_hits = []
    for k, v in seqs.items():
        all_hits += wif_scan(k, v)

    print("\n=== skip cipher on flat with 0→o ===")
    base = subst0(F, "o")
    for n in list(range(2, 16)) + [17, 19, 21, 25, 26, 36, 50]:
        for off in range(min(n, 5)):
            s = base[off::n]
            if len(s) >= 51:
                hits = wif_scan(f"skip{n}_{off}_0o", s)
                all_hits += hits

    print("\n=== digits as indices into ORDER (mod 26) → letters ===")
    # each pink digit indexes ORDER
    letters = []
    for r, row in enumerate(GRID):
        for i in range(25):
            L = row[2 * i]
            d = row[2 * i + 1]
            if L == "0":
                L = "O"
            if d.isdigit():
                letters.append(ORDER[int(d) % 26])  # weak
                # better: ORDER index of L, step by digit?
    # baby step / giant step flavoured: from each letter, baby-step = +1 in ORDER, giant = +digit
    bsgs = []
    for r, row in enumerate(GRID):
        for i in range(25):
            L = row[2 * i]
            d = row[2 * i + 1]
            if L == "0":
                idx = ORDER.index("O")
            elif L.isalpha():
                idx = ORDER.index(L)
            else:
                continue
            if d.isdigit():
                giant = (idx + int(d)) % 26
                bsgs.append(ORDER[giant])
    bsgs_s = "".join(bsgs)
    print("bsgs letters len", len(bsgs_s), bsgs_s[:60])
    all_hits += wif_scan("bsgs", bsgs_s)
    all_hits += wif_scan("bsgs_0o", subst0(bsgs_s, "o"))

    # pair digit selects char from row / column
    print("\n=== SHA256 of notable strings ===")
    notables = {
        "flat": F,
        "flat_0o": subst0(F, "o"),
        "grey": grey,
        "blue": "".join(GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] == "blue"),
        "purple": "".join(GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] == "purple"),
        "order": ORDER,
        "post": "Today I wanted to do something special. I’ve been in Bitcoin for many years now. And I’ve loved it. I want to have you all the chance to win 0.02 bitcoin ≈ $2,000.00 best of luck to you all. Everything for the private key can be found within this message.",
        "9vw04": "9vw04",
        "token_addr": "9vw04bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
        "bsgs": bsgs_s,
    }
    for k, v in notables.items():
        sha256_candidates(k, v)
        # also hex interpret of grey/pink digits
    try_hex_as_key("grey_hex", grey)
    pink_digits = "".join(GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] == "pink")
    try_hex_as_key("pink_hex", pink_digits)
    try_hex_as_key("all_digits", "".join(c for c in F if c.isdigit()))

    # mirror: reverse each extract
    print("\n=== mirrored flat 0→o WIF ===")
    all_hits += wif_scan("flat_0o_rev", subst0(F, "o")[::-1])
    all_hits += wif_scan("rows_rev_0o", subst0("".join(r[::-1] for r in GRID), "o"))

    # columns: read only O-pair grey digits as numbers, use as skip
    grey_nums = [int(grey[i : i + 2]) for i in range(0, len(grey), 2)]
    print("grey pair values:", grey_nums)

    print("\nTotal checksum-valid WIFs seen:", len(all_hits))
    print("Any address match:", any(h[2] for h in all_hits))

if __name__ == "__main__":
    main()
