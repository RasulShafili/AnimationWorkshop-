# nlqA: independent visual QA of c01 and c02 (No Look), 2026-12-22
All 38 shots looked at (4 frames each, plus neighbours of the fast beats). 25 findings: 6 MUST, 16 SHOULD, 3 MINOR.
Full table with frames: research/durable/nlqA_findings.md. Edited: shots_c01.py, shots_c02.py, two optional extras in nl_places_home.py.

| # | Shot | Result |
|---|---|---|
| 1 | c01_n3_02 | cake bursts when the feet are in the tiers, not on the topper |
| 2 | c01_n3_01 | striped canvas, first eye out by the word "eyes", then the second; her fingers hold the edge |
| 3 | c02_n3_01/02 | the rules are played: Ben hovers, an eye / red lamp / cat opens, he drops; the dog doesn't matter |
| 4 | c02_n3_01 | side camera on its tripod, lens to Ben, lamp goes red |
| 5 | c02_n4_03 | real chairs, a back wall (windows, pictures, coats), looser rows, mixed faces, no closed eyes |
| 6 | c02_n7_01 | little Rosie smiles and holds the mask from the start, puts it on at "put on" |
| 7 | c02_n5_01 | camera pulls back, BIRD BOY and a chalk boy with wings appear on the board |
| 8 | c02_o1_01 | starts at Omar and the ladder, pulls up to the roof; two loose groups |
| 9 | c02_n2_01 | Ben tells, Omar smiles, fist bump on "best friend" |
| 10 | c02_n2_02/03 | both fists visible in the grip, Omar laughs |
| 11 | c02_n1_02 | his hands pull the curtains |
| 12 | c02_n1_03 | walks towards the edge |
| 13 | c02_n6_01 | keeps walking past the flappers |
| 14 | c02_n6_02 | closer; uneven splat that runs |
| 15 | c02_n7_03 | pair 1.75 times bigger, leaning into the flight, shadow on the lawn |
| 16 | c02_n8_01 | felt pen in her hand, face higher in the frame |
| 17 | c02_n8_02 | real butterflies (extra wings=True) |
| 18 | c02_b1_01 | calm face, better framing |
| 19 | c02_n9_01 | poster stands on two stakes |
| 20 | c02_n4_01 | push in to little Ben |
| 21 | c02_n5b_01 | whole spire first, then the bag; swallows, a gust turns the vane |
| 22-25 | c01_n6_01, n1_01, n4_02, c02_r1_01 | roof push-in, livelier first second, closer table, no firefly on the face |

## Reuse
    ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1
    python3 research/durable/nlqA_tools/preview.py longform25/nolook /tmp/a.jpg 3 c02_n3_01:2,46,90 c02_n4_01
Shows frames of the current code in about a second, without a render, and prints watcher warnings.
"Ben hovers until an eye opens" = bob(s, x, y, [(time,"down"),(time,"up")]) in shots_c02.py.
extra no_flies=((x0,y0,x1,y1),..) keeps fireflies off faces; extra wings=True = butterflies for closer cameras (garden).

## Not my files, for the lead
- audio_cfg "fridge": splat sound at .44 s, the picture bursts at .56 s.
- "people_count" and "cat_count" now have three landings (about .4 s after People, Cameras, Cats): a small thud would help. "two_spoons" splat still hits at 1.07 s.

## Checked
Motion QA at stride 1, 38 shots: 0 hits. New waivers with reasons: SLIDE_NO_STEPS canvas (feet below the frame),
HEAD_EDGE short_ladder (Ben enters during the tilt), ELBOW_BACKWARD pine_arc (pair is drawn turned).
All 27 changed shots rendered; afterwards I looked at 2 to 5 rendered frames of each and both sides of every cut touched.
One middle frame of all 38 shots drawn again and compared with the disk: same picture. Watcher check (q.no_watchers) on all 552 frames of the seven flight shots: 0 hits.
`fk render --dry-run` still lists c01/c02 as "code changed" because it does not compare pictures.

## Not verified, still weak
- Not seen in motion with sound; I looked at still frames only.
- c02_n7_03: seen from above, the pair still shows faces like a side view.
- c02_n4_01: Ben still covers the end of "I can sing" on the board.
- c02_n4_03: the front kids are not the same children as the backs one cut before.
- c02_n2_01 to n2_02: Omar's eyes are closed, then open again at the cut (the line starts a new memory).
- c01_n4_01 and c02_n6_01 use the same corridor and the same six people.
