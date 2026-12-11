# @GemfinderOfX timeline audit — 2026-12-11

Scope: every public post by user id `1478800308889395208` (handle GemfinderOfX; was IrrationalLibs in Jan 2025) that could carry puzzle meaning, plus the parents/replies that give author replies their meaning. Read-only audit via X MCP public reads (~45 calls). **No EC runs, no hypotheses run, no secrets.** Raw API pages (public data) are in `research/audit_2026-12-11/*.json`.

## Counts

| Measure | Value |
|---|---|
| Author posts scanned (unique ids, all windows below) | **520** (44 are plain RTs; the large majority are Solana meme-coin / politics chatter) |
| Author posts inside the puzzle thread (`conversation_id:1870319691295764655 from:GemfinderOfX`) | **31** (root + 30 replies) |
| …already filed in repo before this audit (clues/sources, NOTES, close_solver_search) | 22 |
| …newly filed or enriched now | 9 (7 substantive files + 2 trivial in the minor-replies inventory) |
| Author puzzle-adjacent standalone posts, Dec 2026 | 6 (`good headway`, rainbow diagram, privatekeys.pw, block 138,725, `Art this is art.`, `21,000,001`) — all previously logged in NOTES; three only as NOTES lines (now source files for the first two) |
| Author reply posts in Dec 8–9 2026 threads | 5 (mouthwash×2, canvitis, Alcyone×2) — now in source files |

Windows enumerated: 2024-12-01 → 2025-03-01 (full paging Dec 21 → Jan 14; Jan 21–22 paged; Jan 14–21 and Feb 2025 onward via thread-scoped + keyword search), 2025-03 → 2026-06 (thread-scoped search + keyword + originals-only paging back to 2026-02-11), 2026-06-24 → 2026-12-11 (full paging), 2026-09-01 → 2026-11-08 returns **zero** posts (account quiet in the search index).
**Limit:** originals (non-replies) between 2024-12-01 and 2026-02-11 were not paged exhaustively; thread-scoped and keyword searches found nothing puzzle-related there, and the author's memecoin volume is very high, so a stray unlabeled puzzle original is possible but unlikely.

## Overlooked / under-logged (new source files)

| Item | Permalink | Why it matters |
|---|---|---|
| **Misattributed Dec 8 reply** | https://x.com/i/status/2130427801325154716 | "Rainbow table my friend 😊" replies to mouthwash_eth's **Q1** (is the `0` in the *final* WIF or an *intermediate* representation; is `******9vw04…9vw04` a positional template or example), **not** to the post-text-vs-address question (that is Q2, answered by "Wouldn't be much of a puzzle if I said so, you got it a few people are so so close", 2130463673206616566). NOTES had them fused. File: `clues/sources/gemfinderofx-2026-12-08-2130391382930112544.md`. Interpretation lead only: the author's one reply about zero/mask-as-template was the rainbow table. |
| Jan 5 2025 GIF reply (never downloaded) | https://x.com/i/status/1875977923926372683 | GIF of multicoloured candies falling into a mouth (rainbow/"taste the rainbow" style) sent to @ape_reunionn 18 min before the logged `WIF` reply; parent deleted. Joins the author's rainbow-GIF replies (Nov 16, Nov 27, Mar 1 2026). Saved `clues/newclue/audit_2026-12-11/…mp4` (sha256 `6ffd4e17…`). |
| "$2000 is a lot. So no help. But I like your number sequence…" | https://x.com/i/status/1875739419355050448 | Author reply 7 min after "small thing everybody has overlooked"; parent deleted; some commenter posted a *number sequence* the author liked. Unrecoverable from public data. |
| "Your getting very very close" | https://x.com/i/status/1875410147432132678 | Existed only inside close_solver_search.md; now a source file. Same-minute pair with "look in the mirror". |
| "He's close ngl 😂" + RT of puzzle + Jan 13 hint burst | https://x.com/i/status/1878632322008010994 | Timeline fact: reaction → re-promotion RT (1878634183385666013) → hints → "last hint", all within 11 min. |
| Mar 1 2026 lead-in | https://x.com/i/status/2027935170003931610 | The "Every Nth character" clue was a reward for canvitis's persistence ("Give us a sign! Challenge 9vw04"), not a scheduled drop. |
| Nov 27 BINGO GIF reply context | https://x.com/i/status/2126384850781475133 | It answers solver1998's *zero / lowercase-in-WIF* question — a non-verbal answer to the zero tension. Media already in repo (`clues/nov27.mp4`). |
| Dec 8 diagram thread (Alcyone_x) | https://x.com/i/status/2130463478624473333 | The privatekeys.pw link was the author's answer to "is this real / wallet addy?" i.e. a proof-of-funds link, matching the HYP-013 negative. |
| Launch-night promos | https://x.com/i/status/1870322206443725218 | Only repeat posts of the same single announcement; no second image. |

## Already covered (no change)

Original post 1870319691295764655; Dec 22 "don't really like rainbows"; Jan 1 "all clues in post"; Jan 2 mask; Jan 4 mirror + "don't like rainbows"; Jan 5 "small thing"; Jan 5 "WIF"; Jan 6 two image replies; Jan 9 "just your Brian"; Jan 13 hints + "last hint, spelling"; Feb 13 2026 "Bitcoin is still there"; Mar 1 "Every Nth"; Nov 16 rainbow GIF / "Yes" / zero; Nov 21 "1 person really close"; Nov 24 table image + "utility of the repeated hints 🌈"; Dec 8 diagram image; Dec 9 privatekeys, block 138,725, Art, 21,000,001 (user-ruled noise where noted).

## Unrelated noise (checked, not filed as clues)

- 2026-11-30 "I'm a dying breed…" (2127289821093904490): quote + screenshot of a surname-rarity page. Unrelated.
- 2026-12-05 "Bitcoin is under attack…" and 2026-12-09 quantum quote (2130680002459099240): opinion posts; quantum quote is a news repost, no puzzle content.
- 2026-07-07 "There is another gem finder…" (2074540727653314593): 0.4 s meme GIF in a meme-coin reply (@G3MALERT) — the word "gem finder" here is crypto-trading slang, not the puzzle; parent deleted.
- 2026-02-12 "I just managed to brute force a bitcoin private key…" (2021827663070216649): sits in a $soluna meme-coin shilling run ("join my community" 30 min later), no follow-up thread — engagement bait, not puzzle material.
- 2024-12-12 "More than 2 years ago I made the biggest decision of going all into bitcoin…" (1867257605351256456): personal Bitcoin-history post with an image, nine days before launch; background only.
- Everything else (memecoin shills, politics, RTs).

## Third-party replies worth knowing (not author)

- @Barbara94386867 (2026-12-04/07) says hints were deleted and the profile keeps changing its name. Name change is confirmed (IrrationalLibs → GemfinderOfX). Deleted *parents* confirmed (Ramorin 1874861789537865860, 1875975539150008450, 1875738504552182044). No deleted **author** hint is recoverable.
- @MrPopTom (2026-12-09) claims the address never spent so the pubkey is not exposed. **Wrong for our oracle**: privatekeys.pw says the pubkey `039d7ce8…` was exposed by spends before Nov 28 2024; the repo's offline target is correct.
- @nossAAposta (2026-12-02): "(correct hidden column) SIGFEDCAPNQXLHKJMBORZYWVUT" — a solver already stated the full 26-letter hidden-column string (= reversed ORDER). Consistent with our ORDER/omitted-string model.

## Does anything change the stall?

**No.** Nothing new is a method clue. The only substantive correction is the Q1/Q2 attribution of the Dec 8 replies (it shifts the "rainbow table" reply from "target of lookup" to "answer about zero/intermediate vs final WIF/mask-as-template"). That is an interpretation input for the next hypothesis session, not a testable artifact by itself. No new HYP id is created; wait for a new author artifact.
