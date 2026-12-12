# HARD CUES CARD — Gem Finder 9vw04 (one page)
Archived 2026-12-12 (Asia/Singapore). No keys, no WIFs, no solution here.

**Correction (HYP-105):** the grid line that joins “grey #5”, flat **111**, and raw `3VW48` mixes two greys. `3VW48` is (row 5, col 12), m=6, 0-based index 5, pair-flat **137**. Pair-flat **111** is (row 4, col 11), m=9, windows `9VW24`/`9VW28`/`9VW20`. `3VW48`→`9VW04` is +6 mod 10 on all three digits, and generalizing it is killed (835 variants, best score 1 = shuffle max, 144 oracle checks, 0 hits). See `research/results/hyp105_grey_nudge_REPORT.md`.

## Author-confirmed / hard cues
- BSGS is real (Shanks/baby-giant is an intended mechanism).
- Rainbow = hit-signal (a confirmation cue, not an emission tape).
- Brian A↔I swap + drop-N ("missing n's" / omitted letters).
- Greys = INDICES (not shifts).
- Mirror is in scope.
- WIF is the FINAL form.
- Zero glyph is as printed: '0' ("appears as is").
- 92404 sats UTXO is intentional (author: "I sent it like that for a reason.").
- 9vw04 is NOT Base58 (no '0') → it is a control / intermediate token, never literal WIF text.
- Author 2026-12-11: grid is exactly as designed; "mistakes" are intentional.

## Grid
- 21 rows × 50 glyphs = 21 × 25 letter+digit (LD) pairs. letter(r,c) = ORDER[(c−r) mod 26].
- ORDER = TUVWYZROBMJKHLXQNPACDEFGIS   (ORDER[:5] = TUVWY)
- OMITTED = SIGFEDCAPNQXLHKJMBORZ  (= rev(ORDER[5:]); the missing 26th slot per row)
- M (grey digits, 20) = 10219675314392290314 ; ΣM = 72
- Row 18 is the ONLY grey-free row. Grey cells print glyph '0'.
- Mask: ******9vw04********************9vw04 (two tokens 25 apart = pair-row width)
- GREY5_FLAT = 111 ; grey #5 raw 3VW48, +6 → 9VW04 (only natural VW origin on the raw grid)

## Numeric anchors
- INT36('9vw04') = 16604356
- UTXO = 92404 sats = 304² − 12 ;  −304 ≡ 221 (mod 525)
- Announcement (2024-12-21) is 341 chars; token 9vw04 sits at offset P = 291.
- Position-aware face map 92404 ↔ 9vw04 only works as a hybrid (mid 4→w, last 4→4) (HYP-077 report).

## Target (public data only)
- Address: bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
- hash160: 1d370807509edbc004b999aad16f0665bc071e3f
- Compressed pubkey (TARGET_PUB, from common_gf.py): 039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b
- UTXO tx (92404 sats): 67dbb2436ed6d064b96b5854c31f74856e86152a11a4ea8224bbd3ba78984a21

## Oracle
- Code: /workspace/gemfinder/tools/common_gf.py (copy: snapshot/common_gf.py). Also tools/check.py.
- Python env: /workspace/gemfinder-venv (bin/python; coincurve + bech32).
- Grid data: /workspace/gemfinder/clues/grid_meta.json (chars+colours), clues/grid_chars.txt (copies in clues_copy/).
- Every suite used planted-key self-tests (plants 3/3 … 15/15 PASS) so misses are not tooling failures.
