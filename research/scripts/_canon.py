"""Shared loader for the canonical BaHeyDi grid data (offline, deterministic).

Canonical sources (see research/BaHeyDi_research_findings_and_clue_map.md, "Canonical data"):
  * glyphs  : clues/grid_meta.json  -> "chars"   (identical to clues/grid_chars.txt; asserted)
  * colours : clues/grid_meta.json  -> "colours" (image-audited; see clues/pass_grid_audit.json)
  * ORDER   : clues/grid_meta.json  -> "letter_order"

Conventions used by every script in research/scripts/:
  * glyph matrix  : 21 rows x 50 glyph slots, slot j even = letter slot, j odd = digit slot.
  * pair matrix   : 21 rows x 25 pairs, pair column c = j // 2.
  * The letter O is drawn as an unslashed grey oval but is STORED as the character '0' in the
    letter slot (20 cells). `letters()` normalises those 20 letter slots to 'O'. Digit slots are
    never normalised.
  * Row-major flattening: index i = 25*r + c for pair-level sequences, i = 50*r + j for glyphs.

Nothing here derives, prints or tests keys.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
META_PATH = ROOT / "clues" / "grid_meta.json"
CHARS_PATH = ROOT / "clues" / "grid_chars.txt"
COLOURS_CURRENT = ROOT / "clues" / "grid_colours.json"
COLOURS_STALE = ROOT / "clues" / "grid_colours.stale_bad_npairs.json.bak"
MASK_SOURCE = ROOT / "clues" / "sources" / "gemfinderofx-2025-01-02.md"

N_ROWS, N_GLYPHS, N_PAIRS = 21, 50, 25


def load_meta() -> dict:
    return json.loads(META_PATH.read_text())


def glyph_rows() -> list[str]:
    meta = load_meta()
    rows = meta["chars"]
    txt = [r for r in CHARS_PATH.read_text().splitlines() if r]
    assert rows == txt, "grid_meta.json:chars differs from grid_chars.txt"
    assert len(rows) == N_ROWS and all(len(r) == N_GLYPHS for r in rows)
    return rows


def order() -> str:
    o = load_meta()["letter_order"]
    assert len(o) == 26 and len(set(o)) == 26 and set(o) == set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    return o


def letters() -> list[list[str]]:
    """21x25 letter matrix, O-normalised (letter-slot '0' -> 'O')."""
    return [[("O" if r[2 * c] == "0" else r[2 * c]) for c in range(N_PAIRS)] for r in glyph_rows()]


def digits() -> list[list[int]]:
    """21x25 digit matrix from the digit slots (odd glyph positions)."""
    out = []
    for r in glyph_rows():
        row = [r[2 * c + 1] for c in range(N_PAIRS)]
        assert all(ch.isdigit() for ch in row)
        out.append([int(ch) for ch in row])
    return out


def colours() -> list[list[str]]:
    cols = load_meta()["colours"]
    assert len(cols) == N_ROWS and all(len(r) == N_GLYPHS for r in cols)
    return cols
