# Colour data sources

| Path | Status | Notes |
|---|---|---|
| `clues/grid_meta.json` → `colours` | **Canonical** | Matches image audit (`clues/pass_grid_audit.json`: 0 mismatches). |
| `clues/grid_colours.json` | Compatible mirror | Regenerated 2026-12-08 from meta; keep in sync or ignore in favour of meta. |
| `clues/grid_colours.stale_bad_npairs.json.bak` | Deprecated | 43 bad labels (20 N-pairs + 3 row-20 whites). Preserved for history. |

New scripts must load colours from `grid_meta.json`. See `research/scripts/validate_colours.py` and `research/scripts/_canon.py`.

`tools/transcribe.py` still writes `grid_colours.json` when OCR is run; treat that write as untrusted until an image audit regenerates or confirms it.
