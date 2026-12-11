# Hypothesis registry — BaHeyDi / 9vw04

**Purpose:** Track major research leads with stable IDs, status, and links to prior experiments.
**Rule:** Hypotheses are not established solutions. Consult [`GROK_EXPERT_STEP.md`](../GROK_EXPERT_STEP.md) and [`NOTES.md`](../NOTES.md) before repeating a test.
**Companion:** [`BaHeyDi_research_findings_and_clue_map.md`](BaHeyDi_research_findings_and_clue_map.md) (evidence classification + reproducibility).

Status vocabulary (defined):

| Status | Meaning |
|---|---|
| **open** | Plausible, not yet given a discriminating test under the stated representation |
| **partially supported** | A structural claim reproduces; mechanism / solving role remains unproven |
| **tested** | The stated construction was run; see Prior work for the result |
| **rejected** | The stated construction failed its success criterion (usually 0 pubkey/WIF matches) |
| **unresolved** | Depends on missing source material (video frame, exact author referent, etc.) |
| **similar-already-failed** | Close variants already rejected; treat as low priority unless a *new* distinguishing claim is stated |

Do not assign numeric confidence percentages.

---

## HYP-001 — Digit lag 28/29 and 2D offsets (1,+3)/(1,+4)

| Field | Content |
|---|---|
| **ID** | HYP-001 |
| **Status** | partially supported (rates verified); mechanism **weak/open** after item 43 predictive test |
| **Evidence** | Canonical digit matrix from `clues/grid_meta.json`; historical note in `NOTES.md` (BONUS structural finding); schematic [`geometric_lag_relation.svg`](geometric_lag_relation.svg); recalculation [`results/lag_stats.json`](results/lag_stats.json) |
| **Hypothesis** | Digits of the 21×25 pair matrix, flattened row-major (`i = 25r + c`), show elevated equality at linear lags 28 and 29, which (when `c+3` / `c+4` stay in-range) are the same cells as 2D offsets `(1,+3)` and `(1,+4)`. One possible interpretation is that this encodes a transition rule; another is layout artefact. |
| **Prediction** | If the rates are real under that representation: lag-28/29 and (1,+3)/(1,+4) equality ≈ 0.21, well above chance 0.10 and above shuffled nulls. If they encode a generative cipher step: a fixed local rule should *predict* held-out digits (not merely correlate). |
| **Test** | `research/scripts/compute_lag_stats.py` (recomputes rates + nulls). Predictive follow-up: fit a candidate transition and score held-out accuracy — **not run in this audit**. |
| **Falsification** | Rates ≈ chance under the claimed representation → observation withdrawn. Predictive accuracy ≈ chance on held-out cells → mechanism rejected even if rates remain elevated. |
| **Prior work** | Rates first reported in `NOTES.md`. Selector / walk uses of (1,+3)/(1,+4): `GROK_EXPERT_STEP.md` items **30** (fixed-geometry lattice walks, 0), **9–10** (Cayley / digit walks, 0), `tools/pass_grok_algos.py` shift-match (non-generative). **Do not repeat** whole-grid (1,+3)/(1,+4) walks without a new distinguishing claim. |
| **Next action** | Smallest useful new test: a *predictive* model of digit(r+1,c+3) from local context with a pre-registered accuracy threshold — or retire the mechanism reading and keep the rates as a verified structural fact only. |

---

## HYP-002 — Rainbow as ordered sequence / permutation

| Field | Content |
|---|---|
| **ID** | HYP-002 |
| **Status** | **tested / rejected** for colour-rank order & ORDER-rotation streams (item 41); colour-filter still similar-already-failed |
| **Evidence** | Author: “I don’t really like rainbows” (`clues/sources/gemfinderofx-2024-12-22.md`); “I don’t like rainbows is a hit” (`…2025-01-13-1878634169410203733.md`); rainbow GIF + table+`#` (`…2026-11-16-2122181658984284485.md`, `…2026-11-24-2125092863038124541.md`) |
| **Hypothesis** | “Rainbow” may specify an ordered finite sequence / permutation / colour-rank key, not only a colour filter. |
| **Prediction** | A single, pre-specified colour order maps consistently onto at least two independent artifact regions and improves a predefined validation metric. |
| **Test** | Inventory exact colour order assumed; fix start/direction from artifacts before looking at candidates; compare to image colour data from `grid_meta.json:colours`. |
| **Falsification** | No stable order can be fixed without post-hoc choices; or every fixed order fails the pre-registered check. |
| **Prior work** | Colour×skip / de-rainbow / colour-code streams: `GROK_EXPERT_STEP.md` items **1, 28, 31**. Rainbow-style hash reductions / chains: items **12, 24, 34**. Cayley “rainbow walk”: item **9**. Media forensics on `table.jpg` / `rainbow.mp4`: item **25**. |
| **Next action** | Write the exact order under test (with source) before any new run. Do not re-run colour filters or shallow hash chains with cosmetic parameter changes. Kryo K10 (01:13–01:46) considered and dismissed rainbow tables after the author’s “não gosto de arco-íris” — third-party context only. |

---

## HYP-003 — Repeated rainbow references as iteration / multi-stage ops

| Field | Content |
|---|---|
| **ID** | HYP-003 |
| **Status** | open (iteration reading); multi-depth chain variants **tested / rejected** for specific reductions |
| **Evidence** | Author: “the main thing is utility of the repeated hints 🌈” (`clues/sources/gemfinderofx-2026-11-24-2125356189613781186.md`) |
| **Hypothesis** | Repetition itself may encode repeated application of a transform, repeated selection, or multiple stages — not merely emphasis. |
| **Prediction** | The number/spacing of rainbow references matches a pre-specified iteration count or stage list that is independently fixed by artifacts. |
| **Test** | Ledger every rainbow reference (date, wording, medium). Only then map count → parameter. Success = predefined validation (pubkey match), not visual resemblance. |
| **Falsification** | Iteration counts chosen after seeing outputs; or every independently fixed count fails validation. |
| **Prior work** | Depth 51/52/53 hash-reduction chains: item **12**. Textbook rainbow R_i chains: item **24**. Shallow L=1..6 distinct R_i: item **34** (0). Expert #2 two-token rainbow endpoints: item **15** REJECTED, not run (no reduction function / finite table in archive). |
| **Next action** | Finish the rainbow-reference ledger. Do not revive items 12/24/34. |

---

## HYP-004 — Announcement numerics (0.02 BTC ≈ $2,000)

| Field | Content |
|---|---|
| **ID** | HYP-004 |
| **Status** | open |
| **Evidence** | Verbatim announcement: `clues/post_2024-12-21.txt` / `clues/sources/gemfinderofx-2024-12-21.md` — “0.02 bitcoin ≈ $2,000.00”. On-chain prize ≈ 0.0202076 BTC (`NOTES.md`). |
| **Hypothesis** | The displayed ratio \(2000 / 0.02 = 100000\) (or the decimal formatting) may be a scale / fixed-point / index cue. |
| **Prediction** | The ratio (or exact formatting) explains another independently observed property without free parameters. |
| **Test** | Preserve exact punctuation; test the ratio only against structures fixed by other clues; do not reinterpret with live FX rates unless the author named a date/rate. |
| **Falsification** | No independent property is explained; neat integer alone is insufficient. |
| **Prior work** | Broad brainwallet / post-text hashes including amounts: early `NOTES.md` passes + item **3**; announcement positional streams: item **17**. None established a role for the ratio. |
| **Next action** | One narrow test that uses 100000 (or the exact strings `0.02` / `$2,000.00`) as a *parameter of a construction already motivated elsewhere* — or leave parked. |

---

## HYP-005 — “Brian” as identifier distinct from “brain”

| Field | Content |
|---|---|
| **ID** | HYP-005 |
| **Status** | open (proper-name reading); brainwallet phrase sweeps **tested / rejected** for large phrase lists |
| **Evidence** | Author: “Nope just your Brian and everything in the post” (`clues/sources/gemfinderofx-2025-01-09.md`); “the spelling is incorrect on purpose” (`…2025-01-13-1878635172754788512.md`) |
| **Hypothesis** | “Brian” may be a proper-name / five-value vector, not only a misspelling of “brain”. Alphabet-position numerology alone is weak. |
| **Prediction** | A source-grounded referent (or a five-stage structure independently fixed) uses BRIAN without collapsing to “brain”. |
| **Test** | Keep Brian and brain readings separate. Prefer author-context referents before A=1 indices. |
| **Falsification** | Only post-hoc numerology; or every non-brain reading fails a pre-registered check. |
| **Prior work** | Brainwallet phrase families: `NOTES.md` pass 2026-12-07f; misspelling / Brian→brain paths: `GROK_EXPERT_STEP.md` items **13–14**. |
| **Next action** | Search author-context for a grounded “Brian” referent; do not re-run large brainwallet lists. |

---

## HYP-006 — Mask geometry and 25-position token spacing

| Field | Content |
|---|---|
| **ID** | HYP-006 |
| **Status** | structure verified; coordinate/overlay readings **tested / rejected** (item 42); deeper role still open only with a new claim |
| **Evidence** | Author mask illustration: `clues/sources/gemfinderofx-2025-01-02.md`. Validator: `research/scripts/validate_mask.py`. Kryo discusses the dual five-character token (“9 ww4” ASR) at 02:01–02:48 in `clues/kryo_ZVqCO1ZCHus_transcript_pt.txt` (K11) — third-party only. |
| **Hypothesis** | Mask `******9vw04********************9vw04` (36 chars; tokens at offsets 6 and 31; separation 25) may map onto the 25-pair row width or another 36-symbol object. It is **not** established as a WIF template. |
| **Prediction** | If geometric: the 25-gap is intentional and aligns with an independently fixed 25-wide object. If template: a defined fill rule yields a checksum-valid WIF matching the published pubkey. |
| **Test** | Confirm mask text; test position-map readings against non-WIF 36-symbol objects first. |
| **Falsification** | Fill/selection rules fail validation; 25-gap explains nothing beyond coincidence with row width. |
| **Prior work** | Mask fills / skeletons / dual-token embeds: items **4, 8, 20, 23, 32**. Policy: stop hunting literal ASCII `0` inside valid Base58 WIF (item **23**). |
| **Next action** | Prefer non-WIF interpretations of the 36-slot object, or derived digests that *retain* literal `0` in inputs/salts. |

---

## HYP-007 — Shanks / BSGS as clue (search method vs encoded operation)

| Field | Content |
|---|---|
| **ID** | HYP-007 |
| **Status** | open (clue-to-operation reading); many BSGS-*flavoured walks* **rejected**; ECDLP on the published pubkey is **out of scope / rejected as approach** |
| **Evidence** | Author: Daniel Shanks / “baby step giant step” “very important” (`clues/sources/gemfinderofx-2025-01-13-1878634169410203733.md`); meme `clues/shanks.jpg` (stock imgflip — item **25**). |
| **Hypothesis** | Distinguish (a) using BSGS as a generic search algorithm over a *defined* finite group from (b) the puzzle encoding a specific baby/giant stride. Do **not** assume ECDLP on the published compressed pubkey. |
| **Prediction** | A stated group, base, target, and stride pair yields a discrete-log-like relation whose solution validates against the published target — with parameters fixed before search. |
| **Test** | Write (group, base, target, baby stride, giant stride) first. Only then compute. |
| **Falsification** | No well-defined group; or every fixed stride family fails validation. |
| **Prior work** | H1 pair permutations / strides: item **6** (retired). Lattice walks including (1,±3)/(1,±4): item **30**. Media OCR of chalkboard: item **25** / reject list. |
| **Next action** | Only reopen with an explicitly defined group operation grounded in artifacts (ORDER cycle alone is not enough). |

---

## HYP-008 — Literal zero vs Base58 WIF (“appears as is”)

| Field | Content |
|---|---|
| **ID** | HYP-008 |
| **Status** | unresolved (referent); silent `0→o` rewrites and literal-`0`-in-WIF hunts **rejected as policy** |
| **Evidence** | Author: “Yes it is a 0 ( zero ) not a “o” and yes it appears as is in the WIF” (`clues/sources/gemfinderofx-2026-11-16-2122436606015713739.md`); later: “not taking things at face value” / “even if technically not correct” (`…2026-11-21.md`). Base58 alphabet excludes `0OIl`. Early third-party confusion: Kryo K11 (`clues/kryo_ZVqCO1ZCHus_transcript_pt.txt` 02:01–02:48) argues the dual-token example can’t be hex or Base58 WIF — **his** reading, not the author’s. |
| **Hypothesis** | Literal `0` belongs to an intermediate / salt / nonstandard representation, **or** “WIF” is used loosely. Exact referent of “the WIF” / “answer string” is not established. |
| **Prediction** | Constructions that keep ASCII `0` in intermediates and derive a 32-byte digest / standard WIF can match the published pubkey without putting `0` in Base58 text. |
| **Test** | Never silently rewrite `0→o`. Validate candidates with `tools/check.py` against the published address/pubkey (do not print secrets into docs). |
| **Falsification** | Claiming author self-contradiction without fixing the referent; or requiring `0` inside Base58Check WIF text. |
| **Prior work** | “0 as is” literal readings: item **5**. Wildcard Base58 fill (policy shift): item **23**. Dual embed `9vwo4`: item **32**. |
| **Next action** | Treat as unresolved question; keep `0` literal in intermediates; prefer derived digests. |

---

## HYP-009 — Kryo 42×21 geometry

| Field | Content |
|---|---|
| **ID** | HYP-009 |
| **Status** | unresolved (third-party / possible miscount); **canonical grid remains 21×50 glyphs** |
| **Evidence** | Transcript «tem 42 colunas e 21 linhas isso dá 53 dígitos»; `dados.txt` frame «42 COLUNAS DE TUDO» (`clues/kryo_frames/frame_03m29s.jpg`). Digit-only canvas ~42-wide (`frame_03m08s.jpg`). Canonical audit remains 21×50 glyphs. |
| **Hypothesis** | Kryo’s 42 may mean a different unit (selected columns, cropped region, pairs-minus-something, OCR window) — or a counting error. The spoken “53 dígitos” cannot be `42×21` (882) and must not be used as a premise (ASR or slip). |
| **Prediction** | If verifiable: a defined counting rule on `puzzle.jpg` yields 42 columns without changing the audited 50 glyph slots. |
| **Test** | Re-watch / re-count with screenshots; do not alter canonical dimensions to fit. |
| **Falsification** | No counting rule yields 42; treat as erroneous third-party count. |
| **Prior work** | Repository audit: `clues/pass_grid_audit.json` (21×50 PASS). Related Kryo table: K01–K11 in research findings §B2. |
| **Next action** | Optionally re-count digit-only vs glyph slots on `puzzle.jpg`; do not change canonical dimensions without evidence. |

---

## HYP-010 — Reverse rainbow-table lookup direction

| Field | Content |
|---|---|
| **ID** | HYP-010 |
| **Status** | **tested / rejected** for reverse lookup over artifact X + families A–E L=1..6 (item 39) |
| **Evidence** | Wikipedia-style rainbow tables have a reverse lookup phase; author table+`#` + repeated 🌈. Logged in `GROK_EXPERT_STEP.md` item **34** tail and NOTES HOLD entries (2026-12-11). |
| **Hypothesis** | Forward chain reductions already failed; a *reverse* lookup (endpoint table → regenerate chain for preimage) might still be the intended reading. |
| **Prediction** | With a **defined plaintext space** and **endpoint table**, reverse lookup yields a preimage that validates. |
| **Test** | Must specify before running: plaintext alphabet/space, reduction R_i, chain length L, endpoint store, success = pubkey/address match. Differs from items 12/24/34 by lookup direction, not by another forward depth sweep. |
| **Falsification** | No finite table/plaintext space can be fixed from artifacts (item **15** already rejected Expert #5 on that basis once); or a fully specified reverse run returns 0. |
| **Prior work** | Forward chains: items **12, 24, 34**. Expert #5 reverse direction previously **REJECTED, not run** for lack of reduction/table in archive (item **15**) — reopening requires supplying those definitions from artifacts, not inventing them. |
| **Next action** | Only run if plaintext space + endpoint rule are artifact-grounded; otherwise keep HOLD. |

---

## HYP-034 — Reverse rainbow lookup, MIXED distinct per-column reductions, grid-artifact starts

| Field | Content |
|---|---|
| **ID** | HYP-034 |
| **Status** | **tested / rejected** (`tools/pass_hyp010b_reverse_mixed.py`, log `clues/pass_hyp010b_reverse_mixed.json`) |
| **Evidence** | 2026-12-08 @GemfinderOfX posted the standard Wikipedia rainbow-table diagram (3 chains, alternating H with THREE DISTINCT reductions R1/R2/R3) and replied "Rainbow table my friend". Prior item 34 (forward) used ONE reduction family per chain; HYP-010 (reverse) used artifact space X without grid rows/columns. |
| **Hypothesis** | The intended reading is a reverse lookup whose chain cycles 3 genuinely distinct reductions per column (R1 arith, R2 byte-rotate, R3 base58/WIF), with starts/endpoints drawn from grid artifacts (21 rows, 25 columns, per-row missing letters SIGFEDCAPNQXLHKJMBORZ, mask, token). |
| **Test** | R1=((int_BE(h)+k) mod n)BE32, R2=byte left-rotate by k, R3=base58(h) 52-char window from k mod len. Chain col k uses R_{(k-1)%3}; orderings fwd(R1R2R3)+rev(R3R2R1); hashes SHA256/dSHA256; depth 6. Starts = 124 grid artifacts. Reverse: for each target hash (HASH160, sha256(pub), sha256(h160), dsha(pub), pub x-coord) and column position p, candidate=R_p(H*), EC-check, walk to endpoint, look up endpoint table, regenerate on hit. Every reduced value WIF-checked (Base58Check) and matched vs mask ******9vw04********************9vw04. |
| **Result** | **MISS.** 124 starts, 120 reverse walks, 14,892 unique EC checks, 1,112 WIF checksum checks (0 valid), 0 endpoint-table hits, 0 mask-window matches, 0 key/WIF hits. Self-test PASS (planted h/x/WIF at various columns all detected; mask pos/neg; reduction unit checks). SOLUTION.txt untouched. |
| **Falsification** | Fully-specified reverse run with distinct reductions + grid starts returned 0 — done. |
| **Prior work** | Forward distinct-R_i: item 34 (5adfbe7). Reverse over artifact X families A–E: HYP-010 (a487ac4). This adds mixed-R + grid-artifact starts, both previously untested. |
| **Next action** | Do not re-run rainbow families with cosmetic parameter changes. Rainbow-table clue family is now broadly exhausted (forward single-R, reverse artifact-X, reverse mixed-R grid). |

---

## HYP-035 — HYP-020 legend as concrete procedures (+ HYP-023 hash framing)

| Field | Content |
|---|---|
| **ID** | HYP-035 |
| **Status** | **tested / rejected** (`research/scripts/hyp020_legend_procedures.py`, log `research/legend_2026-12-11/hyp020_legend_procedures.json`) |
| **Procedure family** | BASE {letters, digits, glyph-interleaved} x ORDER {row-major, column-major, BSGS baby-residue-first with m=ceil(sqrt 525)=23} x SELECT {none; drop N cells; keep only N cells; drop N+I cells; drop N letter glyph keep digit} (hint->hit, an->a, image->imagine drop/add N,I) x TRANSPOSE {none; literal ai->ia; brain->Brian shape = swap 3rd/4th in each aligned group of 5; swap every adjacent pair} x CASE {all upper; all lower; first-symbol upper (Shanks initial); row-initial upper; BSGS giant positions i%m==0 upper; inverse}. Applied in clue order select -> transpose -> case. No tuned parameters (m, group size 5, N/I fixed by the legend; row width by the grid). |
| **Checks** | token 9vw04 / transposed 9v0w4 (case-insens, O==0): single, gap-25 dual, 36-mask windows (offsets 6 and 31); every 52-char (K/L start) / 51-char (5 start) Base58 window, digit 0 -> o, Base58Check + address; HYP-023: sha256 and dsha256 of whole string, each source-row segment, and lower/upper variants, as private key -> address. |
| **Result** | **MISS.** 936 procedures (450 unique strings), 0 occurrences of 9vw04 or 9v0w4 in ANY output (not even one anchor, let alone dual), 0 mask windows, 2,308 WIF-shaped windows -> 0 checksum-valid, 10,052 unique hash->EC keys -> 0 address hits. Self-test PASS. SOLUTION.txt absent. |
| **Interpretation** | Legend-forced select/transpose/recase on face-value symbols cannot even synthesise the anchor, so the missing piece is the cell->symbol map (how a letter+digit pair yields one WIF char), not selection, transposition or case on top of face values. Only near-pattern found: row 3 digits W=0,next=4 (prev=2, not 9) — chance-level. |
| **Next action** | Do not re-run select/transpose/recase over face-value letter/digit streams. |

---

## HYP-036 — Constraint solve for the cell->symbol map f(letter, digit[, r, c]) (+ read orders, + multi-pair)

| Field | Content |
|---|---|
| **ID** | HYP-036 (a: f-family, row-major gap 25; b: Claude "BSGS combine" + whole family under 10 read orders) |
| **Status** | **tested / rejected** (`research/scripts/hyp036_pair_symbol_solve.py`, `hyp036b_read_orders.py`; logs `research/legend_2026-12-11/hyp036*.json`) |
| **Family** | idx = (a*I + b*D + g*Mrow + h*Col + k) mod |A|; I = ORDER index, D = digit, Mrow = (25-r) mod 26 (missing-letter index), a in {0,1,-1,10}, b in {0,1,-1,10,26}, g,h in {0,1,-1}; A in {Base58 (target 9vwo4), 0-9A-Za-z, A-Za-z0-9, ORDER+digits, digits+ORDER (case-insens)} = 855 f. Contains B58[(10I+D)%58], B58[(26D+I)%58] (Claude BSGS combine and swapped), digit-as-step I+-D, +-Mrow offsets. Pure-ORDER / pure-digit alphabets excluded by construction (cannot spell 9vw04). k solved per placement (k=0 = parameter-free tier). |
| **Placements** | 496 wrap placements (p and p+25 in row-major, 5-symbol windows incl. row-end wrap) incl. 420 in-row adjacent-row same-column; plus 9 other read orders in HYP-036b: RM_rev, CM, CM_rev, BSGS(m=23), BSGS_rev, ORDER_row, ORDER_col, ZZ_row, ZZ_col. |
| **Result** | **0 of 855 f survive all 10 anchor chars (k free or k=0) in any order.** Best partial under one k: 6/10 (RM), 7/10 (ORDER_row) = null level (shuffled-grid mean 5.8, p95 6.0, max 7; 300 digit-shuffles + 300 pair-shuffles for RM; 12+12 for the 10-order union, where 7 also appears in 17-33% of nulls). Null strict survivors: 0. Claude maps: 0 exact 9vwo4 in all 10 orders x 2 maps; best dual partial 3-4/10; WIF windows 0 checksum-valid; 0 address hits. Full read of all 855 f on the real grid (row- and column-major): 0 token, 0 mask, 14,703 WIF-shaped windows, 0 valid. Multi-pair (2 or 3 pairs -> 1 symbol, 7 combiners, all alignments, same anchors 25 symbols = k rows apart): 0 survivors, best 4/10 vs null mean 4.6-4.8, p95 5. |
| **Structural finding** | In row-major order p and p+25 are the same column in adjacent rows, and letters there differ by exactly one ORDER step (26 vs 25). Any f using the letter gives different symbols at the two anchors unless it cancels the row via Mrow (I - Mrow = col+1 mod 26), which discards the letter and leaves only column position + digit; digits at both anchors would then have to coincide by luck. A 10-character dual anchor is therefore not producible by one-symbol-per-pair f of this kind. |
| **Next action** | Do not extend the f-family with more coefficients (multiple-testing noise: null already reaches 6-7/10). The 25-apart anchor is probably NOT a same-column pair relation in pair space; it may live in the final WIF string only (after selection/compaction), so the open problem is the selection/compaction map, not f. |

---

## HYP-037 — Compaction / effective-row-stride: can two 9vw04 anchors land 25 apart in a compacted stream?

| Field | Content |
|---|---|
| **ID** | HYP-037 |
| **Status** | **tested / rejected** (`research/scripts/hyp037_compaction_stride.py`, log `research/legend_2026-12-11/hyp037_compaction_stride.json`) |
| **Structure** | Each row has 26 ORDER slots and 25 cells; the missing slot is slot 25 = the END of the row (letter ORDER[(25-r)%26]); seam neighbours are the last cell (col 24) and first cell (col 0). Deletion classes K = {N, I, C0, C24}; placeholder at the missing slot gives stride 26; deleting a class gives stride 24/23/22. |
| **Rules** | kinds {letters+digits glyphs, letters only, digits only} x letter-glyph deletion set (16 subsets of K) x digit-glyph deletion set (16) x placeholder {0,1,2 glyphs} = 864 distinct compacted streams, face-value symbols, row-major; O==0, case-insensitive. |
| **Test** | token 9vw04 and transposed 9v0w4: any occurrence; two tokens exactly 25 symbols apart (and 50); 36-mask windows (offsets 6, 31); partial-match scores (best 5-window match and best dual-25 match out of 10). Null: 100 digit-shuffled + 100 pair-shuffled grids through the same 864 rules. |
| **Result** | **MISS.** 0 token occurrences in any of 864 streams (real and null alike), so 0 dual-25, 0 dual-50, 0 mask, 0 survivors (nothing to full-read). Partial: best single window 3/5 and best dual-25 5/10 on the real grid = null (means 2.7-2.8 and 4.2, max 3 and 5). SOLUTION.txt absent. |
| **Interpretation** | With face-value symbols, even ONE 9vw04 cannot be produced by any N/I/seam deletion or stride change: the token needs the digit glyph of the V cell removed and the letter glyph of the cell after W removed, i.e. a rule that treats the V/W/Y cells specially, which none of the legend or missing-slot classes provides. The 25-apart anchor is not explained by row stride. |
| **Next action** | Closed with HYP-035/036. Further progress needs a new author artifact (see `research/STATE_2026-12-11.md`). |

---

## HYP-038 — Digit-lattice generator model: read the exceptions / followers of the (1,+3)/(1,+4) copy rule

| Field | Content |
|---|---|
| **ID** | HYP-038 |
| **Status** | **tested / rejected** as a key source; **confirms** the lattice signal is real (`research/scripts/hyp038_lattice_exceptions.py`, log `research/legend_2026-12-11/hyp038_lattice_exceptions.json`) |
| **Model** | digit(r,c) = (digit(r-1, c-off) + s) mod 10, off in {3,4}, no wrap (predictable = r>=1, c>=off). Follower = matches; exception = predictable but differs. Best shift s* maximises followers. |
| **Rule fit vs null** | off=3: best s* = 0, 94/440 followers (21.36%); off=4: s* = 0, 88/420 (20.95%). Shift 0 is optimal (the copy is exact, not shifted). Null (200 digit-shuffles): follower mean ~42, max 59-68, p95 ~53-54; **0 of 200 shuffles reach the real follower count** (frac >= real = 0.0). So the (1,+3)/(1,+4) exact-copy structure is statistically real, not multiple-testing luck. |
| **Exceptions / followers read** | Both the exception set (332-346 cells) and the follower set (88-94 cells) read row-major and column-major, face-value (letter+digit) and digit-only; checked vs mask, Base58Check WIF, address, and sha256/dsha as key. **0 tokens, 0 mask windows, 0 checksum-valid WIF (66/57 WIF-shaped windows), 0 address hits.** |
| **Shape** | Exceptions are dense (mean nearest-neighbour 1.0) — no sparse plant. Followers: mean NN ~1.16, row_std ~3.5, col_std ~2.2 — no obvious glyph/shape, no clustering beyond the lattice geometry itself. |
| **Result** | **MISS** for key recovery. The lattice signal is confirmed significant but neither the rule-followers nor the rule-breakers, as read here, encode the WIF, the mask, or the key. SOLUTION.txt absent. |
| **Interpretation** | The ~21% exact-copy at (1,+3)/(1,+4) is almost certainly a side effect of how the digit field was generated (it is far above chance and unreachable by shuffles), but the payload is not simply the matching or non-matching cells in reading order. If it matters, the information is in how the generator was seeded, not in a direct read of the two cell classes. |
| **Next action** | Do not re-read exception/follower cell classes in more orders. Any further lattice work should model the generator's seed/state, and only with a new author artifact that defines the digit source. |

---

## HYP-039 — Non-Base58 encodings (base36 / base62 / hex / decimal / brainwallet) for "0 appears as is"

| Field | Content |
|---|---|
| **ID** | HYP-039 |
| **Status** | **tested / rejected** (`research/scripts/hyp039_nonb58_encodings.py`, log `research/legend_2026-12-11/hyp039_nonb58_encodings.json`) |
| **Evidence** | Author: "0 appears as is" vs Base58 having no 0; solver1998 joke "maybe wif in base36" (2026-12-11). If the key is not Base58 WIF, a literal 0 can sit in the string. |
| **Encodings** | B36 (0-9A-Z case-insensitive); B62A (0-9A-Za-z); B62a (0-9a-zA-Z); HEX (whole string or contiguous hex runs >=8); DEC (digits extracted); brainwallet sha256 / dsha of the string (also lower/upper). Short encodings (<256 bits) tested as high-pad and low-pad 32-byte keys; note: 36 base36 chars ~= 186 bits. |
| **Candidates** | (a) mask-shaped 36-windows (token at offsets 6 and 31) and single-token-at-6 windows from face-value streams SG/SL/SD x RM/CM; (b) every 36-window of those streams (capped, sampled 3990); (c) all 21 row strings and 25 column strings (SG/SL/SD), full and truncated/padded to 36/50/51/52; literal mask filled with 0 or A; token; missing-letter string. Case variants as-is / lower / upper. |
| **Result** | **MISS.** 8,209 candidate strings; 34,634 successful non-BW decodes; 59,662 unique EC checks; 46,816 brainwallet keys; **0 mask-shaped windows** in any face-value stream (consistent with HYP-035/037); 0 address hits. Self-test PASS (planted B36 key + brainwallet detected). SOLUTION.txt absent. Runtime 2.8s. |
| **Interpretation** | Changing the alphabet of a face-value grid read does not yield the target. The "0 appears as is" tension with Base58 remains unresolved (HYP-008); base36/62 is not the fix under these reads. |

---

## HYP-040 — Evening 2026-12-11: digit-generator reverse + missing-slot WIF + XOR mask fills + shallow rainbow

| Field | Value |
|---|---|
| **ID** | HYP-040 |
| **Claim** | (a) A small LCG/LFSR/row-seed formula generates the digits (lag 28/29 as side effect) and its state is a Base58 keystream; (b) missing-slot letters `SIGFEDCAPNQXLHKJMBORZ` (± digit pairs / XOR) are a WIF seed or fragment under dual-`9vw04` mask geometry; (c) new cell→symbol mixes `xor` / `(d<<2)^I` / filters `d==r%10` etc. produce the mask; (d) shallow forward rainbow over grid plains + Shanks-ish baby steps hits the pubkey. |
| **Checks** | Agreement maximisation; sha/dsha/WIF windows; forced tokens at offsets (6,31); ≤200k EC. Plant self-test PASS. |
| **Result** | **MISS.** Best digit fit 28.8% (per-row AP, noise-fitting); LFSR best = pure lag-29 copy at 21.2% (no new law). 46.5k EC, 174k WIF cands, 0 Base58Check-valid forced fills, 0 `9vw04` in new streams, 0 hits. |
| **Evidence** | `research/PASS_2026-12-11_evening.md`, `research/scripts/pass_2026_12_11_evening.py`, `research/legend_2026-12-11/pass_2026_12_11_evening.json` |
| **Next action** | Closed as procedure set. Need new author artifact for cell→symbol. Do not re-fit small digit generators without a new structural claim. |

## Quick index — do not repeat without a new claim

See full list in [`GROK_EXPERT_STEP.md`](../GROK_EXPERT_STEP.md). Especially exhausted near these leads: items **1, 6, 9–10, 12, 23–25, 28–34**.


---

## HYP-011 — Author post “21,000,001” (rejected / unrelated — user ruling 2026-12-11)

| Field | Content |
|---|---|
| **ID** | HYP-011 |
| **Status** | **rejected / unrelated** — user ruled 2026-12-11 this post is NOT a clue (no tests run) |
| **Evidence** | https://x.com/GemfinderOfX/status/2131194763277942921 — 2026-12-11 09:10:01 Asia/Singapore — verbatim `21,000,001`. Source: `clues/sources/gemfinderofx-2026-12-11-2131194763277942921.md` |
| **Hypothesis** | Open questions only: relation to the ~21M BTC supply cap; off-by-one; index; unrelated meme. **Not** established as a hint. |
| **Prediction** | If intentional: the integer appears as a fixed parameter in a construction already motivated elsewhere. |
| **Test** | None while HOLD. If later authorised: only tests that use 21000001 as a pre-registered parameter of an independent construction. |
| **Falsification** | No independent artifact uses the integer; or author context shows non-puzzle posting. |
| **Prior work** | Not previously logged as its own experiment. |
| **Next action** | Await user before any run. |

---

## HYP-012 — “Art this is art.” secp256k1 vs NIST P-256 curve image (rejected / unrelated — user ruling 2026-12-11)

| Field | Content |
|---|---|
| **ID** | HYP-012 |
| **Status** | **rejected / unrelated** — user ruled 2026-12-11 this post is NOT a clue (no tests run) |
| **Evidence** | https://x.com/GemfinderOfX/status/2131084865080848834 — 2026-12-11 01:53:20 Asia/Singapore — text `Art this is art.` Image saved `clues/newclue/bitcoin_vs_government_HZMiZBracAEVh1D.jpg`. Decimal `b` **matches** NIST P-256 b. Credit @PiusSprenger. |
| **Hypothesis** | Open questions: contrast secp256k1 (`y²=x³+7`) vs P-256; reminder of Bitcoin’s curve; unrelated shared art. Does **not** by itself imply ECDLP on the prize pubkey (still rejected as an approach). |
| **Prediction** | If intentional: a construction that needs the curve equation / P-256 contrast beyond “use secp256k1 for validation”. |
| **Test** | None while HOLD. |
| **Falsification** | Image is generic crypto art with no puzzle linkage beyond posting. |
| **Prior work** | ECDLP-on-pubkey already rejected in `GROK_EXPERT_STEP.md` reject list. |
| **Next action** | Await user before any run. |

---

## HYP-013 — privatekeys.pw “good starting place” (tested / rejected, item 40)

| Field | Content |
|---|---|
| **ID** | HYP-013 |
| **Status** | **tested / rejected** for UTXO/page/image-derived scalars (item 40); page JPG ≡ puzzle.jpg |
| **Evidence** | https://x.com/GemfinderOfX/status/2130716105316642937 — 2026-12-10 01:28:00 Asia/Singapore. Links https://privatekeys.pw/puzzles/9vw04. Snapshot: `clues/sources/privatekeys_pw_9vw04_2026-12-11.txt`. |
| **Hypothesis** | Open questions: pointer to a public dossier; endorsement of that page’s summary; nothing new beyond known artifacts. |
| **Prediction** | If the page held a *new* exclusive clue, it would appear in the snapshot; current snapshot restates known public facts. |
| **Test** | Compare snapshot to existing `NOTES.md` / sources — documentation only (done). No grind. |
| **Falsification** | Page adds no mechanism beyond archived hints. |
| **Prior work** | Generic “privatekeys” mention in NOTES status checks; not previously a dedicated lead. |
| **Next action** | Await user; treat as pointer, not a new cipher. |

---

## HYP-014 — “Block 138,725 ifykyk” (rejected / unrelated — user ruling 2026-12-11)

| Field | Content |
|---|---|
| **ID** | HYP-014 |
| **Status** | **rejected / unrelated** — user ruled 2026-12-11 this post is NOT a clue (no tests run) |
| **Evidence** | https://x.com/GemfinderOfX/status/2130683588765188429 — 2026-12-09 23:18:48 Asia/Singapore — `Block 138,725 ifykyk`, quoting @FabianoSolana on Clavicular/Satoshi rumours. Block facts: `clues/sources/bitcoin_block_138725.json` (blockstream.info). |
| **Hypothesis** | Open questions: pointer into that block’s txs/coinbase/time; “ifykyk” cultural aside; unrelated to 9vw04. |
| **Prediction** | If intentional for the puzzle: some field of block 138725 independently matches another clue without free parameters. |
| **Test** | None while HOLD. Facts-only archive already recorded (height, hash, time, tx_count). |
| **Falsification** | No link to puzzle artifacts beyond the post existing. |
| **Prior work** | None in exhausted list. |
| **Next action** | Await user before any on-chain derivation experiments. |



---

## Structural facts (confirmed against `clues/grid_meta.json`, 2026-12-11)

- `ORDER = TUVWYZROBMJKHLXQNPACDEFGIS` is a keyed alphabet: `K = ROBMJKHLXQNP` (12 letters) + `REST = ACDEFGISTUVWYZ` (14, alphabetical), rotated so T is first: `letter(r,c) = (K+REST)[(c-r-6) mod 26]` (525/525; letter slot `0` = grey O). The letter plane adds no information beyond ORDER.
- **Correction:** omitted-letter string `SIGFEDCAPNQXLHKJMBORZ` (21 chars, one per row: `ORDER[(25-r)%26]`) = `ORDER[::-1][:21]` — the first 21 letters of the full reverse ORDER (`...YWVUT` omitted because only 21 rows), not the full reverse. `FEDCAP` = `omitted[3:9]` = reversed `ORDER[17..22]` (an external claim of `ORDER[16..21]` was off by one; that slice is `NPACDE`).
- O-helix (letter-diagonal) = `10219675314392290314`; O at `c=(r+7)%26` every row except row 18 (omitted) → 20 digits. All 26 letters have such a helix (21 digits for T/U/V/W/Y, else 20).
- Mask `******9vw04********************9vw04`: gap 25 = 5 x len(token) = six 5-char nodes at offsets 6,11,16,21,26,31 (node0 = node5 = token). Token chars are all bech32-valid, values [5,12,14,15,21] (0 → 15); by chance 5/5 ≈ 55% — weak evidence. Token is **not** in the address (HYP-017).
- External (ChatGPT) mask-as-closed-chain self-closure test (360 param combos, <=60 hops): **0 closures — external negative**, not re-run; weaker than a target-directed walk (HYP-015).
- PBKDF2/BIP32 pass (`pass_pbkdf_bip32`, 581 EC) already exhausted — not repeated.

---

## HYP-015 — Targeted forward chain to published targets (raw-hash-as-scalar)

| Field | Content |
|---|---|
| **ID** | HYP-015 |
| **Status** | **tested / rejected** (item 44): 490 seeds x 6 hashes x L<=8, 0 target matches, 0 EC hits |
| **Hypothesis** | The Wikipedia chain uses an off-the-shelf hash; a chain from an artifact seed reaches a published target (HASH160 / pubkey / file or post digest) and EC happens only after recovery. |
| **Test** | `tools/pass_hyp015_targeted_chain.py`: no reduction tables; raw digest fed to next hop; compare every hop to target classes; 32-byte digests as scalars. |
| **Falsification** | No hop digest equals any target class and 0 EC hits (met). |
| **Prior work** | Distinct from forward chains (items 12/24/34) and reverse lookup (HYP-010). Does not exclude chains using invented reductions. |

---

## HYP-016 — Zero as skip instruction

| Field | Content |
|---|---|
| **ID** | HYP-016 |
| **Status** | **tested / rejected** (item 45): 4 skip variants, 48 streams, 0 checksum-valid WIF, 0 EC hits |
| **Hypothesis** | Cells showing `0` (digit 0 and/or grey-O letter slot) are skip instructions; remaining pairs yield a cleaner candidate stream. Refines HYP-008 (referent of "zero"). |
| **Test** | `tools/pass_hyp016_zero_skip.py`. Distinct from Z1–Z4 (0 as content/wildcard). |
| **Falsification** | No checksum-valid WIF / EC hit (met). |

---

## HYP-017 — Bech32 5-bit pack, address alignment, digit→Base58 map

| Field | Content |
|---|---|
| **ID** | HYP-017 |
| **Status** | **tested / rejected** (item 46); address-alignment negative logged |
| **Hypothesis** | "Zero" is a bech32 symbol (value 15) / 0x00 byte rendered as Base58 `1`; token and mask may relate to the 42-char address ("42 columns" reading). |
| **Test** | `tools/pass_hyp017_bech32_pack.py`: token not in address at any offset; mask36 != address minus checksum; packed 5-bit values as scalar/WIF key; digit d → Base58[d] windows + hash scalars. |
| **Falsification** | 0 EC / 0 valid WIF (met). |

---

## HYP-018 — Lag 28/29 offsets as Cayley baby/giant walker strides

| Field | Content |
|---|---|
| **ID** | HYP-018 |
| **Status** | **tested / rejected** (item 47): 176 traces, 528 unique EC, 0 hits |
| **Hypothesis** | The lag-28/29 geometric relation (offsets (1,+3)/(1,+4)) marks the only two legal Cayley-table walker steps, baby=+3 / giant=+4, tying "baby step giant step" to an artifact and avoiding the digit-0 freeze of items 9–10. Optionally lag equality acts as a filter on which stride is valid. |
| **Test** | `tools/pass_hyp018_lag_cayley_walk.py`: 6 published seeds, 11 start cells, 4 schedules, caps 32/64, plain + lag-filter, token prefixes × SHA256/dSHA256. |
| **Result** | Plain: no freezes, periods 525/1050. Lag-filter: 100% froze with traces of length 1–3. 0 EC hits. |
| **Falsification** | 0 EC matches across the matrix (met). |
| **Prior work** | Distinct from HYP-001 (lag as predictor), item 30 (fixed-geometry lattice stream collection), items 9–10 (Cayley first-hit / digit-driven walks). |

---

## Changelog

- 2026-12-11: Ran HYP-010, 013, 002, 006, 001 (GROK items 39–43). All MISS. SOLUTION.txt empty. Stopped for user co-design before inventing further large batches.
- 2026-12-11: Ran HYP-015, 016, 017 (GROK items 44–46). All MISS. Added structural ORDER=K+REST facts; omitted string corrected to ORDER[::-1][:21]; ChatGPT self-closure mask-chain logged as external negative; HYP-011/012/014 → rejected/unrelated per user ruling. SOLUTION.txt absent.
- 2026-12-11: Ran HYP-018 (GROK item 47), lag 28/29 as Cayley baby/giant strides. MISS (528 unique EC, 0 hits; lag-filter walks freeze within 0–2 steps). SOLUTION.txt absent.

---

## HYP-020 — Intentional misspellings as an operation legend (skip + transpose + recase)

| Field | Content |
|---|---|
| **ID** | HYP-020 |
| **Status** | **tested / rejected as concrete legend-forced procedures (HYP-035, 2026-12-11)**; the underlying free parameters (cell→symbol map, case rule) remain unpinned |
| **Evidence** | Author: "spelling wrong on purpose", "every word a clue", "look in the mirror" (Jan 4 2025), "baby step giant step … very important" (Jan 13 2025). Reply-scan synthesis `research/reply_section_scan_2026-12-11.md` §1. Independent solver readings: solver1998 (2126634828091240788), nossAAposta (2128151374563033433, 2100352…), Ramorin (1879319847479427179), Bprofesor0ocp (2106849017363619986). |
| **Hypothesis** | Each deliberate author error demonstrates an operation to apply to the extracted stream: hint→hit / an→a = **delete/skip** ("Every Nth"); brain→**Brian** = **adjacent transposition**; **shanks**→Shanks = **case change** (the long-unsolved upper/lower rule). |
| **Why not run** | The case rule and the exact transposition pair are free parameters; sweeping them now is numerology (NO-GO). Becomes a small enumerable test only once the base letter+digit selection is pinned (see HYP-021). |
| **Falsification (when run)** | 0 checksum-valid WIF across the enumerated (skip × transpose × case) operations on the pinned stream. |
| **Prior work** | Distinct from HYP-005 (Brian as proper name), HYP-007 (BSGS), item 29 (fixed skip). Case has never been isolated as its own operation before. |

---

## HYP-021 — Key in the digit stream; letters are fixed scaffold

| Field | Content |
|---|---|
| **ID** | HYP-021 |
| **Status** | **HOLD / partially-covered** |
| **Evidence** | Multi-solver consensus "the numbers are the real problem": Ramorin (1876306869784068396, 1876407929290592534), decentral_eyes (1876102210804990383), thedragon8383 (1878601519597294025), Iwant1BTC (1879567359733793078), nossAAposta (2100357515162660865). Author "a little math" (Nov 24 2026) + "Every Nth" (Mar 1 2026). |
| **Hypothesis** | Select/transform the **digit** sequence to build the WIF payload; the fixed-order letters (TUVWYZROBMJKHLXQNP…) only index/mark. |
| **Prior work** | Large overlap with digit-stream, hex-window, HYP-016 zero-skip, digit-as-coordinate (round C) — all MISS. Open remainder: digit-select into the letter lattice **jointly with a case rule** (only testable with HYP-020). |
| **Falsification** | Standalone digit constructions already 0-hit; joint digit-select + case is the unrun piece. |

---

## HYP-022 — Transposed anchor `9v0w4` aligns the mask

| Field | Content |
|---|---|
| **ID** | HYP-022 |
| **Status** | **HOLD** (low expected value alone) |
| **Evidence** | Ramorin "using the bsgs I found 9V0W4 on line 8" (1881503409041535396), author-told "very very close" (1875410147432132678); Iwant1BTC noted it is `9vw04` transposed (1881890724494581808). M4 Brian←brain transposition. |
| **Hypothesis** | The anchor is the post-transposition token `9v0w4`; its two grid occurrences (read across pairs) fix the 36-char mask alignment. |
| **Checked this pass** | `9vw04` / `9v0w4` / `9V0W4` do **not** occur contiguously in flat row-major, column-major, or reversed grid (grid alternates letter/digit; verified 0 occurrences). Ramorin-style 8-hex-twice already tested: `clues/pass_ramorin_summary.json` 5000 privs, 0 hits. |
| **Why HOLD** | Locating a transposed token needs the agreed pair-reading; and C10's 30B-brute negatives say a raw contiguous read is almost certainly wrong. Pair with HYP-020's recase/hash step. |

---

## HYP-023 — Rainbow table = hash-reversal; `0`/`9vw04` live in the pre-image plaintext

| Field | Content |
|---|---|
| **ID** | HYP-023 |
| **Status** | **HOLD; NO-GO for a blind sweep** |
| **Evidence** | Author rainbow-**table** + `#` plate (2125092863038124541, Nov 24 2026); "Rainbow table my friend" answering the final-WIF-vs-intermediate question (2130427801325154716, Dec 8 2026); "0 appears as is" vs "technically not correct". Solvers nossAAposta (2129374038657253800), Leonardo (2125695185254261177) explicitly ask "is # a hash?". |
| **Hypothesis** | Extract a plaintext (where literal `0` and `9vw04×2` sit), then the `#`/rainbow-table maps it (hash) to the private key / WIF. Reconciles "0 appears as is" with Base58 having no 0. |
| **Why NO-GO to sweep** | The pre-image has ~26 unknown masked positions; hashing an unknown-filled template is unbounded. Testable only once HYP-020/021 pin the plaintext. Keep as governing interpretation; do not grind. |
| **Prior work** | HYP-002/003/010 (rainbow filter/iteration/reverse-lookup) all MISS; this is the pre-image-plaintext framing, not yet pinned. |

---


## HYP-024 — Case layer: keyed block upper / alphabetical remainder lower (Claude)

| Field | Content |
|---|---|
| **ID** | HYP-024 |
| **Status** | **tested / rejected** (2026-12-11 round-1 AI consult) |
| **Evidence** | Claude proposal; ORDER decomposition `K=ROBMJKHLXQNP` + `REST=ACDEFGISTUVWYZ` verified (`research/ai_consult_2026-12-11/round1_case_rules.md`). |
| **Hypothesis** | Assign case by membership in the keyed block vs alphabetical remainder of ORDER (parameter-free). |
| **Test** | `research/scripts/round1_case_rules.py` rule R1 (+ inverse). Pipelines: direct row-major, mask-focused, skip/stride item-29 family, HYP-018 cased walks. |
| **Result** | Anchor-consistent (42/42 V/W lowercase). Mask36 dual-token windows: 0. Base58Check-valid WIF: 0. Address hits: 0. Inverse fails anchor (0/42). |
| **Falsification met** | Yes under the stated extracts — case layer alone does not yield a checksum-valid WIF. |

---

## HYP-025 — Case layer: white→lower; blue/lavender/grey→upper (both AIs)

| Field | Content |
|---|---|
| **ID** | HYP-025 |
| **Status** | **tested / rejected** (2026-12-11 round-1 AI consult) |
| **Evidence** | Proposed independently by Claude and ChatGPT; colour purity verified against `grid_meta.json` (O grey, M/G blue, N purple/lavender, else white/pink). |
| **Hypothesis** | Letter case is the colour category of the letter glyph. |
| **Test** | `round1_case_rules.py` rule R2; same pipelines as HYP-024. |
| **Result** | Anchor-consistent (42/42). Mask36: 0. Checksum-valid WIF: 0. Address hits: 0. |
| **Note** | Strongest *shared* AI proposal; still insufficient without a new selection/transposition step. |

---

## HYP-026 — Case layer: 525-cell half-sequence / 180° mirror (ChatGPT)

| Field | Content |
|---|---|
| **ID** | HYP-026 |
| **Status** | **tested / rejected** (2026-12-11 round-1 AI consult) |
| **Evidence** | ChatGPT proposal: idx<262 upper, centre 262 upper, second half lower (and inverse). |
| **Hypothesis** | Case from position in the row-major pair sequence (mirror/half). |
| **Test** | `round1_case_rules.py` R3 / R3_inv; same pipelines. |
| **Result** | Anchor-**inconsistent** (21/42 V/W lowercase in both orientations). Mask36: 0. Checksum-valid WIF: 0. Address hits: 0. |
| **Falsification met** | Cannot produce lowercase `vw` for *all* V/W cells; reject as whole-grid case map. |

---

## HYP-027 — Case layer: lowercase iff (r+c) mod 2 == 1

| Field | Content |
|---|---|
| **ID** | HYP-027 |
| **Status** | **tested / rejected** (2026-12-11 round-1 AI consult) |
| **Evidence** | Geometric parity baseline. Related but distinct from already-tested *row* parity and *pink-digit* parity (`NOTES.md` / `pass_case_mask_motif.py`). Exact `(r+c) mod 2` letter-case was not an isolated registry entry before this run. |
| **Hypothesis** | Checkerboard case on the 21×25 pair lattice. |
| **Test** | `round1_case_rules.py` R4 / R4_inv; same pipelines. |
| **Result** | Anchor-**inconsistent** (21/42). Mask36: 0. Checksum-valid WIF: 0. Address hits: 0. |

---

## HYP-028 — Dual mask anchors as same-column adjacent-row pair windows (gap 25)

| Field | Content |
|---|---|
| **ID** | HYP-028 |
| **Status** | **tested / rejected** (structural; 2026-12-11 AI-consult round 2) |
| **Evidence** | ChatGPT: mask offsets 6 and 31 are 25 apart (= pairs/row) ⇒ under one-symbol-per-pair row-major reading the two `9vw04` tokens occupy columns `c..c+4` in rows `r` and `r+1`. Report `research/ai_consult_2026-12-11/round2_anchor_geometry.md`. |
| **Hypothesis** | The grid face values (letter or digit per cell) can supply `9vw04` in both of two lag-25 windows under that geometry (exact, one adjacent transposition, or row-major wrap). |
| **Test** | T1 same-column adjacent rows; T2 one shared adjacent transposition; T3 linear/torus `s` & `s+25` on 525-seq; T4 1050-glyph gap-25 (expected impossible). Null: 1000 random tokens. |
| **Result** | T1 both=0, one=0 (no passing `(r,c)`). T2 both-any=0. T3 linear/torus both=0, one=0. T4 impossible (0). VW-aligned letter windows exist (20) but none have digits `9**04`. Uniform null degenerate (always 0); DLLDD same-shape null both-rows frac>0 = 0, one-row frac>0 = 0.001. |
| **Falsification met** | Yes under face-value letter-or-digit supply. Gap-25 arithmetic stands; placement does not. |

## HYP-029 — Cell→symbol map A: S = O[(k+d) mod 26] (ChatGPT)

| Field | Content |
|---|---|
| **ID** | HYP-029 |
| **Status** | **tested / rejected** (2026-12-11 AI-consult round 2b) |
| **Hypothesis** | Each cell emits the ORDER letter at index (k+d) mod 26; the letter stream carries the anchors. |
| **Result** | VW adjacent in-row 0 (null ≈0.8–1.4, p=1.0). Exact 9vw04 0 (letters-only stream cannot contain digits). Mask36 0; checksum-valid 0. |

---
## HYP-030 — Cell→symbol map B: S = (d+k) mod 10 (ChatGPT)

| Field | Content |
|---|---|
| **ID** | HYP-030 |
| **Status** | **tested / rejected** (2026-12-11 AI-consult round 2b) |
| **Hypothesis** | Each cell emits digit (d+k) mod 10; the digit stream carries the anchors. |
| **Result** | 9xx04 in-row 0 (null ≈0.4–0.5, p=1.0). Exact 9vw04 0 (digits-only stream cannot contain letters). Mask36 0; checksum-valid 0. |

---
## HYP-031 — Claim C: omitted ORDER letter per row has index m_r = (−r) mod 26 (ChatGPT)

| Field | Content |
|---|---|
| **ID** | HYP-031 |
| **Status** | **rejected (factual)** (2026-12-11 AI-consult round 2b) |
| **Hypothesis** | The per-row omitted ORDER index is (−r) mod 26. |
| **Result** | False. (−r) mod 26 is the row-START index (repo row_start_rule). Actual omitted letters r=0..20: SIGFEDCAPNQXLHKJMBORZ, indices 25..5 = (25−r) mod 26. |

---
## HYP-032 — Variants using actual m_r: (d±m_r)%10, (d+k+m_r)%10, O[(k±m_r)%26], O[(k+d+m_r)%26]

| Field | Content |
|---|---|
| **ID** | HYP-032 |
| **Status** | **tested / rejected** (2026-12-11 AI-consult round 2b) |
| **Hypothesis** | Adding the real per-row missing index gives a cell→symbol map that places the anchors. |
| **Result** | Digit variants 9xx04: m1 0, m2 1 (p≈0.39), m3 2 (p≈0.08). Letter variants VW: m4 20, m5 21 — trivial constant ORDER shifts of the letter rows (m5 makes all rows identical); m6 0. Exact/dual 9vw04 0 everywhere. Mask36 0; checksum-valid 0. |
| **Note** | m4/m5 p=0.002 vs letter-shuffled null only reflects that rows follow ORDER; not evidence. |

---
## HYP-033 — Combination: B digits at window pos 0,3,4 + A letters at pos 1,2 (extra choice)

| Field | Content |
|---|---|
| **ID** | HYP-033 |
| **Status** | **tested / rejected** (2026-12-11 AI-consult round 2b) |
| **Hypothesis** | Mixing B at digit positions and A at letter positions of a 5-cell window spells 9vw04. |
| **Result** | Exact in-row 0, dual same-column 0 (null ≈0). Best windows match 3/5 positions. Not parameter-free (position-type choice added). |

---
---
## Changelog (append)

- 2026-12-11: AI-consult round 2 anchor geometry (ChatGPT gap-25 same-column dual windows). Report `research/ai_consult_2026-12-11/round2_anchor_geometry.md`. HYP-028 tested/rejected — T1/T2/T3 all 0 passing windows; T4 structurally impossible. SOLUTION.txt untouched.
- 2026-12-11: AI-consult round 1 case rules (Claude R1 keyed/REST; both-AIs R2 colour; ChatGPT R3 half-sequence; R4 parity). Script `research/scripts/round1_case_rules.py`; report `research/ai_consult_2026-12-11/round1_case_rules.md`. Added HYP-024..027 — all tested/rejected (0 checksum-valid WIF, 0 address hits). ORDER decomposition holds; colour pure-fn-of-letter holds; pink hue mean≈296° but ±0.8 envelope false. SOLUTION.txt untouched.
- 2026-12-11: Full reply-section scan (249 non-author posts, 52 handles, Dec 2024→Dec 2026). Report `research/reply_section_scan_2026-12-11.md`. Added HYP-020 (misspelling operation legend — skip/transpose/recase; "shanks"→Shanks as the case hint), HYP-021 (numbers carry key), HYP-022 (transposed anchor 9v0w4), HYP-023 (rainbow-table = hash, 0 in pre-image). All HOLD/NO-GO — no EC sweep run (each is interpretive or an already-rejected family; usage gated). Verified `9vw04`/`9v0w4` have 0 contiguous grid occurrences. SOLUTION.txt untouched.
- 2026-12-11: AI-consult round 2b ChatGPT cell→symbol maps. Script `research/scripts/round2b_chatgpt_maps.py`; report `research/ai_consult_2026-12-11/round2b_chatgpt_maps.md`. Added HYP-029..033 — all rejected (C claim factually false: (−r) mod 26 is row start; omitted index = (25−r) mod 26). No exact 9vw04; m4/m5 VW excess trivial. SOLUTION.txt absent.

- 2026-12-11: HYP-035 legend-forced procedures (HYP-020 concrete + HYP-023 hash framing): 936 procedures, 0 anchors, 0 WIF-valid, 0 address hits. SOLUTION.txt absent.

- 2026-12-11: HYP-036 constraint solve of cell->symbol f (855 f, 10 read orders, Claude BSGS-combine maps, multi-pair 2/3->1): 0 survivors, partials at null level, 0 WIF-valid, 0 address hits. SOLUTION.txt absent.

- 2026-12-11: HYP-037 compaction/stride (864 legend/seam streams, face value): 0 anchors, partials at null level, 0 survivors. SOLUTION.txt absent.

- 2026-12-11: HYP-038 digit-lattice exceptions/followers (off 3/4, shift 0, 200-shuffle null): lattice signal confirmed (94/88 followers vs null ~42, 0/200 reach real) but 0 tokens/mask/WIF/address from reading either class. SOLUTION.txt absent.

- 2026-12-11: HYP-039 non-Base58 encodings (B36/B62/HEX/DEC/BW) over face-value streams + rows/cols + mask fills: 8.2k strings, 59.7k EC, 0 hits. SOLUTION.txt absent.

---
## HYP-041 — User's adjusted tables (2026-12-11): diagonal-SIGFED + mirror (p+r)mod26 sheet

| Field | Content |
|---|---|
| **ID** | HYP-041 |
| **Status** | **tested / rejected** (2026-12-11) |
| **Hypothesis** | The user's remapping geometry (26-col wrap-hole grid, slot k→col (k+r0)%26, hole (r0+25)%26; red anti-diagonal = OMITTED) is the missing cell→symbol definition. |
| **Result** | Diagonal table = restatement of known OMITTED=ORDER[(25−r0)%26] (no new info). Mirror table = per-row right-rotation by r0 (verified cell-by-cell). Families A (3 hole rules × row/col/RL/26 diagonals), B (Vigenère p±r, r−p, p+2r, mirror), C (omitted-diagonal streams), D (digit lag (1,±3)/(1,±4)), E (mask overlay): **205 streams, 0 contain 9vw04 (case-insensitive), 0 WIF-shaped windows, 0 EC checks, 0 mask matches.** Control (planted WIF) extracted+decoded OK. Strongest partial: row 8 `2vw04` (null-level). |
| **Blocker** | Streams are uppercase+digits; no rule assigns lowercase → token cannot form. Need author's case rule. |
| **Script / report** | `research/user_table_2026-12-11/run_hyp041.py`, `REPORT.md`, `results.json` |

- 2026-12-11: HYP-041 user's adjusted tables (diagonal SIGFED + mirror (p+r)mod26): 205 streams, 0 token, 0 WIF windows, 0 EC, control OK. Rejected; blocker = no case rule. SOLUTION.txt absent.

---
## HYP-042 — Grok Expert case rule (digit parity / (p+r) parity, hole = missing letter) on HYP-041 geometry

| Field | Content |
|---|---|
| **ID** | HYP-042 |
| **Status** | **tested / rejected** (2026-12-11) |
| **Hypothesis** | Case = parity of digit (even UPPER / odd lower), or of (p+r); hole reads as OMITTED[r0]; applied to original 25-col and (k+r0)%26 sheet. |
| **Result** | 9 grids × 14 case rules × 4 O-maps × 11 emissions × all read orders = 320,320 streams (39,879 unique): **0 exact 9vw04, 0 normalized 9vwo4, 0 case-fold variants**, 0 token-window EC, 279,828 regex-window checks, 0 hits. Control round-trips. Fixed-r p-parity rules structurally cannot make lowercase v,w (adjacent p opposite parity). Digit parity can (rows 1,6,8,14); row 8 gives `…2vw04…` (4/5, null-level, leading digit 2 vs 9). |
| **Correction** | HYP-041 sheet placement for r0≥2 was mis-rotated; HYP-042 uses exact (k+r0)%26. 041's conclusion unaffected (case-free streams). |
| **Script / report** | `research/user_table_2026-12-11/run_hyp042.py`, `REPORT_hyp042.md`, `results_hyp042.json` |

- 2026-12-11: HYP-042 case rule test: 320k streams, 0 exact 9vw04, best `2vw04` (row 8), control OK, SOLUTION.txt absent.
