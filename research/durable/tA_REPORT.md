# tA report: tensec c01 (21 shots) and c02 (30 shots)
Files: longform25/tensec/shots_c01.py, shots_c02.py. No ts_*.py file and no other file of the film was changed.
Review sheets (3 frames per shot beside its line): assets/tA_c01a.jpg, tA_c01b.jpg, tA_c02a.jpg, tA_c02b.jpg.

## Ready
- Every storyboard row of c01 and c02 is a shot; cuts and beats hang on words or on fractions of the shot.
- Motion QA, stride 1, run in parts: 0 hits after the waivers below. Nothing is rendered in full (as ordered).
- Looked at: all shots at 3 frames, c01 also at 256 px, strips of 6-8 frames for the fast shots.

## How to use
    ulimit -v 1500000; export FK_WORKERS=1
    longform25/pipeline/fk longform25/tensec qa --shots c01 --stride 1
    from this chapter other builders may COPY (not import): kitty() (cat sit / curl / walk), sun() (number of light), pickup_front(), bug()

## Choices that differ from the storyboard
- c01 numbers: light on the door, truck side, road and hub. 7 turns to 6 and 5 to 4 inside their shots, so the count runs in real time.
- c01_n3_a5: the cat walks straight back under the parked truck ("the cat who does not want to leave"). Next it sits at the picnic table.
- c01_n5 has 3 shots instead of 2 (clap / 10 to 0 on the grille / midnight clock). c01_n6 has 4 instead of 3.
- c01_n6_a3 shows the WHOLE wheel rolling past the tower, not only the rim: the rim alone did not read at 320 px.
- c02_n2 and c02_n7 have one shot more each: Ben hopping beside the fallen door, and the crossed-out calendar day.
- c02_n4_a3 shows days 1, 3, 5, 7 (four things), not seven flips: the shot lasts only 1.6 s.
- c02_n7_a5: the mosquito sits on his nose, not between the brows, where it disappeared in the eyes.
- Pigeon on the truck roof through the whole lift = background joke.

## Waivers (reason also in the files)
- FEET_OFF_FLOOR c01_r1_01, c01_n4_01: the picnic table stands on the grass in front of the road zone.
- ON_PROP c02_n1_03: Ben is behind the table, which is drawn over him; the chair is hidden.
- NEW_TIME c02_n5_01: another day of the test week.

## Weak shots, honestly
- c01_n6_a3: people fleeing are true to scale and therefore tiny; the shot lives from the wheel.
- c02_n3_a2: when Rosie opens the jar, the lid passes in front of her mouth. No toast in her hand.
- c02_n6_a3 night 3: Omar leans asleep in the air a little above the desk, his cheek does not lie on the drawing.
- c02_n8_a2 is a two-shot, not an over-the-shoulder shot.
- c02_n7_a5: he looks down at the mosquito; the face rig cannot cross its eyes.
- c01_n4_a1 / r1: Ben's legs under the picnic table look more like standing than sitting; the bench hides part of it.
- c02_n1_a4: the storyboard has the milk bottle in the door; here it is only the MILK note, the mosquito lands on the door.

## Not verified
- Motion at full speed with sound, shake strength, and the c01/c02 and c02/c03 bridges over the real cut (only stills of each half).
- SOUND_PLAN does not know the extra shots above (cat walking back, 10 to 0 on the grille).
