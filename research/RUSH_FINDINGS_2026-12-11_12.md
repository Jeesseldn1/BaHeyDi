# Rush findings — 2026-12-11 & 2026-12-12 (Gem Finder 9vw04)

**Repo:** [Jeesseldn1/BaHeyDi](https://github.com/Jeesseldn1/BaHeyDi)  
**Status:** Unsolved. Offline oracle only. **No private keys / WIFs / SOLUTION in this note.**  
**Scope:** Evidence from the Dec 11–12 grind (HYP-084 … HYP-104) plus the durable facts those runs rest on.

**Read first:** [`CLOSEST_TO_ANSWER.md`](CLOSEST_TO_ANSWER.md) (closeness re-score), then [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md). This note opens with the unique-finds table, then the fact sheet, then the ruled-out wall.

Companions (archive): [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md), [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md), [`OPEN_LEADS_AND_DO_NOT_REDO.md`](archive/2026-12-12-pre-renew/OPEN_LEADS_AND_DO_NOT_REDO.md), [`STATE.json`](archive/2026-12-12-pre-renew/STATE.json), [`EXPERT_CONSULT_PACK.md`](archive/2026-12-12-pre-renew/EXPERT_CONSULT_PACK.md). Path map: [`archive/2026-12-12-pre-renew/README.md`](archive/2026-12-12-pre-renew/README.md).

This is a **ranked-finds note plus a ruled-out map**, not a proposed solution. Prefer the kill list over re-running the same idea with new parameters.

---

## Ranked unique finds (start here)

Most valuable first. Grades: **P** proven from artifacts/scripts · **N** strong negative · **A** author-verbatim · **B** third-party rechecked. Full evidence, “why this is unpublished elsewhere”, and where to look: [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md).

| Rank | Find | Grade |
|---:|---|---|
| 1 | Face-value streams: **`natural_token = 0`** through HYP-106. The open step is the cell→symbol / selection map. | **N** |
| 2 | UTXO algebra: **92404 = 304² − 12**; **−304 ≡ 221 (mod 525)**. Constraints, not a scalar (HYP-102–104 miss). | **P** + **A** |
| 3 | Mask gap **25** = pair-row width. Token ∉ Base58 (control/intermediate). | **P** |
| 4 | Closed form: `letter(r,c) = ORDER[(c−r) mod 26]` (525/525); **OMITTED = rev(ORDER[5:])**; grey gap **only at row 18**. | **P** |
| 5 | Digit constraints only: no-repeat-within-3, and a weak k=3 diagonal (z = +5.4, 62% of cells off the tape). Not a payload. | **P** + **N** |
| 6 | **Colour = letter class**. Audit: 0 mismatches. Not a second channel. | **P** |
| 7 | Cleared corridor HYP-099–106, including grey digit nudges and lag-as-payload. | **N** |
| 8 | Kryo **42×21** is a working crop. Canonical grid remains **21×50 / 21×25**. | **P/B** |

Closeness order is [`CLOSEST_TO_ANSWER.md`](CLOSEST_TO_ANSWER.md). Grey#5+6 is killed (HYP-105). Lag 28/29 as a cipher is killed (HYP-106): [`results/hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md).

---

## 1. Verified facts (evidence)

### 1.1 Puzzle / target (public)
| Fact | Value | Evidence |
|---|---|---|
| Prize address | `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` | on-chain / author; `tools/common_gf.py` |
| Compressed TARGET_PUB | `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b` | `tools/common_gf.py` |
| UTXO sats | **92404** (= 304² − 12) | author: “I sent it like that for a reason” |
| Mask token | `9vw04` (twice, 25 apart) | image / mask |
| INT36(`9vw04`) | **16604356** | base36 |
| −304 mod 525 | **221** | arithmetic |
| Final form | **WIF** | author |
| `9vw04` ∉ Base58 | no `0` in Base58 alphabet | alphabet; token is control/intermediate, not literal WIF text |

### 1.2 Grid (re-audited)
| Fact | Value | Evidence |
|---|---|---|
| Geometry | 21 × 50 glyphs = 21 × 25 LD pairs (**525** pairs) | `clues/grid_meta.json`, validators |
| Letter rule | `letter(r,c) = ORDER[(c−r) mod 26]` | 0 mismatches after O-normalisation |
| ORDER | `TUVWYZROBMJKHLXQNPACDEFGIS` | meta |
| OMITTED (per-row missing) | `SIGFEDCAPNQXLHKJMBORZ` = rev(ORDER[5:]) | meta |
| Grey letter glyph | stored/printed as **`0`** (20 grey pairs) | audit |
| Grey digits M | `10219675314392290314` (ΣM = **72**) | helix |
| Only grey-free row | **row 18** | digit helix gap |
| Grey windows (HYP-105) | `3VW48` is (row 5, col 12), m=6, pair-flat **137**. Pair-flat **111** is (row 4, col 11), m=9, windows `9VW24`/`9VW28`/`9VW20`. `3VW48`→`9VW04` is +6 mod 10 on all three digits and does **not** generalize | [`results/hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md) |
| Announcement (2024-12-21) | **341** chars; author-planted `9vw04` at offset **P = 291** | `clues/post_2024-12-21.txt` |

### 1.3 Author HARD cues (locked 2026-12-12)
1. **BSGS / Shanks is real** (engine, not metaphor).  
2. **Rainbow = hit-signal** (confirmation), not an emission tape.  
3. **Brian** A↔I + **drop-N** / missing-n’s / omission.  
4. **Greys = INDICES** (where to look), **not** additive shifts.  
5. **Mirror** in scope (incl. Dec 11 X mirror photo).  
6. **WIF** is the final encoding.  
7. Zero appears **as printed** (`0`).  
8. **92404** UTXO intentional.

One-page copy: [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md).

### 1.4 Statistical signal that survived (find #1)
| Signal | Observation | Status |
|---|---|---|
| Digit lag **28 / 29** | 104/497 (20.93%) and 105/496 (21.17%); (1,+3) 94/440 (21.4%); (1,+4) 88/420 (21.0%); within-row lags 1–3 = 0% | **Artifact, not a payload** (HYP-106). Weak k=3 diagonal, z = +5.4, 326/525 cells off the tape. Do not decode it. [`results/hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md). |

### 1.5 Negative facts that every Dec 11–12 suite reconfirmed (find #2 and #9)
| Negative fact | Evidence |
|---|---|
| **Natural `9vw04` / `9VW04` never emerges** from grey / Brian / mirror / drop-N streams | `natural_token = 0` across suites 084–105. The `3VW48`+6 spelling is a one-grey coincidence (HYP-105), not a face-value emission. |
| Digit run **`92404` almost never appears** in emitted strings | `contains_92404 = 0` in 099–101, 104; `b36 % 92404 == 0` survivors = 0 in 099–100. |
| Accidental `b36 % 525 ∈ {111,221}` hits are **noise** | 13 / 9 / 87 / 4 accidental gates; none led to the target pubkey. |
| Forced mask-fill (hand-paste `9vw04`×2) proves nothing | HYP-079/080/084/088 rejected. |
| Offline oracle misses are **not tooling failures** | Every suite ran planted-key self-tests (plants 3/3 … 15/15 PASS). |

---

## 2. What the Dec 11–12 rush ruled out (by family)

This is find **#9** in one table: the closest wrong paths, already measured. Full one-line kills + EC counts: [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md).

| Block | HYP | Ruled out |
|---|---|---|
| Spacing / mirror / Expert early | 084–090 | Middle-20 hash; sajowl 572; mirror BSGS; OMITTED giant; alphabet→Base58; transpose; mirrored grey pack |
| Control-plane grid-only | 091–096 | UTXO modular; dual-marker BSGS; marker-as-control intervals (102 seeds); two-scale meet; grey-perm; omission coords |
| Announcement × grid (text) | 097–098 | Ann-control BSGS + row18⊂ann **false**; omission-as-delimiter |
| Expert 12g INDEX | **099** | Mi→emit from announcement tape; OMITTED-BSGS-ann; row18 seam — `contains_92404=0` |
| Expert 12h INTERLEAVE | **100** | Ann⇄grid zip / OMITTED blocks / mirror pack — only accidental ≡221 mod 525 |
| Expert 12i control-ints | **101** | Word lengths as strides; token offset P=291 as rotation; checksum⊕greys |
| Expert 12j pure arithmetic | **102** | Exact `(16604356×304+92404)`, `×25` swaps, mod-525 concat 181‖4 — all miss |
| Expert 12k phase×anchors | **103** | Rotate-by-ΣM=72; row18 XOR pack; OMITTED ORDER limb-select |
| Expert 12l MITM | **104** | BSGS collision `(baby−giant)≡221 mod 525` (exact i=j=11, diff 16511996); XOR meet; pad-21 |
| Grey digit nudge | **105** | 835 variants; best score 1 = shuffle max; `3VW48`→`9VW04` is +6 mod 10 on all three digits of the m=6 grey at pair-flat 137; 144 oracle checks, 0 hits |
| Lag generator | **106** | k=3 diagonal consistency 0.379 vs 0.323±0.010 (z=+5.4); 62% of cells deviate; no anchor on the tape; 12 intermediates + 2,000,000 EC checks, 0 hits |

**Rough EC this stretch alone:** well over **2×10⁶** unique offline pubkey checks across 084–104, plus 144 on HYP-105 and 2,000,012 on HYP-106, **0 hits**.

Do **not** re-parameterise these families, do **not** generalize the grey +6 nudge, and do **not** treat lag 28/29 as a cipher. The open step is the cell→symbol / selection map. Colour = letter and the OMITTED closed form stay as constraints.

Earlier wall (HYP-001…083) in this repo: [`research/STATE_2026-12-11.md`](STATE_2026-12-11.md), [`GROK_EXPERT_STEP.md`](../GROK_EXPERT_STEP.md), [`research/hypothesis_registry.md`](hypothesis_registry.md).

---

## 3. What to test next (follows from the finds)

No claim of probability of solving. These are the under-tested questions the ranking leaves open. They are not a second kill list.

### From find #1 — The missing cell→symbol / selection map
- **Why:** Face-value letters+digits never naturally emit `9vw04`. HYP-105 removed the grey +6 window. HYP-106 removed lag 28/29 as the missing generator.  
- **Where to look:** colour legend + intentional-mistake semantics (Brian / missing-n) as *selection rules*, not post-filters on an already-chosen tape. Prior transcription audit: 0 mismatches — prefer interpretation over re-OCR ([`clues/pass_grid_audit.json`](../clues/pass_grid_audit.json)).  
- **Do not:** invent R1/R2/R3 case rules already killed in the earlier wall, and do not hand-paste `9vw04`×2.

### Author media as a worked example (not as another text tape)
- **Why:** Text-stream readings of announcement/grid are exhausted (find #9, HYP-099–104). Author media may show *how* BSGS/rainbow/mirror are meant to be applied.  
- **Where to look:** `clues/table.jpg`, `clues/shanks.jpg`, `clues/rainbow.mp4`, frames under `clues/media_forensics/`, posts under `clues/sources/` and `clues/newclue/`.  
- **Do not:** OCR the media back into another 099-style character index.


### Untested artifact hold-list (low prior, cheap)
- HYP-011 (“21,000,001” post), HYP-012 (curve art secp256k1 vs P-256), HYP-013, HYP-014 (block 138,725).  
- **Where:** [`research/STATE_2026-12-11.md`](STATE_2026-12-11.md) §3; [`research/hypothesis_registry.md`](hypothesis_registry.md).

### Explicitly closed by find #9
Announcement-as-data (index / zip / word-ints), pure INT36×UTXO arithmetic, grey-phase×anchor byte games, MITM on anchors+steps 21/25, the grey digit-nudge family, and lag 28/29 as a payload — **missed** (099–106). Keep the UTXO anchors (find #2) as constraints.

---

## 4. Where to look (checklist)

1. Read [`CLOSEST_TO_ANSWER.md`](CLOSEST_TO_ANSWER.md) first (cell→symbol map is ★1), then [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md).  
2. Read [`HARD_CUES_CARD.md`](archive/2026-12-12-pre-renew/HARD_CUES_CARD.md) before any new suite.  
3. Skim [`KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md); if the idea matches a row, **stop**.  
4. Read [`OPEN_LEADS_AND_DO_NOT_REDO.md`](archive/2026-12-12-pre-renew/OPEN_LEADS_AND_DO_NOT_REDO.md).  
5. Load the oracle locally: `tools/common_gf.py` / `tools/check.py` — planted-key self-test first; never paste keys into git.  
6. For the open step: design one falsifiable cell→symbol rule. Do not open lag 28/29 as that test; HYP-106 already closed it.  
7. For author media: open `clues/table.jpg`, `clues/shanks.jpg`, `clues/rainbow.mp4`; write a *procedure* the media demonstrates, then one offline FAIL-observable.  
8. Before any external consult: paste the kill wall + HARD cues (template in [`EXPERT_CONSULT_PACK.md`](archive/2026-12-12-pre-renew/EXPERT_CONSULT_PACK.md)).  
9. Machine state at archive cut: [`STATE.json`](archive/2026-12-12-pre-renew/STATE.json) (`solution=false`). Later reports: [`results/hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md), [`results/hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md).

---

## 5. Safety / framing
- Public puzzle analysis only. Offline pubkey check.  
- Never commit private keys, WIFs, seed phrases, or funded-wallet recovery wording.  
- On a future oracle hit: write a protected local SOLUTION file only; do not put secrets in this repo.

---

*Compiled 2026-12-12 (Asia/Singapore) from the pre-renew continuity archive after HYP-104. Ranking is the lead; the wall is the constraint.*
