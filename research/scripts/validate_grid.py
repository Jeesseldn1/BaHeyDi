#!/usr/bin/env python3
"""Validate the canonical grid structure (offline, deterministic, no keys).

Input : clues/grid_meta.json, clues/grid_chars.txt (via _canon.py)
Output: human-readable report on stdout; exit code 1 on any failed assertion.

Checks
  1. 21 rows x 50 glyph slots = 1,050 glyphs; 21 x 25 = 525 letter-digit pairs.
  2. Even slots are letters (or the stored '0' for the grey letter O), odd slots are digits.
  3. letter(r, c) == ORDER[(c - r) mod 26] for all 525 pairs (after O-normalisation).
  4. Each row omits exactly one of the 26 ORDER letters; prints the omitted-letter string.
  5. Grey-O digit helix (digit paired with each O, row order) and the row lacking an O.
  6. Descriptive counts used when checking third-party claims (digit slots, per-row absent
     digit values, letters present). These are counts only.

What this does NOT prove: that the formula is the author's construction method, that any
count is meaningful, or anything about the private key.
"""
from collections import Counter
import sys
import _canon as C

fail = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fail.append(msg)

rows = C.glyph_rows()
ORDER = C.order()
L, D = C.letters(), C.digits()

check(len(rows) == 21, f"rows = {len(rows)} (expected 21)")
check(all(len(r) == 50 for r in rows), "every row has 50 glyph slots")
check(sum(len(r) for r in rows) == 1050, "1,050 glyph slots total")
check(sum(len(r) for r in L) == 525, "525 letter-digit pairs (21 x 25)")
check(all(rows[r][j].isalpha() or rows[r][j] == "0" for r in range(21) for j in range(0, 50, 2)),
      "even slots are letters (or stored '0' = grey letter O)")
check(all(rows[r][j].isdigit() for r in range(21) for j in range(1, 50, 2)), "odd slots are digits")
o_slots = [(r, c) for r in range(21) for c in range(25) if rows[r][2 * c] == "0"]
check(len(o_slots) == 20, f"letter-slot '0' (grey O) count = {len(o_slots)} (expected 20)")

mism = [(r, c, L[r][c], ORDER[(c - r) % 26]) for r in range(21) for c in range(25)
        if L[r][c] != ORDER[(c - r) % 26]]
check(not mism, f"letter(r,c) == ORDER[(c-r) mod 26] for all 525 pairs (mismatches: {len(mism)})")
check(all(L[r][0] == ORDER[(-r) % 26] for r in range(21)), "row r starts with ORDER[(-r) mod 26]")

omitted = "".join((set(ORDER) - set(L[r])).pop() for r in range(21))
check(all(len(set(L[r])) == 25 for r in range(21)), "each row contains 25 distinct letters (one ORDER letter omitted)")
print(f"INFO omitted letter per row (r=0..20): {omitted}")
check(omitted == "SIGFEDCAPNQXLHKJMBORZ", "omitted-letter string matches the documented value")

helix = "".join(str(D[r][c]) for r, c in o_slots)
no_o = [r for r in range(21) if "O" not in L[r]]
print(f"INFO grey-O digit helix (row order): {helix}; rows without O: {no_o}")
check(helix == "10219675314392290314", "helix matches documented value")

letters_present = sorted(set(ch for row in L for ch in row))
print(f"INFO distinct letters present: {len(letters_present)} (A-Z all present: {len(letters_present) == 26})")
print(f"INFO digit slots: {sum(len(r) for r in D)}; characters that are '0'-'9' in the raw glyph text: "
      f"{sum(ch.isdigit() for r in rows for ch in r)} (includes the 20 stored grey-O letter slots)")
absent = ["".join(str(d) for d in range(10) if d not in D[r]) or "-" for r in range(21)]
print(f"INFO digit values absent per row (r=0..20): {absent}")
print(f"INFO rows with exactly one absent digit value: {sum(len(a) == 1 and a != '-' for a in absent)}/21")
freq = Counter(d for row in D for d in row)
print(f"INFO digit frequencies 0..9: {[freq[d] for d in range(10)]}")

print("\nRESULT:", "ALL CHECKS PASSED" if not fail else f"{len(fail)} CHECK(S) FAILED")
sys.exit(1 if fail else 0)
