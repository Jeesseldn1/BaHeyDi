#!/usr/bin/env python3
"""Offline research verification: Claude constructions
  1) Wildcard Base58Fill on 52/51-char windows (0/O/I/l → Base58)
  2) Textbook rainbow chain x_{i+1} = (int(SHA256(x_i)) + i) mod n
Distinct from exhausted item 12 (hash→grid-cell reduction).
Writes SOLUTION.txt (0600) only on published-pubkey match; never prints the secret.
Policy: stop hunting literal ASCII 0 inside a valid WIF; treat 0/O/I/l as wildcards.
"""
from __future__ import annotations
import hashlib, itertools, json, os, sys, time
from collections import defaultdict
sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = "/workspace/gemfinder"
OUT = f"{ROOT}/clues/pass_wildcard_rainbow.json"
SOL = f"{ROOT}/SOLUTION.txt"
TOKEN = "9vw04"
MASK = "******9vw04********************9vw04"
ADDR = "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v"
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"
HELIX = "10219675314392290314"
BASE58 = C.BASE58
B58SET = C.B58SET
N = C.N_ORDER
WILDCARDS_FULL = set("0OIl")
WILDCARDS_ZERO = set("0")
WIF_PREF_52 = set("KL")
WIF_PREF_51 = set("5")

rows, cols, meta = C.load_grid()
NR, NC_chars = 21, 50
post = open(f"{ROOT}/clues/post_2024-12-21.txt", encoding="utf-8").read()

# ---------- streams ----------
def build_streams():
    streams = {}
    flat = "".join(rows)
    streams["flat"] = flat
    streams["flat_rev"] = flat[::-1]
    colmaj = "".join(rows[r][c] for c in range(NC_chars) for r in range(NR))
    streams["colmaj"] = colmaj
    streams["colmaj_rev"] = colmaj[::-1]
    letters = "".join(ch for ch in flat if ch.isalpha())
    digits = "".join(ch for ch in flat if ch.isdigit())
    streams["letters"] = letters
    streams["letters_rev"] = letters[::-1]
    streams["digits"] = digits
    streams["digits_rev"] = digits[::-1]
    by = defaultdict(list)
    for r in range(NR):
        for c in range(NC_chars):
            by[cols[r][c]].append(rows[r][c])
    for colour in ("white", "pink", "blue", "grey", "purple"):
        s = "".join(by[colour])
        streams[colour] = s
        streams[f"{colour}_rev"] = s[::-1]
    nonpink = "".join(rows[r][c] for r in range(NR) for c in range(NC_chars)
                      if cols[r][c] != "pink")
    streams["nonpink"] = nonpink
    streams["nonpink_rev"] = nonpink[::-1]
    # "non-rainbow" = grey+white+blue+purple (exclude pink digits)
    streams["ORDER"] = ORDER
    streams["omitted"] = OMITTED
    streams["helix"] = HELIX
    streams["mask_nostars"] = "9vw049vw04"
    streams["post_alnum"] = "".join(ch for ch in post if ch.isalnum())
    streams["post_alnum_rev"] = streams["post_alnum"][::-1]
    # letter-only / digit-only of nonpink
    streams["nonpink_letters"] = "".join(ch for ch in nonpink if ch.isalpha())
    streams["nonpink_letters_rev"] = streams["nonpink_letters"][::-1]
    return streams

# ---------- fast Base58Check ----------
def b58_to_bytes(s: str) -> bytes | None:
    """Decode Base58 string to raw bytes (no checksum check)."""
    n = 0
    for ch in s:
        idx = BASE58.find(ch)
        if idx < 0:
            return None
        n = n * 58 + idx
    raw = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    pad = 0
    for ch in s:
        if ch == "1":
            pad += 1
        else:
            break
    return b"\x00" * pad + raw

def dsha_prefix4(payload: bytes) -> bytes:
    return hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]

def soft_token_ok(s: str) -> bool:
    """Prefer candidates where 9,v,w,4 each appear ≥2 (no literal 0 required)."""
    return all(s.count(ch) >= 2 for ch in "9vw4")

# ---------- Construction 1 ----------
def enumerate_fills(win: str, wset: set[str], prefixes: set[str] | None):
    """Yield filled strings. If prefixes set, restrict first char accordingly when
    position 0 is a wildcard; skip if fixed first char not in prefixes."""
    positions = [i for i, ch in enumerate(win) if ch in wset]
    w = len(positions)
    if not (1 <= w <= 3):
        return
    # fixed non-base58 (other than wildcards) → impossible
    for i, ch in enumerate(win):
        if ch not in wset and ch not in B58SET:
            return
    first = win[0]
    if prefixes is not None:
        if 0 not in positions:
            if first not in prefixes:
                return
            pref_choices = None  # first is fixed & ok
        else:
            pref_choices = [p for p in prefixes]  # try only WIF prefixes at pos 0
    else:
        pref_choices = None

    # build template parts
    # cartesian over wildcard positions
    if pref_choices is not None:
        # position 0 is a wildcard; fix it to WIF prefixes, other wildcards full 58
        other_pos = [p for p in positions if p != 0]
        other_alph = [BASE58] * len(other_pos)
        for p0 in pref_choices:
            if not other_pos:
                chars = list(win)
                chars[0] = p0
                yield "".join(chars)
            else:
                for combo in itertools.product(*other_alph):
                    chars = list(win)
                    chars[0] = p0
                    for pos, val in zip(other_pos, combo):
                        chars[pos] = val
                    yield "".join(chars)
    else:
        alph = [BASE58] * w
        for combo in itertools.product(*alph):
            chars = list(win)
            for pos, val in zip(positions, combo):
                chars[pos] = val
            yield "".join(chars)


def run_wildcard(streams: dict) -> dict:
    t0 = time.time()
    stats = {
        "streams_scanned": 0,
        "windows_total": 0,
        "windows_w1_3": 0,
        "windows_wif_shaped": 0,
        "fills_tried": 0,
        "checksum_valid": 0,
        "checksum_valid_soft_token": 0,
        "ec": 0,
        "payload_not_wif": 0,
        "dups": 0,
        "by_stream": {},
        "zero_only_fills": 0,
        "zero_only_cksum": 0,
        "zero_only_ec": 0,
    }
    seen_wif = set()
    seen_priv = set()
    hits = []
    cs_samples = []

    def try_wif(wif: str, tag: str, st_local: dict):
        if wif in seen_wif:
            stats["dups"] += 1
            return
        seen_wif.add(wif)
        raw = b58_to_bytes(wif)
        if raw is None or len(raw) < 5:
            return
        payload, chk = raw[:-4], raw[-4:]
        if dsha_prefix4(payload) != chk:
            return
        stats["checksum_valid"] += 1
        st_local["cksum"] += 1
        soft = soft_token_ok(wif)
        if soft:
            stats["checksum_valid_soft_token"] += 1
        if len(cs_samples) < 20:
            cs_samples.append({"tag": tag, "wif_len": len(wif), "prefix": wif[0],
                               "soft_token": soft, "payload_len": len(payload)})
        # WIF payload?
        if not payload or payload[0] != 0x80:
            stats["payload_not_wif"] += 1
            return
        if len(payload) == 34 and payload[-1] == 0x01:
            priv = payload[1:-1]
        elif len(payload) == 33:
            priv = payload[1:]
        else:
            stats["payload_not_wif"] += 1
            return
        if priv in seen_priv:
            stats["dups"] += 1
            return
        seen_priv.add(priv)
        if not (1 <= int.from_bytes(priv, "big") < N):
            return
        stats["ec"] += 1
        st_local["ec"] += 1
        if C.priv_matches(priv):
            hits.append(tag)
            fd = os.open(SOL, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "w") as f:
                f.write(C.priv_to_wif_c(priv) + "\n")
            os.chmod(SOL, 0o600)

    # Main pass: full wildcard set, WIF-prefix restricted
    for sname, S in streams.items():
        if len(S) < 51:
            continue
        stats["streams_scanned"] += 1
        st_local = {"windows": 0, "w1_3": 0, "wif_shaped": 0, "fills": 0, "cksum": 0, "ec": 0}
        for L, prefs in ((52, WIF_PREF_52), (51, WIF_PREF_51)):
            if len(S) < L:
                continue
            for i in range(len(S) - L + 1):
                win = S[i:i + L]
                stats["windows_total"] += 1
                st_local["windows"] += 1
                wcount = sum(1 for ch in win if ch in WILDCARDS_FULL)
                if not (1 <= wcount <= 3):
                    continue
                stats["windows_w1_3"] += 1
                st_local["w1_3"] += 1
                # quick skip if cannot be WIF-shaped
                first = win[0]
                if first not in prefs and first not in WILDCARDS_FULL:
                    continue
                stats["windows_wif_shaped"] += 1
                st_local["wif_shaped"] += 1
                for filled in enumerate_fills(win, WILDCARDS_FULL, prefs):
                    stats["fills_tried"] += 1
                    st_local["fills"] += 1
                    try_wif(filled, f"wc/{sname}/L{L}@{i}", st_local)
        stats["by_stream"][sname] = st_local

    # Narrower: only '0' as wildcard, still ≤3, WIF-prefix; also allow non-prefix for w=1
    for sname, S in streams.items():
        if len(S) < 51:
            continue
        for L, prefs in ((52, WIF_PREF_52), (51, WIF_PREF_51)):
            if len(S) < L:
                continue
            for i in range(len(S) - L + 1):
                win = S[i:i + L]
                wcount = sum(1 for ch in win if ch in WILDCARDS_ZERO)
                # also require that non-0 wildcards O/I/l are absent OR already valid B58 —
                # O/I/l are NOT in Base58, so if present the window can't be filled with only-0 wildcards
                if any(ch in "OIl" for ch in win):
                    continue
                if not (1 <= wcount <= 3):
                    continue
                first = win[0]
                use_prefs = prefs
                if first not in prefs and first not in WILDCARDS_ZERO:
                    continue
                for filled in enumerate_fills(win, WILDCARDS_ZERO, use_prefs):
                    stats["zero_only_fills"] += 1
                    before = stats["checksum_valid"]
                    before_ec = stats["ec"]
                    try_wif(filled, f"z0/{sname}/L{L}@{i}", {"cksum": 0, "ec": 0})
                    if stats["checksum_valid"] > before:
                        stats["zero_only_cksum"] += 1
                    if stats["ec"] > before_ec:
                        stats["zero_only_ec"] += 1

    # Also: w=1 windows without WIF-prefix filter (cheap) — any Base58Check
    for sname, S in streams.items():
        if len(S) < 51:
            continue
        for L in (52, 51):
            if len(S) < L:
                continue
            for i in range(len(S) - L + 1):
                win = S[i:i + L]
                positions = [j for j, ch in enumerate(win) if ch in WILDCARDS_FULL]
                if len(positions) != 1:
                    continue
                # skip if already covered as WIF-shaped (would be duplicated via seen_wif)
                first = win[0]
                prefs = WIF_PREF_52 if L == 52 else WIF_PREF_51
                if first in prefs or first in WILDCARDS_FULL:
                    continue  # already tried under WIF filter
                if any(ch not in WILDCARDS_FULL and ch not in B58SET for ch in win):
                    continue
                for filled in enumerate_fills(win, WILDCARDS_FULL, None):
                    stats["fills_tried"] += 1
                    try_wif(filled, f"wc1any/{sname}/L{L}@{i}", {"cksum": 0, "ec": 0})

    stats["elapsed_s"] = round(time.time() - t0, 2)
    return {
        "stats": stats,
        "hits": hits,
        "checksum_samples": cs_samples,
        "unique_wifs_seen": len(seen_wif),
        "unique_privs_ec": len(seen_priv),
    }


# ---------- Construction 2: textbook rainbow ----------
def to_x0_bytes(label: str, raw: bytes) -> list[tuple[str, bytes]]:
    """Produce starting 32-byte values: SHA256(raw), and raw padded/truncated if len==32."""
    outs = [(f"{label}/sha", C.sha256(raw))]
    if len(raw) == 32:
        outs.append((f"{label}/raw32", raw))
    # also interpret as int mod n → 32 bytes (for short ASCII)
    if 0 < len(raw) <= 64:
        n = int.from_bytes(raw, "big") % N
        if n != 0:
            outs.append((f"{label}/intmodn", n.to_bytes(32, "big")))
    return outs


def rainbow_chain(x0: bytes, L: int, offset_mode: str = "i",
                  colour_ids: list[int] | None = None) -> list[bytes]:
    """Convention A: x is 32-byte; h=SHA256(x); x_next = ((int(h)+off) mod n) as 32 bytes.
    Test every x including x0."""
    xs = [x0]
    x = x0
    for i in range(L):
        h = C.sha256(x)
        hi = int.from_bytes(h, "big")
        if offset_mode == "i":
            off = i
        elif offset_mode == "colour":
            off = colour_ids[i % len(colour_ids)]
        else:
            raise ValueError(offset_mode)
        nxt = (hi + off) % N
        if nxt == 0:
            nxt = 1  # avoid zero scalar; still deterministic
        x = nxt.to_bytes(32, "big")
        xs.append(x)
    return xs  # length L+1 (x0..xL)


def run_rainbow() -> dict:
    t0 = time.time()
    starts_raw = {
        "token": TOKEN.encode(),
        "mask": MASK.encode(),
        "address": ADDR.encode(),
        "helix": HELIX.encode(),
        "omitted": OMITTED.encode(),
        "mask_nostars": b"9vw049vw04",
        "post_para": post.split("\n")[0].encode(),
    }
    lengths = [20, 21, 25, 26, 36, 52, 525]
    # colour-id sequence from row-major grid (fixed, not invented)
    colour_order = ["white", "pink", "blue", "grey", "purple"]
    cmap = {c: i for i, c in enumerate(colour_order)}
    colour_seq = [cmap[cols[r][c]] for r in range(NR) for c in range(NC_chars)]
    assert len(colour_seq) == 1050

    seen = set()
    stats = {"starts": 0, "chains": 0, "digests": 0, "ec": 0, "dups": 0,
             "by_start": {}, "colour_variant_ec": 0}
    hits = []

    def check(tag: str, k: bytes, bucket: str):
        if k in seen:
            stats["dups"] += 1
            return
        seen.add(k)
        stats["digests"] += 1
        if not (1 <= int.from_bytes(k, "big") < N):
            return
        stats["ec"] += 1
        if bucket == "colour":
            stats["colour_variant_ec"] += 1
        if C.priv_matches(k):
            hits.append(tag)
            fd = os.open(SOL, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "w") as f:
                f.write(C.priv_to_wif_c(k) + "\n")
            os.chmod(SOL, 0o600)

    for sname, raw in starts_raw.items():
        st_local = {"x0_variants": 0, "ec": 0}
        x0s = to_x0_bytes(sname, raw)
        # dedupe x0 bytes
        uniq = []
        seen_x0 = set()
        for lab, xb in x0s:
            if xb not in seen_x0:
                seen_x0.add(xb)
                uniq.append((lab, xb))
        st_local["x0_variants"] = len(uniq)
        stats["starts"] += len(uniq)
        for lab, x0 in uniq:
            for L in lengths:
                # Convention A with offset = i
                stats["chains"] += 1
                xs = rainbow_chain(x0, L, "i")
                for idx, x in enumerate(xs):
                    before = stats["ec"]
                    check(f"rb/A/{lab}/L{L}/i{idx}", x, "i")
                    if stats["ec"] > before:
                        st_local["ec"] += 1
                # Colour-offset variant only for L <= 52 (keep budget)
                if L <= 52:
                    stats["chains"] += 1
                    xs = rainbow_chain(x0, L, "colour", colour_seq)
                    for idx, x in enumerate(xs):
                        before = stats["ec"]
                        check(f"rb/Acol/{lab}/L{L}/i{idx}", x, "colour")
                        if stats["ec"] > before:
                            st_local["ec"] += 1
        stats["by_start"][sname] = st_local

    # Also: start from SHA256 of each start as x0 already included; add dSHA as x0
    for sname, raw in list(starts_raw.items())[:5]:
        x0 = C.dsha(raw)
        for L in lengths:
            stats["chains"] += 1
            xs = rainbow_chain(x0, L, "i")
            for idx, x in enumerate(xs):
                check(f"rb/A/{sname}/dsha0/L{L}/i{idx}", x, "i")

    stats["elapsed_s"] = round(time.time() - t0, 2)
    stats["unique_scalars"] = len(seen)
    return {
        "convention": (
            "A: x is 32-byte; h=SHA256(x); x_{i+1}=((int(h)+offset) mod n) as 32-byte BE; "
            "test every x_i including x0. offset=i or colour_id[i] from row-major grid "
            "(white=0,pink=1,blue=2,grey=3,purple=4). Distinct from item 12 "
            "(hash→grid cell reduction via helix modulators)."
        ),
        "starts_raw": {k: (v.decode("utf-8", "replace") if k != "post_para"
                           else v.decode("utf-8", "replace")[:80] + "…")
                       for k, v in starts_raw.items()},
        "lengths": lengths,
        "stats": stats,
        "hits": hits,
    }


def main():
    # matcher sanity
    assert C.priv_matches(b"\x00" * 31 + b"\x01") is False
    streams = build_streams()
    stream_lens = {k: len(v) for k, v in streams.items()}
    print("streams:", stream_lens)
    print("=== Construction 1: wildcard Base58Fill ===", flush=True)
    c1 = run_wildcard(streams)
    print("C1 stats:", {k: c1["stats"][k] for k in
          ("streams_scanned", "windows_w1_3", "windows_wif_shaped", "fills_tried",
           "checksum_valid", "ec", "elapsed_s")}, flush=True)
    print("=== Construction 2: textbook rainbow (h+i) mod n ===", flush=True)
    c2 = run_rainbow()
    print("C2 stats:", c2["stats"], flush=True)
    out = {
        "purpose": (
            "research verification vs published compressed pubkey/HASH160 of "
            "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v; not wallet recovery"
        ),
        "policy": (
            "Author 2026-11-21 admitted some statements may be technically not correct; "
            "stop hunting literal ASCII 0 inside Base58Check-valid WIF; 0/O/I/l are wildcards"
        ),
        "stream_lens": stream_lens,
        "construction1_wildcard": c1,
        "construction2_rainbow": c2,
        "note_item12": (
            "Exhausted item 12 was hash→grid-cell reduction (helix modulators, pair/letter/digit "
            "reduce). This rainbow uses R_i(h)=(int(h)+i) mod n on secp256k1 order — different family."
        ),
        "SOLUTION": os.path.exists(SOL),
    }
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1)
    print("wrote", OUT)
    print("hits C1:", c1["hits"], "C2:", c2["hits"], "SOLUTION:", out["SOLUTION"])


if __name__ == "__main__":
    main()
