#!/usr/bin/env python3
"""
Gem Finder pass: (1) non-rainbow / inverse streams with skip + baby/giant strides
(2) hash-route priv candidates. Cap runtime ~20 min. Hits → SOLUTION.txt only.
"""
from __future__ import annotations
import hashlib, hmac, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import (
    BASE58, TARGET, TARGET_PUB, b58check_decode, check_candidate,
    priv_to_addrs, SOLUTION_PATH,
)

ROOT = Path("/workspace/gemfinder")
GRID = (ROOT / "clues/grid_chars.txt").read_text().splitlines()
META = json.loads((ROOT / "clues/grid_meta.json").read_text())
COLOURS = META["colours"]
ORDER = META["letter_order"]
POST = (ROOT / "clues/post_2024-12-21.txt").read_text()
GREY_SEQ = META.get("grey_sequence") or "0100020109060705030104030902020900030104"

assert len(GRID) == 21 and all(len(r) == 50 for r in GRID)
N_ROWS, N_COLS = 21, 50

stats = {
    "streams": 0,
    "wif_windows": 0,
    "wif_checksum_ok": 0,
    "hash_candidates": 0,
    "addr_hits": 0,
    "started": time.time(),
}

def write_solution(secret: str, kind: str, extra: str = ""):
    with open(SOLUTION_PATH, "w") as f:
        f.write(secret.strip() + "\n")
        f.write(f"kind={kind}\n")
        if extra:
            f.write(extra.rstrip() + "\n")
    import os
    os.chmod(SOLUTION_PATH, 0o600)
    stats["addr_hits"] += 1
    print(f"HIT wrote {SOLUTION_PATH} kind={kind}")

def check_priv32(priv: bytes, label: str) -> bool:
    stats["hash_candidates"] += 1
    d = priv_to_addrs(priv)
    if d["match_addr"] or d["match_pub"]:
        write_solution(priv.hex(), "hex", f"label={label}\naddr={d['p2wpkh_c']}\npub={d['pub_c']}")
        return True
    return False

def check_wif(wif: str, label: str) -> bool:
    r = check_candidate(wif)
    if r["ok"]:
        # check_candidate already writes SOLUTION; ensure label noted
        with open(SOLUTION_PATH, "a") as f:
            f.write(f"label={label}\n")
        stats["addr_hits"] += 1
        print(f"HIT WIF label={label} path={SOLUTION_PATH}")
        return True
    return False

# ---------- stream builders ----------
RAINBOW = {"pink", "purple", "blue"}
NONRAIN = {"white", "grey"}

def cells_where(pred):
    out = []
    for r in range(N_ROWS):
        for c in range(N_COLS):
            if pred(r, c, GRID[r][c], COLOURS[r][c]):
                out.append((r, c, GRID[r][c], COLOURS[r][c]))
    return out

def stream_from(cells, transforms):
    """Yield (label, string) after applying named transforms."""
    base = "".join(ch for _, _, ch, _ in cells)
    variants = {"raw": base}
    # 0→o
    variants["0o"] = base.replace("0", "o")
    # drop chars not in base58 (after optional 0o)
    variants["b58"] = "".join(c for c in base if c in BASE58)
    variants["0o_b58"] = "".join(c for c in base.replace("0", "o") if c in BASE58)
    # V/W lower (token-shaped)
    vw = base.replace("V", "v").replace("W", "w")
    variants["Vw"] = vw
    variants["Vw_0o"] = vw.replace("0", "o")
    variants["Vw_0o_b58"] = "".join(c for c in vw.replace("0", "o") if c in BASE58)
    # mirrors
    more = {}
    for k, v in list(variants.items()):
        more[k + "_rev"] = v[::-1]
    variants.update(more)
    for k, v in variants.items():
        if transforms == "all" or k in transforms:
            yield k, v

def extract_colour_set(colours: set[str]):
    return cells_where(lambda r, c, ch, col: col in colours)

# ---------- WIF window scan ----------
def wif_scan(label: str, seq: str) -> bool:
    stats["streams"] += 1
    if len(seq) < 51:
        return False
    for start_char, length in (("K", 52), ("L", 52), ("5", 51)):
        # find candidate starts
        for i, ch in enumerate(seq):
            if ch != start_char:
                continue
            cand = seq[i : i + length]
            if len(cand) < length:
                continue
            stats["wif_windows"] += 1
            if any(c not in BASE58 for c in cand):
                continue
            try:
                b58check_decode(cand)
            except Exception:
                continue
            stats["wif_checksum_ok"] += 1
            if check_wif(cand, f"{label}@{i}"):
                return True
    return False

# ---------- skip + baby/giant ----------
def skip_variants(seq: str, ns=None, max_off=None):
    if ns is None:
        ns = list(range(2, 16)) + [17, 19, 21, 25, 26, 36, 50]
    for n in ns:
        offs = range(n) if max_off is None else range(min(n, max_off))
        for off in offs:
            s = seq[off::n]
            if len(s) >= 51:
                yield f"skip{n}_o{off}", s

def baby_giant(seq: str, babies=None, giants=None):
    """
    Two-stride reading: from each start offset, take char, then jump giant,
    with baby-step filling (or: indices i = start + a*baby + b*giant).
    Practical reading used by puzzle hunters:
      - giant stride G across the sequence; within each residue class, baby step B
      - or: emit seq[i] for i = start; repeatedly i += baby, and every giant_count do extra
    We implement: for baby B, giant G, start S:
      indices S, S+B, S+2B, ... but every step also consider the classic BSGS walk
      walk: pos = S; while in range: emit; pos += B; after each giant-many baby steps, pos += (G-B)? 
    Simpler useful form (Shanks-flavoured grid walk):
      for start in 0..G-1:
        for k = 0,1,2,... while start + k*G + j*B < len for j in 0..:
    Even simpler — generate sequences:
      1) seq[s::G] then optionally sub-skip by B  (already covered by nested skip)
      2) interleaved: for k, emit seq[s + k*G + r] for r in 0..B-1 if in range
      3) BSGS index: s + i*G + j  for j=0..m-1 style flattened
    """
    if babies is None:
        babies = [1, 2, 3, 4, 5]
    if giants is None:
        giants = [5, 6, 7, 8, 9, 10, 13, 17, 21, 25, 26, 36, 50]
    for G in giants:
        for B in babies:
            if B >= G:
                continue
            for s in range(G):
                # form 2: blocks of B chars every G
                out = []
                k = 0
                while True:
                    base = s + k * G
                    if base >= len(seq):
                        break
                    for j in range(B):
                        idx = base + j
                        if idx < len(seq) and idx < base + G:
                            out.append(seq[idx])
                    k += 1
                if len(out) >= 51:
                    yield f"bg_G{G}_B{B}_s{s}", "".join(out)
                # form 3: classic residue then baby inside? already similar
                # form: arithmetic seq s + n*(G) + floor pattern with baby
                out2 = []
                # Shanks table order: for i in 0..ceil(n/G): for j in 0..B-1-ish
                # linear index: s + a*G + b*B with a,b >=0, unique increasing
                seen = set()
                for a in range((len(seq) // G) + 2):
                    for b in range(G // B + 2):
                        idx = s + a * G + b * B
                        if 0 <= idx < len(seq) and idx not in seen:
                            # keep only if idx in this giant bucket loosely
                            if (idx - s) % 1 == 0:
                                seen.add(idx)
                                out2.append((idx, seq[idx]))
                out2.sort()
                s2 = "".join(ch for _, ch in out2)
                if len(s2) >= 51:
                    yield f"bg2_G{G}_B{B}_s{s}", s2

def row_mirror_stream(cells_pred_colours):
    """Rebuild stream reading each row L→R or R→L, only matching colours."""
    out_lr, out_rl = [], []
    for r in range(N_ROWS):
        row_cells = [(c, GRID[r][c]) for c in range(N_COLS) if COLOURS[r][c] in cells_pred_colours]
        out_lr.extend(ch for _, ch in row_cells)
        out_rl.extend(ch for _, ch in reversed(row_cells))
    return "".join(out_lr), "".join(out_rl)

def col_major(colours: set[str]):
    out = []
    for c in range(N_COLS):
        for r in range(N_ROWS):
            if COLOURS[r][c] in colours:
                out.append(GRID[r][c])
    return "".join(out)

# ---------- hash route ----------
def hash_bundle(label: str, s: str) -> bool:
    if not s:
        return False
    data = s.encode()
    candidates = [
        ("sha256", hashlib.sha256(data).digest()),
        ("dsha256", hashlib.sha256(hashlib.sha256(data).digest()).digest()),
        ("sha512_32", hashlib.sha512(data).digest()[:32]),
        ("sha512_32b", hashlib.sha512(data).digest()[32:]),
        ("ripemd_sha", hashlib.new("ripemd160", hashlib.sha256(data).digest()).digest().ljust(32, b"\x00")[:32]),
        ("hmac_sha256_9vw04", hmac.new(b"9vw04", data, hashlib.sha256).digest()),
        ("hmac_sha256_Gem", hmac.new(b"GemFinder", data, hashlib.sha256).digest()),
        ("hmac_sha256_rainbow", hmac.new("🌈".encode(), data, hashlib.sha256).digest()),
        ("hmac_sha256_empty", hmac.new(b"", data, hashlib.sha256).digest()),
        ("sha3_256", hashlib.sha3_256(data).digest()),
        ("blake2b_32", hashlib.blake2b(data, digest_size=32).digest()),
    ]
    # also hash of 0→o version if different
    s2 = s.replace("0", "o")
    if s2 != s:
        data2 = s2.encode()
        candidates += [
            ("sha256_0o", hashlib.sha256(data2).digest()),
            ("dsha256_0o", hashlib.sha256(hashlib.sha256(data2).digest()).digest()),
            ("sha512_32_0o", hashlib.sha512(data2).digest()[:32]),
            ("hmac_9vw04_0o", hmac.new(b"9vw04", data2, hashlib.sha256).digest()),
        ]
    for tag, priv in candidates:
        if check_priv32(priv, f"{label}/{tag}"):
            return True
    return False

def main():
    t0 = time.time()
    print("=== PASS 1: non-rainbow / inverse streams ===", flush=True)

    colour_sets = {
        "nonrain": NONRAIN,           # white+grey
        "rainbow": RAINBOW,           # inverse
        "white": {"white"},
        "grey": {"grey"},
        "blue": {"blue"},
        "purple": {"purple"},
        "pink": {"pink"},
        "wg_blue": NONRAIN | {"blue"},  # sometimes blue treated non-rainbow?
    }

    base_streams = {}
    for name, cols in colour_sets.items():
        cells = extract_colour_set(cols)
        base = "".join(ch for _, _, ch, _ in cells)
        lr, rl = row_mirror_stream(cols)
        cm = col_major(cols)
        base_streams[name] = base
        base_streams[name + "_rowrev"] = rl
        base_streams[name + "_colmaj"] = cm
        print(f"  {name}: len={len(base)} rowrev={len(rl)} colmaj={len(cm)} preview={base[:40]!r}", flush=True)

    # Transform + skip + baby/giant on key streams only (nonrain, rainbow, white, grey)
    focus = ["nonrain", "nonrain_rowrev", "nonrain_colmaj",
             "rainbow", "rainbow_rowrev", "rainbow_colmaj",
             "white", "grey", "wg_blue"]

    hit = False
    scanned = 0
    for fname in focus:
        if hit:
            break
        raw = base_streams[fname]
        # build transform variants
        variants = {
            "raw": raw,
            "0o": raw.replace("0", "o"),
            "b58": "".join(c for c in raw if c in BASE58),
            "0o_b58": "".join(c for c in raw.replace("0", "o") if c in BASE58),
            "Vw_0o_b58": "".join(
                c for c in raw.replace("V", "v").replace("W", "w").replace("0", "o") if c in BASE58
            ),
        }
        # mirrors of each
        variants.update({k + "_rev": v[::-1] for k, v in list(variants.items())})

        for vname, seq in variants.items():
            if hit:
                break
            label = f"{fname}/{vname}"
            if wif_scan(label, seq):
                hit = True
                break
            # skips — full offs for small n, capped for large
            for sn, sseq in skip_variants(
                seq,
                ns=list(range(2, 12)) + [13, 17, 21, 25, 26],
                max_off=None if True else 3,
            ):
                # limit offs for large n to save time: for n>10 only first 5 offs
                # skip_variants already yields all offs; filter here
                n = int(sn.split("_")[0][4:])
                off = int(sn.split("_")[1][1:])
                if n > 10 and off >= 5:
                    continue
                scanned += 1
                if wif_scan(f"{label}/{sn}", sseq):
                    hit = True
                    break
            if hit:
                break
            # baby/giant — restrict to promising streams & modest params
            if fname.startswith("nonrain") or fname.startswith("rainbow") or fname == "white":
                for bgname, bgseq in baby_giant(
                    seq,
                    babies=[1, 2, 3, 4, 5],
                    giants=[5, 6, 7, 8, 9, 10, 13, 17, 21, 25, 26],
                ):
                    # only starts 0..min(G,5)-1 already in generator via range(G) —
                    # trim: only s < 3 for G>10
                    parts = bgname.split("_")
                    G = int(parts[1][1:]); B = int(parts[2][1:]); s = int(parts[3][1:])
                    if G > 10 and s >= 3:
                        continue
                    scanned += 1
                    if wif_scan(f"{label}/{bgname}", bgseq):
                        hit = True
                        break
                    # also 0o on bg output if not already
                    if "0o" not in vname:
                        if wif_scan(f"{label}/{bgname}_0o", bgseq.replace("0", "o")):
                            hit = True
                            break
            if hit:
                break
        if hit:
            break

    print(f"pass1 done hit={hit} streams={stats['streams']} checksum_ok={stats['wif_checksum_ok']} scanned_extra={scanned} t={time.time()-t0:.1f}s", flush=True)

    print("=== PASS 2: hash route ===", flush=True)
    # short extracted strings
    blue = base_streams["blue"]
    purple = base_streams["purple"]
    grey = base_streams["grey"]
    white = base_streams["white"]
    pink = base_streams["pink"]
    nonrain = base_streams["nonrain"]
    rainbow = base_streams["rainbow"]

    # skip-plaintext samples of nonrain
    skip_plain = {}
    for n in (2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 17, 25, 26):
        for off in range(min(n, 3)):
            skip_plain[f"nr_skip{n}_{off}"] = nonrain[off::n]
            skip_plain[f"rb_skip{n}_{off}"] = rainbow[off::n]

    hash_inputs = {
        "grey_seq": GREY_SEQ,
        "grey_stream": grey,
        "blue": blue,
        "purple": purple,
        "white": white,
        "pink": pink,
        "nonrain": nonrain,
        "rainbow": rainbow,
        "order": ORDER,
        "flat": "".join(GRID),
        "post": POST.strip(),
        "post_alnum": "".join(c for c in POST if c.isalnum()),
        "9vw04": "9vw04",
        "9vwo4": "9vwo4",
        "token_x2": "9vw049vw04",
        "token_o_x2": "9vwo49vwo4",
        "grey_pairs_csv": ",".join(GREY_SEQ[i : i + 2] for i in range(0, len(GREY_SEQ), 2)),
        "blue_letters": "".join(c for c in blue if c.isalpha()),
        "blue_digits": "".join(c for c in blue if c.isdigit()),
        "nonrain_0o": nonrain.replace("0", "o"),
        "nonrain_b58": "".join(c for c in nonrain if c in BASE58),
        "mask_example": "******9vw04********************9vw04",
        "addr": TARGET,
        "pub": TARGET_PUB.hex() if isinstance(TARGET_PUB, bytes) else TARGET_PUB,
    }
    hash_inputs.update(skip_plain)
    # combos with 9vw04
    for k in ("grey_seq", "blue", "purple", "nonrain", "white", "order"):
        hash_inputs[f"{k}+9vw04"] = hash_inputs[k] + "9vw04"
        hash_inputs[f"9vw04+{k}"] = "9vw04" + hash_inputs[k]
        hash_inputs[f"{k}+9vwo4"] = hash_inputs[k] + "9vwo4"

    hhit = False
    for label, s in hash_inputs.items():
        if hash_bundle(label, s):
            hhit = True
            break
    print(f"pass2 done hit={hhit} hash_cands={stats['hash_candidates']} t={time.time()-t0:.1f}s", flush=True)

    print("=== PASS 2b: post-text cell selection ===", flush=True)
    # Word counts, capitals, emoji/punct positions as selectors into grid
    post_body = POST
    words = post_body.split()
    word_lens = [len(w.strip(".,!?:…↓≈$\"'")) for w in words]
    # select grid[r%21][c%50] using word lengths as (r,c) or linear index
    sel1 = []
    for i, L in enumerate(word_lens):
        if L <= 0:
            continue
        idx = (sum(word_lens[:i]) + L) % 1050
        sel1.append(GRID[idx // 50][idx % 50])
    sel1s = "".join(sel1)
    # capital letters in post → use ordinal positions
    caps_pos = [i for i, ch in enumerate(post_body) if ch.isupper()]
    sel2 = "".join(GRID[(p // 50) % 21][p % 50] for p in caps_pos)
    # alphanumeric runs: take every char position mod 1050
    alnum_pos = [i for i, ch in enumerate(post_body) if ch.isalnum()]
    sel3 = "".join(GRID[(p * 7) % 21][(p * 3) % 50] for p in alnum_pos)  # weak
    # emoji / special: positions of non-ascii
    special_pos = [i for i, ch in enumerate(post_body) if ord(ch) > 127 or ch in "↓≈$."]
    sel4 = "".join(
        GRID[p % 21][(p * 2) % 50] for p in special_pos
    ) if special_pos else ""
    # punctuation count per sentence → skip
    punct = sum(1 for ch in post_body if ch in ".,!?;:")
    sel5 = nonrain[punct % max(len(nonrain), 1) :: max(punct, 2)] if nonrain else ""

    post_sels = {
        "wordlen_idx": sel1s,
        "cap_pos": sel2,
        "alnum_mix": sel3,
        "special_pos": sel4,
        "punct_skip_nr": sel5,
        "wordlens_digits": "".join(str(L % 10) for L in word_lens),
        "word_count": str(len(words)),
    }
    print({k: (len(v), v[:40]) for k, v in post_sels.items()}, flush=True)
    for label, s in post_sels.items():
        if len(s) >= 51:
            for vname, seq in {
                "raw": s,
                "0o": s.replace("0", "o"),
                "0o_b58": "".join(c for c in s.replace("0", "o") if c in BASE58),
                "rev": s[::-1],
            }.items():
                if wif_scan(f"postsel/{label}/{vname}", seq):
                    hit = True
                    break
        if hash_bundle(f"postsel/{label}", s):
            hhit = True
            break

    # also: use word lengths as baby/giant
    if word_lens:
        B = word_lens[0] % 10 or 1
        G = (word_lens[1] % 20) + 5 if len(word_lens) > 1 else 13
        for bgname, bgseq in baby_giant(nonrain.replace("0", "o"), babies=[B], giants=[G]):
            if wif_scan(f"postsel/bg_nr/{bgname}", bgseq):
                hit = True
                break
            if hash_bundle(f"postsel/bg_nr/{bgname}", bgseq):
                hhit = True
                break

    elapsed = time.time() - t0
    summary = {
        "elapsed_s": round(elapsed, 1),
        "streams": stats["streams"],
        "wif_windows": stats["wif_windows"],
        "wif_checksum_ok": stats["wif_checksum_ok"],
        "hash_candidates": stats["hash_candidates"],
        "addr_hits": stats["addr_hits"],
        "solution_exists": Path(SOLUTION_PATH).exists(),
    }
    (ROOT / "clues/pass_stride_hash_summary.json").write_text(json.dumps(summary, indent=2))
    print("SUMMARY", summary, flush=True)

if __name__ == "__main__":
    main()
