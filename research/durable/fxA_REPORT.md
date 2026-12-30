# fxA — bodyguard c01–03
All 15 rvA repairs are in longform25/bodyguard/{shots_c01.py,shots_c02.py,shots_c03.py,bg_placesA.py}.
Progress in research/durable/fxA.md. No cue, shot count, audio or render changes.
Example from workspace root
    ulimit -v 1500000
    export FK_WORKERS=2
    longform25/pipeline/fk longform25/bodyguard qa --workers 1 --stride 1 --shots c02_n2_01 c02_n4_02 --out /tmp/fxaQA
1 done — c01_n2_01 removed the foreground shoulder from the whip.
2 done — all cafe banks gained 160 px above the original origin. Same seats. Checked 66 row/phase combinations across five moods for clear top margins.
3 done — c03_n8_03 and c03_n9_01 use the opening snow floor y=970. Extended the documented exterior floor waiver to both.
4 done — c02_n4_02 kids clear the path ahead with distance-matched steps in staggered rows.
5 done — c02_n2_01 Ben walks with the door and reaches the knob throughout.
6 done — c03_n10_01/03 and c03_t3_01 share foreshortened cloth within the tabletop.
7 done — c02_n2_02 lowered and centred the hand at the mouth.
8 done — c03_n4_02 smaller question mark centred in cloud.
9 done — c02_n3_01 chalk draws YES stroke by stroke. Hand-drawn letters approximate the later wall typeface.
10 done — c01_b1_01 and c03_t1_01/t2_01 reframed with bubbles on the right and tips by the speaking cheek.
11 done — c02_z2_01 moved bubble left and tip outside Zadie's cheek.
12 done — c01_b1_01 same round grasp through fork release.
13 done — c01_n1_02 planted boots by bench, tilt to glare, children lean away. First picture retained apart from cache repair.
14 done — c01_n6_01/02/03 two rows of 23 on light ice, matching retreat slots.
15 done — c03_n5_02 shadows mirrored left around each walker.
Review used pipeline/draft.py in memory with serial map and 1200 px layout because stock uses four processes and 2400 px.
Inspected three-frame drafts and eight-frame core.render_frame strips for motion. Temporary JPGs under /tmp/fxa*.
fk qa --shots --stride 1 --workers 1 in batches covered 40 shots, 3279 frames. No new hits found.
Cafe batch exited 1 with KID cache POP ×30 and SEAT_MISSING ×1 plus LOOKALIKE KID17/Brock at f4356.
Reproduced LOOKALIKE with the old cache dimensions in memory. Other batches exited 0.
Rerender the named shots plus crowd-visible bg_cafe views in c01 and c03_n3_01/02.
Shared cache also serves cafe stages in c04, c05, c06_n3_01 and c08_n4/n5/t1. Check for visible crowd when selecting later renders.
Later chapters were outside shot QA scope. No final video, audio or post-render sheets checked.
