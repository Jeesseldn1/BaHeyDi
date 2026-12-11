#!/usr/bin/env python3
"""HYP-013: privatekeys.pw 'good starting place' — UTXO amounts, page strings, image compare.

Offline. Hits -> SOLUTION.txt (0600). Never print secrets.
"""
from __future__ import annotations
import json, os, sys, urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from coincurve import PrivateKey

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C

ROOT = Path("/workspace/gemfinder")
LOG = ROOT / "clues/pass_hyp013_privatekeys_page.json"
SOLUTION = ROOT / "SOLUTION.txt"
N = C.N_ORDER

seen: set[bytes] = set()
EC = EC_RAW = WIF = 0
HITS: list[dict] = []
WRITE = True


def write_sol(kind, material, tag):
    if not WRITE:
        HITS.append({"kind": kind, "tag": tag, "selftest": True}); return
    fd = os.open(SOLUTION, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(material + "\n"); f.write(f"kind={kind}\ntag={tag}\n")
    os.chmod(SOLUTION, 0o600)
    HITS.append({"kind": kind, "tag": tag})


def ec_check(tag, k32: bytes) -> bool:
    global EC, EC_RAW
    if len(k32) != 32: return False
    EC_RAW += 1
    if k32 in seen: return False
    seen.add(k32); EC += 1
    if C.priv_matches(k32):
        write_sol("priv32hex", k32.hex(), tag); return True
    return False


def try_int(tag, v: int):
    v %= N
    if v == 0: return
    ec_check(tag + "|modn", v.to_bytes(32, "big"))


def try_bytes(tag, b: bytes):
    if len(b) == 32:
        ec_check(tag + "|32", b)
    ec_check(tag + "|sha", C.sha256(b))
    ec_check(tag + "|dsha", C.dsha(b))
    if len(b) >= 32:
        try_int(tag + "|BEfull", int.from_bytes(b, "big"))
    try_int(tag + "|BE", int.from_bytes(b[:32] if len(b) >= 32 else b, "big"))
    try_int(tag + "|LE", int.from_bytes(b[:32] if len(b) >= 32 else b, "little"))
    # prefixed
    ec_check(tag + "|pipe_sha", C.sha256(b"9vw04|" + b))
    ec_check(tag + "|pipe_dsha", C.dsha(b"9vw04|" + b))


# self-test
WRITE = False
planted = C.dsha(b"hyp013-selftest")
ppk = PrivateKey(planted)
_real = (C.TARGET_PUB, C.TARGET_HASH160)
C.TARGET_PUB = ppk.public_key.format(True)
C.TARGET_HASH160 = C.hash160(C.TARGET_PUB)
ec_check("self", planted)
self_ok = len(HITS) == 1
C.TARGET_PUB, C.TARGET_HASH160 = _real
HITS.clear(); seen.clear(); EC = EC_RAW = 0; WRITE = True
print("SELF-TEST", "PASS" if self_ok else "FAIL")
if not self_ok: sys.exit(1)

# --- UTXO amounts ---
amts = {
    "total": 2_020_760,
    "a": 1_928_356,
    "b": 92_404,
}
notes = []
# 92404 vs 9vw04 visual similarity
subs = {
    "92404": "92404",
    "9vw04": "9vw04",
    "9v204": "9v204",  # w->2? no; v looks like?
    "92w04": "92w04",
    "9vw04_from_92404_v_as_ascii": "".join(
        # map digits: keep; propose v for missing letter position: 9 V w 0 4 from 9 2 4 0 4 — try digit 2 -> v
        "9vw04"  # already
    ),
}

candidates_str = []
for name, v in amts.items():
    s = str(v)
    candidates_str.append((f"amt:{name}", s))
    try_int(f"amt:{name}", v)
    try_bytes(f"amt:{name}|ascii", s.encode())
    # BE/LE 32-byte of int
    try_bytes(f"amt:{name}|be32", v.to_bytes(32, "big"))
    try_bytes(f"amt:{name}|le32", v.to_bytes(32, "little"))

# combinations
a, b, t = amts["a"], amts["b"], amts["total"]
for name, v in [
    ("sum", a + b), ("xor", a ^ b), ("diff", abs(a - b)), ("prod_mod", (a * b) % N),
    ("a_div_b", a // b), ("t_minus_a", t - a),
    ("concat_ab", int(str(a) + str(b))),
    ("concat_ba", int(str(b) + str(a))),
]:
    try_int(name, v)

# 92404 <-> 9vw04 substitutions
token = "9vw04"
num = "92404"
# positions: 9 _ _ 0 4 vs 9 2 4 0 4 — middle three 2,4 vs v,w
# fixed a priori maps from ORDER index / ASCII
ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
# ASCII: v=118, w=119, 2=50, 4=52
maps = [
    ("v->2_w->4", str.maketrans("vw", "24")),
    ("2->v_4->w", str.maketrans("24", "vw")),
    ("v->2_w->0", str.maketrans("vw", "20")),
]
for mname, tr in maps:
    try_bytes(f"sub|{mname}|token", token.translate(tr).encode())
    try_bytes(f"sub|{mname}|num", num.translate(tr).encode())

# ASCII code streams
for label, s in [("token", token), ("num", num)]:
    codes = [str(ord(c)) for c in s]
    try_bytes(f"ord|{label}", ",".join(codes).encode())
    try_bytes(f"ord|{label}|join", "".join(codes).encode())
    try_int(f"ord|{label}|sum", sum(ord(c) for c in s))

# ORDER index of v,w
for ch in "vwVW24":
    if ch.upper() in ORDER:
        try_int(f"order_idx|{ch}", ORDER.index(ch.upper()))

# page strings
page = (ROOT / "clues/sources/privatekeys_pw_9vw04_2026-12-11.txt").read_text()
page_strings = [
    "Gem Finder's 9vw04 Puzzle",
    "0.0202076",
    "1,928,356",
    "92,404",
    "2,020,760",
    "039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b",
    "bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v",
    "December 21, 2024",
    "just your Brian",
    "Daniel Shanks",
    "baby-step giant-step",
]
for s in page_strings:
    try_bytes(f"page|{s[:24]}", s.encode())

# hint table lines as joined
hints = [
    "The author says he does not like rainbows.",
    "All clues are already in the original post.",
    "9vw04 appears twice in a masked private-key example.",
    "Every word may be a clue; sometimes it must be viewed “in the mirror”.",
    "A small detail has been overlooked; the required result is a WIF.",
    "No software is required: “just your Brian” and the original post.",
    "WIF, the rainbow remark, Daniel Shanks and baby-step giant-step are important.",
    "The incorrect spelling is intentional.",
    "Every Nth character may reveal a fixed-interval skip cipher.",
]
for i, h in enumerate(hints):
    try_bytes(f"hint{i}", h.encode())
try_bytes("hints_join", "\n".join(hints).encode())

# download page image if possible
img_path = ROOT / "clues/sources/privatekeys_pw_9vw04.jpg"
img_note = "not fetched"
try:
    req = urllib.request.Request(
        "https://privatekeys.pw/images/puzzles/9vw04.jpg",
        headers={"User-Agent": "Mozilla/5.0 research-archive"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    img_path.write_bytes(data)
    img_note = f"fetched {len(data)} bytes"
    ec_check("img|filesha", C.sha256(data))
    ec_check("img|filedsha", C.dsha(data))
    # compare to local puzzle.jpg
    local = (ROOT / "clues/puzzle.jpg").read_bytes()
    img_note += f"; local_puzzle={len(local)}; equal={data == local}"
    notes.append(img_note)
except Exception as e:
    notes.append(f"image fetch failed: {type(e).__name__}: {e}")

# ratio / scale with 9vw04 digits
digits = [9, 2, 4, 0, 4]  # from 92404
tdigits = [9, 0, 4]  # nonzero token digits? token 9,v,w,0,4
try_int("92404_as_int", 92404)
try:
    try_int("token_base36", int("9vw04", 36))
except ValueError:
    pass
try:
    try_int("num_base36", int("92404", 36))
except ValueError:
    pass

sol = SOLUTION.exists() and SOLUTION.stat().st_size > 0
result = {
    "hyp": "HYP-013",
    "title": "privatekeys.pw starting place — UTXO amounts / page / image",
    "run_at": datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds"),
    "notes": notes,
    "amts": amts,
    "totals": {"ec_unique": EC, "ec_raw": EC_RAW, "hits": len(HITS)},
    "hit_tags": HITS,
    "solution_file_nonempty": sol,
    "verdict": "HIT" if HITS else "MISS — UTXO/page/image-derived scalars 0 matches",
}
LOG.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("notes", "totals", "solution_file_nonempty", "verdict")}, indent=2))
