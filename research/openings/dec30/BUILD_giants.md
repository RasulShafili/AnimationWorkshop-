# BUILD giants — opening pictures and cuts (2026-12-30)
SHOTS: c01_n1_01 c02_n1_02 c02_n1_03 c02_n3_01 c02_n5_02 c02_n5_03 c03_n2_03

## Pictures (all six of B, plus c02_n1_03)
- c01_n1_01: frame 0 shows the matchbox bed, the whole watch face at five and Ben with his feet; then a slow push in on him.
- c02_n1_02: Ben walks in, looks up, steps onto the planks at 3.5-4.4 s ("climb" is at 3.73), walks to the marks.
- c02_n1_03 (NOT in the review): Ben was missing on the step. After cut 1 its first 1.1 s follows his climb, so he now stands there.
- c02_n3_01: Mom behind the table slides the open lunchbox in (0-.75 s), her hand stays on it, she looks at Ben. No scissors.
- c02_n5_02/03: one geometry for both shots, so the cut between them is seamless. Ben on the table, blunt end in both hands, tip in a red
  spot in the skin. On .36 s (the "popa" sound) it comes out, he hops back, camera jerks out. Before, he held the sharp end.
- c03_n2_03: starts close, Ben eye to eye with Rosie; on "Not without a ladder" the camera pulls back to the stepladder.
- New helpers in giants/gi_kit.py: camera_keys (keyframed camera), stepladder.

## Waivers (shots_c02/c03)
- Dropped: FEET_OFF_FLOOR c02_n5_02 + c02_n5_03, CUT_SIZE c02_n5_03, HEAD_EDGE c02_n1_02.
- New: FEET_OFF_FLOOR c03_n2_03 (he stands on the drawn stepladder). The step up and the hop back are flagged _mq_air in the pose.

## Cuts: giants/recut.json (old one = recut_old.json), exactly the review's blocks, 17 + 2 picture entries
551.5 -> 536.8 s from the source timeline (the old recut already dropped the first 27 frames). No edge inside a word, no picture piece under 20 frames.
1. "...You climb onto the little step in front of it. | One finger taller than last year! Dad's a terrible..."
2. "...When somebody has a splinter, they call you. | Rosie hates it. So you've got a trick..."
3. "...But the next morning, you want to see them big. | You walk for two hours. The trees get smaller."
4. "...as big as trees, you get a bit strong. | Omar's mom asks you to move a chair..."
Tight starts: One .01 s, Rosie .03 s, You .03 s after the edge (recut.py fades BEFORE the edge, so they stay whole).

## Checked
- pipeline/draft.py ran without errors on all 7 (before the last small fix of c02_n3_01 and the splinter tip); own frames and strips looked at.
- Motion QA (motionqa_run directly, stride 1, output in /tmp) on the 7 shots and their neighbours: 0 hits in the final state.

## Left / not verified
- NOT rendered: out/frames still holds the old pictures. Order: render the 7 shots, full qa, then recut.py.
- Not listened: joint 1 (tune stops, one chalk sound gone) and joint 4 (first note of the c03_n1 tune).
- Cut 2 holds one still picture (Ben on the rope) for .57 s.
- c02_n3_01: only Mom's left hand is visible, the right one is behind the box. The 45 sandwich pieces lie there from frame 0, as before.
- c03_n2_03: Rosie's hair is cropped at the top in the close part (meant).
