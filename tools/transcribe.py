#!/usr/bin/env python3
"""Segment the Gem Finder grid, OCR cells, classify colours."""
from __future__ import annotations
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
import easyocr

IMG = Path("/workspace/gemfinder/clues/puzzle.jpg")
OUT = Path("/workspace/gemfinder/clues")

def main():
    im = Image.open(IMG).convert("RGB")
    arr = np.array(im)
    H, W, _ = arr.shape
    print(f"image {W}x{H}", flush=True)

    # Detect content bbox: non-black pixels
    mask = arr.max(axis=2) > 40
    ys, xs = np.where(mask)
    y0, y1 = ys.min(), ys.max() + 1
    x0, x1 = xs.min(), xs.max() + 1
    print(f"content bbox x={x0}-{x1} y={y0}-{y1}", flush=True)

    # Estimate rows from horizontal projection
    row_proj = mask[y0:y1, x0:x1].sum(axis=1)
    # Find gaps (near-zero rows)
    thresh = row_proj.max() * 0.05
    in_row = row_proj > thresh
    rows = []
    start = None
    for i, v in enumerate(in_row):
        if v and start is None:
            start = i
        elif not v and start is not None:
            rows.append((y0 + start, y0 + i))
            start = None
    if start is not None:
        rows.append((y0 + start, y1))
    print(f"detected {len(rows)} rows", flush=True)

    # Estimate cols from first row vertical projection
    ry0, ry1 = rows[0]
    col_proj = mask[ry0:ry1, x0:x1].sum(axis=0)
    threshc = col_proj.max() * 0.05
    in_col = col_proj > threshc
    cols = []
    start = None
    for i, v in enumerate(in_col):
        if v and start is None:
            start = i
        elif not v and start is not None:
            cols.append((x0 + start, x0 + i))
            start = None
    if start is not None:
        cols.append((x0 + start, x1))
    print(f"detected {len(cols)} cols from row0", flush=True)

    # If col count looks wrong, assume fixed pitch
    # agntn says 21x50; image desc said 21x44. Prefer measured.
    n_rows, n_cols = len(rows), len(cols)
    if n_cols < 40 or n_cols > 55:
        # force 50 cols evenly
        n_cols = 50
        cw = (x1 - x0) / n_cols
        cols = [(int(x0 + i * cw), int(x0 + (i + 1) * cw)) for i in range(n_cols)]
        print(f"forced {n_cols} cols", flush=True)
    if n_rows != 21:
        # try force 21
        rh = (y1 - y0) / 21
        rows = [(int(y0 + i * rh), int(y0 + (i + 1) * rh)) for i in range(21)]
        n_rows = 21
        print(f"forced {n_rows} rows", flush=True)

    reader = easyocr.Reader(["en"], gpu=False, verbose=False)
    grid = []
    colour_grid = []

    def classify_colour(cell_rgb):
        # mean of bright pixels
        m = cell_rgb.max(axis=2) > 40
        if m.sum() < 3:
            return "black"
        pix = cell_rgb[m].astype(np.float32)
        mean = pix.mean(axis=0)
        r, g, b = mean
        # HSV-ish
        mx, mn = mean.max(), mean.min()
        sat = 0 if mx == 0 else (mx - mn) / mx
        # grey: low sat
        if sat < 0.25:
            if mx > 180:
                return "white"
            return "grey"
        # pink/magenta: r high, b medium, g low
        if r > 150 and b > 80 and g < r * 0.7 and r >= b:
            return "pink"
        # purple/lavender: r and b both high, g lower
        if r > 100 and b > 120 and g < min(r, b) * 0.85:
            return "purple"
        # blue/cyan: b dominant
        if b > r and b > g:
            return "blue"
        if r > 180 and g > 180 and b > 180:
            return "white"
        return f"other({int(r)},{int(g)},{int(b)})"

    for ri, (ry0, ry1) in enumerate(rows):
        row_chars = []
        row_cols = []
        for ci, (cx0, cx1) in enumerate(cols):
            cell = arr[ry0:ry1, cx0:cx1]
            colour = classify_colour(cell)
            # OCR: pad cell on black
            pad = 4
            cell_img = np.zeros((ry1 - ry0 + 2 * pad, cx1 - cx0 + 2 * pad, 3), dtype=np.uint8)
            cell_img[pad:pad + (ry1 - ry0), pad:pad + (cx1 - cx0)] = cell
            # upscale for OCR
            from PIL import Image as PImage
            pil = PImage.fromarray(cell_img).resize(
                (cell_img.shape[1] * 4, cell_img.shape[0] * 4), PImage.NEAREST
            )
            res = reader.readtext(np.array(pil), allowlist="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", detail=0, paragraph=False)
            ch = res[0].strip() if res else "?"
            if len(ch) > 1:
                # take first alnum
                ch = next((c for c in ch if c.isalnum()), "?")
            row_chars.append(ch)
            row_cols.append(colour)
        grid.append("".join(row_chars))
        colour_grid.append(row_cols)
        print(f"R{ri:02d} {grid[-1]}", flush=True)

    (OUT / "grid_chars.txt").write_text("\n".join(grid) + "\n")
    (OUT / "grid_colours.json").write_text(json.dumps({"rows": colour_grid, "chars": grid}, indent=2))
    print("wrote", OUT / "grid_chars.txt", OUT / "grid_colours.json")
    print("shape", len(grid), "x", len(grid[0]) if grid else 0)

if __name__ == "__main__":
    main()
