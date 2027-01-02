# ek2 · enemyking chapter 02 (final, 2 Jan 12:40)
File: longform25/enemyking/shots_c02.py, 38 shots for 12 lines. No edits in ek_*.py or any other file.

## LEAD: RENDER THESE 13 SHOTS AGAIN
The render running now started at 12:28:13. My last edit is 12:31:51, so it draws the old version of:
c02_n2_04, n2_05, n2_06, n4_03, n5_01, n5_03, n6_03, n7_01, n7_02, n7_04, m1_01, b2_01, n8_03
A second `fk render` should find them by their source hash. I did not test that.

## Example
```bash
export FK_WORKERS=1; ulimit -v 1500000
longform25/pipeline/fk longform25/enemyking qa --shots c02_n7 --stride 1 --workers 1 --out /tmp/ek2qa
python3 longform25/pipeline/dupshots.py longform25/enemyking
```

## Fixed in this second session
- n7_01/02/04, m1, b2: Mum's head floated off her collar. A neck now joins them.
- n8_03: Mum in the door was about half size. Now the same scale as the sleeping boy.
- n5_01: empty roofs became the king's face, turning on the words "left" and "right", chin up.
- n2_04: scarf streams behind the runner, then winds round his own ankle (it was a tube over his chin).
- n2_05: the thin tree stands in front of the fat man, in its pot, off both faces.
- n2_06, n5_03: mixed skin tones. n4_03: no sliver of the boy at the edge. n6_03: he counts twice with his hands.

## Checked
- Motion QA, stride 1, on the final file: 38 shots, 3082 frames, 0 hits. dupshots: 351 shots, 0 repeated.
- All 38 shots seen in 3 frames beside their line. After the fixes the changed shots were seen again in 1 to 8 frames.
- Strips of 8 frames: n2_04, n3_01, n5_01. No new strips of the tag charge (n2_02) or the whips (n1_02).
- I ran up to three QA processes at once (1.5 GB cap each), not one: the session asked for parallel checks.

## Waivers (reasons in the file)
SEAT_MISSING n8_01 (sitting down) · HEAD_EDGE b1, n5_02 (king cropped on purpose, tilt enters from above)
FEET_OFF_FLOOR n4_01, b1 (throne dais), n8_03 (sleeper) · DEPTH_SCALE n8_03 (sleeper)

## Weak shots
- n8_01: Mum leans far forward, so sitting on the stair reads only half.
- n2_04: the scarf tangle lasts under a second. n3_01: the king falls upright, not backwards.
- b2: bite and crumbs only suggest a full mouth. n4_04: indoor wall behind a calendar that stood in the square.
- n1_05: bare planks and the line, no people.

## Not verified
- No playback, sound or render. The lace joins to c01 and c03 need a look: c02 draws its halves in screen pixels (TOP)
  because shots.play draws the kit lace under the world camera and left margins open. Other chapters may have that.
