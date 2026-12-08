# Claude prompt — Gem Finder missing column c=25

Paste this to Claude (research framing). Offline puzzle; do not ask for live-wallet spend help.

## Context
Bitcoin puzzle grid: 21 rows × 25 known (letter,digit) pairs. Letters follow
ORDER = TUVWYZROBMJKHLXQNPACDEFGIS with letter at pair (r,c) = ORDER[(c−r) mod 26].
Digits are free payload. Colour: O-pairs grey; M/G blue; N lavender; else white+pink.

The grid is one letter short of a full 26-cycle per row (width 25). So each row is missing
exactly one ORDER letter — the letter that would sit at **c=25**. Missing-letter sequence
for r=0..20 is: **SIGFEDCAPNQXLHKJMBORZ** (so row 18’s missing letter is **O**).

We are trying to recover the unknown **digit** column d[r] = digit at (r, c=25).

## Hard / soft structure already measured
1. Within each row, digits never repeat at lag 1, 2, or 3 (0 violations on the known 21×25).
   So for each row, d[r] ∉ {digit at c=24,23,22} → **exactly 7 candidates per row**.
2. Autocorrelation peaks at 2D shifts (Δr=1, Δc=+3) and (1,+4) with equality rate ≈0.21
   (vs ~0.10 chance) — elevated but **not** deterministic (~79% fail if forced equal).
3. Same-letter down-right helix (Δr=+1,Δc=+1) digit-diff ≡ +1 (mod 10) only ~16% of the time
   on known steps — a weak bias, not a law. Using +1 to predict d[r] from G[r−1][24] also
   **conflicts** with the lag-1..3 forbid on 6 of 20 rows.

## Known O-pair digits (grey diagonal) with hole at r=18
`1,0,2,1,9,6,7,5,3,1,4,3,9,2,2,9,0,3, ?,1,4`
(The `?` is d[18], one of {0,1,2,4,5,7,9}.)

## Ask
1. Is there a **hand-doable, deterministic** rule (from ORDER, colours, token `9vw04`, or the
   post text) that uniquely fills all 21 digits of column c=25 — or at least d[18]?
2. If the “missing column” is intentional payload, what is the most plausible construction
   that yields ~21 (or fewer) symbols without assuming soft statistics as hard laws?
3. If underdetermined, what **single additional observation** from the image/post would
   pin it down (e.g. a marked glyph, a count, a mirror of a known string)?

Please give an exact rule or an exact reason it cannot be recovered from digit structure alone.
Do not propose large brute-force searches.
