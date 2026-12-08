#!/usr/bin/env python3
"""Caesar/ORDER-rotate letter streams + expanded short-string hashes."""
from __future__ import annotations
import hashlib, hmac, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import BASE58, b58check_decode, check_candidate, priv_to_addrs, SOLUTION_PATH

ROOT = Path("/workspace/gemfinder")
GRID = (ROOT / "clues/grid_chars.txt").read_text().splitlines()
META = json.loads((ROOT / "clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]
GREY = META["grey_sequence"]
POST = (ROOT / "clues/post_2024-12-21.txt").read_text().strip()

stats = {"wif_try": 0, "csum": 0, "hash": 0, "hits": 0}

def save_hex(priv, label):
    d = priv_to_addrs(priv)
    if d["match_addr"] or d["match_pub"]:
        with open(SOLUTION_PATH, "w") as f:
            f.write(priv.hex() + f"\nkind=hex\nlabel={label}\naddr={d['p2wpkh_c']}\n")
        import os; os.chmod(SOLUTION_PATH, 0o600)
        stats["hits"] += 1
        print("HIT", label)
        return True
    return False

def wif_scan(label, seq):
    if len(seq) < 51: return False
    for sc, ln in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch != sc: continue
            cand = seq[i:i+ln]
            if len(cand) < ln or any(c not in BASE58 for c in cand): continue
            stats["wif_try"] += 1
            try: b58check_decode(cand)
            except Exception: continue
            stats["csum"] += 1
            if check_candidate(cand)["ok"]:
                with open(SOLUTION_PATH, "a") as f: f.write(f"label={label}\n")
                stats["hits"] += 1
                print("HIT WIF", label)
                return True
    return False

def hashes(label, s):
    data = s.encode() if isinstance(s, str) else s
    stats["hash"] += 1
    items = [
        hashlib.sha256(data).digest(),
        hashlib.sha256(hashlib.sha256(data).digest()).digest(),
        hashlib.sha512(data).digest()[:32],
        hashlib.sha3_256(data).digest(),
        hashlib.blake2b(data, digest_size=32).digest(),
        hmac.new(b"9vw04", data, hashlib.sha256).digest(),
        hmac.new("🌈".encode(), data, hashlib.sha256).digest(),
        hashlib.pbkdf2_hmac("sha256", data, b"9vw04", 2048, 32),
        hashlib.pbkdf2_hmac("sha256", data, GREY.encode(), 2048, 32),
        hashlib.pbkdf2_hmac("sha256", data, b"rainbow", 10000, 32),
    ]
    for i, p in enumerate(items):
        if save_hex(p, f"{label}/{i}"):
            return True
    return False

def stream(cols):
    return "".join(GRID[r][c] for r in range(21) for c in range(50) if COLOURS[r][c] in cols)

def caesar_alpha(s, shift):
    out = []
    for c in s:
        if "A" <= c <= "Z":
            out.append(chr((ord(c) - 65 + shift) % 26 + 65))
        elif "a" <= c <= "z":
            out.append(chr((ord(c) - 97 + shift) % 26 + 97))
        else:
            out.append(c)
    return "".join(out)

def order_rotate_letters(s, shift):
    """Rotate A-Z letters through ORDER ring (not ASCII). Digits/others unchanged."""
    out = []
    for c in s:
        up = c.upper()
        if up in ORDER:
            idx = (ORDER.index(up) + shift) % 26
            ch = ORDER[idx]
            out.append(ch if c.isupper() else ch.lower())
        else:
            out.append(c)
    return "".join(out)

def main():
    t0 = time.time()
    nr = stream({"white", "grey"})
    rb = stream({"pink", "purple", "blue"})
    wh = stream({"white"})
    keep = []
    for r in range(21):
        for i in range(25):
            a, ca = GRID[r][2*i], COLOURS[r][2*i]
            b = GRID[r][2*i+1]
            if ca == "white":
                keep.append(a)
            elif ca == "grey":
                keep.append("o" if a == "0" else a)
                keep.append(b)
    keep_s = "".join(keep)
    bases = {
        "nr0o": nr.replace("0", "o"),
        "keep": keep_s,
        "wh": wh,
        "flat0o": "".join(GRID).replace("0", "o"),
        "rb0o": rb.replace("0", "o"),
    }

    print("=== Caesar / ORDER-rotate + WIF scan ===")
    for bname, base in bases.items():
        for shift in range(26):
            for name, trans in (
                (f"caesar{shift}", caesar_alpha(base, shift)),
                (f"ordrot{shift}", order_rotate_letters(base, shift)),
            ):
                seq = "".join(c for c in trans if c in BASE58)
                if wif_scan(f"{bname}/{name}", seq):
                    break
                if wif_scan(f"{bname}/{name}_rev", seq[::-1]):
                    break
            else:
                continue
            break
        else:
            continue
        break

    print(f"after rotate: wif_try={stats['wif_try']} csum={stats['csum']} hits={stats['hits']}")

    # Nested skip after ORDER rotate on keep (shifts that produce many K/L)
    print("=== rotate+skip on keep ===")
    for shift in range(26):
        seq = "".join(c for c in order_rotate_letters(keep_s, shift) if c in BASE58)
        for n in (2, 3, 4, 5, 7, 8, 9, 10, 13):
            for off in range(min(3, n)):
                wif_scan(f"keep/ord{shift}/sk{n}_{off}", seq[off::n])

    print(f"wif_try={stats['wif_try']} csum={stats['csum']}")

    print("=== more hashes ===")
    extras = {
        "grey": GREY,
        "grey_rev": GREY[::-1],
        "grey_pairs": " ".join(GREY[i:i+2] for i in range(0, 40, 2)),
        "blue": stream({"blue"}),
        "purple": stream({"purple"}),
        "keep": keep_s,
        "order": ORDER,
        "order_rev": ORDER[::-1],
        "post": POST,
        "post_compact": "".join(c for c in POST if c.isalnum()),
        "msg": "Everything for the private key can be found within this message",
        "9vw04": "9vw04",
        "9vwo4": "9vwo4",
        "9VW04": "9VW04",
        "funds": "showing proof of funds",
        "rainbows": "I don't really like rainbows",
        "mirror": "sometimes you just need to look in the mirror",
        "Brian": "just your Brian",
        "shanks": "baby step giant step",
        "addr": "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
        # grey as ascii bytes interpreted
        "grey_as_bytes_hex": bytes(int(GREY[i:i+2]) for i in range(0, 40, 2)).hex(),
    }
    # skip keep
    for n in range(2, 15):
        extras[f"keep_sk{n}"] = keep_s[::n]
        extras[f"nr_sk{n}"] = nr[::n]

    for k, v in list(extras.items()):
        hashes(k, v)
        if isinstance(v, str) and "0" in v:
            hashes(k + "_0o", v.replace("0", "o"))

    # hash grey pair ints as raw 20 bytes padded
    raw20 = bytes(int(GREY[i:i+2]) for i in range(0, 40, 2))
    hashes("grey_raw20_pad", raw20.ljust(32, b"\x00"))
    hashes("grey_raw20_sha", hashlib.sha256(raw20).digest())  # via hashes() wrapper needs str/bytes - ok

    summary = {
        "elapsed": round(time.time() - t0, 1),
        **stats,
        "solution": Path(SOLUTION_PATH).exists(),
    }
    print("SUMMARY", summary)
    (ROOT / "clues/pass_caesar_hash_summary.json").write_text(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
