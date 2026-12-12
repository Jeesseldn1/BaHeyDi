# Closest-to-answer findings — corrected after HYP-106 (2026-12-12)

**Puzzle:** Gem Finder `9vw04` · **Repo:** Jeesseldn1/BaHeyDi  
**Status:** Unsolved. Offline oracle only. **No keys / WIFs / SOLUTION.**  
**Method:** Re-scored the Dec 11–12 rush (HYP-084→106) by **proximity to a working construction**. HYP-105 killed the grey +6 bridge. HYP-106 then killed lag 28/29 as a payload channel.  
Companion: [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md). Facts and the ruled-out wall: [`RUSH_FINDINGS_2026-12-11_12.md`](RUSH_FINDINGS_2026-12-11_12.md). Reports: [`hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md), [`hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md).

---

## Top line

We still have **no oracle hit**. The closest cluster is:

1. a **hard negative** that the second `9vw04` is *not* produced by face-value grid reads, so the **cell→symbol / selection map** is the one open step,
2. **numeric anchors** that tie UTXO ↔ grid modulus ↔ mask (but do not unlock alone),
3. **mask geometry** (gap 25 = pair-row width; token ∉ Base58),
4. the **ORDER / OMITTED / row-18** foundation any construction must respect.

Lag 28/29 is **not** in this cluster. HYP-106 showed it is an artifact: a weak k=3 diagonal bias, seen through the row-width-25 flatten, plus a hard no-repeat-within-3 rule. Those digit facts stay as constraints (★5). They are not a tape to decode. Grey#5+6 stays killed (HYP-105). Announcement-as-data and pure-anchor arithmetic stay cleared (HYP-099–104).

---

## Ranked by closeness to an answer

### ★1 — Face-value grid never emits natural `9vw04` (second copy is elsewhere) — CLOSEST NEGATIVE
| | |
|---|---|
| **Finding** | Through legend/stride/pair-map and HYP-084…106: **`natural_token = 0`**. sajowl +572 natural pairs = 0 on 360 tapes. Expert index/zip/word-int/announcement paths (099–101) also fail. The `3VW48`→`9VW04` spelling is a post-hoc digit nudge on one grey, not a face-value emission (HYP-105). |
| **Why closest** | This is the open step. Either cell→symbol ≠ printed glyph, or the dual-token object lives in a **non-face-value / non-grid-tape** intermediate, with the grid supplying indices or BSGS structure instead of spelling the token twice. |
| **Look** | The **cell→symbol / selection map**. Stop face-value selectors. Prefer a checkpoint inside a longer object, or mask free slots filled from a *derived* tape that already contains one token. Evidence: [`research/STATE_2026-12-11.md`](STATE_2026-12-11.md) §2 and [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

### ★2 — UTXO ↔ grid modulus package (constraints, not the key) — CLOSEST NUMERIC
| | |
|---|---|
| **Finding** | Author-intentional **92404** = **304² − 12**; **−304 ≡ 221 (mod 525)**; INT36(`9vw04`)=**16604356**; ΣM=72; announcement P=291. |
| **Why closest** | Cleanest numeric join between prize UTXO, pair-count 525, and mask token. |
| **Falsified** | Pure arithmetic / phase×anchor / MITM on these constants alone (**HYP-102–104**) — bounds, not a one-line scalar. |
| **Look** | Use as moduli / offsets *after* a grid-derived object exists. Rows in [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

### ★3 — Mask geometry: gap 25 = pair-row width; token ∉ Base58 — CLOSEST FORMAT CLUE
| | |
|---|---|
| **Finding** | Dual `9vw04` separated by **25** (= LD pairs/row). Literal `0` cannot sit in final Base58 WIF → token is intermediate/control. Author: zero “appears as is” somewhere in the path; WIF is final. |
| **Why closest** | Tells *where* zero and the token live in the pipeline (pre-WIF), and ties mask length to grid width. |
| **Look** | An intermediate that can hold `0` / `9vw04`, then a Base58 final form. Checked by [`research/scripts/validate_mask.py`](scripts/validate_mask.py). |

### ★4 — Closed grid algebra (ORDER / OMITTED / row 18) — FOUNDATION
| | |
|---|---|
| **Finding** | `letter(r,c)=ORDER[(c−r) mod 26]` holds **525/525** (a perfect k=1 diagonal). OMITTED=`SIGFEDCAPNQXLHKJMBORZ`=rev(ORDER[5:]); row **18** only grey-free; colour = letter class only. Author: intentional “mistakes.” |
| **Why close** | Any surviving construction must respect these; colour filters cannot add a second channel. |
| **Look** | Use OMITTED/ORDER as BSGS alphabets or omission operators (Brian/drop-N), not as more OCR fixes. [`clues/grid_meta.json`](../clues/grid_meta.json), [`research/scripts/validate_grid.py`](scripts/validate_grid.py). |

### ★5 — Digit facts kept as constraints (not a channel) — CONSTRAINT
| | |
|---|---|
| **Finding** | Within-row lags 1–3 = **0%** (0/504, 0/483, 0/462): a hard no-repeat-within-3 rule. Digits also show a weak diagonal `digit(r,c) ≈ g(c−3r)`: consistency **0.379** vs control **0.323±0.010** (z = **+5.4**). k=4 is a weaker echo (z = **+2.7**). **326/525 cells (62%)** deviate, so this is a tendency, not a tape. |
| **Why listed** | A later construction should not break the no-repeat-within-3 rule, and should not treat the k=3 bias as random noise. It also should not treat that bias as the message. |
| **Do not** | Chase lag 28/29 as a cipher. HYP-106 killed that reading (killed section). |

### ★6 — Cleared corridor HYP-099–106 — PATHFINDING
| | |
|---|---|
| **Finding** | 099 INDEX, 100 ZIP, 101 word/token ints, 102 pure math, 103 phase×anchors, 104 MITM, **105** grey digit-nudge, **106** lag-as-payload — all miss. |
| **Why close** | Removes announcement-as-tape, the grey +6 micro-rule, and lag 28/29 as a channel. Next work is ★1, not another variant of this corridor. |
| **Do not redo** | [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md) (includes 105 and 106). |

---

## Explicitly not close (after HYP-106)

| Idea | Why demoted |
|---|---|
| Lag 28/29 as a generator / payload channel | **Killed (HYP-106).** Rates reconfirmed: lag 28 = 104/497 (**20.93%**), lag 29 = 105/496 (**21.17%**); 2D (1,+3) = 94/440 (**21.4%**), (1,+4) = 88/420 (**21.0%**); within-row lags 1–3 = **0%**. Best model is the k=3 diagonal above (z = +5.4), with 62% of cells off the tape. The tape, its mirror, and the deviation string contain none of `9vw04` / `92404` / `304` / `525` / `221` / `16604356`, and none has a 64-hex, 51–52-character, or BSGS shape. Plant self-test passed. **12 intermediates and a 2,000,000-check EC stretch all miss.** Verdict: artifact of the weak k=3 bias, the row-25 flattening, and the no-repeat-within-3 rule. Report: [`hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md). |
| Grey `3VW48` +6 → `9VW04` as a token bridge | **Killed (HYP-105).** `3VW48` is (row 5, col 12), m=6, pair-flat **137**. Pair-flat **111** is (row 4, col 11), m=9, windows `9VW24` / `9VW28` / `9VW20`. The map is +6 mod 10 on all three digits. 835 variants, best score 1 = shuffle max, 144 oracle checks, 0 hits. [`hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md). |
| Announcement char-index / zip / word-lengths | 099–101 dead |
| INT36×304 / ×25 / mod525 concat alone | 102 dead |
| Byte-rotate / XOR pack of anchors with greys | 103–104 dead |
| sajowl 572 as emission | 0 natural pairs (085) |
| Global 92404→9vw04 substitution | hybrid-only; still misses |
| Colour as independent tape | colour = letter |

---

## Where to look next (ordered)

1. **Cell→symbol / selection map** — the one open step left by `natural_token = 0`. Not another face-value selector, and not a hand-paste of `9vw04`×2.  
2. **Author media** (`clues/table.jpg`, `clues/shanks.jpg`, `clues/rainbow.mp4`, `clues/media_forensics/`) as a *worked procedure*, not OCR text.  
3. Keep [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md) in every consult; paste the kill wall through HYP-106.

Do **not** explain lag 28/29 as a cipher, and do **not** generalize the grey +6 digit nudge.

---

## One-paragraph resume

The open step is the **cell→symbol / selection map**: face-value reads never spell `9vw04`. UTXO algebra, the mask gap of 25, and the ORDER/OMITTED/row-18 algebra are constraints around that step. Digit structure that remains is a constraint too: no repeat within 3, and a weak k=3 diagonal (0.379 vs 0.323±0.010) that leaves 62% of cells off any tape. HYP-106 put lag 28/29 in the killed list (12 intermediates and 2,000,000 EC checks, 0 hits). HYP-105 did the same for grey#5+6. Next work starts at the selection map and at author media as a procedure.

*Corrected 2026-12-12 after HYP-106. Unsolved. No keys, WIFs, or SOLUTION in this note.*
