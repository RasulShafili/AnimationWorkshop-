# ob2_lunchchef report
READY
- c01_1 redrawn: the headmaster does the worm side-on (chest up, wave to the hips, chest down with legs up). Dark cool brown
  jacket, white collar and shirt, striped tie that swings, two white cuffs, round ball hands. All of it shows on frame 27.
- c01_2: he is small on the same spot in front of the counter, and his wave carries on across the cut 74/75.
- c01_4 (with its close-up) and c09_4 use the same figure, so all worm shots match.
- c05_21, c10_15, c10_16, c11_17, c11_18: only his clothes changed (jacket colour, collar, striped tie instead of bow tie).
- Lengths and cues unchanged.
SHOTS WHOSE PICTURE CHANGES
c01_1 (c01_n1_01), c01_2 (c01_n1_02), c01_4 (c01_n1_04), c05_21 (c05_n5_03), c09_4 (c09_n2_02), c10_15 (c10_n4_01), c10_16 (c10_n4_02), c11_17 (c11_n6_01), c11_18 (c11_n6_02)
FILES: longform25/lunchchef/lc_kit.py (worm_man, WORM), lc_people.py (his clothes), shots_c01.py (surf, c01_2, one waiver), NOTES.md.
Originals from before this job: research/openings/dec30/lcfix/orig/.
USE
    f.put(1000, lambda c: surf(c, t, x, y, scale))   # shots_c01.py
    c.translate(x, floor_y); q.worm_man(c, beat)     # beat 0 chest up, .5 legs up
    python3 research/openings/dec30/lcfix/fr.py /abs/outdir tag 27 75   # single frames, writes nothing in out/
CHECKED
- Full size: frames 27, 36, 45, 55, 74, 75, 100, 222. Two arms, two legs, nothing cut off. With the chest down the far arm is
  behind the chest and only its hand shows. The other shots were looked at in one contact sheet, one or two frames each.
- Numbers over 4 waves: always the same 12 parts, no jump; the fastest is the shoe in the leg kick (36 px a frame at scale 1).
DECISIONS
- Not navy (blue is Ben's) and not green: he wears brown in the whole film, so the brown was only made darker and cooler.
- The pose is side-on, because from the front the body hides the wave.
NOT VERIFIED
- No fk, no motion QA, no render, no playback. c01_2 was added to the FEET_OFF_FLOOR waiver by judgement (he lies on the floor).
- The film's out/ still holds the old pictures of these nine shots.
MISSING
- White cuffs only in the worm shots; standing, he has none (the shared rig draws the sleeves).
- BIBLE.md, the storyboards and a comment in shots_c05.py still say "bow tie".
- c01_3 shows only pupils in front of the counter; he is not in it (accepted shot, not touched).
