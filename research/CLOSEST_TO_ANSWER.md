# Closest-to-answer findings — today’s rush re-score (2026-12-12)

**Puzzle:** Gem Finder `9vw04` · **Repo:** Jeesseldn1/BaHeyDi  
**Status:** Unsolved. Offline oracle only. **No keys / WIFs / SOLUTION.**  
**Method:** Re-scored the full Dec 11–12 rush (HYP-084→104 + Expert 12g–12l) by **proximity to a working construction**, not by novelty alone.  
Companion: [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md) (unique-vs-other-solvers ranking). Facts and the ruled-out wall: [`RUSH_FINDINGS_2026-12-11_12.md`](RUSH_FINDINGS_2026-12-11_12.md).

---

## Top line

We still have **no oracle hit**. The closest cluster is not “another announcement zip.” It is:

1. one **real grid→token bridge** (grey#5 +6 → `9VW04`),
2. a **hard negative** that the second `9vw04` is *not* produced by face-value grid reads,
3. one **unexplained digit generator signal** (lag 28/29),
4. **numeric anchors** that tie UTXO ↔ grid modulus ↔ mask (but do not unlock alone).

Everything else today cleared false paths.

---

## Ranked by closeness to an answer

### ★1 — Grey#5 → `9VW04` is the only natural token bridge — CLOSEST POSITIVE
| | |
|---|---|
| **Finding** | Grey digit #5 sits at flat index **111**. Raw window `3VW48`. Apply **+6** to the leading digit → **`9VW04`**. No other grey-indexed raw window yields a VW / `9vw04`-shaped token without hand-paste. |
| **Why closest** | This is the **only** construction in the entire wall that turns grid material into the mask token without injecting it. Offset-from-grey→VW is real. |
| **Still missing** | The *second* copy of the token, and the map from this bridge into a full WIF / BSGS object. |
| **Where** | [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md). Per-hyp greymap reports are not in this repo. Grey#5 under `+m` is an echo we can build, not proof the author planted the token *there*. |
| **Look** | Treat grey#5+6 as a **worked micro-example** of “greys = indices + a small numeric nudge,” then find the same rule family for the rest of M — not more random emits. |

### ★2 — Face-value grid never emits natural `9vw04` (second copy is elsewhere) — CLOSEST NEGATIVE
| | |
|---|---|
| **Finding** | Through legend/stride/pair-map and HYP-084…104: **`natural_token = 0`**. sajowl +572 natural pairs = 0 on 360 tapes. Expert index/zip/word-int/announcement paths (099–101) also fail. |
| **Why closest** | Forces the answer shape: either cell→symbol ≠ printed glyph, or the dual-token object lives in a **non-face-value / non-grid-tape** object (private-key example / intermediate), with the grid supplying indices or BSGS structure instead of spelling the token twice. |
| **Look** | Stop face-value selectors. Prefer: checkpoint-inside-longer-object; mask free slots filled from a *derived* tape that already contains one token; author media as procedure. Evidence: [`research/STATE_2026-12-11.md`](STATE_2026-12-11.md) §2 and [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

### ★3 — Digit lag 28/29 ≈ 21% (generator side-effect) — CLOSEST OPEN STRUCTURE
| | |
|---|---|
| **Finding** | Lag 28 = 104/497 (20.93%); lag 29 = 105/496 (21.17%); 2D (1,+3)/(1,+4) match; within-row lags 1–3 = **0%**; shuffles ~10%. |
| **Why closest** | Only durable **positive** statistic. If digits were produced by a process tied to the key or to BSGS parameters, this is the fingerprint. |
| **Look** | [`research/results/lag_stats.json`](results/lag_stats.json), [`research/geometric_lag_relation.svg`](geometric_lag_relation.svg). Ask what process yields (1,+3)/(1,+4) correlation *and* zero within-row lag-1. |

### ★4 — UTXO ↔ grid modulus package (constraints, not the key) — CLOSEST NUMERIC
| | |
|---|---|
| **Finding** | Author-intentional **92404** = **304² − 12**; **−304 ≡ 221 (mod 525)**; INT36(`9vw04`)=**16604356**; GREY5_FLAT=111; ΣM=72; announcement P=291. |
| **Why closest** | Cleanest numeric join between prize UTXO, pair-count 525, and mask token. |
| **Falsified today** | Pure arithmetic / phase×anchor / MITM on these constants alone (**HYP-102–104**) — so they are **bounds**, not a one-line scalar. |
| **Look** | Use as moduli / offsets *after* a grid-derived object exists — never as the whole answer. Rows in [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

### ★5 — Mask geometry: gap 25 = pair-row width; token ∉ Base58 — CLOSEST FORMAT CLUE
| | |
|---|---|
| **Finding** | Dual `9vw04` separated by **25** (= LD pairs/row). Literal `0` cannot sit in final Base58 WIF → token is intermediate/control. Author: zero “appears as is” somewhere in the path; WIF is final. |
| **Why closest** | Tells *where* zero and the token live in the pipeline (pre-WIF), and ties mask length to grid width. |
| **Look** | Intermediate that can hold `0` / `9vw04`, then Base58-encode to WIF — with grey#5-style bridge feeding that intermediate. Checked by [`research/scripts/validate_mask.py`](scripts/validate_mask.py). |

### ★6 — Closed grid algebra (ORDER / OMITTED / row 18) — FOUNDATION
| | |
|---|---|
| **Finding** | `letter(r,c)=ORDER[(c−r) mod 26]`; OMITTED=`SIGFEDCAPNQXLHKJMBORZ`=rev(ORDER[5:]); row **18** only grey-free; colour = letter class only. Author: intentional “mistakes.” |
| **Why close** | Any surviving construction must respect these; colour filters cannot add a second channel. |
| **Look** | Use OMITTED/ORDER as BSGS alphabets or omission operators (Brian/drop-N), not as more OCR fixes. [`clues/grid_meta.json`](../clues/grid_meta.json), [`research/scripts/validate_grid.py`](scripts/validate_grid.py). |

### ★7 — Today’s Expert wall as a *cleared corridor* — PATHFINDING
| | |
|---|---|
| **Finding** | 099 INDEX, 100 ZIP, 101 word/token ints, 102 pure math, 103 phase×anchors, 104 MITM — all Expert-exact miss (~2e6 EC stretch). |
| **Why close** | Removes the attractive wrong corridor (“announcement is the missing tape”). Next work must be a **new lead type**. |
| **Do not redo** | [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). |

---

## Explicitly not close (after today)

| Idea | Why demoted |
|---|---|
| Announcement char-index / zip / word-lengths | 099–101 dead |
| INT36×304 / ×25 / mod525 concat alone | 102 dead |
| Byte-rotate / XOR pack of anchors with greys | 103–104 dead |
| sajowl 572 as emission | 0 natural pairs (085) |
| Global 92404→9vw04 substitution | hybrid-only; still misses |
| Colour as independent tape | colour = letter |

---

## Where to look next (ordered)

1. **Micro-rule generalization of grey#5+6** across all 20 greys (same nudge family) → build one intermediate that can hold `0` / token.  
2. **Lag 28/29 generator hypothesis** with a single falsifiable FAIL-observable.  
3. **Author media** (`clues/table.jpg`, `clues/shanks.jpg`, `clues/rainbow.mp4`, `clues/media_forensics/`) as a *worked procedure*, not OCR text.  
4. **Checkpoint-in-longer-object** / mask free-slot fill that does **not** hand-paste `9vw04`×2 and does **not** assume face-value emission.  
5. Keep [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md) in every consult; paste the kill wall.

---

## One-paragraph resume

Closest answers we actually hold: a **single proven grid→token bridge** (grey#5 +6 → `9VW04`), a **proof that face-value reads never spell the token**, a **digit lag 28/29 fingerprint**, and a **UTXO/modulus/mask numeric package** that fails as a standalone key. Today’s rush killed announcement-as-data and pure-anchor arithmetic. Next search should generalize the grey#5 micro-rule and/or explain lag 28/29 — not reopen 099–104.

*Re-scored 2026-12-12 from the Dec 11–12 rush after HYP-104. Unsolved. No keys, WIFs, or SOLUTION in this note.*
