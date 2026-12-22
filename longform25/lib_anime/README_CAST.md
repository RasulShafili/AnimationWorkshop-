# lib_anime CAST + MOVES + ACTING

One copy of the people, moves and contact tools of island, rankzero and loser. Do not copy them into a film again: import them.
Look first: `sheets/cast_named.jpg`, `cast_extras.jpg`, `cast_outfits.jpg`, `cast_crowd.jpg`, `moves_1..4.jpg`, `moves_pairs.jpg`.
Search first: `la_index.json` or `M.find("sad sit")`.

```python
import sys; sys.path[:0] = ["longform25/lib_anime", "longform25/ifn"]
import la_cast as K, la_moves as M, la_acting as A, sets_lib as SL
M.draw(c, "talk", "BEN", t=t, d=1, **A.on_floor(SL, "kitchen", 1107, 1146))                     # stand on a set
M.draw(c, "sofa", "ROSIE", t=t, **A.on_seat(SL, "living_room", "sofa_l", "ROSIE"))              # sit on a set's seat
A.pair(c, "hug", x, floor, t, scale=s, who=("MOM", "ROSIE"), wear={"MOM": dict(outfit="coat")})  # two people
```
`c` = cairo context in plate pixels (2400 x 1350). For `SL.paint(key, cast=[(feet_y, fn)])` wrap a cairo painter: `A.layer(fn)`.

## Units
- `scale` 1 = 365 px for a 1.45 m person (BEN is 1.40 m); `A.on_floor(SL, key, x, y)["scale"]` gives it for a floor line of a set.
- Poses are fractions of the person's own height from the floor point; up is negative. `d` = +1 faces right, -1 left.
- `t` in seconds. Loops never end; one-shots hold their last pose after `MOVES[name].dur`.

## People (`la_cast`)
| | |
|---|---|
| leads | BEN OMAR ROSIE |
| family | MOM DAD GRANNY LBEN LROSIE (little Ben / Rosie) |
| school | MIA JUNE TANK BLAZE PIP GOATG ICE TWINA TWINB |
| adults | TEACHER PARK COACH NURSE COP KAI |
| villains | VALE INSPECTOR BLAZEDAD |

- Extras: `K.extra(7, "adult", "f", "police")` or the id `"X7:adult:f:police"`. Same id = same person for ever. `K.crowd(12, seed)` = 12 different ones.
- A person of your film: `K.add("PIKE", "X45:elder:m", outfit="coat")` in cast.py; then `"PIKE"` works in lines, shots, voices and QA.
- Moods (`emo`): neutral smile happy laugh laughcry blush sad shame cry surprise shock scared angry focused confident shout. Any other name = a neutral face
  (an error with `[render] strict = true`).
- Clothes: `outfit="suit"` (25 in `K.OUTFITS`); wear: `cape glasses shades hat hat_col pack scarf headphones top pants shoes skirt`.
  Hats: cap beanie police hardhat chef party crown.
- `K.voice(who)` gives gender + age for casting a voice. Only BEN and LBEN may wear blue: anything else raises ValueError.
- BLAZE wears his cape by default, everybody else needs `cape=True`. Sitters never show a cape.

## Moves (`la_moves`, 129)
`M.draw(c, name, who, x, floor, t, d, scale, props=False, seat=None, over=None, travel=None, wear=None, outfit=None)` returns the rig
(head, hands, ankles, arms, hip, seat ...). `over=dict(emo="sad", mouth=.4)` changes the face; mouth from the voice goes here.
- `props=False` (default): only the person. `props=True`: also the thing in the hands and the seat, table or bed.
- A sitting move without `seat=(x, top_y)` or `props=True` raises ValueError: nobody sits on air.
- `M.pose(name, t, d, who)` = pose only. Hand-made poses go through `M.fit(p, who)`: arms get their real length.
- Travelling moves (`travel: true` in the index) add their own path. Use `A.Walk` for a path with a start and an end.

## Acting (`la_acting`)
| need | use |
|---|---|
| two people touch | `A.pair` (22; 15 fit any two names, 7 are rankzero scenes with their own cast) |
| hand on a point | `p = A.touch(p, who, x, floor, scale, r=(X, Y))`, `l` / `r` = the arm; `M.lead(d)[0]` = the front arm |
| get up from a seat and walk off | `A.Rise("PIKE", (seat_x, seat_top_y), x1, floor, s, t0=.4).draw(c, t=t)`; in filmkit `s.rise` |
| face or mouth inside a pair | `A.pair(..., over={"PIKE": dict(emo="angry", mouth=.5)})`; in filmkit the mouth comes by itself |
| walk from A to B | `w = A.Walk("BEN", x0, x1, s, t0=.5, gait="run"); w.draw(c, floor, t)`; it arrives at `w.t1` |
| carry over a cut | one `h = A.Hold.of("OMAR")` for all shots; `p, (cx, cy) = h.pose(p, who, x, floor, scale, d)` |
| seated crowd | `A.Audience(A.rows(x0, x1, y_far, y_near, rows, per_row, h_far, h_near), seed).draw(c, t, [(0, "watch"), (3.2, "gasp")])` |
| crowd states | watch smile laugh cheer clap gasp point scared bored film run |
| standing group | `q = A.Queue(c); q.add(A.group(c, names, x0, x1, y0, y1, scale, t, states)); q.flush(fronts)` |
| power radius | `with A.inside(c, cx, cy, r):` / `with A.outside(c, cx, cy, r):` |
| dialogue | `cam = A.frame([rigA, rigB], "mcu")`, `A.look_at(p, who, x, floor, scale, head_xy)`, `A.bubble_spot(cam, speaker, [other])` |

`A.check(rigs_in_paint_order)` or `A.check(pair_result)` lists the known owner errors: backward elbows, stretched arms, both hands
low, arm over an own or another face, hands that do not meet, cape standing up, sitter without a seat, shoes on the seat, wrong
layer, overlapping heads, effect outside its radius. `strict=True` raises. It does not replace `motionqa_run.py`.

## Add a move
Write `def name(t, d, who)` returning `_base(...)` in `la_moves.py`, add one line to `MOVES`, then:
```
ulimit -v 1500000
python3 test_la_cast.py moves0; python3 test_la_cast.py moves1      # 7 builds, both facings, frame by frame
python3 test_la_cast.py strip name:TANK:-1                         # look at it: /tmp/la_strip.jpg
python3 test_la_cast.py sheet moves1 moves2 moves3 moves4; python3 test_la_cast.py index
```
Other checks: `cast` (pixels equal to rankzero), `acting`, `pairs`, `film` (a real set + the real Motion QA; needs `ulimit -v 2500000`).
