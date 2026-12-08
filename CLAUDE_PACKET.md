# Gem Finder — data packet for Claude (paste this whole file)

You asked for the grid chars, post text, and table.jpg description. Here they are, plus a verified continuous-stream dump you can work by hand. Still offline only; do not print a recovered WIF — just describe a selection rule to feed into local `check.py`.

## Post text (verbatim, 2024-12-21)

```
Today I wanted to do something special. I’ve been in Bitcoin for many years now. And I’ve loved it. I want to have you all the chance to win 0.02 bitcoin ≈ $2,000.00 best of luck to you all. Everything for the private key can be found within this message.

Address⬇️ showing proof of funds. 9vw04

bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v
```

## Address / WIF facts
- Address: `bc1qr5mssp6snmduqp9enx4dzmcxvk7qw83lceyy2v`
- hash160: `1d370807509edbc004b999aad16f0665bc071e3f`
- Compressed pubkey: `039d7ce87733444acfde33960964344d8201d2d92ccdad0f5045e40fdcf963475b` → WIF starts with **K or L**, 52 chars.
- Token mask shown later: `******9vw04********************9vw04` (starts 25 apart). Practical Base58 shape after 0→o: **`9vwo4` twice**.

## ORDER and continuous-stream proof
```
ORDER = TUVWYZROBMJKHLXQNPACDEFGIS   # length 26
```
Grid = 21 rows × 50 chars = 525 letter+digit **pairs**. Letter at pair index `i` (row-major) is exactly `ORDER[i mod 26]`. **Verified: 0 mismatches.** So letters are pure position; **digits are the payload**. Rows are 25 pairs long vs period 26 → same letter drifts one column left each row (diagonal).

## The 21 `chars` rows (each 50 chars: letter digit letter digit …)

```
T9U3V8W2Y0Z5R401B9M6J2K7H0L3X1Q5N8P7A4C9D3E6F2G8I7
S0T4U5V9W3Y6Z2R700B4M8J1K3H6L2X0Q4N9P1A5C7D8E2F6G3
I1S9T7U0V4W8Y5Z3R602B1M7J9K4H0L5X2Q8N3P6A1C4D7E9F5
G2I8S3T6U2V7W0Y4Z9R501B0M3J6K8H2L1X7Q9N4P0A2C5D3E8
F6G4I0S7T1U9V5W2Y8Z6R309B4M1J7K0H3L6X5Q2N8P1A9C4D2
E7F0G3I6S8T5U3V0W4Y7Z2R106B5M0J2K9H7L3X1Q4N8P6A3C1
D5E2F9G7I4S0T6U8V3W5Y1Z9R207B4M6J3K1H8L0X2Q5N9P7A4
C8D6E3F1G5I2S7T0U4V9W6Y3Z1R805B2M7J0K6H3L9X4Q1N5P8
A2C7D4E0F6G8I3S1T5U2V7W9Y0Z4R603B1M8J5K2H7L4X0Q3N9
P6A1C5D8E2F7G4I9S6T3U0V5W2Y8Z7R401B3M0J6K9H2L5X1Q7
N4P0A8C3D6E5F1G2I7S9T8U4V0W3Y5Z2R604B1M7J3K0H5L2X9
Q6N1P8A2C4D7E3F9G5I0S6T1U5V2W8Y7Z4R003B9M6J2K1H4L7
X3Q0N5P8A1C6D2E4F7G9I3S8T5U0V2W6Y1Z4R709B3M5J0K2H6
L4X8Q1N3P7A5C2D9E6F0G4I7S1T3U8V5W2Y6Z0R402B6M9J3K7
H0L5X2Q1N4P8A3C6D5E9F7G2I0S4T8U1V3W5Y7Z9R602B4M1J5
K0H3L6X4Q8N2P7A0C3D6E2F9G5I1S7T4U8V0W2Y6Z3R509B2M4
J1K7H3L0X5Q6N8P1A9C4D2E7F3G6I0S5T1U4V8W2Y7Z6R300B9
M5J2K1H4L7X0Q3N6P8A2C1D5E9F4G7I3S6T0U2V5W8Y1Z4R703
B2M6J0K9H5L3X1Q4N8P7A0C2D6E3F1G5I9S4T7U5V2W0Y6Z3R8
01B4M2J7K3H0L6X5Q1N9P8A3C2D5E7F4G6I0S3T8U1V7W2Y5Z9
R604B0M3J1K2H7L4X0Q6N5P8A1C9D3E6F2G5I7S4T0U3V2W8Y6
```

Note row 19 starts with `01…` — the letter cell for O is rendered as grey digit `0`, then its paired digit `1`. Treat that letter as **O**.

## Per-letter digit strings (group the 525 digits by their letter; ORDER sequence)
Verified counts: T,U,V,W,Y = 21 each; the other 21 letters = 20 each. Total 525.

```
T: 947615605381538410780
U: 350293842045081842513
V: 894750397502253085272
W: 238024569238625228028
Y: 065487130857167671656
Z: 52396291472440936439
R: 47653128646074653786
O: 10219675314392290314
B: 94104542131936429240
M: 68731067807659145623
J: 21967230563203512071
K: 73480916290127071932
H: 06023783725460334507
L: 32516309452745607364
X: 10275124019382450150
Q: 54892451376011863416
N: 89348895941534286895
P: 71601678608878718788
A: 45129342182153092031
C: 97454187534626341229
D: 38732564867295625653
E: 62987230253469279376
F: 26560916719707934142
G: 83243758425942567565
I: 71806423970370103907
S: 09378071696814756434
```

(Grey O-pair stream from earlier notes was both cells of O-pairs concatenated as `0`+digit; the O line above is **digit cells only**.)

## table.jpg (description)
A 3D table whose whole surface and legs are a smooth **left→right rainbow gradient** (red → orange → yellow → green → cyan → blue → violet). Centered on the tabletop: a white dinner plate with a large black **`#`** in the middle. White background, no other text. Author framing: "rainbow table" + `#` plate; "utility of the repeated hints 🌈"; "a little bit of understanding with math would be helpful."

## Your own prior points to pursue (keep using them)
1. Token `9vwo4` cannot be 5 consecutive cells (grid alternates L/D) — must be a selection (per-letter digits, same-letter diagonals, digit-as-index, etc.).
2. Spacing 25 between token starts ↔ 25-vs-26 row/period offset: cells 25 pairs apart are one row down, one column left; letters differ by exactly one ORDER step.
3. Info budget: WIF payload ≈ 38 bytes ≈ 91 decimal digits out of 525 → selection rule, not full dump.
4. Prefer rules doable by brain + post (author: no software / "Brian").

## Deliverable back to us
A concrete selection that yields a 52-char K/L candidate (or a short list of candidates), especially ones that place `9vwo4` twice. We will run them through local `check.py`. Do not invent checksum-passing WIFs — only state the selection rule and the resulting character string(s).
