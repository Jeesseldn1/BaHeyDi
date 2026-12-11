# Research ask — new derivation mechanism only

## Artifact (fixed)
- Public challenge grid: 21 rows × 25 letter-digit pairs. Letters are a Cayley/Vigenère table over ORDER = `TUVWYZROBMJKHLXQNPACDEFGIS` with letter(r, c) = ORDER[(c − r) mod 26] (0 mismatches). Omitted letter per row top→bottom: `SIGFEDCAPNQXLHKJMBORZ`.
- Colour: grey capital-O pairs; M/G blue; N lavender; other letters white; digits pink. Digit 0 slashed; letter O unslashed grey. Grey-O digit helix (20 vals, gap at row 18 whose omitted letter is O): `10219675314392290314`.
- Token `9vw04`: author says the `0` is a zero and “appears as is” in the answer string, and separately “not taking things at face value.” Keep ASCII `0` in every intermediate; do not silently rewrite as `o`/`O`.
- 36-char mask with the five token characters twice (gap 25 between blocks in the published illustration).
- Published compressed witness implies a standard compressed WIF answer (Base58Check, len 52, K/L). Base58 excludes `0OIl`. So “appears as is” must describe an **intermediate** string/salt, not the final Base58 WIF.

## Hint families (interpretive)
Brian→brain/passphrase; rainbow / table+`#` → lookup or filter; Shanks→dual stride (not ECDLP on the pubkey); every-Nth; mirror; deliberate misspellings.

## Exhausted — do NOT resuggest
1. Colour×dimension-skip / baby-giant windows (~70k) — 0 Base58Check-valid strings.
2. Post / hint every-Nth; post-id/date metadata strides — 0.
3. ~50k author-literal passphrases × common hashes + alt encodings on a shortlist — 0 pubkey matches.
4. Mask→52 fill from trusted streams (20k) — 0 checksum-valid.
5. Five “0 as is” literal readings (grey-hash, ORDER index, int(token), len-36, mask ASCII) — 0.
6. **H1 Shanks permute of 525 pairs then SHA256(`9vw04|`∥S):**
   - strides 23/9: structurally defective (gcd(9,525)=3 → only 505 cells).
   - corrected 23/1 covering all 525 (pairs/letters/digits, fwd/rev, ±prefix, sha/dsha) — 0 pubkey matches. **H1 family retired.**
7. H2 Cayley uint16be serialization ±prefix — 0. H3 omitted-letter row argsort — 0.
8. Artifact links: grey-O×omitted zips; misspelling constructions; mask gap-25 anchors into other streams; tiny lookup maps (`9vw04`→`98204` / `92304`) — 394 EC, 0.
9. Cayley “rainbow walk” via first-hit letter→digit maps and ORDER[(idx+digit) mod 26] next-key — 600 EC, 0. **Collapsed to a row-0 26-map; fixed points at letters with digit 0. That walk form is exhausted.** (A digit→next-row / next-occurrence walk may still be distinct; do not revive first-hit walks.)
10. Digit→next-row / next-col / next-occurrence walks and token-as-row-indices (rows 9,2,3,0,4): 300 EC, 0. Walk families stopped.
11. Expert P1 Fisher–Yates helix permutation of the 20 non-O omitted letters (desc + asc FY, fwd/rev, sha/dsha, ±pipe): 12 EC, 0.
12. Expert P2 rainbow-style hash reduction chain (X0=`9vw04`, 51/52/53 iters; BE/LE, letter-only, digit-only, `9vw04|` start): 15 EC, 0.
13. PBKDF2/BIP39-shaped KDF: 27 artifact-derived passwords (post file/paragraph, first sentence, chance clause + 3 corrections, Brian/brain, helix, omitted ±O, ORDER, mask, token combos, 6 author hint lines) × {PBKDF2-HMAC-SHA512 salt `9vw04` / `mnemonic` / `mnemonic9vw04` / `mnemonicGemFinder`; PBKDF2-HMAC-SHA256 salt `9vw04`; HMAC-SHA512 both key orders}, rounds 2048 (+1/4096 for top 5): 238 EC, 0.
14. Misspelling edit positions/op codes (Brian→brain incl. transpose reading; chance clause → 3 corrections; difflib + Levenshtein + span-level; phrase-local + post-global; word index 22) as BIP32 paths, non-hardened + hardened, + m and BIP44-shaped smoke, over 7 master seeds: 343 EC, 0.
15. Gate: archive specifies NO reduction function and NO finite lookup table (only table.jpg `#` plate + "utility of repeated 🌈" prose). Expert #2 (two-token rainbow chain endpoints) and #5 (reverse lookup direction) REJECTED, not run.
16. Expert #1 rainbow-lookup diagnostic over announcement fragments (paragraph, sentences, first-N, 50 words, word-groups 2..6, chance clause, token, mask, post lines; 289 unique) × {SHA256, dSHA256, SHA256(`9vw04|`+F), SHA256(F+`|9vw04`)}: HASH160/address/table-key/artifact-substring diagnostics 0 (only trivial address-line identity); 1155 EC, 0.
17. Expert #4 announcement positional streams (word lengths, first chars, last chars, `have`=word 22 anomaly index) × SHA256/dSHA256/`9vw04|`-prefixed: 21 EC, 0. Streams do not contain `9vw04` and do not explain the dual token. Expert #3 WIF wrapper: SKIP (no wrapper source/boundary; allowed ops can't expand 36→52).

18. Claude #1 hidden-row completion: rows 21–25 of the Cayley table (25 letters each) + one token char appended per row; all 120 assignments of `9`,`v`,`w`,`0`,`4` × 5 row rotations; SHA256/dSHA256 ± `9vw04|` prefix: 2400 EC, 0.
19. Claude #2 complete-permutation hash: π = omitted + `TUVWY` = `SIGFEDCAPNQXLHKJMBORZTUVWY` (π(i) = ORDER index 25−i for i≤20, then 0..4; 2×4-cycles + 9×2-cycles), inverse, cycle notation `(TSYE)(UIWF)(VG)(ZD)(RC)(OA)(BP)(MN)(JQ)(KX)(HL)` (+inverse), cycle-length multiset `22222222244`, π index list; each bare / +`9vw04` / +`|9vw04` / `9vw04|`+ ; SHA256/dSHA256: 72 EC, 0.
20. Claude #3 mask 36-slot skeleton: `SIGFED9vw04`+helix+`9vw04` and lead reversed `DEFGIS…`; SHA256/dSHA256 ± `9vw04|`; base36→int (186/185 bits) as 32-byte BE/LE scalar + SHA256/dSHA256 of those: 30 EC, 0.
21. Claude #4 base36 token: int(`9vw04`,36)=16604356; mod 21/25/26/525 = 13/6/2/181 single lookups (row/col/cell pairs, letters, digits, omitted letter, Cayley row/col/cell, ORDER letter) ± appended token; n bytes (min, 32-BE, 32-LE) and str(n), raw + SHA256/dSHA256 ± `9vw04|`: 138 EC, 0.
22. Claude #5 helix substitution table: 20 non-O omitted letters → helix digit, no collisions (O,T,U,V,W,Y unmapped); applied to first sentence, chance clause/sentence, Everything-sentence, paragraph, mask, token, Brian/brain pairs, chance phrase + corrections; unmapped dropped/kept, case-folded/exact; SHA256/dSHA256 ± `9vw04|`: 208 EC, 0.


23. Claude wildcard Base58Fill: 52/51-char windows over flat/colmaj/letters/digits/colour/nonpink/post streams (±rev); wildcards `{0,O,I,l}` with 1≤w≤3; WIF-prefix filter (K/L or 5); also zero-only wildcard variant + cheap w=1 any-prefix: **17,197,528 fills, 0 Base58Check-valid, 0 EC**. Soft dual-token filter unused (no checksum survivors). Policy shift: stop hunting literal ASCII `0` inside valid WIF.
24. Textbook rainbow chain R_i(h)=(int(SHA256(x_i))+i) mod n (secp256k1 order) — **distinct from item 12** (hash→grid-cell reduction). Starts: token/mask/address/helix/omitted/mask_nostars/post_para (±SHA256/intmodn/dSHA x0); L∈{20,21,25,26,36,52,525}; every x_i tested; colour-id offset variant (row-major white=0..purple=4) for L≤52: **10113 EC, 0**.

Public trackers still list the challenge unsolved.

## Structural fact
Grid extractions have never produced a Base58Check-valid WIF. Prefer **derived** 32-byte digests checked against the published compressed pubkey, with literal `0` retained in salts/inputs.

## What I need
Give **≤5 new, concrete, testable constructions** that are not above. For each: exact inputs, ordered transforms, output shape (32-byte digest vs other), how it satisfies “0 appears as is” **and** “not face value”, and a minimal check order.

Reject: ECDLP on the published pubkey; Shanks chalkboard OCR; any H1 stride variant; colour×skip; broad brainwallet wordlists; first-hit Cayley walks.

Prefer mechanisms that use **relationships between independent artifacts** (mask layout, grey-O helix, omitted column, misspellings, table+`#` as lookup with a non-first-hit stepping rule), not another serialization of the whole grid.
25. Media forensics (shanks.jpg, table.jpg, puzzle.jpg≡puzzle_orig≡tweet_media_fresh, face_value.jpg, rainbow.mp4 [60 frames], nov27.mp4≡nov27.gif): no EXIF/XMP/COM, 0 trailing bytes, no udta/meta atoms, LSB bit0/1 R/G/B row/col sweeps show no payload or file signatures, table plate shows only a black `#`, shanks is stock imgflip meme: **0 candidates, 0 EC.**
26. Pipeline sanity (planted WIF with 1–2 Base58-illegal wildcards → wildcard-fill checksum → EC vs planted pubkey; check.py k=2 round-trip): **PASS** — tooling can return a hit; earlier negatives are not tooling failures.
27. Spiral reading orders: CW/CCW × 4 corners × outside-in/inside-out (16) over 21×50 chars, 21×25 pairs (LD/DL), 21×25 letters, 21×25 digits; raw / grey-O slot→o / →O / Base58-filtered / string-reversed: 332 unique streams, 5,638 unique Base58 WIF-shaped windows, **0 Base58Check-valid; 696 EC, 0**.
28. Colour-code digit/bit streams (pair colour = letter-slot colour): special ternary grey0/blue1/lavender2 (80), default-kept quaternary +3 (525), per-pair and per-slot 5-colour codes, binary special/default; row/col-major, row/col serpentine, 16 spirals, ± reverse: 100 unique streams, 0 WIF-shaped windows; SHA/dSHA, decimal + base-2/3/4/5 int mod n, bits→32B: **480 EC, 0**. Row-major special ternary = (`0121`)×20.
29. Fixed-interval skip cipher (every Nth) over flat 1050-char / 525 letters-only / 525 digits-only streams, N=2..50 × all offsets × ±reverse: 7,644 streams, 5 Base58-shaped WIF windows, **0 checksum-valid; 72,504 EC, 0**. Hash scalars = SHA256/dSHA256 × {plain,`9vw04|`pre,`|9vw04`suf} × {big,little} mod n.
30. Fixed-geometry lattice walk (steps incl (1,+3),(1,+4),(1,±·),(0,±·),(·,0), wrap 21×25; starts 4 corners+center+row-0; letter/digit/ORDER-index streams ±rev): 1,680 streams, 62 WIF windows, **0 checksum-valid; 13,440 EC, 0**. Distinct from items 9–10 (fixed vector, not first-hit).
31. De-rainbow filter (drop blue/grey/lavender, keep white+pink) → brainwallet passphrase (letters/digits/LD, row/col-major ±rev; SHA/dSHA scalar over raw/lower/nospace/brain-pre/brain-suf + affix/endian + WIF scan): 12 streams, 8 WIF windows, **0 checksum-valid; 208 EC, 0**.
32. 9vw04-as-literal-zero dual embed: literal `9vw04`/`9vwO4` impossible in Base58 WIF (0/O excluded); base58-safe `9vwo4` embedded twice in K/L/5 skeletons, fill from base58 flat/letters/digits/helix + ≤3-char wildcard: **3,000,001 skeletons tested (capped), 0 checksum-valid, 0 EC**.
33. Mirror reads (hflip/vflip/180 of 21×50 chars + 21×25 letter/digit matrices; row/col-major + 16 spirals; letters/digits/interleaved; ±rev): 324 streams, 0 WIF windows, **0 checksum-valid; 768 EC, 0**.
34. Shallow rainbow chains (Wikipedia rainbow-table clue) depths L=1..6, distinct per-column reductions R_i — 18 starts (token, address, helix, 36-char mask, figure starts wikipedia/abcdefgh/passwd/`pass wd`/password, figure words rootroot/myname/linux23/secret/jimbo/bernie/zurich/culture/crypto) × {SHA256, dSHA256} × 5 reduction families [A (int+i) mod n →BE; B same →LE; C cyclic left byte-rotation of h by i; D hex-slice window from char i; E base58-slice 52-char window from i (WIF Base58Check + b58-int + ASCII BE/LE)]; every h_i and x_i tested BE/LE mod n: 180 chains, 4,536 raw / **4,176 unique EC, 0**; 216 WIF windows, **0 Base58Check-valid**. Self-test PASS (planted scalar in h and x, LE-encoded, planted WIF window). **UNTESTED → TESTED empty.** Reverse rainbow-table lookup direction still not run.

## HOLD — logged 2026-12-11 (partially lifted by user 2026-12-11)

35. Author post `21,000,001` — **HOLD** (user: likely joke). See HYP-011.
36. Author post `Art this is art.` + secp256k1 vs P-256 image — **HOLD** pending co-design. See HYP-012.
37. privatekeys.pw starting place — **TESTED as HYP-013** (item 40 below). Snapshot + image compare done.
38. Author post `Block 138,725 ifykyk` — **HOLD** pending co-design. See HYP-014.

## Tested 2026-12-11 — top-5 untested leads (user: run; full weekly budget authorized)

39. **HYP-010 reverse rainbow-table LOOKUP** (`tools/pass_hyp010_reverse_rainbow.py` → `clues/pass_hyp010_reverse_rainbow.json`): artifact plaintext space |X|=409 dedup; endpoint tables L=1..6 × {SHA256,dSHA256} × families A–E (24,540 endpoints); target hashes include HASH160/SHA256(pub)/SHA256(post)/page/token/mask/ORDER/helix/FEDCAP/UTXO strings (hex logged, public); reverse walks 6,720; table hits 510 regenerations; direct brainwallet over X included. **6,535 unique EC, 102 WIF checks (0 checksum-valid), 0 hits.** Self-test PASS. Distinct from items 12/24/34 (forward chains). **UNTESTED → TESTED empty.**

40. **HYP-013 privatekeys.pw page** (`tools/pass_hyp013_privatekeys_page.py` → `clues/pass_hyp013_privatekeys_page.json`): UTXO sats 2020760 / 1928356 / 92404 as int/BE/LE/SHA/dSHA/combos/xor/diff; 92404↔9vw04 translation maps; page hint strings; page image fetched (= local `puzzle.jpg` byte-identical). **234 unique EC, 0 hits.** **HOLD → TESTED empty.** Image adds no new grid.

41. **HYP-002 rainbow as ordered sequence** (`tools/pass_hyp002_rainbow_order.py` → `clues/pass_hyp002_rainbow_order.json`): 6 explicit colour-rank orders over {white,pink,blue,grey,purple}; rank-digit / row-reorder / rank-major / column-perm streams; author rainbow-ref inventory (1 emoji, 25 word hits in sources) → ORDER rotate × {1,2,3,5,7} and digit col-rotate. 58 streams. **152 unique EC, 22,518 WIF windows, 0 checksum hits.** Colour-filter already failed (items 1/28/31); this was the ordering reading. **open → TESTED empty.**

42. **HYP-006 mask geometry / 25-gap** (`tools/pass_hyp006_mask_geometry.py` → `clues/pass_hyp006_mask_geometry.json`): anchors 6 and 31 as pair-indices (note 31%25=6); stride-25; next-25; diagonals incl (1,+3)/(1,+4); mask overlay mappings trunc36/scale50/center; flat525 under */token; column residue selectors. 62 streams tested of 171 built. **232 unique EC, 3,509 WIF windows, 0 hits.** Not a repeat of mask-fill items 4/8/20. **role-open → TESTED empty for these coordinate readings.**

43. **HYP-001 lag 28/29 predictive** (`tools/pass_hyp001_lag_predictive.py` → `clues/pass_hyp001_lag_predictive.json` + rates in `research/results/lag_stats.json`): train rows 0..15 / test 16..20; equality + add-k mod 10 + letter-index models; LOO equality; keystream hashes from predictions/residuals. Best held-out acc ≈0.286 (equality on (1,+4)), only mildly above ~0.21 base — **mechanism reading weak/open, not promoted.** **16 unique EC from keystreams, 0 hits.** Rates remain verified structural fact.

44. **HYP-015 targeted forward chain** (`tools/pass_hyp015_targeted_chain.py` → `clues/pass_hyp015_targeted_chain.json`): ChatGPT-next. Seeds = HYP-010 artifact set X + per-letter digit helices (26) + helix concatenations (ORDER / ORDER[::-1] / alpha / omitted+YWVUT / FEDCAP-only; also as decimal-int bytes) + token/mask/ORDER/omitted/O-helix → **490 seeds**. Hops: SHA256, dSHA256, hash160, SHA1, MD5, RIPEMD160 (raw digest fed to next hop, **no reduction tables**), L≤8 → **23,520 digests** compared (full / first20 / last20) to **57 published-target values** (HASH160, pubkey, x-only, SHA256(pub), SHA256(puzzle.jpg), SHA256 of post/source texts). 32-byte digests also as scalars (BE/LE): **12,235 unique EC, 0 hits**. 0 non-tautological target matches (2 tautologies excluded: seeds contain the raw post/page text, so SHA256(seed)=target by construction). Self-test PASS (plants at hop 3 / dSHA hop 2 / hash160 hop 1, random negative, EC detector). **MISS.**
45. **HYP-016 zero as skip instruction** (`tools/pass_hyp016_zero_skip.py` → `clues/pass_hyp016_zero_skip.json`): 4 skip variants (digit 0 / grey-O / either / digit-0-not-O), row- and column-major, letters/digits/interleaved ± reverse = 48 streams; 51/52 WIF windows + SHA256/dSHA256 scalars (plain and token-prefixed/suffixed). 1903 WIF windows (473 Base58-legal, **0 checksum-valid**), **400 unique EC, 0 hits**. Distinct from Z1–Z4 (0 as glyph content/wildcard). Self-test PASS. **MISS.**
46. **HYP-017 bech32 pack + alignment** (`tools/pass_hyp017_bech32_pack.py` → `clues/pass_hyp017_bech32_pack.json`): address-alignment negative logged (9vw04/9vwo4/9vwO4 not in the 42-char address at any offset; alignments 6/12/31/37 = mssp6/nmduq/qw83l/eyy2v; mask36 ≠ address-minus-checksum, 0 non-star char matches). Token 5-bit values [5,12,14,15,21] packed (24 msb/lsb/pad variants) as scalar / WIF key; digit→Base58[d] (0→1) over 90 helix and zero-skipped digit streams, WIF windows + hash scalars. **706 unique EC, 0 hits, 0 checksum-valid windows from digit maps.** Self-test PASS. **MISS.**

**SOLUTION.txt:** absent / empty after items 39–46. Next round is joint clue-interpretation with the user (author-specific rule still unnamed).

## Tested 2026-12-11 — HYP-018 lag 28/29 as Cayley baby/giant strides

47. **HYP-018 lag-stride Cayley walk** (`tools/pass_hyp018_lag_cayley_walk.py` → `clues/pass_hyp018_lag_cayley_walk.json`): seeds `9vw04`, Brian, chance, mirror, Shanks, `SIGFEDCAPNQXLHKJMBORZ`; starts = first row-major hit of first seed letter + last looked-up cell after whole-seed first-hit (11 distinct start cells; Shanks last == first). Legal moves only baby=(1,+3), giant=(1,+4), wrap 21×25. Schedules alt baby/giant, alt giant/baby, all-baby, all-giant (controls); caps 32/64; digit trace incl. start digit. Optional lag-filter variant: stride valid iff digit(current)==digit(landing); prefer scheduled, else other, else stop. bare / `9vw04` / `9vw04|` × SHA256/dSHA256. **176 traces (88 unique strings), 528 unique EC, 0 hits.** Plain walks never freeze (fixed geometry; torus periods 525 / 1050). Filter walks all froze: trace lengths 1–3 (48 len 1, 8 len 2, 32 len 3), so filtered traces are 1–3 digit strings. Self-test PASS. Distinct from HYP-001 (predictive), item 30 (lattice stream collection from corners/center/row-0 with one constant vector), items 9–10 (first-hit / digit-driven). **MISS.** SOLUTION.txt absent.
