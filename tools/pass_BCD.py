#!/usr/bin/env python3
"""
Rounds B+C(+D): tabula recta / roles / mirror diagonals / pink coords / # hashes.
"""
from __future__ import annotations
import hashlib, hmac, json, itertools, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import BASE58, b58check_decode, check_candidate, priv_to_addrs, SOLUTION_PATH, TARGET

ROOT = Path("/workspace/gemfinder")
GRID = (ROOT / "clues/grid_chars.txt").read_text().splitlines()
META = json.loads((ROOT / "clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]  # 26
POST = (ROOT / "clues/post_2024-12-21.txt").read_text().strip()
GREY = META["grey_sequence"]
N_R, N_C = 21, 50
N_P = 25  # pairs per row

stats = {"wif_try": 0, "csum": 0, "hash": 0, "hits": 0, "streams": 0}

def save_hex(priv: bytes, label: str) -> bool:
    d = priv_to_addrs(priv)
    if d["match_addr"] or d["match_pub"]:
        with open(SOLUTION_PATH, "w") as f:
            f.write(priv.hex() + f"\nkind=hex\nlabel={label}\naddr={d['p2wpkh_c']}\n")
        import os; os.chmod(SOLUTION_PATH, 0o600)
        stats["hits"] += 1
        print("HIT HEX", label, flush=True)
        return True
    return False

def wif_scan(label: str, seq: str) -> bool:
    stats["streams"] += 1
    if len(seq) < 51:
        return False
    for sc, ln in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch != sc:
                continue
            cand = seq[i : i + ln]
            if len(cand) < ln or any(c not in BASE58 for c in cand):
                continue
            stats["wif_try"] += 1
            try:
                b58check_decode(cand)
            except Exception:
                continue
            stats["csum"] += 1
            if check_candidate(cand)["ok"]:
                with open(SOLUTION_PATH, "a") as f:
                    f.write(f"label={label}@{i}\n")
                stats["hits"] += 1
                print("HIT WIF", label, flush=True)
                return True
    return False

def try_seq(label: str, seq: str, do_rev=True, do_0o=True, do_b58=True) -> bool:
    variants = {"": seq}
    if do_0o:
        variants["0o"] = seq.replace("0", "o")
    if do_b58:
        for k, v in list(variants.items()):
            variants[k + "b58"] = "".join(c for c in v if c in BASE58)
    if do_rev:
        variants.update({k + "rev": v[::-1] for k, v in list(variants.items())})
    for k, v in variants.items():
        if wif_scan(f"{label}/{k}" if k else label, v):
            return True
    return False

def hash_hash(label: str, s: str) -> bool:
    if not s:
        return False
    stats["hash"] += 1
    data = s.encode()
    cands = [
        hashlib.sha256(data).digest(),
        hashlib.sha256(hashlib.sha256(data).digest()).digest(),
        hashlib.sha512(data).digest()[:32],
        hashlib.sha3_256(data).digest(),
        hashlib.blake2b(data, digest_size=32).digest(),
        hmac.new(b"9vw04", data, hashlib.sha256).digest(),
        hmac.new("🌈".encode(), data, hashlib.sha256).digest(),
        hmac.new(b"#", data, hashlib.sha256).digest(),
        hashlib.pbkdf2_hmac("sha256", data, b"9vw04", 2048, 32),
        hashlib.pbkdf2_hmac("sha256", data, b"#", 2048, 32),
    ]
    for i, p in enumerate(cands):
        if save_hex(p, f"{label}/#{i}"):
            return True
    if "0" in s:
        return hash_hash(label + "_0o", s.replace("0", "o"))
    return False

# ---------- matrices ----------
# Full char matrix
M = [list(row) for row in GRID]
# Letter of each pair (O stays as '0' glyph in grid; also as 'O'/'o' variants)
Lmat = []  # 21 x 25 letters
Dmat = []  # 21 x 25 digits
Cmat = []  # colour of pair (from letter cell)
for r in range(N_R):
    Ls, Ds, Cs = [], [], []
    for i in range(N_P):
        a, b = GRID[r][2 * i], GRID[r][2 * i + 1]
        ca = COLOURS[r][2 * i]
        Ls.append(a)
        Ds.append(b)
        Cs.append(ca)
    Lmat.append(Ls)
    Dmat.append(Ds)
    Cmat.append(Cs)

def collect_and_test(label: str, chars: list[str]) -> bool:
    s = "".join(chars)
    if try_seq(label, s):
        return True
    if hash_hash(label, s):
        return True
    # also first 51/52 base58-filtered as direct WIF candidates already in try_seq
    return False

def main():
    t0 = time.time()
    print("=== ROUND A notes written separately; starting B ===", flush=True)

    # --- B1: Tabula recta / Vigenère using ORDER ---
    # Encode plaintext with key, or decode ciphertext looking up rows
    keys = [
        "9vw04", "9vwo4", "9VW04", "GEMFINDER", "BITCOIN", "RAINBOW",
        "WIF", "SHANKS", "BRIAN", "BRAIN", "MIRROR",
        "".join(c for c in POST if c.isalpha()).upper()[:40],
        "EVERYTHINGFORPRIVATEKEY",
        "PROOFOFFUNDS",
        ORDER,
        ORDER[::-1],
    ]
    # plaintext candidates
    plains = [
        "9vw04", "9vwo4",
        "".join(Lmat[0]),  # row0 letters
        "".join(Lmat[r][0] for r in range(N_R)),  # col0 of letter matrix
        ORDER,
        ORDER[::-1],
        "PRIVATEKEY", "BITCOIN",
        GREY,
        "".join(Dmat[r][i] for r in range(N_R) for i in range(N_P) if Cmat[r][i] == "grey"),
    ]

    def vig_encrypt(plain: str, key: str, alphabet: str) -> str:
        out = []
        ki = 0
        for ch in plain:
            up = ch.upper()
            if up not in alphabet:
                out.append(ch)
                continue
            # skip non-alpha key chars
            while ki < 10000 and key[ki % len(key)].upper() not in alphabet:
                ki += 1
            kch = key[ki % len(key)].upper()
            ki += 1
            if kch not in alphabet:
                out.append(ch)
                continue
            pi, kj = alphabet.index(up), alphabet.index(kch)
            enc = alphabet[(pi + kj) % len(alphabet)]
            out.append(enc if ch.isupper() or not ch.isalpha() else enc.lower())
        return "".join(out)

    def vig_decrypt(cipher: str, key: str, alphabet: str) -> str:
        out = []
        ki = 0
        for ch in cipher:
            up = ch.upper()
            if up not in alphabet:
                out.append(ch)
                continue
            while ki < 10000 and key[ki % len(key)].upper() not in alphabet:
                ki += 1
            kch = key[ki % len(key)].upper()
            ki += 1
            if kch not in alphabet:
                out.append(ch)
                continue
            ci, kj = alphabet.index(up), alphabet.index(kch)
            dec = alphabet[(ci - kj) % len(alphabet)]
            out.append(dec if ch.isupper() else dec.lower())
        return "".join(out)

    # Also: use grid as table — key char selects row (by letter match), plaintext selects column
    def table_lookup_seq(key: str, plain: str) -> str:
        """For each (k,p): find row whose start letter matches k (or contains k), col = index of p in ORDER."""
        out = []
        for i, pch in enumerate(plain):
            kch = key[i % len(key)].upper()
            pu = pch.upper()
            # row: where first letter == kch, else ORDER index of kch as row
            if kch in ORDER:
                r = None
                for rr in range(N_R):
                    L0 = Lmat[rr][0]
                    if L0 == "0":
                        L0 = "O"
                    if L0 == kch:
                        r = rr
                        break
                if r is None:
                    r = ORDER.index(kch) % N_R
            else:
                r = (ord(kch) - 48) % N_R if kch.isdigit() else i % N_R
            if pu in ORDER:
                c = ORDER.index(pu) % N_P
            elif pu.isdigit():
                c = int(pu) % N_P
            else:
                continue
            ch = Lmat[r][c]
            out.append("o" if ch == "0" else ch)
            # also append digit?
            out.append(Dmat[r][c])
        return "".join(out)

    print("B1 Vigenère / table lookup", flush=True)
    for alphabet in (ORDER, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        for key in keys:
            if not key:
                continue
            for plain in plains:
                if not plain:
                    continue
                enc = vig_encrypt(plain, key, alphabet)
                dec = vig_decrypt(plain, key, alphabet)  # treat plain as cipher
                if try_seq(f"vigenc/{alphabet[:4]}/{key[:8]}/{plain[:8]}", enc, do_rev=True):
                    return
                if try_seq(f"vigdec/{alphabet[:4]}/{key[:8]}/{plain[:8]}", dec, do_rev=True):
                    return
                if hash_hash(f"vigenc#{key[:8]}", enc) or hash_hash(f"vigdec#{key[:8]}", dec):
                    return
            # table lookup key x long plain = flat letters
            flatL = "".join(Lmat[r][i] for r in range(N_R) for i in range(N_P))
            tl = table_lookup_seq(key, flatL[:52])
            if try_seq(f"tlookup/{key[:10]}", tl):
                return
            if hash_hash(f"tlookup#{key[:10]}", tl):
                return

    # --- B2: Mirror diagonals (SEAStudios formula) ---
    print("B2 mirror diagonals", flush=True)
    for W in (N_C, N_P, 26, 50, 25):
        for r0 in range(min(N_R, 8)):
            for c0 in range(min(W, 12)):
                # anti-diagonal: (r0+k, (c0-k) mod W)
                chars = []
                for k in range(max(N_R, W) * 2):
                    r = r0 + k
                    c = (c0 - k) % W
                    if r >= N_R:
                        break
                    if W == N_C:
                        chars.append(M[r][c])
                    elif W == N_P:
                        chars.append(Lmat[r][c])
                        # optional digit
                    else:
                        # map c into pair space
                        chars.append(Lmat[r][c % N_P])
                if collect_and_test(f"adiag/W{W}/r{r0}c{c0}", chars):
                    return
                # also with digits interleaved for pair width
                if W == N_P:
                    chars2 = []
                    for k in range(N_R):
                        r = r0 + k
                        if r >= N_R:
                            break
                        c = (c0 - k) % N_P
                        chars2.append(Lmat[r][c])
                        chars2.append(Dmat[r][c])
                    if collect_and_test(f"adiagLD/W{W}/r{r0}c{c0}", chars2):
                        return
                # main diagonal (r0+k, (c0+k) mod W)
                chars = []
                for k in range(max(N_R, W) * 2):
                    r = r0 + k
                    c = (c0 + k) % W
                    if r >= N_R:
                        break
                    if W == N_C:
                        chars.append(M[r][c])
                    else:
                        chars.append(Lmat[r][c % N_P])
                if collect_and_test(f"diag/W{W}/r{r0}c{c0}", chars):
                    return

    # All anti-diagonals concatenated (bingo-style mark diagonals)
    for W, mode in ((N_P, "L"), (N_C, "M")):
        all_adiag = []
        for sum_rc in range(0, N_R + W):
            for r in range(N_R):
                c = sum_rc - r
                if 0 <= c < W:
                    if mode == "L":
                        all_adiag.append(Lmat[r][c])
                    else:
                        all_adiag.append(M[r][c])
        if collect_and_test(f"all_adiag_{mode}", all_adiag):
            return

    # --- B3: Colour roles ---
    print("B3 colour roles", flush=True)
    # white=chars, grey=indices into white stream / ORDER, pink=offsets
    white_chars = []
    grey_digits = []
    pink_digits = []
    blue_chars = []
    purple_chars = []
    for r in range(N_R):
        for c in range(N_C):
            col = COLOURS[r][c]
            ch = M[r][c]
            if col == "white":
                white_chars.append(ch)
            elif col == "grey":
                grey_digits.append(ch)
            elif col == "pink":
                pink_digits.append(ch)
            elif col == "blue":
                blue_chars.append(ch)
            elif col == "purple":
                purple_chars.append(ch)

    # grey as indices into white
    picked = []
    for i, g in enumerate(grey_digits):
        if g.isdigit():
            idx = (int(g) + i) % len(white_chars)
            picked.append(white_chars[idx])
    if collect_and_test("role/grey_idx_white", picked):
        return

    # pink as offset from grey index into ORDER
    picked2 = []
    for i, (g, p) in enumerate(zip(grey_digits, pink_digits)):
        if g.isdigit() and p.isdigit():
            picked2.append(ORDER[(int(g) * 10 + int(p)) % 26])
            picked2.append(ORDER[(int(g) + int(p)) % 26])
    if collect_and_test("role/grey_pink_order", picked2):
        return

    # blue/lavender as markers: take next white char after each blue cell in row-major
    marked = []
    flat_cells = [(r, c, M[r][c], COLOURS[r][c]) for r in range(N_R) for c in range(N_C)]
    for i, (r, c, ch, col) in enumerate(flat_cells):
        if col in ("blue", "purple"):
            # take following white
            for j in range(i + 1, min(i + 6, len(flat_cells))):
                if flat_cells[j][3] == "white":
                    marked.append(flat_cells[j][2])
                    break
            marked.append(ch)
    if collect_and_test("role/marker_follow", marked):
        return

    # --- B4: Shanks as (row_stride, col_stride) into matrix ---
    print("B4 baby/giant matrix strides", flush=True)
    for rs in (1, 2, 3, 4, 5, 7, 8, 9, 13):
        for cs in (1, 2, 3, 4, 5, 7, 8, 9, 10, 13, 17, 25):
            for r0 in range(min(rs, 3)):
                for c0 in range(min(cs, 3)):
                    chars = []
                    # walk: baby steps in col, giant in row (and swap)
                    r, c = r0, c0
                    seen = set()
                    for _ in range(N_R * N_C):
                        if (r, c) in seen:
                            break
                        seen.add((r, c))
                        chars.append(M[r % N_R][c % N_C])
                        c = (c + cs) % N_C
                        if len(seen) % max(cs, 1) == 0:  # after cs baby steps, giant row
                            r = (r + rs) % N_R
                    if len(chars) >= 51:
                        if try_seq(f"stride/rs{rs}_cs{cs}_{r0}_{c0}", "".join(chars), do_rev=False):
                            return
                    # cleaner: nested loops classic BSGS table order
                    chars = []
                    for a in range(N_R):
                        for b in range(N_C):
                            rr = (r0 + a * rs) % N_R
                            cc = (c0 + b * cs) % N_C
                            chars.append(M[rr][cc])
                    # too long / permutes all — take unique path: only a=0.., b fixed pattern
                    # linear: index = r0 + k*rs for rows while cols = c0 + k*cs
                    chars = []
                    for k in range(max(N_R, N_C) * 3):
                        rr = (r0 + k * rs) % N_R
                        cc = (c0 + k * cs) % N_C
                        chars.append(M[rr][cc])
                        if len(chars) >= 120:
                            break
                    if try_seq(f"kgiant/rs{rs}_cs{cs}_{r0}_{c0}", "".join(chars)):
                        return
                    if hash_hash(f"kgiant#{rs}_{cs}", "".join(chars)):
                        return
                    # letter-matrix version
                    chars = []
                    for k in range(60):
                        rr = (r0 + k * rs) % N_R
                        cc = (c0 + k * cs) % N_P
                        chars.append(Lmat[rr][cc])
                        chars.append(Dmat[rr][cc])
                    if try_seq(f"kgiantLD/rs{rs}_cs{cs}_{r0}_{c0}", "".join(chars)):
                        return

    # --- C: Pink digits as coordinates ---
    print("=== ROUND C: pink digits as coords ===", flush=True)
    pink = pink_digits  # list of digit chars in row-major
    # C1: pairs (d0,d1) -> (row, col) into full grid or letter matrix
    for mod_r, mod_c, target in (
        (N_R, N_C, "M"),
        (N_R, N_P, "L"),
        (N_R, 26, "O"),
        (10, 10, "M"),
        (21, 50, "M"),
    ):
        chars = []
        for i in range(0, len(pink) - 1, 2):
            if not (pink[i].isdigit() and pink[i + 1].isdigit()):
                continue
            r = int(pink[i]) % mod_r if mod_r <= 10 else (int(pink[i]) * 10 + int(pink[i + 1])) % mod_r
            # better: use single digits as r,c for small mods; for large use running index
            if mod_r <= 10 and mod_c <= 10:
                r = int(pink[i]) % mod_r
                c = int(pink[i + 1]) % mod_c
            else:
                # interpret two digits as one number then split
                n = int(pink[i]) * 10 + int(pink[i + 1])
                r = n % mod_r
                c = (n // mod_r) % mod_c
            if target == "M":
                chars.append(M[r % N_R][c % N_C])
            elif target == "L":
                chars.append(Lmat[r % N_R][c % N_P])
                chars.append(Dmat[r % N_R][c % N_P])
            else:
                chars.append(ORDER[c % 26])
        if collect_and_test(f"pinkcoord/{target}_{mod_r}x{mod_c}", chars):
            return

    # C2: each pink digit indexes ORDER / column in its own row
    chars = []
    pi = 0
    for r in range(N_R):
        for i in range(N_P):
            if Cmat[r][i] == "white" or True:
                # pink digit of this pair
                d = Dmat[r][i]
                if COLOURS[r][2 * i + 1] == "pink" and d.isdigit():
                    # pick letter at column int(d) in this row (pair space)
                    chars.append(Lmat[r][int(d) % N_P])
                    # or ORDER
                    chars.append(ORDER[int(d) % 26])
                    # or cell at col 2*d
                    chars.append(M[r][(2 * int(d)) % N_C])
    if collect_and_test("pink_idx_rowcol", chars):
        return

    # C3: pink digit stream as base10 → base58? too lossy
    # Use pink digits to pick from white letter stream
    chars = []
    for i, d in enumerate(pink):
        if d.isdigit():
            chars.append(white_chars[(i * 10 + int(d)) % len(white_chars)])
    if collect_and_test("pink_pick_white", chars):
        return

    # C4: sliding window of pink digits as (r,c) with stride from grey
    gvals = [int(GREY[i : i + 2]) for i in range(0, 40, 2)]
    chars = []
    for gi, gv in enumerate(gvals):
        # use gv as start into pink, take 2 digits as coords
        if 2 * gi + 1 < len(pink):
            r = int(pink[2 * gi]) % N_R
            c = int(pink[2 * gi + 1]) % N_C
            chars.append(M[(r + gv) % N_R][(c + gv) % N_C])
            chars.append(Lmat[(r + gv) % N_R][(c + gv) % N_P])
    if collect_and_test("grey_shift_pinkcoord", chars):
        return

    # --- D: Bingo GIF / "overlooked small thing" / column of letters ---
    print("=== ROUND D: hint-driven extras ===", flush=True)
    # Hidden column = reverse ORDER (community)
    rev = ORDER[::-1]
    if try_seq("revORDER", rev) or hash_hash("revORDER", rev):
        return
    # First letter of each row (starts)
    starts = "".join(Lmat[r][0] if Lmat[r][0] != "0" else "O" for r in range(N_R))
    if collect_and_test("row_starts", list(starts)):
        return
    # Column under grey O each row — the digit after grey 0, and neighbors
    o_digits = []
    o_neighbors = []
    for r in range(N_R):
        for i in range(N_P):
            if Cmat[r][i] == "grey":
                o_digits.append(Dmat[r][i])
                # neighbors: pair i-1 and i+1 letters
                if i > 0:
                    o_neighbors.append(Lmat[r][i - 1])
                if i + 1 < N_P:
                    o_neighbors.append(Lmat[r][i + 1])
                # full 5-wide bingo line through O
                for j in range(max(0, i - 2), min(N_P, i + 3)):
                    o_neighbors.append(Lmat[r][j])
                    o_neighbors.append(Dmat[r][j])
    if collect_and_test("o_digits", o_digits):
        return
    if collect_and_test("o_neighbors", o_neighbors):
        return

    # "small thing overlooked" — maybe the ↓ emoji or ≈ or $2,000.00
    for s in ("⬇️", "↓", "≈", "$2,000.00", "0.02", "2000", "bc1q", "9vw04",
              "Address⬇️ showing proof of funds. 9vw04",
              POST, POST[::-1],
              "I’ve loved it", "Ive loved it", "best of luck",
              "showing proof of funds"):
        if hash_hash(f"postbit/{s[:20]}", s):
            return
        if try_seq(f"postbit/{s[:20]}", s):
            return

    # Bingo: mark cells where digit equals row or col index
    bingo = []
    for r in range(N_R):
        for i in range(N_P):
            d = Dmat[r][i]
            if d.isdigit() and (int(d) == r % 10 or int(d) == i % 10):
                bingo.append(Lmat[r][i])
                bingo.append(d)
    if collect_and_test("bingo_eq", bingo):
        return

    # Casefold experiment: map selected letters to lower using pink parity
    mixed = []
    for r in range(N_R):
        for i in range(N_P):
            L = Lmat[r][i]
            d = Dmat[r][i]
            if L == "0":
                mixed.append("o")  # face-value conflict experiment
            elif d.isdigit() and int(d) % 2 == 0:
                mixed.append(L.lower() if L.isalpha() else L)
            else:
                mixed.append(L)
            if Cmat[r][i] != "grey":
                mixed.append(d)
            else:
                mixed.append(d)
    if try_seq("case_by_pink_parity", "".join(mixed)):
        return

    # Mask positions: 36-char mask with 9vw04 at 6 and 26 — place into 52-char with K/L prefix
    # Don't full-brute (step 3 deferred-ish) but try: build template from grid extract of len 52
    # with forced 9vwo4 at those offsets
    print("D mask-shaped inject into checksum filter (narrow)", flush=True)
    # Take natural_0o_b58 windows of 52, replace positions 6:11 and 26:31 with 9vwo4 / 9vw04 variants
    flat_b58 = "".join(c for c in "".join(GRID).replace("0", "o") if c in BASE58)
    tokens = ["9vwo4", "9VW04", "9vw04", "9VWo4", "9vwO4"]
    # only tokens that are all base58
    tokens = [t for t in tokens if all(c in BASE58 for c in t)]
    for i in range(min(len(flat_b58) - 51, 200)):  # narrow: first 200 starts + K/L starts
        for sc, ln in (("K", 52), ("L", 52), ("5", 51)):
            if flat_b58[i] != sc:
                continue
            base = list(flat_b58[i : i + ln])
            if len(base) < ln:
                continue
            for tok in tokens:
                if ln == 51 and len(tok) != 5:
                    continue
                # place at offset 6 and 6+5+15=26 if fits (36-mask style)
                for o1, o2 in ((6, 26), (6, 25), (5, 25), (7, 27), (0, 20), (10, 30)):
                    if o2 + 5 <= ln:
                        cand = base[:]
                        cand[o1 : o1 + 5] = list(tok)
                        cand[o2 : o2 + 5] = list(tok)
                        s = "".join(cand)
                        stats["wif_try"] += 1
                        try:
                            b58check_decode(s)
                        except Exception:
                            continue
                        stats["csum"] += 1
                        if check_candidate(s)["ok"]:
                            with open(SOLUTION_PATH, "a") as f:
                                f.write(f"label=mask_inject/{tok}/{i}/{o1}/{o2}\n")
                            stats["hits"] += 1
                            print("HIT mask inject", flush=True)
                            return

    # Also: hash of diagonal assemblies already done via collect_and_test

    summary = {
        "elapsed_s": round(time.time() - t0, 1),
        **stats,
        "solution": Path(SOLUTION_PATH).exists(),
    }
    print("SUMMARY", summary, flush=True)
    (ROOT / "clues/pass_BCD_summary.json").write_text(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
