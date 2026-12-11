# HYP-041 — USER's adjusted tables (2026-12-11) as the cell→symbol definition

**Run:** `research/user_table_2026-12-11/run_hyp041.py` → `results.json`
**Verdict:** MISS. 0 EC hits. `SOLUTION.txt` absent. Target `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v` not recovered.

## What the two user artifacts actually encode (verified against grid_meta)
- **table_diagonal_SIGFED.png** — the 26-col display grid. The red anti-diagonal cell in each
  row is the *empty/omitted* cell. Reading top-right→down-left it spells
  **OMITTED = SIGFEDCAPNQXLHKJMBORZ**, and this equals `ORDER[(25−r0)%26]` for each row — i.e.
  it is exactly the already-known missing-letter sequence. **No new information**; it is a visual
  restatement of `row_start_rule` + the per-row omitted letter. (Holds, not a new key.)
- **table_mirror_rightshift.png** — header `column index k (p+r) mod 26 — mirror / right-shift`.
  Each row r0 places display slot `k` at column `(k + r0) % 26`, leaving one **hole** at
  `(r0+25)%26`. Confirmed cell-by-cell (r1 hole→col25, r2→col0, r3→col1 …). This is a
  pure right-rotation of each row by r0; it relabels columns but preserves the ORDER content.

## Pipeline (control-validated)
Planted control: throwaway compressed WIF (len 52, `K/L`-prefixed) injected twice into a synthetic
stream. The window-extractor found it (8 windows) and the Base58Check decoder recovered the exact
private key. **extracted=True, decoded=True** → the extraction→decode→EC path works end-to-end, so a
real hit would not be silently dropped.

## Families run (A–E)
- **A — full 21×26 wrap-hole grids** under 3 hole rules `h=(r+25)%26`, `h=r%26`, `h=(25−r)%26`.
  Reading orders: row-major / reversed / within-row mirror (RL) / column-major / all 26 diagonal
  offsets. Letters, digits, and interleaved L+D streams.
- **B — Vigenère/caesar lookup sheet** on the `(r+25)%26`-hole grid: col `= (p±r), (r−p), (p+2r),
  mirror(25−k)` mod 26, hole→right-neighbour, 60-sample streams (digits and L+D).
- **C — omitted-diagonal streams**: OMITTED itself, `FEDCAP=OMITTED[3:9]`, row-last digits,
  cross-row digit of each omitted letter.
- **D — digit lag** `(1,±3)/(1,±4)` re-measured on the 26-col remapped grids.
- **E — mask overlay** `******9vw04********************9vw04` slid over every digit stream; literal
  token positions required to match before taking the window.

## Counts
- Streams generated: **205**
- Streams literally containing `9vw04` (any TOKENS, case-insensitive incl. lowercasing letters): **0**
- WIF-shaped (51/52-char, `5/K/L`-prefixed, Base58) windows found across all streams: **0**
- EC checks performed: **0** (no candidate ever survived the cheap token/WIF-shape filter)
- Mask-overlay windows passing literal match: **0**

## Why 0 streams contain the token (the real blocker, unchanged)
`9vw04` needs lowercase `v` and `w`. Every grid-derived stream is **uppercase letters + 0–9 digits**;
no fixed rule in the user's two tables assigns *case*. The remapping geometry relabels columns but
does not introduce a case channel, so the token literally cannot form. `V` and `W` are always
adjacent (consecutive in ORDER), giving 20 `V,W`-adjacent windows; flanking them with the required
`9…0…4` never hits.

## Strongest partial
Row 8 (LR): `V,W` adjacent flanked by digits **2,0,4** → spells `2vw04`. The trailing `0` and `4`
are correct; leading digit is `2`, not `9`. Expected exact matches under null ≈ 0.02 over 20 windows,
so this is noise, not signal.

## Next unblock (unchanged from prior passes)
The missing primitive is the author's **case rule** (which cells/colours/positions become lowercase)
— without it no stream can contain the WIF alphabet's lowercase letters. The user's two tables are
geometrically self-consistent and re-confirm OMITTED and the (p+r) rotation, but add **no new
symbol-assignment rule**. Recommend asking the author (or Grok Expert, research-framed) specifically:
"given the (p+r)mod26 sheet, what maps a cell to a character's **case**, and does a hole read as the
omitted letter or its neighbour?" That single rule is the gate.
