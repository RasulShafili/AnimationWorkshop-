Midnight c01 and c02 | mnqA
Edited longform25/midnight/shots_c01.py and shots_c02.py. Automatic chapter loader.
Logs in research/durable/mnqA.md and mnqA_findings.md. No shared edits.
Example from workspace root
    ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    cd longform25/midnight
    ../pipeline/fk . qa --stride 1 --workers 1 --shots c01 c02 --out /tmp/mnqa-recheck
Review ranges below are sampled, not continuous playback.
01 fixed c01_b1_01 203–259 | Spoon lowers and sock clears hair. Small inset.
02 fixed c01_n2_03 506–568 | Four illuminated corners make the missing seven readable.
03 fixed c01_n3_04 789–858 | Animated circle on Dec 1. Lower photo partly cropped on push.
04 fixed c01_n4_04 1003–1067 | Earlier lift. Checked 1030–34, original alignment was correct.
05 fixed c01_n5_01 1068–1157 | 12:00 digits clear. Faces small against the clock.
06 fixed c01_n5_02 1158–1219 | Staggered gasps. Some extra designs repeat across rows.
07 fixed c02_n1_03/b1_01 1356–1505, 1475–82 | Towel grip extends offscreen, palm clears eyes. Playback continuous.
08 fixed c02_n2_02 1604–1653, 1618–25 | Wrist comes up before frame 1620 towel cut.
09 fixed c02_n3_02 1710–1759 | Cube finishes with glint. Stylised strip wipe.
10 fixed c02_n8_01 2676–2782, 2699–2706, 2734–41 | Omar picks up ear and releases. Roll exaggerated.
11 fixed c02_n9_02 2965–3014, 2976–83 | Spray separates and fades into towel. Small at 320.
12 fixed c02_o1_02 3049–3086, 3062–69 | Detailed fingertip taps dot, briefly masks part of it.
13 fixed c02_n10_02 3163–3248, 3186–93 | Bathroom and lamp on tiles, swipe thumb. Symbolic previews.
Ran ../pipeline/fk . render --no-overview --shots with the 14 full IDs above in batches.
Used one-worker qa --shots --stride 1 --out /tmp/mnqa-* across all assigned shots.
Zero hits, no new waivers. c01 20 shots / 1221 QA frames. c02 15 / 968 and 18 / 1139.
Skipped global --pending because unrelated chapters share its queue.
Used Python/PIL JPG sheets with word cues, four samples each including endpoints,
three internal cuts, action strips and full-size crowd and milk frames 1199 and 2982.
Builder choices kept after review include direct glance, truck and boxes, class portrait,
uncupped whisper and porch arrival. Omar's first syllable overlaps both laughing.
859–906 uses KIT live promise_right for 1.6 s. Literal thumbnail pixel match unverified.
No mix, playback, assembly, package or global stale check. Shared kit changed during review.
