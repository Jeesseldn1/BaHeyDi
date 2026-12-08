#!/usr/bin/env python3
"""Wider follow-up: pair-wise reads, grey-as-index, more hashes/PBKDF2, post selectors."""
from __future__ import annotations
import hashlib, hmac, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import BASE58, TARGET, TARGET_PUB, b58check_decode, check_candidate, priv_to_addrs, SOLUTION_PATH

ROOT = Path("/workspace/gemfinder")
GRID = (ROOT / "clues/grid_chars.txt").read_text().splitlines()
META = json.loads((ROOT / "clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]
POST = (ROOT / "clues/post_2024-12-21.txt").read_text()
GREY_SEQ = META["grey_sequence"]
N_ROWS, N_COLS = 21, 50

stats = {"wif_checksum_ok": 0, "hash_n": 0, "hits": 0, "wif_tried": 0}

def hit_hex(priv: bytes, label: str):
    d = priv_to_addrs(priv)
    if d["match_addr"] or d["match_pub"]:
        with open(SOLUTION_PATH, "w") as f:
            f.write(priv.hex() + "\n")
            f.write(f"kind=hex\nlabel={label}\naddr={d['p2wpkh_c']}\npub={d['pub_c']}\n")
        import os; os.chmod(SOLUTION_PATH, 0o600)
        stats["hits"] += 1
        print("HIT", label, SOLUTION_PATH)
        return True
    return False

def wif_scan(label, seq):
    if len(seq) < 51:
        return False
    for start_char, length in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch != start_char:
                continue
            cand = seq[i:i+length]
            if len(cand) < length or any(c not in BASE58 for c in cand):
                continue
            stats["wif_tried"] += 1
            try:
                b58check_decode(cand)
            except Exception:
                continue
            stats["wif_checksum_ok"] += 1
            r = check_candidate(cand)
            if r["ok"]:
                with open(SOLUTION_PATH, "a") as f:
                    f.write(f"label={label}@{i}\n")
                stats["hits"] += 1
                print("HIT WIF", label, SOLUTION_PATH)
                return True
    return False

def hash_many(label, s):
    if not isinstance(s, (bytes, bytearray)):
        data = s.encode() if isinstance(s, str) else s
    else:
        data = bytes(s)
    if not data:
        return False
    stats["hash_n"] += 1
    variants = [
        hashlib.sha256(data).digest(),
        hashlib.sha256(hashlib.sha256(data).digest()).digest(),
        hashlib.sha512(data).digest()[:32],
        hashlib.sha512(data).digest()[32:],
        hashlib.sha3_256(data).digest(),
        hashlib.blake2b(data, digest_size=32).digest(),
        hmac.new(b"9vw04", data, hashlib.sha256).digest(),
        hmac.new(b"9vwo4", data, hashlib.sha256).digest(),
        hmac.new(b"rainbow", data, hashlib.sha256).digest(),
        hmac.new("🌈".encode(), data, hashlib.sha256).digest(),
        hmac.new(b"Gem Finder", data, hashlib.sha256).digest(),
        hmac.new(b"GemfinderOfX", data, hashlib.sha256).digest(),
        hmac.new(b"WIF", data, hashlib.sha256).digest(),
        hmac.new(b"Bitcoin", data, hashlib.sha256).digest(),
        hashlib.pbkdf2_hmac("sha256", data, b"9vw04", 1, 32),
        hashlib.pbkdf2_hmac("sha256", data, b"9vw04", 2048, 32),
        hashlib.pbkdf2_hmac("sha512", data, b"mnemonic", 2048, 64)[:32],
    ]
    # keyed by grey
    variants.append(hmac.new(GREY_SEQ.encode(), data, hashlib.sha256).digest())
    variants.append(hmac.new(ORDER.encode(), data, hashlib.sha256).digest())
    for i, priv in enumerate(variants):
        if hit_hex(priv, f"{label}/h{i}"):
            return True
    # 0o twin
    if isinstance(s, str) and "0" in s:
        return hash_many(label + "_0o", s.replace("0", "o"))
    return False

def stream(cols):
    return "".join(GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] in cols)

def skip(seq, n, off=0):
    return seq[off::n]

def baby_giant_linear(seq, G, B, s=0):
    """Emit seq[s + a*G + b] for b in 0..B-1, a = 0,1,..."""
    out = []
    a = 0
    while True:
        base = s + a * G
        if base >= len(seq):
            break
        for b in range(B):
            idx = base + b
            if idx < len(seq) and (G <= 0 or b < G):
                out.append(seq[idx])
        a += 1
    return "".join(out)

def main():
    t0 = time.time()
    nr = stream({"white", "grey"})
    rb = stream({"pink", "purple", "blue"})
    wh = stream({"white"})
    gr = stream({"grey"})
    blue = stream({"blue"})
    purple = stream({"purple"})
    pink = stream({"pink"})
    flat = "".join(GRID)

    # --- Pair-wise constructions ---
    # Each row has 25 pairs (letter_or_0, digit). Build strings by picking per colour rule.
    pair_letter = []  # letter with O→o
    pair_digit = []
    pair_letter_if_nonrain = []  # letter only when pair colour family non-rainbow (O or normal white)
    pair_digit_if_rainbow = []
    pair_nonrain_char = []  # if pair is O (grey): both; if white/pink pair: letter only; skip blue/purple pairs
    pair_keep_nonrain_both = []
    for r in range(N_ROWS):
        for i in range(25):
            c0, c1 = 2 * i, 2 * i + 1
            a, b = GRID[r][c0], GRID[r][c1]
            ca, cb = COLOURS[r][c0], COLOURS[r][c1]
            L = "o" if a == "0" and ca == "grey" else a
            pair_letter.append(L if L != "0" else "o")
            pair_digit.append(b)
            fam = ca  # pair family by first cell
            if fam in ("white", "grey"):
                pair_letter_if_nonrain.append(pair_letter[-1])
                pair_keep_nonrain_both.append(pair_letter[-1])
                pair_keep_nonrain_both.append(b if fam == "grey" else "")  # for white pairs digit is pink — skip digit?
                # alternate interpretation: white letter kept, pink digit dropped
                if fam == "grey":
                    pair_nonrain_char.append("o" if a == "0" else a)
                    pair_nonrain_char.append(b)
                else:
                    pair_nonrain_char.append(L)
            if fam in ("pink", "purple", "blue") or cb in ("pink", "purple", "blue"):
                # digit side rainbow
                pass
            if cb in ("pink", "purple", "blue"):
                pair_digit_if_rainbow.append(b)

    # Clean pair_keep: white letters + full grey pairs (0→o)
    keep = []
    for r in range(N_ROWS):
        for i in range(25):
            c0, c1 = 2 * i, 2 * i + 1
            a, b = GRID[r][c0], GRID[r][c1]
            ca = COLOURS[r][c0]
            if ca == "white":
                keep.append(a)
            elif ca == "grey":
                keep.append("o" if a == "0" else a)
                keep.append(b)  # grey digit may still be 0
            # drop blue/purple/pink cells
    keep_s = "".join(keep)
    keep_b58 = "".join(c for c in keep_s.replace("0", "o") if c in BASE58)

    # Letters only with O→o, then digits from grey pairs interleaved every N
    letters_o = "".join(pair_letter)
    digits = "".join(pair_digit)

    # Grey pair values as indices into ORDER / white letters of same row
    grey_vals = [int(GREY_SEQ[i:i+2]) for i in range(0, len(GREY_SEQ), 2)]
    indexed = []
    for r, gv in enumerate(grey_vals):
        # pick letter at pair index gv % 25 from row r, or ORDER[gv%26]
        indexed.append(ORDER[gv % 26])
        row_letters = [GRID[r][2*i] for i in range(25)]
        # replace 0 with o
        rl = ["o" if ch == "0" else ch for ch in row_letters]
        indexed.append(rl[gv % 25])
    indexed_s = "".join(indexed)

    # Vertical read down each grey column region
    # Find col of grey pair start per row (varies!)
    grey_cols = []
    for r in range(N_ROWS):
        for c in range(N_COLS):
            if COLOURS[r][c] == "grey":
                grey_cols.append((r, c, GRID[r][c]))
                break
    # Read characters along the "O spoke": for each row, chars at that row's O pair cols
    o_spoke = []
    for r in range(N_ROWS):
        for c in range(N_COLS):
            if COLOURS[r][c] == "grey":
                o_spoke.append(GRID[r][c])
    o_spoke_s = "".join(o_spoke)

    constructions = {
        "keep_nonrain_letters_grey": keep_s,
        "keep_b58": keep_b58,
        "letters_o": letters_o,
        "letters_o_b58": "".join(c for c in letters_o if c in BASE58),
        "digits": digits,
        "L_plus_D": "".join(x + y for x, y in zip(pair_letter, pair_digit)),
        "L_plus_D_0o_b58": "".join(
            c for c in "".join(x + y for x, y in zip(pair_letter, pair_digit)).replace("0", "o") if c in BASE58
        ),
        "indexed_grey": indexed_s,
        "o_spoke": o_spoke_s,
        "wh_plus_grey_digits": wh + "".join(c for c in gr if c.isdigit()),
        "wh_interleave_pink": "".join(
            x + y for x, y in zip([c for c in wh], [c for c in pink])
        )[: min(2 * len(wh), 2 * len(pink))],
        # zip white letters with pink digits (natural pairs without colour drop)
        "natural_0o_b58": "".join(c for c in flat.replace("0", "o") if c in BASE58),
        "nr_0o_dropI": "".join(c for c in nr.replace("0", "o") if c in BASE58),
        "rb_0o_b58": "".join(c for c in rb.replace("0", "o") if c in BASE58),
        # take every pair's letter if non-blue/purple else digit
        "antiMG": "".join(
            ("o" if GRID[r][2*i] == "0" else GRID[r][2*i])
            if COLOURS[r][2*i] not in ("blue", "purple")
            else GRID[r][2*i + 1]
            for r in range(N_ROWS) for i in range(25)
        ),
    }
    # mirror variants
    constructions.update({k + "_rev": v[::-1] for k, v in list(constructions.items())})

    print("=== constructions lens ===")
    for k, v in constructions.items():
        if not k.endswith("_rev"):
            print(f"  {k}: {len(v)} starts={sum(1 for c in v if c in '5KL')} preview={v[:48]!r}")

    hit = False
    for k, seq in constructions.items():
        if wif_scan(k, seq):
            hit = True
            break
        for n in list(range(2, 11)) + [13, 17, 21, 25, 26]:
            for off in range(min(n, 4)):
                if wif_scan(f"{k}/skip{n}_{off}", skip(seq, n, off)):
                    hit = True
                    break
            if hit:
                break
        if hit:
            break
        # baby/giant limited
        if k in ("keep_b58", "nr_0o_dropI", "natural_0o_b58", "L_plus_D_0o_b58", "letters_o_b58"):
            for G in (5, 6, 7, 8, 9, 10, 13, 17, 21, 25, 26):
                for B in (1, 2, 3, 4, 5):
                    if B >= G:
                        continue
                    for s in range(min(G, 4)):
                        bg = baby_giant_linear(seq, G, B, s)
                        if wif_scan(f"{k}/bg{G}_{B}_{s}", bg):
                            hit = True
                            break
                    if hit:
                        break
                if hit:
                    break
        if hit:
            break

    print(f"wif phase hit={hit} tried={stats['wif_tried']} checksum_ok={stats['wif_checksum_ok']}")

    # --- Hashes of new constructions + post-derived ---
    print("=== hash phase ===")
    words = POST.split()
    first_letters = "".join(w[0] for w in words if w and w[0].isalnum())
    # capital words only
    cap_words = [w for w in words if w[:1].isupper()]
    post_bits = {
        "first_letters": first_letters,
        "cap_words": " ".join(cap_words),
        "word_lens": "".join(str(len(w)) for w in words),
        "post_nofunds": POST.split("Address")[0].strip(),
        "everything_sentence": "Everything for the private key can be found within this message.",
        "special_line": "Address⬇️ showing proof of funds. 9vw04",
        "brian": "Brian",
        "brain": "brain",
        "shanks": "Daniel Shanks",
        "bsgs": "baby step giant step",
        "rainbow_word": "rainbows",
        "mirror": "mirror",
    }

    hash_targets = {
        "grey": GREY_SEQ,
        "grey_stream": gr,
        "blue": blue,
        "purple": purple,
        "keep": keep_s,
        "keep_b58": keep_b58,
        "letters_o": letters_o,
        "indexed": indexed_s,
        "o_spoke": o_spoke_s,
        "nr": nr,
        "nr0o": nr.replace("0", "o"),
        "wh": wh,
        "pink": pink,
        "order": ORDER,
        "flat": flat,
        "token": "9vw04",
        "token_o": "9vwo4",
        "mask": "******9vw04********************9vw04",
        **{f"c_{k}": v for k, v in constructions.items() if not k.endswith("_rev") and len(v) <= 1200},
        **post_bits,
    }
    # skip plaintexts
    for n in (2, 3, 4, 5, 7, 8, 9, 10, 13, 17, 26):
        hash_targets[f"nr_sk{n}"] = nr[::n]
        hash_targets[f"nr0o_sk{n}"] = nr.replace("0", "o")[::n]
        hash_targets[f"keep_sk{n}"] = keep_s[::n]

    # combos
    for a in ("grey", "blue", "purple", "keep_b58", "order", "wh"):
        if a not in hash_targets:
            continue
        hash_targets[f"{a}|9vw04"] = str(hash_targets[a]) + "9vw04"
        hash_targets[f"9vw04|{a}"] = "9vw04" + str(hash_targets[a])

    for label, s in hash_targets.items():
        if hash_many(label, s):
            hit = True
            break

    # post-select grid: first letter of each word → (ord%21, ord%50) chain
    sel = []
    pos = 0
    for w in words:
        ch = next((c for c in w if c.isalnum()), None)
        if not ch:
            continue
        pos = (pos + ord(ch.upper())) % 1050
        sel.append(GRID[pos // 50][pos % 50])
    sel_s = "".join(sel)
    print("post first-letter walk", sel_s)
    wif_scan("post_walk", sel_s)
    wif_scan("post_walk_0o_b58", "".join(c for c in sel_s.replace("0", "o") if c in BASE58))
    hash_many("post_walk", sel_s)

    # word-length skip on keep_b58
    for w in words[:20]:
        n = len([c for c in w if c.isalnum()]) or 1
        if n >= 2:
            wif_scan(f"keep/wlen{n}", skip(keep_b58, n, 0))

    summary = {
        "elapsed": round(time.time() - t0, 1),
        "wif_tried": stats["wif_tried"],
        "wif_checksum_ok": stats["wif_checksum_ok"],
        "hash_n": stats["hash_n"],
        "hits": stats["hits"],
        "solution": Path(SOLUTION_PATH).exists(),
    }
    (ROOT / "clues/pass_stride_hash2_summary.json").write_text(json.dumps(summary, indent=2))
    print("SUMMARY", summary)

if __name__ == "__main__":
    main()
