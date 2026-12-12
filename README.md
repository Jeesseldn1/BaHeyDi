# BaHeyDi

Offline research notes and exhausted-search logs for the public **Gem Finder** puzzle by
[@GemfinderOfX](https://x.com/GemfinderOfX) (tag `9vw04`).

- Puzzle page (agntn.dev): https://puzzles.agntn.dev/collections/9vw04
- Puzzle page (writteninbitcoin): https://writteninbitcoin.com/en/puzzles/gem-finder

This repository is a research dossier: transcriptions of the published grid and clues, cropped
and enhanced images, scripts for the candidate constructions that were tried, and the logs of those
runs. All 26+ hypothesis families logged here came back negative. The puzzle prize address is
public knowledge (it is on the puzzle pages above). **No private keys or solutions are included**,
and nothing here is a tutorial for claiming funds; it is research documentation only.

## Research documentation

Research documentation contains the current clue map, hypotheses, reproducibility notes, and
historical experiment results. Hypotheses are not established solutions; consult the experiment
history before repeating a test.

Start here: [`research/CLOSEST_TO_ANSWER.md`](research/CLOSEST_TO_ANSWER.md) — closeness re-score after HYP-106 (★1 `natural_token = 0` / cell→symbol map, ★2 UTXO algebra as constraints, ★3 mask gap 25 / token not Base58, ★4 ORDER/OMITTED/row 18, ★5 digit facts as constraints only). Lag 28/29 and grey#5+6 are killed. Then [`research/RANKED_UNIQUE_FINDS.md`](research/RANKED_UNIQUE_FINDS.md). Unsolved.

| Document | Contents |
| --- | --- |
| [`research/CLOSEST_TO_ANSWER.md`](research/CLOSEST_TO_ANSWER.md) | **Start here.** Closest-to-answer re-score after HYP-106. Cell→symbol map first. Unsolved. |
| [`research/results/hyp106_lag_generator_REPORT.md`](research/results/hyp106_lag_generator_REPORT.md) | HYP-106: lag 28/29 is a k=3 diagonal artifact, not a payload (2,000,000 EC checks, 0 hits). |
| [`research/results/hyp105_grey_nudge_REPORT.md`](research/results/hyp105_grey_nudge_REPORT.md) | HYP-105: grey digit-nudge family killed (835 variants, 144 oracle checks, 0 hits). |
| [`research/RANKED_UNIQUE_FINDS.md`](research/RANKED_UNIQUE_FINDS.md) | Unique-vs-other-solvers ranking of the same evidence. |
| [`research/RUSH_FINDINGS_2026-12-11_12.md`](research/RUSH_FINDINGS_2026-12-11_12.md) | Verified facts, then the HYP-084–106 ruled-out wall. |
| [`NOTES.md`](NOTES.md) | Chronological working log: every pass, its inputs, and its result. |
| [`GROK_EXPERT_STEP.md`](GROK_EXPERT_STEP.md) | Exhausted-hypothesis list and status summary (do-not-repeat). |
| [`research/BaHeyDi_research_findings_and_clue_map.md`](research/BaHeyDi_research_findings_and_clue_map.md) | Verified facts · source observations · hypotheses · rejected approaches · reproducibility. |
| [`research/hypothesis_registry.md`](research/hypothesis_registry.md) | Stable IDs (HYP-001…) with prediction, test, falsification, and prior-work links. |
| [`research/geometric_lag_relation.svg`](research/geometric_lag_relation.svg) | Geometric interpretation of digit lags 28/29 (not a cipher proof). |
| [`research/results/lag_stats.json`](research/results/lag_stats.json) | Recalculated lag / null-model statistics. |
| [`research/scripts/`](research/scripts/) | Small offline validators (`validate_grid.py`, `validate_colours.py`, `validate_mask.py`, `compute_lag_stats.py`). |

Canonical clue data:

| Path | Role |
| --- | --- |
| [`clues/grid_meta.json`](clues/grid_meta.json) | **Authoritative** chars + colours + ORDER. |
| [`clues/grid_chars.txt`](clues/grid_chars.txt) | 21×50 glyph transcription (must match meta). |
| [`clues/grid_colours.json`](clues/grid_colours.json) | Regenerated colour mirror (prefer meta). |
| [`clues/grid_colours.stale_bad_npairs.json.bak`](clues/grid_colours.stale_bad_npairs.json.bak) | Deprecated pre-audit colour file (43 bad labels). |
| [`clues/pass_grid_audit.json`](clues/pass_grid_audit.json) | Cell-by-cell glyph/colour audit (PASS). |
| [`clues/post_2024-12-21.txt`](clues/post_2024-12-21.txt) | Announcement text. |
| [`clues/sources/`](clues/sources/) | Archived author posts (verbatim). |
| [`clues/kryo_ZVqCO1ZCHus_transcript_pt.txt`](clues/kryo_ZVqCO1ZCHus_transcript_pt.txt) | KryoTutorias YouTube transcript (tactiq.io, PT, auto-ASR). |
| [`clues/kryo_frames/`](clues/kryo_frames/) | Extracted video frames (360p) + README. |
| [`clues/newclue/`](clues/newclue/) | Newer author media (e.g. curve comparison image). |

`CLAUDE_*.md` files are research briefs prepared for external review.

## Layout

| Path | Contents |
| --- | --- |
| `clues/` | Puzzle image (`puzzle.jpg`, `puzzle_orig.jpg`), author post transcriptions (`sources/`), hint media (`table.jpg`, `shanks.jpg`, `rainbow.mp4`, `nov27.*`), grid data, and `pass_*.json` / `pass_*.txt` run logs. |
| `clues/human_eye_crops/`, `crops/` | Enlarged crops of grid rows, O-pairs and diagonals. |
| `clues/media_forensics/` | Frames and contrast/high-pass treatments of the published images and animations. |
| `tools/` | Python scripts for each search pass plus `check.py`, the offline candidate verifier. |
| `research/` | Closest-to-answer note first, then ranked unique finds, clue map, hypothesis registry, lag schematic, validation scripts and results. |
| `npmpkg/` | Copy of the public `agntn-puzzles` npm package (source + tarball). |

## Transcription audit

- Cell-by-cell audit of the 21×25 letter-digit grid against `puzzle.jpg`: **PASS**
  (1,050/1,050 glyphs and colours; Cayley letter formula and grey-O helix checks OK). See
  [`clues/pass_grid_audit.json`](clues/pass_grid_audit.json).
- **Authoritative colours:** `clues/grid_meta.json:colours`. `clues/grid_colours.json` was
  regenerated from that map after the audit. The previous stale copy (43 wrong labels on N-pairs
  and row 20) is kept as `clues/grid_colours.stale_bad_npairs.json.bak`. Prefer meta in new scripts;
  `tools/transcribe.py` OCR output is not authoritative until re-audited.

## Status

Ongoing — open unsolved research; awaiting new author hints, a named near-miss solver, or clue corrections.

## Setup

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

The OCR library (easyocr) is optional and only needed for `tools/reconstruct_grid.py`.

Quick validation (no network, no key search):

```
python3 research/scripts/validate_grid.py
python3 research/scripts/validate_colours.py
python3 research/scripts/validate_mask.py
python3 research/scripts/compute_lag_stats.py
.venv/bin/python tools/check.py --selftest
```
