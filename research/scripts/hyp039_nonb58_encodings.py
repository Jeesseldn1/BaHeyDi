#!/usr/bin/env python3
"""HYP-039: non-Base58 encodings for the mask / grid reads ("0 appears as is" + solver1998 base36 joke).

If the private key is encoded in base36 / base62 / hex / decimal (or is a brainwallet of a
face-value grid string), the literal digit 0 can sit in the string without conflicting with
Base58. Decode each candidate to an integer, take it as a 256-bit private key (BE and LE;
zero-pad short encodings to 32 bytes as a note), derive compressed/uncompressed address via
common_gf.priv_matches, and also try sha256 / dsha of the string as the key.

Encodings:
  B36  : 0-9A-Z case-insensitive
  B62A : 0-9A-Za-z
  B62a : 0-9a-zA-Z
  HEX  : 0-9A-Fa-f only (skip non-hex chars for "hex-valid parts"; also try contiguous hex runs)
  DEC  : digits only
  BW   : sha256(string) / dsha(string) as key (covers brainwallet framing)

Candidates:
  (a) 36-windows from face-value streams (SG / SL / SD, RM / CM) that contain 9vw04 (case-insens,
      O==0) at offsets 6 and 31 (mask-shaped), and any single-token window with the token at 6.
  (b) every 36-window of those streams, case variants ALL/lower/upper/as-is, capped.
  (c) full row strings and column strings; also truncated/padded to lengths 36, 50, 51, 52.

Offline. Hits -> SOLUTION.txt (0600). Never prints key material.
"""
from __future__ import annotations
import itertools, json, os, re, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, "/workspace/gemfinder/tools")
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon
from coincurve import PrivateKey

ROOT = Path("/workspace/gemfinder")
SOLUTION = ROOT / "SOLUTION.txt"
OUT = ROOT / "research/legend_2026-12-11"
OUT.mkdir(exist_ok=True)
N = C.N_ORDER
NR, NC = 21, 25
LETTERS = canon.letters()
DIGITS = canon.digits()
MASK36 = "******9vw04********************9vw04"
TOKEN = "9vw04"

ALPH = {
    "B36": "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "B62A": "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
    "B62a": "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
}
WRITE = True
HITS: list = []
seen_scalar: set = set()
EC = 0
COUNTS = {k: 0 for k in ("cand_strings", "decode_ok", "ec_unique", "bw_keys", "mask_shaped", "short_padded")}

def write_sol(kind, material, tag):
    if not WRITE:
        HITS.append({"kind": kind, "tag": tag, "selftest": True}); return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n"); f.write(f"kind={kind}\ntag={tag}\naddr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600); HITS.append({"kind": kind, "tag": tag})

def ec_int(v: int, tag: str) -> bool:
    global EC
    v %= N
    if v == 0: return False
    k = v.to_bytes(32, "big")
    if k in seen_scalar: return False
    seen_scalar.add(k); EC += 1; COUNTS["ec_unique"] += 1
    if C.priv_matches(k):
        write_sol("priv32hex", k.hex(), tag); return True
    return False

def decode_base(s: str, alphabet: str, casefold: bool = False) -> int | None:
    if casefold:
        s = s.upper(); alphabet = alphabet.upper()
        # for B36: alphabet is already upper; for others, casefold only when called that way
    idx = {ch: i for i, ch in enumerate(alphabet)}
    n = 0; base = len(alphabet)
    for ch in s:
        if ch not in idx: return None
        n = n * base + idx[ch]
    return n

def try_scalar(n: int | None, tag: str, nbits_note: int | None = None):
    if n is None or n <= 0: return
    COUNTS["decode_ok"] += 1
    # full int as BE / LE (pad/truncate to 32 bytes)
    raw = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    if len(raw) < 32:
        COUNTS["short_padded"] += 1
        # leading-pad zeros (n as the high bits of a 256-bit key)
        padded = raw.rjust(32, b"\x00")
        ec_int(int.from_bytes(padded, "big"), tag + "|BE32pad")
        # trailing-pad zeros (n as the low bits)
        padded_lo = raw.ljust(32, b"\x00")
        ec_int(int.from_bytes(padded_lo, "big"), tag + "|BE32padlo")
        # also LE pad
        ec_int(int.from_bytes(padded[::-1], "big"), tag + "|LErevpad")
    elif len(raw) == 32:
        ec_int(int.from_bytes(raw, "big"), tag + "|BE32")
        ec_int(int.from_bytes(raw[::-1], "big"), tag + "|LE32")
    else:
        # take first 32 / last 32
        ec_int(int.from_bytes(raw[:32], "big"), tag + "|BE32head")
        ec_int(int.from_bytes(raw[-32:], "big"), tag + "|BE32tail")
        ec_int(int.from_bytes(raw[:32][::-1], "big"), tag + "|LE32head")
    # also raw mod n already covered by ec_int

def try_encodings(s: str, tag: str):
    COUNTS["cand_strings"] += 1
    # B36 case-insensitive
    n = decode_base(s, ALPH["B36"], casefold=True)
    try_scalar(n, tag + "|B36")
    # B62 both orders (case-sensitive)
    for name in ("B62A", "B62a"):
        n = decode_base(s, ALPH[name], casefold=False)
        try_scalar(n, tag + f"|{name}")
    # HEX: whole string if hex-valid; else contiguous hex runs of length >= 8
    if re.fullmatch(r"[0-9A-Fa-f]+", s) and len(s) >= 8:
        try:
            n = int(s, 16); try_scalar(n, tag + "|HEX")
        except ValueError: pass
    else:
        for m in re.finditer(r"[0-9A-Fa-f]{8,}", s):
            try:
                n = int(m.group(0), 16); try_scalar(n, tag + f"|HEXrun{m.start()}")
            except ValueError: pass
    # DEC: digits only extracted
    dig = re.sub(r"\D", "", s)
    if len(dig) >= 8:
        try:
            n = int(dig, 10); try_scalar(n, tag + "|DEC")
        except ValueError: pass
    # Brainwallet
    b = s.encode("utf-8")
    COUNTS["bw_keys"] += 4
    ec_int(int.from_bytes(C.sha256(b), "big"), tag + "|sha")
    ec_int(int.from_bytes(C.dsha(b), "big"), tag + "|dsha")
    if s != s.lower():
        bl = s.lower().encode(); COUNTS["bw_keys"] += 2
        ec_int(int.from_bytes(C.sha256(bl), "big"), tag + "|shaL")
        ec_int(int.from_bytes(C.dsha(bl), "big"), tag + "|dshaL")
    if s != s.upper():
        bu = s.upper().encode(); COUNTS["bw_keys"] += 2
        ec_int(int.from_bytes(C.sha256(bu), "big"), tag + "|shaU")
        ec_int(int.from_bytes(C.dsha(bu), "big"), tag + "|dshaU")

def case_variants(s: str):
    yield "asis", s
    lo = s.lower(); up = s.upper()
    if lo != s: yield "lower", lo
    if up != s: yield "upper", up

# ---------- streams ----------
def stream_sg_rm():
    return "".join(LETTERS[r][c] + str(DIGITS[r][c]) for r in range(NR) for c in range(NC))
def stream_sg_cm():
    return "".join(LETTERS[r][c] + str(DIGITS[r][c]) for c in range(NC) for r in range(NR))
def stream_sl_rm():
    return "".join(LETTERS[r][c] for r in range(NR) for c in range(NC))
def stream_sl_cm():
    return "".join(LETTERS[r][c] for c in range(NC) for r in range(NR))
def stream_sd_rm():
    return "".join(str(DIGITS[r][c]) for r in range(NR) for c in range(NC))
def stream_sd_cm():
    return "".join(str(DIGITS[r][c]) for c in range(NC) for r in range(NR))

STREAMS = {
    "SG_RM": stream_sg_rm, "SG_CM": stream_sg_cm,
    "SL_RM": stream_sl_rm, "SL_CM": stream_sl_cm,
    "SD_RM": stream_sd_rm, "SD_CM": stream_sd_cm,
}

def canon_tok(s): return s.upper().replace("O", "0")

def mask_shaped_windows(s: str):
    """36-windows with 9VW04 (O==0) at offsets 6 and 31."""
    cu = canon_tok(s); out = []
    for i in range(0, len(cu) - 35):
        if cu[i + 6:i + 11] == "9VW04" and cu[i + 31:i + 36] == "9VW04":
            out.append(i)
    return out

def single_token_at6(s: str):
    cu = canon_tok(s); out = []
    for i in range(0, len(cu) - 35):
        if cu[i + 6:i + 11] == "9VW04":
            out.append(i)
    return out

# Cap for (b) every-36-window: take every Nth window to stay under minutes
CAP_EVERY_36 = 8000  # across all streams/cases

if __name__ == "__main__":
    t0 = time.time()
    # ---------- self-test ----------
    WRITE = False
    planted = C.dsha(b"hyp039-nonb58-selftest")
    _real = (C.TARGET_PUB, C.TARGET_HASH160)
    pk = PrivateKey(planted)
    C.TARGET_PUB = pk.public_key.format(compressed=True)
    C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
    st = {}
    # plant a base36-encodable integer that equals the planted key
    n_plant = int.from_bytes(planted, "big")
    # encode planted as B36 string
    def to_b36(n):
        a = ALPH["B36"]; out = []
        if n == 0: return "0"
        while n: n, r = divmod(n, 36); out.append(a[r])
        return "".join(reversed(out))
    s_plant = to_b36(n_plant)
    before = len(HITS); try_encodings(s_plant, "plant")
    st["b36_planted_detected"] = len(HITS) > before
    # brainwallet
    seen_scalar.clear(); before = len(HITS)
    try_encodings("hyp039-bw-plant", "bw")  # not planted -> must not hit on bw of this
    # plant via sha256 of a known string
    plain = "hyp039-plain"
    pk2 = PrivateKey(C.sha256(plain.encode()))
    C.TARGET_PUB = pk2.public_key.format(compressed=True)
    C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
    seen_scalar.clear(); before = len(HITS); try_encodings(plain, "bw2")
    st["bw_detected"] = len(HITS) > before
    # mask-shaped detector
    fake = "AAAAAA9vw04AAAAAAAAAAAAAAAAAAAA9vw04"
    st["mask_shaped_detect"] = mask_shaped_windows(fake) == [0]
    st["mask_shaped_neg"] = mask_shaped_windows("AAAAAA9vw04AAAAAAAAAAAAAAAAAAAAXXXXX") == []
    # B36 of short string pads
    seen_scalar.clear()
    C.TARGET_PUB, C.TARGET_HASH160 = _real
    HITS.clear(); seen_scalar.clear(); EC = 0
    for k in COUNTS: COUNTS[k] = 0
    WRITE = True
    ok = all(st.values()); print("SELF-TEST", "PASS" if ok else "FAIL", json.dumps(st))
    if not ok: sys.exit(1)

    # ---------- (c) rows / columns first (small) ----------
    for r in range(NR):
        row_sg = "".join(LETTERS[r][c] + str(DIGITS[r][c]) for c in range(NC))  # 50
        row_sl = "".join(LETTERS[r][c] for c in range(NC))  # 25
        row_sd = "".join(str(DIGITS[r][c]) for c in range(NC))  # 25
        for name, s in (("rowSG", row_sg), ("rowSL", row_sl), ("rowSD", row_sd)):
            for L in (36, 50, 51, 52, len(s)):
                if L > len(s):
                    # pad with zeros (literal '0') for encodings that need length
                    ss = s + "0" * (L - len(s))
                else:
                    ss = s[:L]
                for cv, sv in case_variants(ss):
                    try_encodings(sv, f"{name}{r}|L{L}|{cv}")
    for c in range(NC):
        col_sg = "".join(LETTERS[r][c] + str(DIGITS[r][c]) for r in range(NR))  # 42
        col_sl = "".join(LETTERS[r][c] for r in range(NR))  # 21
        col_sd = "".join(str(DIGITS[r][c]) for r in range(NR))  # 21
        for name, s in (("colSG", col_sg), ("colSL", col_sl), ("colSD", col_sd)):
            for L in (36, 50, 51, 52, len(s)):
                if L > len(s):
                    ss = s + "0" * (L - len(s))
                else:
                    ss = s[:L]
                for cv, sv in case_variants(ss):
                    try_encodings(sv, f"{name}{c}|L{L}|{cv}")

    # ---------- (a)(b) stream windows ----------
    every36_seen = 0
    for sname, fn in STREAMS.items():
        s = fn()
        # (a) mask-shaped
        for i in mask_shaped_windows(s):
            COUNTS["mask_shaped"] += 1
            w = s[i:i + 36]
            for cv, sv in case_variants(w):
                try_encodings(sv, f"{sname}|mask|{i}|{cv}")
        # also single-token-at-6 windows (weaker)
        for i in single_token_at6(s):
            w = s[i:i + 36]
            for cv, sv in case_variants(w):
                try_encodings(sv, f"{sname}|tok6|{i}|{cv}")
        # (b) every 36-window, capped
        n_wins = max(0, len(s) - 35)
        step = 1
        if n_wins > CAP_EVERY_36 // max(1, len(STREAMS)):
            step = max(1, n_wins // (CAP_EVERY_36 // max(1, len(STREAMS))))
        for i in range(0, n_wins, step):
            if every36_seen >= CAP_EVERY_36: break
            w = s[i:i + 36]
            every36_seen += 1
            # as-is + lower only (upper redundant with B36 casefold); skip digits-only upper/lower
            for cv, sv in case_variants(w):
                if cv == "upper" and sname.startswith("SD"): continue
                try_encodings(sv, f"{sname}|w36|{i}|{cv}")
        # also the whole stream (and truncations)
        for L in (36, 50, 51, 52, len(s)):
            ss = s[:L] if L <= len(s) else s + "0" * (L - len(s))
            for cv, sv in case_variants(ss):
                try_encodings(sv, f"{sname}|full{L}|{cv}")

    # literal mask itself and token
    for cv, sv in case_variants(MASK36.replace("*", "0")):  # fill * with 0 (literal)
        try_encodings(sv, f"mask_fill0|{cv}")
    for cv, sv in case_variants(MASK36.replace("*", "A")):
        try_encodings(sv, f"mask_fillA|{cv}")
    for cv, sv in case_variants(TOKEN):
        try_encodings(sv, f"token|{cv}")
    # missing-letter string
    ORDER = canon.order()
    MISS = "".join(ORDER[(25 - r) % 26] for r in range(21))
    for cv, sv in case_variants(MISS):
        try_encodings(sv, f"missing|{cv}")

    sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
    res = {
        "hyp": "HYP-039",
        "title": "Non-Base58 encodings (base36/62/hex/decimal/brainwallet) for mask & face-value grid reads",
        "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
        "offline": True,
        "self_test": st,
        "encodings": list(ALPH) + ["HEX", "DEC", "BW_sha256", "BW_dsha"],
        "note_36_base36_bits": "36 base36 chars ~= 186 bits; short encodings tested as high/low 256-bit pads",
        "counts": COUNTS,
        "ec_unique": EC,
        "hits": len(HITS),
        "hit_tags": HITS,
        "solution_file_nonempty": sol,
        "every36_windows_sampled": every36_seen,
        "seconds": round(time.time() - t0, 1),
        "verdict": "HIT" if sol else "MISS",
    }
    (OUT / "hyp039_nonb58_encodings.json").write_text(json.dumps(res, indent=2) + "\n")
    print(json.dumps({k: res[k] for k in ("counts", "ec_unique", "hits", "every36_windows_sampled", "solution_file_nonempty", "seconds", "verdict", "note_36_base36_bits")}, indent=2))
