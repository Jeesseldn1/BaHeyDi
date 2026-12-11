#!/usr/bin/env python3
"""Validate the published 36-character dual-token mask (offline, no keys).

Input : clues/sources/gemfinderofx-2025-01-02.md (author transcript)
Output: report; exit 1 on failure.

Does NOT prove the mask is a WIF template or a position map over any particular object.
"""
import re, sys
from pathlib import Path
import _canon as C

src = C.MASK_SOURCE.read_text()
# Escape-asterisk form as archived: \*\*\*\*\*\*9vw04\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*\*9vw04
m = re.search(r"(\\?\*){6}9vw04(\\?\*){20}9vw04", src)
if not m:
    print("FAIL could not locate mask in", C.MASK_SOURCE)
    sys.exit(1)
raw = m.group(0).replace("\\", "")
print(f"PASS located mask in {C.MASK_SOURCE.name}: {raw!r}")
assert len(raw) == 36, len(raw)
assert raw.count("9vw04") == 2
i0, i1 = raw.find("9vw04"), raw.rfind("9vw04")
print(f"PASS length={len(raw)}; token starts at {i0} and {i1}; separation={i1 - i0}")
assert i0 == 6 and i1 == 31 and i1 - i0 == 25
assert raw == "******9vw04********************9vw04"
print("PASS structure 6 + 5 + 20 + 5 = 36; tokens begin 25 positions apart")
print("INFO 25 equals the documented pair-row width; coincidence vs intent is open (see HYP-006)")
print("INFO Base58 alphabet excludes '0'; author statement that '0 appears as is in the WIF'")
print("      is therefore unresolved as to referent (see HYP-008 / unresolved questions)")
print("RESULT: ALL CHECKS PASSED")
