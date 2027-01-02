# ek1 REPORT: enemyking chapter c01 (hook), 2 Jan 2027
READY: longform25/enemyking/shots_c01.py, 38 shots for 11 lines (84 s), all cues on words. Not rendered (your job).
- fk qa on all 38 shots, in 4 runs: 0 hits, with written waivers (bottom of the file): walking straight at the lens,
  tilts/pull-outs/whip that start close or pass a head, Bertram on his stand. dupshots: no c01 row.
- First 30 s: 14 cuts (28 a minute). Longest shot 4.4 s (n5_a5, the crown rule).
- Camera, first 30 s: 28 % strong, 69 % gentle, 3 % nearly still; whole chapter 32 % strong. This is my own calculation from
  the camera path, NOT tools/camera_meter.py: that needs a video. Run it on the render.
- Sheets, 3 frames per shot with the line: out/sheets/ek1_final_1.jpg, ek1_final_2.jpg.

## Changes in shared files (additive)
1. ek_placesA.py: new stages `ek_bridge_redlow` and `ek_bridge_whitelow`: the same views along the bridge with the eye at .78 m.
   The king stands against the sky. Old keys unchanged. Example:
       S('ek_bridge_redlow+match',V(1190,705,1400),paint,push=1.09,live=dict(crowd='red',mist=.5))
       # inside paint(f): f.on('BEN',(985,1068),'idle',1,view='back');  f.on('RUFUS',(1300,1000),'approach',-1)
       # feet y 930..1070; horizon y 760; people 2 m tall at y 1000 are about 615 plate px
2. ek_placesA.py sprite(): motion QA recording is paused while a crowd person is drawn into its own off-screen sheet. Before,
   they were logged at the sheet's corner and gave false POP/FEET_OFF_FLOOR/ELBOW hits for everybody who uses +match.
   Consequence: QA does NOT judge painted crowds person by person. Look at them by eye. Picture unchanged.

## Different from the storyboard
- n1: 6 shots instead of 4: boots beside your open lace, and the iron crown as its own calm close-up between two strong moves.
- n1 last shot: grown men hide behind you (camera pulls out), not only legs.
- n5: a wooden sign RULE 1 and Bertram upright while a man bends for him. n7: sign RULE 2 (TAGGED = NEW COAT).
- Rufus' boots are brown as in the cast, so they are brown in the helmet view too (storyboard said red).
- In the crouch his brows are sad/kind, not angry.

## Weak shots, honestly
- n6_a1 (crown and ruler) is close to n5_a5 (crown rule): same kit drawing, 4 s apart. First candidate for a better idea.
- n5_a2 (river, duck): calm, people small. n8_a3: the bridge is small in the picture.
- n7_a5 (empty chair): plain room, one face; works only for its 2 s.
- n6_a2: the helmets sit in front of the mouths; "biting" reads as "hiding behind".
- o1/b1: bubbles sit on the speaker's own chest, tail at the chin; the text runs in two phrases.

## Not verified
- No render, no sound. Movement was judged from strips of n1_a1, n1 running shot, n2_a1, n2_a2, n4_a1, n4_a2 (4 to 8 frames
  spread over the shot, not neighbouring frames) and from QA at stride 2. The n1 running shot was checked again after its last
  timing change: one runner crosses in front of you for a moment at about 80 %, then you are free again.
- The lace change c01 to c02 was seen only on the c01 side.
