# BaHeyDi — Research findings and clue map

> **STATUS: UNTESTED HYPOTHESES ONLY.** Nothing in this file is a solution or a
> verified result. These are open leads logged for study. No candidate has been
> generated or run from these notes. Dated 2026-12-09, logged to the repo 2026-12-11.

---

## Geometric lag relation (lags 28 / 29)

See `research/geometric_lag_relation.svg` for the schematic.

In a row-major read of the 25-pair-wide matrix, with flat index `i = 25·r + c`:

- `i + 28 = 25·(r+1) + (c+3)`  → a step to `(r+1, c+3)`
- `i + 29 = 25·(r+1) + (c+4)`  → a step to `(r+1, c+4)`

**Boundary warning:** if `c+3` or `c+4 ≥ 25`, the destination crosses into a
later row. Those cells must be excluded or modelled explicitly.

### Supporting autocorrelation finding (from NOTES.md, digit-stream analysis)
- Repeated 5-grams in the row-major digit stream: **34** vs a random-uniform baseline ≈ **1.2**.
- lag 1, 2, 3 = 0.000 — a hard rule: no digit equals another within 3 columns of the same row.
- lag 28 ≈ 0.21 and lag 29 ≈ 0.21 (≈2× the 0.10 chance level, ~8σ); elevated band at lags ≈ 9,10,19,20,28,29,38,39,48,49.
- 2D autocorrelation peaks at shifts (dr=1, dc=+3) = 0.214 and (dr=1, dc=+4) = 0.210; (dr=0, dc=1/2/3) = 0.000.
- Interpretation: the digits obey a deliberate local spacing rule plus a weak lag-~29 correlation, but show no clean period/tiling and reduce to no ~52- or ~32-cell exception set. Structure is real but not yet an actionable selector.

---

## 8 leads

> **PENDING — exact text to be supplied by the user.** The full verbatim list of
> the 8 leads from the 2026-12-09 research note is not held in the repo or chat
> history, so it is intentionally left blank here rather than reconstructed from
> memory. Paste the exact text to fill this section. Until then, treat as UNTESTED/open.

1. _(pending)_
2. _(pending)_
3. _(pending)_
4. _(pending)_
5. _(pending)_
6. _(pending)_
7. _(pending)_
8. _(pending)_

---

## Kryo observations (6)

> **PENDING — exact text to be supplied by the user.** These refer to observations
> from the KryoTutorias Portuguese walkthrough (Jan 2025) already noted in NOTES.md.
> The exact six-point list is not held verbatim; left blank rather than invented.

1. _(pending)_
2. _(pending)_
3. _(pending)_
4. _(pending)_
5. _(pending)_
6. _(pending)_

---

## Clue-to-mechanism map

> **PENDING — exact text to be supplied by the user.** Left blank rather than
> reconstructed. UNTESTED.

| Clue | Proposed mechanism | Status |
|------|--------------------|--------|
| _(pending)_ | _(pending)_ | untested |
