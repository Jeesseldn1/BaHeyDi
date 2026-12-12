# BaHeyDi / 9vw04 — Research findings and clue map

**Update 2026-12-12 (HYP-106) — start here:** [`CLOSEST_TO_ANSWER.md`](CLOSEST_TO_ANSWER.md) re-scores closeness as ★1 `natural_token = 0` (the open step is the cell→symbol / selection map), ★2 UTXO algebra as constraints, ★3 mask gap 25 / token not in Base58, ★4 ORDER/OMITTED/row 18, ★5 digit facts as constraints only (k=3 diagonal bias, no-repeat-within-3), then the cleared corridor HYP-099–106. **Lag 28/29 is killed as a payload channel** (artifact: z = +5.4 at k=3, 62% of cells off the tape, 2,000,000 EC checks, 0 hits; [`results/hyp106_lag_generator_REPORT.md`](results/hyp106_lag_generator_REPORT.md)). Grey#5+6 stays killed ([`results/hyp105_grey_nudge_REPORT.md`](results/hyp105_grey_nudge_REPORT.md)). Unique-finds ranking: [`RANKED_UNIQUE_FINDS.md`](RANKED_UNIQUE_FINDS.md). Kills: [`archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md`](archive/2026-12-12-pre-renew/KILLS_LIST_084-104.md). Unsolved. The historical clue map below is unchanged, including its earlier lag measurements.

**Status:** Working research note. Hypotheses are not a proposed solution.  
**Repository:** `Jeesseldn1/BaHeyDi`  
**Last audit:** 2026-12-11 (Asia/Singapore)  
**Companion files:** [`hypothesis_registry.md`](hypothesis_registry.md) · [`geometric_lag_relation.svg`](geometric_lag_relation.svg) · [`results/lag_stats.json`](results/lag_stats.json) · scripts under [`scripts/`](scripts/)

This document separates **verified facts**, **source observations**, **hypotheses**, and **tested/rejected approaches** so another researcher can see what is confirmed, what failed, and what remains worth testing. Prefer fewer reproducible findings over attractive but untested theories.

Do **not** treat this note as permission to publish private keys, WIF strings, seed phrases, or other secrets. Candidate checks belong in local tooling (`tools/check.py`) and must not be pasted into documentation.

---

## Evidence labels

| Label | Meaning |
|---|---|
| **A** | Explicit author evidence (verbatim post/reply in `clues/sources/`). |
| **B** | Reported observation (image feature or third-party analysis), independently rechecked where noted. |
| **C** | Hypothesis — interpretation requiring a discriminating test. |
| **U** | Uncertain transcription / missing frames / ASR glitches. (Portuguese transcript text is now on file; on-screen frames still unavailable.) |

Wording rule for unverified interpretations: use “may indicate”, “one possible interpretation is”, “remains unverified”, “the experiment did not produce a valid candidate”. Do **not** write “the cipher uses…”, “the answer is…”, or “this proves…” for an untested reading.

Status words used in the registry (defined in [`hypothesis_registry.md`](hypothesis_registry.md)): open, partially supported, tested, rejected, unresolved, similar-already-failed. No arbitrary confidence percentages.

---

# Part A — Verified facts

These claims are supported by repository artifacts and/or the validation scripts under `research/scripts/`. Re-run those scripts after any grid edit.

## A1. Canonical grid geometry

| Property | Value | Source |
|---|---|---|
| Rows | 21 | `clues/grid_meta.json`, `clues/grid_chars.txt`, `clues/pass_grid_audit.json` |
| Glyph slots per row | 50 | same |
| Total glyphs | 1,050 | 21 × 50 |
| Letter–digit pairs per row | 25 | alternating slots |
| Total pairs | 525 | 21 × 25 |
| Letter ORDER | `TUVWYZROBMJKHLXQNPACDEFGIS` | `grid_meta.json:letter_order` |
| Letter rule | `letter(r,c) = ORDER[(c − r) mod 26]` | 0 mismatches after O-normalisation (`validate_grid.py`, audit) |
| Row start | `ORDER[(-r) mod 26]` | verified |
| Grey letter O storage | letter slot stored as char `0` (unslashed oval glyph); 20 such pairs | audit + validator |
| Omitted letter per row | `SIGFEDCAPNQXLHKJMBORZ` | one ORDER letter missing each row |
| Grey-O digit helix | `10219675314392290314` | digits paired with O, row order; gap at row 18 (omitted letter O) |

**Validator:** `research/scripts/validate_grid.py` (ALL CHECKS PASSED on 2026-12-11).

## A2. Canonical colour source

| File | Role |
|---|---|
| **`clues/grid_meta.json:colours`** | **Authoritative** colour map. Image audit: 0 mismatches, 0 rule violations (`clues/pass_grid_audit.json`). |
| `clues/grid_colours.json` | Regenerated mirror of meta (2026-12-08); currently label-identical to meta (0 disagreements). Safe as a convenience copy; prefer meta in new scripts. |
| `clues/grid_colours.stale_bad_npairs.json.bak` | **Deprecated historical** pre-audit file. |

Stale-file disagreements vs meta (excluding any digit pink↔purple alias): **43**, verified by `research/scripts/validate_colours.py` on 2026-12-11:

- 40 slots: all 20 N-pairs (lavender in meta/image) mislabelled grey (18) or white (22).
- 3 slots on row 20: white letters `J` (slot 8), `I` (36), `T` (40) mislabelled grey.

Colour rule (meta): O-pair grey; M/G-pair blue; N-pair purple(=lavender); else white letter + pink digit.

**Warning:** `tools/transcribe.py` can rewrite `grid_colours.json` from OCR. Do not treat a fresh OCR dump as authoritative without re-running the image colour audit. Prefer `grid_meta.json:colours` always.

## A3. Digit-stream lag rates (specific representation)

**Representation (required for the numbers below):**

- Take the **21 × 25 digit matrix** (digit slot of each letter–digit pair).
- Flatten **row-major**: `S[i] = digit(r, c)` with `i = 25·r + c`.
- Linear lag `L` equality rate = fraction of positions with `S[i] == S[i+L]`.
- 2D offset `(dr,dc)` = fraction of in-range cells with `digit(r,c) == digit(r+dr, c+dc)` (**no wrap**).

**Recalculated 2026-12-11** (`research/scripts/compute_lag_stats.py` → [`results/lag_stats.json`](results/lag_stats.json)):

| Statistic | Rate | Hits / N |
|---|---|---|
| Within-row lag 1, 2, 3 | **0.000** | 0/504, 0/483, 0/462 |
| Linear lag 28 | **0.2093** | 104/497 |
| Linear lag 29 | **0.2117** | 105/496 |
| 2D (1,+3) | **0.2136** | 94/440 |
| 2D (1,+4) | **0.2095** | 88/420 |
| Uniform chance | 0.10 | — |

Null models (deterministic seeds) for lag 28/29 and (1,+3)/(1,+4) fall near ~0.09–0.13 — the observed ~0.21 rates remain elevated vs these shuffles.

**Geometric identity (index arithmetic, not a cipher proof):** for this 25-column flatten, `i+28 = 25(r+1)+(c+3)` and `i+29 = 25(r+1)+(c+4)` **when** `c+3` / `c+4` stay `< 25`. If not, the linear lag **crosses an extra row boundary** (57 sources for lag 28; 76 for lag 29). Diagram: [`geometric_lag_relation.svg`](geometric_lag_relation.svg) — labelled as geometric interpretation only.

These rates are **not** automatically true for the 1,050-glyph stream, letter-only streams, colour-filtered streams, or any sequence with dropped cells. Alternate-stream rates are recorded under `alternate_representations_not_the_claimed_source` in `lag_stats.json` for contrast only.

**Do not conclude:** elevated correlation proves a cipher, BSGS construction, or key derivation. Mechanism reading → [HYP-001](hypothesis_registry.md).

## A4. Published dual-token mask structure

From author post `clues/sources/gemfinderofx-2025-01-02.md`, validated by `research/scripts/validate_mask.py`:

```text
******9vw04********************9vw04
```

- Length 36 (= 6 + 5 + 20 + 5).
- Token `9vw04` occurs twice; start offsets 6 and 31; separation **25**.
- 25 equals the pair-row width; whether that is intentional remains [HYP-006](hypothesis_registry.md).
- This does **not** establish that the mask is a WIF template.

## A5. Published validation targets (public)

Recorded in `NOTES.md` / `tools/check.py` (public puzzle pages):

- Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
- Compressed pubkey and hash160 as in those files.

Use `tools/check.py` for candidate checks. Do not paste candidate secrets into git.

---

# Part B — Source observations

## B1. Author statements (grade A — see `clues/sources/`)

Selected verbatim themes (full text in the linked files):

| Theme | Source file (under `clues/sources/`) |
|---|---|
| Prize text includes `0.02 bitcoin ≈ $2,000.00`; “Everything for the private key can be found within this message.” | `gemfinderofx-2024-12-21.md` |
| “I don’t really like rainbows.” / later “is a hit” | `…2024-12-22.md`, `…2025-01-13-1878634169410203733.md` |
| Dual token in “private key example”; mask illustration | `gemfinderofx-2025-01-02.md` |
| “look in the mirror”; every word is a clue | `…2025-01-04-1875410257754882121.md` |
| Target format “WIF” | `…2025-01-05-1875982446598181044.md`, reinforced 2025-01-13 |
| Daniel Shanks / baby-step giant-step “very important” | `…2025-01-13-1878634169410203733.md` |
| “Nope just your Brian…”; spelling incorrect on purpose | `…2025-01-09.md`, `…2025-01-13-1878635172754788512.md` |
| Every Nth / fixed-interval skip cipher | `gemfinderofx-2026-03-01.md` |
| “0 ( zero ) not a ‘o’” and “appears as is in the WIF” | `…2026-11-16-2122436606015713739.md` |
| “not taking things at face value”; “even if technically not correct” | `gemfinderofx-2026-11-21.md` |
| Utility of repeated 🌈 hints; table+`#` media | `…2026-11-24-*.md` |

## B2. Kryo third-party observations (grade B/U)

**Video:** https://www.youtube.com/watch/ZVqCO1ZCHus (KryoTutorias / “Creo” in ASR).  
**Transcript file (verbatim tactiq.io export, Portuguese, auto-generated):** [`clues/kryo_ZVqCO1ZCHus_transcript_pt.txt`](../clues/kryo_ZVqCO1ZCHus_transcript_pt.txt)  
**Also summarised historically in:** [`clues/close_solver_search.md`](../clues/close_solver_search.md)  
**Text status:** spoken-line transcript on file ([`clues/kryo_ZVqCO1ZCHus_transcript_pt.txt`](../clues/kryo_ZVqCO1ZCHus_transcript_pt.txt)).  
**Frames status (2026-12-11):** yt-dlp download **succeeded** (640×360 mp4). Frames extracted to [`clues/kryo_frames/`](../clues/kryo_frames/) (see README there). Low resolution limits glyph certainty — “frame-verified” only when on-screen text is clearly readable.  
**Language:** Portuguese original lines quoted below; English is a careful translation.  
**Header ASR glitches (do not treat as facts):** “Creo” = Kryo; “000 dlares” / bare “000” stand in for spoken dollar amounts (announcement has ≈ $2,000; Kryo says **0.02** / **0,02 bitcoins** explicitly at 00:24 and 00:37); “9 ww4” = token `9vw04`; “if” / “wif” = WIF; “xá 25 M” ≈ SHA-256; “cifra degenera” ≈ Vigenère.

| ID | Timestamp | Exact Portuguese (from transcript file) | English | Image-visible vs speaker-inferred | ASR / certainty | Notes / frame status |
|---|---|---|---|---|---|---|
| K01 | 04:00.720–04:06.239 | «tem 42 colunas e 21 linhas isso dá 53 dígitos» | “there are 42 columns and 21 rows; that gives 53 digits” | Speaker count; unit for “colunas” unclear in speech | **U** for “53” (`42×21≠53`) | **Frame-verified (partial):** `dados.txt` ends with «42 COLUNAS DE TUDO» (`clues/kryo_frames/frame_03m29s.jpg`, `x3_frame_03m29s.jpg`). Digit-only isolation canvas also looks ~42-wide (`frame_03m08s.jpg`). Still **not** the canonical 50 glyph slots. Canonical grid unchanged. [HYP-009](hypothesis_registry.md). |
| K02 | 04:06–04:10 | «…um dígito de cada linha mesmo assim não dá 64 dígitos hexadecimais» | “even one digit per row still isn’t 64 hex digits” | Inference | Medium | Unchanged — explains why he discusses digit totals |
| K03 | 03:02–03:19 | «isolei todos os dígitos… tem seis… seis… nove seguido… em cada linha… sempre falta um dígito» | Isolated digits; runs six/six/nine; “each line always missing a digit” | On-screen digit grid + notes | High for referent | **Frame-verified (partial):** digit-only grid on canvas (`frame_03m08s.jpg`). `dados.txt` section «Teste de numeros faltando!» lists digit strings with a `|` and a short remainder (likely the digits he treats as “faltando”) — exact per-row mapping still hard at 360p. Canonical audit: every row contains all values 0–9 → **value-missing reading false**. |
| K04 | 03:21–03:30 | «são essas palavras essa essa e essa» | “these words: this, this and this” | On-screen only | N/A | **Frame-verified (partial):** `dados.txt` shows three capital letter-strings above «palavras iguais na vertical e horizontal». Third string clearly reads **`FEDCAP`**. First two are low-res / OCR-uncertain across frames (candidates include forms like `RZY…` / `QXLHKJ`). **Do not treat fuzzy OCR as definitive spelling.** Also notes «NENHUMA LETRA SE REPETE». |
| K05 | 03:38–03:49 | «todas as letras do alfabeto… todos os caracteres roxos estão também na cor violeta» | All alphabet letters present; purple chars also violet | Image + notes | Letters verified 26/26 | **Frame-verified (partial):** `dados.txt` has «todas as letras do alfabeto!» and «EXISTEM APENAS NUMEROS NA COR VIOLETA» (only numbers in violet) — slightly different claim than “purple=violet”. Colour naming remains potentially tautological under our labels. |
| K06 | 04:13–04:58 | «M6 M8… M6 M6 M6… Faltou um R… não tem nenhuma letra g… some… M» | Stagger / align; missing R; line without G; M disappears | Photoshop alignment of letter columns | Medium | **Frame-verified (partial):** Photoshop sessions show letter–digit grid with highlighting / layer copies (`frame_04m25s.jpg` etc.). Exact missing-R / no-G / M-gap cells not fully readable at 360p; still consistent with verified omitted-letter column. |
| K07 | 03:49–03:57 | MD5 / «xá 25 M» of image empty | Image file hashes empty | His experiment | “xá 25 M”≈SHA-256 | **Still third-party negative** (not reproduced). `dados.txt` also lists md5/sha256 image lines (glyphs uncertain at 360p). Cross-ref item **25**. |
| K08 | 05:01–05:31 | Caesar with B9 → shift B by 9; first-row digits as shifts | Custom Caesar | Code on screen | Low | **Frame-verified:** VS Code `test.py` `cifra_personalizada` (`frame_05m20s.jpg` / `x3_frame_05m20s.jpg`): `texto` ≈ first-row letters without digits; `deslocamentos` ≈ first-row digit string; output described as meaningless. Cross-ref `pass_caesar_hash` family (distinct pipeline; also empty). |
| K09 | 05:35–05:50 | Vigenère (“cifra degenera”) with on-screen key | Vigenère online tool | Key on screen | “degenera” ASR | **Frame-verified (partial):** browser on site112 Vigenère page (`frame_05m40s.jpg`); password field shows **`abc`** (may be placeholder). Encode/decode boxes empty in that frame. Exact intended key still **uncertain**. |
| K10 | 01:13–01:46 | Author «não gosto de arco-íris»; Kryo dismisses rainbow tables | Author quote + Kryo inference | Author line archived | Low | Third-party context only. Frames ~01:10 show X UI (not needed for wording). |
| K11 | 02:01–02:48 | «9 ww4» twice; not hex; not Base58 WIF (Kryo’s argument) | Dual token discussion | Author posts on screen | “ww4”/“if” ASR | Kryo’s reasoning, not author’s. Links HYP-006 / HYP-008. |

### Discrepancy: 42×21 vs 21×50 / 21×25

| Representation | Dimensions | Product | Status |
|---|---|---|---|
| Canonical glyphs | 21 × 50 | 1,050 | **Verified** |
| Canonical pairs | 21 × 25 | 525 | **Verified** |
| Kryo transcript + notes | 21 × 42 (“42 COLUNAS DE TUDO” in `dados.txt`) → spoken “53 dígitos” | 882 vs spoken 53 | Text+frames: 42 is his working width (likely digit-only / cropped view); “53” still U; canonical 50 glyphs unchanged |

Do **not** change canonical dimensions to accommodate Kryo without image evidence. Preserve K01 as U/B.

---

## B3. New author posts logged 2026-12-11 (grade A text; role = C / HOLD)

None of these four posts were previously listed in `NOTES.md` / `GROK_EXPERT_STEP.md` as dedicated entries (only a generic mention that public directories exist). Archived under `clues/sources/gemfinderofx-2026-12-*.md`. **UNTESTED / HOLD** — may be casual posting rather than puzzle hints. See [HYP-011…HYP-014](hypothesis_registry.md).

| ID | Asia/Singapore | UTC | Post | URL | Local artifacts |
|---|---|---|---|---|---|
| A-2026-12-11a | **2026-12-11 09:10:01** | 2026-12-11T01:10:01Z | Verbatim: `21,000,001` | https://x.com/GemfinderOfX/status/2131194763277942921 | `clues/sources/gemfinderofx-2026-12-11-2131194763277942921.md` |
| A-2026-12-10a | **2026-12-11 01:53:20** | 2026-12-10T17:53:20Z | Verbatim: `Art this is art.` + image “Bitcoin vs. Government” | https://x.com/GemfinderOfX/status/2131084865080848834 | `clues/sources/…2131084865080848834.md`; image `clues/newclue/bitcoin_vs_government_HZMiZBracAEVh1D.jpg` |
| A-2026-12-09a | **2026-12-10 01:28:00** | 2026-12-09T17:28:00Z | “This is a good starting place if you are attempting my puzzle!” + https://privatekeys.pw/puzzles/9vw04 | https://x.com/GemfinderOfX/status/2130716105316642937 | source md; page snapshot `clues/sources/privatekeys_pw_9vw04_2026-12-11.txt` |
| A-2026-12-09b | **2026-12-09 23:18:48** | 2026-12-09T15:18:48Z | Verbatim: `Block 138,725 ifykyk` (quote-post) | https://x.com/GemfinderOfX/status/2130683588765188429 | source md; quotes https://x.com/FabianoSolana/status/2130645536331944150 ; block facts `clues/sources/bitcoin_block_138725.json` |

### Curve image transcription (A-2026-12-10a)

- Title: **Bitcoin vs. Government**
- Left: orange curve, **y² = x³ + 7** (footer: Bitcoin / secp256k1)
- Right: blue curve, **y² = x³ − 3x + b** with  
  `b = 41058363725152142129326129780047268409114441015993725554835256314039467401291`
- Footer: “Curves drawn over the real numbers; NIST curve P-256 shown with a small b. Bitcoin: secp256k1. NIST FIPS 186, designed by the NSA.” Credit: **@PiusSprenger**
- **Check:** this decimal **matches** the standard NIST P-256 / FIPS 186-4 coefficient `b` (hex `5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B`). Verified by converting that public constant to decimal.

### Block 138,725 public facts (A-2026-12-09b)

Source: [blockstream.info](https://blockstream.info/api/block-height/138725) → hash, then `/api/block/<hash>` (fetched 2026-12-11).

| Field | Value |
|---|---|
| Height | 138725 |
| Hash | `0000000000000798115f302cb5f71cfc4146b0f21b61f1461537e91dfe28483c` |
| Timestamp | unix 1311995278 = **2011-07-30 03:07:58 UTC** / **11:07:58 Asia/Singapore** |
| tx_count | 92 |
| size / weight | 41397 / 165588 |

Facts only — no claim that this block encodes a solution.

### privatekeys.pw snapshot

Author linked https://privatekeys.pw/puzzles/9vw04. Text snapshot saved to `clues/sources/privatekeys_pw_9vw04_2026-12-11.txt` via WebFetch (direct `curl` from this environment received a Cloudflare block page). The page summarises the known public puzzle dossier; it is **not** a new solution.

# Part C — Hypotheses (open / partially supported / unresolved)

Each lead has a stable ID in [`hypothesis_registry.md`](hypothesis_registry.md). Summary:

| ID | Title | Status |
|---|---|---|
| [HYP-001](hypothesis_registry.md) | Digit lag 28/29 & offsets (1,+3)/(1,+4) as mechanism | Rates verified; mechanism **open** |
| [HYP-002](hypothesis_registry.md) | Rainbow as ordered sequence / permutation | **open** (filters already failed) |
| [HYP-003](hypothesis_registry.md) | Repeated 🌈 as iteration / stages | **open** (specific chain depths rejected) |
| [HYP-004](hypothesis_registry.md) | Announcement numerics / ratio 100000 | **open** |
| [HYP-005](hypothesis_registry.md) | “Brian” ≠ only “brain” | **open** (phrase sweeps failed) |
| [HYP-006](hypothesis_registry.md) | Mask geometry / 25-gap role | Structure verified; role **open** |
| [HYP-007](hypothesis_registry.md) | Shanks: search method vs encoded op | **open** with many walk variants rejected |
| [HYP-008](hypothesis_registry.md) | Literal zero vs Base58 WIF referent | **unresolved** |
| [HYP-009](hypothesis_registry.md) | Kryo 42×21 | **unresolved** |
| [HYP-010](hypothesis_registry.md) | Reverse rainbow-table lookup | **UNTESTED / HOLD** |
| [HYP-011](hypothesis_registry.md) | “21,000,001” post | **UNTESTED / HOLD** |
| [HYP-012](hypothesis_registry.md) | Curve art secp256k1 vs P-256 | **UNTESTED / HOLD** |
| [HYP-013](hypothesis_registry.md) | privatekeys.pw “starting place” | **UNTESTED / HOLD** |
| [HYP-014](hypothesis_registry.md) | “Block 138,725 ifykyk” | **UNTESTED / HOLD** |

### Rainbow / Shanks cross-reference (do not confuse “new” with “failed”)

| Proposed reading | Historical overlap in `GROK_EXPERT_STEP.md` | Classification |
|---|---|---|
| Colour filter / de-rainbow / colour codes | Items **1, 28, 31** | similar-already-failed |
| Rainbow hash-reduction chains depth 51–53 | Item **12** | rejected |
| Textbook R_i chains; shallow L=1..6 distinct R_i | Items **24, 34** | rejected |
| Cayley first-hit “rainbow walk” | Item **9** | rejected |
| Two-token rainbow endpoints; reverse lookup without table | Item **15** (Expert #2/#5) | rejected *as runnable* (missing reduction/table) — reverse remains HOLD only if artifacts define table+space ([HYP-010](hypothesis_registry.md)) |
| Ordered colour sequence / permutation with fixed artifact order | Not the same as the above | **genuinely open** if order is pre-specified |
| Shanks chalkboard OCR | Item **25** | rejected / out of scope |
| H1 pair-permute strides; lattice walks (1,±3)/(1,±4) | Items **6, 30** | rejected |
| BSGS as ECDLP on published pubkey | Reject list in `GROK_EXPERT_STEP.md` | do not pursue |
| BSGS over a *newly defined* artifact group | — | open only with explicit group/base/target |

---

# Part D — Tested and rejected approaches (do not repeat blindly)

Authoritative exhausted list: [`GROK_EXPERT_STEP.md`](../GROK_EXPERT_STEP.md) (items 1–34+) and the chronological log [`NOTES.md`](../NOTES.md).

Highlights closest to the leads above:

1. Colour×dimension-skip / baby-giant windows — 0.  
2. Broad every-Nth / post-metadata strides — 0.  
3. Large author-literal passphrase × hash sweeps — 0.  
4. Mask→52 fills from trusted streams — 0.  
5. Five “0 as is” literal readings — 0.  
6. **H1** Shanks-style pair permutations (incl. corrected 23/1) — **family retired**.  
9–10. Cayley / digit walks — stopped.  
12, 24, 34. Rainbow-style hash / R_i chains (deep and shallow) — 0; **forward** direction exhausted for those reductions.  
15. Expert reverse-lookup / two-token endpoints — rejected for missing table/reduction in archive (not a successful run).  
23. Wildcard Base58 fill (~17M) — 0; **policy: stop hunting literal ASCII `0` inside valid WIF**.  
25. Media forensics (shanks/table/puzzle/rainbow/nov27) — 0 payload.  
28–33. Colour-code streams, every-Nth, lattice walks, de-rainbow brainwallets, dual `9vwo4` embed, mirrors — 0.  
30. Fixed-geometry walks including (1,+3)/(1,+4) — 0 (**distinct from verifying correlation rates**).

Pipeline sanity (planted candidate round-trip): PASS — earlier negatives are not tooling failures (`GROK_EXPERT_STEP.md` item 26).

### Third-party negatives from Kryo’s video (not reproduced in this audit)

Logged for completeness from [`clues/kryo_ZVqCO1ZCHus_transcript_pt.txt`](../clues/kryo_ZVqCO1ZCHus_transcript_pt.txt); success criteria and code are his, shown on screen:

| Kryo ID | What he reports | Our cross-reference |
|---|---|---|
| K07 | MD5 / SHA-256 of the image file “returned nothing” | Item **25** media forensics (no payload); early image/stream hashes in `NOTES.md` — no key |
| K08 | Caesar using first-row letter+digit shifts (e.g. B9) → meaningless text | `pass_caesar_hash` family / post-cipher passes — empty (different exact pipeline) |
| K09 | Vigenère with an on-screen key → meaningless | No matching successful hit in repo logs; key text unknown without frames |

These do **not** replace our experiment log; they only record that an early public walkthrough already abandoned those angles.


---

# Part E — Token, mask, and zero (unresolved referent)

**Verified:** mask structure and dual `9vw04` (Part A4); author says the character is digit zero and “appears as is in the WIF” (Part B1); Base58 excludes `0`.

**Careful reading:**

- Do **not** silently rewrite `0` → `o` / `O` in intermediates.
- A zero may belong to a salt, passphrase, intermediate string, or nonstandard representation.
- A literal `0` **cannot** appear in a *standard* Base58Check WIF string.
- The later “not face value” / “technically not correct” reply may qualify the WIF wording — exact referent still **unresolved**.
- Do **not** claim the author contradicted themselves until that referent is fixed.

See [HYP-008](hypothesis_registry.md).

---

# Part F — Reproducibility and validation

## How to verify claims

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # once
python3 research/scripts/validate_grid.py       # geometry + letter cycle + helix
python3 research/scripts/validate_colours.py    # canonical colour source + stale 43
python3 research/scripts/validate_mask.py       # 36-char mask + offsets
python3 research/scripts/compute_lag_stats.py   # lag 28/29 + nulls → results/lag_stats.json
.venv/bin/python tools/check.py --selftest      # verifier wiring (no puzzle solve)
```

| Claim | Script / artifact |
|---|---|
| Load grid | `research/scripts/_canon.py` reads `clues/grid_meta.json` (+ asserts equality with `grid_chars.txt`) |
| Row/column counts | `validate_grid.py` |
| Letter cycle | `validate_grid.py` |
| 21×25 pairs / digit streams | `_canon.digits()` |
| Colour-filtered streams | Use `grid_meta.json:colours` only |
| Lag correlations | `compute_lag_stats.py` |
| Mask length / offsets | `validate_mask.py` |
| Candidate vs published target | `tools/check.py` (prints match booleans / derived address; writes `SOLUTION.txt` only on hit — that path is gitignored) |

### Script contracts

- Read canonical repo data; do not embed duplicate grids.
- Deterministic; no network.
- Do not print private keys or recovered secrets.
- Assertions for dimensions; explain what they do **not** prove (see each script’s docstring).
- Not a brute-force framework.

### Image-level colour re-measure

Historical PASS: `clues/pass_grid_audit.json`. The helper `tools/grid_audit_colour.py` is a rough classifier and is **not** the audited pipeline; prefer the stored audit verdict unless you re-run the full lattice colour method documented there.

---

# Part G — Clue-to-mechanism map (method, not answers)

Purpose: if a hint is intentional, what *role* could it play, what observable should follow, and what falsifies that reading?

Mechanism role vocabulary: Representation · Alphabet/mapping · Ordering · Selection · Transformation · Iteration · Geometry · Search method · Validation · Decoy/negative constraint.

Recommended first discriminating questions:

| Clue / observation | Candidate role(s) | First discriminating question |
|---|---|---|
| Rainbow references | Ordering, iteration, representation | What does repetition add that a single reference does not? |
| Daniel Shanks | Search method / encoded strides | What group, base, target, and strides — fixed before search? |
| Every Nth character | Selection | What fixes stride and offset independently? |
| `9vw04` repeated | Representation / selection | Literal token, mask anchor, or instruction? |
| Zero “in the WIF” | Representation / negative constraint | What exact object contains zero? |
| 36-char mask | Geometry / selection | Why are anchors 25 apart? |
| Digit correlations | Transformation (maybe) | Do modular differences *predict* held-out transitions? |
| Custom alphabet | Mapping / ordering | Independently specified and used consistently? (ORDER formula: **yes**, as geometry.) |
| Brian | Identifier | Source-grounded referent beyond numerology? |
| Announcement amounts | Scaling | Does the ratio explain another independent property? |
| Kryo stagger | Geometry | Fixed reproducible rule? (omitted-letter column: partially) |
| Purple/violet | Mapping | Objectively measurable and non-tautological? |

Failed experiments should record input dataset/version, script path, parameters, output summary, validation method, rejection reason, and adjacent variants **not** tested — so a narrow miss is not mistaken for rejecting an entire clue family.

---

# Part H — Immediate priorities (documentation-driven)

1. Keep rainbow/Shanks work cross-linked to `GROK_EXPERT_STEP.md` before any new run.  
2. Prefer predictive tests for HYP-001 over more (1,+3) walks.  
3. Resolve HYP-008 referent from author Q&A context if screenshots of the parent tweet are recovered.  
4. Re-OCR Kryo `dados.txt` letter-strings from a higher-resolution source if needed; treat 360p spellings as provisional.  
5. Hold HYP-010 until plaintext space + endpoint table are artifact-defined.  
6. Do not publish candidate secrets in commits, logs, or this note.

---

## Important limitations

- Kryo transcript + frames filed (`clues/kryo_ZVqCO1ZCHus_transcript_pt.txt`, `clues/kryo_frames/`). 360p limits exact OCR of some `dados.txt` letter-strings and the Vigenère key beyond the visible `abc` field.  
- Lag rates are verified **only** for the 21×25 digit row-major stream described above.  
- No candidate private key, WIF, or solution is claimed.  
- Public trackers still list the challenge unsolved as of the last `NOTES.md` status check.
