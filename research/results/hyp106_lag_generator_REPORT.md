# HYP-106 — Lag 28/29 generator diagnosis (★1 after HYP-105 killed)

**Date:** 2026-12-12  **Status:** KILLED (artifact, not a payload channel)  **Oracle: MISS**
**Dir:** /workspace/gemfinder/intermediate_zero/hyp106_lag_generator/

## 0. Lead recap
Prior ★1: the 525-digit stream (21×25 pair matrix, row-major i=25·r+c) repeats at
linear lag 28 (104/497 = 20.93%) and lag 29 (105/496 = 21.17%) vs ~10% chance, with
within-row lags 1–3 at exactly 0%. In 2D those map to (dr,dc)=(1,+3) and (1,+4).
Question: is this a diagonal generator (like the letters) carrying a payload, or an artifact?

## 1. Confirmed lag numbers (research/results/lag_stats.json, reconfirmed this run)
- Linear lag 28: 104/497 = **20.93%**; lag 29: 105/496 = **21.17%**; chance 10%.
- 2D no-wrap: (1,+3) **94/440 = 21.4%**, (1,+4) **88/420 = 21.0%**, (1,0) 16/500 = 3.2%, (0,1) 0/504 = 0%.
- Within-row lags 1,2,3 = **0/504, 0/483, 0/462 = 0.0%** (hard no-repeat-within-3 rule).

## 2. Generator diagnosis (A)
Letters are a **perfect** diagonal: letter(r,c)=ORDER[(c−r) mod 26] holds for **525/525** cells (k=1).
Tested whether digits follow their own diagonal digit(r,c)≈g(c−k·r). For each k, collapse the grid
onto one hidden 1-D tape T (T[d]=mode of all cells on diagonal d=c−k·r) and measure consistency
(share of cells == tape), vs 200 global-shuffle controls:

| k | tape consistency | control μ±σ | z |
|---|---|---|---|
| 0 | 0.200 | 0.216±0.009 | −1.9 |
| 1 | 0.232 | 0.253±0.009 | −2.2 |
| 2 | 0.278 | 0.291±0.010 | −1.3 |
| **3** | **0.379** | 0.323±0.010 | **+5.4** |
| 4 | 0.387 | 0.358±0.011 | +2.7 |
| 5 | 0.398 | 0.383±0.012 | +1.3 |
| 6 | 0.411 | 0.403±0.011 | +0.8 |
| 7 | 0.392 | 0.425±0.011 | −2.8 |

- **k=3 is the only clear peak** (z=+5.4); k=4 is a weaker echo (z=+2.7). This is exactly the
  (1,+3)/(1,+4) axis seen in the lag stats — same signal, two views.
- Free per-row-offset greedy fit did **not** beat fixed k=3 (0.347 < 0.379): there is no cleaner
  per-row shift schedule hiding behind it.
- **Decisive negative:** the digit k=3 tape consistency is only 0.38. The letters achieve 1.00 at
  k=1. If digits were a diagonal cipher, k=3 would be near-100%. **326/525 cells (62%) deviate.**
  The 0% within-row 1–3 is a designer **no-repeat-within-3** constraint; it is NOT what drives lag
  28/29 — the k=3 diagonal bias is — but neither produces a deterministic tape.

## 3. Payload read (B) — none
- T (k=3, 85 digits): `6401427606511730564124813652184473355270685957046437192276499362174191270315874936287`
  mirror: `7826394785130721914712639946722917346407595860725533744812563184214650371156067241046`
- T, mirror, and the 326-cell deviation string contain **none** of: 9vw04, 92404, 304, 525, 221,
  16604356, 16511996. No 64-hex / 51–52-char shape, no BSGS giant/baby parameters.
- With 62% of cells deviating, the "deviations" are not a sparse intentional-mistake payload; they
  are the bulk of the grid. There is no clean T to carry a message.

## 4. Oracle (C) — MISS
Plant self-test passed (oracle fires on a known priv, rejects a random one).
Ran 12 model-derived 32-byte intermediates through common_gf.priv_matches vs TARGET_PUB:
T/mirror/dev as decimal→mod n; sha256 of T/mirror/dev; sha256(T+92404 | +9vw04 | +304525221);
k=4 tape (decimal and sha256). **All MISS.** Then a 2,000,000-key EC stretch around T_dec and
sha_T (BSGS-style ≤2e6, HARD-cue: 0 kept as-is, WIF is the final step). **MISS.**
No key/WIF printed or saved; this file reports HIT/MISS only.

## 5. Verdict (D)
**Lag 28/29 is an ARTIFACT, not a payload channel.** It is the shadow of a weak k=3 diagonal
bias in the digits (statistically real, z=+5.4, but only 38% consistent — a tendency, not a tape)
viewed through the row-width-25 flattening, combined with the no-repeat-within-3 rejection rule.
The letters' perfect k=1 diagonal shows the author *does* use diagonals, so the digit k=3 bias is
plausibly a byproduct of however the pairs were laid out — not an encoded intermediate.
**Do not chase lag 28/29 as a cipher/BSGS channel.** The one genuinely unexplained step remains
the cell→symbol/selection map.
