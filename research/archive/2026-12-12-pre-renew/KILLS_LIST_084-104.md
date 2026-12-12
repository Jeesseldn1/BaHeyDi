# KILLS LIST — HYP-084 … HYP-106 (all MISS, 0 oracle hits)
Total: every hypothesis below was tested offline against the oracle and rejected. SOLUTION.txt never existed.
Full registries: registry/. Full per-hyp reports: reports/<dir>/REPORT.md.

| HYP | One-line kill | EC (unique oracle checks) | Report (under research/intermediate_zero_2026-12-11/ ; copy in archive/reports/<dir>/REPORT.md) |
|---|---|---|---|
| 084 | Middle-20 passphrase hash (20 chars between the two 9vw04 anchors; structured fills, many hashes/KDFs) | 38,457 | middle20_hyp084/REPORT.md |
| 085 | sajowl 572-apart (11×52) spacing + stride 11/52 engines; natural token-pair@572 = 0 | 51,044 | spacing572_hyp085/REPORT.md |
| 086 | Mirror BSGS / drop-N / rotate / parallel tapes (g=304/221, baby −12, ROYGBIV); dual 9vw04@25 = 0 | 110,402 | mirror_bsgs_hyp086/REPORT.md |
| 087 | Expert 12c: OMITTED giant-step tape / grey-modulo column select / row-seam reflection; 92404 digit-run never fired | 100,801 | expert_omitted_hyp087/REPORT.md |
| 088 | Alphabet-map / checksum-append from pre-final string with literal 9vw04 → Base58; no oracle hit | ~180,000 (cap) | alphabet_map_hyp088/REPORT.md |
| 089 | Transposed gap, Option-B single checkpoint, continuous drop-N; natural 9vw04 = 0/2,353 | 188,902 | transpose_optionb_hyp089/REPORT.md |
| 090 | Mirrored grey-indexed pack / 36-char mask container / row-reversal 2nd window / int36±46202 | 181,277 | mirrored_pack_hyp090/REPORT.md |
| 091 | UTXO-conditioned modular packing (mod 92404 constraints, S vs mirror S'); no uniquely selective family | 54,471 | utxo_modular_hyp091/REPORT.md |
| 092 | 12e: Mirrored Brian → marker BSGS + rainbow segmentation; natural_token=0 over 840 streams | 128,630 | consult12e_hyp092/REPORT.md |
| 093/093b | Marker-as-CONTROL bounded BSGS (int36/92404/304/221 interval geometry), full coverage 102/102 seeds | 427,657 + 250,529 | marker_control_hyp093 , marker_control_hyp093b/REPORT.md |
| 094 | 12f two-scale traversal → meeting (modular meet + BSGS-meet) | 180,232 | two_scale_hyp094/REPORT.md |
| 095 | Marker-controlled permutation of grey schedule / traversal origin; C1 killed at selectivity gate | 13,971 | marker_perm_hyp095/REPORT.md |
| 096 | Omission-controlled coordinate system (OMITTED/drop-N/Brian as coordinates, mirror bijection) | 19,275 | omission_coord_hyp096/REPORT.md |
| 097 | Announcement plaintext JOINTLY with grey/ORDER/mirror; ann-control BSGS; row18⊂ann = False | 180,301 | announce_grid_hyp097/REPORT.md |
| 098 | Omission as delimiter between two texts (announcement vs grid); 840 killed at formatting-invariance gate | 25,977 | omission_delim_hyp098/REPORT.md |
| 099 | Expert 12g announcement-INDEXED-by-grey (emit-2/Brian/drop-4th), OMITTED-BSGS-ann seed, row18 seam: only 13 accidental b36%525==111; 92404 run 0 | 180,000 (cap) | expert_ann_index_hyp099/REPORT.md |
| 100 | Expert 12h announcement×grid INTERLEAVE/zip (phase-M, OMITTED blocks, mirror joint-pack): 9 accidental ≡221 mod 525; mod 92404 = 0 | 131,274 | ann_grid_interleave_hyp100/REPORT.md |
| 101 | Expert 12i word/token-level control ints (word lengths as strides, P=291 rotation, checksum XOR): gated 92404 = 0 | 167,551 | ann_word_strides_hyp101/REPORT.md |
| 102 | Expert 12j pure numeric-anchor arithmetic on 16604356 & 92404 (×304, ×25, mod-525 concat…); s4==s2 algebraically | 1,468 | const_bsgs_hyp102/REPORT.md |
| 103 | Expert 12k grid-phase × anchors (rotate by ΣM=72, row18 XOR pack, OMITTED ORDER limb-select) | 7,396 | grey_phase_anchor_hyp103/REPORT.md |
| 104 | Expert 12l MITM/dual-path (BSGS-Anchor-Collision-Mod525 exact collision i=j=11 diff 16511996; Anchor-Grey-XOR; pad-21) | 3,901 | mitm_anchor_hyp104/REPORT.md |
| 105 | Grey digit-nudge family across all 20 greys (835 variants). `3VW48` is the m=6 grey at (row 5, col 12), pair-flat 137, not flat 111. `3VW48`→`9VW04` is +6 mod 10 on all three digits. Best motif count 1 = shuffle max; gap-25 never | 144 | research/results/hyp105_grey_nudge_REPORT.md |
| 106 | Lag 28/29 generator. Rates reconfirmed (104/497, 105/496; (1,+3) 94/440, (1,+4) 88/420; within-row 1–3 = 0%). Best model digit(r,c)≈g(c−3r): consistency 0.379 vs 0.323±0.010 (z=+5.4); 326/525 cells deviate. Tape/mirror/deviations hold no anchor and no 64-hex or 51–52-char shape. 12 intermediates + 2,000,000 EC checks miss. Artifact, not a payload | 2,000,012 | research/results/hyp106_lag_generator_REPORT.md |

## Earlier wall (HYP-001 … HYP-083) — summary
- See earlier_wall/STATE_2026-12-11.md (what is proven / ruled out / open), earlier_wall/HYP-001_083_headings.md (one line per HYP), earlier_wall/GROK_EXPERT_STEP.md (do-not-repeat list), registry/*.
- Families: colour filters, de-rainbow/skip-N, rainbow chains (fwd/reverse/mixed), Cayley/digit-lag (28/29) walks, case rules R1–R4, legend procedures (select/transpose/recase), pair→symbol constraint solves, compaction/stride 22–26, grey pointer/VW-diagonal/cross-row window maps (HYP-049…067), mask-fill (079/080), non-mask Expert/Claude (081/082), fragment walk (083), 092+ consult families above.
- Digit lag 28/29 ≈ 21% vs 10% chance was real (HYP-001). HYP-106 (row above) explains it as a weak k=3 diagonal artifact plus the row-25 flatten and a no-repeat-within-3 rule. Do not chase it as a cipher.
- Key negative insight: with face-value letters/digits, no selection/stride/case/mirror/grey procedure naturally emits 9vw04.
