#!/usr/bin/env python3
"""
Leftovers: (1) case maps + bounded case-brute (2) Ramorin 8-char WIF motifs
(3) step-3 36→52 mask with misspelling. Checksum-first; hits → SOLUTION.txt only.
"""
from __future__ import annotations
import hashlib, itertools, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import (
    BASE58, b58check_decode, b58decode, check_candidate, priv_to_addrs,
    SOLUTION_PATH, wif_to_priv, TARGET,
)

ROOT = Path("/workspace/gemfinder")
GRID = (ROOT / "clues/grid_chars.txt").read_text().splitlines()
META = json.loads((ROOT / "clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]
POST = (ROOT / "clues/post_2024-12-21.txt").read_text()
GREY = META["grey_sequence"]
N_R, N_C, N_P = 21, 50, 25

stats = {
    "case_map_streams": 0,
    "case_brute_windows": 0,
    "case_brute_tried": 0,
    "motif_cands": 0,
    "mask_tried": 0,
    "checksum_ok": 0,
    "hits": 0,
}

def write_hit(secret: str, kind: str, label: str):
    with open(SOLUTION_PATH, "w") as f:
        f.write(secret.strip() + "\n")
        f.write(f"kind={kind}\nlabel={label}\n")
    import os
    os.chmod(SOLUTION_PATH, 0o600)
    stats["hits"] += 1
    print(f"HIT wrote {SOLUTION_PATH} kind={kind} label={label}", flush=True)

def checksum_ok_wif(s: str) -> bool:
    try:
        b58check_decode(s)
        return True
    except Exception:
        return False

def verify_wif(s: str, label: str) -> bool:
    stats["checksum_ok"] += 1
    r = check_candidate(s)
    if r["ok"]:
        write_hit(s, "wif", label)
        return True
    return False

# ---------- streams ----------
def stream(cols):
    return "".join(GRID[r][c] for r in range(N_R) for c in range(N_C) if COLOURS[r][c] in cols)

FLAT = "".join(GRID)
NR = stream({"white", "grey"})
KEEP = []
for r in range(N_R):
    for i in range(N_P):
        a, ca = GRID[r][2 * i], COLOURS[r][2 * i]
        b = GRID[r][2 * i + 1]
        if ca == "white":
            KEEP.append(a)
        elif ca == "grey":
            KEEP.append("o" if a == "0" else a)
            KEEP.append(b)
KEEP_S = "".join(KEEP)

def b58(s):
    return "".join(c for c in s if c in BASE58)

STRONG = {
    "flat0o": b58(FLAT.replace("0", "o")),
    "nr0o": b58(NR.replace("0", "o")),
    "keep0o": b58(KEEP_S.replace("0", "o")),
    "flat0o_rev": b58(FLAT.replace("0", "o")[::-1]),
    "nr0o_rev": b58(NR.replace("0", "o")[::-1]),
    "keep_rev": b58(KEEP_S.replace("0", "o")[::-1]),
}

# ---------- 1a deterministic case maps ----------
def pink_parity_case(seq_from_grid_pairs=True) -> str:
    """Letters lowercased when paired pink digit is even (or odd)."""
    out = []
    for r in range(N_R):
        for i in range(N_P):
            L, d = GRID[r][2 * i], GRID[r][2 * i + 1]
            ca, cb = COLOURS[r][2 * i], COLOURS[r][2 * i + 1]
            if L == "0":
                ch = "o"
            elif L.isalpha() and cb == "pink" and d.isdigit():
                ch = L.lower() if int(d) % 2 == 0 else L
            elif L.isalpha() and ca == "grey":
                ch = "o" if L == "0" else L.lower()  # grey → lower o
            else:
                ch = "o" if L == "0" else L
            out.append(ch)
            # digit: keep; 0→o already for letter slot
            if ca == "grey":
                out.append("o" if d == "0" else d)
            else:
                out.append("o" if d == "0" else d)
    return b58("".join(out))

def row_parity_case() -> str:
    out = []
    for r in range(N_R):
        for i in range(N_P):
            L, d = GRID[r][2 * i], GRID[r][2 * i + 1]
            if L == "0":
                ch = "o"
            elif L.isalpha():
                ch = L.lower() if r % 2 else L
            else:
                ch = L
            out.append(ch)
            out.append("o" if d == "0" else d)
    return b58("".join(out))

def mirror_case() -> str:
    """After mirroring each row, lowercase letters that 'changed position class'."""
    out = []
    for r in range(N_R):
        row = GRID[r][::-1]
        for j, ch in enumerate(row):
            if ch == "0":
                out.append("o")
            elif ch.isalpha():
                # mirror hint: lowercase if originally was in left half now right etc.
                orig_j = N_C - 1 - j
                out.append(ch.lower() if orig_j < N_C // 2 else ch)
            else:
                out.append(ch)
    return b58("".join(out))

def post_cap_pattern_case() -> str:
    """Use capitalization pattern of post alnum letters as repeating mask on letter stream."""
    caps = [c.isupper() for c in POST if c.isalpha()]
    if not caps:
        return ""
    letters_and_digits = []
    li = 0
    for ch in FLAT.replace("0", "o"):
        if ch.isalpha():
            letters_and_digits.append(ch.lower() if not caps[li % len(caps)] else ch.upper())
            li += 1
        else:
            letters_and_digits.append(ch)
    return b58("".join(letters_and_digits))

def bingo_case() -> str:
    out = []
    for r in range(N_R):
        for i in range(N_P):
            L, d = GRID[r][2 * i], GRID[r][2 * i + 1]
            mark = d.isdigit() and (int(d) == r % 10 or int(d) == i % 10)
            if L == "0":
                ch = "o"
            elif L.isalpha():
                ch = L.lower() if mark else L
            else:
                ch = L
            out.append(ch)
            out.append("o" if d == "0" else d)
    return b58("".join(out))

def vw_lower_only(s: str) -> str:
    return "".join({"V": "v", "W": "w"}.get(c, c) for c in s)

def scan_stream(label: str, seq: str) -> bool:
    stats["case_map_streams"] += 1
    if len(seq) < 51:
        return False
    for sc, ln in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch != sc:
                continue
            cand = seq[i : i + ln]
            if len(cand) < ln:
                continue
            if any(c not in BASE58 for c in cand):
                continue
            if checksum_ok_wif(cand) and verify_wif(cand, f"{label}@{i}"):
                return True
    return False

# ---------- 1b bounded case brute ----------
def case_brute_window(window: str, label: str, max_free: int = 22, deadline: float | None = None) -> bool:
    """
    Enumerate case of alphabetic positions. Digits/fixed stay.
    max_free: skip if more free letters than this (unless we subsample).
    """
    chars = list(window)
    alpha_idx = [i for i, c in enumerate(chars) if c.isalpha()]
    n = len(alpha_idx)
    stats["case_brute_windows"] += 1
    if n == 0:
        s = "".join(chars)
        return checksum_ok_wif(s) and verify_wif(s, label)

    # Always try all-upper and all-lower and title-ish first
    for variant_bits, tag in (
        (0, "ALLUPPER"),
        ((1 << n) - 1, "alllower"),
    ):
        trial = chars[:]
        for bit, ai in enumerate(alpha_idx):
            trial[ai] = trial[ai].lower() if (variant_bits >> bit) & 1 else trial[ai].upper()
            # restore base58-illegal? I,O already excluded if from b58 stream
        s = "".join(trial)
        if any(c not in BASE58 for c in s):
            continue
        stats["case_brute_tried"] += 1
        if checksum_ok_wif(s) and verify_wif(s, f"{label}/{tag}"):
            return True

    if n > max_free:
        # Subsample: only free the most "case-ambiguous" letters: v,w, and vowels, and those
        # that are upper in grid but often lower in WIF (entire alphabet preference:
        # prefer freeing V,W,X,Y,Z,A,C,E first)
        prefer = set("VWXYZvwxyzACEFGHJKMNPQRSTUacefghjkmnpqrstu")
        ranked = [ai for ai in alpha_idx if chars[ai].upper() in "VWXYZ"]
        ranked += [ai for ai in alpha_idx if ai not in ranked and chars[ai].upper() in "AEU"]
        ranked += [ai for ai in alpha_idx if ai not in ranked]
        free = ranked[:max_free]
        fixed_lower = set()  # none
    else:
        free = alpha_idx

    # Freeze 'o' (from 0→o) and digits — only case-flip A-Z/a-z excluding o/O ambiguity.
    # 'o' must stay lowercase (Base58); never produce 'O', 'I', or 'l'.
    free = [ai for ai in free if chars[ai] not in ("o", "O") and chars[ai].isalpha()]
    # Also never free L/l (lowercase l illegal)
    free = [ai for ai in free if chars[ai].upper() != "L"]
    nfree = len(free)
    if nfree == 0:
        s = "".join(chars)
        return all(c in BASE58 for c in s) and checksum_ok_wif(s) and verify_wif(s, label)

    base = []
    for c in chars:
        if c == "o":
            base.append("o")  # keep
        elif c.isalpha():
            base.append(c.upper())
        else:
            base.append(c)
    if any(c not in BASE58 for c in base):
        return False

    limit = 1 << nfree
    t0 = time.time()
    for maskbits in range(limit):
        if deadline and time.time() > deadline:
            break
        trial = base[:]
        for bit, ai in enumerate(free):
            if (maskbits >> bit) & 1:
                trial[ai] = trial[ai].lower()
        s = "".join(trial)
        if any(c not in BASE58 for c in s):
            continue
        stats["case_brute_tried"] += 1
        if checksum_ok_wif(s) and verify_wif(s, f"{label}/case{maskbits}"):
            return True
        if maskbits and (maskbits & ((1 << 20) - 1)) == 0:
            rate = maskbits / max(time.time() - t0, 1e-6)
            print(f"  … {label} {maskbits}/{limit} rate={rate:.0f}/s", flush=True)
    return False

def iter_prefix_windows(seq: str):
    for sc, ln in (("K", 52), ("L", 52), ("5", 51)):
        for i, ch in enumerate(seq):
            if ch == sc and i + ln <= len(seq):
                w = seq[i : i + ln]
                if all(c in BASE58 or c.isalpha() for c in w):
                    # normalize: only base58 chars (uppercase stream may include I?)
                    if all(c.upper() in BASE58 or c.lower() in BASE58 or c.isdigit() or c in BASE58 for c in w):
                        yield i, sc, ln, w

# ---------- 2 Ramorin 8-char motifs ----------
def find_double_motifs(seq: str, L: int = 8):
    """Yield (motif, pos1, pos2) for motifs appearing at least twice non-overlapping preferred."""
    seen = {}
    for i in range(len(seq) - L + 1):
        m = seq[i : i + L]
        if not m[0] in "5KL" and not any(c.isalpha() for c in m):
            # still allow
            pass
        if any(c not in BASE58 for c in m):
            continue
        seen.setdefault(m, []).append(i)
    for m, positions in seen.items():
        if len(positions) >= 2:
            # pick first two far enough
            for a, b in itertools.combinations(positions[:6], 2):
                if abs(a - b) >= L:
                    yield m, min(a, b), max(a, b)

def motif_fill_wifs(seq: str, label: str) -> bool:
    """Build 51/52 WIFs containing motif twice; fill from seq; light case brute on fill letters if small."""
    count = 0
    for m, p1, p2 in find_double_motifs(seq, 8):
        if count > 2000:
            break
        # Try placements where p1 is start or start+k
        for sc, ln in (("K", 52), ("L", 52), ("5", 51)):
            # window must cover both motifs
            for start in range(max(0, p2 + 8 - ln), min(p1, len(seq) - ln) + 1):
                if start < 0 or start + ln > len(seq):
                    continue
                if seq[start] != sc and sc in "KL":
                    # force prefix
                    pass
                end = start + ln
                if not (start <= p1 and p2 + 8 <= end):
                    continue
                window = list(seq[start:end])
                if sc in "KL":
                    window[0] = sc
                elif sc == "5":
                    window[0] = "5"
                # ensure motifs sit
                window[p1 - start : p1 - start + 8] = list(m)
                window[p2 - start : p2 - start + 8] = list(m)
                s0 = "".join(window)
                if any(c not in BASE58 for c in s0):
                    # try 0→o
                    s0 = s0.replace("0", "o")
                    if any(c not in BASE58 for c in s0):
                        continue
                count += 1
                stats["motif_cands"] += 1
                if checksum_ok_wif(s0) and verify_wif(s0, f"{label}/motif/{m}/{start}"):
                    return True
                # case-brute if few alphas outside motifs
                rel1, rel2 = p1 - start, p2 - start
                freeze = set(range(rel1, rel1 + 8)) | set(range(rel2, rel2 + 8)) | {0}
                # temporarily only try all-upper / vw-lower
                for mod in (lambda s: s, vw_lower_only, str.lower, str.upper):
                    # can't lower whole — illegal l
                    try:
                        s1 = "".join(
                            (mod(c) if c.isalpha() and i not in freeze else c)
                            for i, c in enumerate(s0)
                        )
                    except Exception:
                        continue
                    # fix: apply mod per alpha char carefully
                s_vw = "".join(
                    {"V": "v", "W": "w", "X": "x", "Y": "y", "Z": "z"}.get(c, c) for c in s0
                )
                if s_vw != s0 and all(c in BASE58 for c in s_vw):
                    if checksum_ok_wif(s_vw) and verify_wif(s_vw, f"{label}/motif_vw/{m}/{start}"):
                        return True
    return False

# ---------- 3 mask 36 → 52 ----------
TOKENS = []
for t in [
    "9vwo4", "9VWo4", "9vwO4", "9VWO4", "9vWo4", "9VwO4", "9Vwo4", "9vw04",
    "9vwo4", "9oWv4",  # nonsense skip
]:
    # only base58-legal
    if all(c in BASE58 for c in t) and t not in TOKENS:
        TOKENS.append(t)

def mask_search(fill_sources: dict[str, str], deadline: float) -> bool:
    """
    Place two copies of token at offset gap=25 (from 36-char mask: starts at 6 and 31 → gap 25).
    Also try gap in {20..30}. Prefix K/L. Fill remaining from fill source cyclically.
    Also brute case on token letters v/w only (already in TOKENS list).
    Optional: brute case on up to 16 fill letter positions if marked unknown — here fill is determined.
    """
    gaps = list(range(20, 31)) + [15, 16, 17, 18, 19, 31, 32, 35]
    prefixes = ["K", "L"]
    # uncompressed 51 with '5' — tokens same
    lengths = [52, 51]
    for fill_name, fill in fill_sources.items():
        if len(fill) < 40:
            continue
        for ln in lengths:
            prefs = prefixes if ln == 52 else ["5"]
            for pref in prefs:
                for tok in TOKENS:
                    for gap in gaps:
                        # first token start offset t0 in 1..ln-5-gap
                        for t0 in range(1, max(2, ln - 5 - gap)):
                            t1 = t0 + gap
                            if t1 + 5 > ln:
                                continue
                            if time.time() > deadline:
                                return False
                            # classic mask used t0=6
                            body = ["?"] * ln
                            body[0] = pref
                            body[t0 : t0 + 5] = list(tok)
                            body[t1 : t1 + 5] = list(tok)
                            # fill ? from fill stream
                            # try several phase offsets into fill
                            for phase in range(0, min(len(fill), 40), 1 if len(fill) < 80 else 3):
                                fi = phase
                                cand = body[:]
                                ok = True
                                for j in range(ln):
                                    if cand[j] == "?":
                                        cand[j] = fill[fi % len(fill)]
                                        fi += 1
                                        if cand[j] not in BASE58:
                                            ok = False
                                            break
                                if not ok:
                                    continue
                                s = "".join(cand)
                                stats["mask_tried"] += 1
                                if checksum_ok_wif(s) and verify_wif(s, f"mask/{fill_name}/{tok}/{gap}/{t0}/{phase}"):
                                    return True
                                # case-brute only the non-token alpha fill positions, capped
                                alpha_free = [
                                    j
                                    for j in range(1, ln)
                                    if not (t0 <= j < t0 + 5 or t1 <= j < t1 + 5)
                                    and s[j].isalpha()
                                ]
                                # only if very small — else try vw-lower on fill letters
                                s2 = list(s)
                                for j in alpha_free:
                                    if s2[j] in "VW":
                                        s2[j] = s2[j].lower()
                                s2s = "".join(s2)
                                if s2s != s and all(c in BASE58 for c in s2s):
                                    stats["mask_tried"] += 1
                                    if checksum_ok_wif(s2s) and verify_wif(
                                        s2s, f"mask_vw/{fill_name}/{tok}/{gap}/{t0}/{phase}"
                                    ):
                                        return True
                                if len(alpha_free) <= 12 and t0 == 6 and gap == 25 and phase < 5:
                                    # bounded case brute on fill alphas for canonical mask geometry
                                    base = list(s)
                                    # freeze token + prefix
                                    free = alpha_free[:12]
                                    n = len(free)
                                    for maskbits in range(1 << n):
                                        if time.time() > deadline:
                                            return False
                                        trial = base[:]
                                        for bit, j in enumerate(free):
                                            trial[j] = trial[j].lower() if (maskbits >> bit) & 1 else trial[j].upper()
                                        ss = "".join(trial)
                                        if "l" in ss or any(c not in BASE58 for c in ss):
                                            continue
                                        stats["mask_tried"] += 1
                                        if checksum_ok_wif(ss) and verify_wif(
                                            ss, f"mask_case/{fill_name}/{tok}/{phase}/{maskbits}"
                                        ):
                                            return True
    return False

def main():
    t_start = time.time()
    deadline_total = t_start + 110 * 60  # ~110 min hard stop inside 2h
    print("=== 1a deterministic case maps ===", flush=True)
    maps = {
        "pink_even_lower": pink_parity_case(),
        "row_parity": row_parity_case(),
        "mirror_case": mirror_case(),
        "post_cap": post_cap_pattern_case(),
        "bingo_case": bingo_case(),
    }
    # also combine with vw lower on strong streams
    for name, seq in list(STRONG.items()):
        maps[name] = seq
        maps[name + "_vw"] = vw_lower_only(seq)
        maps[name + "_lowerVowels"] = "".join(
            c.lower() if c in "AEIOU" else c for c in seq
        )

    for name, seq in maps.items():
        print(f"  map {name} len={len(seq)}", flush=True)
        if scan_stream(name, seq):
            return
        if scan_stream(name + "_rev", seq[::-1]):
            return

    print("=== 1b case-brute on strong windows (max_free=20, budget ~25min) ===", flush=True)
    d1 = min(deadline_total, time.time() + 25 * 60)
    # Prioritize flat0o windows (fewer letters ~29 — still big). Use max_free=18 first on
    # windows that already look token-ish or contain vwo/vw.
    prioritized = []
    for sname, seq in STRONG.items():
        for i, sc, ln, w in iter_prefix_windows(seq):
            score = 0
            wu = w.upper()
            if "9VWO4" in wu or "9VW04" in w:
                score += 100
            if "VWO" in wu or "VW" in wu:
                score += 10
            if w.count("o") >= 2:
                score += 5
            prioritized.append((score, sname, i, w))
    prioritized.sort(reverse=True)
    print(f"  windows queued: {len(prioritized)}", flush=True)
    # Prefer flat0o (digit-rich → fewer free alphas after freezing o/L)
    prioritized.sort(key=lambda x: (-x[0], 0 if x[1].startswith("flat") else 1, x[2]))
    for score, sname, i, w in prioritized[:40]:
        if time.time() > d1:
            break
        nalpha = sum(1 for c in w if c.isalpha() and c not in "oO" and c.upper() != "L")
        mf = min(18, nalpha) if score >= 10 else min(16, nalpha)
        print(f"  brute {sname}@{i} score={score} free~{nalpha} mf={mf}", flush=True)
        if case_brute_window(w, f"brute/{sname}/{i}", max_free=mf, deadline=d1):
            return

    print("=== 2 Ramorin 8-char WIF motifs ===", flush=True)
    d2 = min(deadline_total, time.time() + 20 * 60)
    for sname, seq in STRONG.items():
        if time.time() > d2:
            break
        print(f"  motifs in {sname}…", flush=True)
        if motif_fill_wifs(seq, sname):
            return
        if motif_fill_wifs(vw_lower_only(seq), sname + "_vw"):
            return

    print("=== 3 step-3 mask search ===", flush=True)
    d3 = min(deadline_total, time.time() + 45 * 60)
    fills = {
        **STRONG,
        "order": b58(ORDER * 4),
        "order_rev": b58(ORDER[::-1] * 4),
        "grey": b58(GREY.replace("0", "o") * 4),
        "pink": b58(
            "".join(
                GRID[r][c]
                for r in range(N_R)
                for c in range(N_C)
                if COLOURS[r][c] == "pink"
            ).replace("0", "o")
        ),
        "white": b58(stream({"white"})),
        "post_alnum": b58("".join(c for c in POST if c.isalnum()).replace("0", "o")),
    }
    # Also fill with mixed case versions
    fills["order_rev_vw"] = vw_lower_only(fills["order_rev"])
    if mask_search(fills, d3):
        return

    # Extended mask: unknowns as hex-like from grey only at digit slots — already covered

    # Final wider case brute on top-5 scoring windows with max_free=22 if time left
    print("=== 1c extended case brute top windows mf=22 ===", flush=True)
    d4 = deadline_total
    for score, sname, i, w in prioritized[:20]:
        if time.time() > d4:
            break
        if case_brute_window(w, f"ext/{sname}/{i}", max_free=22, deadline=d4):
            return

    summary = {
        "elapsed_s": round(time.time() - t_start, 1),
        **stats,
        "solution": Path(SOLUTION_PATH).exists(),
    }
    print("SUMMARY", summary, flush=True)
    (ROOT / "clues/pass_case_mask_summary.json").write_text(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
