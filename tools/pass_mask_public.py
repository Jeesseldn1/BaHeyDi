#!/usr/bin/env python3
"""Mask alignments + 5 zero-mappings + public/repo note dump."""
from __future__ import annotations
import hashlib, json, os, sys, itertools
from pathlib import Path
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
N = C.N_ORDER
SOLUTION = ROOT / "SOLUTION.txt"
stats = {"completions": 0, "cksum_valid": 0, "ec": 0, "hits": 0, "zero_tests": 0}
CAP = 20_000

def write_sol(kind, material, tag):
    with open(SOLUTION, "w") as f:
        f.write(material + "\n")
        f.write(f"kind={kind}\n")
        f.write(f"tag={tag}\n")
        f.write(f"addr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)
    stats["hits"] = 1

def ecp(priv32, tag) -> bool:
    if len(priv32) != 32: return False
    v = int.from_bytes(priv32, "big")
    if not (1 <= v < N): return False
    stats["ec"] += 1
    if C.priv_matches(priv32):
        write_sol("hex", priv32.hex(), tag)
        return True
    return False

def chk_wif(w, tag) -> bool:
    if not w or len(w) not in (51, 52) or w[0] not in "5KL": return False
    if not all(c in C.B58SET for c in w): return False
    stats["completions"] += 1
    pl = C.b58check_valid(w)
    if pl is None: return False
    stats["cksum_valid"] += 1
    if pl[0] != 0x80: return False
    priv = pl[1:-1] if len(pl) == 34 and pl[-1] == 0x01 else pl[1:]
    stats["ec"] += 1
    if C.priv_matches(priv):
        write_sol("wif", w, tag)
        return True
    return False

def hash_check(data: bytes, tag: str) -> bool:
    for hname, d in (
        ("sha", hashlib.sha256(data).digest()),
        ("dsha", C.dsha(data)),
        ("512a", hashlib.sha512(data).digest()[:32]),
        ("512b", hashlib.sha512(data).digest()[32:]),
    ):
        stats["zero_tests"] += 1
        if ecp(d, tag + ":" + hname):
            return True
    return False

def b58_filter(s: str) -> str:
    out = []
    for ch in s:
        if ch == "0" or ch == "O": out.append("o")
        elif ch == "I": out.append("i")
        elif ch in C.B58SET: out.append(ch)
        elif ch.isalpha():
            lc = ch.lower()
            if lc == "l": out.append("L")
            elif lc in C.B58SET: out.append(lc if ch.islower() else ch)
    return "".join(out)

def main():
    rows, colours, meta = C.load_grid()
    ORDER = meta["letter_order"]
    grey = meta["grey_sequence"]
    missing_letters = "SIGFEDCAPNQXLHKJMBORZ"
    post = (ROOT / "clues/post_2024-12-21.txt").read_text()
    flat = "".join(rows)
    flat0o = flat.replace("0", "o")
    fillers = {
        "ORDER": b58_filter(ORDER),
        "ORDER_rev": b58_filter(ORDER[::-1]),
        "grey": grey.replace("0", "o"),  # digits with 0->o for base58 fill
        "grey_raw": grey,  # may contain 0 — only for non-WIF paths
        "missing_letters": b58_filter(missing_letters),
        "missing_rev": b58_filter(missing_letters[::-1]),
        "post_b58": b58_filter(post),
        "flat0o": b58_filter(flat0o),
        "order_repeat": (b58_filter(ORDER) * 4),
        "grey_repeat": (grey.replace("0", "o") * 4),
    }
    # ensure long enough cyclic fillers
    for k, v in list(fillers.items()):
        if len(v) < 60 and v:
            fillers[k] = (v * ((60 // max(len(v), 1)) + 2))

    tokens = {
        "9vw04_as_o": "9vwo4",  # 0->o
        "9vw04_literal_impossible": "9vw04",  # keep for documentation; will fail base58
        "9Vwo4": "9Vwo4",
        "9vwO4": "9vwo4",
    }

    alignments = []
    # Author mask: ******9vw04********************9vw04 = 6 + 5 + 20 + 5 = 36
    # Alignments into 52-char WIF:
    # 1) left-pad: prefix of length pad, then 36-mask content expanded, suffix
    # Concrete: place two tokens at (t0, t0+gap) inside len 52
    for tok_name, tok in [("9vwo4", "9vwo4"), ("9Vwo4", "9Vwo4"), ("9vwO4", "9vwo4")]:
        # gap between starts: in mask starts at 6 and 31 → gap 25
        for t0 in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
            for gap in (20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 31):
                t1 = t0 + gap
                if t1 + 5 > 52: continue
                alignments.append({"tok": tok, "t0": t0, "t1": t1, "gap": gap, "wif_len": 52})
        # also 51-char uncompressed style
        for t0 in (0, 1, 5, 6):
            for gap in (20, 25):
                t1 = t0 + gap
                if t1 + 5 > 51: continue
                alignments.append({"tok": tok, "t0": t0, "t1": t1, "gap": gap, "wif_len": 51})

    # Deduplicate
    seen = set(); alns = []
    for a in alignments:
        key = (a["tok"], a["t0"], a["t1"], a["wif_len"])
        if key in seen: continue
        seen.add(key); alns.append(a)

    near = []
    stop = False
    for a in alns:
        if stop: break
        L = a["wif_len"]
        t0, t1, tok = a["t0"], a["t1"], a["tok"]
        # build template with fixed positions
        fixed = [None] * L
        for i, ch in enumerate(tok):
            fixed[t0 + i] = ch
            fixed[t1 + i] = ch
        # prefix constraint for WIF
        prefixes = ["K", "L"] if L == 52 else ["5"]
        for pref in prefixes:
            if fixed[0] is None:
                fixed0 = pref
            elif fixed[0] != pref:
                continue
            else:
                fixed0 = fixed[0]
            for fname, filler in fillers.items():
                if "raw" in fname and "0" in filler and fname != "grey_raw":
                    continue
                # skip fillers with illegal chars for WIF body
                fill = filler.replace("0", "o")
                if not fill: continue
                # fill unknown slots left-to-right from filler cyclic
                # also try filler offsets
                free_idx = [i for i in range(L) if fixed[i] is None and not (i == 0 and fixed0)]
                # position 0
                need = len([i for i in range(L) if (fixed[i] is None and i != 0) or (i == 0 and fixed[0] is None)])
                for foff in range(min(len(fill), 8)):
                    if stats["completions"] >= CAP:
                        stop = True
                        break
                    chars = list(fixed)
                    if chars[0] is None:
                        chars[0] = fixed0
                    fi = foff
                    ok = True
                    for i in range(1, L):
                        if chars[i] is None:
                            chars[i] = fill[fi % len(fill)]
                            fi += 1
                            if chars[i] not in C.B58SET:
                                ok = False
                                break
                    if not ok: continue
                    w = "".join(chars)
                    if w[0] not in "5KL": continue
                    tag = f"mask:{tok}:t{t0}-{t1}:p{pref}:f{fname}:o{foff}"
                    if chk_wif(w, tag):
                        stop = True
                        break
                    # track near: if somehow valid cksum
                if stop: break
            if stop: break
        if stop: break

    # Also: 36-char frame embedded: pad left with K/L + filler to 52
    # mask_body with 0->o
    for tok in ("9vwo4", "9Vwo4"):
        mask36 = "******" + "9vw04" + ("*" * 20) + "9vw04"  # as author showed
        # replace stars with filler, replace 0 with o in tokens
        body_template = list("******" + tok + ("*" * 20) + tok)  # 36
        assert len(body_template) == 36
        for pad_left in range(0, 17):  # 36+16=52
            pad_right = 52 - 36 - pad_left
            if pad_right < 0: continue
            for pref in ("K", "L"):
                for fname, filler in fillers.items():
                    fill = filler.replace("0", "o")
                    if not fill: continue
                    for foff in range(min(len(fill), 4)):
                        if stats["completions"] >= CAP: break
                        fi = foff
                        chars = []
                        # left pad
                        for i in range(pad_left):
                            if i == 0:
                                chars.append(pref)
                            else:
                                chars.append(fill[fi % len(fill)]); fi += 1
                        # body
                        for ch in body_template:
                            if ch == "*":
                                chars.append(fill[fi % len(fill)]); fi += 1
                            else:
                                chars.append(ch)
                        # right pad
                        for _ in range(pad_right):
                            chars.append(fill[fi % len(fill)]); fi += 1
                        w = "".join(chars)
                        if len(w) != 52: continue
                        chk_wif(w, f"embed36:pad{pad_left}:{fname}:o{foff}")

    # ========== 3) Five zero-mappings ==========
    zero_results = []

    # Z1: 0 only in intermediate decimal grey helix; SHA256 of grey with literal 0
    grey_lit = meta["grey_sequence"]  # contains literal ASCII 0
    z1 = hash_check(grey_lit.encode(), "Z1_grey_literal0")
    zero_results.append({"id": "Z1", "desc": "literal ASCII 0 in grey digit string → SHA/dSHA/SHA512", "hit": bool(z1)})

    # Z2: 0 indexes into ORDER / alphabet (0-based and 1-based)
    # use each digit of grey as index into ORDER
    idx_str = "".join(ORDER[int(d) % 26] for d in grey_lit)
    z2 = hash_check(idx_str.encode(), "Z2_grey_index_ORDER")
    # also as WIF windows
    mapped = b58_filter(idx_str)
    for st in range(0, max(1, len(mapped) - 51)):
        if chk_wif(mapped[st:st+52], "Z2_wif") or chk_wif(mapped[st:st+51], "Z2_wif51"):
            z2 = True; break
    zero_results.append({"id": "Z2", "desc": "0 as index into ORDER (grey digits→letters)", "hit": bool(z2) or stats["hits"]})

    # Z3: 0 means the 4-byte checksum display — WIF without checksum + recompute
    # Build 48-char payload-ish from streams, prepend K/L, append computed checksum via trying
    # Actually: take 37-byte payload construction from first 32 bytes of hash(grey) as priv → WIF and verify contains pattern
    # Mapping: "0 appears in WIF" as the version-byte display confusion — test priv from int(grey with 0s)
    try:
        v = int(grey_lit)
        if 0 < v < N:
            priv = v.to_bytes(32, "big")
            z3 = ecp(priv, "Z3_grey_int_priv")
        else:
            priv = (v % N).to_bytes(32, "big")
            z3 = ecp(priv, "Z3_grey_int_modn")
    except Exception:
        z3 = False
    # also SHA of string "0" and "9vw04" with literal 0
    z3 = z3 or hash_check(b"0", "Z3_char0") or hash_check(b"9vw04", "Z3_token_lit0")
    zero_results.append({"id": "Z3", "desc": "0 in intermediate int(grey)/token literal → priv", "hit": bool(z3)})

    # Z4: mask is decimal length not WIF — 36 means something else; use 36 as skip/N and as HMAC salt length key
    flat_b58 = b58_filter(flat0o)
    sub = flat_b58[::36] if len(flat_b58) > 36 else flat_b58
    z4 = hash_check(sub.encode(), "Z4_skip36")
    z4 = z4 or hash_check(b"36", "Z4_lit36") or hash_check(("9vw04" * 2).encode(), "Z4_tokenx2")
    # 36-char string from post
    post_alnum = "".join(ch for ch in post if ch.isalnum())[:36]
    z4 = z4 or hash_check(post_alnum.encode(), "Z4_post36")
    zero_results.append({"id": "Z4", "desc": "36 as skip/length key; post[:36] alnum; token×2", "hit": bool(z4)})

    # Z5: 0→o in display but checksum path uses hex where 0 is literal — double path
    # Take dual token 9vwo4 positions, build candidates where we SHA256("9vw04"+"9vw04") etc with literal 0
    z5 = hash_check(b"9vw049vw04", "Z5_dual_lit0")
    z5 = z5 or hash_check(b"9vwo49vwo4", "Z5_dual_o")
    z5 = z5 or hash_check((grey_lit + "9vw04").encode(), "Z5_grey_token")
    # WIF from priv = SHA256(mask illustration ascii)
    mask_ascii = "******9vw04********************9vw04"
    z5 = z5 or hash_check(mask_ascii.encode(), "Z5_mask_ascii")
    zero_results.append({"id": "Z5", "desc": "literal 0 in dual-token/mask ASCII → hash priv; vs 0→o twin", "hit": bool(z5)})

    virgin = [
        "Original full-res image human case/marking channel (machine found none)",
        "Alliance-private chat insight (members-only)",
        "Exact brainwallet passphrase outside 50k+encoding set",
        "0-as-is meaning that is neither 0→o nor any of Z1–Z5",
        "Derivation using pre-puzzle spends / address history as seed (not tried as primary)",
    ]
    exhausted = [
        "colour×skip / filter×stride (0 checksum-valid)",
        "contiguous/strided WIF windows on grid streams",
        "per-letter digit grouping / helix / mask consecutive anchors",
        "brainwallet 50k phrases + alt encodings",
        "table.jpg OCR beyond #",
        "post-metadata strides",
        "Grok Expert match collectors + constructive walks + running-index+b58filter",
    ]

    summary = {
        "mask_alignments_templates": len(alns),
        "completions_tested": stats["completions"],
        "checksum_valid": stats["cksum_valid"],
        "ec": stats["ec"],
        "hits": ("see SOLUTION.txt" if stats["hits"] else 0),
        "solution_written": SOLUTION.exists(),
        "fillers": list(fillers.keys()),
        "zero_mappings": zero_results,
        "zero_tests": stats["zero_tests"],
        "public_findings": [
            {"url": "https://puzzles.agntn.dev/collections/9vw04", "note": "Best dossier; unsolved; mask 36 vs WIF 52; Base58 has no 0"},
            {"url": "https://writteninbitcoin.com/en/puzzles/gem-finder", "note": "Hint timeline; skip cipher Mar 2026; still unsolved Nov 2026"},
            {"url": "https://privatekeys.pw/puzzles/9vw04", "note": "Tracker; pubkey oracle; unsolved"},
            {"url": "https://bitcoinpuzzles.io/pt/puzzles/aliancas/7", "note": "Alliance ~69 members; chat locked; KryoTutorias YT + canalqb linked"},
            {"url": "https://github.com/canalqb/puzzle_bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v", "note": "Non-rainbow colour→demo WIF + César/BSGS decoder; not a solve"},
            {"url": "https://www.youtube.com/watch?v=ZVqCO1ZCHus", "note": "KryoTutorias PT overview (Jan 2025)"},
        ],
        "repo_findings": [
            {"path": "/workspace/open-crypto-puzzles", "note": "No dedicated 9vw04 puzzle folder; only incidental name hits in other puzzles"},
            {"path": "/workspace/gemfinder_pack", "note": "Research pack mirrors our NOTES; open angle = insight not compute"},
            {"path": "clues/canalqb_*", "note": "Local copy of canalqb analyzer — colour/non-rainbow demos already ruled out"},
        ],
        "virgin_open_questions": virgin,
        "exhausted_axes": exhausted,
        "go_no_go": (
            "NO-GO on further automated colour/skip/mask-fill/brainwallet sweeps of the same space — "
            "0 checksum-valid WIFs across the whole project. GO only on new human insight "
            "(exact passphrase, image case channel, or alliance clue)."
        ),
    }
    json.dump(summary, open(ROOT / "clues/pass_mask_public.json", "w"), indent=2)
    print(json.dumps(summary, indent=2))
    print("SOLUTION" if stats["hits"] else "NO MATCH")

if __name__ == "__main__":
    main()
