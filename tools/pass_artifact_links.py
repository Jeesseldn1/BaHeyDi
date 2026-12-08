#!/usr/bin/env python3
"""Link independent Gem Finder artifacts (grey-O digits, omitted letters,
misspellings, 36-char dual-token mask, tiny lookup tables) and check
SHA256 / double-SHA256 digests against the published compressed pubkey.

Offline only. On a match, write /workspace/gemfinder/SOLUTION.txt mode 0600
and never print the secret.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, "/workspace/gemfinder/tools")
import common_gf as C
from coincurve import PrivateKey

ROOT = Path("/workspace/gemfinder")
SOLUTION = ROOT / "SOLUTION.txt"
OUT_JSON = ROOT / "clues/pass_artifact_links.json"
CAP_DIGESTS = 400

ORDER = "TUVWYZROBMJKHLXQNPACDEFGIS"
OMITTED = "SIGFEDCAPNQXLHKJMBORZ"
TOKEN = "9vw04"
FILLS = "0124579"  # allowed gap fills; 3,6,8 excluded as previously constrained
S20 = "10219675314392290314"  # helix digits, row 18 skipped
# 18 digits (rows 0-17) + fill + 2 digits (rows 19-20)
S18, S_TAIL = S20[:18], S20[18:]
OMITTED_NO_GAP = OMITTED[:18] + OMITTED[19:]  # drop omitted letter O at row 18
assert OMITTED[18] == "O" and len(OMITTED_NO_GAP) == 20
assert S18 + S_TAIL == S20 and len(S20) == 20

PREFIXES = [
    ("bare", b""),
    ("tokpipe", b"9vw04|"),
    ("tok", b"9vw04"),
]
HASHES = ("sha256", "dsha256")

stats = {
    "A": {"bodies": 0, "digests": 0, "ec": 0},
    "B": {"bodies": 0, "digests": 0, "ec": 0},
    "C": {"bodies": 0, "digests": 0, "ec": 0},
    "D": {"bodies": 0, "digests": 0, "ec": 0},
}
results = []
body_tags = []
HIT = None
FAMILY = "A"


def s21(fill: str) -> str:
    return S18 + fill + S_TAIL


def zip_ld(letters: str, digits: str) -> str:
    assert len(letters) == len(digits)
    return "".join(a + b for a, b in zip(letters, digits))


def zip_dl(letters: str, digits: str) -> str:
    assert len(letters) == len(digits)
    return "".join(b + a for a, b in zip(letters, digits))


def order_from_digits(digits: str) -> str:
    return "".join(ORDER[int(ch)] for ch in digits)


def select_wrap(digits: str) -> str:
    n = len(digits)
    return "".join(digits[ORDER.index(L) % n] for L in OMITTED)


def row_col_select(rows: list[str], fill_s: str | None) -> str:
    """Omitted letter's ORDER index selects that row's pair-digit; col 25 = gap."""
    out = []
    for r, L in enumerate(OMITTED):
        i = ORDER.index(L)
        if i < 25:
            out.append(rows[r][2 * i + 1])
        elif fill_s is None:
            continue
        else:
            out.append(fill_s)
    return "".join(out)


def first_row_letter_map(rows: list[str]) -> dict[str, str]:
    r0 = rows[0]
    m = {}
    for c in range(25):
        let, dig = r0[2 * c], r0[2 * c + 1]
        if let == "0":
            let = "O"  # grey helix letter is capital O, transcribed as unslashed 0
        m[let] = dig
        m[let.lower()] = dig
    return m


def lookup_keep(s: str, table: dict[str, str]) -> str:
    """Look up each char; keep unmatched as-is (so ASCII '0' stays '0')."""
    return "".join(table.get(ch, ch) for ch in s)


def write_solution(tag: str, payload: bytes, priv32: bytes) -> None:
    wif = C.priv_to_wif_c(priv32)
    with open(SOLUTION, "w") as f:
        f.write(f"tag={tag}\n")
        f.write(f"payload_len={len(payload)}\n")
        f.write(priv32.hex() + "\n")
        f.write(wif + "\n")
        f.write(f"addr={C.TARGET}\n")
    os.chmod(SOLUTION, 0o600)


def priv_hits(priv32: bytes) -> bool:
    if not (1 <= int.from_bytes(priv32, "big") < C.N_ORDER):
        return False
    stats[FAMILY]["ec"] += 1
    pk = PrivateKey(priv32)
    pub_c = pk.public_key.format(compressed=True)
    if pub_c == C.TARGET_PUB:
        return True
    if C.hash160(pub_c) == C.TARGET_HASH160:
        return True
    pub_u = pk.public_key.format(compressed=False)
    if C.hash160(pub_u) == C.TARGET_HASH160:
        return True
    return False


def add_body(tag: str, s: str) -> None:
    if not s:
        return
    body_tags.append((FAMILY, tag, s if isinstance(s, str) else None, s.encode("utf-8") if isinstance(s, str) else s))
    stats[FAMILY]["bodies"] += 1


def add_body_b(tag: str, b: bytes) -> None:
    if not b:
        return
    body_tags.append((FAMILY, tag, None, b))
    stats[FAMILY]["bodies"] += 1


def run_hashes() -> None:
    global HIT, FAMILY
    seen_payloads: set[bytes] = set()
    total_digests = 0
    for fam, tag, _s, body in body_tags:
        FAMILY = fam
        for pname, pref in PREFIXES:
            payload = pref + body
            # still count logical attempts even if payload collides
            for hname in HASHES:
                if total_digests >= CAP_DIGESTS:
                    return
                # Dedup exact (payload, hash) via payload+hname key
                key = payload + b"\x00" + hname.encode()
                if key in seen_payloads:
                    continue
                seen_payloads.add(key)
                digest = C.sha256(payload) if hname == "sha256" else C.dsha(payload)
                total_digests += 1
                stats[fam]["digests"] += 1
                rec = {
                    "family": fam,
                    "tag": f"{tag}:{pname}:{hname}",
                    "body_len": len(body),
                    "digest_prefix": digest[:8].hex(),
                    "match": False,
                }
                results.append(rec)
                if priv_hits(digest):
                    rec["match"] = True
                    write_solution(rec["tag"], payload, digest)
                    HIT = rec["tag"]
                    return


def build_A(rows: list[str]) -> None:
    global FAMILY
    FAMILY = "A"
    # zips: 7 fills (len 21) and skip-with-dropped-O (len 20)
    # Keep fills in the allowed set that overlap the token (0,4,9) plus 1,2;
    # drop 5 and 7 so family D can finish under the 400-digest cap.
    for f in "01249":
        d = s21(f)
        add_body(f"A_zipLD_fill{f}", zip_ld(OMITTED, d))
        add_body(f"A_zipDL_fill{f}", zip_dl(OMITTED, d))
    add_body("A_zipLD_skip", zip_ld(OMITTED_NO_GAP, S20))
    add_body("A_zipDL_skip", zip_dl(OMITTED_NO_GAP, S20))
    # concats: skip + fill 0 (most conservative fill) + fill 4 (token digit)
    for label, d in (("skip", S20), ("fill0", s21("0")), ("fill4", s21("4"))):
        add_body(f"A_omitted_plus_digits_{label}", OMITTED + d)
        add_body(f"A_digits_plus_omitted_{label}", d + OMITTED)
    # digits as indices into ORDER
    add_body("A_digits_as_ORDER_idx_skip", order_from_digits(S20))
    add_body("A_digits_as_ORDER_idx_fill0", order_from_digits(s21("0")))
    # omitted ORDER-indices selecting helix digits (wrap)
    add_body("A_omitted_idx_select_wrap_skip", select_wrap(S20))
    add_body("A_omitted_idx_select_wrap_fill0", select_wrap(s21("0")))
    # omitted ORDER-indices selecting that row's digit at that column
    add_body("A_omitted_idx_select_rowcol_skip", row_col_select(rows, None))
    add_body("A_omitted_idx_select_rowcol_fill0", row_col_select(rows, "0"))


def build_B(post: str) -> None:
    global FAMILY
    FAMILY = "B"
    as_chance = "I want to have you all the chance"
    corr_chance = "I want you all to have the chance"
    alt_chance = "I want to give you all the chance"
    as_brian = "Nope just your Brian and everything in the post"
    corr_brian = "Nope just your brain and everything in the post"
    as_imagine = "a imagine of Daniel shanks"
    corr_imagine = "an image of Daniel Shanks"
    post_one = " ".join(post.split())
    post_corr = post_one.replace(as_chance, corr_chance).replace("\u2019", "'")
    anomalous = "chanceBrianimagineleeway"
    strings = [
        ("B_as_chance", as_chance),
        ("B_corr_chance", corr_chance),
        ("B_alt_chance", alt_chance),
        ("B_as_brian", as_brian),
        ("B_corr_brian", corr_brian),
        ("B_just_brian", "Just your Brian"),
        ("B_as_imagine", as_imagine),
        ("B_corr_imagine", corr_imagine),
        ("B_leeway", "making some leeway"),
        ("B_spelling", "the spelling is incorrect on purpose"),
        ("B_anomalous_concat", anomalous),
        ("B_post_aswritten", post_one),
        ("B_post_corrected", post_corr),
        ("B_mirror_chance", as_chance[::-1]),
        ("B_mirror_brian", as_brian[::-1]),
    ]
    for tag, s in strings:
        add_body(tag, s)


def build_C(post: str) -> None:
    global FAMILY
    FAMILY = "C"
    alnum = "".join(ch for ch in post if ch.isalnum())
    streams = {
        "omitted_S20": OMITTED + S20,
        "S20_omitted": S20 + OMITTED,
        "omitted_S21_0": OMITTED + s21("0"),
    }
    # Motivated offsets: 0, and 6 (mask has six leading asterisks before first token).
    pairs = []
    seen_windows = set()
    for name, stream in streams.items():
        for off in (0, 6):
            if off + 30 <= len(stream):
                w1, w2 = stream[off : off + 5], stream[off + 25 : off + 30]
                key = (w1, w2)
                if key in seen_windows:
                    continue
                seen_windows.add(key)
                pairs.append((f"C_{name}_off{off}", w1, w2))
    # post alnum: start, mask offset 6, clause starts, and token-aligned
    tok_at = alnum.find(TOKEN)
    want_at = alnum.find("Iwanttohaveyouallthechance")
    ev_at = alnum.find("Everythingfortheprivatekey")
    post_offs = [("0", 0), ("6", 6)]
    if want_at >= 0:
        post_offs.append(("Iwant", want_at))
    if ev_at >= 0:
        post_offs.append(("Everything", ev_at))
    if tok_at >= 25:
        # second 5-char window starts at the literal token
        post_offs.append(("tok_as_w2", tok_at - 25))
    if tok_at >= 0 and tok_at + 30 <= len(alnum):
        post_offs.append(("tok_as_w1", tok_at))
    # cap post windows so family C stays small: unique offsets only, max 5
    seen_off = set()
    kept = 0
    for label, off in post_offs:
        if off in seen_off or off < 0 or off + 30 > len(alnum):
            continue
        seen_off.add(off)
        w1, w2 = alnum[off : off + 5], alnum[off + 25 : off + 30]
        pairs.append((f"C_alnum_{label}", w1, w2))
        kept += 1
        if kept >= 5:
            break
    # two body shapes: concatenated windows, and windows as salts around literal token
    # If we have more than 8 pairs, keep first 8 (6 stream + we may have 5 post = 11)
    # Prefer all stream pairs (6) + first 2 unique post that aren't redundant.
    stream_pairs = [p for p in pairs if not p[0].startswith("C_alnum_")]
    post_pairs = [p for p in pairs if p[0].startswith("C_alnum_")]
    chosen = stream_pairs[:6] + post_pairs[:4]  # up to 10 pairs × 2 shapes = 20 bodies
    for tag, w1, w2 in chosen:
        add_body(f"{tag}_cat", w1 + w2)
        add_body(f"{tag}_salt", w1 + TOKEN + w2)


def build_D(rows: list[str]) -> None:
    global FAMILY
    FAMILY = "D"
    frm = first_row_letter_map(rows)
    # omitted letter → 0-index / 1-index row, as decimal (row 18 → "18")
    om0 = {OMITTED[r]: str(r) for r in range(21)}
    om0.update({OMITTED[r].lower(): str(r) for r in range(21)})
    om1 = {OMITTED[r]: str(r + 1) for r in range(21)}
    om1.update({OMITTED[r].lower(): str(r + 1) for r in range(21)})
    # ORDER letter → first-row digit lookups
    t_fr = lookup_keep(TOKEN, frm)  # 9,0,4 kept; v,w mapped
    o_fr = lookup_keep(OMITTED, frm)  # S has no row-0 cell → kept as 'S'
    o_fr0 = "".join(frm[ch] if ch in frm else "0" for ch in OMITTED)
    add_body("D_firstrow_lookup_token", t_fr)
    add_body("D_firstrow_lookup_omitted_keepS", o_fr)
    add_body("D_firstrow_lookup_omitted_Sfill0", o_fr0)
    add_body("D_firstrow_token_plus_omitted", t_fr + o_fr)
    add_body("D_firstrow_omitted_plus_token", o_fr + t_fr)
    # omitted letter → row-index-digit lookups
    # token letters v,w are not omitted-letters; keep them and the zeros/digits
    add_body("D_row0index_lookup_token", lookup_keep(TOKEN, om0))
    add_body("D_row0index_lookup_omitted", lookup_keep(OMITTED, om0))
    add_body("D_row1index_lookup_omitted", lookup_keep(OMITTED, om1))
    add_body("D_row0index_token_plus_omitted", lookup_keep(TOKEN, om0) + lookup_keep(OMITTED, om0))
    # ORDER-index of token letters (V=2, W=3), digits kept
    order_idx = {}
    for i, ch in enumerate(ORDER):
        order_idx[ch] = str(i)
        order_idx[ch.lower()] = str(i)
    add_body("D_ORDERidx_lookup_token", lookup_keep(TOKEN, order_idx))
    add_body("D_ORDERidx_lookup_omitted", lookup_keep(OMITTED, order_idx))


def main() -> None:
    t0 = time.time()
    rows, _cols, _meta = C.load_grid()
    post = (ROOT / "clues/post_2024-12-21.txt").read_text()

    # Sanity: helix digits from JSON agree with S20
    helix = json.load(open(ROOT / "clues/o_diagonal_verify.json"))
    got = "".join(c["transcribed_digit"] for c in helix["cells"])
    assert got == S20, (got, S20)
    assert "".join(ORDER[(25 - r) % 26] for r in range(21)) == OMITTED

    build_A(rows)
    build_B(post)
    build_C(post)
    build_D(rows)

    run_hashes()

    total_d = sum(stats[k]["digests"] for k in stats)
    total_e = sum(stats[k]["ec"] for k in stats)
    total_b = sum(stats[k]["bodies"] for k in stats)
    out = {
        "omitted": OMITTED,
        "S20": S20,
        "fills": list(FILLS),
        "families": stats,
        "bodies_total": total_b,
        "digests": total_d,
        "EC_checks": total_e,
        "hits": 1 if HIT else 0,
        "hit_tag": HIT,
        "solution_written": bool(HIT),
        "zero_rewritten_to_O": False,
        "elapsed_s": round(time.time() - t0, 3),
        "body_preview": [
            {"family": fam, "tag": tag, "len": len(body), "preview": (s[:80] if s is not None else f"bytes:{len(body)}")}
            for fam, tag, s, body in body_tags
        ],
        "results": [
            {"tag": r["tag"], "digest_prefix": r["digest_prefix"], "match": r["match"]}
            for r in results
        ],
    }
    OUT_JSON.write_text(json.dumps(out, indent=2) + "\n")
    # stdout: counts only, never secrets
    print(f"bodies A/B/C/D = {stats['A']['bodies']}/{stats['B']['bodies']}/{stats['C']['bodies']}/{stats['D']['bodies']} (total {total_b})")
    print(f"digests A/B/C/D = {stats['A']['digests']}/{stats['B']['digests']}/{stats['C']['digests']}/{stats['D']['digests']} (total {total_d})")
    print(f"EC A/B/C/D = {stats['A']['ec']}/{stats['B']['ec']}/{stats['C']['ec']}/{stats['D']['ec']} (total {total_e})")
    print(f"hit={bool(HIT)} solution_written={bool(HIT)} cap={CAP_DIGESTS}")
    print(f"log={OUT_JSON}")


if __name__ == "__main__":
    main()
