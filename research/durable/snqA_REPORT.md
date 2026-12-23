# Say No · c01 and c02 visual review
Use from the workspace root with FK_WORKERS=1 and ulimit -v 1500000
```
cd longform25/sayno
../pipeline/fk . stale --shots c01 c02
../pipeline/fk . qa --shots c01 c02 --stride 1
```
Local frame offsets at 30 fps. All 41 shots viewed at start, thirds and end, including the cut to c03.
1 Fixed c01_n2_01 0/16/31/47. Grip visible under the downwards glance.
2 Fixed c01_n2_02 0/34/67/94–101, n4_01 0/18/36/54. Plate tight at right, fully legible. Reverse favours faces.
3 Fixed c01_n3_02 0/16/31/47. One clear unused ring with crowd above.
4 Fixed c01_n5_01 0/23/46/49/69. Full-size contact check at 49. Fingers close to C.
5 Fixed c02_r1_01 0–7/19/38/57. Rosie visible throughout. Standard short tail points at her hairline.
6 Fixed c02_n2_02/03 0/16/31/47 and doors 5–12. Driver solo, wheels on road, Ben at kerb.
7 Fixed c02_n3_01 0–8/16/33/49. 1–11 fit. Folded arms naturally cover some numbers.
8 Fixed c02_n5_02 0/31/62/93. Canonical 407–412, continuous sleeve. Finger moves beside names.
9 Fixed c02_n7_03 0/24/48/58–65/72. Mia and the blank answer hold together before page turn.
10 Fixed c02_n8_01 0–7/20/41/61 and n8_02 0/26/39–46/53/79. Cake first enters on insert.
11 Not fixed c02_n6_01 0/23/47/70. Warning remains local. Later wall shots outside scope, sign continuity unverified.
12 Not fixed c02_n7_02 23–30. Ben leans over desk, chair stays put. Reads as a torso wobble.
13 Fixed c02_n6_01 0/23/47/70. Omar starts clear of lamp.
14 Fixed c02_n4_02 0–7/16/31/47. Band in fist from first frame.
15 Fixed c02_n2_03 40–47. Exhaust has feathered edges.
16 Fixed c02_n2_01 0/25/45/60/85/100. Varied poses and staggered refusals, pots clear. Ben briefly crosses classmates.
17 Fixed c02_n8_02 30/38/42/47/55/79. Fingers partly mask unlit digits on release. Flame and 17 clear together.

Final scoped stride 1 QA exited 0 for 41 shots, 2842 frames, zero hits. Stale checked 40 of 41, zero stale.
Used chapter selectors to avoid testing other helpers’ pending work. No audio or assembly checks.
Files changed across both sessions include shots_c01.py, shots_c02.py and snqA progress, findings and report.
Rendered changed shots with ../pipeline/fk . render --no-overview --shots <full shot ID> and reviewed local JPG sheets.
