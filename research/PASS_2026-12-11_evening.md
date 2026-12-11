# PASS — 2026-12-11 evening (Asia/Singapore)

Gem Finder 9vw04 same-day hard push. Offline. No broadcast/push. `SOLUTION.txt` absent at end (a selftest plant from an auxiliary script was written then deleted; main pass never wrote a real hit).

Script: `research/scripts/pass_2026_12_11_evening.py`  
JSON: `research/legend_2026-12-11/pass_2026_12_11_evening.json`  
Oracle: `tools/check.py` / `common_gf.priv_matches` (plant control PASS).

## Author posts since Dec 8

Repo already archives them; nothing newer unfiled:

| Date (SGT) | Post | Status in repo |
|---|---|---|
| Dec 8–9 | “good headway”, “Rainbow table my friend” (answers mouthwash Q1), “so so close” (Q2) | logged; HYP-034 family closed |
| Dec 9 | privatekeys.pw link | HYP-013-adjacent; proof-of-funds |
| Dec 9 | Block 138,725 | HYP-014 hold / low prior |
| Dec 10 | “Art this is art.” (secp256k1 vs P-256) | **HYP-012 user-ruled unrelated** |
| Dec 11 09:10 | `21,000,001` | **HYP-011 user-ruled unrelated** |

No stop-and-escalate new method artifact. Proceeded with the four priority experiments.

## What ran

### 1. Digit-lag generator reverse
Fit LCG / affine / per-row AP / copy-shift / LFSR-style recurrence / row-seeded LCG to maximise `digit[r,c]` agreement; emit pred/residual/state streams → sha/dsha/Base58/WIF windows.

| Model | Best accuracy | Notes |
|---|---|---|
| Per-row AP `(s_r + k_r·c) mod 10` | **28.8%** | 2 free params/row → fits noise; not a global generator |
| Row-seeds mod10 | 26.1% | same caveat |
| Row LCG `(A·s+B)%M` with fitted seed/row | 27.2% (`A=11,B=15,M=256`) | fitted, not predictive |
| LFSR/recurrence | **21.2%** | best params `(p=28,q=29,a=0,b=1,c=0)` = **pure lag-29 copy** — rediscovers known HYP-001 signal, no stronger law |
| Global affine on index | <18% for almost all | chance is 10% |

**Negative:** no small LCG/LFSR/row-seed formula explains the digits well enough to act as a keystream source. The lag-28/29 equality remains a statistical bias (~21%), not a deterministic generator we can invert.

### 2. Missing-slot as WIF anchor
Missing letters `SIGFEDCAPNQXLHKJMBORZ` (and rev/lower/idx), paired with per-row digit end/start/sum/xor, XOR mixes `(idx^(d<<2))`, forced dual-`9vw04` WIF templates at offsets (6,31), sha/dsha seeds → compressed WIF.

- Streams tried: dozens (family `missing_slot`)
- Forced mask-shaped WIF strings: built for `5`/51 and `K`/`L`/52 from each stream
- **0** Base58Check-valid WIFs among forced fills (expected for non-key material)
- **0** address hits; no emitted real WIF from sha(missing…) contained `9vw04`

### 3. Two-token mask geometry — new formulas
Cell→symbol modes **not** in HYP-036’s failed `(d*26+I)%58` / `(I*10+d)%58`:

`xor`, `xor_shift` `(d<<2)^I`, `xor_shift2`, `xor_shift3`, `add_xor`, `nib`, `oi_minus_d`, `d_minus_oi`, `mul_xor`, `letter_if_b58_else_digit`

× filters: all, `d==r%10`, `d==c%10`, `d==(r+c)%10`, `d==(r-c)%10`, oi even/odd, d even, lag28 follower/exception, lag29 follower  
× read orders RM / RM-rev / CM  
+ forced dual-token WIF builds.

- **0** `9vw04` tokens in scanned streams (`tok=0`, `mask36=0`)
- **0** valid checksum WIFs, **0** hits

### 4. Shallow forward rainbow (Shanks-flavoured)
Plaintexts: missing, digits, ORDER, col0/24, lag followers, xor-cell stream, mask literal, token, address, pub.  
Salts: `9vw04`, `rainbow`, `Shanks`, `Brian`, `brain`, `WIF`, `gemfinder`, `BaHeyDi`, empty.  
Hashes: sha256, dsha256, sha512, md5, blake2b.  
Reduce → priv32 and WIF fills with tokens at gap-25 offsets `{1..10}` ∩ fit.  
Plus small BSGS-ish `(giant*4096+baby)` from grid ints / block 138725 / 21000001.

- Cap respected: **~46k unique EC checks**, **~191k** rainbow constructions, **~174k** WIF candidate strings
- **0** Base58Check-valid forced fills, **0** address/pubkey hits
- **0** real WIFs from hashed plains contained `9vw04`

### Extra (post-pass)
Lag-28/29 residual bitpacks, exception letter+digit strings, missing-idx∥digit bitpack → sha/dsha/raw. **0** hits. (Aux selftest briefly wrote planted key to `SOLUTION.txt`; removed; not a prize key.)

## Totals (main pass)

| Metric | Count |
|---|---|
| Unique EC checks | 46,452 |
| EC raw (pre-dedupe) | 50,388 |
| WIF candidate strings | 173,689 |
| WIF Base58Check-valid | 0 |
| Streams hashed/scanned | 377 |
| Rainbow constructions | 190,896 |
| Token `9vw04` sightings in streams | 0 |
| Mask-36 windows | 0 |
| Hits | **0** |

## Verdict

**MISS.** Cell→symbol wall still stands. Digit lag is still only a ~21% bias (HYP-001), not an invertible generator. Missing-column and XOR mask fills still cannot spell `9vw04` or checksum to the target.

## Next best open lead

1. **New author artifact** that defines the cell→symbol step (worked example on a few cells, or plain answer to “how many glyphs per WIF char” / mouthwash Q1 in words). Highest EV by far.
2. **HYP-001 mechanism** still open as *explanation*, but further fit-and-hash of the bias has negative EV after tonight’s LCG/LFSR/row-seed sweep.
3. Do **not** re-grind HYP-034..039, case rules, or Claude BSGS-map sole search without a new claim.
4. Same-day money: Phy (~800k sats) remains the other live prize if Gem Finder stays blocked on the map.
