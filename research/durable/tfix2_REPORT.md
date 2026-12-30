# tfix2: tensec c07, lead's points
Edited only longform25/tensec/shots_c07.py. All cuts and cue words unchanged.
Sheet: research/night_dec30/look/tfix2.jpg (20 shots, 3 frames each).

- Done EFFORT FACE: n7_a2, a4, a5, a7, n8_a1, n10_a2, a3, a4, a6, a7. Clenched teeth, brows down, near eye half shut, red cheeks, sweat,
  tremble that grows as the number falls. n7_a2 from the moment he touches the wheel, n10_a2 from the catch. n8_a1: strain, then fright at Zero.
  n10_a7: strain until his hands leave the wheel at about a third of the shot, then calm, still red.
- Done n15_a1, n16_a3: gentler painful version, mouth in the picture. Shots are wider than before (570 instead of 381 plate px).
- Done n9_a1: medium shot, street stands still, wheel rolls and pushes Ben to the right, shoes skid with marks and dust.
- Done n4_a3: "10 STOP" near, "10 PUSH" far with two arrows back uphill, painted on the road, each part on its word.
- Done o2_a1, n3_a2: fists swing below the chest.
- Done n14_a1, o3_a1, n16_a1: Omar k .93 beside the crowd's .89 (he stands a little nearer). Cameras of n14 and o3 moved closer to keep him big.
- Also changed: n10_a1, same code, now frightened until he lets go. n9_a2 and n10_a5 only through the wheel's path.

## Use of the face
    pose = effort(f.T, k=.8, d=-1, lean=-.34)            # k 0..1 = how hard, a = alpha over the calm face
    P.brace(c, x, y, f.T, -1, 1, reach=reach, **pose)
    q.update(effort(f.T, .9, 1, pain=True, yaw=.40, roll=-.42))   # arm close-up

## Checks
fk qa --workers 1 --stride 1: 22 shots (the 20 on the sheet, n9_02, n10_05), last run 0 hits.
One new waiver: SLIDE_NO_STEPS c07_n9_01, he is pushed on purpose. Looked at 3 frames per changed shot, and at n9_a2, n10_a5, n12_a3, n16_a4.

## Not verified / seen but not touched
- No playback at full speed: tremble, sweat and the change of face at Zero are judged from stills only. No audio, no render.
- c07_n4_a4 (not on the list): Omar's running fist crosses his mouth in the middle of the shot, as it did in n3 and o2.
- c07_n12_a3 keeps the old tight frame, so his head is cut there. In n16_a4 his face is calm again right after the painful n16_a3.
- Ben is tiny in the wide shots n7_a6 and n10_a5: no effort face there.
