# lqB report: visual QA + fix round, Last Place c03 + c04
Ready: shots_c03.py, shots_c04.py (52 shots). Findings: lqB_findings.md. Voices, timing, lines.py untouched. No audio, assemble or package.

    cd longform25/lastplace && ulimit -v 1500000
    ../pipeline/fk . render --workers 1 --shots c03_n4      # any changed shot
    ../pipeline/fk . qa --shots c03_n4 --stride 1 --workers 1

All 52 shots: motion QA stride 1 = 0 hits in the latest run of each shot (run in parts, cut neighbours included; waivers below).
`fk stale` = 0 of 52 (2 samples per shot); all 4,054 frames 3669-7722 present and not empty.

| # | finding | result | frames looked at after the fix |
|---|---|---|---|
| 1 L1 | sack race: empty stands, bare close-up | fixed: crowd in the stand, 7 at the fence, o1 with rivals and Ben | 3669-3854, 4170, 4240 |
| 2 | swimmers stood in the air | fixed: crouch, head-first dive, hang over the water | 4281-4328 |
| 3 L2 | cleaner before blank glass | fixed: offices, soap, squeegee, "9"; camera pulls out to the street | 4329-4418 |
| 4 L2 | Ben tiny with a flat mattress | fixed: closer, striped mattress, onlookers, NORTH TOWER | 4419-4466 |
| 5 L3 | same headless shoe framing twice | fixed: melting soles then face + fountain; n11_02 he runs past the pair | 5754-5867, 6099-6169 |
| 6 L4 | Ben on bare red ground | fixed: collapsed on the finish line, thumb, stand, rivals, Omar | 6795, 6807 |
| 7 L5 | bicycle rider cut off | fixed: rider whole, wheel stops at the edge | 7086-7133 |
| 8 L6 | dark hall | fixed: still lamp light on the wall | 5186-5753 |
| 9 | bows gone after the snap | fixed | 4110 |
| 10 | ribbon board on the front door | fixed: wall over the stairs, Ben pins number 41 | 4590, 4676 |
| 11 | crude baby, shocked mouth | fixed: laughing baby, waves | 6654-6749 |
| 12 | sign stand changed height | fixed: same stand in all hill shots | 6840, 7030, 7690 |
| 13 | puddle mirrored an absent sign | fixed: reflection removed, sign lies face down behind Dot | 7086-7529 |
| 14 | pigeon had a black ball for an eye | fixed in c03/c04 only (see below) | 5110, 6440 |
| 15-17 | map without Ben, juggler, class without reaction | fixed | 3909, 3953, 3980, 4750 |
| 18-19 | leap onto the fountain, giant bow | fixed: lower arc, socks in the air, lace runs into both shoes | 5902-6098 |
| 20-22 | mime, sandwich, repeated pigeon shot | fixed | 6292-6490 |
| 23 | mother looked like a man | fixed: X487 | 6560-6856 |
| 24 | empty crash shot, bell like an emoji | fixed: bell, cap, dust; the first frames are still quiet | 7134-7189 |
| 25-26 | same two-shot three times, headless letter shot | fixed | 7344-7529 |
| 27 | Ben's kneel looks short | NOT fixed (rig pose) | 7240 |
| 28 | feet slide out beside the pigeon | fixed | 5160 |
| new | white mailbox flag painted over faces on the hill | fixed in c04 | 6840, 7132 |

## Additive edits in shared files (old default unchanged)
- lp_kit.pigeon(eye=True) and extra=dict(eye=True) on `square`: correct eye. oval() has a smallest radius of .1, so the default eye covers the head.
- lp_places hill: extra=dict(flags_behind=True). LEAD: other chapters with a pigeon or people on the hill (c05, c08) should set both and look.
- lp_kit.prop: sandwich state "bite", pram state "laugh" (pass t for the wave).

## Differences from the storyboard
- c04_n8: no sign in the puddle; Ben looks past Dot at the forgotten sign. c04_n2_02: he bends to the pigeon with the sandwich.

## Weak or not verified
- Seen as stills only (4 per shot, first and last frame at the cuts, proofs), no continuous playback, no sound.
- Swimmers dive in profile, across their lanes, because the rig has no dive away from the camera.
- c03_n2_02 (dog, tram) and c03_n4_04 stay plain. The wet eyes of Rosie (c03_n9_01) are subtle at phone size.
- c04_n8_02: the sign lies face down, so its text cannot be read there.
- Waived in the chapter file: HEAD_EDGE in c03_n10_01 (camera tilts from soles to face), FEET_OFF_FLOOR for people behind the track.
- NOTES.md of the film was not edited (not in my file list); the two set switches above should be noted there.
- My last `fk stale` started 6 workers by default for 32 s; pass --workers 1 when helpers share the machine.
