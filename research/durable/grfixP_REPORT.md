Gull Rock • grfixP handoff
Ready in longform25/gullrock/gr_people.py and gr_things.py.
New review sheets in assets/grfixP_*.jpg. Earlier cast_* sheets predate this pass.
Use from gullrock with PYTHONPATH=../pipeline and a Cairo context c.

import gr_people as G, gr_things as T
G.K.draw(c, 'ARTHUR', 800, 960, G.pose('ARTHUR', t, emo='relieved'), t, 1)
T.gull(c, 480, 300, mode='fly', t=t)

Before → after
1 Arthur’s tiny commas → broad white locks lifted for speech, smaller eyes, white brows, fine creases.
2 Youthful faces → swept silver hair and stern eyes for Holt, rosy Elsie, white Judge brows, fine age lines on all three.
3 Finch’s orange beads → pointed temple locks and a curved forelock under the cap.
4 Boris’s side puffs → bald head, black beard around the animated mouth, reading glasses retained.
5 Brown jackets → matching mustard tunics and trousers, badge caps, brass buttons, belts and key rings.
6 Crossing wing polygons → separate curved wings rotating at the shoulders, far wing behind body.
7 Grey stack → fanned stamped envelopes with coloured borders. Lower layers grouped for readability.
  Boot shapes → overlapping folded socks. Two legs → four hooves. Sticks → toothed keys with open bows.
  Triangle → seeded strawberry and leaves. Both gr_town sites already call the same prop('jam') drawing.
8 Faint tears → pooled tears and tight lips for holding, closed eyes and smiling through tears for relieved.
  Also accepts 'holding tears back' and 'relieved, tears and smile'. Speech overrides the custom mouth.

Checks
Ran inline python3 -B Cairo renders with ulimit -v 1500000 and FK_WORKERS=2.
Inspected arthur, elders, finch, boris, guards, gull, props, tears and turn JPGs.
Arthur at 160 px, four expressions per 300 px tile row for five actors, eight wing phases.
126 front/back dry, wet and muddy draws completed. Turn sheet prompted clipping stray freckles and tears.
Systemctl access denied. Waited for grcast handoff and systemd cgroup removal before source edits.
longform25/pipeline/fk longform25/gullrock qa --pending --stride 1 returned 0 with no pending shots.
fk longform25/gullrock sheet produced 61 out/sheets JPGs on retry. First page showed only missing frames. Playback unverified.
At steep turns the far eye can be partly hidden by hair. Use frontal framing for both tears.
