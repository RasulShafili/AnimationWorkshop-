# bg4
- [x] Read brief and inspect kit
- [x] Rough c04 and c05, inspect every shot
- [x] Improve weakest third and match opening
- [x] Motion QA and visual sheets, motion strips
- [x] Report
Opening is scaffold. Provisional frozen view wide. Draft in-process for RAM. Use set round_l for Ben.
c04 rough inspected 27 rows. Fix split n9, lifted duck box, chase obstruction, tray grip, brim, chewing and bubble.
c05 all 30 rough rows seen. Fix positional receipt flag (new vs rotation), repeated tear, raised arms, background collision, coin size. Mirror c01 V(936,745,1760) and c02 left hand.
QA via filmkit main, jobs.run serial generator. fk workers 1 creates a fork per batch and re-bakes crowds. QA outputs isolated /tmp/bg4*. Cache-miss KID surface POP/seat false positives. Reframed favours and chase.
- [x] QA c04_n1_a1–3 n2_a1–2 n3_a1–3 n4_a1 z1_a1 b1_a1 z2_a1 n5_a1–2. Cold ear needs elbow correction.
- [x] QA c04_n4_a2 n6_a2–3 n7_a3. Opening changed to (1170,745,1760) pan -351. Updated mirror and final bite.
- [x] QA c04_n6_a1 o1_a1 n7_a1–2 n8_a2 n9_a1–2. n8 elbow needs retest.
- [x] QA c05_n1_a1 a3 a4. n1_a2 adjusted tilt.
- [x] QA c05_k1_a1–2 n2_a1–2. Surface KID13 vs sweater in n1 documented. Testing front-facing torso on bite.
- [x] QA c04_n8_a1 a3 c05_n1_a2 n3_a1–3. 618 frames zero hits.
- [x] QA c05_n4_a1–3 b1_a1. 435 frames zero hits.
- [x] QA c05_n5_a2–3 g1_a1 n6_a1–2. Swap green aisle pupil for contrast with Brock.
- [x] QA c05_n7_a2 a6 n8_a1–3. Raised hidden hand behind coat, purple aisle student.
- [x] QA c05_n5_a1 n7_a1–6 n8_a4 after fixes. 508 frames exit 0.
All 58 inspected on 1200-wide sheets; 27 six-neighbour strips inspected. Saw early signature, stiff lacing, Otis path continuity, hand near brim. Refine and recheck affected shots. New c05_n8 pocket insert before count.
Final recheck
- [x] c04_n1_a1 [x] c04_n1_a2 [x] c04_n1_a3
- [x] c04_n2_a1 [x] c04_n2_a2
- [x] c04_n3_a1 [x] c04_n3_a2 [x] c04_n3_a3
- [x] c04_n4_a1 [x] c04_n4_a2
- [x] c04_z1_a1 [x] c04_b1_a1 [x] c04_z2_a1
- [x] c04_n5_a1 [x] c04_n5_a2
- [x] c04_n6_a1 [x] c04_n6_a2 [x] c04_n6_a3 [x] c04_o1_a1
- [x] c04_n7_a1 [x] c04_n7_a2 [x] c04_n7_a3
- [x] c04_n8_a1 [x] c04_n8_a2 [x] c04_n8_a3
- [x] c04_n9_a1 [x] c04_n9_a2
- [x] c05_n1_a1 [x] c05_n1_a2 [x] c05_n1_a3 [x] c05_n1_a4
- [x] c05_k1_a1 [x] c05_k1_a2 [x] c05_n2_a1 [x] c05_n2_a2
- [x] c05_n3_a1 [x] c05_n3_a2 [x] c05_n3_a3
- [x] c05_n4_a1 [x] c05_n4_a2 [x] c05_n4_a3 [x] c05_b1_a1
- [x] c05_n5_a1 [x] c05_n5_a2 [x] c05_n5_a3 [x] c05_g1_a1
- [x] c05_n6_a1 [x] c05_n6_a2
- [x] c05_n7_a1 [x] c05_n7_a2 [x] c05_n7_a3 [x] c05_n7_a4 [x] c05_n7_a5 [x] c05_n7_a6
- [x] c05_n8_a1 [x] c05_n8_a2 [x] c05_n8_a3 [x] c05_n8_a4
fk ... qa --shots c04_n6_01 c04_n7_01 c05_n4_02 --stride 1 --workers 1 exit 0. Reduced first window push to cap combined zoom.
Last altered pages 4-41, 4-42, 4-43, 5-51, 5-52 reviewed. New strips seen. All action checks done. Running full serial regression in ten small groups.
Final QA 0–4: 27 c04 shots, all exit 0. No shared files changed.
Final QA 5–9: 31 c05 shots, all exit 0. Logs /tmp/bg4done0–9. Local review only.
