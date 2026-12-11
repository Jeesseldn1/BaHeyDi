# Round 1 — AI-consulted case rules (2026-12-11, Asia/Singapore)

**Goal:** Test four deterministic, parameter-free CASE-assignment rules proposed by Claude / ChatGPT as fixed layers (no post-hoc tuning), applied to existing extraction pipelines + direct row-major read.

**Canonical data:** `clues/grid_meta.json` (chars + colours). `grid_colours.json` not used for labels (known wrong). Scripts: `research/scripts/round1_case_rules.py`, helpers `_canon.py` / `common_gf.py` / `hyp1517_common.py`.

**Hit policy:** checksum-valid address match → `SOLUTION.txt` mode 600 only. This run: **SOLUTION.txt untouched / absent.**

---

## AI proposals (summarised)

| ID | Source | Rule (fixed before results) | Inverse also run? |
|---|---|---|---|
| **R1** | Claude #1 | ORDER = keyed block `K=ROBMJKHLXQNP` + alphabetical remainder `REST=ACDEFGISTUVWYZ`. Letters in K → **uppercase**; REST → **lowercase**. | Yes (`R1_inv`) |
| **R2** | **Both AIs** (agreed) | Colour from `grid_meta.json`: white letter glyph → **lowercase**; blue / lavender(purple) / grey letter glyph → **uppercase**. Digits unchanged. | No |
| **R3** | ChatGPT #1 | 180° / half-sequence on 525-cell row-major index: `idx<262` upper, centre `idx=262` upper, second half lower. | Yes (`R3_inv`) |
| **R4** | Parity (task) | Lowercase iff `(r+c) mod 2 == 1` (0,0 top-left). | Yes (`R4_inv`) |

**Agreement:** Only **R2 (colour → case)** was proposed by both AIs. R1 is Claude-only; R3 is ChatGPT-only; R4 was included as a cheap geometric baseline.

### ORDER decomposition check (R1 premise)

- `ORDER = TUVWYZROBMJKHLXQNPACDEFGIS`
- `K+REST = ROBMJKHLXQNPACDEFGISTUVWYZ`; rotate so T is first → exact `ORDER`
- `REST` is alphabetical; `K` and `REST` partition the 26 letters
- **Holds:** yes

### Prior coverage note (R4)

- Registry / NOTES already record **row parity** and **pink-digit parity** case maps (MISS).
- Exact **`(r+c) mod 2` letter-case** was **not** found as an isolated registry entry → run anyway (cheap).

---

## Data verification (Claude factual claims)

| Claim | Result |
|---|---|
| Colour is a pure function of letter | **True** — each of 26 letters has exactly one (letter_colour, digit_colour) pair across all cells |
| O → grey; M/G → blue; N → lavender; else white letter / pink digit | **True** (meta label for N is `purple` = lavender) |
| Pink digit hue ~296°±0.8 | **Mean/median yes, literal band no.** n=445 pink digit glyphs: mean **296.32°**, median **296.17°**, σ≈1.07°. Within ±0.8° of 296: **246/445 (55%)**; within ±2°: **410/445**. So “~296°” is fair; “±0.8” as a hard envelope is not. |

---

## Pipelines applied (per rule, fixed)

1. **Direct row-major:** cased pairs / letters-only / glyphs (`0→o`), ± reverse; full WIF window scan (prefix K/L/5)
2. **Mask-focused (HYP-006 family):** same streams + case-selection streams (keep only lower / only upper pairs or letters); dual-token gap-25 / 36-char mask count for `9vw04` and Base58 form `9vwo4`
3. **Skip / stride (item 29 family):** N∈{2..26,29,36,50} × offs\<4 × ±rev on b58-filtered cased streams
4. **HYP-018 family:** Cayley baby/giant walks emitting **cased letters** (and letter+digit); WIF windows + SHA256/dSHA256 scalars

---

## Results table

| Rule | Anchor consistency (all V/W cells lowercase) | V/W lower count | Mask36 windows (`9vw04`/`9vwo4` gap-25) | Token mentions | Skip streams | H18 traces | Checksum-valid WIF | Address hit |
|---|---|---|---|---|---|---|---|---|
| R1 | **PASS** | 42/42 | 0 | 0 | 358 | 120 | no | no |
| R1_inv | FAIL | 0/42 | 0 | 0 | 358 | 120 | no | no |
| R2 | **PASS** | 42/42 | 0 | 0 | 358 | 120 | no | no |
| R3 | FAIL | 21/42 | 0 | 0 | 358 | 120 | no | no |
| R3_inv | FAIL | 21/42 | 0 | 0 | 358 | 120 | no | no |
| R4 | FAIL | 21/42 | 0 | 0 | 358 | 120 | no | no |
| R4_inv | FAIL | 21/42 | 0 | 0 | 358 | 120 | no | no |

**Oracle totals (all rules):** 8,715 unique Base58-legal WIF windows, **0** Base58Check-valid; 5,040 unique EC scalars, **0** pubkey/address hits. Elapsed ~0.4s (CPU-light; window caps respected; no sweep hit the 12-min deadline).

Machine log: `research/ai_consult_2026-12-11/round1_case_rules.json`.

---

## Registry IDs

| ID | Rule | Outcome |
|---|---|---|
| HYP-024 | R1 keyed-vs-sorted case | tested / rejected (anchor-consistent; 0 checksum / 0 address) |
| HYP-025 | R2 colour→case (both AIs) | tested / rejected (anchor-consistent; 0 checksum / 0 address) |
| HYP-026 | R3 half-sequence / 180° case | tested / rejected (anchor-inconsistent on V/W; 0 checksum / 0 address) |
| HYP-027 | R4 (r+c) parity case | tested / rejected (anchor-inconsistent on V/W; 0 checksum / 0 address) |

---

## Judgment (next question for the AIs)

R1 and R2 are the only rules that make **every** grid V/W lowercase, so they can even produce the published mask token’s case; R3/R4 cannot without an extra selection step and should not be re-asked as whole-grid case maps. Yet even R1/R2, under every existing extract we already trust (direct, mask-shaped, skip-N, HYP-018 letter walks), yield **zero** mask-shaped dual tokens and **zero** checksum-valid WIFs — so case-on-top-of-the-old-extract is not enough. The productive next question for both AIs is: **given that a colour-or-keyed case layer alone never forms `9vw04`/`9vwo4` twice at gap 25 in those pipelines, what is the smallest additional *selection or transposition* (not a new free case parameter) that places the two anchors — and can that step be fixed from the intentional-misspelling legend (HYP-020) before any further grind?**
