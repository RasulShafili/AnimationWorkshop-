# lib_anime — sets, people, moves, effects, objects
Pictures of everything: open `catalog.html`. People and moves: `README_CAST.md`. Effects and objects: `README_FX.md`. This file: SETS.

**Status of every item:** `python3 la_status.py` (approved / weak / broken / unreviewed + notes). All `find()` functions leave out broken
items and put weak and unreviewed ones last; the same status is in the three json indexes and in the catalogue. A new item is `unreviewed`: render it with
`python3 review_qa.py set|moves|pair|fx|obj NAME ..` (pictures in /tmp/rv), LOOK, then `python3 la_status.py set move NAME approved`.

```python
import sys; sys.path[:0] = ["longform25/lib_anime", "longform25/ifn"]
import sets_lib as SL
im = SL.paint("living_room:night", cast=[(feet_y, fn)], t=2.0)     # RGB 2400x1350; fn(im_rgba) paints one person
```
`SL.bake(key)` = plate without people. A cairo painter `f(c)` becomes `fn` with `SL.cast_layer(f)`. First use of a key takes about 3 s
(then it is read from `cache/`, which can be deleted at any time and is not in git).

## Key
`name[:tod][+variant][+p0..p5][+empty][+with<layer>][+no<layer>]`, for example `city_street:night+withtraffic+p4`.
- tod: `day dusk night sunrise storm red`. `red` = the dramatic one (alarm / danger).
- p: colour theme 0 teal, 1 academy violet, 2 brick, 3 leaf, 4 amber, 5 rose. Use another one per film. (The 4 old school sets do not take themes the same way.)
- `+empty` = no loose props (cups, toys, picnic).
- Signs: `SL.paint(key, text={"HONEY BAKERY": "PET SHOP"})`.
  Old film words to replace: campus_yard board "ROSIE" / "YOUNGEST CHAMPION" / "GRAND FINAL", upstairs_hall door names "BEN" / "ROSIE", stadium "GRAND FINAL", castle_school "WHATIFVILLE SCHOOL".

## Place people
- `SL.stand(key, "center")` -> x, y (feet), hs (px height of a 1.71 m person). `SL.seat(key, "sofa_l")` -> x, y = hips, `floor` = feet line, face.
- `SL.hs_at(key, y)` = scale at any floor row, so walking toward the camera grows correctly.
- cast entries are sorted by `feet_y` against the furniture: smaller y = behind. Someone behind a table must use its seat or a mark behind it.
- `SL.marks(key)`: stand, seats, tops (table edges), doors, rects (screens, windows), props (targets), note. READ the note.
- `SL.camera(key, "medium")` -> (cx, cy, zoom) for filmkit. Every set has wide / medium / close, plus its own (see the catalogue).

## Things that move
- `t` drifts the clouds (seamless; `wind` px/s). In space_station it turns the Earth (use wind=3).
- `on=("people",)`, `hide=("ducks",)` switch layers. To slide a layer (taxi, ducks, fish, sailboat) hide it and paste
  `SL.layers(key)["ducks"]` yourself with an x offset. The list per set: `SL.LAYERS[name]`.

## Add or change a set
1. Write a painter in a `sets_<group>.py`: `@stage("name")`, a `Cam(horizon_px, eye_m, focal)`, everything in metres with `K.*` (la_props),
   then `register(...)` with stand, floor, blocks, seats, framings. Copy `sets_venue.py` hospital_room as a model. Add the key to NAMES.
2. `python3 sets_lib.py --check` (marks on the floor, not inside furniture, seat heights, doors).
3. `python3 sets_qa.py --fast name`, LOOK, fix; then `python3 sets_qa.py name` and `python3 sets_catalog.py`.
Rules: seats .30 m, tables .62, counters .86. Anything in front of a sitter goes in `L.front(cam.zy(z))`. Lit things at night go in `L.post`.
Do not edit la_core / la_props / la_nature: the finished film rankzero imports them.
