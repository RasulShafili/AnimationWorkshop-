- [x] Read brief and references
- [x] Rough all c06 rows and inspect
- [x] Improve weakest third
- [x] Motion QA
- [x] Final sheets and strips
- [x] Report
Decision: specific sc5 c06 overrides template c01. Only shots_c06.py and sc5 logs.
Final timing files present. Draft frame routine in one process. n11b belongs to m2. Use existing sc_things and sc_cut. Wheel slows via integrated local clock.
48 rough shots inspected in /tmp/sc5*.jpg. Fix 0–2 impacts behind boards, 4/6 elbows, 8 wardrobe, 11 edge, 13 stairs, 19/44 actor crop, 30–31 timing, 36 shoulder contact, 37 family spacing, 43 missing surface, 47 wheel phase.
QA uses fk with a temporary serial jobs.run adapter under /tmp/sc5serial (same QA worker function, no fork), output /tmp/sc5qa. First 14 flagged Juno gaze, Milo gait. Inspected lastplace 04200 and IFNation motion_talk.
Weakest third reblocked. m2 three cuts now, total 49 shots. n8 cut on stick lift to remove root slide. n6 new sleeping neighbours. n10 mother carries baby.
Final check queue. n1 a1-4, b1, n2 a1-3, m1, n3 a1-3, n4 a1-4, n5 a1/a4, n6 a1/a2/a4, n8 a1/a2, n9 a1-4, j3, n10 a2, n11 a1/a2, m2 a1-3, n12 a1-3, n13 passed stride 1. Revised j1/j2 gaze, b2 bubble anchor, n10 family track. Remaining retest n5 a2/a3, n6 a3, n7, n8 a3.
All 49 actions covered with stride 1 by groups. All prior hits corrected or documented and retested. Last group 966 frames 0. Review pages 0..48 and 7-frame strips next.
Eight sheets seen. Retakes checked: j2 headroom, n8 close listening, n9 replace future note with gauges + cough marks + larger footprints, n12 change Juno to hero, tighter n13 hold. Running final serial QA in short batches.
- [x] n1 a1–4, j1 a1, b1 a1, j2 a1 | 553 frames, 0.
Batch command received SIGTERM after A. Resumed B onward from saved results.
- [x] n2 a1–3, m1 a1, n3 a1–3 | 695 frames, 0.
- [x] n4 a1–4, n5 a1–4 | 853 frames, 0.
- [x] n6 a1–4, n7 a1–3, n8 a1–3 | 1014 frames, 0.
- [x] n9 a1–4, j3 a1 | 587 frames, 0.
- [x] n10 a1–2, n11 a1–2, b2 a1 | 462 frames, 0.
- [x] m2 a1–3, n12 a1 | 354 frames, 0.
- [x] n12 a2–3, n13 a1 | 355 frames, 0.
All eight final groups exit 0. 4873 QA samples including cut neighbours.
Inspected all 49 rows at 3 samples and 31 seven-frame strips across 27 shots. No draft errors. Restoring complete review pages after retakes.
Report written. Review pages restored. All QA JSON render_errors empty. All helper commands finished.
