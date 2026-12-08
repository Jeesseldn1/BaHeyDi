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

## Main indexes

- [`NOTES.md`](NOTES.md) — chronological working log: every pass, its inputs, and its result.
- [`GROK_EXPERT_STEP.md`](GROK_EXPERT_STEP.md) — the exhausted-hypothesis list and status summary.
- `CLAUDE_*.md` — research briefs and questions prepared for external review.

## Layout

| Path | Contents |
| --- | --- |
| `clues/` | Puzzle image (`puzzle.jpg`, `puzzle_orig.jpg`), author post transcriptions (`sources/`), hint media (`table.jpg`, `shanks.jpg`, `rainbow.mp4`, `nov27.*`), grid data (`grid_chars.txt`, `grid_meta.json`, `grid_colours.json`), and `pass_*.json` / `pass_*.txt` run logs. |
| `clues/human_eye_crops/`, `crops/` | Enlarged crops of grid rows, O-pairs and diagonals. |
| `clues/media_forensics/` | Frames and contrast/high-pass treatments of the published images and animations. |
| `tools/` | Python scripts for each search pass plus `check.py`, the offline candidate verifier. |
| `npmpkg/` | Copy of the public `agntn-puzzles` npm package (source + tarball). |

## Transcription audit

- Cell-by-cell audit of the 21×25 letter-digit grid against `puzzle.jpg`: **PASS**
  (1,050/1,050 glyphs and colours; Cayley letter formula and grey-O helix checks OK). See
  [`clues/pass_grid_audit.json`](clues/pass_grid_audit.json).
- `clues/grid_colours.json` was **regenerated from the audited `grid_meta.json` colour map**. The
  previous stale copy (43 wrong labels on N-pairs and row 20) is kept for reference as
  `clues/grid_colours.stale_bad_npairs.json.bak`. No search pass had used the stale file.

## Status

Ongoing — open unsolved research; awaiting new author hints, a named near-miss solver, or clue corrections.

## Setup

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

The OCR library (easyocr) is optional and only needed for `tools/reconstruct_grid.py`.
