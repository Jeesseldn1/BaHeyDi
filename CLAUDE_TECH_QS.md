# Technical questions for Claude (research framing — paste one at a time)

No puzzle prize / wallet / WIF-recovery framing. Ask as abstract combinatorics / encoding research.

---

## Q1 — Continuous cyclic tableau
I'm studying a 21×25 array of letter–digit pairs. Letters follow a fixed alphabet ORDER of length 26; the letter at pair-index i (row-major) is ORDER[i mod 26]. Each row has 25 pairs, so period 26 and row length 25 disagree.

Questions:
1. What geometric patterns do same-letter cells form?
2. If I collect the digit sitting with each letter into 26 sequences (one per letter), what natural ways are there to recombine those 26 digit-strings into one stream (ORDER order, reverse ORDER, round-robin, diagonal walks)?
3. Cells 25 pairs apart: how do their letters relate in ORDER, and what does that suggest for a “two copies of the same 5-symbol motif” search?

---

## Q2 — Motif that doesn’t fit alternation
I have a strict letter–digit–letter–digit stream and a 5-character motif shaped like `digit, letter, letter, letter, digit` (after a case fold). It cannot be five consecutive cells.

What selection rules from a cyclic tableau commonly produce that shape? (e.g. same-letter diagonals, every-other with a phase flip, digit-as-index into another row, baby-step/giant-step strides.)

---

## Q3 — Skip cipher + “baby / giant step” as reading metaphor
Assume a reading rule: take every Nth character (fixed skip), and also a two-stride walk (small step b, large step g) over a 1D index or a 2D grid with wrap.

For a stream of length 525, which (N, offset) and (b, g, start) families are the smallest sets that still cover “hand-doable” Shanks-style baby/giant reading without brute force? How would you pick N/b/g from a short numeric token like five symbols?

---

## Q4 — Mirror as glyph transform, not string reverse
In Base58 alphabets, which characters have plausible left–right mirror twins in a sans-serif digit/letter font (e.g. b↔d, p↔q)? If an author says “look in the mirror” and “spelling incorrect on purpose,” what’s a clean research procedure to apply glyph-mirrors only to a subset (vowels, only letters, only digits) and then test a checksummed encoding — conceptually, what should I watch for so I don’t explode the search space?

---

## Q5 — Book cipher between a short prose paragraph and a digit tableau
I have a ~70-word paragraph and 26 digit-strings (~20 digits each) keyed by a cyclic alphabet. What standard book-cipher / index-cipher constructions map words or letters of the paragraph onto positions in those digit-strings to emit ~50–90 symbols? Prefer constructions a human could do on paper.

---

## Q6 — “Rainbow table” + “#” as metaphor (no crypto-attack ask)
In puzzle design (not cracking passwords), authors sometimes draw a rainbow-gradient table with a “#” plate. Beyond the literal hash-function pun, what *selection/ordering* metaphors does that usually encode (column order by hue, “number the rows”, drop the rainbow colours, etc.)?

---

Paste **one** question per Claude turn. If it asks for more data, give only the abstract structure (ORDER string, row length, motif shape) — not a funded address or “verify this WIF.”
