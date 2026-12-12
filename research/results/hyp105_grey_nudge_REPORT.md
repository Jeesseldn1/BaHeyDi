# HYP-105 — Does ★1 (grey#5 +6 → 9VW04) generalize to all 20 greys? (2026-12-12)

Offline oracle only. No keys, no WIFs, no SOLUTION. Verdict: **KILLED — ★1 does not generalize.**

## Data check (important correction)
- 3VW48 is the row_minus1 / hyp056 VW window of the grey at **(row 5, col 12), grey value m = 6**, which is **0-based grey index 5** (the 6th grey, 1-based #6). Its pair-flat index is **137**.
- Pair-flat **111** is a *different* grey: (row 4, col 11), m = 9, 0-based index 4 (1-based #5). Its windows are 9VW24 / 9VW28 / 9VW20, never 3VW48.
- So the archive line "grey #5 at flat 111, raw 3VW48" joins two different greys. The ★1 object is the index-5 / m=6 grey at pair-flat 137 (older reports: "grey #5 (5,12,6)", 0-based).
- "+6 on the leading digit" is loose wording: 3VW48 → 9VW04 needs +6 mod 10 on **all three** digits (3→9, 4→0, 8→4). Leading-digit-only gives 9VW48.

## Reads
Per grey, 5-char window: fwd_rm1 (3rd digit = row−1), fwd_same, fwd_h56, and mirror reads mir_rm1 / mir_same (column-reflected offsets, letters reversed). Mirror reads give KH/HL middles, never VW; the ★1 window never appears mirrored.

## Families (nudge per grey) × ops (mod10 add, mod10 subtract, leading-digit-only, base36 add, base58 add, Brian A↔I + drop-N)
constant k (0–9, 6, 72); grey value m; row; col; (c−r) mod 26; ORDER/grey position 0- and 1-based; OMITTED position; ORDER index of the grey letter; pair-flat and pair-flat mod 10; row+col; m+index; −m; 10−m.
Score = number of windows equal to 9vw04 (casefold) + whether two sit 25 chars apart. 5 reads × 167 variants = 835 scored strings.

## Results
- Families that send the ★1 grey to 9VW04: const6 (+mod10), grey_value_m (+m), order_pos_1based, const4 (−4 ≡ +6), −m and 10−m under subtraction, and the same three with Brian/drop-N (Brian/drop-N change nothing here: no A/I/N in these windows). All of them agree at the ★1 grey only because m = 6 = its 1-based position.
- **Best motif count over all 835 variants: 1.** Never 2. **Gap-25 pair: never.**
- The single motif is always the ★1 grey itself (fwd_rm1 / fwd_h56), except leading-digit-only variants on fwd_same, which make one motif at grey index 3 (raw 2VW04, already ends in 04) and **do not** reproduce ★1.
- Exhaustive reach: over all 20 greys × t ∈ [−9, 9], uniform additive mod10 gives 9vw04 only for (grey index 5, t = +6) and (grey index 5, t = −4). Structural: adding one t to all digits keeps digit differences, and only 3VW48 has the differences of 9?04.
- (c−r) mod 26 = 7 and the grey letter index = 7 (O) for every grey, so those families are just constant 7 and miss ★1 (star → 0VW15).
- Shuffled controls (2000 per family, nudge sequence permuted across greys, plus random nudges 0–9): max motif count 1, P(≥2) = 0, P(gap25) = 0. Real best = 1 = control max. **No family beats controls.**

## Oracle
Gate (family clearly beats controls) was not met. A small courtesy check was still run on the 6 strings from the 3 families that reproduce ★1 (const6, +m, 1-based position × fwd_rm1/fwd_h56): × {S, rev, S+rev} × {ascii_BE, b36U, sha256, sha256d}, plus each value with the M digits appended (zeros kept as-is). Plant self-test PASS (planted found, wrong rejected). **144 checks: MISS.**

## Verdict
★1 is a one-off: the m=6 grey happens to have raw digits (3,4,8), and +6 maps them to (9,0,4). No nudge family from the candidate list turns any other grey into a 9vw04-shaped window, and no gap-25 pair appears. Do not spend more budget generalizing grey#5+6 by additive digit nudges.

Files: probe.py, run.py, results.json, oracle.json.
