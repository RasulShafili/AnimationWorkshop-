# lpA — lastplace c01 + c02 (shots_c01.py, shots_c02.py)
Continue from here after an interruption. Tick = still looked at + rendered + motion QA 0 + 4 frames checked.
- [x] Read rules, kit, reports
- [x] c01 rendered + 4 frames of each looked at: all 15; improved shots rendered and looked at again
- [x] c01 QA (stride 1, 0 open hits): n1a n1b n2 n3a n3b n4a n4b n4c n5a n5b n6a n6b n7
- [x] c02 (rendered, looked at, stride 1 QA 0 open hits): n1a n1b c1 o1 n2a n2b n3a n3b n4a n4b n4c n4d n5a n5b n5c n6 n7a n7b n9a n9b n9c r1 b1 r2 n10a n10b
- [x] QA 0 hits both chapters, sheets looked at
- [x] report lpA_REPORT.md
## Decisions
- c01 all 14 shots written, stills fixed (13:45). Render started in the background, log /tmp/lpa/r1.log.
- c01_n6: eyes first, hand second, so the hand comes on the words "somebody moves" (storyboard had it the other way round).
- c01_n7 split in 2 (Ben 2 m after the start | the boy crosses): Ben beside the line would contradict "98 metres to go".
- Clock insert: hand does NOT tremble (iron rule); Ben jogs on the stairs and looks up at it.
- Tool: /tmp/lpa/st.py OUT.jpg shot:u,u ... = grid of stills (may be gone after a restart; same as fk frames + a grid).
- c02 all 29 shots written, every shot seen on stills and corrected (14:05). Queue: /tmp/lpa/r2.log renders c02 after c01.
- Next: `fk . qa --stride 1 --shots c01 c02` → fix → `fk . sheet --shots c01 c02` → look at every page → report.
- c02_n4..n5: the boy's cap is an own drawing (cap()) because Ben straightens it; the coach fires a red cap pistol, its smoke is gunsmoke().
- c02_n6: Ben wears T-shirts here (blue, then yellow after the blink): the only shots where he is not in blue, the line asks for it.
- c02_n10 has a third beat first: Dad runs out to the siren ("But Dad's a firefighter").
- Rendered c02 so far (log r2.log): c1_01 n1_01 n5_03 n3_01 n6_02 n10_03 n9_02 n7_02 ... ; re-render queue log /tmp/lpa/r3.log.
- 14:04 c02 all 29 rendered and looked at (sheets). Improved after the look, re-render queued (/tmp/lpa/r5.log): o1_01, n5_02, n5_03, n7_01 (kit now in his arms, readable), n10_01 (Dad really runs out), n10_03 (revealed by the door).
- c01_n3: every runner now starts at HIS block and the pack stands at the same place in both race shots; Ben's stop moved to x 2060 (was a 1100 px jump back). c01_n1_02 pushes in on the dot. Re-render: r3.log, r4.log.
- Motion QA waivers with reason stand in both chapter files; c02 QA in batches /tmp/lpa/qa_a..f.log.
- 14:28 DONE: all re-renders, final QA and freshness check (`fk . stale --shots c01 c02` = 0 shots, 2 frames per shot).
