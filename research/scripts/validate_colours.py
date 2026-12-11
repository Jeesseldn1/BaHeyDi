#!/usr/bin/env python3
"""Compare colour maps and designate the authoritative source (offline, no image).

Input :
  * clues/grid_meta.json:colours          (audited against puzzle.jpg in pass_grid_audit)
  * clues/grid_colours.json               (current regenerated copy)
  * clues/grid_colours.stale_bad_npairs.json.bak (pre-2026-12-08 file)
  * clues/pass_grid_audit.json            (historical audit: 0 mismatches vs meta)

Output: disagreement counts; exit 1 if current grid_colours.json disagrees with meta
        after the documented pink/purple digit-slot alias, or if stale disagreements
        are not exactly 43.

Does NOT re-measure the image. Image-level verification is documented in
clues/pass_grid_audit.json (verdict PASS, 0 mismatches vs meta).
"""
import json, sys
from collections import Counter
import _canon as C

meta = C.colours()
cur = json.loads(C.COLOURS_CURRENT.read_text())
stale = json.loads(C.COLOURS_STALE.read_text())
audit = json.loads((C.ROOT / "clues" / "pass_grid_audit.json").read_text())

print(f"INFO grid_colours.json source note: {cur.get('source', '(none)')[:160]}")
print(f"INFO pass_grid_audit colour verdict: observed_vs_grid_meta_colours_mismatches="
      f"{audit['colour_check']['observed_vs_grid_meta_colours_mismatches']}; "
      f"colour_rule_violations={audit['colour_check']['colour_rule_violations']}")

# Alias: regenerated grid_colours uses 'purple' for digit-slot pink AND for N-pair lavender.
# Meta uses 'pink' for digit-slot and 'purple' for N-pair. After regenerating, digit pinks
# should match meta pinks; N-pair purple should match meta purple.
pairs_cur = Counter()
dis_cur = []
for r in range(21):
    for j in range(50):
        a, b = meta[r][j], cur["rows"][r][j]
        pairs_cur[(a, b)] += 1
        if a != b:
            dis_cur.append((r, j, a, b))
print(f"INFO meta vs current grid_colours label pairs: {dict(pairs_cur)}")
print(f"{'PASS' if not dis_cur else 'FAIL'} current grid_colours.json disagreements vs meta: {len(dis_cur)}")

# Stale: count real disagreements (ignore digit pink↔purple alias only if the stale file used it).
dis_stale = []
for r in range(21):
    for j in range(50):
        a, b = meta[r][j], stale["rows"][r][j]
        # digit-slot pink/purple alias is not a real error
        if a == "pink" and b == "purple" and j % 2 == 1:
            continue
        if a != b:
            dis_stale.append((r, j, a, b, C.glyph_rows()[r][j]))
print(f"PASS" if len(dis_stale) == 43 else "FAIL",
      f"stale file real disagreements vs meta (excluding digit pink↔purple alias): {len(dis_stale)} (expected 43)")
# Classify
by_kind = Counter()
for r, j, a, b, ch in dis_stale:
    if a == "purple" and b in ("grey", "white"):
        by_kind[f"N-pair lavender mislabelled as {b}"] += 1
    elif a == "white" and b == "grey":
        by_kind[f"white letter mislabelled grey (row {r} slot {j} char {ch})"] += 1
    else:
        by_kind[f"other {a}->{b}"] += 1
print("INFO stale disagreement breakdown:")
for k, v in sorted(by_kind.items()):
    print(f"  {v:3d}  {k}")
rows_hit = sorted({r for r, *_ in dis_stale})
print(f"INFO stale affected rows: {rows_hit}")

print("\nCANONICAL COLOUR SOURCE: clues/grid_meta.json:colours")
print("DEPRECATED (historical): clues/grid_colours.stale_bad_npairs.json.bak")
print("COMPATIBLE REGENERATED MIRROR: clues/grid_colours.json (label-identical to meta after 2026-12-08)")
print("Prefer grid_meta.json:colours in all new scripts. tools/transcribe.py still writes a")
print("fresh grid_colours.json on OCR runs; do not treat that output as authoritative without")
print("re-running the image colour audit.")
ok = (not dis_cur) and len(dis_stale) == 43
print("\nRESULT:", "ALL CHECKS PASSED" if ok else "CHECKS FAILED")
sys.exit(0 if ok else 1)
