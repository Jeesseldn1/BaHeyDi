# Ranked unique finds — evidence other public solvers have not published

**Puzzle:** Gem Finder `9vw04` · **Repo:** Jeesseldn1/BaHeyDi · **Date:** 2026-12-12 (Asia/Singapore)  
**Status:** Unsolved. Offline oracle only. **No keys / WIFs / SOLUTION here.**  
**Entry doc:** closeness re-score is [`CLOSEST_TO_ANSWER.md`](CLOSEST_TO_ANSWER.md). This file ranks the same evidence by how unpublished it is.

These are **reproducible discoveries** from the Dec 8–12 work (especially the Dec 11–12 rush), ranked by **research value** (how much they constrain the remaining search).  
“Unique vs other solvers” means: not present in Kryo’s public walkthrough, sajowl’s 572-spacing notes, or other X solver chatter logged in this repo — or stated here with stronger measurement than those sources.

Evidence grades: **A** author-verbatim · **P** proven from our artifacts/scripts · **N** strong negative from oracle+nulls · **B** third-party we rechecked.

Start with the table. The sections under it are the evidence for each row.

| Rank | Find | Grade |
|---:|---|---|
| 1 | Face-value streams never emit natural `9vw04` (`natural_token = 0`). The open step is the cell→symbol / selection map | **N** |
| 2 | UTXO algebra: 92404 = 304² − 12; −304 ≡ 221 (mod 525). Constraints only | **P** + author **A** |
| 3 | Mask gap 25 equals the pair-row width; token ∉ Base58 | **P** |
| 4 | ORDER lattice; OMITTED = rev(ORDER[5:]); grey-helix gap only at row 18 | **P** |
| 5 | Digit constraints only: k=3 diagonal bias (z = +5.4) and no-repeat-within-3. Not a payload | **P** + **N** |
| 6 | Colour is a pure function of the letter (image audit: 0 mismatches) | **P** |
| 7 | 92404 ↔ `9vw04` only as a position-aware hybrid, not a global face map | **N/P** |
| 8 | Cleared corridor HYP-099–106 (includes grey nudge and lag-as-payload) | **N** |
| 9 | Kryo 42×21 is a working crop; canonical grid stays 21×50 | **P/B** |

Paths below are in this repository. Per-hypothesis `REPORT.md` files from the private continuity archive are not committed here; HYP-084–106 are summarized in the kill list. HYP-105: [`hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md). HYP-106: [`hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md). Lag 28/29 and the grey +6 bridge are **removed from the open ranking** (killed; see below).

---

## Ranked finds (most valuable first)

### 1. Face-value streams never emit natural `9vw04` — **N** (meta-result)
| | |
|---|---|
| **What** | Across legend/select/transpose/recase (936 procs), stride 22–26 (864 streams), pair→symbol solves (855 maps × 10 orders), grey/Brian/mirror/drop suites through **HYP-105**: **`natural_token = 0`**. A later +6 mod 10 on one grey’s digits spells `9VW04` once; HYP-105 showed that is a coincidence, not a face-value emission (best score 1 = shuffle max). |
| **Why valuable** | Kills the whole “just select the right cells and read letters” class. Either cell→symbol is not the printed glyph, or `9vw04` exists only after a transform we have not named. |
| **Unique?** | Kryo tried Caesar/Vigenère/digit isolation and stopped; he did not publish a systematic natural-token = 0 wall. sajowl’s 572 work assumes token presence on a tape — the HYP-085 scan found **0** natural pairs at +572 on 360 tapes. |
| **Where** | [`research/STATE_2026-12-11.md`](STATE_2026-12-11.md) §2; [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md); HYP-036/037 logs in [`research/legend_2026-12-11/`](legend_2026-12-11/) |
| **Look next** | The cell→symbol / selection map first; author media as a worked procedure second. Not more face-value selectors, and not a lag-28/29 cipher. |

---

### 6. Colour is a pure function of the letter (no extra channel) — **P**
| | |
|---|---|
| **What** | O→grey; M,G→blue; N→lavender/purple; else white letter + pink digit. Image audit: **0 mismatches**. Stale OCR colour files disagreed in **43** slots (all explained as N-pair / row-20 mislabels). |
| **Why valuable** | Colour cannot carry independent per-cell information. Any “colour filter = second tape” theory is constrained: colour only restates the letter class. |
| **Unique?** | Kryo treated violet/purple as a separate observation; the audit closed it to a letter function. |
| **Where** | [`clues/grid_meta.json`](../clues/grid_meta.json) `colours`, [`clues/pass_grid_audit.json`](../clues/pass_grid_audit.json), [`research/scripts/validate_colours.py`](scripts/validate_colours.py) |

---

### 4. Closed forms: ORDER lattice + OMITTED = rev(ORDER[5:]) + grey helix gap at row 18 — **P** (foundation; letters are 525/525 at k=1)
| | |
|---|---|
| **What** | `letter(r,c) = ORDER[(c−r) mod 26]`, ORDER=`TUVWYZROBMJKHLXQNPACDEFGIS`, **0 mismatches**. Missing per-row letter stream **OMITTED = `SIGFEDCAPNQXLHKJMBORZ` = rev(ORDER[5:])**. Grey-O digits `M=10219675314392290314`; **row 18 is the only grey-free row** (omitted letter O). ΣM = **72**. |
| **Why valuable** | Turns “missing letters / grey gaps” from folklore into exact algebra. Intentional-mistake reading (author Dec 11) fits: omission is designed, not OCR error. |
| **Unique?** | Kryo saw “missing letter” columns qualitatively; this note has the closed form and the row-18 uniqueness. |
| **Where** | [`clues/grid_meta.json`](../clues/grid_meta.json), [`research/scripts/validate_grid.py`](scripts/validate_grid.py), [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md) |

---

### Killed — grey digit nudge (`3VW48` +6 → `9VW04`) — **N** (HYP-105)
| | |
|---|---|
| **Correction** | `3VW48` is the window of the grey at **(row 5, col 12), value m = 6**. That is **0-based index 5** (the 6th grey), at **pair-flat 137**. Pair-flat **111** is a different grey: **(row 4, col 11), m = 9**, windows `9VW24` / `9VW28` / `9VW20`. The old line joined those two greys. |
| **Nudge** | `3VW48` → `9VW04` is **+6 mod 10 on all three digits** (3,4,8 → 9,0,4). Leading-digit-only gives `9VW48`. |
| **Test** | 835 nudge-family variants across all 20 greys. Best motif count **1** (this grey only), equal to the shuffled-control maximum. Gap-25 pair: never. Oracle: **144 checks, 0 hits**. Verdict: coincidence, because that grey’s digits are 3,4,8. |
| **Where** | [`research/results/hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md); row 105 in [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md) |

---

### Killed — lag 28/29 as a payload channel — **N** (HYP-106)
| | |
|---|---|
| **Rates** | Lag 28 = 104/497 (**20.93%**), lag 29 = 105/496 (**21.17%**). 2D (1,+3) = 94/440 (**21.4%**), (1,+4) = 88/420 (**21.0%**). Within-row lags 1–3 = **0%** (0/504, 0/483, 0/462): a hard no-repeat-within-3 rule. |
| **Model** | Best fit is `digit(r,c) ≈ g(c−3r)`. Consistency **0.379** vs control **0.323±0.010** (z = **+5.4**). k=4 is a weaker echo (z = **+2.7**). Letters, by contrast, are a perfect k=1 diagonal (**525/525**). **326/525 cells (62%)** deviate, so the digit diagonal is a tendency, not a tape. |
| **Payload** | The tape, its mirror, and the deviation string contain none of `9vw04`, `92404`, `304`, `525`, `221`, `16604356`. No 64-hex, 51–52-character, or BSGS shape. |
| **Oracle** | Plant self-test passed. 12 intermediates and a 2,000,000-check EC stretch: **0 hits**. |
| **Verdict** | Artifact of the weak k=3 bias, the row-25 flattening, and the no-repeat-within-3 rule. Keep those as constraints (rank 5). Do not chase lag 28/29 as a cipher. |
| **Where** | [`research/results/hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md); row 106 in [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md) |

---

### 5. Digit facts kept as constraints — **P** + **N**
| | |
|---|---|
| **Keep** | No-repeat-within-3 (within-row lags 1–3 = 0%). Weak k=3 diagonal bias, z = +5.4, with 62% of cells off the tape. |
| **Drop** | Any plan that treats lag 28/29 as the message, a BSGS stride, or a tape to decode. That reading is the killed section above. |

---

### 2. UTXO algebra: 92404 = 304² − 12 and −304 ≡ 221 (mod 525) — **P** (+ author **A** on intentional 92404)
| | |
|---|---|
| **What** | Author confirmed intentional sats. Factor **92404 = 304² − 12**. Grid has 525 pairs; **−304 ≡ 221 (mod 525)**. INT36(`9vw04`)=**16604356**. Announcement token offset **P=291** / len **341**. |
| **Why valuable** | Gives the only clean numeric anchors tying UTXO ↔ grid modulus ↔ mask token. |
| **Unique?** | Author’s “for a reason” is public; the **304²−12** and **221 mod 525** packaging is this measurement. Pure arithmetic on these anchors alone still **missed** (HYP-102–104) — so they are constraints, not a key. |
| **Where** | [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md); HYP-102/103/104 rows in [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md) |

---

### 3. Mask separation 25 = pair-row width (dual `9vw04`) — **P**
| | |
|---|---|
| **What** | Mask `******9vw04********************9vw04`: starts 6 and 31; gap **25** = LD pairs per row. Length 36. Token ∉ Base58 → control/intermediate, not literal WIF text. |
| **Why valuable** | Ties mask geometry to grid geometry without assuming a WIF template. |
| **Unique?** | Dual token is public; equality to pair-row width is called out and checked by [`research/scripts/validate_mask.py`](scripts/validate_mask.py). |
| **Where** | [`BaHeyDi_research_findings_and_clue_map.md`](BaHeyDi_research_findings_and_clue_map.md) Part A4; HYP-006 in [`hypothesis_registry.md`](hypothesis_registry.md) |

---

### 7. Position-aware face map 92404 ↔ 9vw04 is hybrid-only — **N/P**
| | |
|---|---|
| **What** | Global digit→letter face maps fail; only a **position-aware hybrid** (mid `4→w`, last `4→4`, etc.) even *looks* like the token, and suites using it still miss the oracle (HYP-077/078 class). |
| **Why valuable** | Stops solvers from treating 92404→9vw04 as a uniform substitution cipher. |
| **Where** | Note on [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md). Full HYP-077/078 reports are not in this repo. |

---

### 8. Exhaustive negative wall through HYP-106 — **N**
| | |
|---|---|
| **What** | INDEX into announcement (099), INTERLEAVE/zip (100), word/token/checksum ints (101), pure INT36×UTXO arithmetic (102), grey-phase×anchors (103), MITM/collision (104) — **all Expert-exact recipes miss**. Also grid-only control 091–096. Roughly **>2×10⁶** unique offline pubkey checks on 084–104; planted-key self-tests PASS. **HYP-105** grey nudges: 835 variants, 144 checks, 0 hits. **HYP-106** lag-as-payload: 12 intermediates plus 2,000,000 EC checks, 0 hits. |
| **Why valuable** | Maps the closest wrong paths so the next search can start from the positive finds above. |
| **Unique?** | No other public solver published this Expert-driven wall. |
| **Where** | [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md), [`EXPERT_CONSULT_PACK.md`](archive/2026-12-12-pre-renew/EXPERT_CONSULT_PACK.md) |

---

### 9. Kryo 42×21 vs canonical 21×50 resolved — **P/B**
| | |
|---|---|
| **What** | Kryo’s video/notes use **42 columns** (“42 COLUNAS DE TUDO”); spoken “53 digits” is inconsistent. The audit keeps **21×50 glyphs / 21×25 pairs**. Frames are archived; his width is a cropped/digit-isolation working view, not a second canonical grid. |
| **Why valuable** | Keeps the community on one geometry. |
| **Where** | [`BaHeyDi_research_findings_and_clue_map.md`](BaHeyDi_research_findings_and_clue_map.md) §B2 discrepancy table; [`clues/kryo_frames/`](../clues/kryo_frames/) |

---

## Also valuable (supporting)

| Find | Grade | Note |
|---|---|---|
| TARGET_PUB + hash160 fixed; planted-key oracle self-tests | P | Negatives are not tooling bugs. Public target only; see `tools/common_gf.py`. |
| Author Dec 11: grid exact; “mistakes” intentional | A | Stop “fixing” omission |
| Greys = indices (HARD cue), not VW shifts | A+N | Shift families systematically missed |
| Rainbow = hit-signal, not emission tape | A+N | De-rainbow/skip-N families = 0 |
| sajowl +572 natural pairs = 0 on 360 tapes | N | Their spacing observation ≠ an emission of the token |

---

## How to use this ranking

1. **Start at #1:** the cell→symbol / selection map. Face-value reads do not spell `9vw04`.  
2. **Then author media as a procedure** (not another character index).  
3. **Use #2–#5 and colour (#6)** as constraints. Do not re-run pure arithmetic, global face maps, grey +6 nudges, or a lag-28/29 cipher.  
4. **Read #8 before any new grind** — the corridor now runs through HYP-106.  
5. **Keep the canonical 21×50 grid** unless new image evidence beats #9.

Companion files:

- [`RUSH_FINDINGS_2026-12-11_12.md`](RUSH_FINDINGS_2026-12-11_12.md) — this ranking, then verified facts, then the ruled-out wall
- [`archive/2026-12-12-pre-renew/HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md)
- [`archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md)
- [`archive/2026-12-12-pre-renew/OPEN_LEADS_AND_DO_NOT_REDO.md`](archive/2026-12-12-pre-renew/OPEN_LEADS_AND_DO_NOT_REDO.md)
- [`archive/2026-12-12-pre-renew/EXPERT_CONSULT_PACK.md`](archive/2026-12-12-pre-renew/EXPERT_CONSULT_PACK.md)
- [`archive/2026-12-12-pre-renew/STATE.json`](archive/2026-12-12-pre-renew/STATE.json) (`solution: false`)
- [`archive/2026-12-12-pre-renew/README.md`](archive/2026-12-12-pre-renew/README.md) — private-workspace paths inside the companions, mapped onto this repo
