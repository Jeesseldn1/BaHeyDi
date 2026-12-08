# Gem Finder "9vw04" — external solver brief v2 (paste into Claude)

OFFLINE only. Do NOT broadcast/sweep/post/DM/contact anyone. On success do not print the key;
verify with `tools/check.py '<cand>'` (writes SOLUTION.txt mode 600 on match).

## Hard facts
- Address (p2wpkh): `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
- hash160: `1d370807509edbc004b999aad16f0665bc071e3f`
- Compressed pubkey: `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b`
  → key used compressed → WIF starts **K/L**, 52 chars. (Also test uncompressed 51-char `5…`.)
- Answer = a **WIF**. ~0.0202 BTC unspent.

## The data
- Grid 21×50 = 525 (letter,digit) pairs, row-major. **Letter at pair i = ORDER[i mod 26]**,
  `ORDER = TUVWYZROBMJKHLXQNPACDEFGIS`. Letter O renders as grey `0`. So the letters are a pure
  deterministic tableau; **the 525 digits are the only free payload**.
- The 26 per-letter digit strings are in `clues/per_letter_digit_strings.txt` (O-group =
  `10219675314392290314` = the grey sequence).
- Colours (grey=O, blue=M/G, purple=N, else white letter+pink digit) are **deterministic from
  letter identity and carry no extra payload** (verified: all pink digits are one uniform hue
  ~296°, std 0.8° — no per-cell rainbow value).
- Post text (clues/post_2024-12-21.txt): "Today I wanted to do something special. I've been in
  Bitcoin for many years now. And I've loved it. I want to **have** you all the chance to win 0.02
  bitcoin ≈ $2,000.00 best of luck to you all. Everything for the private key can be found within
  this message. Address⬇️ showing proof of funds. 9vw04"

## Author hints (gist)
Everything is in the message (post+image) · "I don't really like rainbows" (repeated) + a
rainbow-TABLE image with a `#` on a plate + "utility of the repeated 🌈" + "a little math helps" ·
token `9vw04` appears **twice** in the WIF, shown as `******9vw04********************9vw04`
(two 5-grams, starts 25 apart) · "every word is a clue, look in the **mirror**" · "the small thing
everybody **overlooked**" · Daniel **Shanks / baby-step giant-step** "very important" BUT "just
your **Brian** [brain], no software" · "**spelling incorrect on purpose**" · "every Nth character /
fixed-interval **skip cipher**" · "the 0 is a **zero**, appears as is in the WIF" THEN "not taking
things at **face value** … even if technically not correct" (⇒ that 0 claim is misdirection;
practical de-mask is `0→o` giving `9vwo4`) · "1 person was really close".

## KILLED (exhaustively, EC/checksum-verified — do not repeat)
Across ALL passes, **not one base58check-valid WIF has ever emerged from the grid**, and `9vwo4`
is not constructible from consecutive cells. Specifically ruled out:
- Contiguous / skip-N (1..26) / mirror / row-rev / col-major / boustrophedon / diagonal reads,
  with case maps (0→o, lower V/W, lower-all, case-from-colour) and base58 filtering.
- **Per-pair single-char** streams (letter-OR-digit per pair by 11 rules × cases × orders).
- **Colour keep/drop** ("drop pink rainbow", keep letters + digit-colour subsets, + inverse).
- **Per-letter digit grouping** (Claude's angle): 26 strings read in ORDER/revORDER/A–Z/token-
  order; decimal→priv windows; digit→ORDER-index→WIF; matrix-column reads; round-robin interleave;
  reversed-concat; stride-25 and stride-26 reads. 0 hits.
- **Decimal digits → integer priv** (all orderings × skip × 76/77/78-digit windows). EC-checked.
- **~91-digit selection → base58-encode as 37/38/39-byte WIF payload** (K/L + checksum). 0 valid.
- **Hex-filter → 64-nibble priv.** **Hash route** (SHA/dSHA/SHA512/SHA3/BLAKE2b/HMAC/PBKDF2 over
  grid/colour/digit/grey/ORDER/post/token). **BSGS 1D/2D walks**, digit-as-stepsize self-indexing
  walks. **Mirror-glyph** (b↔d,p↔q). **Hue-sort / column-reindex**. **Digit-as-tableau-index**.
- **Mask-inject** forcing `9vwo4` twice into K/L 52-windows at gaps 15..35 with various fills.
- **Anchor test:** allowing each of 5 consecutive pairs to emit its letter OR digit (0→o),
  `9vwo4` appears NOWHERE; no two anchors 25 apart exist.

**Implication:** the WIF is NOT any selection/stride/walk/encoding of grid characters under the
transforms tried. Either the de-mask of the token is wrong, or the mechanism lives off the
grid-character axis. Compute is not the bottleneck — the specific *rule* is missing.

## Sharpest REMAINING untested angles (ranked) — need insight, not brute force
1. **The POST is the primary key source, grid is secondary.** "Everything for the private key can
   be found within **this message**" = the tweet text. The **deliberate misspellings/grammar**
   ("have you all the chance", "Brian"=brain, "look in the mirror") likely ARE the cipher. Read the
   post semantically: identify every intentional error, map each to a base58 char / position /
   mirror-letter, and assemble the 52-char WIF. The grid may only *validate* or supply the digits
   the post indexes. THIS is the least-explored modality and best matches "every word is a clue".
2. **Book/index cipher between post and grid.** Post word-lengths or letter positions pick grid
   cells (or the 26 per-letter strings pick post letters). Try: Nth word → Nth per-letter string →
   digit at that index; or post letters → ORDER index → grid column.
3. **Token de-mask is NOT 0→o.** Re-read "appears as is" + "not face value": maybe the repeated
   5-gram in the WIF is different chars entirely, or the `9vw04` is a *label/coordinate* (e.g.
   row 9? col/val v,w? 0,4 offsets) rather than literal WIF content. Reinterpret `9vw04` as
   instructions/coordinates into the grid, not as output characters.
3b. **"appears as is" could be literal**: a 51-char UNCOMPRESSED WIF (`5…`) — re-run selections
    targeting 51-char `5`-prefixed windows specifically with the token as literal `9vw04` (the
    uncompressed WIF of SOME keys can contain a `0`? No — base58 has no 0; so this reinforces
    that `9vw04` is a label/clue, per #3).
4. **Shanks BSGS as a real small-modulus computation "by hand".** The digits may define g, h in a
   small group where you solve g^x≡h via baby-step/giant-step; x (a handful of digits/number)
   plugs into the key. "A little math would help." Needs the right g,h,modulus from the post/grid.
5. **The address/pubkey hex indexes the grid** (self-referential selection): use the 40 hex of
   hash160 or the 66 of the pubkey as a per-step selector over the pair stream.

## Deliverable
Find the 52-char (or 51-char) selection/rule that produces the FIRST base58check-valid WIF, then
verify with check.py. Lead with angle #1 (post misspellings as cipher) — it's the biggest
unexplored lever and the author repeatedly points at the words, the mirror, and "not face value".
