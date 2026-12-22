# Review of lib_anime — final report (2026-12-22)
## Ready
Looked at in my own pictures, errors fixed, looked at again, status written:
- 129 base moves: 3 times x both facings, cast members rotated through the groups. 44 extra moves: the same on one person each, then one moment on TANK, MOM and LBEN.
- 35 pair actions: 3 times x both facings; hug with every pair out of 10 people (numeric check, no problems).
- 39 sets in every time of day / variant, with standing and seated people.
- 75 effects at several times on a real set; 123 objects in the hand or beside a person + 58 other views; 18 screens; 26 named cast.
- Outfits and 48 extras: only the existing gallery sheets.
Status: 484 approved, 5 weak, 0 broken. Weak = ambulance, fire_truck, news_van, truck, school_bus (front view does not match the side).

## Use
```python
import la_moves as M, la_objects as ob, la_status    # find() never returns a broken item, weak ones come last
M.find("sad sit"); ob.find("phone")
print(la_status.of("object", "truck"))               # ('weak', 'use view side or 3/4; ...')
```
All items and notes: `python3 la_status.py`. A new item counts as `unreviewed` until somebody looks (steps in lib_anime/README.md).

## Fixed (40+ findings, list in review_findings.md). The largest
- People: hips over or under the seat, kneel never on the floor, hug hid the taller one's face, piggyback child without legs, back-view sitters with
  knees toward the camera, clap and hide_eyes on wide builds, mask_on (mask came before the hand), twins_lift (fist over the eye).
- Sets: sitters painted over desks (lobby, news studio), lab sitters hidden to the eyes, calendar behind the fridge, bed edge, two "center" marks too near.
- Effects and objects: flood, wave, glass_rain; mirrored wall clock showed 3:00 for 9:00; dragon spikes; van front; gauge label.

## Tests at the end, all exit 0
test_la_cast (default, cast, moves0, moves1, acting, pairs, film, index), test_la_extra all, test_la_fx (default, obj, index), test_sets, sets_lib --check.
Changed sheets, indexes and catalog.html are rebuilt.

## Not verified
- Motion: I saw 3 still moments of a move, never a playing clip. Jumps between them are covered only by the numeric tests.
- Not every person in every move: about 1 to 4 people per move. A new pairing of person and move needs a look.
- The rebuilt gallery sheets were not looked at one by one (my own pictures of the same items were).
- Night versions of objects, outfits in motion, crowds (Audience) in a full shot.
- No status is recalled when code changes: whoever changes the look of an item must set it again.

## Attention: lastplace (rendered v1, waiting for the owner)
The video file is unchanged and no file of the film was edited. But a shot rendered again now takes the new library: carry_under (c01, c02, c07), hug (c02),
clap and cry (c07), banana (c02, c05, c07), kneel (c06), wall_clock (c01). Compare with the old frame before replacing one of these.

## Missing
- Bonnet front views for the 5 weak vehicles.
- Extras: some women with short hair or a suit read as men (X17, X24, X26, X33). Not changed, because an id must stay the same person;
  la_index.json (extras.status_note) says what to choose for a speaking woman.
- Not committed: git was not allowed in this job.
