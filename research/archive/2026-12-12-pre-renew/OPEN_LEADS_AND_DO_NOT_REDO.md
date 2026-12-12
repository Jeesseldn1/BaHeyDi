# OPEN LEADS / WHAT NOT TO REDO

## Do NOT redo
- Do not redo any HYP-084…106 family (see KILLS_LIST_084-104.md, which now includes 105 and 106) or the earlier wall (HYP-001…083). Re-parameterising them has negative expected value.
- Do not chase lag 28/29 as a cipher or BSGS channel. HYP-106: k=3 diagonal consistency 0.379 vs 0.323±0.010 (z=+5.4); 62% of cells deviate; tape, mirror, and deviations contain no anchor; 12 intermediates and 2,000,000 EC checks miss. Report: `research/results/hyp106_lag_generator_REPORT.md`. Keep the no-repeat-within-3 rule and the weak bias as constraints only.
- Do not generalize grey `3VW48` +6. HYP-105: that window is the m=6 grey at pair-flat 137, not flat 111; +6 mod 10 on all three digits; 835 variants, best score 1 = shuffle max; 144 oracle checks, 0 hits. Report: `research/results/hyp105_grey_nudge_REPORT.md`.
- Natural 9vw04 NEVER emerges from grey / Brian / mirror / drop-N streams (natural_token = 0). The old “grey #5 +6 = the single 9VW04” line joined two greys and is not a lead.
- "contains_92404" (decimal digit run 92404 in an emitted string) almost never fires; b36 % 92404 == 0 never fired.
- Accidental b36 % 525 == 111 / == 221 collisions (13, 9, 87, 4 …) are chance noise — do not chase them.
- Do NOT hand-paste 9vw04 ×2 into a mask (mask-fill HYP-079/080/084/088) — forced anchors proved nothing.
- Do not re-run character-stream index / zip / word-int / pure-constant-arithmetic / phase×anchor / MITM recipes of 12g–12l.
- Grid-only control (091–096) and announcement-as-control BSGS (097) are closed.

## What is still genuinely open (unspecified, not tested because no concrete definition exists)
- The real cell → symbol / selection map (the one unexplained step).
- Untested artifact hold-list: HYP-011 ("21,000,001" post), HYP-012 (curve art secp256k1 vs P-256), HYP-013, HYP-014 (block 138,725) — low prior.
- A different kind of lead than character streams / constants: e.g. how the author's media (Dec 8–12 photos/art/GIF "I sent it like that for a reason", rainbow.mp4, shanks.jpg, table.jpg) encode a worked example. See clues index.
- Author reply asking for a worked example / plain-words answer on whether '0' lives in final WIF or intermediate (see earlier_wall/STATE_2026-12-11.md §4). Contacting anyone needs the user's explicit approval.
- Independent second-reader audit of the grid transcription (prior audit: 0 mismatches).

No claim of probability is made. No solution exists.
