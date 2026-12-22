# lpD: chapters c07, c08 (shots_c07.py, shots_c08.py)
- [x] read docs + kit
- [x] c07 stills
- [x] c08 stills
- [x] render + motion QA 0 + 4-frame look at every shot
- [x] report lpD_REPORT.md
Decisions:
- lp_crowd.seen(): people outside the picture are not drawn (0 px difference, 4.6 s -> 0.8 s per stand frame). lp_sets_arena: board BEN 2 m.
- 14:1x c07: all 45 shots drafted + looked at as stills (shots_c07.py + new helper lp_duo.py). Next: motion QA, render, 4-frame look; then c08.
- preview tool of this run: /tmp/lpD/pv.py (own chapters only; may be gone).
- 14:12 c08 drafted (21 shots) + stills looked at; QA waivers with reasons at the end of both files. Rendering c08, c07 (logs /tmp/lpD/r8.log, r7a.log, r7b.log); final QA stride 2 in /tmp/lpD/qf_*.log. NEXT: `fk . sheet --shots c08`, look, fix, re-render, tick, report.
- [x] c08: all 21 shots rendered, QA stride 2 clean or waived, 4 frames of each looked at (n1_01, n3_02, n4_02, n6_01 fixed + rendered again).
- c07: render in 2 halves (r7a, r7b); r3 bubble was on the stiff man -> two-shot with a held camera; medal stays on in cower (n5_03, n5_04, n6_01). These 4 are rendered again in r7c.
- 14:50 DONE: c07 49 + c08 21 shots rendered, stale 0/70, QA 0 with waivers, report written.
