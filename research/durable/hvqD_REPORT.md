# hvqD | Heavier c07 second review
Scope: shots_c07.py, hv_gorge.py (optional chest and slots, checked c08 and gorge tests for callers), hvqD.md, hvqD_findings.md and this report.
20 distinct shots rendered. One worker. Existing timing, script and sound untouched.
Example from longform25/heavier
    ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    ../pipeline/fk . qa --shots c07 --stride 1 --workers 1
    ../pipeline/fk . sheet --shots c07

Findings in hvqD_findings.md. Ranges below identify sampled shots, not playback.
1 fixed 13631–13924,15113–15199. Incoming cable behind pullers, grips at chest. Omar visible for 79 frames. TOWN1/TOWN6 offscreen sprite scale waived after full-size 13906.
2 fixed 13733–13780. Three separated coats and hooked umbrellas. Short 48-frame beat.
3 fixed 13781–13845. Close tail view with staggered runners. No scarf gag.
4 fixed 13173–13252. Closer gaze down then to viewer. Background snow and gentle push remain.
5 fixed 13253–13310,14132–14258. Desperate open mouths, tears, breath on confession. Close breaks wide at 13293.
6 fixed 14949–15112. Smaller smiling Ben in close then group rise. Brock already on rope from n10.
7 fixed 15422–15582,15668–16075. Haze, larger faces, dry response, tighter hug. Kept aligned lengths, including 2.1 s r3 and wide balance finish.
8 fixed 15313–15421. One walker across window and bridge. Door post briefly occludes her.
9 fixed 14799–14852,15200–15261. Deeper dip, matching return. Metre is illustrative.
10 not fixed 15583–15667. Ben's hands naturally hidden by table. Rosie's hand and fourth plate visible.
11 fixed 16072–16079. Restored original outgoing camera and clear end frame for c08 wipe. Verified both sides.
12 fixed r2 and n17. Pulled Ben inside frame and replaced the window translation with real walk cycles.

Commands and limits
- Inspected via shell, PIL JPEG sheets, filmkit.core.render_frame and fk . render --no-overview --shots with full IDs, FK_WORKERS=1.
- Inspected four samples including endpoints per shot, 53 shots and their words, motion strips, both chapter boundaries and selected native frames. Rechecked changed shots and neighbours.
- Used fk . qa --stride 1 --workers 1 --shots with explicit c07 IDs because the shared --pending queue also holds other helpers' shots.
- Second DEPTH_SCALE waiver n16_01 15126–15195 concerns the same cached sprite pair. Checked 15126 at native size.
- No continuous playback, audio check, assembly, package, or changes to c08. Did not independently re-QA all unchanged shots.
- Final groups all exited 0, zero unwaived hits across 20 changed shots (385 + 555 + 682 QA samples including neighbours). No c07 pending. Refreshed nine pages via fk . sheet --shots c07 and checked selected rows.
