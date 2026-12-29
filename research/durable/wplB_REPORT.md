# wplB report (2026-12-30)
Ready: longform25/wrongkid/wk_placesB.py (five places + corridor + photos + inserts), PLACES_B.md (index), wk_placesB_test.py, assets/placesB_*.jpg.

```python
import wk_placesB as B
s.seat('GRANDMA', 'sit', 'sit4', d=-1); s.on('BEN', at='friend')      # stage "wk_stairs:night", view B.camera(key, 'grandma')
B.live(s, glow=u, beyond=u2, plate='')                                 # once per frame
```

## Looked at (sheets, people of wk_people in them)
- stairs: open / missing / shut door, day, dusk, night, last frame empty and new, Grandma seated under the train, Walter outside the frame.
- kitchen: birthday, cake evening, clear Monday, night; ANVIL sheet warm and clear with the clock at 16:00.
- tv: red with car, blue without; screens title, names (ROSIE / BAG), fail.
- school: machine standing, lifted, lying, dust, lunch box; corridor at 20 and 30 steps. living: day, TV night from the front and from behind.
- SL.check (marks on the floor, seats, scale) gives no message for all keys.
- Live layers: 3 to 172 ms per frame at zoom 1; slowest = stairs with glow + beyond, living+tv, tv with 'fail'.

## Decisions
- Photos go up as tractor, train, boat, empty (order of c02_n2). Every one on the wall has the arm with a sandwich; Dad's has flour.
- The chair photo is an insert only and has no arm: that is why she cannot lift it.
- Corridor: one floor tile = one step, 30 tiles; he walks left of the middle so that the canteen stays in the picture.
- Living room = library room with own window, light, photo, table things. The other four are drawn new.
- Label text in this file is centred on y (the library puts the baseline there).

## Not verified
- Only single frames were seen, no moving strips: snow, lamps, falling machine and the plate of c03_n8 are untested in motion.
- Not run through the kit, a film render or Motion QA. fallen between 0 and 1 was not looked at.
- wk_tv 'show' screen, wk_school:storm wide, wk_living:dusk and many named views were not opened one by one.
- Hands on the car, the machine and the anvil are wk_things / the shot. Standing people in my sheets do not touch them.

## Missing
- Rosie's room (c05_n1, bed lifted): no owner in the bible. Use library `kids_room`; her door from outside is on the landing of wk_stairs.
- Town hall with the lunch box behind glass (c08_n1) has no place either.
- Weakest: wk_kitchen:night (flat), wk_living day (closest to the library look).
