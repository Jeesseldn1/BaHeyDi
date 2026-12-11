# Gem Finder 9vw04 — full reply-section scan + solver-theory synthesis (2026-12-11)

Scope: every non-author reply in the puzzle conversation `1870319691295764655`, Dec 21 2024 → Dec 9 2026, read via X MCP `search_posts_all` (public reads only). Goal: catalogue **other solvers' theories** and **the author's intentional mistakes**, then combine them into a ranked, testable hypothesis set under puzzle-skeptic rules. **No EC sweeps run this pass** (all new leads are interpretive or fall into already-rejected families; usage gated per standing rule). SOLUTION.txt untouched.

## Method / coverage

| Measure | Value |
|---|---|
| Pagination passes | 14 (relevancy ×2, recency unbounded ×5, date-bounded 2024-12→2025-04 ×5, 2025-04→2026-11 ×2) |
| Unique non-author reply posts parsed | **249** |
| Unique solver handles | **52** |
| Window covered | 2024-12-21 (launch) → 2026-12-09 (latest reply) |
| Raw JSON dumps | `research/reply_scan_2026-12-11/*.json` (+ `parse.py`, `all_parsed.txt`) |
| X reads used | ~15 (941→~920 today remaining) |

Most prolific solvers: nossAAposta (97 posts), Ramorin (40), solver1998 (27), Iwant1BTC (21), ByteBoss_ (12), WiyahMar13946 (8), kaban4s (6, structured Q-set). Coverage is saturated: after ~Nov 2026 and in early 2025 the content is highly repetitive (hint-begging + the same handful of theories).

---

## 1. Intentional-mistakes ledger (AUTHOR posts only)

The author stated the misspellings are deliberate ("spelling wrong on purpose", Jan 13 2025) and "every word is a clue" / "everything in the post" (Jan 1, Jan 9 2025). Author anomalies:

| # | Anomaly | Verbatim + post id | Type | Solver readings citing it | Already-tested mechanism |
|---|---|---|---|---|
| M1 | "hit" for "hint" (×2) | "I don't like rainbows is a **hit** … another **hit** was…" — 1878634169410203733 (Jan 13 2025) | deletion of **n** | solver1998 (2126634828091240788: "3 missing n → 3 jumps"); nossAAposta (2128151374563033433); Ramorin (1879319847479427179); Bprofesor0ocp (2106849017363619986) | HYP-019 NO-GO (3-jumps); "Every Nth" skip = NOTES item 29 MISS |
| M2 | "a imagine" for "an image/an imagine" | "another hit was **a imagine** of Daniel shanks" — 1878634169410203733 | deletion of **n** (an→a) and/or **imagine vs image** (extra "in") | nossAAposta lists "a[n] imag[in]e / imag[]e"; Ramorin "imagine" | counted, no mechanism beyond M1 |
| M3 | "shanks" lowercase, proper noun | "Daniel **shanks** the creator of baby step giant step" — 1878634169410203733 | **case** error on a proper noun | nossAAposta "[s]hanks > Shanks"; Ramorin "S(s)hanks" | BSGS family rejected (HYP-007); **case demo** not isolated as its own test |
| M4 | "Brian" for "brain" | "Nope just your **Brian** and everything in the post" — 1877378647050338548 (Jan 9 2025) | **transposition** (ai↔ia) | nossAAposta probes "[B]rian / Br[ia]n / [B]r[ia]n" (2100352…); Iwant1BTC "he is purposely misspelling"; HYP-005 proper-name reading | brainwallet phrase sweeps rejected (HYP-005); transposition-as-operation NOT isolated |
| M5 | Root-post grammar | "I **want to have** you all the chance to win…" / "proof of funds. 9vw04" — note_tweet of 1870319691295764655 | odd grammar ("have" for "give"); "want" vs "wanted" | mattofdoors (1877549787920162945, flagged then dismissed); solver1998 (2124779697070567784: "wanted or want, Bitcoin or bitcoin"); nossAAposta | not isolated as a test |
| M6 | "Your getting" for "You're getting" | "**Your** getting very very close" — 1875410147432132678 (Jan 4 2025) | grammar (your/you're) | none specific | logged only |
| M7 | 0 "appears as is" tension | "Yes it is a **0 (zero) not an o** and yes it **appears as is in the WIF**" — 2122436606015713739 (Nov 16 2026); later "technically not correct" | deliberate contradiction (Base58 has no 0) | huge: ByteBoss, solver1998, SoftBooth, MiningPredict, AbadomTio, nukucux, openvalley112, Leonardo | HYP-008 unresolved; 0→o / literal-0 rejected as policy |

**Cross-anomaly reading (new synthesis).** The distinct *types* line up with distinct operations the solve seems to need: **deletion/skip** (M1/M2 → "Every Nth"), **transposition/mirror** (M4 "Brian"←brain, matching Jan 4 "look in the mirror"), and **case change** (M3 "shanks"/"Shanks", the single unsolved sub-problem of upper/lower in the WIF). This is the basis of HYP-020 below. It is interpretive, not yet a single cheap test, because the case rule and the exact transposition remain unpinned — so promoting it to an EC sweep now would invent free parameters (NO-GO until pinned).

---

## 2. Solver theory clusters

Representative posts (url = `https://x.com/i/status/<id>`). "Author?" = did the author ever confirm/deny.

### C1 — Skip / jump / stride variants
- solver1998 2126634828091240788: "3 missing n → 3 types of jumps"; 2126347407776714923: "find the correct jump sequence to get 9vw04 twice".
- nossAAposta 2127472939872510014: enumerates "fixed jumps (x,x), paired (x,y repeated), alternating (x,y,z), Battleship-style".
- kaban4s 2113914502882246948: "every fixed skip over the 21x50 grid (all N, starts, wrap, reading orders, mirrored) as WIF/hex/decimal with case guesses — no match."
- **Author?** Only Mar 1 2026 "Every Nth… fixed interval skip cipher" (one fixed interval, singular). Never confirmed 3 strides. → **Already covered:** NOTES item 29 MISS; HYP-018 MISS; HYP-019 NO-GO. Community independently exhausted fixed skips (kaban4s). **Open only** if the author states the interval.

### C2 — 0-mapping / "appears as is" (the zero problem)
- Leonardo002025 2126728401318785241: "0 = decimal, which digit 1-9?"; nukucux 2122423781939720533: "is 0 a lowercase o?"; openvalley112 2130691050633298237; ByteBoss 2123974851635335172 (full Base58 alphabet, no 0).
- **Author?** CONFIRMED "0 is a zero, not an o, appears as is in the WIF" (Nov 16), then "technically not correct" / BINGO to the WIF-case tension (Nov 27), then "rainbow table my friend" to "final WIF vs intermediate" (Dec 8). → Author's own answer points **away from the final WIF**: the literal 0 likely lives in an **intermediate (pre-hash / rainbow-table) plaintext**, not the Base58 WIF. **Covered:** HYP-008 unresolved; HYP-016 zero-skip MISS. The *intermediate-plaintext* framing is the live reading (see C4).

### C3 — Case from colour / case from jump-count (the upper/lower problem)
- nukucux 2127479455966998822: "is UPPER/lower determined by colour in the grid?"; solver1998 2103404194921345390: "does the number of jumps determine case?"; ByteBoss 2125382072651206932: "do the colours carry info or are they styling?"; nossAAposta 2127977034450456945: "through the rainbow route I still can't figure out the upper/lowercase logic, but it definitely exists."
- **Author?** Never answered case logic directly. Rainbow "utility of the repeated hints" + "a little math" (Nov 24) is the closest. → **Partly open / needs artifact.** This is the single most-asked unanswered question across 2 years. Grid is all-caps; WIF needs mixed case. Colour data exists (`COLOUR_SOURCES.md`, `clues/grid_colours.json`) but a case rule can only be tested once the *letter selection* is fixed (HOLD, HYP-021 feeds this).

### C4 — Rainbow = filter vs rainbow = hash/table
- nossAAposta 2129374038657253800: "does # point to a hash (MD5/SHA-256/RIPEMD-160), is the rainbow a trampoline/bounce?"; 2127463733660135766: "researched rainbow tables, BSGS, Shanks, mini keys, ROYGBIV"; Leonardo 2125695185254261177: "does # mean hash what I read, or is # just a shape?"; sajowl 2127598285418643479: "mapped the colour spectrum + fixed-interval skip".
- **Author?** "I don't like rainbows is a hit" (Jan 13); rainbow GIF = "Yes, a new hint" (Nov 16); rainbow-**table** + `#` plate image (Nov 24); "**Rainbow table my friend**" answering the zero/mask-template question (Dec 8). → Strong author weight on rainbow **table** + `#`. **Covered:** HYP-002 (filter/order) rejected for several reductions; HYP-003 (iteration/hash chain) open/partly rejected; HYP-010 (reverse lookup) MISS. The **rainbow-table-as-hash-reversal** reading (extract plaintext → the `#`/hash maps it → WIF, with 0/9vw04 living in the *plaintext*) is the most author-aligned un-exhausted framing, but needs the plaintext pinned (HOLD).

### C5 — "Letters are scaffold, the numbers are the key"
- Ramorin, repeatedly: "I've got the numbers but I don't know what to do" (1876407929290592534), "the problem are the numbers" (1876306869784068396); decentral_eyes 1876102210804990383 + 3158201249710168: "repeating alphabet… the numbers appear random"; thedragon8383 1878601519597294025: "there's a pattern to the letters and their order; the problem is the numbers"; Iwant1BTC 1879567359733793078: "the letter sequence is easy, the number sequence is confusing"; nossAAposta 2100357515162660865: "numbers only make sense once we understand which elements matter."
- **Author?** "a little math would help" (Nov 24); "Every Nth character" (Mar 1). → **Independent multi-solver consensus** that the digit stream carries the information and the letters (fixed order TUVWYZROBMJKHLXQNP…) are structural. **Covered a lot:** digit streams, hex-from-digits, HYP-016 zero-skip, digit-as-coordinate (round C). Still **partially open** as HYP-021.

### C6 — Mask geometry / alignment
- MaykWazalsky 1885074990116078028: aligns "I*****9vw04****…I9vw04" (note leading **I** and I/Y at the second-token positions — a *case/position* reading of the mask); nossAAposta 2127025919022043376: "does bracketed first asterisk = first char of WIF?"; nossAAposta 2127948317636334031: moved to paper, "B 2 5 / W 0 / D 0 … K132157L / K1000101L" (K…L = compressed-WIF frame).
- **Author?** Mask `******9vw04…9vw04` (Jan 2 2025); five chars appear twice. Dec 8: mask "positional template or just an example?" answered only by "rainbow table." → **Covered:** HYP-006 structure verified, coordinate/overlay readings MISS (item 42). Mask-as-pre-hash-template is the open reading (feeds C4).

### C7 — Mirror / read-order / geometry
- SEAStudios_JYK 2129254656622973339: mirror-diagonal `(r_k,c_k)=(r_0+k,(c_0−k) mod W)`; Ramorin 1879317974458446013: Radiohead "In Rainbows / 15 Step" + "don't like things in perfect sequence."
- **Author?** "look in the mirror" (Jan 4). → **Covered:** mirror/rot180/anti-diagonal all tested (NOTES, round B). Radiohead reading = numerology NO-GO.

### C8 — Hidden rows / grid continues past line 21
- Ramorin 1879318624453947527: "image is cut at the bottom; I can expand the table to 26 lines following the letter pattern, but the numbers are still a problem"; Sayedevv 2102785458053017985 + 2102779336789250453: "the bar cuts the last line — does the grid continue past line 21?"; nossAAposta 2100363269835767994: "a hidden column and 5 hidden rows — do we need them?".
- **Author?** Not answered. → **Covered:** HYP-009 (42×21 / hidden rows) unresolved; hidden-row permutation tested (`pass_hiddenrow_perm`). Canonical grid stays 21×50. Open only with an author confirmation that hidden cells are needed.

### C9 — BSGS: literal vs metaphor
- Ramorin 1884296209218818451: "I know BSGS, but it seems like just the *idea* of BSGS, not the actual application"; 1881503409041535396: "using the bsgs I found **9V0W4** on line 8 (counting 0–20)"; MrPopTom 2130471494014886339: "address never spent, pubkey not exposed — how can BSGS apply?"; kaban4s 2113914971797025145: "BSGS: partial key with unknown chars, or just a metaphor?".
- **Author?** "Daniel shanks baby step giant step… very important" (Jan 13); "just your Brian, no software." → **Covered:** HYP-007 — ECDLP-on-pubkey rejected as approach; BSGS-flavoured walks rejected. Ramorin's "9V0W4 on line 8" is the **"very very close"** lead (author told Ramorin "very very close", Jan 4) — see §3.

### C10 — Brute-free / brain-only / "not face value"
- MihailVarich 2126741737142100222: "there is no brutforce, just use your Brian 🌈"; WiyahMar13946 2126652907592560967: "30+ billion WIFs checksum-tested, 9 valid, 0 match — does the WIF start with 4?"; sajowl 2127741569562210644: "tested linear/2D/mirror skips, rainbow sort, modular pair→Base58/hex, SHA-256 chains vs pubkey — wall."
- **Author?** "Nope just your Brian" (Jan 9); "not face value" (Nov 21). → **Covered / cross-validates our negatives.** WiyahMar's 30B brute + sajowl's family list match our own 0-checksum results: a **contiguous-substring WIF read is almost certainly wrong** — the WIF is produced by a transform (case + hash/table), not lifted raw. Strong meta-signal.

---

## 3. The "very very close" lead (Ramorin, Jan 2025)

Author replied **"Your getting very very close"** (1875410147432132678, Jan 4 2025) during Ramorin's active run. Ramorin's concrete claims in that window:
- Found an **8-char hex-like motif that repeats twice** (1874861562114249200) — already tested: `pass_ramorin_summary.json` = 5000 privs, **0 hits**.
- Found **"9V0W4" on "line 8" (rows counted 0–20)** via "bsgs" (1881503409041535396); Iwant1BTC noted it is `9vw04` **transposed** ("he gave 9vw04, you found 9v0w4", 1881890724494581808).
- Also floated candidate fragments "RUqn" (1880242010407465127) and "john" (1880341112382189909) — no author confirmation.

Caveat (skeptic): the token **cannot be a contiguous grid substring** — the grid alternates letter/digit, so `9vw04` never appears row- or column-major (verified: 0 occurrences in flat/col-major/reverse). Ramorin read *across* the pair structure to get `9V0W4`, i.e. he reordered. The author's "very close" + the "Brian←brain" transposition + Ramorin's *transposed* token are mutually consistent and feed HYP-020.

---

## 4. Ranked new hypotheses (HYP-020+)

Ordered by value. None promoted to an EC sweep this pass (each is either interpretive or an already-rejected family; standing rule gates weak grinds).

### HYP-020 — Intentional misspellings are an OPERATION LEGEND (skip + transpose + recase) — **HOLD (highest value)**
- **Rule:** the deliberate errors each demonstrate one operation to apply to the extracted stream: M1/M2 (hint→hit, an→a) = **delete/skip** ("Every Nth"); M4 (brain→Brian) = **adjacent transposition** ("look in the mirror"); M3 (shanks→Shanks) = **case change** (the unsolved upper/lower rule).
- **Evidence:** author "spelling wrong on purpose" + "every word a clue" + "look in the mirror" + "baby step giant step"; independent solver readings (solver1998, nossAAposta, Ramorin, Bprofesor0ocp) all parse the same anomalies.
- **Why HOLD not GO:** the case rule and the exact transposition pair are free parameters; running a sweep over them now = numerology. Needs the base letter+digit selection pinned first (depends on C5/HYP-021), then the three operations become a *small, enumerable* test.
- **Falsification when run:** 0 checksum-valid WIF across the enumerated (skip × transpose × case) operations on the pinned stream.

### HYP-021 — Key lives in the DIGIT stream; letters are the fixed scaffold — **HOLD / partially-covered**
- **Rule:** select/transform the **digit** sequence (per "Every Nth") to produce the WIF payload; the letters (fixed order TUVWYZROBMJKHLXQNP…) only index or mark structure.
- **Evidence:** 5+ independent solvers (Ramorin, decentral_eyes, thedragon8383, Iwant1BTC, nossAAposta) converge that "the numbers are the real problem"; author "a little math" + "Every Nth."
- **Status:** large overlap with digit-stream / hex-window / HYP-016 (all MISS) and digit-as-coordinate (round C MISS). **Open remainder:** digits as *selectors into the letter lattice combined with a case rule* — only testable jointly with HYP-020. Not a standalone GO.
- **Falsification:** covered digit-only constructions already 0-hit; the joint digit-select + case test is the remaining unrun piece.

### HYP-022 — Transposed anchor `9v0w4` aligns the mask — **HOLD**
- **Rule:** the anchor is the token *after* the Brian-style transposition (`9vw04`→`9v0w4`); its two grid occurrences (read across pairs) fix the 36-char mask alignment, and the between-anchor chars fill the WIF frame.
- **Evidence:** Ramorin ("9V0W4 on line 8", author-told "very close") + M4 transposition + mask twice-token.
- **Why HOLD:** (a) locating the transposed token needs the agreed pair-reading of the grid (not a plain substring — confirmed 0 contiguous occurrences); (b) even located, it only helps if the read is contiguous, and C10's 30B-brute negatives say a raw contiguous read is almost certainly wrong. Low expected value until paired with HYP-020's recase/hash step.

### HYP-023 — Rainbow table = hash-reversal; 0/9vw04 live in the PRE-IMAGE plaintext, not the final WIF — **HOLD / NO-GO for blind sweep**
- **Rule:** extract a plaintext (where the literal `0` and `9vw04×2` sit), then the `#`/rainbow-table maps it (hash) to the private key / WIF. Reconciles "0 appears as is" with "Base58 has no 0" and the Dec 8 "rainbow table my friend" answer to the final-vs-intermediate question.
- **Evidence:** author rainbow-**table** + `#` plate (Nov 24) + "rainbow table my friend" (Dec 8); solvers nossAAposta/Leonardo explicitly ask "is # a hash?".
- **Why NO-GO to sweep now:** the pre-image has ~26 unknown masked positions; hashing an unknown-filled 36-char template is an unbounded search (free parameters). Becomes testable **only** if HYP-020/021 pin the plaintext. Keep as the governing interpretation, do not grind.

**Not promoted (NO-GO, logged):** 3-strides from "3 missing n" (HYP-019, already NO-GO); Radiohead "In Rainbows/15 Step" and Hitchhiker's "42" (Ramorin, numerology); hidden-rows-required (C8, needs author confirmation); ECDLP/BSGS on pubkey (C9, rejected); Atbash/Vigenère/base-conversion (kaban4s already exhausted, matches our negatives).

---

## 5. What is already covered (so the next session doesn't re-dig)

Every solver cluster above maps to existing work: C1→item 29 / HYP-018 / HYP-019; C2→HYP-008 / HYP-016; C3→COLOUR_SOURCES + case-mask passes (open); C4→HYP-002/003/010; C5→digit/hex passes + HYP-016; C6→HYP-006; C7→mirror/geom passes; C8→HYP-009 / hiddenrow_perm; C9→HYP-007 / ramorin pass; C10→cross-validates our 0-checksum negatives. The community's own negative ledger (kaban4s 6-tweet set, sajowl, WiyahMar 30B brute) independently reproduces our tested spaces — good confirmation, no new discriminating test.

## 6. Honest bottom line

The reply section adds **no new author-confirmed mechanism**. It does yield one worthwhile *synthesis* (HYP-020: the misspellings encode the *operations* skip/transpose/recase, with "shanks/Shanks" as the long-missing **case** hint) and reconfirms two framings (HYP-021 numbers-carry-the-key; HYP-023 rainbow-table-as-hash with 0 in the pre-image). All three are blocked on the same wall the whole hunt is blocked on: **the upper/lower-case rule and the exact extract are unknown**, and that gap is *insight / a new author artifact*, not compute. Per standing rule, no multi-million-EC sweep is justified without a discriminating case rule.
