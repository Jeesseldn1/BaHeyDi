# Gem Finder (9vw04) — working notes

## Prize status (checked 2026-12-07 Asia/Singapore)

- Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
- UTXOs still unspent: **1,928,356 + 92,404 = 2,020,760 sats** (~0.0202076 BTC)
- Funded since 2021; last spend from this key was 2024-11-28 (block 872,331) leaving the prize
- Compressed pubkey (from prior spends): `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
- hash160: `1d370807509edbc004b999aad16f0665bc071e3f`
- **Unsolved** as of this check (matches writteninbitcoin / agntn records)

## Source material (local)

| Path | What |
|------|------|
| `clues/puzzle.jpg` / `puzzle_orig.jpg` | Grid image 1155×1224 (same bytes as X upload `GfS12G-WUAE_Lt2.jpg`) |
| `clues/post_2024-12-21.txt` | Verbatim announcement text |
| `clues/sources/*.md` | All 20 archived author posts/hints (from agntn/puzzles) |
| `clues/shanks.jpg` | Daniel Shanks meme hint |
| `clues/rainbow.mp4` | Nov 2026 rainbow GIF hint |
| `clues/table.jpg` | Rainbow-gradient table with `#` plate |
| `clues/grid_chars.txt` | **21×50 transcribed grid** (0 unknowns) |
| `clues/grid_meta.json` | Letter order, colour map, reconstruction rule |
| `tools/check.py` | Verifier (WIF / hex / BIP39 → address); selftest OK |
| `tools/reconstruct_grid.py` | Geometry + digit OCR reconstruction |
| `tools/analyse.py` / `analyse2.py` | WIF-window / skip / hash sweeps |

## Grid structure (verified against zoom crops)

- **21 rows × 50 cols = 1050 characters**
- Letter cycle (26): `TUVWYZROBMJKHLXQNPACDEFGIS`
  - Row `r` starts at `ORDER[(-r) % 26]`, then 25 consecutive letters
  - Letter **O** is rendered as grey digit **`0`** (not glyph O); its paired digit is also grey
- Pair colour families (RGB-confirmed):
  - **O-pair:** grey `[107,107,107]` — 20 pairs → grey seq `0100020109060705030104030902020900030104`
  - **M, G pairs:** blue `[130,153,183]`
  - **N pairs:** lavender `[152,150,182]`
  - **All others:** white letter + pink digit (magenta-ish ~`[180,147,184]`)
- Digits alternate with letters; Base58-illegal glyphs present: `0`, `I` (and O-as-0)

Row 0 (verified): `T9U3V8W2Y0Z5R401B9M6J2K7H0L3X1Q5N8P7A4C9D3E6F2G8I7`

## Author hints (compressed)

1. Everything for the private key is in the post (+ image)
2. "I don't really like rainbows" (hit) — anti-rainbow / utility of 🌈 repeated
3. Token `9vw04` — five chars appear **twice** in the key; mask shown was 36 chars `******9vw04********************9vw04`
4. Target format: **WIF** (confirmed)
5. "look in the mirror" / every word is a clue / "Brian" (brain misspelling)
6. Daniel Shanks / **baby-step giant-step** "very important"
7. Spelling incorrect on purpose
8. Mar 2026: every Nth char / fixed-interval **skip cipher**
9. Nov 2026: `9vw04` zero is a real 0 and "appears as is in the WIF" — but Base58 has no `0`; author then: **"not taking things at face value"**; one person was "really close"
10. Nov 2026: rainbow table + `#` image; "utility of the repeated hints 🌈"; a little math helps

## Prior public work (do not redo blindly)

- **agntn/puzzles** `9vw04` record: best dossier — grid description, all hints, pubkey, assets
- **canalqb** GitHub: colour/"non-rainbow" → demo WIF generator; separate César+BSGS decoder (generic, not a solve)
- **bitcoinpuzzles.io** alliance (~55 members) working the puzzle
- Portuguese YouTube walkthrough (KryoTutorias, Jan 2025)
- No BitcoinTalk/Reddit thread found by WIB

## What we tested (no address match)

- WIF sliding windows on: flat grid, base58-filtered, per-colour extracts, row/col major, mirrors, rot180
- Skip ciphers N=2..26+ on flat and on `0→o` substituted flat (offsets 0..4)
- Substitutions `0→o`, `0→O`, drop-`0`, `V→v`/`W→w` for token-shaped base58
- Double-token search for `9vwo4` twice inside checksum-valid K/L/5 windows — **none**
- SHA256 / double-SHA / SHA512[:32] of flat, colour slices, ORDER, post text → no priv match
- Hex windows from digit streams → no match
- Naive BSGS-flavoured letter steps from (letter,digit) pairs → no WIF hit

## Strongest remaining hypotheses

1. **Rainbow = filter, not decoration.** Author keeps stressing 🌈 / "don't like rainbows" / rainbow-table+`#`. Likely: drop pink/purple/blue (or HSV-in-rainbow) and read only grey+white (or the inverse), then apply skip-N / mirror / casefold. Our white+grey extract had **no** checksum-valid WIF — so an extra transform is still missing (case, 0-map, reorder, or hash).
2. **`9vw04` is not literal Base58.** Face-value warning + "appears as is" tension. Candidates: `0→o` ⇒ `9vwo4`; or the five *shapes* appear twice after a mapping; or the 36-char mask is a red herring and positions are different in a 51/52 WIF.
3. **Skip cipher + Shanks.** "Every Nth" + baby/giant step may mean two strides (baby=1, giant=m) over the 1050-char stream or over the 25-pair rows — not ECDLP BSGS on the pubkey (author said "just your Brian", no software).
4. **Rainbow table ⇒ hash.** `table.jpg` with `#` strongly suggests hashing an extracted string (HMAC/SHA) into the priv/WIF rather than reading a WIF raw from the grid.

## Verifier

```bash
/workspace/gemfinder/.venv/bin/python /workspace/gemfinder/tools/check.py --selftest
/workspace/gemfinder/.venv/bin/python /workspace/gemfinder/tools/check.py '<WIF-or-hex-or-mnemonic>'
# On match: writes /workspace/gemfinder/SOLUTION.txt (mode 600); stdout never echoes the secret beyond ok flag
```

## Constraints in force

- Offline analysis only; no posts/DMs/replies
- Never print recovered WIF/key in chat — file path only
- No broadcast / no sweep without separate user confirmation

## Pass 2026-12-07 (stride / hash) — continuation

### Non-rainbow / inverse + skip + baby/giant
- **nonrain (white+grey):** 485 chars — letters + grey `0X` pairs only (pink digits dropped). Preview `TUVWYZR01BJKHLXQPACDEFIS…`
- **rainbow inverse:** 565 chars
- Transforms: raw / `0→o` / base58 filter / Vw casefold / row-reverse / col-major / full reverse
- Skips N=2..26 (offs capped for large N); baby/giant G∈{5..26} B∈{1..5}
- Also: pair-wise keep, letters-only O→o, anti-M/G, white||pink zip, Caesar×26, ORDER-ring rotate×26
- **Result:** ~60k+ stream variants, ~950k+ K/L/5 windows checked, **0 base58check passes**, **0 address hits**
- Note: 0 checksum hits is expected if WIF is not a contiguous substring (p≈1/2³² per random window)

### Hash route
- Inputs: grey seq `01000201…0104`, blue/purple/white/pink/nonrain/rainbow, ORDER, post, `9vw04`/`9vwo4`/mask, skip-plaintexts, combos, post first-letters / word-lens / Brian / Shanks phrases, grey raw20
- Algos: SHA256, dSHA256, SHA512[:32]/[32:], SHA3-256, BLAKE2b-32, HMAC(9vw04|🌈|GemFinder|…), PBKDF2(9vw04/grey/rainbow)
- **Result:** ~2000 priv candidates, **0 pubkey/address matches**

### Post-text as cell selector
- Word-length index walk, capital positions, punctuation-skip on nonrain, first-letter ordinal walk → short strings; WIF+hash checked — **no hit**
- Post alone does not obviously pick a 51/52-char keystream

### Still not done (by brief)
- Step 3 (36-char mask → WIF under misspelling) deferred per instructions

## Extended push 2026-12-07 (rounds A–D)

### A. Prior art & hints

**Sources read:** agntn `9vw04.ts` + all 20 archived posts; WIB page; canalqb analyzer/decoder (César+BSGS generic, non-rainbow colour→demo WIF); bitcoinpuzzles.io alliance page (chat **members-only**, Discord invite exists — not joined); X search `from:GemfinderOfX` + conversation thread.

**Author hint timeline (puzzle-relevant):**
| Date | Hint |
|------|------|
| 2024-12-21 | Everything in the message; `9vw04`; address; grid |
| 2024-12-22 | Don't really like rainbows |
| 2025-01-01 | Clues in the post; look harder |
| 2025-01-02 | Five chars of token appear **twice**; mask `******9vw04…9vw04` (36 chars) |
| 2025-01-04 | Every word a clue; **look in the mirror**; Ramorin “very very close” |
| 2025-01-05 | Small overlooked thing; **WIF** |
| 2025-01-06 | Shanks meme “overlook the obvious” |
| 2025-01-09 | No software — just your **Brian** + post |
| 2025-01-13 | WIF 100% possible; rainbows=hit; **Shanks / baby-step giant-step** very important; spelling wrong on purpose; mattofdoors “close ngl” (PT overview link) |
| 2026-02-13 | Still there; grind |
| 2026-03-01 | Every Nth / fixed-interval **skip cipher** (+GIF) |
| 2026-11-16 | Rainbow GIF = new hint; **0 is zero** and “appears as is in the WIF” |
| 2026-11-21 | Puzzle; 1 person really close; not face value |
| 2026-11-24 | Leeway; rainbow-table + `#` plate; utility of 🌈; a little math |
| 2026-11-27 | Bingo GIF reply (to lowercase/grid question) |

**Community / ruled out (public):**
- Literal `9vw04` in Base58 WIF impossible (no `0`) — author agrees, says not face value
- ECDLP BSGS on pubkey unlikely (“just Brian”; pubkey exposed but author discourages software)
- canalqb non-rainbow→WIF demos: not a solve
- Alliance chat not publicly readable
- SEAStudios: mirror-diagonal \((r_0+k,(c_0-k)\bmod W)\) on tableau (Dec 2025–26 posts)
- nossAAposta: reverse letter order `SIGFEDCAPNQXLHKJMBORZYWVUT` = ORDER[::-1] (“hidden column”)
- Ramorin (Jan 2025, “very close”): 8-char hex-like motif repeating twice — later clarified target is WIF not hex
- Open questions from solvers (unanswered): hash vs direct read after selection; mixed case source

### B. Lookup-table / roles / strides — results
- Vigenère encode/decode on ORDER & A–Z; keys `9vw04`/`9vwo4`/post/ORDER/mirror words; plains = rows/ORDER/grey
- Table-lookup (key→row, plain→col) on 21×25 letter matrix
- Mirror anti-diagonals & diagonals (W∈{25,26,50}); all-adiag concat
- Colour roles: grey→index into white; grey+pink→ORDER; blue/purple markers
- Matrix baby/giant (row_stride, col_stride) walks on 21×50 and letter+digit pairs
- **# hashes** (SHA/dSHA/SHA512/HMAC/PBKDF2) of assemblies
- **Result:** ~30k streams, ~76k WIF windows, ~4.4k hash privs — **0 checksum / 0 address**

### C. Pink digits as coordinates — results
- Pair pink digits → (r,c) into M / L / ORDER with several moduli
- Per-row pink digit as column index; pink→pick white; grey-shift pink coords
- **Result:** no hit

### D. Hint-driven extras — results
- rev ORDER, row-starts, O-spoke neighbors, bingo digit==row/col, case-by-pink-parity
- Post fragments / emoji hashed
- Narrow mask-inject: force `9vwo4` twice into K/L windows from flat/rev-ORDER fill
- Beaufort (mirror Vigenère), bingo column groups, vertical letter columns (partial; long job killed)
- Ramorin-style 8-hex-block patterns (~5k priv tests) — **0 hits**
- Nov 27 author GIF = bingo dauber (grid-marking metaphor), not a new charset

### Verified?
**No.** `/workspace/gemfinder/SOLUTION.txt` does not exist.


## Leftovers push — case / Ramorin-WIF / step-3 mask (2026-12-07)

### 1. Case maps
Deterministic maps scanned as WIF streams (also reversed): pink-digit parity, row parity, mirror half, post capitalization pattern, bingo marks, vw-lower, vowel-lower on flat/nr/keep.
**Result:** 46 streams, **0** checksum-valid WIFs.

Bounded case enumeration (freeze `o` from 0→o; never emit `O`/`l`/`I`):
- Pass A: 60 windows × up to 2^18 free letters → **52,428,800** trials (~100–120k/s)
- Focused flat0o: 12 windows × 2^22 → **50,331,648** trials (~160k/s)
**Result:** **0** base58check passes (hence 0 address hits). Expected ~0.02 checksum hits at 1/2^32 over ~1e8 trials — consistent with wrong underlying character skeleton, not unlucky case.

### 2. Ramorin 8-char as WIF
- Motif pairs in strong streams → forced into K/L 52-windows + vw case tweak: **16,424** cands (pass A)
- flat0o double motifs: 15 motifs but **0** pairs fit inside a 52-char window with gap≥8 (repeats too far or overlapping)
**Result:** **0** checksums.

### 3. Step-3 mask (36→52)
Place dual token (`9vwo4` and case variants) at gap∈{15…35}, t0 especially 6; prefix K/L/5; fill from flat0o / order_rev / grey / pink / post; vw-lower on fill; optional 2^12 case on canonical (t0=6,gap=25) fill alphas.
**Tried:** ~1.86M (pass A) + ~0.67M (focused) + uncompressed 51-char variants.
**Result:** **0** checksums.

### Verified?
**No** `SOLUTION.txt`.

### Implication
Checksum-filtered case/mask search at ~1e8 scale is exhausted for these skeletons. Remaining work needs a **different character selection** (or alliance-private insight), not more case bits on the same streams.

## Pass 2026-12-07 (NEW character-selection, primary funding) — results

Switched to primary (Gem Finder) per user. Goal per brief: genuinely NEW character
selection, not more case bits on old skeletons. Visually re-inspected images this pass.

### Visual re-inspection (new modality)
- `puzzle_orig.jpg`: confirms transcription exactly — white letters, pink/magenta digits,
  grey O-pairs ("01","0X"), blue M/G-pairs, lavender N-pairs. No hidden marks/highlights,
  no extra glyphs. The grid is a **Vigenère/Cayley tableau of Z26** (row r = ORDER shifted
  by -r); letters are a deterministic scaffold, the **digits are the only free payload**.
- `table.jpg`: a literal rainbow **table** (furniture) with a white **plate** bearing **#**.
  Reads as the triple pun "rainbow table" + "#"(hash/number) + "plate"(number plate). Points
  at hashing OR numbering, but see key-negative below re: hashing vs the token hint.
- `shanks.jpg`: plain BSGS meme, blackboard math is decorative ("x+1", "4-12", "PAR").

### New hypotheses implemented + EC/checksum-tested (tools/pass_newsel2.py, pass_bsgs_walk.py, pass_digitstep.py)
1. **Decimal digits -> integer private key** (digits are the payload; "every Nth" + "a little
   math"): digit streams row/col/boustrophedon/diagonal/odd-pair/per-colour +reverses, skip
   N=1..26 x offsets, window 76/77/78 -> int -> priv. 61,568 cands, **EC-checked, 0 hits**.
2. **Hex-filtered stream -> priv** (grid has A–F): keep [0-9A-F], 64-nibble windows, skip
   1..12, all orderings. 38,220 cands, **EC-checked, 0 hits**.
3. **Hash route, new inputs** (table.jpg #): 592 privs, **0 hits**.
4. **Base58-direct case-mapped windows** (0->o, lower V/W, lower-all) x orderings x skip 1..6:
   28,022 windows, **0 checksum-valid WIFs**.
5. **BSGS 1D walk** (alternate baby +b<=7 / giant +g<=26 over flat index, all starts, 5 case
   schemes): 538,354 windows, **0 checksum-valid WIFs**.
6. **BSGS 2D walk** ((row+=b, col+=g wrap) from every cell): 346,500 windows, **0 checksum**.
7. **Extended skip base58** N=1..26: 93,432 windows, **0 checksum**.
8. **Digit-as-stepsize self-indexing walk** (each cell's digit = jump distance; emit letters;
   both streams, +/- dir, base 0/1/2): 9,790 windows, **0 checksum**.

Totals this pass: ~1.12M checksum trials, 100,380 direct EC priv checks, **0 address hits**,
**0 checksum-valid WIFs ever produced from the grid**. Budget used << 2e8 cap.

### Key negative (important)
Across THIS pass and ALL prior passes, **no selection/stride/walk/case-map of grid characters
has EVER yielded a single base58check-valid WIF.** A valid 52-char WIF embeds a 4-byte
checksum (~1/2^32 per random window); the author's design must make the correct 52 cells
*exactly* the WIF (checksum included). So the answer is NOT any simple contiguous/strided/
walked substring — it requires the one author-intended "small thing everybody overlooked."

Also: the **hash route is likely wrong** despite table.jpg. The Jan-2 hint shows the token in
"the private key example" formatted as the WIF itself (`******9vwo4***...9vwo4`), i.e. the token
sits *inside the final WIF string*. A hashed key would contain the token only by astronomical
luck — so the WIF is **read**, not hashed. The "#"/rainbow-table hint more likely selects/orders
cells (a numbering/ordering key) than hashes them.

### Verified? No. No SOLUTION.txt. CLAUDE_BRIEF.md written for external Claude.

## Pass 2026-12-07b — CLAUDE_BRIEF hypotheses #1–#5 + hue check

Tools: pass_mask.py, pass_mask2.py, pass_mask3.py. All EC/checksum-verified via common_gf.

### #1 Mask geometry (priority) — tools/pass_mask.py + VW-anchor analysis
- Reasoned first: a real WIF is an IRREGULAR letter/digit mix, but every linear grid read
  strictly alternates letter,digit — the likely reason no contiguous read ever checksums.
- **Per-pair single-char streams** (choose letter OR digit per pair by 11 rules × 4 case
  schemes × 4 pair-orders = 176 streams, skip 1/2/3/5/7): 22,586 windows, **0 checksum-valid**,
  **0 occurrences of 9vwo4**.
- **Dual-anchor token search**: the only source of "vw" is the V→W letter adjacency, which
  occurs exactly once per row (21 total). Only ONE (row 4) has a digit `9` immediately before
  it; none have `0`/`4` positioned to complete `9vwo4` in reading order. So `9vwo4` is NOT a
  contiguous read-order substring anywhere. Under ARBITRARY selection order the token is
  trivially constructible (any 9-cell, then any V, any W, any 0, any 4 picked consecutively),
  so the mask geometry gives **no usable constraint** without the selection order — the 52-char
  checksum stays the only hard test, and it fails.

### #2 Mirror-glyph substitution (b↔d, p↔q) — pass_mask3.py
Applied to lowercased row/col streams ±reverse. 2,248 windows, **0 checksum-valid**.
(Only b/d,p/q are base58-legal mirror pairs; most letters mirror to non-base58 glyphs.)

### #3 Hue-sorted / colour-priority order (ROYGBIV) + drop-pink — pass_mask3.py
1,514 windows, **0 checksum-valid**.

### #4 Digit-as-index into tableau (per-row column picker; baby/giant two-pass) — pass_mask3.py
3,942 windows, **0 checksum-valid**.

### #5 Column re-index by hue/permutation, read down columns — pass_mask3.py
1,944 windows, **0 checksum-valid**.

### Colour keep/drop family ("I don't like rainbows" = drop pink digits) — pass_mask2.py
385 streams (keep letters + digit-colour-subsets, and inverse; 7 case schemes incl
case-from-colour; 5 orders incl diagonal; skip to 13): 77,104 windows, **0 checksum-valid**,
**0 token occurrences**.

### Fine-hue image check (the literal "rainbow")
Sampled all 445 pink digit cells from puzzle.jpg: hue = 294–298° (mean 296.1, **std 0.8°**).
**No per-digit hue variation** → the colour channel carries NO payload beyond the 5 categorical
families, which are themselves deterministic from letter identity (O/M·G/N). The repeated
"rainbow" hint is therefore metaphorical/misdirection, not a hidden per-cell colour value.

### Totals this pass: ~109k windows, 0 checksum-valid WIFs, 0 address hits, 0 token occurrences.
### Verified? No. No SOLUTION.txt.

### Hard-wall assessment (strengthened)
Combining all passes: across millions of selection/stride/walk/case/colour windows, the grid has
**never** produced a single base58check-valid WIF, and `9vwo4` is not constructible as a
read-order substring. The remaining gap is the author's specific "overlooked" rule or an
off-grid element (the POST text / its deliberate misspellings), not more compute on grid chars.

## Pass 2026-12-07c — per-letter digit grouping (Claude angle) + anchor test

Verified: letter at pair index i (row-major, 25 pairs/row) == ORDER[i mod 26]
(since i=25r+k ⇒ i mod 26 = (k−r) mod 26). Grouping the 525 pair-digits by i%26 gives
**26 per-letter digit strings** (5 of length 21, 21 of length 20). Written to
`clues/per_letter_digit_strings.txt`. O-group = `10219675314392290314` matches grey_sequence.

Tools: pass_perletter.py, pass_perletter2.py.
- (a) Each string as priv; concatenations in ORDER / revORDER / A–Z / token-order (V,W,O first);
  decimal→priv windows (76/77/78) EC; digit→ORDER index → base58 WIF; matrix-column reads
  (ORDER & A–Z); round-robin interleave; reversed-then-concat; stride-25 and stride-26 reads.
  **0 EC hits.**
- (c) ~91-digit selections → integer → base58-encode as 37/38/39-byte WIF payload, check K/L +
  checksum. ~26k b58-encodes, **0 checksum-valid WIFs**.
- (b) **Anchor test:** allowing EACH of 5 consecutive pairs to contribute either its letter
  (lowercased, O/0→o) OR its digit (0→o), `9vwo4` is **NOT constructible anywhere** in the
  525-pair stream — and therefore no two such anchors exist 25 apart. The token cannot come from
  any consecutive-pair selection; it only "exists" under arbitrary (unconstrained) pick order.

### Totals this pass (a/b/c): ~15k EC + ~26k b58-encode trials, 0 hits, 0 checksum-valid WIFs.
### Verified? No. No SOLUTION.txt.

### Consolidated conclusion after mask #1–#5 + per-letter + hue + anchor tests
No character-selection of the grid (contiguous / strided / walked / per-pair / per-letter /
colour / hue / decimal / hex / base58-encoded-integer) has EVER produced a base58check-valid
WIF, and the stated token `9vwo4` is not constructible from consecutive cells. The grid's colour
channel carries no payload (uniform hue; families deterministic from letter identity). The
missing piece is almost certainly **off the grid-character-selection axis** — most likely the
POST text itself (deliberate misspellings / "every word is a clue" / "mirror" / "Brian") as the
real key layer, or author-private insight. Compute is not the bottleneck.

## Pass 2026-12-07d — Post-cipher (A) + token-coords (B) + small-modulus Shanks (C) + self-ref (D)

Claude path closed; grinding offline. Tools: pass_post_cipher.py, pass_bcd.py.

### A. Post as primary cipher
Inventory of post anomalies: w22 "**have**" (expected "give"); "Bitcoin"(cap,w10) vs
"bitcoin"(lower,w30); curly apostrophes in "I’ve"; `⬇️` arrow in "Address⬇️"; amounts 0.02 /
$2,000.00 / 9vw04. Transforms tested → base58/WIF windows (K/L/5, skip 1..13, len 51/52),
decimal→priv, and post-hash→priv (new inputs only):
- first/last letters of words; capitals-only; all-letters as-is/lower/reversed/glyph-mirror
  (b↔d,p↔q); alnum fwd/rev; per-word reversed; "notable words" letters.
- word-length and letter-ordinal walks indexing the 525-pair stream and the per-letter strings.
- SHA/dSHA/SHA512/SHA3/BLAKE2b/HMAC over every post-derived stream + full post ±reverse.
**156 WIF windows, 1084 decimal EC, 117 hash privs → 0 checksum-valid, 0 hits.**

### B. 9vw04 as coordinates / walk (not literal WIF chars)
Token digits [9,0,4] + ORDER indices of V,W,O [2,3,7] used as (start, baby, giant) strides over
the pair stream, emitting mapped letters or digits; also two applications 25 apart concatenated.
**3,432 WIF windows → 0 checksum-valid.**

### C. Small-modulus Shanks "by hand"
For primes n<1000, g,h derived from the grey O-digit string, solved g^x≡h mod n via BSGS →
73 small x in [1,255]; used each x as skip-N/offset on the decimal pair stream → priv.
**1,648 EC → 0 hits.** (x is inherently < n < 1000, so it can only be a selector, never the key.)

### D. Self-referential selectors
hash160 `1d37…1e3f` (40 nibbles) and compressed pubkey hex (66) used as nibble-step walks over
the pair grid emitting base58 chars, and as byte-indices picking digits → decimal priv.
**3,432 WIF windows + 1,774 EC → 0 checksum-valid, 0 hits.** (Author couldn't have used the
address/hash to *encode* the key they already had, so this was always a long shot.)

### Totals this pass: ~7k WIF windows, ~6k EC/decimal/hash trials. 0 hits. **0 checksum-valid WIFs. 0 near-misses.**
### Verified? No. No SOLUTION.txt.

### Where this leaves us (needs a NEW idea, not compute)
Zero base58check-valid WIFs have now appeared across grid-selection, per-letter, post-cipher,
token-coordinate, small-Shanks, and self-referential routes — millions of windows total, and not
even one checksum-valid-but-wrong candidate. When *no* reading of the data ever satisfies even the
4-byte checksum, the most likely explanation is no longer "wrong algorithm" but **wrong underlying
characters or wrong reading PATH** — i.e. a perception/transcription gap: either some grid glyphs
differ from our transcription, or the intended 52-char path is a specific visually-marked route in
the ORIGINAL image (e.g. a coloured diagonal per the SEAStudios hints / "look in the mirror" /
"overlook the obvious") that categorical 5-colour transcription doesn't capture. The next step is
independent re-perception of puzzle.jpg (high-res glyph re-verification + search for a marked
path), not another algorithmic sweep of the current character matrix.

## Pass 2026-12-07e — Claude geometry (k=(c−r) mod 26) operationalized

Verified geometry: letter at pair (r,c) = ORDER[(c−r) mod 26] for all 525 cells.
Tools: pass_geom.py (+ analysis). Prior post-cipher pass A–D already reported: all 0 hits.

### Task 1 — repeated 5-digit motifs at offsets 25 / 26 / 52
**@25 = 0, @26 = 0, @52 = 0.** No dual-motif anchors exist under the offset rules Claude
described. So the "9vw04 appears twice" cannot be a repeated 5-digit motif at those strides.

### Task 2 — offset-25 dual anchors → geometric WIF builds
No offset-25 anchors existed, so builds were empty; horizontal/vertical/diagonal reads from the
(zero) anchors → 0 checksum-valid.

### Task 3 — NEW streams (diagonal-by-d, helix, 5-runs)
- diagonal-by-d (d=c−r, −20..24, ±reverse) digit decimal→priv; mapped base58 (LD/DL/L) WIF windows.
- helix-per-letter digit reads (±reverse); column-major digits; 5-run skip units (giant 5/10/13/25/26).
**~2.4k WIF windows + ~8.4k EC/decimal → 0 checksum-valid, 0 hits, 0 near-misses.**

### BONUS structural finding (genuinely new — the digits are NOT random filler)
Repeated 5-grams in the row-major digit stream: **34** vs a random-uniform baseline of **~1.2**.
Autocorrelation (fraction-equal by lag):
- **lag 1,2,3 = 0.000** (within a row, no digit equals another within 3 columns) — a hard spacing rule.
- lag 28 ≈ 0.21, lag 29 ≈ 0.21 (≈2× the 0.10 chance level, ~8σ); elevated band at lags ≈ 9,10,19,20,28,29,38,39,48,49.
- 2D autocorr peaks at shifts (dr=1,dc=+3)=0.214 and (dr=1,dc=+4)=0.210; (dr=0,dc=1/2/3)=0.000.
- Digit freq ~uniform (43–61). Digits are NOT a linear/bilinear positional formula (best fit acc≈0.15).
- Row-neighbour diffs mod 10: 0 absent, 1 rare (6); down-right (same-letter helix) diff biased to +1 (78×).
Interpretation: the digits obey a deliberate local spacing rule and a weak lag-~29 correlation, but
show NO clean period/tiling and reduce to no ~52- or ~32-cell exception set. Structure is real but
not yet an actionable selector.

### Totals this pass: ~2.4k WIF windows, ~8.4k EC/decimal, 0 hits, 0 checksum-valid, 0 near-misses.
### Verified? No SOLUTION.txt.

### Top remaining angle (needs a new idea)
The digit grid carries a deliberate local structure (hard "no-repeat-within-3-columns" rule + a
~29-lag correlation). The key is likely selected by the CELLS THAT BREAK the dominant local rule
(the "small thing everybody overlooked" / Nov-27 bingo "marking" metaphor) or by the lag-29
relationship — i.e. find the rule-exception cells and read them, rather than sweeping more
whole-grid orderings.

## Pass 2026-12-07f — Re-perception + brainwallet + STOP analysis (usage-critical)

### Priority 1: independent re-perception of puzzle.jpg — DONE, transcription CORRECT
- Rebuilt cell geometry; cropped rows 0,1,2,19,20 at 3× and read them directly. **All match
  grid_chars.txt exactly** (digits incl. O-as-0 greys, I vs 1, 0 vs O all correct).
- All 525 letters equal ORDER[(c−r)%26] (0 mismatches).
- Colour families are extremely tight (pink hue 294–298, blue 212–217, purple 241–246, grey/white
  sat≈0) — **no cell is marked, bold, circled, or a different shade**; "colour outliers" were only
  zero-saturation white letters (undefined hue). No visually marked reading path exists.
- **No lowercase letters anywhere** in the grid. → `clues/glyph_audit.json` (0 disagreements).

### Priority 2: digit-structure selectors + brainwallet
- Structure re-confirmed (within-row lag1–3 equal=0; lag28/29 & 2D(1,+3)/(1,+4)≈0.21; helix
  down-right diff biased +1). The hard rule has **0 violations**, so there is **no exception/residue
  cell set** to read; lag-29 gives only 10 scattered 5-gram matches (no ~52/~32 set). Not actionable.
- **Brainwallet** ("Nope just your **Brian**" = brain = brainwallet): tested SHA256/dSHA (+mirror)
  of ~690 passphrases — full post (many encodings), every line/sentence, token, identity handles,
  amounts, hint phrases, deliberate-misspelling phrases, grid/ORDER strings, token+post combos.
  **0 hits.** (Compelling interpretation, but exact passphrase not found.)

### Totals this pass: ~700 brainwallet + ~0 new window trials. 0 hits. No SOLUTION.txt.

---
## WHAT MUST BE TRUE FOR A CHECKSUM TO EVER APPEAR (one-page analysis)

A compressed WIF is base58check of `0x80 || priv32 || 0x01` (34 bytes) + 4-byte checksum =
`dsha(payload)[:4]`. The checksum is a deterministic function of the key — it is NOT free data.
So exactly one of these must hold:

1. **Verbatim placement.** The author computed the WIF first, then placed its exact 52 chars into
   the grid/post along the intended selection path, in order. For us to read it we need those 52
   chars to exist VERBATIM — including the WIF's **mixed case** and chars like lowercase v/w/o.
   *But the grid is 100% UPPERCASE letters + digits with deterministic colour (no case channel).*
   ⇒ A verbatim-WIF reading is IMPOSSIBLE unless a case-encoding channel exists that we have not
   found. Re-perception found none (no lowercase glyphs, no non-family shading). **This path looks
   closed given the image as transcribed.**

2. **Derivation.** The key is a hash / integer / brainwallet output; then the checksum is
   automatic and `9vw04`-twice is just a property of the resulting WIF. We have tested a very wide
   range of derivations (SHA/dSHA/SHA512/SHA3/BLAKE2b/HMAC/PBKDF2 over grid/colour/digit/ORDER/post
   streams; decimal digits→int; base58-encode-integer; ~690 natural-language brainwallet phrases)
   → **0 valid**. The missing piece is the EXACT derivation input/rule — almost certainly a short
   human-guessable string (a specific misspelled/mirrored phrase, or the token combined a specific
   way), which is an INSIGHT problem, not a compute problem.

Because across every faithful reading NO base58check-valid WIF has EVER appeared (not even a
wrong-address one), the live constraint is: **either there is a case/marking channel not present in
our transcription (needs the original full-res image inspected by human eyes), or the key is a
derivation whose exact passphrase/number must be guessed.**

### Single best next human-inspectable crop list (do these by eye on the ORIGINAL upload)
1. `clues/puzzle.jpg` rows 3–18 at high zoom — confirm no lowercase glyph and no digit I missed
   (I verified 0,1,2,19,20; middle rows were OCR-only).
2. The `9vw04` and `Address⬇️` region of the ORIGINAL tweet screenshot
   (`clues/sources/gemfinderofx-2024-12-21.png` if available) — the `⬇️` arrow + spacing may encode
   a start cell/offset.
3. `clues/table.jpg` white plate `#` and the rainbow gradient edges — check for faint text/numbers
   on the plate rim (a hash label or a number key) at max zoom.
4. `clues/shanks.jpg` blackboard — read the partial equations (PAR, x+1, 4-12) in case they give a
   modulus/offset for a by-hand step.

### Single next action most likely to unlock a checksum
Human-eyes confirmation on the ORIGINAL full-resolution image of (a) any lowercase letter or
per-cell marking (which would be the WIF's case/selection channel), and (b) the exact `9vw04`/arrow
layout as a start-offset — because math alone has exhausted every derivation we can enumerate.

## Pass 2026-12-07g — Grok Expert's 3 named algorithms (shift-match / diag+1 / bingo)

Implemented verbatim on the 21×25 digit grid G. Tools: pass_grok_algos.py → clues/pass_grok_algos.json.

- **Algo A (shift-match (1,+3)/(1,+4)):** output len **182** (first-hit = all-hits = 182).
- **Algo B (same-letter diagonal +1 mod 10):** output len **80**.
- **Algo C (bingo marks, row-major coords):** **182** marked cells; digit string len 182; letters-at-
  marks len 182 → `TUWYRoMJHXQPDSTUWYZRB...` (just ORDER-tableau letters, not key-structured).

Readings tested per sequence (and reverse): decimal→int→32B (hex first/last 64, mod n), decimal
windows 76–78, digit-nibble→32B windows, base58/WIF K/L/5 windows (skip 1/2/3/5), brainwallet
SHA256/dSHA; for Algo C also letters-at-marks (upper & mapped, ±reverse) as WIF windows + brainwallet,
letter/digit interleave, and SHA256 of the coord string.

**Result: 2,147 EC + 274 WIF-window checks → 0 checksum-valid, 0 address hits, 0 near-misses.**
Mark-coordinate letters are the deterministic tableau sequence, carrying no extra structure toward a
52-char WIF. No SOLUTION.txt.

Next step: these selectors reproduce the known autocorrelation but yield no key — consistent with the
prior conclusion that the digit-structure is a generation artifact, not a selector; the remaining
unlock is human inspection of the ORIGINAL image for a case/marking channel or the exact brainwallet
passphrase, not more selection algorithms.

## Pass 2026-12-07h — Grok Expert constructive algos (giant-step walk / mirror-bingo / paragraph-index)

Implemented exactly + forced variants. Tools: pass_grok_constructive.py → clues/pass_grok_constructive.json.
Paragraph used = fixed post prose (first block of post_2024-12-21.txt). (A/B/C match-collectors already
done in pass_grok_algos.json — not redone.)

- **Algo 1 (token-seeded giant-step walk):** primary S len **52**, pure digits
  `4628402498293607358479560243083648539495892160482427`. Variants: prefer +4/+3, no-wrap, emit-before,
  seed c from 9+0+4 and from v+w, len 51/52, ±reverse. Pure digits ⇒ decimal→int→32B (hex first/last,
  mod n), 76–78 windows, nibble pairs, brainwallet. **0 hits.**
- **Algo 2 (mirror-then-bingo):** horizontal/vertical mirror + unmirrored control, first/last 52;
  also LETTERS at mirrored mark coords via ORDER. All pure-digit or tableau-letter. **0 hits.**
- **Algo 3 (digits as indices into paragraph — "not face value"):** giant-step & Algo-2 digit sources;
  paragraph raw / no-space / alnum / letters-only; index = d+2, d, d*k (k=1,2,3); also index into ORDER.
  Output e.g. `" a t a  et eIaanIwt..."` — **because idx = digit(0-9)+2 only spans paragraph positions
  2–11, the result is a repetitive low-index fragment, NOT a base58/WIF-looking string.** No decimal/
  brainwallet/letters-only reading matched. **0 hits.**

**Totals: 158 EC + 0 WIF-window checksum-valid. 0 address hits, 0 near-misses.** No SOLUTION.txt.

Did paragraph-indexing produce structured base58 strings? **No** — small digit indices (0–9) can only
reach the first ~12 paragraph characters, so the method as specified cannot produce a 52-char spread.

Next gated step for Grok Expert: the paragraph-index idea is capacity-limited (digits 0–9 reach only
~12 chars); it needs a cumulative/running index or a per-digit stride (idx += d each step, or
idx = base + d*stride with stride≈len/10) so the 52 outputs actually span the whole paragraph —
specify that exact running-index formula and the seed, and whether case comes from it.

## Pass 2026-12-07i — Grok Expert exact running-index (next_idx)

Implemented verbatim. Paragraph = first block of post_2024-12-21.txt. Letters-only L=185;
seed idx0 = (9*ord('v')+ord('w')*ord('0')+4)%185 = 118. Giant-step digit stream + cumulative
idx=(idx+d)%L; emit P[idx] as-is.

- **Primary S:** len 52, preview first8=`cturooit` last8=`fcorygff`, starts with `c` (not K/L/5),
  base58_frac≈0.96 (contains Base58-illegal uppercase `I` and/or similar), **not a WIF**.
- Variants: target=51, reverse, prefer +4/+3, raw-full and alnum P (because letters-only was not
  WIF-shaped); brainwallet SHA256/dSHA of S and S.lower().
- Readings: full 51/52 as WIF, sliding windows, brainwallet. **24 EC, 0 WIF checksum-valid, 0 hits.**

No SOLUTION.txt. GROK_EXPERT_STEP.md updated with one-line failure note (no invented next formula).

## Pass 2026-12-07j — Grok Expert Base58 filter+prefix on running-index S

Exact rule: filter S to Base58 alphabet; if <51 re-run indexer target=80; force prefix 5 via
prepend+truncate-to-51 OR replace-first. No hashing. Results in clues/pass_grok_b58filter.json.

### Results (filter+prefix)
- target=52 → Sf len 50 after dropping I/l → re-ran target=80 → Sf len 52, still starts with `c`.
- Control natural Sf (prefix `c`): not WIF-shaped.
- **opt_a** prepend `5` + truncate to 51: base58check **FAIL** (bad checksum), no address match.
- **opt_b** replace first with `5` → 51: base58check **FAIL** (bad checksum), no address match.
- 0 hits. No SOLUTION.txt.

Next gated ask for Expert: both forced-`5` prefixes fail the 4-byte checksum — specify the
exact prefix (K or L for compressed?) and whether the remaining 50/51 payload chars come from
filtered Sf as-is or need a different selection/order.

## Pass 2026-12-07k — Human-eye grey O diagonal VERIFY ONLY

User reported a grey diagonal of capital O's shifting right, missing the 19th line.
Verify file: `clues/o_diagonal_verify.json`. Crops: `clues/human_eye_crops/o_diag_*.png` etc.

### Exact O-pair positions (20 cells) — letter transcribed as `0`, ORDER says O
| r (0-idx) | c_pair | pair | colours |
|-----------|--------|------|---------|
| 0 | 7 | 01 | grey/grey |
| 1 | 8 | 00 | grey/grey |
| 2 | 9 | 02 | grey/grey |
| 3 | 10 | 01 | grey/grey |
| 4 | 11 | 09 | grey/grey |
| 5 | 12 | 06 | grey/grey |
| 6 | 13 | 07 | grey/grey |
| 7 | 14 | 05 | grey/grey |
| 8 | 15 | 03 | grey/grey |
| 9 | 16 | 01 | grey/grey |
| 10 | 17 | 04 | grey/grey |
| 11 | 18 | 03 | grey/grey |
| 12 | 19 | 09 | grey/grey |
| 13 | 20 | 02 | grey/grey |
| 14 | 21 | 02 | grey/grey |
| 15 | 22 | 09 | grey/grey |
| 16 | 23 | 00 | grey/grey |
| 17 | 24 | 03 | grey/grey |
| 19 | 0 | 01 | grey/grey (wrap) |
| 20 | 1 | 04 | grey/grey |

**Missing row:** 0-index **18** = 1-index **19th line**. For r=18, (c−18)%26=7 ⇒ c=25, outside 0..24 — impossible.
Helix wraps (17,24)→(19,0). User was correct about the missing line.

**Diagonal:** successive cells Δr=+1, Δc=+1 until the wrap. Confirmed.

**RGB:** letter mean ≈[108.5,108.6,108.6], digit mean ≈[105,105,105] — matches known O-pair grey
family ~[107,107,107]. Extra grey cells that are NOT O-pairs: **0**.

**Glyph verdict:** Letter-slot of O-pair = **unslashed** tall grey oval (looks like capital O to human
eye). Digit zeros (pink, and grey when the O-pair's digit is 0) = **slashed** zeros. NOTES's
"O rendered as grey digit 0" was slightly imprecise; user correctly saw the letter-slot as O-like.
Transcription stores letter-slot as char `0` but logic treats it as ORDER letter O.

**New channel?** **NO.** Fully accounted for by ORDER tableau + O-pair grey colour rule. Machine
audit only under-described the unslashed-vs-slashed glyph detail — not a missed data channel.

## Pass 2026-12-07L — Square / symmetry / missing-twin VERIFY ONLY

User: thinks 2×2/4×4 needed because asymmetrical first-to-last vs symmetrical diagonals; grey twin line missing.
File: `clues/square_symmetry_verify.json`. Overlay: `clues/human_eye_crops/diag_overlay.png`.

### A. Missing grey twin
- O misses r=18 only — **not unique**. 21/26 letters each miss exactly 1 row (same geometry).
  Only T,U,V,W,Y appear on all 21 rows. Extra grey non-O cells: **0**. No second grey twin.

### B. Missing-letter-per-row sequence (r=0..20)
`SIGFEDCAPNQXLHKJMBORZ`
= the letter that would sit at c=25 (= ORDER[(-1-r)%26]). Explains first-to-last asymmetry:
col0→col24 spans 24 ORDER steps, skipping that missing letter. Diagonals stay Δr=+1,Δc=+1.

### C. 2×2 / 4×4
- Letter uniform 2×2/4×4: **0**. Digit all-equal 2×2/4×4: **0**. Digit equal-corners 2×2: 1/480 (noise).
- Colour uniform 2×2: 282/480 — almost all **white** adjacency (expected), not a designed tiling.
- Perspective: row spacing std≈0.25px (very regular); mild ~20–25px left/right edge drift over height.

### Verdict
**No new feature.** Restates (i) 25-vs-26 missing letter/row, (ii) known O-grey diagonal (and that many
letters miss a row), (iii) mild photo drift making visual lining hard. No 2×2/4×4 structure found.

## Pass 2026-12-07m — Missing O-pair digit at r=18 (7 fills)

Image-justified: complete grey O helix with the missing right-edge pair on row 18.
Confirmed digit sequence: `1,0,2,1,9,6,7,5,3,1,4,3,9,2,2,9,0,3,?,1,4` (= grey_sequence with hole).
Row18 last3 digits 6,3,8 ⇒ allowed d ∈ {0,1,2,4,5,7,9}.

For each of 7 fills: S21 / S21rev decimal→priv (hex first/last, mod n), SHA256/dSHA,
token prepend/append SHA; S20_skip controls. **140 EC, 0 hits.** No SOLUTION.txt.

## Pass 2026-12-07n — Missing column c=25 pattern analysis (no WIF trials)

File: `clues/missing_col_pattern.json`.

### Constraints
- Per-row lag-1..3: every row has exactly **7** allowed digits for c=25 (forbid last3). Product ≈ **7^21 ≈ 5.6e17**.
- (1,+3)/(1,+4) equality ≈0.21 (not generative/hard; always-set wrong ~79%).
- Same-letter helix digit +1 only **78/480 ≈ 16.3%** on known in-bounds steps — soft bias, not a rule.
- Helix +1 prediction conflicts with lag forbid on **6/20** rows; agrees on 14 — cannot use as hard force.
- Letters in c=25 = missing-letter sequence **SIGFEDCAPNQXLHKJMBORZ** (O at r=18).

### Verdict
**Column c=25 is underdetermined** by known structure. No unique 21-digit recovery. No WIF trial run.

## Pass 2026-12-07o — Targeted brainwallet passphrase sweep

Tool: `tools/pass_brainwallet_phrases.py` → `clues/pass_brainwallet_phrases.json`.
~50k unique phrases from post n-grams, 112 author-hint transcript lines, Brian/mirror/Shanks/
rainbow/9vw04 cores + concatenations, mirrors, token wraps, light salts.
Hashes: SHA256, dSHA, SHA512 halves, SHA3-256, BLAKE2b; HMAC-SHA256 (9vw04|GemFinder|Brian)
on top ~100. Cap hit at **200k digests / 200k EC**. **0 hits.** No SOLUTION.txt.
Deliberately skipped PBKDF2/scrypt/Argon2/BIP39/full salt cartesian.

## Pass 2026-12-07p — Colour filter × dimension-derived skip / baby-giant

Tool: `tools/pass_colour_dim_skip.py` → `clues/pass_colour_dim_skip.json`.
48 streams (grey+white, pink, blue, purple, grey, white, drop-pink, full × row/col/pair × raw/b58).
Strides from grid dims + 9vw04 maps; baby/giant b=1..5 g∈{9,21,22,23,25,26}; mirror-then-skip.
Also stream hashes → priv. **69,502 WIF-shaped windows, 0 checksum-valid, 2,909 hash/EC, 0 hits.**
No SOLUTION.txt. Did not re-run brainwallet.

## Pass 2026-12-07q — table.jpg OCR + post-metadata strides + alt encodings

Tool: `tools/pass_table_postmeta.py` → `clues/pass_table_postmeta.json`.

### A. table.jpg
EasyOCR on contrast/invert/threshold/channel crops of full/center/plate: unique strings
`#`, `77F`, `Z7F7`. `#` is the known plate glyph. `77F`/`Z7F7` look like OCR noise on the
rainbow gradient (low-value). Hashed/HMAC'd all three + literals "rainbow table" etc. — 0 hits.

### B. Post metadata (20 archived posts)
Day-of-month seq `2122010204040505060913131301161616212424`; strides from days + id tails + dims.
Used as every-Nth / baby-giant over full, non-rainbow, drop-pink, author-quote streams; also
SHA/HMAC salts with Brian/mirror/9vw04/rainbow/Shanks. **6,948 WIF windows, 0 checksum-valid.**

### C. Alternate encodings (≤300 phrases)
UTF-16LE/BE, UTF-8 BOM, null-terminated, reversed bytes, hex-of-utf8, SHA256(hex). **0 hits.**

Totals: ~13.7k hash/EC, 6.9k windows, 0 hits. No SOLUTION.txt.

## Pass 2026-12-07r — Mask alignments + public/repo + 5 zero-mappings

Tool: `tools/pass_mask_public.py` → `clues/pass_mask_public.json`.
- Mask: 258 templates (dual 9vwo4 at gaps 20–31, t0 0–10, K/L/5; 36-char embed pads); fillers from
  ORDER/grey/missing-letters/post/flat0o. **20k completions, 0 checksum-valid.**
- Public: agntn/WIB/privatekeys/alliance/canalqb/YT — all say unsolved; no new method.
- Repo: open-crypto-puzzles has no 9vw04 folder; gemfinder_pack mirrors our notes.
- Z1–Z5 zero-mappings (grey literal0 hash; 0→ORDER index; grey int; 36-as-key; mask ASCII hash): **0 hits.**
- Go/no-go: **NO-GO** on more automated sweeps of the same space; need new human insight.

## Expert H1–H3 (2026-12-07 Asia/Singapore) — no hit

Verified `ORDER.index('V')==2`, `ORDER.index('W')==3`. Log: `clues/pass_expert_H123.json`.

### H1 — Shanks-derived permutation (priority)
- Formula `i=(offset+23*g+9*b) mod 525`, `g,b∈0..22` → **505 unique** indices (not 525). Cause: `gcd(9,525)=3`, so the 23×23 lattice does not cover all residues; Expert expectation of 525 (529−4) does not hold on this modulus.
- Variants hashed (sha256 + dsha256 each; prefixes `9vw04|`, `9vw04`, bare): primary (baby=9,giant=23,offset=4); baby/giant swap; offset=0; non-deduped 529-length emit. S lengths 1010 / 1058. **0 pub/addr matches.**

### H2 — Cayley uint16be serialization
- Per pair `v=10*ORDER.index(letter)+d` (literal digit 0 kept), `struct.pack('>H',v)` → 1050-byte B. Row-major and reverse row-major × three prefixes × sha256/dsha256. **0 matches.**

### H3 — Omitted-letter row reorder
- Omitted top→bottom `SIGFEDCAPNQXLHKJMBORZ` confirmed. Argsort 21 rows by ORDER index (stable) ascending + descending; concat 50-char rows → S3 (1050). Three prefixes × sha256/dsha256. **0 matches.**

**Totals:** 48 digests / 48 EC checks; no pub prefix match; no `SOLUTION.txt`. No O↔0 substitution in any payload.

## Expert H1 corrected 23/1 (2026-12-07 Asia/Singapore) — no hit

Enumeration `i=(offset+23*g+b) mod 525`, `g,b∈0..22`, first-seen dedupe: **525/525 covered** (4 wrap dups). Offset 4 and offset 0 both full cover. Log: `clues/pass_expert_H1_23_1.json`.

Readings: pairs, letters, digits, and each reversed. Payloads: `9vw04|`, `9vw04`, bare. Hashes: sha256, dsha256. No 0→O substitution (72 literal `0`s in pair S, zero letter `O`).

**Totals:** 36 reading×payloads, 72 digests / 72 EC checks; no pub/addr match; no `SOLUTION.txt`.


## Artifact-link derivations A–D (2026-12-07 Asia/Singapore) — no hit

Log: `clues/pass_artifact_links.json`. Script: `tools/pass_artifact_links.py`.
No grid stride/permutation family. ASCII `0` kept as zero (never rewritten to O).

Inputs: omitted column `SIGFEDCAPNQXLHKJMBORZ`; grey-O helix digits `S20=10219675314392290314` (row 18 gap); fills `{0,1,2,4,5,7,9}` where a 21-length zip was required (zips actually run for `{0,1,2,4,9}` plus skip-drop-O; 5 and 7 omitted only to stay under the digest cap — concat/index checks still used fill 0 and 4). Token prefixes `9vw04|` / `9vw04` / bare × SHA256 and double-SHA256.

| Family | Bodies | Unique digests / EC | Result |
|--------|--------|---------------------|--------|
| A grey-O digits × omitted letters (zip LD/DL, concat, digits→ORDER, omitted ORDER-index selecting digits) | 24 | 144 | 0 |
| B misspellings as construction (as-written vs corrected chance/Brian/imagine, anomalous concat, post ± correction, mirrors) | 15 | 90 | 0 |
| C 36-char dual-token anchors (two 5-char windows, start-to-start gap 25, offsets 0 and 6) on omitted+helix and post-alnum; windows concat and as salts around literal `9vw04` | 16 | 96 | 0 |
| D tiny lookup tables (ORDER letter→first-row digit; omitted letter→row index; ORDER index) applied to `9vw04` (zero kept) and to the omitted string | 11 | 64 (2 payload-identical to a prefix variant, not missing checks) | 0 |

**Totals:** 66 bodies, **394 unique digests / 394 EC checks**, 0 compressed-pub or hash160 matches. No `SOLUTION.txt`.

Notable lookups (not secrets): first-row map takes token `9vw04` → `98204` (V→8, W→2, digits kept); ORDER-index map → `92304` (V=2, W=3). Row-18 omitted letter is `O`, which is why skip-zip drops that letter to pair with `S20`.

Next idea (if continuing): treat the 21×25 Cayley letter grid as an actual **rainbow-table walk**, not as a hash instruction. Use a short published keyword (the chance clause, `Brian`, or `9vw04` with the zero kept) as the start, look up successive letters in the tableau, emit the paired digits (or the looked-up letters), and hash that trace. That uses “table” + “`#`” as a lookup mechanism, which this pass did not test on a walking chain.


## Cayley rainbow-table walk (2026-12-07 Asia/Singapore) — no hit

Log: `clues/pass_cayley_rainbow_walk.json`. Script: `tools/pass_cayley_rainbow_walk.py`.
ASCII `0` kept as zero. No H1 strides, no brainwallet wordlist.

The 21×25 letter layer is treated as a **lookup table**. Letter identities come from `ORDER[(c-r) mod 26]` (so grey O is O, not digit 0). Seeds: `9vw04`, Brian, brain, chance, rainbow, mirror, Shanks, GemFinder, post sentence-initials `TIAIE`, omitted column `SIGFEDCAPNQXLHKJMBORZ`. (A sixth-sentence `TIAIEA` was dropped to stay under the digest cap.)

| Rule | Traces | What it does |
|------|--------|----------------|
| firsthit_seed | 10 | each seed char: digit as-is, letter → paired digit of first row-major hit |
| nextkey_order cap 32/64 | 20 | then walk next letter = `ORDER[(idx+digit) mod 26]`, first-hit again |
| nextkey_succ cap 32/64 | 20 | next key = letter at pos+1, then that letter's first hit |
| nexthit_wrap_order cap64 | 10 | same next-letter rule, but the *next occurrence after current pos* (wrap) |
| nexthit_same_letter cap64 | 10 | jump to the next occurrence of the same last letter (wrap) |
| step_plus1 cap64 | 10 | emit the next cell's digit and stay there (row-major scan) |
| allhits_concat | 10 | all paired digits of every occurrence of each seed letter, no walk |
| helix_S20 | 10 | seed letters' ORDER indices (digits as indices) pick grey-helix digits |

A first attempt at `nexthit_wrap_succ` was **identical** to `step_plus1` (the next hit of the letter at pos+1 *is* pos+1) and was replaced by `nexthit_same_letter`.

**Totals:** 100 traces, **600 unique digests / 600 EC checks**, 0 pub/hash160 matches. No `SOLUTION.txt`. Prefixes `9vw04|` / `9vw04` / bare × SHA256 and double-SHA256.

Structural notes:
- First-hit of every letter except `S` is in **row 0** (`S` starts at (1,0) with digit 0). So first-hit walks are really a 26-letter map on the first row.
- `nextkey_order` tails into a fixed point (first-hit digit 0) at `Y`, `H`, or `S`, then pads zeros. Example: token first-hit `98204` then `52` then zeros. This rule is exhausted.
- `nextkey_succ` first-hit graph is a single 26-cycle — one repeating 26-digit string with a seed prefix. Also exhausted for these seeds.
- Token first-hit `98204` equals the earlier first-row lookup of `9vw04` (already hashed in the artifact-link pass).

**Verdict:** this walk family is **exhausted for the published keyword seeds**. I would not extend caps or add synonyms. First-hit is too thin (it ignores every occurrence after row 0). A walk would only become interesting again with a *new reduction*: the emission must choose the next **row/occurrence**, not just the next letter via the first-hit map — for example, use the seed (or a step hash) to pick the n-th hit of a letter. That is a different family, not a continuation of this one.


## Digit-chooses-row/occurrence walks (2026-12-07 Asia/Singapore) — no hit

Log: `clues/pass_digit_row_walk.json`. Script: `tools/pass_digit_row_walk.py`.
New family only (no first-hit letter-map walks). ASCII `0` kept as zero.

Start for R1–R3: first occurrence of the first seed *letter* (token starts at V@(0,2); Shanks/omitted at S@(1,0); others in row 0).

| Rule | Traces | Notes |
|------|--------|-------|
| R1_row | 8 | next cell `((r+d) mod 21, c)` |
| R1_col | 8 | next cell `(r, (c+d) mod 25)` |
| R2_rowjump_findL | 8 | `r=(r+d) mod 21`, then the unique L in that row; if omitted there, next L after current flat (wrap) |
| R3_same_letter | 8 | next row-major occurrence of the same letter. **Included:** start-at-first-letter traces are not in the prior pass (that pass consumed the whole seed via first-hit, then walked the *last* letter) |
| R4_row_digits / letters / pairs | 24 | each seed char picks a row (`digit` as literal index; letter as `ORDER.index % 21`); concat that row's 25 digits, 25 letters (O is `O`), or 25 letter+digit pairs. Token rows are **9,2,3,0,4** as specified |

Seeds: `9vw04`, Brian, chance, rainbow, mirror, Shanks, `SIGFEDCAPNQXLHKJMBORZ`, `TIAIE`.

**Totals:** 56 traces, **300 unique digests / 300 EC** (6 traces were exact duplicates: Shanks+omitted both start at S@(1,0) d=0, so R1/R2 collapse to 64 zeros; their R3 traces also coincide). 0 pub/hash160 matches. No `SOLUTION.txt`. Prefixes bare / `9vw04` / `9vw04|` × SHA256 and double-SHA256.

Structural notes:
- R1/R2 are fragile: a digit `0` freezes the walker (`r+0=r`, `c+0=c`). Most seeds hit a 0 within a few steps (period 1, then zeros). A few have short cycles (Brian R1_row period 4 `4638…`; chance R1_row period 3 `966…`) and were hashed in full.
- R3 cycles through all 20 or 21 occurrences of the start letter (period 20/21) — a finite, now fully sampled chain for these starts.
- R4 is the only rule that does not shrink to a short cycle; it is a direct row-concatenation of the index list, fully hashed for these 8 seeds.

**Verdict:** this family, as specified (these seeds, these four rules, this start), is **exhausted**. Stopping here for Expert input. No further walk variant will be invented in this pass.


## Expert P1/P2: Fisher–Yates helix + rainbow reduction chain (2026-12-07 Asia/Singapore) — no hit

Script `tools/pass_fy_rainbow.py`, log `clues/pass_fy_rainbow.json`. Offline; verify digest vs published pubkey.
- P1 (FY helix permutation of the 20 non-O rows' omitted letters): desc S=`LHPRJKBQXEMFDACNZGSI` (rev `ISGZNCADFMEXQBKJRPHL`); asc S=`MRKBZADISJEPFGHLCXNQ` (rev `QNXCLHGFPEJSIDAZBKRM`). SHA256/dSHA256 with `9vw04|`, plus bare/`9vw04` no-pipe for desc. 12 EC, 0.
- P2 (rainbow reduction chain, pair = Cayley letter+digit): X_52, X_51, X_53 for base, LE, letter-only, digit-only, `9vw04|` start = 15 EC, 0.
- Total 27 digests / 27 EC, 0 pubkey/hash160 matches. No SOLUTION.txt. P3/P4 not run (need mask / paragraph).


## PBKDF2/BIP39-shaped KDF + typo-index BIP32 paths (2026-12-08 Asia/Singapore) — no hit

Script `tools/pass_pbkdf_bip32.py`, log `clues/pass_pbkdf_bip32.json`. Offline; verify digest vs published pubkey. Literal ASCII `0` kept in `9vw04`. BIP32 CKD implemented locally (stdlib hmac) and checked against BIP32 test vector 1 (m, m/0', m/0'/1, m/0'/1/2', m/0'/1/2'/2) and BIP39 vector (abandon×11 about).

**A — PBKDF2 / BIP39-shaped KDF.** 27 passwords: post file bytes (351 B, incl. address lines), post paragraph (curly ’ and ≈ preserved), first sentence, chance clause, `have you all the chance` + 3 corrections, Brian, brain, `Brian|brain`, helix, omitted, omitted no-O, ORDER, mask, `9vw04`, `9vw04|`helix, `9vw04|`omitted, helix‖omitted_no_O and reverse, author hint lines (Brian / mirror / spelling, full + short). Per password: PBKDF2-HMAC-SHA512(salt `9vw04` | `mnemonic` | `mnemonic9vw04` | `mnemonicGemFinder`, 2048)[:32]; PBKDF2-HMAC-SHA256(salt `9vw04`, 2048); HMAC-SHA512(key `9vw04`, P)[:32] and HMAC-SHA512(key P, `9vw04`)[:32]. Rounds 1 and 4096 added for top 5 (post paragraph, chance clause, helix‖omitted_no_O, Brian, mask). 239 candidates, 1 dup (HMAC with key=msg=`9vw04`), **238 EC, 0**.

**B — misspelling positions → BIP32 path.** Edit lists (0-based, as-written index; op map del=0 ins=1 sub=2 transpose=3):
- Brian→brain: difflib sub@0, ins@2, del@3; Levenshtein sub@0, sub@2, sub@3; transpose reading: i↔a at 2,3 + case at 0.
- chance→give you all the chance: sub@0,1 (span 0).
- chance→give you all a chance: subs @0,1 and the→a @13–15 (spans 0, 13).
- chance→you all to have the chance: difflib del "have " @0–4, ins " to have" @anchor 12 (spans 0, 12). The plain Levenshtein alignment scatters substitutions instead, so both were kept.
- Post-global: chance phrase starts at char 110 of the paragraph; word index of that `have` = 22.
22 distinct index sequences (char-level, opcode-level, span-level, post-global, word index); paths = m, m/<seq> non-hardened, m/<seq>' hardened (capped at 8 components), m/44'/0'/0'/0/j for j∈{0,2,3,1}. 49 paths × 7 master seeds (SHA256(`9vw04`), SHA256(post file), SHA256(paragraph), PBKDF2-SHA512(paragraph, `9vw04`, 2048)[:32], SHA256(`9vw04|`helix), plus 64-byte BIP39-shaped seeds from paragraph with salt `mnemonic` / `mnemonic9vw04`). **343 EC, 0.**

**Total 581 unique EC, 0 pubkey/hash160 matches. No SOLUTION.txt.** Both families logged as exhausted items 13–14 in GROK_EXPERT_STEP.md.


## Expert constructions 1/3/4 (+ gate for 2/5): rainbow lookup diagnostic, word positional streams (2026-12-08 Asia/Singapore) — no hit

Script `tools/pass_rainbow_lookup_words.py`, log `clues/pass_rainbow_lookup_words.json`. Offline; verify digest vs published pubkey/HASH160 of bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v. Literal ASCII `0` kept.

**Gate (#2, #5): REJECTED.** Scanned all 20 `clues/sources/*.md`, `9vw04.ts`, post file. No reduction function R(), chain length, alphabet, or finite key→value table is specified. Rainbow material is only: "I don't really like rainbows" / "is a hit", rainbow GIF, `table.jpg` (rainbow-painted table + white plate with `#`; OCR earlier found only `#` + noise), and "utility of the repeated hints 🌈". Keyword hits for reduc/lookup/table/chain were only the table.jpg caption/comments. #2 (two-token chain endpoints) and #5 (reverse lookup direction) not run.

**#1 Lookup diagnostic.** 304 fragments (289 unique) from the announcement file bytes (curly ’ and ≈ preserved): paragraph, 5 sentences, first-N sentences (N=1..5), 50 words, word-groups k=2..6 (235), everything-sentence, chance-clause sentence, `have you all the chance`, token, mask, 3 non-empty post lines. Diagnostics (SHA256(F)[:20]/[12:] vs HASH160, vs SHA256(address), RIPEMD160(H), HASH160(F), HASH160(H), table-key patterns hex/address/`#`+hex, helix/omitted/ORDER/mask/grid substrings): only hit is the trivial identity where the fragment IS the published address line. No artifact substring hits (max LCS of sha hex vs artifacts ≤5 chars vs helix/omitted, 6 vs grid flat). EC: SHA256(F), dSHA256(F), SHA256(`9vw04|`+F), SHA256(F+`|9vw04`) = 1155 EC, 0.

**#4 Positional encoding.** Tokenizer: whitespace split, punctuation attached (50 words). Streams: word lengths (decimal concat, 51 chars because "Everything"=10; and bytes), first chars (50), last chars (50), anomaly index `have` = word 22 (0-based; 23 1-based; Brian is not in the announcement). SHA256 / dSHA256 / SHA256(`9vw04|`+S): 21 EC, 0. No stream is a Base58Check WIF (first/last streams are 52 UTF-8 bytes only because ≈ is 3 bytes; they contain non-Base58 `$ . ≈ 0 I l`). Dual-token explanation: NO — no stream contains `9vw04`, slices at mask offsets 6/31 are not the token, one anomaly index is not a repeated 5-char pattern.

**#3 WIF wrapper (gated): SKIP.** Allowed ops (prefix/suffix removal, field split, reversal) cannot expand 36→52; star removal gives `9vw049vw04` (10). Every archive occurrence of the mask is the exact 36-char run (no longer wrapper string). 0 EC.

Totals 1176 unique scalars / 1176 EC, 0 matches. No SOLUTION.txt.


## Claude constructions 1–5: hidden rows, complete permutation, mask skeleton, base36 token, helix substitution (2026-12-08 Asia/Singapore) — no hit

Script `tools/pass_hiddenrow_perm.py`, log `clues/pass_hiddenrow_perm.json`. Offline research verification vs published compressed pubkey/HASH160 of bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v. Literal ASCII `0` kept. Matcher sanity: returns False for k=1 vs TARGET_PUB, True when TARGET_PUB is swapped to pubkey(1).

**Step 0 structural claims.**
- omitted[r] == ORDER[(25−r) mod 26], r=0..20: TRUE (0 mismatches; ORDER indices 25..5 descending). So the omitted column is column 25 of the 26-wide Cayley table.
- ORDER letters never used as omitted letters = `TUVWY` = ORDER[0..4]: TRUE.
- Mask: 36 chars, 26 wildcards (6+20), 20-char gap between the token blocks, block offset 25, lead 6: all as claimed.
- Side note: comparing raw `grid_chars` letters to the Cayley formula gives 20 "mismatches", all of them grey letter-O positions drawn as glyph `0` (row 18's O is in the omitted column). Normalised, 0 mismatches.

**C1 hidden rows.** Hidden rows 21–25 letters: `ZROBMJKHLXQNPACDEFGISTUVW`, `YZROBMJKHLXQNPACDEFGISTUV`, `WYZROBMJKHLXQNPACDEFGISTU`, `VWYZROBMJKHLXQNPACDEFGIST`, `UVWYZROBMJKHLXQNPACDEFGIS`. 120 token assignments × 5 rotations = 600 strings × 4 hashes = **2400 EC, 0**.

**C2 complete permutation.** π = `SIGFEDCAPNQXLHKJMBORZTUVWY`; inverse `EFGISDCAPNQXLHKJMBORZYWVUT`; cycles `(TSYE)(UIWF)(VG)(ZD)(RC)(OA)(BP)(MN)(JQ)(KX)(HL)`, lengths 4,4 + nine 2-cycles. π(i) on ORDER indices = 25−i for i≤20 then 0,1,2,3,4 (not a rotation). 10 input strings × {bare, `9vw04|`prefix, +`9vw04`, +`|9vw04`} × sha/dsha, deduped: **72 EC, 0**.

**C3 mask skeleton.** `SIGFED9vw04102196753143922903149vw04`, `DEFGIS9vw04102196753143922903149vw04`. Hashes ± pipe; base36 value (186/185 bits) as 32-byte BE/LE scalar and hashed: **30 EC, 0**.

**C4 base36 token.** 16604356 mod {21,25,26,525} = {13,6,2,181}. Single lookups only: **138 EC, 0**.

**C5 helix substitution.** Map S1 I0 G2 F1 E9 D6 C7 A5 P3 N1 Q4 X3 L9 H2 K2 J9 M0 B3 R1 Z4; no collisions. Unmapped letters O,T,U,V,W,Y (so the token's v,w pass through or vanish; B is mapped, B→3). Drop/keep unmapped × casefold/exact, deduped: **208 EC, 0**.

**Total 2848 unique scalars / 2848 EC, 0 matches. No SOLUTION.txt.** Logged as exhausted items 18–22 in GROK_EXPERT_STEP.md.

## Claude wildcard Base58Fill + textbook rainbow (h+i) mod n (2026-12-08 Asia/Singapore) — no hit

Script `tools/pass_wildcard_rainbow.py`, log `clues/pass_wildcard_rainbow.json`. Offline research verification vs published compressed pubkey/HASH160 of bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v. Policy: author 2026-11-21 admitted statements may be technically not correct → stop hunting literal ASCII `0` inside a Base58Check-valid WIF; treat `0`/`O`/`I`/`l` as wildcards.

**C1 wildcard substitution.** Streams (20 long enough for 52-windows): flat, colmaj, letters, digits, white/pink/blue/grey/purple, nonpink, nonpink_letters, post_alnum (+ reverses). Short artifacts (ORDER/omitted/helix/mask_nostars) skipped for windows. Slide L=52 (K/L prefix) and L=51 (`5` prefix). Wildcard set `{0,O,I,l}`, keep 1≤w≤3. Also zero-only wildcard variant (windows without O/I/l) and cheap w=1 any-prefix pass.
- windows with 1..3 wildcards: 7596; WIF-shaped: 605
- fills tried: **17,197,528** (+ 4,568,663 zero-only)
- Base58Check-valid: **0**; EC: **0**; no SOLUTION.txt
- Soft sanity (each of `9,v,w,4` ≥2×): unused — no checksum survivors

**C2 textbook rainbow.** Convention A: x is 32-byte; h=SHA256(x); x_{i+1}=((int(h)+offset) mod n) as 32-byte BE; test every x_i including x0. **Not** exhausted item 12 (that was hash→grid-cell reduction with helix modulators).
- Starts: `9vw04`, mask, address, helix, omitted, `9vw049vw04`, post paragraph; x0 via SHA256 / intmodn / dSHA
- Lengths: 20, 21, 25, 26, 36, 52, 525
- Offset = i; also colour_id[i] from row-major grid (white=0,pink=1,blue=2,grey=3,purple=4) for L≤52
- **10113 unique EC checks, 0 matches.** No SOLUTION.txt.

Logged as exhausted items 23–24 in GROK_EXPERT_STEP.md.

## Media forensics + pipeline sanity (2026-12-08 Asia/Singapore) — clean empty

Script `tools/pass_media_forensics.py`, log `clues/pass_media_forensics.json`, artefacts `clues/media_forensics/` (frames, enhanced images). Offline, research only.

**Files.** shanks.jpg (500×542, sha 11a3662a…), table.jpg (1402×1122, 318cbca2…), puzzle.jpg = puzzle_orig.jpg = tweet_media_fresh.jpg (bbcc8759…, identical), face_value.jpg, nov27_thumb.jpg, rainbow.mp4 (668c25d2…), nov27.mp4 = nov27.gif (identical bytes; MP4 container).
- **JPEG markers:** no EXIF/XMP/IPTC/COM in any; puzzle/face_value carry only an Apple "Display P3" ICC profile (APP2, 552 B). **0 trailing bytes after EOI** in all JPEGs.
- **rainbow.mp4:** 480×480 H.264 Main, 60 frames, 3.99 s (15 fps); atoms ftyp/moov/mdat only (no udta/meta/©cmt/free), 0 trailing bytes; only x264 SEI settings string + "Twitter-vork muxer" handler. Frame diffs uniform (mean 1.26, no anomalous/hidden frame). Content: sky, clouds, rainbow arc, lens flare.
- **nov27:** "BINGO" meme clip (36 frames, 2.39 s), same muxer, no metadata.
- **LSB sweep** (R/G/B × bit0/1 × row/col × msb/lsb-first, all JPEGs + 10 PNG frames): only chance printable runs and 3-byte FFD8FF chance matches; no PNG/PK/PDF/7z/GIF signature, no readable payload.
- **table.jpg:** 116,985 colours; one black `#` glyph (15,066 of 15,187 near-black px); 4× zoom + contrast-stretched plate shows no hidden text. tesseract not installed → visual confirmation only. Rainbow is a smooth hue gradient (no discrete cells).
- **shanks.jpg:** stock imgflip meme ("THE FACE YOU MAKE / WHEN PPL OVERLOOK THE OBVIOUS", imgflip.com watermark, blackboard fragments PAR / E.C / x+1 / 4−12); high-pass enhancement reveals nothing extra.
- **Candidates:** 0 concrete WIF/hex32/payload strings extracted → **0 EC checks, no hit, no SOLUTION.txt.**

**Pipeline sanity (B): PASS.** k=2 and a random compressed WIF round-trip through `tools/check.py` (`wif_to_priv`/`priv_to_addrs`) with matching pubkey; a planted random WIF with 1 and 2 Base58-illegal wildcards (`0`, `O`/`I`/`l`) embedded in a 132-char noise stream is recovered by a minimal copy of the wildcard Base58Check-fill path (1 checksum-valid result each, EC-matches planted pubkey); negative control: planted key does not match target. This validates tooling only; the 24 earlier negatives are therefore not tooling artefacts of the checksum/EC path.

## Grid transcription audit vs puzzle.jpg (2026-12-08 Asia/Singapore) — PASS

Log: `clues/pass_grid_audit.json`; crops `clues/audit_spotcheck_cells.png`, templates `clues/audit_glyph_templates.png`. puzzle.jpg = puzzle_orig.jpg (identical).
- **Glyphs:** all 1050 slots cropped on fitted lattice; leave-one-out nearest-template over 36 classes → **0 disagreements**, 0 negative margins (closest: r19 j2 B vs 8, margin 0.006 — visually B). Visual spot-checks of B/8, C, O/0, 5, 1 agree.
- **Cayley:** letter(r,c)=ORDER[(c−r) mod 26] → **0 mismatches** after normalising the 20 grey O letter slots (stored as `0`, drawn as unslashed grey oval).
- **Helix:** O-pair digits in row order = `10219675314392290314` (20) ✅; gap at row 18 = the row whose omitted letter is O ✅. `grid_meta.grey_sequence` (40 chars) = letter `0` + digit per O-pair, same data.
- **Colours:** image-measured colour family matches `grid_meta.json:colours` 1050/1050; colour rule (O grey, M/G blue, N lavender, else white+pink) 0 violations. ⚠️ `grid_colours.json` = alias (digit pink→“purple”) **plus 43 real deviations**: all 20 N-pairs labelled grey/white, 3 white letters on row 20 labelled grey. Use `grid_meta` colours, not `grid_colours.json`.

## Stale grid_colours.json replaced (2026-12-08 Asia/Singapore)

Rewrote `clues/grid_colours.json` from audited `grid_meta.json:colours` (1050/1050 match image). Prior bad file (N-pairs mislabelled grey/white + 3 row-20 whites as grey) saved as `clues/grid_colours.stale_bad_npairs.json.bak`. No sweep had ever loaded the bad file (`load_grid` / META colours only). Puzzle status: ongoing — open unsolved research; awaiting new author hints, a named near-miss solver, or clue corrections.

## Spiral reading orders + colour-code digit/bit streams (2026-12-08 Asia/Singapore) — both empty

Script `tools/pass_spiral_colourdigit.py`, log `clues/pass_spiral_colourdigit.json`. Input `clues/grid_meta.json` only (audited). Offline research. The two ideas came from a brainmodel that had not read the repo.

**A. Spiral reading orders (exhausted item 27).** 16 spirals per lattice = CW/CCW × start corners TL/TR/BR/BL × outside-in/inside-out. Each spiral visits every cell exactly once, moving only to adjacent cells (checked). Lattices: 21×50 chars; 21×25 pairs (letter+digit and digit+letter); 21×25 letters only; 21×25 digits only. Variants: raw, grey-O letter slots `0`→`o`, grey-O letter slots `0`→`O`, Base58-filtered; plus full string reverse (0 new unique streams, because the inside-out spirals and the digit+letter pair mode already cover it).
- 832 streams generated, **332 unique**.
- WIF windows (51 chars starting `5`, 52 chars starting `K`/`L`): 5,638 unique all-Base58 windows (12,962 unique windows with a WIF prefix, counting ones that contain `0`/`O`/`I`/`l`). **Base58Check-valid: 0.**
- Derived keys: SHA256/dSHA256 of each stream (664) + decimal int mod n for digit-only streams (32) = **696 EC, 0 matches.**

**B. Colour codes as digit/bit stream (exhausted item 28).** Colour per pair = letter-slot colour. Encodings: special-only ternary (grey=0, blue=1, lavender=2; white/pink skipped; 80 symbols); default-kept quaternary (white/pink=3; 525); per-pair 5-colour code (white=0 pink=1 blue=2 grey=3 purple=4; 525); per-slot 5-colour code (1050 slots); binary special=1/default=0 per pair (525). Orders: row-major, column-major, row serpentine, column serpentine, the 16 spirals; each plus reverse = 40.
- 200 streams generated, **100 unique**.
- WIF windows: **0** (digit-only streams never start with `5`, `K` or `L`).
- Derived keys: SHA256/dSHA256 (200); decimal int mod n + native base-2/3/4/5 int mod n (200); bits → 32 bytes (first/last 256 bits, MSB- and LSB-first, whole stream packed high/low 32 bytes, SHA256 of packed bytes) (80) = **480 EC, 0 matches.**
- Structural note: the special-only ternary stream in row-major order is exactly `0121` repeated 20 times (`0121`×20). The three special-colour diagonals are read in a fixed cyclic order across rows.

**Result:** no hit, no SOLUTION.txt. A planted-WIF positive control through the same window/checksum/EC path was detected (1 checksum-valid, 1 EC match), so the empty result is not a tooling failure. Logged as exhausted items 27–28 in GROK_EXPERT_STEP.md.

## Five untested/light families (2026-12-09 Asia/Singapore) — all five dead

Script `tools/pass_five_families.py`, log `clues/pass_five_families.json`. Input `clues/grid_meta.json` only (audited). Offline research against the published compressed pubkey `039d7ce8…` / hash160 `1d370807…`. **Self-test PASS** (planted WIF + planted scalar detected through the real window/checksum/EC and `priv_matches` paths; random negative rejected). **No hit, no SOLUTION.txt.**

- **29. Fixed-interval skip cipher (every Nth).** Flat streams: 1050-char interleaved, 525 letters-only, 525 digits-only. Every Nth element for N=2..50, all offsets 0..N-1, forward + reversed → **7,644 streams**; WIF windows (51/5·52/KL): **5 all-Base58 shaped, 0 Base58Check-valid**; hash scalars SHA256/dSHA256 × {plain, `9vw04|` prefix, `|9vw04` suffix} × {big,little endian} mod n → **72,504 EC, 0 hits**.
- **30. Fixed-geometry lattice walk (BSGS-style).** Steps (Δr,Δc) ∈ {(1,1),(1,2),(1,3),(1,4),(1,−3),(1,−4),(0,3),(0,4),(3,0),(4,0)} wrapping mod 21×25; starts = 4 corners + center + all 25 row-0 cells; per walk collect letter / digit / ORDER-index streams → **1,680 streams**; WIF windows **62 shaped, 0 checksum-valid**; **13,440 EC, 0 hits**. Distinct from dead first-hit / digit→next-cell walks (items 9–10): here the step vector is fixed geometry.
- **31. De-rainbowed colour filter → brainwallet.** Drop blue(M/G)/grey(O)/lavender(N) pairs, keep white+pink; read surviving letters / digits / letter+digit in row-major & column-major, ± reverse → **12 streams**. Treated as brainwallet passphrase: SHA256/dSHA256 as scalar directly over {raw, lowercase, nospace, `brain`-prefixed, `brain`-suffixed} + affix/endian hash scalars + WIF scan → **8 WIF windows, 0 checksum-valid; 208 EC, 0 hits**.
- **32. 9vw04 as literal zero, dual embed.** The Base58 alphabet excludes `0`, `O`, `I`, `l`, so the literal token `9vw04` (has `0`) and `9vwO4` (has `O`) **cannot appear in any valid Base58 WIF** — eliminated by construction. Only the base58-safe rendering `9vwo4` is embeddable; placed at two non-overlapping positions in 51/52-char K/L/5 skeletons, remaining slots filled from base58-filtered flat/letters/digits/helix streams with a ≤3-char wildcard budget. Brute **capped at 3,000,001 skeletons tested, 0 Base58Check-valid** (capped; checksum space ~2³², so expected survivors ≈ 0).
- **33. Mirror reads.** Horizontal-flip, vertical-flip, 180-rotation of the 21×50 char grid (and 21×25 letter/digit matrices); read row-major, column-major, 16 spirals (4 corners × CW/CCW × out-in/in-out); letters-only, digits-only, interleaved; raw + reversed → **324 streams**; WIF windows **0, 0 checksum-valid; 768 EC, 0 hits**.

**Totals:** 86,920 unique EC scalar checks (hash families) + 3,000,001 capped checksum tests (family 32) + 75 unique WIF-shaped windows, **0 Base58Check-valid across all, 0 EC matches**. All five families dead. Logged as exhausted items 29–33 in GROK_EXPERT_STEP.md.

## 2026-12-09 — NEW AUTHOR CLUE (image) + replies, reopens rainbow-table angle
Source: @GemfinderOfX post 2130433759522791891 (2026-12-08 22:46 UTC, image HZDSNe1aoAAZnst.jpg, saved clues/newclue/smrh_2130433759.jpg).
The image is the STANDARD WIKIPEDIA "rainbow table" diagram: 3 chains of alternating H (hash) and R1/R2/R3 (position-specific reduction) steps:
- wikipedia. -H-> ao4k4d -R1-> "s secret" -H-> 9kpmw -R2-> jimbo -H-> v0dßx -R3-> rootroot
- abcdefgh. -H-> 1v n6s -R1-> bernie -H-> kok cx -R2-> zurich -H-> 8ntpy -R3-> myname
- pass wd -H-> dlcm4 -R1-> culture -H-> re3xes -R2-> crypto -H-> 1tik0 -R3-> linux23
Supporting replies same window:
- 2130391382930112544 "A few of you guys are making good headway on the puzzle!"
- 2130427801325154716 to mouthwash_eth (who asked whether the rainbow table looks up a hash of post-text or the Bitcoin address/pubkey-hash): "Rainbow table my friend 😊" (did NOT disambiguate).
- 2130463673206616566 "Wouldn't be much of a puzzle if I said so, you got it a few people are so so close".
IMPLICATION: overturns the earlier NOTES gate "archive specifies NO reduction function and NO finite lookup table." The author is explicitly pointing at a rainbow-table construction with DISTINCT per-column reduction functions R1,R2,R3 (the defining feature of a rainbow vs a plain hash-chain table). Prior rainbow attempts (items 9,12,24) used a SINGLE reduction repeated or position+i offset — none used genuinely distinct R1/R2/R3 reductions per column, nor the reverse rainbow-table LOOKUP direction (given a target hash, walk R_k..R_last to hit a stored endpoint, then regenerate the chain from its start to recover the preimage). That reverse-lookup direction was previously SKIPPED (item 15). It is now the live candidate.

## Rainbow-table clue: shallow chains depth 1..6, distinct per-column reductions R_i (2026-12-09 Asia/Singapore) — TESTED empty

Script `tools/pass_rainbow_depth16.py`, log `clues/pass_rainbow_depth16.json`. Offline research vs published compressed pubkey / hash160. Closes the cheap gap Claude named from the Wikipedia rainbow-table diagram: item 24 used chain lengths 20..525 with one repeated reduction form (h+i) mod n; depths 1..6 and genuinely different reduction *forms* per column were not covered.

**Self-test PASS.** With the oracle temporarily pointed at a planted key's pubkey: planted scalar injected as h_3 (family A), as reduced x_2 (family E), and little-endian-encoded as x_4 (family C) were all detected through the real chain loop; a planted compressed-WIF string injected as a family-E 52-char window was detected via `wif_candidate_matches`; an unrelated scalar was rejected. Reduction unit checks (C byte rotation, D i=0 identity, E window length 52) OK. Self-test did not write SOLUTION.txt.

**Chain.** x_0 = start bytes; for i = 1..6: h_i = H(x_{i-1}), x_i = R_i(h_i). Depths L = 1..6 are prefixes of the one 6-step chain. Tested every h_i and every x_i as a scalar, BE and LE byte order, mod n, reject 0.
**Starts (18):** `9vw04`, address `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`, helix `10219675314392290314`, 36-char mask `******9vw04********************9vw04`; figure starts `wikipedia`, `abcdefgh`, `passwd`, `pass wd`, `password`; figure words `rootroot`, `myname`, `linux23`, `secret`, `jimbo`, `bernie`, `zurich`, `culture`, `crypto`.
**Hashes:** SHA256, double-SHA256. **Reduction families (column i):**
- A: ((int_BE(h)+i) mod n) → 32-byte BE
- B: ((int_BE(h)+i) mod n) → 32-byte LE
- C: cyclic left rotation of the 32 bytes of h by i bytes
- D: hex(h) cyclic 64-char window starting at char i → bytes (odd i = nibble shift)
- E: base58(h) cyclic 52-char window starting at i mod len(base58(h)); next plaintext = window ASCII; window tested as WIF (Base58Check), as base58-decoded int mod n, and as ASCII bytes BE/LE mod n
Checked: each family gives 6 distinct column outputs, and the 5 families are pairwise distinct at each column.

**Counts.** 180 chains (18 × 2 × 5). EC scalar checks: **4,536 raw, 4,176 unique** (A 864, B 720, C 792, D 792, E 1,008 marginal unique). Family-E WIF windows: **216 checksum checks, 0 Base58Check-valid.** **Hits: 0. No SOLUTION.txt.** No cap was needed (far below 200k).

**Status:** the shallow-depth / distinct-per-column *forward* rainbow-chain idea (exhausted item 34) is **UNTESTED → TESTED empty**. Still not run: the reverse rainbow-table *lookup* direction (target hash → stored chain endpoints), which needs a defined reduction-to-plaintext space and endpoint table that the archive does not specify.

## 2026-12-11 — HOLD: no further Gem Finder runs until Grok Expert findings
- Item 34 (forward shallow rainbow, depth 1–6, distinct per-column R_i) is TESTED empty (commit 5adfbe7).
- Reverse rainbow-table lookup (start from target hash → look for chain endpoints → regenerate) remains UNTESTED: needs a defined plaintext space and endpoint table the archive does not specify.
- User instruction (2026-12-11): do NOT run further tests yet. When Grok Expert delivers new findings/leads, LOG them all together with the reverse-lookup angle as untested candidates — do not execute until explicitly asked.

## 2026-12-11 — HOLD: reverse rainbow-table lookup UNTESTED (await Grok Expert)
- Item 34 (forward shallow rainbow, depth 1–6, distinct per-column R_i) already TESTED empty (commit 5adfbe7).
- Reverse rainbow-table lookup (start from target hash → check stored chain endpoints → regenerate chain for preimage) is the angle to LOG as UNTESTED. Needs a defined plaintext space and endpoint table; archive does not specify either.
- User instruction: do NOT run yet. When Grok Expert delivers new findings/leads, log them together with this reverse-lookup angle as untested candidates — execute only when explicitly asked.

## 2026-12-11 — Logged UNTESTED research leads to research/ (no runs)
- Added research/geometric_lag_relation.svg: schematic of digit-stream lags 28/29 → (r+1,c+3)/(r+1,c+4) in the 25-pair-wide row-major index (i=25r+c; i+28, i+29). Matches the 2D autocorr peaks (dr=1,dc=+3)=0.214 / (dr=1,dc=+4)=0.210 already in NOTES.
- Added research/BaHeyDi_research_findings_and_clue_map.md (STATUS: untested hypotheses only). Geometric lag section + autocorr support filled from NOTES; the "8 leads", "6 Kryo observations", and "clue-to-mechanism map" sections are left as PENDING placeholders because the exact 2026-12-09 note text is not held verbatim — to be pasted by the user, not reconstructed.
- No tests run, no candidates generated.

## 2026-12-11 — Full 2026-12-09 research note logged UNTESTED
- Overwrote research/BaHeyDi_research_findings_and_clue_map.md with the complete user-supplied note (8 leads, 6 Kryo observations, clue-to-mechanism map, evidence labels, discriminating tests, limitations). Status: untested hypotheses only. No tests run. geometric_lag_relation.svg remains the companion schematic.

## 2026-12-11 — Research documentation audit (no new solution attempts)

Documentation / reproducibility pass only. No private keys, WIF, or candidates generated.

- Restructured `research/BaHeyDi_research_findings_and_clue_map.md` into Verified / Sources / Hypotheses / Rejected.
- Added `research/hypothesis_registry.md` (HYP-001…HYP-010) with cross-links into `GROK_EXPERT_STEP.md`.
- Recalculated digit lag 28/29 and 2D (1,+3)/(1,+4) from canonical `grid_meta.json` via `research/scripts/compute_lag_stats.py` → `research/results/lag_stats.json`. Rates reproduce (~0.209 / ~0.212 linear; ~0.214 / ~0.210 2D). Representation fixed: 21×25 digit row-major. Boundary crossings documented. SVG updated as geometric interpretation, not cipher proof.
- Verified colour canonicalisation: meta authoritative; stale bak has exactly 43 real disagreements; current `grid_colours.json` matches meta.
- Verified mask `******9vw04********************9vw04` (36; offsets 6 & 31; gap 25) from author source file.
- Verified letter cycle / helix / dimensions via `validate_grid.py`.
- Kryo 42×21 and “53 digits” left unresolved (YouTube transcript fetch blocked here); canonical grid unchanged.
- README research section + script entry points added.

## 2026-12-11 — Kryo transcript filed (documentation only)

- Saved verbatim tactiq.io export: `clues/kryo_ZVqCO1ZCHus_transcript_pt.txt` (https://www.youtube.com/watch/ZVqCO1ZCHus).
- Updated research findings §B2 (K01–K11) with exact timestamps, Portuguese lines, translations, ASR notes; text-fetch gap resolved; frames still missing.
- Noted Kryo third-party negatives (image MD5/SHA-256; Caesar on first-row letter+digit shifts; Vigenère with on-screen key) — not reproduced here; cross-linked to GROK_EXPERT_STEP / caesar passes.
- “53 dígitos” after “42×21” remains U (inconsistent arithmetic); canonical 21×50 unchanged.
- No puzzle runs.

## 2026-12-11 — New author posts + Kryo frames (docs only; HOLD)

**No puzzle tests / no candidates.**

### Author posts (X API; times Asia/Singapore)
- `21,000,001` — 2026-12-11 09:10:01 — https://x.com/GemfinderOfX/status/2131194763277942921 — HYP-011 HOLD
- `Art this is art.` — 2026-12-11 01:53:20 — https://x.com/GemfinderOfX/status/2131084865080848834 — image `clues/newclue/bitcoin_vs_government_HZMiZBracAEVh1D.jpg`; P-256 b match — HYP-012 HOLD
- privatekeys.pw starting place — 2026-12-10 01:28:00 — https://x.com/GemfinderOfX/status/2130716105316642937 — snapshot `clues/sources/privatekeys_pw_9vw04_2026-12-11.txt` — HYP-013 HOLD
- `Block 138,725 ifykyk` — 2026-12-09 23:18:48 — https://x.com/GemfinderOfX/status/2130683588765188429 — facts `clues/sources/bitcoin_block_138725.json` — HYP-014 HOLD

None were previously dedicated entries in NOTES/GROK (only generic privatekeys mention).

### Kryo frames
- yt-dlp download OK; frames in `clues/kryo_frames/` (640×360).
- Frame-verified highlights: «42 COLUNAS DE TUDO»; `FEDCAP` + other letter-strings in `dados.txt` (OCR uncertain for some); violet=numbers-only note; Caesar `cifra_personalizada` code; Vigenère site112 with password field `abc`.

## 2026-12-11 — Top-5 hypothesis tests (HYP-010, 013, 002, 006, 001)

User authorized full-budget run of the five leading untested leads. Offline EC oracle only. **SOLUTION.txt absent/empty.**

| ID | Script | EC unique | WIF | Verdict |
|---|---|---|---|---|
| HYP-010 | `tools/pass_hyp010_reverse_rainbow.py` | 6535 | 102 (0 valid) | MISS — reverse lookup empty |
| HYP-013 | `tools/pass_hyp013_privatekeys_page.py` | 234 | — | MISS — UTXO/page/image empty; JPG ≡ puzzle.jpg |
| HYP-002 | `tools/pass_hyp002_rainbow_order.py` | 152 | 22518 windows | MISS — order/permutation streams empty |
| HYP-006 | `tools/pass_hyp006_mask_geometry.py` | 232 | 3509 windows | MISS — mask-as-coordinates empty |
| HYP-001 | `tools/pass_hyp001_lag_predictive.py` | 16 | — | MISS — predictive acc≤0.286; mechanism weak/open |

JSON under `clues/pass_hyp010_reverse_rainbow.json`, `pass_hyp013_privatekeys_page.json`, `pass_hyp002_rainbow_order.json`, `pass_hyp006_mask_geometry.json`, `pass_hyp001_lag_predictive.json`. Registry + GROK items 39–43 updated. No further speculative batch — next round is joint clue-interpretation with the user.

Run stamp: 2026-12-11 10:19 +08

## 2026-12-11 — HYP-015/016/017 (ChatGPT next round)

Offline. **SOLUTION.txt absent.** Structure confirmed: ORDER = (K+REST) rotated, K=ROBMJKHLXQNP; omitted string = ORDER[::-1][:21] (not full reverse); O-helix reproduces; mask = six 5-char nodes (offsets 6..31); token not in address.

| ID | Script | EC unique | Verdict |
|---|---|---|---|
| HYP-015 targeted chain (490 seeds, 6 hashes, L<=8, 57 target values) | `tools/pass_hyp015_targeted_chain.py` | 12,235 | MISS — 0 target matches |
| HYP-016 zero-as-skip (4 variants, 48 streams) | `tools/pass_hyp016_zero_skip.py` | 400 | MISS — 0 checksum-valid WIF |
| HYP-017 bech32 pack + digit→Base58 | `tools/pass_hyp017_bech32_pack.py` | 706 | MISS |

External notes: ChatGPT self-closure mask chain (360 combos) empty; PBKDF/BIP32 already exhausted (581 EC); ChatGPT's FEDCAP = ORDER[16..21] reversed is off by one (should be 17..22). User ruled curve/block/21,000,001 posts not clues.


## 2026-12-11 — HYP-018 lag 28/29 as Cayley baby/giant strides — no hit

Script `tools/pass_hyp018_lag_cayley_walk.py`, log `clues/pass_hyp018_lag_cayley_walk.json`. Offline; published pub/hash160 via `common_gf.priv_matches`. ASCII `0` kept in `9vw04`.

Claim (ChatGPT + user): the lag-28/29 offsets (1,+3)/(1,+4) are the only two legal steps of a Cayley lookup walk seeded from published keywords — baby=+3, giant=+4 — so the walker cannot freeze on a digit 0.

Distinction: unlike HYP-001 (lag as a digit predictor), item 30 (fixed-geometry lattice *stream collection* from corners/center/row-0 under one constant step vector, plus WIF windows), and items 9–10 (first-hit / digit-driven walks that froze on 0). Here the trace is a seeded Cayley walk alternating only the lag stride pair (plus all-baby / all-giant controls), then hashed.

| Part | Result |
|---|---|
| Seeds / starts | 6 seeds; 11 start cells (first-letter hit + last looked-up cell; Shanks last = first = S@(1,0)) |
| Plain schedules | alt b/g, alt g/b, all-baby, all-giant; caps 32/64; **no freezes**; torus periods 525 (constant step) / 1050 (alternating) |
| Lag-filter variant | stride valid iff landing digit == current digit; **all 44 cap-64 runs froze**; trace lengths 1–3 only |
| Totals | 176 traces, 88 unique strings, **528 unique EC, 0 hits** |

**Verdict:** MISS. No `SOLUTION.txt`. The fixed-geometry part does avoid the zero-freeze, but hashes of these traces do not match. The lag-equality filter kills walks within at most 2 steps from these starts, so lag-as-filter does not supply a long selection path.

## 2026-12-11 — Author timeline audit (@GemfinderOfX) — no tests run

Full write-up: `research/author_timeline_audit_2026-12-11.md` (raw public API pages in `research/audit_2026-12-11/`). 520 author posts scanned; 31 in the puzzle thread (22 already logged, 9 newly filed). **No new method clue; stall unchanged.**

Overlooked / under-logged (now in `clues/sources/`):
- **Dec 8 reply attribution fix.** "Rainbow table my friend 😊" (2130427801325154716) replies to mouthwash_eth's Q1 (is the `0` in the *final* WIF or an *intermediate* representation; is the 36-char mask a positional template or just an example), NOT to the post-text-vs-address-hash question. Q2 got "Wouldn't be much of a puzzle if I said so, you got it a few people are so so close". Interpretation lead only (HOLD): the author's single reply on zero/mask-as-template was the rainbow table. File `gemfinderofx-2026-12-08-2130391382930112544.md`.
- Jan 5 2025 candy/"taste the rainbow"-style GIF to @ape_reunionn (1875977923926372683), 18 min before the logged `WIF` reply; parent deleted; media saved to `clues/newclue/audit_2026-12-11/`.
- Jan 5 2025 "$2000 is a lot. So no help. But I like your number sequence…" (1875739419355050448): parent deleted, sequence unrecoverable.
- Standalone source files for "Your getting very very close" (1875410147432132678), "He's close ngl" (1878632322008010994, with same-session RT + hint-burst timeline), Mar 1 2026 lead-in (2027935170003931610), Nov 27 BINGO GIF context (answers solver1998's zero/lowercase question), Dec 8 diagram + Alcyone_x thread, launch-night promo replies, minor-reply inventory.
- Checked and dismissed as noise: Nov 30 surname screenshot, Dec 5/Dec 9 opinion/quantum posts, Jul 2026 "another gem finder" meme GIF, Feb 12 2026 "brute force a bitcoin private key" (meme-coin engagement bait with no follow-up), Dec 12 2024 personal Bitcoin post.
- Third-party corrections: a reply claiming the pubkey is unexposed is wrong (exposed by pre-puzzle spends; our oracle is right); @nossAAposta had already posted the full 26-letter hidden column `SIGFEDCAPNQXLHKJMBORZYWVUT` on 2026-12-02 (= reversed ORDER; matches our model).
- Limitation: author *originals* 2024-12-01 → 2026-02-11 not paged exhaustively (thread-scoped + keyword searches found nothing there).

## 2026-12-11 — @solver1998 / Nov 27 BINGO thread archived (docs only; no tests)

- Solver-reply follow-up to the author timeline audit. Source: `clues/sources/solver1998-2026-11-27-bingo-thread.md`; addendum: `research/solver1998_bingo_thread_2026-12-11.md`; jump-sequence photo: `clues/newclue/audit_2026-12-11/solver1998-jump-sequence-HYJNsc0acAArUZh.jpg`.
- AUTHOR-CONFIRMED: BINGO (2126384850781475133) replies to solver1998's zero/lowercase question (2126348631272018331). SOLVER-ONLY: the "3 missing n → 3 types of jumps" post (2126634828091240788) came ~16.5 h *after* the BINGO as a reply to it; reply_count 0, author never answered. Author never replied to solver1998 anywhere else (`from:GemfinderOfX to:solver1998` = BINGO only).
- Missing-n count (3) matches the Jan 13 2025 text, but no author-stated stride values exist. **HYP-019: NO-GO** (inventing three jumps = speculative numerology). Stall unchanged.

## Reply-section scan 2026-12-11 (solver theories + intentional mistakes)
- Full scan of 249 non-author replies (52 handles, Dec 2024→Dec 2026): `research/reply_section_scan_2026-12-11.md`; raw JSON in `research/reply_scan_2026-12-11/`.
- No new author-confirmed mechanism. Added HYP-020..023 (all HOLD/NO-GO) to `research/hypothesis_registry.md`.
- Key synthesis: author's deliberate misspellings may be an OPERATION LEGEND — hint→hit=skip, brain→Brian=transposition, **shanks→Shanks = the long-missing CASE hint** (HYP-020). Multi-solver consensus "the numbers are the real key, letters are scaffold" (HYP-021). Rainbow-table = hash with the literal 0 in the pre-image plaintext, not the final WIF (HYP-023).
- "Very close" lead = Ramorin (Jan 2025): transposed token 9V0W4 + 8-hex-twice (already 0 hits). Community negatives (kaban4s 6-tweet set, WiyahMar 30B brute, sajowl) reproduce our tested spaces — a raw contiguous-substring WIF read is almost certainly wrong.

## AI consult round 1 — case rules (2026-12-11 Asia/Singapore)

Fixed case layers R1–R4 (Claude keyed/REST, both-AIs colour, ChatGPT half-sequence, parity) over direct / mask / skip-29 / HYP-018 pipelines. **0 checksum-valid WIF, 0 address hits.** Report: `research/ai_consult_2026-12-11/round1_case_rules.md`. Registry HYP-024..027 rejected. Only R1/R2 are mask-anchor-consistent on V/W.

## AI consult round 2 — anchor geometry (2026-12-11 Asia/Singapore)

ChatGPT gap-25 dual-window claim under one-symbol-per-pair supply: **T1/T2/T3 all 0**; T4 impossible. Report `research/ai_consult_2026-12-11/round2_anchor_geometry.md`. HYP-028 rejected.

## 2026-12-11 — HYP-034: reverse rainbow lookup, MIXED distinct per-column reductions (TESTED empty)
Script `tools/pass_hyp010b_reverse_mixed.py`, log `clues/pass_hyp010b_reverse_mixed.json`. Offline.
New vs prior rainbow runs: (1) chain cycles 3 DISTINCT reductions per column R1 arith / R2 byte-rotate /
R3 base58-WIF (the Dec-08 diagram's R1/R2/R3), not one family (item 34); (2) starts/endpoints = grid
artifacts — 21 rows (letters+digits), 25 columns (letters+digits), per-row missing letters
SIGFEDCAPNQXLHKJMBORZ, mask, token (HYP-010's X had none of these). Reverse lookup from 5 target hashes
(HASH160, sha256(pub), sha256(h160), dsha(pub), pub x) across column positions p=1..6, endpoint table,
regenerate on hit. Orderings fwd+rev, hashes SHA256/dSHA256, depth 6.
Result: 124 starts, 120 reverse walks, 14,892 unique EC, 1,112 WIF checksum checks (0 valid), 0 endpoint
hits, 0 mask-window matches, **0 hits**. Self-test PASS. SOLUTION.txt untouched. Runtime 0.7s.

## 2026-12-11 — HYP-035: HYP-020 legend as concrete procedures (+HYP-023 hash framing) — MISS
Script `research/scripts/hyp020_legend_procedures.py`, log `research/legend_2026-12-11/hyp020_legend_procedures.json`.
936 legend-forced procedures (base x read order incl. BSGS x select N/I drop/keep x transpose x Shanks case), 450 unique strings:
0 occurrences of 9vw04/9v0w4 anywhere, 0 mask windows, 2,308 WIF windows (0 checksum-valid), 10,052 hash->EC keys (0 hits). SOLUTION.txt absent.
Conclusion: face-value symbols + legend ops cannot produce the anchor; the cell->symbol map is the remaining unknown.

## 2026-12-11 — HYP-036: constraint solve for cell->symbol map f — MISS
Scripts `research/scripts/hyp036_pair_symbol_solve.py`, `hyp036b_read_orders.py`; logs `research/legend_2026-12-11/hyp036*.json`.
855 f (ORDER idx, digit, missing-letter offset, column; 5 alphabets incl. Base58 and Claude's B58[(10I+D)%58] / B58[(26D+I)%58]),
dual 9vw04 anchors 25 apart (row-major + 9 other read orders): 0 survivors with k free or k=0; best partial 6-7/10 = null (shuffled grids 5.8 mean, 7 max).
Multi-pair 2/3->1: 0 survivors. Full read: 0 token, 0 mask, 0 checksum-valid WIF, 0 address hits. SOLUTION.txt absent.

## 2026-12-11 — HYP-037: compaction / row-stride test — MISS
`research/scripts/hyp037_compaction_stride.py`, log `research/legend_2026-12-11/hyp037_compaction_stride.json`.
864 compacted face-value streams (delete N/I/first-cell/last-cell classes per glyph kind, placeholder at the missing end-of-row slot => stride 22-26): 0 token occurrences, 0 dual-25, 0 survivors; partial scores equal shuffled-grid null. SOLUTION.txt absent.

## 2026-12-11 — HYP-038: digit-lattice generator model (exceptions vs followers) — MISS (signal confirmed)
`research/scripts/hyp038_lattice_exceptions.py`, log `research/legend_2026-12-11/hyp038_lattice_exceptions.json`.
Model digit(r,c)=(digit(r-1,c-off)+s)%10, off 3/4. Best shift = 0; followers 94/440 (off3) & 88/420 (off4) = 21% = A3 rates.
Null (200 digit-shuffles): follower mean ~42, max ~59-68; 0/200 reach the real count -> structure is real & significant.
Read exceptions (332-346) and followers (88-94) row-major+col-major, face-value & digit-only, vs mask/WIF/address/hash: 0 tokens, 0 mask, 0 valid WIF, 0 hits. Exceptions dense (NN 1.0), no plant shape. SOLUTION.txt absent.

## 2026-12-11 — HYP-039: non-Base58 encodings (base36/62/hex/decimal/brainwallet) — MISS
Script `research/scripts/hyp039_nonb58_encodings.py`, log `research/legend_2026-12-11/hyp039_nonb58_encodings.json`.
Motivation: "0 appears as is" + solver1998 base36 joke. Decode face-value grid strings / mask fills as B36/B62/HEX/DEC and as sha256/dsha brainwallet; short encodings padded high/low to 256 bits.
Coverage: 8,209 strings, 34,634 non-BW decodes, 59,662 unique EC, 46,816 BW keys; 0 mask-shaped face-value windows; **0 hits**. Self-test PASS. SOLUTION.txt absent. 2.8s.
