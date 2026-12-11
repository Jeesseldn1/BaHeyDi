# BaHeyDi / 9vw04 — Research Leads and Clue-to-Mechanism Map

**Status:** Working research note; hypotheses only, not a proposed solution. **UNTESTED** — logged for study; no candidates generated from this document.  
**Repository target:** `Jeesseldn1/BaHeyDi`  
**Prepared:** 2026-12-09

## Scope and evidence discipline

This note consolidates eight leads raised during the current investigation, six structural observations reported by Kryo in the supplied YouTube transcript, and a proposed framework for mapping author hints to possible mechanisms.

The goal is not to generate more brute-force candidates. It is to identify the missing rule(s), test whether separate hints describe different parts of one construction, and avoid promoting coincidences into clues.

### Evidence labels

- **A — Explicit author evidence:** the author directly stated or confirmed the point.
- **B — Reported observation:** visible or measurable feature reported from the puzzle image or a third-party analysis, but not yet independently rechecked here.
- **C — Hypothesis:** a possible interpretation requiring a discriminating test.
- **U — Uncertain transcription:** the supplied video transcript may contain speech-recognition errors or omitted visual information.

Do not treat every typo, unusual reply, or apparent inconsistency as an intentional hint. A clue can be intentionally useful even if the author's technical terminology is inaccurate; that does not mean every technical contradiction is itself a mechanism.

---

# Part I — Eight research leads

## Lead 1 — Digit-matrix correlations at linear lags 28 and 29

**Evidence status:** B/C — reported in the prior repository analysis; reproduce from the canonical transcription before relying on it.

The prior analysis reported:
- no equal digits within three consecutive horizontal positions;
- stronger digit correlation at linear lags 28 and 29;
- two-dimensional correlation peaks at offsets `(row + 1, column + 3)` and `(row + 1, column + 4)`;
- a positive bias in digit differences along a same-letter diagonal.

For a 25-pair-wide row representation:

\[
28 = 25 + 3,\qquad 29 = 25 + 4.
\]

This means those linear lags correspond to moving one row down and three or four columns across, assuming row-major serialization of 25 cells per row.

**Question:** are the correlations a by-product of the way the image was laid out, or do they encode transitions between cells?

**Discriminating tests:**
1. Recompute correlations from the canonical, audited matrix, not a hand-copied or image-derived variant.
2. Compare raw equality, modular difference, absolute difference, and conditional distributions at offsets `(1,3)` and `(1,4)`.
3. Repeat against shuffled rows, shuffled columns, and within-row permutations as null models.
4. Compare digit transitions with letter-position transitions in the custom alphabet, keeping the exact alphabet ordering explicit.
5. Check whether the result survives removal of repeated symbols and edge cells.

**Do not conclude:** a correlation peak alone does not prove a cipher, a BSGS construction, or a key derivation.

## Lead 2 — Rainbow as an ordered sequence, not merely a colour filter

**Evidence status:** A/B/C — rainbow references were reported as repeatedly emphasized by the author; the ordered-sequence interpretation is a hypothesis.

Kryo initially considered rainbow tables because the author said he disliked rainbows, then set that aside. Later author statements reportedly reaffirmed the rainbow hint and emphasized the usefulness of repeated rainbow references.

The usual colour-extraction interpretation has already received substantial attention. A distinct avenue is to interpret a rainbow as an ordered, finite sequence.

Possible mechanisms include:
- a seven-state ordering or permutation;
- a mapping from colour rank to cell, symbol, or operation;
- an ordering key for reading otherwise unordered extracted values;
- a cyclic sequence with a defined start point and direction.

**Discriminating tests:**
1. Write down the exact colour order being assumed; do not silently switch between cultural conventions or language-specific colour names.
2. Test whether the puzzle itself establishes a start colour, direction, or missing colour.
3. Check whether colour rank maps consistently to row/column, alphabet rank, or digit operation.
4. Require the same mapping to explain more than one independent author reference.
5. Compare the proposed order with the actual image's colour data without averaging away pixel-level or positional information.

**Do not conclude:** “rainbow” automatically means RGB, HSV, a rainbow table, or seven colours.

## Lead 3 — Repeated rainbow references as an operation or iteration count

**Evidence status:** B/C — repeated references are reported; operational meaning is speculative.

The author's reported emphasis on the *utility* of repeated rainbow hints may mean that repetition matters in itself, rather than merely reinforcing the colour clue.

Possible interpretations:
- apply a transformation repeatedly;
- repeat a selection or indexing operation;
- traverse a cycle a specified number of times;
- use multiple rainbow references as separate stages or parameters.

**Discriminating tests:**
1. Inventory each distinct rainbow reference with date, exact wording, medium, and context.
2. Distinguish literal repetition of the same hint from references that add new information.
3. Test only operations whose parameters are independently fixed by the puzzle; avoid choosing iteration counts after seeing a promising output.
4. Ask whether one repeated operation explains the number and spacing of references.
5. Compare the output against a predefined validation condition, not visual resemblance.

**Do not conclude:** repetition means “repeat seven times” unless the author or artifact supplies that number.

## Lead 4 — Numerical relationships in the original announcement

**Evidence status:** B/C — the announcement reportedly includes `0.02 BTC` and `$2,000`; interpretation is open.

A simple relationship is:

\[
\frac{2000}{0.02}=100000.
\]

This produces a scale factor of 100,000. Other possible roles include:
- decimal scaling;
- fixed-point representation;
- coordinate or index values;
- a conversion between displayed and underlying units;
- an instruction about precision or rounding.

The announcement's exact original formatting matters: decimal places, currency symbols, punctuation, spacing, and whether values were edited later.

**Discriminating tests:**
1. Preserve the original announcement text and image; record exact punctuation and formatting.
2. Compare the displayed amount with the on-chain amount and timestamped exchange-rate context only if the author points to that relationship.
3. Test the ratio as a proposed scale factor against a specific grid or key representation.
4. Check whether decimal shifts or fixed-point encodings yield a rule that also explains another clue.
5. Avoid using current exchange rates to reinterpret a historical announcement unless the author specified a date or rate.

**Do not conclude:** the ratio is meaningful merely because it is a neat integer.

## Lead 5 — “Brian” as a proper-name identifier or numeric vector

**Evidence status:** B/C — the spelling was reportedly confirmed as intentional; the numeric interpretation is speculative.

The word can be represented by alphabet positions:

\[
BRIAN = (2,18,9,1,14)
\]

Potential roles:
- a proper-name identifier rather than a typo for “brain”;
- a five-element sequence of indices or offsets;
- a seed or label for a specific known construction;
- a reference to a person, author, researcher, or external method.

**Discriminating tests:**
1. Keep the proper-name and “brain” readings separate; do not merge them.
2. Verify which alphabet convention is used (A=0 or A=1).
3. Test the five values only against independently motivated structures, such as five-character groups or a documented five-stage operation.
4. Check whether the five-letter length relates to the repeated five-character token `9vw04` without assuming that it does.
5. Search the author's own context for a direct referent before treating the letters as numbers.

**Do not conclude:** alphabet positions are evidence by themselves; almost any word can be converted into numbers.

## Lead 6 — Geometry of the 36-character mask

**Evidence status:** B/C — mask is present in the research record; its geometric interpretation is speculative.

The mask is:

```text
******9vw04********************9vw04
```

Its structure is:

\[
6 + 5 + 20 + 5 = 36.
\]

The two occurrences of `9vw04` begin 25 positions apart (zero-based start positions 6 and 31).

That 25-position separation is notable because the audited grid representation has 25 letter-digit pairs per row. This may be coincidence, or it may connect the mask to row width.

**Discriminating tests:**
1. Confirm the mask's exact source, date, and whether the asterisks are literal positions or redaction placeholders.
2. Check whether the two tokens are exactly 25 positions apart in every published version.
3. Test whether the mask is a position map over a 36-symbol object, not necessarily a WIF string.
4. Compare the 25-position separation with row width, but also test against null masks and other plausible dimensions.
5. Establish whether the 36 positions refer to a key, an intermediate sequence, or a display format before assigning meaning.

**Do not conclude:** the 36-character mask is a WIF template simply because WIF was discussed.

## Lead 7 — Daniel Shanks, cyclic alphabets, and displacement sequences

**Evidence status:** A/B/C — Shanks was reportedly named by the author; the specific cyclic-alphabet mechanism is a hypothesis.

The research notes contain a custom letter ordering:

```text
TUVWYZROBMJKHLXQNPACDEFGIS
```

This exact sequence must be verified against the canonical grid transcription before use.

Potential combined interpretation:
- letters are positions in a custom cyclic alphabet;
- digits encode step sizes or displacements;
- a sequence of displacements defines movement in a finite cyclic group;
- Shanks' baby-step giant-step (BSGS) clue describes how to solve a discrete-logarithm-like relation, rather than simply asking for a Caesar shift.

For alphabet size \(n\), letter positions can be represented modulo \(n\). A transition from position \(a\) to \(b\) has displacement:

\[
\Delta = (b-a)\bmod n.
\]

**Discriminating tests:**
1. Verify the alphabet's exact length, uniqueness, and ordering.
2. Compare digit values with modular letter displacements for horizontal, vertical, and diagonal neighbours.
3. Check whether the same rule predicts transitions in held-out rows or columns.
4. Identify the actual group operation and base element before invoking BSGS.
5. Distinguish “using BSGS as a search algorithm” from “the puzzle itself encodes a BSGS walk.”
6. Record and compare the previously tested BSGS variants to avoid duplicating them.

**Do not conclude:** a cyclic alphabet automatically implies a discrete logarithm problem.

## Lead 8 — The explicit zero / Base58 WIF tension

**Evidence status:** A/C — author confirmation is reported; the technical interpretation needs careful qualification.

The research record says the author confirmed that `0` is genuinely the digit zero and appears unchanged in the item described as WIF.

Standard Bitcoin WIF uses Base58Check. The Base58 alphabet excludes `0`, `O`, `I`, and `l`. Therefore, a literal zero cannot be a character in a standard Base58-encoded WIF string.

This tension may indicate:
- the author is using “WIF” loosely or inaccurately;
- the displayed object is an intermediate or nonstandard representation;
- the zero belongs to a neighbouring field or example rather than the final WIF;
- the author is deliberately drawing attention to representation versus underlying value.

**Discriminating tests:**
1. Recover the exact original question and author reply, including what “it” refers to.
2. Determine whether the author says zero is in the WIF string itself, the private key, or an example/mask.
3. Compare the exact character sequence against Base58's alphabet.
4. Keep raw private-key bytes, hexadecimal text, WIF payload, Base58Check text, and any mask as separate data types.
5. Do not replace `0` with `o` unless the author explicitly corrects the statement.

**Do not conclude:** a contradiction proves a hidden encoding. First establish the exact referent of the author's statement.

---

# Part II — Six structural observations from Kryo's video

**Source:** User-supplied transcript of the YouTube video `https://youtu.be/ZVqCO1ZCHus`. Timestamps below refer to that transcript. Kryo's observations are third-party analysis, not author-confirmed hints.

## Kryo observation 1 — A reported 42-column by 21-row image

**Timestamp:** approximately 03:57–04:06.  
**Evidence status:** B/U.

Kryo reports 42 columns and 21 rows. The product is:

\[
42\times21=882.
\]

The repository's audited representation is described elsewhere as 21 rows of 25 letter-digit pairs (50 alternating character positions per row, 525 pairs / 1,050 symbols). These may be different representations, different counting conventions, or a transcription/measurement discrepancy.

**Follow-up:**
- Recount the original image's visual columns and rows.
- Define precisely what counts as a “column”: glyph, letter-digit pair, colour tile, or character cell.
- Map the 42-column view to the 25-pair representation, if possible.
- Do not assume 42 and 25 describe the same unit.

## Kryo observation 2 — A reported total of “53 digits”

**Timestamp:** approximately 04:00–04:13.  
**Evidence status:** U — likely transcription uncertainty.

The supplied Portuguese transcript says “53 dígitos” (“53 digits”), but the spoken number may have been mistranscribed by automatic speech recognition. The nearby statement says that taking one digit from each row still does not provide 64 hexadecimal digits.

**Follow-up:**
- Verify the audio or video frame at this timestamp.
- Record the exact number Kryo says and what he is counting.
- Keep the figure out of mathematical deductions until verified.
- Distinguish the number of digit glyphs in the image from the number of extracted hexadecimal characters.

## Kryo observation 3 — Repeated digit-run lengths and a missing digit per line

**Timestamp:** approximately 03:02–03:21.  
**Evidence status:** B/U.

Kryo says he isolated the digits and noticed runs or groups of lengths 6, 6, and 9, and that “in each line ... one digit is always missing” (the exact visual referent is unclear from the transcript).

Possible structural questions:
- Are these run lengths, counts of repeated digits, or lengths of contiguous groups?
- Is “one digit missing” a literal absent value from a set, or simply a visual gap?
- Does the property hold in every row, or only in a subset?

**Follow-up:**
1. Recover the screenshot/frame showing his notes.
2. Recompute run lengths from the canonical digit matrix.
3. Define “missing” formally (missing from 0–9, absent from a row, or blank cell).
4. Compare row-wise and column-wise counts.
5. Test whether the pattern is preserved under the proposed image alignment.

## Kryo observation 4 — Several repeated words in the image

**Timestamp:** approximately 03:21–03:35.  
**Evidence status:** B/U.

Kryo says he found multiple repeated words and wrote them down, but the transcript does not transcribe the actual words.

**Follow-up:**
- Recover the frame showing the handwritten/listed words.
- Transcribe each occurrence with row/column coordinates.
- Distinguish exact repeated strings from repeated fragments or visually similar strings.
- Check whether repetitions occur at fixed displacement, same column, same colour, or same digit pattern.
- Compare repetition positions with the custom alphabet and mask geometry.

**Important:** without the actual words and coordinates, no word-level inference should be made.

## Kryo observation 5 — Full alphabet coverage and purple/violet correspondence

**Timestamp:** approximately 03:35–03:49.  
**Evidence status:** B.

Kryo reports that every alphabet letter appears in the image and that all purple characters are also violet (the precise colour-category wording may depend on translation and visual classification).

Possible interpretations:
- alphabet coverage is a construction constraint rather than a direct extraction;
- colour class and character identity may be correlated;
- “purple” and “violet” may refer to different naming systems or a deliberately ambiguous boundary.

**Follow-up:**
1. Verify whether “all letters” means A–Z, the custom alphabet, or all letters present in the source.
2. Count unique letters and occurrences, not just presence/absence.
3. Establish a reproducible colour-classification rule from pixel values.
4. Check whether the purple/violet observation is tautological under the chosen colour labels.
5. Test colour-letter association against a shuffled baseline.

## Kryo observation 6 — Staggered alignment and incomplete columns

**Timestamp:** approximately 04:13–04:58.  
**Evidence status:** B.

Kryo notices that sequences descend in a staggered arrangement (examples in the transcript include `M6`, `M8`, etc.). When he aligns matching letters into columns, gaps appear: he points to missing `R` entries, a row without `G`, and later a point where `M` disappears.

This is potentially useful because the gaps may be structural rather than transcription errors.

**Follow-up:**
1. Preserve the original row/column coordinates before alignment.
2. Produce both the raw layout and Kryo's aligned-by-letter layout.
3. Mark every absent cell explicitly; do not fill gaps by visual expectation.
4. Compare gap locations with the digit-run observations and repeated words.
5. Test whether the stagger is generated by a fixed offset, a cycle, or a symbol-dependent displacement.
6. Use a null model to determine whether the number of gaps is unusual.

---

# Part III — Clue-to-mechanism map proposal

## Purpose

The map should answer a specific question:

> If an author hint is intentional, what *role* could it play in the construction, what observable consequence should follow, and what result would falsify that interpretation?

A hint should not be assigned a mechanism merely because the mechanism can be made to produce a plausible-looking string.

## 1. Build a source ledger before interpreting hints

Create one row per source item. Preserve the original wording and context.

Recommended fields:

| Field | Meaning |
|---|---|
| `clue_id` | Stable identifier, e.g. `A-RAINBOW-01` |
| `source_type` | Author post, author reply, image, video, repository, on-chain record |
| `source_url` | Exact source URL |
| `timestamp` | Post date or video timestamp |
| `verbatim_text` | Exact original-language wording |
| `translation` | Translation, clearly separated from original |
| `context` | Question being answered, surrounding discussion, attached media |
| `author_confirmation` | Exact confirmation or correction, if any |
| `evidence_grade` | A, B, C, or U |
| `confidence_note` | Why the grade was assigned |
| `tested_status` | Untested, partially tested, tested, inconclusive |
| `test_reference` | Link/path to experiment and result |

Do not merge separate author statements just because they share a keyword. Two rainbow references, for example, should remain separate records until their relationship is demonstrated.

## 2. Classify the possible mechanism role

Each clue may point to one or more functional roles. These are categories to investigate, not assumptions that every role is present.

| Mechanism role | What it controls | Example question |
|---|---|---|
| **Representation** | How data is written or encoded | Is the displayed string hex, Base58, an intermediate form, or a mask? |
| **Alphabet / symbol mapping** | Meaning assigned to letters, digits, colours | Is there a custom alphabet or colour-to-symbol mapping? |
| **Ordering** | Sequence in which items are read | Does a rainbow specify a fixed order or permutation? |
| **Selection** | Which cells/characters are retained | Does “every Nth character” specify a stride or sampling rule? |
| **Transformation** | Operation applied to selected data | Is a digit a shift, modular displacement, or reduction value? |
| **Iteration** | How many times an operation is applied | Do repeated hints specify repeated stages or a cycle? |
| **Geometry / coordinates** | How the image is partitioned or traversed | Are 21 rows, 25 pairs, or a staggered alignment significant? |
| **Search method** | How an unknown parameter is recovered | Does Shanks refer to BSGS over a defined group? |
| **Validation** | How a candidate is checked | Is there a checksum, address, known prefix, or other independent criterion? |
| **Decoy / negative constraint** | What should not be assumed | Does a correction rule out a common but invalid interpretation? |

A clue may have a primary role and a secondary role. Record both, but distinguish direct evidence from interpretation.

## 3. Create explicit clue-to-mechanism edges

Use a many-to-many graph rather than a single “hint = answer” list.

Example (illustrative, not asserted as the solution):

```text
Author: “rainbow”
    ├── possible role: ORDERING
    │      └── test: colour-rank permutation
    ├── possible role: ITERATION
    │      └── test: repeated transformation stages
    └── possible role: REPRESENTATION
           └── test: rainbow-table interpretation

Author: “Daniel Shanks”
    └── possible role: SEARCH METHOD
           └── test: identify group, base, target, then assess BSGS

Image digit correlations
    └── possible role: TRANSFORMATION
           └── test: modular displacement between cells

Mask `******9vw04********************9vw04`
    └── possible role: GEOMETRY / SELECTION
           └── test: 25-position separation against 25-pair row width
```

Every edge should have:
- the clue supporting it;
- the proposed role;
- the exact predicted observable;
- a test procedure;
- a falsification condition;
- a link to prior tests so the team does not repeat work.

## 4. Require a prediction before running an experiment

For each hypothesis, write a prediction in advance.

Weak hypothesis:
> Maybe rainbow means a seven-colour shift.

Stronger hypothesis:
> If rainbow specifies an ordered seven-state selector, then the author-provided colour order should map the same seven ranks to the same seven symbol classes in at least two independent regions of the image. The mapping should be fixed before examining the extracted candidate.

A good prediction has:
1. a fixed input;
2. a fixed operation;
3. a fixed parameter source;
4. a result that can fail;
5. an independent validation criterion.

## 5. Use a hypothesis scorecard

Suggested fields:

| Criterion | Scoring question |
|---|---|
| Provenance | Does the idea originate from an actual author hint or reproducible image feature? |
| Specificity | Does it explain a detail that would otherwise be arbitrary? |
| Coverage | Does it explain multiple independent clues? |
| Novelty | Has this exact mechanism already been tested? |
| Predictive power | Does it predict unseen cells, rows, or another author statement? |
| Robustness | Does it survive reasonable transcription and parameter variations? |
| Falsifiability | Is there a clear result that would reject it? |
| Complexity | How many arbitrary choices or free parameters are required? |

Do not use a single weighted score as proof. Use the scorecard to prioritize experiments and expose hypotheses that rely on too many adjustable choices.

## 6. Record negative results precisely

A failed experiment should say exactly what was tested.

Avoid:
> Rainbow failed.

Prefer:
> Tested average RGB per cell, removed duplicate colours, converted selected colours to hex, and tried the specified extraction variants. This does not test pixel-level ordering, alternate colour classification, or rainbow as an iteration instruction.

For each experiment, record:
- input dataset and checksum/version;
- code commit or script path;
- exact parameters;
- transformations and ordering;
- output summary;
- candidate validation method;
- reason for rejection;
- adjacent variants not tested.

This prevents a narrow implementation from being mistaken for a complete rejection of an entire clue family.

## 7. Separate source confidence from mechanism confidence

A source can be reliable while its interpretation is weak.

Example:
- “The author said the rainbow hint matters” may be high-confidence source evidence.
- “Therefore the seven colours are a seven-step Caesar key” remains a low-confidence mechanism hypothesis.

Keep these confidence values in separate columns.

## 8. Recommended first map entries

| Clue / observation | Candidate role(s) | First discriminating question |
|---|---|---|
| Rainbow references | Ordering, iteration, representation | What does repetition add that a single rainbow reference does not? |
| Daniel Shanks | Search method | What group, base, target, and exponent would BSGS operate on? |
| Every Nth character | Selection | What fixes the stride and starting offset independently? |
| `9vw04` repeated | Representation, coordinate, selection | Is it a literal token, a mask anchor, or an instruction? |
| Zero in claimed WIF | Representation / negative constraint | What exact object did the author say contains zero? |
| 36-character mask | Geometry / selection | Why are the anchors 25 positions apart? |
| Digit correlations | Transformation | Do modular differences predict held-out transitions? |
| Custom alphabet | Symbol mapping / ordering | Is the ordering independently specified and used consistently? |
| Brian | Identifier / numeric mapping | Is there a source-grounded referent beyond alphabet-position numerology? |
| Announcement amounts | Representation / scaling | Does the ratio explain another independently observed property? |
| Kryo's staggered alignment | Geometry / ordering | Is the stagger generated by a fixed, reproducible rule? |
| Purple/violet correspondence | Symbol mapping | Is the colour distinction objectively measurable and non-tautological? |

## 9. Suggested implementation layout

A lightweight documentation structure could be:

```text
research/
  clue-ledger.md
  clue-mechanism-map.md
  hypotheses/
    H01-digit-lag-correlations.md
    H02-rainbow-ordering.md
    H03-rainbow-iteration.md
    H04-announcement-numerics.md
    H05-brian-identifier.md
    H06-mask-geometry.md
    H07-shanks-cyclic-displacements.md
    H08-wif-zero-representation.md
    K01-kryo-grid-dimensions.md
    K02-kryo-digit-count.md
    K03-kryo-digit-runs.md
    K04-kryo-repeated-words.md
    K05-kryo-alphabet-colours.md
    K06-kryo-staggered-alignment.md
  experiments/
    index.md
```

Each hypothesis file should use the same template:

```markdown
# Hypothesis title

- ID:
- Source evidence:
- Evidence grade:
- Prior tests:
- Status:

## Observation

## Proposed mechanism

## Prediction

## Test procedure

## Falsification condition

## Results

## Open questions
```

## 10. Immediate next actions

1. Verify the exact author posts/replies and preserve original wording.
2. Reproduce the 21 × 25-pair canonical grid and digit-correlation findings.
3. Obtain the missing Kryo video frames for the handwritten repeated-word list and alignment examples.
4. Resolve the 42-column versus 25-pair representation discrepancy.
5. Verify the “53 digits” audio transcription.
6. Create the clue ledger and connect each hint to one or more explicit mechanism roles.
7. Mark all already-tested mechanisms with exact experiment references.
8. Prioritize hypotheses that explain multiple independent clues with few arbitrary parameters.

---

## Important limitations and corrections

- The six Kryo items above are observations reported in the supplied transcript. Some are ambiguous because the transcript omits on-screen text or may contain automatic-transcription errors.
- The 42 × 21 count and the repository's 21 × 25-pair representation are not reconciled in this note.
- The “53 digits” figure is explicitly marked uncertain and must not be used as a premise until the video audio/frame is checked.
- The custom alphabet and correlation statistics are inherited from prior research discussion and should be reproduced from the canonical data before they are treated as facts.
- No candidate private key, WIF, or solution is claimed here.
- All interpretations are research leads, not conclusions.
