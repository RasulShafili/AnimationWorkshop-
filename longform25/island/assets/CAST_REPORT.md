# island — CAST + ACTING report (isK, 2026-12-21)

## What exists
| file | what |
|---|---|
| `island/is_cast.py` | the 7 characters (anime layer on the loser rig), faces, hair, expressions, genius FX, impact frames |
| `island/is_moves.py` | the island acting library: 27 moves, props fitted to each rig, seats, hug |
| `island/cast_sheets.py` + `cast_sheets_more.py` | sheet builder: `python3 cast_sheets.py [compare|cast|moves|all] [WHO ...]` |
| `assets/cast_compare_eyes.png` | OLD anime vs NEW (Ben, Rosie, Omar, Mia), full size |
| `assets/cast_<who>.png`, `cast_lineup.png` | front, 3/4 both ways, profile, back + 6 expressions per character; lineup at true heights |
| `assets/moves_<who>.png`, `moves_hug.png` | every move of that character, both facings, 2 time samples, ~400 px tall |
| `moves_qa/isk_qa.py` | Motion QA harness (every move × every user × both facings + hugs) |

Cast (`K.ORDER`): BEN 17 (blue hoodie, light skin), OMAR (green, glasses, round), ROSIE 14 (pink, pigtails),
MIA (purple, curly, sketchbook), TANK (red jersey "1", huge), KAI (old, white hair + white beard same texture,
patched coat, stooped), MS. PARK (adult, maroon cardigan, bun). `K.MALE` = BEN, OMAR, TANK, KAI (male face rules:
straight thick low brows, no lash wing, squarer jaw, smaller mouth, almost no blush).

## API for the shot builders
```python
import is_cast as K, is_moves as M
r = M.draw(c, "carry", "BEN", x, floor, t, d=1, scale=s)     # move + its props + seat; returns the rig dict
p = M.pose("talk", t, d=-1, who="OMAR", emo="smile")        # pose dict only (to tweak, then M.draw(..., p=p))
K.draw(c, who, x, floor, pose, t, scale=s, view="front"|"back", emo=..., fx={...}, look=..., blink=...)
K.height(who, scale)                                         # figure height in px
```
- `d` = facing (+1 right, −1 left). The leading arm is always the screen side faced, so arms never swap on a flip.
- Moves (`M.MOVES`, users in brackets): walk, run, idle, talk, point, surprised, wave (all 7) · think (Ben, Omar, Mia)
  · genius (Ben: think + genius_mode FX) · sad_sit (all, on a log) · fire (Omar, Ben: kneel, glasses focus the sun)
  · carry (Ben, Tank, Rosie, Omar: crate) · pedal (Omar, kid's bike sized to his legs) · zipline (Tank, Ben, Rosie,
  Mia) · sit_crate (Park, splinted ankle) · sit_chair (Kai, carved chair) · notebook (Ben) · notebook_show (Tank, Ben;
  "60 DAYS" page) · cone (Ben, Tank: traffic-cone loudspeaker) · hammer (Omar, Kai, Ben; stump + board)
  · steer (Omar: steering oar = row/steer) · bail (Kai: chair as scoop) · fold_boat (Rosie, Ben; hands at chest)
  · climb (Kai, Ben; ladder) · raft (Ben, Tank) · wave (ship rail) · sofa (Ben, Omar; TV sofa, front view)
  · crown (Ben: steering-wheel crown, hands on hips).
- Travelling moves (walk, run, carry) add `H·p["travel"]` to x; pass `travel=False` to keep x and pan the camera.
- Hug: `(ax, pa), (bx, pb) = M.hug_pair(xa, xb, floor, Ha, Hb, k)`; both stand at the final hug spots, k 0→1 only
  closes the arms. Draw both with `K.draw`.
- Expressions: `M.expression(name)` → smile_talk, sparkle, shock (shock-white + sweat), sweat, blush (girls only:
  boys get ≤ .20 blush), angry, cry, happy. Or pass `fx={"sweat","blush","sparkle","shockwhite"}`.
- Genius FX: `M.draw(..., genius=k)` (k 0..1) draws `K.genius_mode` behind + in front of Ben. Impact frames:
  `K.impact_frame(pil_img, n=1|2, centre, mask=alpha)`.
- Seats: `M.seat_top(who)` (crate/log/chair height that fits the rig), `M.SOFA_SEAT(who)`; the returned rig has
  `seat=(x0, x1, top_y)` for set fitting. Props can be drawn alone: `crate, log_seat, carved_chair, sofa_prop,
  bike_prop, ladder, raft_prop, ship_rail, stump_board, crown_prop`.

## QA
- Motion QA (`python3 longform25/ifn/motionqa_run.py longform25/island/moves_qa --core isk_qa --stride 1 --workers 1`):
  187 shots, 11,220 frames, **0 hits** (after the last fixes).
- Every sheet checked at 100 %: elbows, arm sides on flips, low hands, seated torso length, lids, hair vs eyes,
  double limbs, feet on the floor, faces. Fixes from this check: sad_sit hands (were together in front of the lap →
  one on the knee, one on the seat), Mia's sketchbook off in think and in hugs, Omar's sofa hands outside his belly,
  sheet framing for Tank/Omar/Kai.

## Known limits
- Do NOT use the sets' `bike` layer (adult bike, does not fit the rig); `M.draw("pedal")` draws its own bike.
- No seated rowing: use `steer` for every boat shot.
- `surprised` throws the head back; on Tank it looks blocky — prefer a close shot with `fx={"shockwhite"}` for him.
- `bail` has both hands low together around the chair while scooping — fine because they hold a big prop and the
  body is bent over; do not reuse that pose without the chair.
- Zipline: `floor` = the rider's feet, the handle bar is drawn at `floor − M.ZIP_DROP·H` (plus a short cable stub); in a
  shot set `floor = handle_y + M.ZIP_DROP·H` and draw the set's cable through the handle.
- Sofa is front view only (thighs foreshortened); for 3/4 seated shots use `sit` / `sit_crate` style moves.
- Big hands in profile/3/4 hide behind huge torsos (Tank, Omar) if a pose reaches across the body; check close-ups.
