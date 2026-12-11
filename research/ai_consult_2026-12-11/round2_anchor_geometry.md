# Round 2 — Anchor geometry structural test (2026-12-11, Asia/Singapore)

**Claim under test (ChatGPT):** Mask tokens at offsets 6 and 31 are 25 apart (= pairs/row). Under one-output-symbol-per-pair row-major reading they would occupy the **same five columns** in adjacent rows: `(r, c..c+4)` and `(r+1, c..c+4)`.

**Supply rule (fixed):** cell supplies symbol `s` if its digit equals `s` (digit symbols) or its letter equals `s` case-insensitively (letter symbols). Digit `0` is digit-only by default; letter `O` supplying `0` counted separately. No keys printed. No grind.

Canonical data: `clues/grid_meta.json` via `_canon.py`. Log: `round2_anchor_geometry.json`.

Token `9vw04`. T1 candidate windows: `r∈[0,19]`, `c∈[0,20]` → **420**.

---

## T1 — Same columns, adjacent rows, exact token

| Metric | Count | Passing `(r,c)` |
|---|---|---|
| Both rows pass | **0** | — |
| At least one row passes | **0** | — |
| Both rows (`O` may supply `0`) | **0** | — |
| At least one (`O`→`0`) | **0** | — |

### Structural audit

Letter `(r,c)=ORDER[(c−r) mod 26]`, `ORDER=TUVWYZ…`, so V then W are consecutive. Windows whose letters fit token positions 1–2 require `c−r≡1 (mod 26)` → in-range **`c=r+1`** (one column per row).

**VW-aligned 5-cell windows:** 20. With digits `9**04`: **0**.

| (r,c) | letters | digits | `9**04`? |
|---|---|---|---|
| (0,1) | `UVWYZ` | `38205` | False |
| (1,2) | `UVWYZ` | `59362` | False |
| (2,3) | `UVWYZ` | `04853` | False |
| (3,4) | `UVWYZ` | `27049` | False |
| (4,5) | `UVWYZ` | `95286` | False |
| (5,6) | `UVWYZ` | `30472` | False |
| (6,7) | `UVWYZ` | `83519` | False |
| (7,8) | `UVWYZ` | `49631` | False |
| (8,9) | `UVWYZ` | `27904` | False |
| (9,10) | `UVWYZ` | `05287` | False |
| (10,11) | `UVWYZ` | `40352` | False |
| (11,12) | `UVWYZ` | `52874` | False |
| (12,13) | `UVWYZ` | `02614` | False |
| (13,14) | `UVWYZ` | `85260` | False |
| (14,15) | `UVWYZ` | `13579` | False |
| (15,16) | `UVWYZ` | `80263` | False |
| (16,17) | `UVWYZ` | `48276` | False |
| (17,18) | `UVWYZ` | `25814` | False |
| (18,19) | `UVWYZ` | `52063` | False |
| (19,20) | `UVWYZ` | `17259` | False |

Near-miss digits only (not passes): `(4,5)=95286` (leading 9); `(8,9)=27904` (`04` tail).

---

## T2 — Exactly one adjacent transposition (same swap both rows)

| Swap idx | Token | Both rows | At least one | Both `(r,c)` |
|---|---|---|---|---|
| 0 | `v9w04` | **0** | **0** | — |
| 1 | `9wv04` | **0** | **0** | — |
| 2 | `9v0w4` | **0** | **0** | — |
| 3 | `9vw40` | **0** | **0** | — |

**Any-swap both-rows:** **0** — list: —.

With `O`→`0`: both-any-swap **0**.

(`9v0w4` = swap `w`↔`0` included — still 0 under this supply rule.)

---

## T3 — Row-major contiguous windows at `s` and `s+25` on the 525-pair sequence

Linear: `s∈[0,495]` (`s+29≤524`). Torus: `s∈[0,524]` mod 525 (may wrap row ends and grid end).

### Exact `9vw04`

| Scope | Both | At least one | Passing `s` |
|---|---|---|---|
| Linear | **0** | **0** | — |
| Torus | **0** | **0** | — |
| Linear + `O`→`0` | **0** | **0** | — |
| Torus + `O`→`0` | **0** | **0** | — |

### T3 + one adjacent transposition

| Swap | Linear both/one | Torus both/one | Linear both `s` |
|---|---|---|---|
| `swap_0_v9w04` | 0 / 0 | 0 / 0 | — |
| `swap_1_9wv04` | 0 / 0 | 0 / 0 | — |
| `swap_2_9v0w4` | 0 / 0 | 0 / 0 | — |
| `swap_3_9vw40` | 0 / 0 | 0 / 0 | — |

---

## T4 — 1050-glyph reading (pair = two glyphs), gap 25

25 output glyphs = 12.5 pairs → second window starts on opposite letter/digit parity.

| Metric | Count |
|---|---|
| Both windows gap-25 | **0** |
| At least one of the pair | **0** |
| Any single 5-glyph window on flat 1050 | **0** |
| Single window with `O` as letter `o` | **0** |

**Impossible:** token shape `DLLDD` cannot sit on alternating L/D glyphs; gap 25 also flips parity. Passing positions: none.

---

## Null baseline

### A. Task-specified — uniform random 5-symbol token from digit∪letter alphabet (1000 shuffles, seed=42)

Alphabet size **36**. Observed T1 both=0, one=0.

| | mean | max | frac>0 | frac≥observed |
|---|---|---|---|---|
| Both rows | 0.0 | 0 | 0.0 | 1.0 |
| At least one | 0.0 | 0 | 0.0 | 1.0 |

Degenerate control: type-random tokens almost never match Cayley letter runs (max one = 0).

### B. Same-shape control — random `DLLDD` (1000 shuffles, seed=42)

| | mean | max | frac>0 |
|---|---|---|---|
| Both rows | 0.0 | 0 | 0.0 |
| At least one | 0.001 | 1 | 0.001 |

Both-rows rate ≈ 0 even for same-shape tokens; single-row passes are rare (~0.1% of draws). T1’s zero for `9vw04` is the expected geometric outcome, not a narrow miss.

Checker sanity: planted `3vw05` → at-least-one = 1; `2vw04` → at-least-one = 2 (near-miss tokens, not `9vw04`).

---

## Bottom line

1. Grid **cannot** host dual `9vw04` anchors as same-column adjacent-row pair-windows (T1=0), nor with one shared adjacent transposition (T2=0), nor at lag-25 row-major wrap (T3=0). **No passing `(r,c)` or `s`.**
2. Glyph-stream gap-25 reading is **structurally impossible** (T4).
3. Gap 25 = row width is arithmetically real; under face-value letter-or-digit supply it does **not** place the anchors. Next question for the AIs: what parameter-free cell→symbol map (beyond raw face value) would make the dual-anchor geometry hold.
