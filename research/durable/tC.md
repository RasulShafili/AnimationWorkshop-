- [x] Read rules and continuity
- [x] Rough c05, c08, c06 and inspect
- [x] Refine, motion QA and strips
- [x] Review each shot and report
Serial draft via filmkit core (draft.py hardcodes four workers and 2400px). Use action ids from kit.
[x] c05 drafted and viewed all 26. Correct arms, cap (new cast cap=True), ticket shadow, headroom. Temporary serial job iterator because fk forks even for --workers 1.
[x] c06 19 and c08 26 roughs inspected. c06_o1 uses timed mouth + planner insert, dialogue flag off both halves because picture lock forces all dialogue shots to span the whole line. c01 blocker cleared.
[x] c06 1–8 stride 1 clean.
[x] c06 9–16 and 18–19 stride 1. Reposition spanner elbow for 17.
[x] c05 14–26 all checked at stride 1, revised after-show chair, two dialogue crops clear, saw final JPGs + 7-frame strips.
[x] c06 17 clean. HEAD_EDGE on n4_01 and n5_02 for deliberate camera exits, EMPTY_EDGE on wheel reveal. No other waivers yet.
Two wrapper sessions reported 143 with QA children still completing; noticed overlapping retries, both summaries now finished. Using exec directly and polling until exit.
[x] c08 3–6, 8–9, 25–26 clean. 1,2,7,10 adjust floor, crowd, tow and Bell.
[x] c05 1,3,8,10,11 and c08 1–10,25,26 stride 1 clean. r1 needs turn to tail.
[x] c05 4; c08 14–18,20,21,23 stride 1 plus eyes. Need crowd shots, ticket 12, final c06 review.
[x] c05 2 clean. Noticed knuckles poking through in crowd angle, add pouch. Testing high hands for Ida.
[x] c06 reviewed all 19 JPGs with 7-frame strips. Widening mechanic fall and matching forearm lengths, retest 16,17.
[x] c05 9,13 audience clean, left foreground seat empty. Restore clapping neighbour for the contrast. Repeat group QA.
c08 No. auto balloon covers a gallery face. Position in gap below cheek and use core.speaking with actual VO.
[x] Final c06 1–19 including rechecked 16,17. c08 12 clean. C1-4 final crowd, D1-5 second sleeve.
[x] c08 24 custom balloon clear. Checked contacts and head shake.
[x] c08 13,19,22,24 clean at stride 1 with Bell reaching and hat trajectory adjusted.
[x] c08 11 initially clean. Add visible ticket on chair and two-hand insertion, then retest 11 and 13.
[x] Final c05 2,6. Ida overhead clap and second neighbour verified.
[x] c05 5 final crowd wide, 31 people. Full pass. C3 and D2 shell exit 143, waited for child motion QA summaries before continuing.
[x] c08 13 fixed-size ticket insertion and c05 7 Bell drip stride 1.
[x] c05 12 and 13 final. 9 one folded neighbour elbow at maximum opening. Set elbow anchors.
[x] Final c05 9 and c08 11. Waited for QA summaries despite wrapper 143. All groups at stride 1.
- [x] c05_n1_01 c05_n1_a1
- [x] c05_n1_02 c05_n1_a2
- [x] c05_n1_03 c05_n1_a3
- [x] c05_r1_01 c05_r1_a1
- [x] c05_n2_01 c05_n2_a1
- [x] c05_n2_02 c05_n2_a2
- [x] c05_n2_03 c05_n2_a3
- [x] c05_n3_01 c05_n3_a1
- [x] c05_n3_02 c05_n3_a2
- [x] c05_n4_01 c05_n4_a1
- [x] c05_n4_02 c05_n4_a2
- [x] c05_n4_03 c05_n4_a3
- [x] c05_n5_01 c05_n5_a1
- [x] c05_n5_02 c05_n5_a2
- [x] c05_r2_01 c05_r2_a1
- [x] c05_b1_01 c05_b1_a1
- [x] c05_r3_01 c05_r3_a1
- [x] c05_n6_01 c05_n6_a1
- [x] c05_n6_02 c05_n6_a2
- [x] c05_n7_01 c05_n7_a1
- [x] c05_n7_02 c05_n7_a2
- [x] c05_n8_01 c05_n8_a1
- [x] c05_n8_02 c05_n8_a2
- [x] c05_n8_03 c05_n8_a3
- [x] c05_n9_01 c05_n9_a1
- [x] c05_n9_02 c05_n9_a2
- [x] c06_n1_01 c06_n1_a1
- [x] c06_n1_02 c06_n1_a2
- [x] c06_o1_01 c06_o1_a1
- [x] c06_o1_02 c06_o1_a2
- [x] c06_b1_01 c06_b1_a1
- [x] c06_o2_01 c06_o2_a1
- [x] c06_n2_01 c06_n2_a1
- [x] c06_n2_02 c06_n2_a2
- [x] c06_n3_01 c06_n3_a1
- [x] c06_n3_02 c06_n3_a2
- [x] c06_n3_03 c06_n3_a3
- [x] c06_n4_01 c06_n4_a1
- [x] c06_n4_02 c06_n4_a2
- [x] c06_n5_01 c06_n5_a1
- [x] c06_n5_02 c06_n5_a2
- [x] c06_n5_03 c06_n5_a3
- [x] c06_n6_01 c06_n6_a1
- [x] c06_n6_02 c06_n6_a2
- [x] c06_n6_03 c06_n6_a3
- [x] c08_n1_01 c08_n1_a1
- [x] c08_n1_02 c08_n1_a2
- [x] c08_n2_01 c08_n2_a1
- [x] c08_n2_02 c08_n2_a2
- [x] c08_n2_03 c08_n2_a3
- [x] c08_n2_04 c08_n2_a4
- [x] c08_n3_01 c08_n3_a1
- [x] c08_n3_02 c08_n3_a2
- [x] c08_n3_03 c08_n3_a3
- [x] c08_n4_01 c08_n4_a1
- [x] c08_n5_01 c08_n5_a1
- [x] c08_n5_02 c08_n5_a2
- [x] c08_n5_03 c08_n5_a3
- [x] c08_n5_04 c08_n5_a4
- [x] c08_n6_01 c08_n6_a1
- [x] c08_n6_02 c08_n6_a2
- [x] c08_n7_01 c08_n7_a1
- [x] c08_n8_01 c08_n8_a1
- [x] c08_n8_02 c08_n8_a2
- [x] c08_n8_03 c08_n8_a3
- [x] c08_n9_01 c08_n9_a1
- [x] c08_n9_02 c08_n9_a2
- [x] c08_r1_01 c08_r1_a1
- [x] c08_b1_01 c08_b1_a1
- [x] c08_n10_01 c08_n10_a1
- [x] c08_n10_02 c08_n10_a2
