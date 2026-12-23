# hvqA handoff for Claude
Ready for lead review. 24 changed shots, 1,414 rendered frames. No audio or assembly.
Changed longform25/heavier/shots_c01.py, shots_c02.py and hv_gorge.py.
Only c01_twelve opts into car(rear_rail=True). Other callers retain the old default.
Logs in research/durable/hvqA.md and hvqA_findings.md.

From longform25/heavier, the chapter loader picks up both files.
    export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1; ulimit -v 1500000
    ../pipeline/fk . qa --shots c01_n3_03 c02_r1_01 c02_b2_01 --workers 1 --stride 1
    ../pipeline/fk . stale --shots c01 c02 --workers 1 --samples 2

Finding | status | frame range sampled | change and residual weakness
1 | fixed | 0–80, 20–27 consecutive | Ben visible before 1.5 s. HEAD_EDGE waived for intentional entry 23–24.
2 | fixed | 129–343, 207–214 consecutive | Heavy lids, dry question, slow chewing. Bite partly masks mouth.
3 | fixed | 344–431 | ×100 isolated and legible at 320 px. Existing intentional macro waiver.
4 | fixed | 964–1033, 995–1002 consecutive | Solid chair with impact strokes. Tap implied, chair stays planted.
5 | fixed | 1134–1181 | Mom yawns in close-up. Night scrubs retained.
6 | fixed | 1230–1669, 1414–1421 consecutive | New shared pavement. Second jump follows first closely.
7 | fixed | 1489–1669 | Granny points, wide load, close reply. Bubble overlaps cello neck, face clear.
8 | fixed | 2970–3114, 3073–3080 consecutive | Direct singles, hopeful Rosie and sad eyes over smile. Hall established during letter.
9 | fixed | 2813–2969, 2935–2942 consecutive | Same sheet folds and tucks away. Pickup and opening still elided.
10 | fixed | 288–343 | Compare with adjacent football players. Their leaning stance limits height comparison.
11 | fixed | 674–721 including full-size original 692 | Interior divider covers back-row cutoff in this shot only.

Ran fk . render --no-overview --shots with explicit IDs, fk . qa --shots --stride 1 --workers 1 and stale above.
Zero unwaived hits after render. No c01/c02 IDs pending. Used explicit IDs because global --pending included other helpers' work.
Stale sampled two frames per shot, all 49 clean. Reviewed custom PIL JPG pairs at first, thirds and last with words.
Reviewed changed shots and neighbours again. Full-size spot checks 151, 692 and 1418. Eight-frame strips sampled
fast beats, including wipes, jump, plate, post, fold, smile and crack. Full-size and fast-motion coverage was selective.
Frame and audio_cfg both cue the first false fine. No listening check. No graphite in c02 before Omar writes in c03.
