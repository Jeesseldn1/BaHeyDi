#!/usr/bin/env python3
"""Round-1 AI-consulted CASE rules (R1–R4). Fixed before seeing results.

Offline. Checksum-valid hits -> /workspace/gemfinder/SOLUTION.txt (0600) only.
Never prints WIF/key material.
"""
from __future__ import annotations
import json, os, sys, time
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, "/workspace/gemfinder/tools")
sys.path.insert(0, "/workspace/gemfinder/research/scripts")
import common_gf as C
import _canon as canon
import hyp1517_common as K

ROOT = Path("/workspace/gemfinder")
OUT_DIR = ROOT / "research/ai_consult_2026-12-11"
OUT_DIR.mkdir(parents=True, exist_ok=True)
LOG_JSON = OUT_DIR / "round1_case_rules.json"
DEADLINE_S = 12 * 60  # hard stop per whole run
T0 = time.time()

ORDER = canon.order()
assert ORDER == "TUVWYZROBMJKHLXQNPACDEFGIS"
K_BLOCK = "ROBMJKHLXQNP"
REST_BLOCK = "ACDEFGISTUVWYZ"
# verify decomposition
_kr = K_BLOCK + REST_BLOCK
_i = _kr.index("T")
ORDER_DECOMP_OK = (_kr[_i:] + _kr[:_i] == ORDER
                   and REST_BLOCK == "".join(sorted(REST_BLOCK))
                   and set(K_BLOCK) | set(REST_BLOCK) == set(ORDER)
                   and not (set(K_BLOCK) & set(REST_BLOCK)))

letters = canon.letters()          # 21x25, O-normalised
digits = canon.digits()            # 21x25 int
colours = canon.colours()          # 21x50 glyph colours
glyph_rows = canon.glyph_rows()
NR, NC = 21, 25
N_PAIRS = 525


def now_sgt():
    return datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds")


# ---------- colour purity + pink hue verification ----------
def verify_colour_claims():
    # colour is pure function of letter (letter-slot colour)
    by_letter = defaultdict(Counter)
    for r in range(NR):
        for c in range(NC):
            L = letters[r][c]
            colL = colours[r][2 * c]
            colD = colours[r][2 * c + 1]
            by_letter[L][(colL, colD)] += 1
    pure = True
    mapping = {}
    for L, ctr in by_letter.items():
        if len(ctr) != 1:
            pure = False
        (colL, colD), n = ctr.most_common(1)[0]
        mapping[L] = {"letter_colour": colL, "digit_colour": colD, "n": n,
                      "variants": {f"{a}/{b}": n for (a, b), n in ctr.items()}}
    expected = {}
    for L in ORDER:
        if L == "O":
            expected[L] = ("grey", "grey")
        elif L in ("M", "G"):
            expected[L] = ("blue", "blue")
        elif L == "N":
            expected[L] = ("purple", "purple")  # meta label; Claude said lavender
        else:
            expected[L] = ("white", "pink")
    matches_expected = all(
        mapping[L]["letter_colour"] == expected[L][0]
        and mapping[L]["digit_colour"] == expected[L][1]
        for L in ORDER
    )
    # pink digit hue from /tmp/col_obs.json if present, else recompute lightly
    hue_stats = None
    obs_path = Path("/tmp/col_obs.json")
    if obs_path.exists():
        import colorsys, numpy as np
        d = json.loads(obs_path.read_text())
        pink_hues = []
        for r, j, col, cl, n in d["cells"]:
            if colours[r][j] == "pink" and j % 2 == 1:
                h, s, v = colorsys.rgb_to_hsv(*[x / 255 for x in col])
                pink_hues.append(h * 360)
        arr = np.array(pink_hues)
        hue_stats = {
            "n": int(arr.size),
            "mean": float(arr.mean()),
            "std": float(arr.std()),
            "median": float(np.median(arr)),
            "within_0p8_of_296": int((abs(arr - 296) <= 0.8).sum()),
            "within_2_of_296": int((abs(arr - 296) <= 2).sum()),
            "claim_296_pm0p8_literal": bool((abs(arr - 296) <= 0.8).mean() > 0.95),
            "claim_mean_near_296": bool(abs(arr.mean() - 296) <= 1.0),
        }
    return {
        "colour_pure_function_of_letter": pure,
        "matches_O_grey_MG_blue_N_lavender_else_white_pink": matches_expected,
        "per_letter": {L: mapping[L] for L in ORDER},
        "meta_uses_purple_for_lavender_N": True,
        "pink_digit_hue": hue_stats,
    }


# ---------- case layers (fixed BEFORE results) ----------
# Each returns a function (r,c) -> 'U' or 'L' for the letter at pair (r,c).
# Digits are never cased.

def rule_R1(inverse=False):
    """Keyed block uppercase, alphabetical remainder lowercase (Claude #1)."""
    up = set(REST_BLOCK) if inverse else set(K_BLOCK)
    def f(r, c):
        return "U" if letters[r][c] in up else "L"
    return f


def rule_R2(inverse=False):
    """Colour: white letter -> lower; blue/lavender(purple)/grey -> upper. Digits unchanged."""
    upper_cols = {"blue", "purple", "grey"}
    def f(r, c):
        col = colours[r][2 * c]
        is_upper = col in upper_cols
        if inverse:
            is_upper = not is_upper
        return "U" if is_upper else "L"
    return f


def rule_R3(inverse=False):
    """180° mirror / half-sequence: idx<262 upper, idx>=263 lower, centre 262 upper.
    idx = 25*r+c in 525-cell row-major."""
    def f(r, c):
        idx = 25 * r + c
        first_half_upper = idx < 262 or idx == 262  # centre upper; second half lower
        # idx 0..261 first half+centre -> U; 263..524 -> L
        is_upper = idx <= 262
        if inverse:
            is_upper = not is_upper
        return "U" if is_upper else "L"
    return f


def rule_R4(inverse=False):
    """Parity: lowercase iff (r+c) mod 2 == 1; (0,0) top-left."""
    def f(r, c):
        lower = ((r + c) % 2 == 1)
        if inverse:
            lower = not lower
        return "L" if lower else "U"
    return f


RULES = [
    ("R1", "keyed_vs_sorted", rule_R1(False), False),
    ("R1_inv", "keyed_vs_sorted_inverse", rule_R1(True), True),
    ("R2", "colour_white_lower", rule_R2(False), False),
    ("R3", "half_sequence_180", rule_R3(False), False),
    ("R3_inv", "half_sequence_180_inverse", rule_R3(True), True),
    ("R4", "parity_r_plus_c", rule_R4(False), False),
    ("R4_inv", "parity_r_plus_c_inverse", rule_R4(True), True),
]


def apply_case(ch: str, case: str) -> str:
    """Case a letter char; O stays O/o; Base58: lower L is illegal so keep L if would be l."""
    if not ch.isalpha():
        return ch
    if case == "U":
        return ch.upper()
    # lower
    lc = ch.lower()
    if lc == "l":
        return "L"  # Base58 has no 'l'; keep printable upper L rather than drop
    return lc


def cased_letter(r, c, case_fn) -> str:
    return apply_case(letters[r][c], case_fn(r, c))


# ---------- consistency: V/W cells must be lowercase for mask token 9vw04 ----------
def anchor_consistency(case_fn):
    """Check every V and W cell is assigned lowercase (needed for literal 9vw04)."""
    vw_cells = []
    for r in range(NR):
        for c in range(NC):
            L = letters[r][c]
            if L in ("V", "W"):
                case = case_fn(r, c)
                vw_cells.append({"r": r, "c": c, "L": L, "case": case,
                                 "idx": 25 * r + c, "ok_lower": case == "L"})
    n = len(vw_cells)
    n_ok = sum(1 for x in vw_cells if x["ok_lower"])
    # both letters V and W must be capable of lowercase; all occurrences
    return {
        "n_VW_cells": n,
        "n_lowercase": n_ok,
        "all_VW_lowercase": n_ok == n,
        "by_letter": {
            "V": {"n": sum(1 for x in vw_cells if x["L"] == "V"),
                  "n_lower": sum(1 for x in vw_cells if x["L"] == "V" and x["ok_lower"])},
            "W": {"n": sum(1 for x in vw_cells if x["L"] == "W"),
                  "n_lower": sum(1 for x in vw_cells if x["L"] == "W" and x["ok_lower"])},
        },
        # sample first/last few for audit (no secrets)
        "sample": vw_cells[:3] + vw_cells[-3:],
    }


# ---------- streams ----------
def stream_row_major_pairs(case_fn, zero_map="o"):
    """Letter+digit alternating, letters cased; letter-slot O and digit 0 -> zero_map."""
    out = []
    for r in range(NR):
        for c in range(NC):
            L = cased_letter(r, c, case_fn)
            if letters[r][c] == "O":
                L = zero_map  # O rendered as 0; map for Base58
            d = str(digits[r][c])
            if d == "0":
                d = zero_map
            out.append(L)
            out.append(d)
    return "".join(out)


def stream_letters_only(case_fn, zero_map="o"):
    out = []
    for r in range(NR):
        for c in range(NC):
            if letters[r][c] == "O":
                out.append(zero_map)
            else:
                out.append(cased_letter(r, c, case_fn))
    return "".join(out)


def stream_glyphs_flat(case_fn, zero_map="o"):
    """1050-char flat with case on letter slots only."""
    out = []
    for r in range(NR):
        row = glyph_rows[r]
        for j in range(50):
            ch = row[j]
            if j % 2 == 0:  # letter slot
                if ch == "0":  # O
                    out.append(zero_map)
                else:
                    out.append(apply_case(ch, case_fn(r, j // 2)))
            else:
                out.append(zero_map if ch == "0" else ch)
    return "".join(out)


def b58filter(s: str) -> str:
    return "".join(c for c in s if c in C.B58SET)


# ---------- pipelines ----------
def find_mask_windows(s: str):
    """Find dual-token gap-25 windows for Base58-plausible anchors.

    Author mask shows 9vw04 but Base58 excludes '0'; prior sweeps also track 9vwo4.
    Count exact lowercase-vw forms only (case rule must already have produced them).
    """
    tokens = ("9vw04", "9vwo4")
    by_tok = {}
    total_pos = 0
    total_dual = 0
    total_mask = 0
    samples = {}
    for token in tokens:
        positions = []
        start = 0
        while True:
            i = s.find(token, start)
            if i < 0:
                break
            positions.append(i)
            start = i + 1
        dual_gap25 = [(a, b) for a in positions for b in positions if b - a == 25]
        mask_wins = []
        for a, b in dual_gap25:
            w = a - 6
            if w >= 0 and w + 36 <= len(s) and b == a + 25:
                mask_wins.append(w)
        by_tok[token] = {
            "token_positions": len(positions),
            "dual_gap25": len(dual_gap25),
            "mask36_windows": len(mask_wins),
        }
        total_pos += len(positions)
        total_dual += len(dual_gap25)
        total_mask += len(mask_wins)
        samples[token] = {"pos": positions[:8], "mask_starts": mask_wins[:8]}
    return {
        "token_positions": total_pos,
        "dual_gap25": total_dual,
        "mask36_windows": total_mask,
        "by_token": by_tok,
        "samples": samples,
    }


def scan_wif(s: str, tag: str, oracle: K.Oracle, max_windows: int = 200000):
    """Slide 51/52 windows with prefix filter; count checksum-valid; never print."""
    n = len(s)
    checked = 0
    for L, pref in ((52, "KL"), (51, "5")):
        if n < L:
            continue
        for i in range(0, n - L + 1):
            if s[i] not in pref:
                continue
            checked += 1
            if checked > max_windows:
                return {"truncated": True, "checked": checked}
            oracle.wif(s[i:i + L], f"{tag}|w{L}@{i}")
            if time.time() - T0 > DEADLINE_S:
                return {"truncated_deadline": True, "checked": checked}
    return {"truncated": False, "checked": checked}


def pipeline_direct(case_fn, rule_id, oracle):
    """Direct row-major reads."""
    results = {}
    for name, builder in (
        ("pairs_0o", lambda: stream_row_major_pairs(case_fn, "o")),
        ("letters_0o", lambda: stream_letters_only(case_fn, "o")),
        ("glyphs_0o", lambda: stream_glyphs_flat(case_fn, "o")),
    ):
        raw = builder()
        filt = b58filter(raw)
        mask_info = find_mask_windows(filt)
        # also check raw (may contain same if already b58)
        if filt != raw:
            mask_raw = find_mask_windows(raw)
        else:
            mask_raw = mask_info
        scan = scan_wif(filt, f"{rule_id}|direct|{name}", oracle)
        results[name] = {
            "len_raw": len(raw), "len_b58": len(filt),
            "mask_on_b58": mask_info, "mask_on_raw": mask_raw,
            "scan": scan,
            "preview_b58_head": filt[:20], "preview_b58_tail": filt[-20:],
        }
        # reversed
        filt_r = filt[::-1]
        mask_r = find_mask_windows(filt_r)
        scan_r = scan_wif(filt_r, f"{rule_id}|direct|{name}|rev", oracle)
        results[name + "|rev"] = {
            "len_b58": len(filt_r), "mask_on_b58": mask_r, "scan": scan_r,
        }
    return results


def pipeline_skip(case_fn, rule_id, oracle):
    """Item 29 style: every Nth on cased flat/letters, N=2..50, offsets, ±reverse.
    Bounded: N=2..26 + {29,36,50}; offs min(n,4); both directions.
    """
    streams = {
        "glyphs": stream_glyphs_flat(case_fn, "o"),
        "letters": stream_letters_only(case_fn, "o"),
        "pairs": stream_row_major_pairs(case_fn, "o"),
    }
    Ns = list(range(2, 27)) + [29, 36, 50]
    out = {"n_streams": 0, "mask_hits_total": 0, "token_total": 0,
           "streams_with_mask": [], "scan_checked": 0}
    for sname, raw in streams.items():
        base = b58filter(raw)
        for n in Ns:
            if time.time() - T0 > DEADLINE_S:
                out["deadline"] = True
                return out
            for off in range(min(n, 4)):
                for rev in (False, True):
                    s = base[off::n]
                    if rev:
                        s = s[::-1]
                    if len(s) < 51:
                        continue
                    out["n_streams"] += 1
                    mi = find_mask_windows(s)
                    out["token_total"] += mi["token_positions"]
                    out["mask_hits_total"] += mi["mask36_windows"]
                    if mi["mask36_windows"] or mi["dual_gap25"]:
                        out["streams_with_mask"].append({
                            "stream": sname, "N": n, "off": off, "rev": rev, **mi,
                        })
                    # For WIF scan: if mask windows exist, scan those regions preferentially;
                    # else light scan (cap) so we don't blow the budget.
                    if mi["mask36_windows"] or mi["dual_gap25"]:
                        scan_wif(s, f"{rule_id}|skip|{sname}|N{n}|o{off}|rev{int(rev)}",
                                 oracle, max_windows=200000)
                    else:
                        # sparse: only prefix-matching windows, hard cap
                        scan_wif(s, f"{rule_id}|skip|{sname}|N{n}|o{off}|rev{int(rev)}",
                                 oracle, max_windows=8000)
    return out


def pipeline_mask_focused(case_fn, rule_id, oracle):
    """HYP-006/mask: search for dual 9vw04 at gap 25 in cased streams + light variants.
    Also test streams built by taking only letters that are lowercase under the rule
    (or only uppercase) — selection reading of the case rule.
    """
    results = {}
    bases = {
        "pairs_b58": b58filter(stream_row_major_pairs(case_fn, "o")),
        "letters_b58": b58filter(stream_letters_only(case_fn, "o")),
        "glyphs_b58": b58filter(stream_glyphs_flat(case_fn, "o")),
    }
    # selection by case: keep only lower / only upper letters + all digits from pairs
    lower_only = []
    upper_only = []
    for r in range(NR):
        for c in range(NC):
            case = case_fn(r, c)
            Lraw = letters[r][c]
            d = str(digits[r][c])
            d = "o" if d == "0" else d
            if Lraw == "O":
                L = "o"
            else:
                L = apply_case(Lraw, case)
            if case == "L":
                lower_only.append(L + d)
            else:
                upper_only.append(L + d)
    bases["select_lower_pairs"] = b58filter("".join(lower_only))
    bases["select_upper_pairs"] = b58filter("".join(upper_only))
    # letter-only selection
    bases["select_lower_letters"] = b58filter("".join(
        ("o" if letters[r][c] == "O" else apply_case(letters[r][c], "L"))
        for r in range(NR) for c in range(NC) if case_fn(r, c) == "L"
    ))
    bases["select_upper_letters"] = b58filter("".join(
        ("o" if letters[r][c] == "O" else apply_case(letters[r][c], "U"))
        for r in range(NR) for c in range(NC) if case_fn(r, c) == "U"
    ))

    for name, s in bases.items():
        mi = find_mask_windows(s)
        scan = scan_wif(s, f"{rule_id}|mask|{name}", oracle, max_windows=100000)
        mi_rev = find_mask_windows(s[::-1])
        scan_rev = scan_wif(s[::-1], f"{rule_id}|mask|{name}|rev", oracle, max_windows=100000)
        results[name] = {
            "len": len(s), "mask": mi, "mask_rev": mi_rev,
            "scan": scan, "scan_rev": scan_rev,
        }
        # If we have mask windows, also try extending each 36-window to 51/52 WIF
        # by taking surrounding context in the stream (already covered by scan_wif).
        # Additionally: for each dual-gap25, build candidate by reading 52 chars starting
        # so that tokens land at the mask offsets inside a 52-char WIF.
        # Mask is 36 chars at some offset inside 51/52. Common placements:
        # WIF[0:36], WIF[8:44], WIF[16:52] for L=52; etc. Full scan already covers.
    return results


def pipeline_hyp018_cased(case_fn, rule_id, oracle):
    """HYP-018 walks but emit cased letters (and letter+digit) along the path."""
    g = K.load_pairs()
    # reuse walk geometry from pass_hyp018
    BABY, GIANT = (1, 3), (1, 4)
    SCHEDULES = {"alt_bg": "bg", "alt_gb": "gb", "all_baby": "b", "all_giant": "g"}

    def mv(pos, d):
        return ((pos[0] + d[0]) % NR, (pos[1] + d[1]) % NC)

    def sched_move(sched, k):
        pat = SCHEDULES[sched]
        ch = pat[k % len(pat)]
        return BABY if ch == "b" else GIANT

    first = {}
    for r in range(NR):
        for c in range(NC):
            first.setdefault(letters[r][c], (r, c))

    seeds = ["9vw04", "Brian", "chance", "mirror", "Shanks"]
    starts = []
    for seed in seeds:
        for ch in seed:
            if ch.isalpha() and ch.upper() in first:
                starts.append((seed, first[ch.upper()]))
                break

    out = {"traces": 0, "mask_hits": 0, "streams_with_token": 0}
    for seed, start in starts:
        for sched in SCHEDULES:
            for cap in (52, 64, 105):
                # emit cased letters
                pos = start
                Lstream = []
                Pstream = []
                for k in range(cap):
                    r, c = pos
                    L = ("o" if letters[r][c] == "O"
                         else apply_case(letters[r][c], case_fn(r, c)))
                    d = str(digits[r][c])
                    d = "o" if d == "0" else d
                    Lstream.append(L)
                    Pstream.append(L + d)
                    pos = mv(pos, sched_move(sched, k))
                for kind, seq in (("L", "".join(Lstream)), ("P", "".join(Pstream))):
                    s = b58filter(seq)
                    out["traces"] += 1
                    mi = find_mask_windows(s)
                    if mi["token_positions"]:
                        out["streams_with_token"] += 1
                    out["mask_hits"] += mi["mask36_windows"]
                    if len(s) >= 51:
                        scan_wif(s, f"{rule_id}|h18|{seed}|{sched}|c{cap}|{kind}",
                                 oracle, max_windows=5000)
                    # hash path (case-bearing preimage)
                    for pn, pre in (("bare", ""), ("tok", "9vw04"), ("tokpipe", "9vw04|")):
                        b = (pre + s).encode()
                        oracle.scalar(int.from_bytes(C.sha256(b), "big"),
                                      f"{rule_id}|h18hash|{seed}|{sched}|{kind}|{pn}|sha")
                        oracle.scalar(int.from_bytes(C.dsha(b), "big"),
                                      f"{rule_id}|h18hash|{seed}|{sched}|{kind}|{pn}|dsha")
                if time.time() - T0 > DEADLINE_S:
                    out["deadline"] = True
                    return out
    return out


def main():
    colour_ver = verify_colour_claims()
    # registry note: was (r+c) parity case tested?
    registry = (ROOT / "research/hypothesis_registry.md").read_text()
    notes = (ROOT / "NOTES.md").read_text()
    prior_parity = {
        "exact_r_plus_c_mod2_in_registry": "r+c" in registry.lower() and "parity" in registry.lower(),
        "row_parity_tested_in_notes": "row parity" in notes.lower(),
        "pink_digit_parity_tested": "pink-digit parity" in notes.lower() or "pink_parity" in notes.lower(),
        "note": "row parity and pink-digit parity were tested; exact (r+c) mod 2 letter-case not found as isolated rule in registry — still run (cheap).",
    }

    oracle = K.Oracle(write_solution=True)
    per_rule = {}

    for rule_id, title, case_fn, is_inverse in RULES:
        if time.time() - T0 > DEADLINE_S:
            break
        cons = anchor_consistency(case_fn)
        direct = pipeline_direct(case_fn, rule_id, oracle)
        maskp = pipeline_mask_focused(case_fn, rule_id, oracle)
        skip = pipeline_skip(case_fn, rule_id, oracle)
        h18 = pipeline_hyp018_cased(case_fn, rule_id, oracle)

        # aggregate mask counts
        mask_total = 0
        token_total = 0
        for block in (direct, maskp):
            for v in block.values():
                for key in ("mask_on_b58", "mask", "mask_on_raw", "mask_rev"):
                    if key in v and isinstance(v[key], dict):
                        mask_total += v[key].get("mask36_windows", 0)
                        token_total += v[key].get("token_positions", 0)
        mask_total += skip.get("mask_hits_total", 0)
        token_total += skip.get("token_total", 0)
        mask_total += h18.get("mask_hits", 0)

        per_rule[rule_id] = {
            "title": title,
            "inverse": is_inverse,
            "anchor_consistency": cons,
            "direct": direct,
            "mask_pipeline": maskp,
            "skip_pipeline": {
                "n_streams": skip.get("n_streams"),
                "mask_hits_total": skip.get("mask_hits_total"),
                "token_total": skip.get("token_total"),
                "streams_with_mask_n": len(skip.get("streams_with_mask", [])),
                "streams_with_mask": skip.get("streams_with_mask", [])[:20],
                "deadline": skip.get("deadline", False),
            },
            "hyp018_pipeline": h18,
            "agg_mask36_windows": mask_total,
            "agg_token_mentions": token_total,
            "oracle_snapshot": oracle.summary(),
        }
        print(json.dumps({
            "rule": rule_id,
            "anchor_all_VW_lower": cons["all_VW_lowercase"],
            "VW_lower": f"{cons['n_lowercase']}/{cons['n_VW_cells']}",
            "agg_mask36": mask_total,
            "agg_tokens": token_total,
            "wif_cksum": oracle.wif_checksum_valid,
            "hits": len(oracle.hits),
            "elapsed_s": round(time.time() - T0, 1),
        }), flush=True)

    sol_exists = K.SOLUTION.exists() and K.SOLUTION.stat().st_size > 0
    result = {
        "run_at": now_sgt(),
        "elapsed_s": round(time.time() - T0, 2),
        "order_decomposition": {
            "ORDER": ORDER,
            "K": K_BLOCK,
            "REST": REST_BLOCK,
            "holds": ORDER_DECOMP_OK,
        },
        "colour_verification": colour_ver,
        "prior_parity_note": prior_parity,
        "rules_run": list(per_rule.keys()),
        "per_rule": per_rule,
        "oracle_final": oracle.summary(),
        "checksum_valid_wif_any": oracle.wif_checksum_valid > 0,
        "address_match_hit": len(oracle.hits) > 0,
        "solution_file_nonempty": sol_exists,
        # never include hit material
    }
    LOG_JSON.write_text(json.dumps(result, indent=2) + "\n")
    # compact stdout
    print("DONE", json.dumps({
        "elapsed_s": result["elapsed_s"],
        "order_decomp_ok": ORDER_DECOMP_OK,
        "colour_pure": colour_ver["colour_pure_function_of_letter"],
        "colour_matches_claim": colour_ver["matches_O_grey_MG_blue_N_lavender_else_white_pink"],
        "pink_hue": colour_ver["pink_digit_hue"],
        "checksum_valid_any": result["checksum_valid_wif_any"],
        "address_hit": result["address_match_hit"],
        "solution_nonempty": sol_exists,
        "oracle": result["oracle_final"],
        "per_rule_anchor": {rid: per_rule[rid]["anchor_consistency"]["all_VW_lowercase"]
                           for rid in per_rule},
        "per_rule_mask36": {rid: per_rule[rid]["agg_mask36_windows"] for rid in per_rule},
    }, indent=2))


if __name__ == "__main__":
    main()
