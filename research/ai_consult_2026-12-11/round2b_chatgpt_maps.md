# Round 2b — ChatGPT cell→symbol maps (2026-12-11, Asia/Singapore)

**Goal:** Test ChatGPT's proposed parameter-free cell→symbol maps (A, B, the C missing-letter claim, six cheap `m_r` variants, and one labelled A/B combination) for the dual `9vw04` anchor geometry (gap 25 = same columns, adjacent rows) left open by HYP-028.

**Canonical data:** `clues/grid_meta.json` via `research/scripts/_canon.py`. Script: `research/scripts/round2b_chatgpt_maps.py`. Machine log: `round2b_chatgpt_maps.json`. Runtime ≈ 2 s. No grind.
**Hit policy:** checksum-valid target match → `SOLUTION.txt` mode 600 only. This run: **no hit; SOLUTION.txt absent.**

---

## Premise checks

| Check | Result |
|---|---|
| Task `ORDER` = repo `letter_order` | **Match**: `TUVWYZROBMJKHLXQNPACDEFGIS` |
| **C claim:** omitted letter index `m_r = (-r) mod 26` | **FALSE.** `(-r) mod 26` is the **row-start** index (repo `row_start_rule`: "ORDER[(-row_index) % 26], 25 consecutive letters"), off by one from the omitted letter. |
| Actual omitted letter per row (r = 0..20) | `S I G F E D C A P N Q X L H K J M B O R Z` |
| Actual omitted index `m_r` | 25, 24, 23, …, 5 = **`(25 − r) mod 26` = `(−r − 1) mod 26`** |

Each row holds 25 distinct letters (no duplicates), so exactly one ORDER letter is missing per row. The variants below use the **actual** `m_r`.

---

## Method

- Output grid 21×25, one symbol per pair; row-major stream = 525 symbols.
- Windows: in-row 5-cell windows `(r, c..c+4)`, 21 per row (441 total); dual = same `c` in rows `r` and `r+1` (420 pairs). Also flat row-major 5-windows (incl. cross-row) and flat gap-25 pairs.
- Partial structure: letter streams → adjacent `VW`; digit streams → `9 _ _ 0 4`.
- **Structural limit:** a letters-only stream (A, m4–m6) has no digits and a digits-only stream (B, m1–m3) has no letters, so neither can spell `9vw04` on its own. Only the combination check can produce the exact token. Exact-token counts for single-type streams are therefore 0 by construction.
- **Baselines (500 shuffles each, seed 20261211):**
  1. *Digits permuted within each row* (keeps letter scaffold and row digit multiset).
  2. *Letters permuted within each row* (keeps digits and row letter multiset).
  - p_upper = (1 + #{null ≥ obs}) / (1 + 500).
- References added: face-value digits and face-value letters.

---

## Results

Format: obs / null mean (z, p) — baseline 1 = digits shuffled within row; baseline 2 = letters shuffled within row. "inv" = the shuffle leaves the statistic unchanged (degenerate null).

| Map | Type | Partial (primary) | obs | Baseline 1 | Baseline 2 | Exact `9vw04` in-row / dual same-col / flat | Note |
|---|---|---|---|---|---|---|---|
| **A** `O[(k+d)%26]` | letters | VW adjacent in-row | 0 | 1.42 (−1.29, 1.0) | 0.83 (−0.88, 1.0) | 0 / 0 / 0 | Below baseline; no VW |
| **B** `(d+k)%10` | digits | `9xx04` in-row | 0 | 0.43 (−0.63, 1.0) | 0.51 (−0.70, 1.0) | 0 / 0 / 0 | — |
| **m1** `(d+m_r)%10` | digits | `9xx04` in-row | 0 | 0.46 (−0.66, 1.0) | inv (independent of letters) | 0 / 0 / 0 | — |
| **m2** `(d−m_r)%10` | digits | `9xx04` in-row | 1 | 0.46 (+0.81, 0.385) | inv | 0 / 0 / 0 | the one = (19,13) `91804` |
| **m3** `(d+k+m_r)%10` | digits | `9xx04` in-row | 2 | 0.46 (+2.36, 0.080) | 0.47 (+2.29, 0.082) | 0 / 0 / 0 | (11,20) and (20,8), both `96604` |
| **m4** `O[(k+m_r)%26]` | letters | VW adjacent in-row | 20 | inv (independent of digits) | 0.74 (+21.6, 0.002) | 0 / 0 / 0 | **Trivial:** row-constant shift of the letter row (see below) |
| **m5** `O[(k−m_r)%26]` | letters | VW adjacent in-row | 21 | inv | 0.82 (+21.9, 0.002) | 0 / 0 / 0 | **Trivial:** every row becomes `UVWYZROBMJKHLXQNPACDEFGIS` |
| **m6** `O[(k+d+m_r)%26]` | letters | VW adjacent in-row | 0 | 1.28 (−1.18, 1.0) | 0.80 (−0.91, 1.0) | 0 / 0 / 0 | — |
| combo: B at pos 0,3,4 + A at pos 1,2 (**extra choice, not parameter-free**) | mixed | `9xx04` in B / VW at A pos 1,2 | 0 / 0 | 0.43 / 1.28 (p 1.0) | 0.51 / 0.72 (p 1.0) | **0 / 0** / — | Best windows match 3/5 positions: (20,17) `8zw04`, (20,12) `9vg74`, (15,16) `9vz08` |
| ref: face digits | digits | `9xx04` in-row | 1 | 0.41 (+0.94, 0.353) | inv | 0 / 0 / 0 | — |
| ref: face letters | letters | VW adjacent in-row | 21 | inv | inv | 0 / 0 / 0 | scaffold itself |

Flat-stream partials track the in-row ones (m3 flat `9xx04` = 2, p ≈ 0.10; all others at or below baseline). Dual same-column and flat gap-25 pair counts are 0 for every map, observed and null.

### Why m4 / m5 are trivial
Letters in row `r` are `k = (−r + c) mod 26`, and `m_r = (−r − 1) mod 26`. So `k + m_r` and `k − m_r` depend only on `c` and `r` through the row's own ORDER shift: each output row is the input letter row shifted by a constant in ORDER. m5 cancels the shift entirely, so all 21 rows are identical. Their VW counts (20, 21) just reproduce the scaffold's 21 VW pairs. The p = 0.002 against the letter-shuffled null only says "the rows follow ORDER", which was already known. Against the digit-shuffled null they are invariant. **Not evidence.**

### Statistical summary
- No map exceeds its baseline at p < 0.01 except m4/m5 VW counts, which are trivial scaffold shifts (above).
- Largest non-trivial excess: m3 `9xx04` = 2 vs ≈ 0.46, p ≈ 0.08. Across ~10 maps this is well within chance.
- A, B, m6, and the combination all sit at or below baseline.

---

## Checksum tests

| Test | Result |
|---|---|
| 36-char windows matching mask `******9vw04********************9vw04` (case-insensitive), all streams ± reverse | **0** |
| Base58Check on those mask windows | n/a (0 windows) |
| Base58Check-valid 51/52-char WIF windows in all streams ± reverse | **0** |
| Target address match | **0** — no hit, SOLUTION.txt not created |

---

## Registry
HYP-029 (A), HYP-030 (B), HYP-031 (C claim), HYP-032 (m1–m6 variants), HYP-033 (A/B combination) — all **rejected** (031 as a factual error: it names the row start, not the missing letter).

## Bottom line
None of ChatGPT's maps places `9vw04` once, let alone twice at gap 25. Single-type maps cannot spell a mixed digit/letter token at all. The mixed combination gives 0 exact windows (best 3/5). The only p < 0.01 results (m4, m5) are constant ORDER shifts of the letter rows. Next useful question for the AIs: a cell→symbol map whose output alphabet is **mixed** (digits and letters from the same map), since the token `9vw04` needs both types.
