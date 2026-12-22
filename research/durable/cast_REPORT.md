# CAST job – report (2026-12-22)

## Ready (longform25/lib_anime)
- `la_cast.py`: 26 named people, unlimited seeded extras, 25 outfits, hats / pack / scarf / headphones / shades / cape.
- `la_moves.py`: 129 moves of island, rankzero, loser + everyday ones; `find("sad sit")`; props off by default.
- `la_acting.py`: 22 pair actions (15 for any two names, 7 rankzero scenes with their own cast), hand to a world point, Walk, Hold,
  Audience, group, Queue, power radius, dialogue camera / eyeline / bubble place, `check()`, helpers for sets_lib plates.
- `la_index.json`, `README_CAST.md`, 9 sheets (`sheets/cast_*.jpg`, `sheets/moves_*.jpg`), `test_la_cast.py`.

## Use
```python
import la_cast as K, la_moves as M, la_acting as A, sets_lib as SL      # sys.path: longform25/lib_anime, longform25/ifn
M.draw(c, "sofa", "ROSIE", t=t, **A.on_seat(SL, "living_room", "sofa_l", "ROSIE"))
A.pair(c, "hug", x, floor, t, scale=s, who=("MOM", "ROSIE"))
```

## Checked (all pass; every part takes seconds)
- `cast`: Ben, Omar, Rosie, Blaze against rankzero in talk, run, cheer + back view. Front 0 px difference; the backs of Ben and
  Rosie differ by 2 and 1 edge pixels. This compares the DRAWING with the same pose, not the moves (see "Changed").
- `moves0/1`: each move on 7 builds (both facings for Ben, right only for the other 6): elbows, arm length, own face, low hands, feet, reach; Ben frame by frame: jumps, foot slide.
- `acting`: pairs on up to 5 casts, both facings: hands meet, no arm over a face. Walk arrives, Hold keeps its height, the checker
  catches a planted missing seat, wrong layer, arm over a face and effect outside its radius.
- `pairs`: frame by frame, no jumps. `film`: living_room plate + real ifn/motionqa: 6 people seen once each, no S1 hit that lasts.

## Changed against the finished films
- Arms are pulled back to real length (wave, zipline, push cart, curl, measure and others were stretched up to about 1.6 x).
- Run / sprint: the swinging foot passes lower, the knee no longer snaps in one frame. `little_hug`: her arms no longer jump.
- Library DAD = Ben's dad; rankzero's DAD = BLAZEDAD. Capes are off except Blaze.

## Not verified
- No film was rendered with it through filmkit; only the small living_room scene above.
- `A.on_seat` was looked at on living_room only. Other sets, and seats seen from the side, need one look each.
- I looked at every move as one frame, and at about ten as a strip. Timing and charm of the new moves are not approved by the owner.
- Moves were not checked in back view. Crowd members are cached pictures, so motion QA does not see them.
- Speed of a full 1080p frame with a big crowd was not measured (the picture cache is limited to 80 MB per process).

## Known limits
- motion QA still reports one single frame: ELBOW on Omar when a Walk starts.
- `help_up`, `collar_grab`, `arm_wrestle` refuse a child with a grown-up (ValueError with the reason); carriers must not be much smaller.
- Wide bodies (Tank) and children do not get their arms fully round a partner in a hug.
- `shoebox`, `look_in_hand`, `wear_pack` and the cart moves carry rankzero props with their words (SORRY, EMERGENCY KIT).

## Missing
- From loser: hook, jab, karate kick, roar, stomp, knuckle crack, heavy walk. The lift is `lift_over`.
- Walking toward / away from the camera, stairs, sitters seen from behind, more than three people touching.

## For the sets helper
- `seat()["floor"]` of a front seat is under the middle of the seat, so shoes placed there stand on the sofa's front face
  (visible in `sheets/set_living_room.jpg`). `A.on_seat` moves people to the front edge; other code should do the same.
