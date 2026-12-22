# SETS report (2026-12-22)
**Ready:** 39 sets in `longform25/lib_anime`. Open `longform25/lib_anime/catalog.html` to see everything (sets first, then cast, moves, fx, objects).

| Group | Sets |
|---|---|
| home | living_room (+tv), bedroom (+gap), kitchen, house_street, front_yard, dining_room, upstairs_hall, kids_room |
| school | classroom (+board), hallway (+lockers), cafeteria, school_front (+close) |
| academy | grand_lobby, school_corridor, dining_hall, laboratory, gym, office, assembly_hall (+stage), castle_school, campus_yard, arena, gym_backyard |
| stadium | stadium, stadium_ground (shoe level), stadium_high (from above), stadium_landing |
| city | city_street, supermarket, rooftop, hospital_room, news_studio |
| nature | park_lake, forest_path, beach, mountain_cliff, reef |
| fantasy | castle_hall, space_station |

All 20 places of the job are there. Each has named standing marks, wide / medium / close framings, day / dusk / night / red and `+empty`.
Most have seats and switchable layers. Not everywhere: hallway, arena, supermarket and the stadium views have no seats, and some rooms have no layer.

## Use
```python
import sys; sys.path[:0] = ["longform25/lib_anime", "longform25/ifn"]; import sets_lib as SL, la_moves as M, la_acting as A
s = SL.stand("park_lake:dusk", "center"); who = A.layer(lambda c: M.draw(c, "talk", "BEN", t=t, d=1, **A.on_floor(SL, "park_lake", s["x"], s["y"])))
im = SL.paint("park_lake:dusk", cast=[(s["y"], who)], t=t)      # RGB 2400x1350, person sorted between the furniture, clouds drift
```
Guide: `lib_anime/README.md`. Decisions and traps: `lib_anime/NOTES.md`. Adding a set: README, last section.

## Checked
- `python3 sets_lib.py --check`: marks on the floor, not inside furniture, seat heights, doors. OK for 35 of 39 sets.
- `python3 test_sets.py`: framings, repeatable bakes, and la_cast people on one seat and one floor mark. OK.
- One review sheet per set in `sheets/set_*.jpg` with standing and seated figures. I looked at all 39, most of them at half size.
- Speed: a bake took about 2.6 s, down from about 7, with identical pixels on the key I compared. Later reads come from `cache/` (not in git).

## Fixed late
White rooms burnt out at night; a lying patient's head hung over the bed; kids_room had a sunset in every light; campfire flames stood at the
sign; bunting covered the lunch board; a walker stood in the street bench.

## Not verified
- No film scene has been rendered with these sets, so filmkit + Motion QA with them is untested. Only stills were made.
- The clouds' drift and sliding layers (taxi, ducks, fish) were not watched as video.
- The 4 old school sets are not covered by `--check`. They were only looked at.
- The sheets use rankzero's figures. The shared cast (la_cast) was tried in living_room only.
- Colour themes p1-p5 were seen on a few sets, not on all. `storm` and `sunrise` too.
- catalog.html was not opened in a browser (no Chrome allowed). Only its image links were checked: all exist.

## Weak points / missing
- Interiors at night outside home are violet and quite bright. For a scary scene darken them in the shot or use `:red`.
- space_station looks the same at day and night apart from the tint. Its glass roof began as a bug and was kept.
- Some signs carry old film words ("ROSIE", "GRAND FINAL"). Replace them with `text={...}`; the list is in README.
- Fire and water in the plates are still pictures. Use la_fx for moving ones.
- Not made: airport, train, restaurant, police station, farm, desert, snow town, and a separate bathroom.
- la_core / la_props / la_nature were not changed, because the frozen film rankzero imports them.
