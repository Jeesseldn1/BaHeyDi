#!/usr/bin/env python3
"""Reconstruct Gem Finder 21x50 grid from cyclic letter order + per-cell digit OCR."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageEnhance
import easyocr

# Letter cycle (O after R). Confirmed by grey-pair at cols 14-15 on row 0.
ORDER = list("TUVWY ZROBMJKHLXQNPACDEFGIS".replace(" ", ""))
assert len(ORDER) == 26 and set(ORDER) == set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

IMG = Path("/workspace/gemfinder/clues/puzzle.jpg")
OUT = Path("/workspace/gemfinder/clues")

def detect_geometry(arr):
    mask = arr.max(axis=2) > 40
    ys, xs = np.where(mask)
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    row_proj = mask[y0:y1, x0:x1].sum(axis=1)
    thresh = row_proj.max() * 0.05
    in_row = row_proj > thresh
    rows, start = [], None
    for i, v in enumerate(in_row):
        if v and start is None:
            start = i
        elif not v and start is not None:
            rows.append((y0 + start, y0 + i)); start = None
    if start is not None:
        rows.append((y0 + start, y1))
    ry0, ry1 = rows[0]
    col_proj = mask[ry0:ry1, x0:x1].sum(axis=0)
    threshc = col_proj.max() * 0.05
    in_col = col_proj > threshc
    cols, start = [], None
    for i, v in enumerate(in_col):
        if v and start is None:
            start = i
        elif not v and start is not None:
            cols.append((x0 + start, x0 + i)); start = None
    if start is not None:
        cols.append((x0 + start, x1))
    return rows, cols

def colour_family(L: str) -> str:
    if L == "O":
        return "grey"
    if L in ("M", "G"):
        return "blue"
    if L == "N":
        return "purple"
    return "pinkwhite"  # white letter, pink digit

def main():
    im = Image.open(IMG).convert("RGB")
    arr = np.array(im)
    rows, cols = detect_geometry(arr)
    assert len(rows) == 21 and len(cols) == 50, (len(rows), len(cols))
    print(f"geom {len(rows)}x{len(cols)}", flush=True)

    reader = easyocr.Reader(["en"], gpu=False, verbose=False)

    def read_digit(cell_rgb):
        # upscale + high contrast
        pil = Image.fromarray(cell_rgb)
        pil = ImageOps.expand(pil, border=6, fill=(0, 0, 0))
        pil = pil.resize((pil.width * 6, pil.height * 6), Image.NEAREST)
        # to grayscale boosted
        g = ImageOps.grayscale(pil)
        g = ImageEnhance.Contrast(g).enhance(2.5)
        rgb = np.stack([np.array(g)] * 3, axis=-1)
        res = reader.readtext(rgb, allowlist="0123456789", detail=1, paragraph=False)
        if not res:
            return "?"
        # pick highest confidence digit char
        best = "?"
        best_c = -1.0
        for (_bbox, text, conf) in res:
            for ch in text:
                if ch.isdigit() and conf > best_c:
                    best, best_c = ch, conf
        return best

    full_chars, full_colours, full_conf = [], [], []
    for ri, (ry0, ry1) in enumerate(rows):
        start_idx = (-ri) % 26
        letters = [ORDER[(start_idx + k) % 26] for k in range(25)]
        chars, colours = [], []
        for i, L in enumerate(letters):
            cx0, cx1 = cols[2 * i]
            # digit cell
            dx0, dx1 = cols[2 * i + 1]
            dcell = arr[ry0:ry1, dx0:dx1]
            digit = read_digit(dcell)
            fam = colour_family(L)
            if L == "O":
                chars.extend(["0", digit])
                colours.extend(["grey", "grey"])
            else:
                chars.extend([L, digit])
                if fam == "pinkwhite":
                    colours.extend(["white", "pink"])
                elif fam == "blue":
                    colours.extend(["blue", "blue"])
                elif fam == "purple":
                    colours.extend(["purple", "purple"])
                else:
                    colours.extend([fam, fam])
        s = "".join(chars)
        full_chars.append(s)
        full_colours.append(colours)
        print(f"R{ri:02d} {s}", flush=True)

    (OUT / "grid_chars.txt").write_text("\n".join(full_chars) + "\n")
    meta = {
        "letter_order": "".join(ORDER),
        "n_rows": 21,
        "n_cols": 50,
        "chars": full_chars,
        "colours": full_colours,
        "row_start_rule": "ORDER[(-row_index) % 26], 25 consecutive letters; O rendered as grey digit 0",
        "colour_rule": "O=grey pair; M,G=blue; N=purple; else white letter + pink digit",
    }
    (OUT / "grid_meta.json").write_text(json.dumps(meta, indent=2))
    unk = sum(c.count("?") for c in full_chars)
    print(f"wrote grid; unknown digits={unk}", flush=True)

if __name__ == "__main__":
    main()
