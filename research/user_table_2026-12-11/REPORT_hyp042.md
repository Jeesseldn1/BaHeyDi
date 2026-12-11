# HYP-042 — Grok Expert case rule (digit parity) on the HYP-041 geometry

**Run:** `run_hyp042.py` → `results_hyp042.json` (3.5 s). **Verdict: MISS. 0 hits, `SOLUTION.txt` absent, nothing printed/broadcast.**

## Correction to HYP-041 (disclosed)
HYP-041 built the 26-col sheet by pouring the 25 slots into the non-hole columns left-to-right. That
is **not** the user's placement for rows r0≥2 (true placement is col=(k+r0)%26, wrapping, hole at
(r0+25)%26). HYP-042 uses the exact placement (asserted per row). HYP-041's sheet streams were
case-free (uppercase+digits) so the token couldn't form either way; its "0 token" conclusion stands,
but its sheet streams for r0≥2 were mis-rotated.

## What was tested
- **Grids (9):** original 25-col + 26-col (k+r0)%26 sheet with hole = OMITTED[r0] and hole digit ∈
  {none, vertical-up, vertical-down, lag (r−1,c−3), (r−1,c−4), (r+1,c+3), (r+1,c+4)}.
  (hole_case U/L both tried when the hole has no digit.)
- **Case rules (14):** digit parity (even→UPPER, odd→lower); parity of (p+r) with p∈{ORDER idx, A=0..Z=25}
  × r∈{r0, r0+1, digit}; and all 7 inverted.
- **O→0 maps (4):** keep O/o, always 0, 0-if-upper(else o), 0-if-lower(else O).
- **Emission rules (11):** L; L+d; d+L; L+d|upper-only; L+d|lower-only; d+L|upper-only; d+L|lower-only;
  lower→letter/upper→digit; upper→letter/lower→digit; lowercase-letters-only; uppercase-letters-only.
- **Read orders (≈58–110/grid):** row-major, reversed, row-RL, col down/up/reversed, all diagonals and
  anti-diagonals.
- **Filter:** exact `9vw04`; normalized (`0/O→o`) `9vwo4` and case-fold variants (`9VW04` etc.) logged
  separately; token streams → mask-aligned (tokens at offset 6 and 31, `******9vw04********************9vw04`) and
  any 51/52 Base58 window containing the token → EC. Every stream additionally regex-scanned for
  51/52-char Base58 `5/K/L` windows (checksum then EC).
- **Control:** throwaway digit-free WIF encoded as cells (UPPER letter + parity digit giving the right case),
  pushed through case rule → emission → scan → decode: **round-trip True, key recovered True**.
- Note: `0` is not a Base58 character, so an exact `9vw04` can never sit inside a valid WIF — it must be
  `9vwo4`/transformed. The normalization handles this.

## Counts
| | |
|---|---|
| streams generated | 320,320 |
| unique streams | 39,879 |
| **exact `9vw04`** | **0** |
| normalized `9vwo4` | 0 |
| case-fold variants (`9VW04` …) | 0 |
| streams containing lowercase `vw` | 1,484 |
| contain a 4-char slice of the token (`9vwo`/`vwo4`) | 18 |
| contain a 3-char slice | 291 |
| token-window EC checks | 0 |
| regex WIF-window checks (checksum→EC) | 279,828 |
| hits | 0 |

## Feasibility — can the rule make lowercase `v` then `w`?
V and W are always adjacent in every row (…U V W Y…). Per rule, rows where both are lowercase (original grid):
- **Fixed-r p-parity rules** (`ord`/`alpha` + r0 or r0+1, and inverted): **0 rows — structurally impossible**
  (p(V),p(W) differ by 1 so they always get opposite case).
- **Digit parity:** rows **1, 6, 8, 14** (V,W both odd; 4/21 ≈ chance 5.25). Inverted digit parity: rows 0,2,5,11,12,15,16,18,20.
- **p+digit variants:** ord → rows 3,4,7,9,13,17,19; alpha → row 10 (inverted swaps them).

Neighbours of the digit-parity rows (cells before V / after W):
- r1: `S0 T4 U5 | V9 W3 | Y6 Z2 R7` · r6: `S0 T6 U8 | V3 W5 | Y1 Z9 R2` · r8: `S1 T5 U2 | V7 W9 | Y0 Z4 R6` · r14: `S4 T8 U1 | V3 W5 | Y7 Z9 R6`.

So the rule **can** produce `vw`, but a leading `9` + trailing `04` is the constraint. Under digit parity,
9 is odd (lowercase cell) while 0 and 4 are even (uppercase cells); no single-class emission emits the
digit 9 *and* the digits 0,4 while also emitting letters v,w from lowercase cells. Only row 8 has `Y0 Z4`
after the V,W pair.

## Best partial
**Row 8, `lo:L,up:d`, row-major (orig and sheet variants): `…2vw04…`** (row reads `s t 2 v w 0 4 6`): the
`vw04` part falls out of the rule naturally (Y0,Z4 even→uppercase→emit digits; V7,W9 odd→lowercase→letters).
Leading char is U's digit **2**, token needs **9**, and under this emission 9 could never be emitted (odd →
letter). Chance of a `?vw04` somewhere across 21 rows ≈ 5%, so it is not evidence; it is the same row-8
near-miss as HYP-041 (`2vw04`), now with the exact lowercase it implied.

## Verdict (one line)
Digit-parity case is *locally* consistent (it yields lowercase `vw04` in row 8) but **not** consistent with the
full token — no stream anywhere yields `9vw04`; the 9/0/4 parity split and the fixed-r rules' V/W parity clash
rule it out as the complete rule.

## Next unblock
Author still needs to define the *emission* (which cells print letter vs digit, and where the leading `9` comes
from). Question for Expert: "Under digit-parity case, which cell contributes the `9` before `v`, given U's digit
there is 2 in the only row where V,W,Y,Z give `vw04`?" — or whether the token spans two rows / the hole.
