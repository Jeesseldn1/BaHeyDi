# Closest-to-answer findings — corrected after HYP-105 (2026-12-12)

**Puzzle:** Gem Finder `9vw04` · **Repo:** Jeesseldn1/BaHeyDi  
**Status:** Unsolved. Offline oracle only. **No keys / WIFs / SOLUTION.**  
**Method:** Re-scored the Dec 11–12 rush (HYP-084→105) by **proximity to a working construction**. HYP-105 then killed the previous ★1.  
Companion: [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md). Facts and the ruled-out wall: [`RUSH_FINDINGS_2026-12-11_12.md`](RUSH_FINDINGS_2026-12-11_12.md). HYP-105 report: [`research/results/hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md).

---

## Top line

We still have **no oracle hit**. The closest cluster is:

1. one **unexplained digit generator signal** (lag 28/29),
2. a **hard negative** that the second `9vw04` is *not* produced by face-value grid reads,
3. **numeric anchors** that tie UTXO ↔ grid modulus ↔ mask (but do not unlock alone),
4. **mask geometry** (gap 25 = pair-row width; token ∉ Base58).

The earlier “grey#5 +6 → `9VW04`” bridge is **not** in this cluster. HYP-105 showed it is a one-grey coincidence (see the killed section). Announcement-as-data and pure-anchor arithmetic stay cleared (HYP-099–104).

---

## Ranked by closeness to an answer

### ★1 — Digit lag 28/29 ≈ 21% (generator side-effect) — CLOSEST OPEN STRUCTURE
| | |
|---|---|
| **Finding** | Lag 28 = 104/497 (20.93%); lag 29 = 105/496 (21.17%); 2D (1,+3)/(1,+4) match; within-row lags 1–3 = **0%**; shuffles ~10%. |
| **Why closest** | Only durable **positive** statistic still standing after HYP-105. If digits were produced by a process tied to the puzzle parameters or to BSGS parameters, this is the fingerprint. |
| **Look** | [`research/results/lag_stats.json`](results/lag_stats.json), [`research/geometric_lag_relation.svg`](geometric_lag_relation.svg). Ask what process yields (1,+3)/(1,+4) correlation *and* zero within-row lag-1. |

### ★2 — Face-value grid never emits natural `9vw04` (second copy is elsewhere) — CLOSEST NEGATIVE
| | |
|---|---|
| **Finding** | Through legend/stride/pair-map and HYP-084…105: **`natural_token = 0`**. sajowl +572 natural pairs = 0 on 360 tapes. Expert index/zip/word-int/announcement paths (099–101) also fail. The `3VW48`→`9VW04` spelling is a post-hoc digit nudge on one grey, not a face-value emission (HYP-105). |
| **Why closest** | Forces the answer shape: either cell→symbol ≠ printed glyph, or the dual-token object lives in a **non-face-value / non-grid-tape** object (intermediate), with the grid supplying indices or BSGS structure instead of spelling the token twice. |
| **Look** | Stop face-value selectors. Prefer: checkpoint-inside-longer-object; mask free slots filled from a *derived* tape that already contains one token; author media as procedure. Evidence: [`research/STATE_2026-12-11.md`](STATE_2026-12-11.md) §2 and [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

### ★3 — UTXO ↔ grid modulus package (constraints, not the key) — CLOSEST NUMERIC
| | |
|---|---|
| **Finding** | Author-intentional **92404** = **304² − 12**; **−304 ≡ 221 (mod 525)**; INT36(`9vw04`)=**16604356**; ΣM=72; announcement P=291. |
| **Why closest** | Cleanest numeric join between prize UTXO, pair-count 525, and mask token. |
| **Falsified today** | Pure arithmetic / phase×anchor / MITM on these constants alone (**HYP-102–104**) — so they are **bounds**, not a one-line scalar. |
| **Look** | Use as moduli / offsets *after* a grid-derived object exists — never as the whole answer. Rows in [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

### ★4 — Mask geometry: gap 25 = pair-row width; token ∉ Base58 — CLOSEST FORMAT CLUE
| | |
|---|---|
| **Finding** | Dual `9vw04` separated by **25** (= LD pairs/row). Literal `0` cannot sit in final Base58 WIF → token is intermediate/control. Author: zero “appears as is” somewhere in the path; WIF is final. |
| **Why closest** | Tells *where* zero and the token live in the pipeline (pre-WIF), and ties mask length to grid width. |
| **Look** | An intermediate that can hold `0` / `9vw04`, then a Base58 final form. Checked by [`research/scripts/validate_mask.py`](scripts/validate_mask.py). |

### ★5 — Closed grid algebra (ORDER / OMITTED / row 18) — FOUNDATION
| | |
|---|---|
| **Finding** | `letter(r,c)=ORDER[(c−r) mod 26]`; OMITTED=`SIGFEDCAPNQXLHKJMBORZ`=rev(ORDER[5:]); row **18** only grey-free; colour = letter class only. Author: intentional “mistakes.” |
| **Why close** | Any surviving construction must respect these; colour filters cannot add a second channel. |
| **Look** | Use OMITTED/ORDER as BSGS alphabets or omission operators (Brian/drop-N), not as more OCR fixes. [`clues/grid_meta.json`](../clues/grid_meta.json), [`research/scripts/validate_grid.py`](scripts/validate_grid.py). |

### ★6 — Expert wall plus HYP-105 as a *cleared corridor* — PATHFINDING
| | |
|---|---|
| **Finding** | 099 INDEX, 100 ZIP, 101 word/token ints, 102 pure math, 103 phase×anchors, 104 MITM, **105 grey digit-nudge** — all miss. 099–104 are the Expert-exact corridor (~2e6 EC). 105 is 835 nudge-family variants, best score 1 = shuffle maximum, 144 oracle checks, 0 hits. |
| **Why close** | Removes both “announcement is the missing tape” and “generalize the grey +6 micro-rule.” Next work must be a **new lead type**, starting at ★1. |
| **Do not redo** | [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md) (now includes 105). |

---

## Explicitly not close (after HYP-105)

| Idea | Why demoted |
|---|---|
| Grey `3VW48` +6 → `9VW04` as a token bridge | **Killed (HYP-105).** `3VW48` is the window of the grey at **(row 5, col 12), m = 6**, 0-based grey index **5** (the 6th grey), **pair-flat 137**. Pair-flat **111** is a different grey: **(row 4, col 11), m = 9**, windows `9VW24` / `9VW28` / `9VW20`. `3VW48` → `9VW04` is **+6 mod 10 on all three digits** (3,4,8 → 9,0,4), not a leading-digit-only nudge (that yields `9VW48`). 835 variants across all 20 greys: best motif count **1** (the same grey), equal to the shuffled-control maximum. Gap-25 pair: never. Oracle: **144 checks, 0 hits**. A coincidence of that grey’s digits. Report: [`hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md). |
| Announcement char-index / zip / word-lengths | 099–101 dead |
| INT36×304 / ×25 / mod525 concat alone | 102 dead |
| Byte-rotate / XOR pack of anchors with greys | 103–104 dead |
| sajowl 572 as emission | 0 natural pairs (085) |
| Global 92404→9vw04 substitution | hybrid-only; still misses |
| Colour as independent tape | colour = letter |

The pre-renew card still prints the old join “flat 111 / raw `3VW48`”. That line is the mix HYP-105 split. See the correction at the top of [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md).

---

## Where to look next (ordered)

1. **Lag 28/29 generator hypothesis** with a single falsifiable FAIL-observable ([`lag_stats.json`](results/lag_stats.json), [`geometric_lag_relation.svg`](geometric_lag_relation.svg)).  
2. **Author media** (`clues/table.jpg`, `clues/shanks.jpg`, `clues/rainbow.mp4`, `clues/media_forensics/`) as a *worked procedure*, not OCR text.  
3. **Checkpoint-in-longer-object** / mask free-slot fill that does **not** hand-paste `9vw04`×2 and does **not** assume face-value emission.  
4. Keep [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md) in every consult; paste the kill wall, including HYP-105.

Do **not** spend more budget generalizing the grey +6 digit nudge.

---

## One-paragraph resume

Closest structure still held: the **digit lag 28/29 fingerprint**, a **proof that face-value reads never spell `9vw04`**, and a **UTXO/modulus/mask package** that fails as a standalone scalar. HYP-105 removed the grey#5+6 “bridge”: it joined two different greys, needs +6 mod 10 on all three digits, and does not beat a shuffle (144 oracle checks, 0 hits). Next search should explain lag 28/29 — not reopen 099–105.

*Corrected 2026-12-12 after HYP-105. Unsolved. No keys, WIFs, or SOLUTION in this note.*
