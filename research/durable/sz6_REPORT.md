sz6 | scared c08 | ready for lead render
Only film source edited was longform25/scared/shots_c08.py.
Progress and registry IDs are in research/durable/sz6.md and sz6_changed.txt.
All six c08 findings from svC_REPORT addressed across nine shots.
n4_03/04 keeper and ball meet in front of the goal line. Rebound continues during dance.
n2_01/02 Dole raises the fish from the counter on two hands and turns to offer it.
n8_01 and i1_01 reveal the dog through the opening and continue its steps across the cut.
Both parents move into position. Mother carries a folded throw behind the boy.
n9_01 opens the throw into Dad's hand before the lift. Removed old CUT_SIDE waiver.
n5_02 assigns all 20 fries to eight hands, including three delayed single pickups.
n6_04 lifts the right arm during the last 16 percent. Kept yellow door 7.
Use from workspace root
ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/scared frames 26205 27161 27249 --to /tmp/sz6
longform25/pipeline/fk longform25/scared qa --workers 1 --stride 1 --out /tmp/sz6/check --shots $(cat research/durable/sz6_changed.txt)
Ran fk frames and QA in groups, then combined stride 1. Exit 0, 775 frames, 9 shots, zero hits.
Used existing chapter waivers. No waivers added. Inspected large stills and six adjacent frames per shot.
Used filmkit.sheet.main with fresh temporary stills, three per shot, to avoid stale render frames.
Reviewed /tmp/sz6/c08_n2_01.jpg and /tmp/sz6/c08_n8_01.jpg against VISUAL_QA and registry.
The mother passes briefly behind the boy during Ivy's line. The dog crosses in front of Ivy's legs.
No full pending sweep across other helpers' chapters. No render, continuous playback or audio check.
Final encoded cut and sync remain unverified. No c08 findings left open.
