# Snowford indoors (wk_placesB.py)
`import wk_placesB as B` before stage lookup in every worker. Queue `B.live(s, **options)` ONCE per frame: windows, clock, table, frames,
doors, machine, car and TV picture are live, the plate alone is not complete. Points are plate pixels (2400 x 1350).
`B.marks(key)['stand' | 'seats']`, `B.walk(key)['floor']`, `B.camera(key, view)`. Every key has wide, medium, close + the views below.
A photo on the wall shows the people of wk_people. After a change there: `touch wk_placesB.py`, or the old plates stay in the cache.
Test: `python3 wk_placesB_test.py stairs` | kitchen | tv | school | living | photos | inserts; `stairs:0,3` = only these frames (→ `_part.jpg`).

| key | light | extra views | stand | seats |
|---|---|---|---|---|
| wk_kitchen | day+birthday (c01), dusk+birthday (c02), day+clear (c08), night | anvil low clock table face cake seat | hero left right far_l far_r (behind the table) end_l end_r door front fridge sink | table_l table_r seat_l seat_r |
| wk_stairs | day (c02 Monday, c08) dusk (c02) night (c03_n8, c06) | foot door photos landing grandma sit p_tractor p_train p_boat p_empty low | left hero friend step0..step11 landing frame rosie_door right under arch | sit2..sit11 |
| wk_living, wk_living+tv | night + tv=... (c05), day, dusk | sofa two face low / screen over low | library marks | sofa_l sofa_c sofa_r armchair |
| wk_school | day, storm | low machine door tables floor seat | hero (under the machine) coin friend machine left right front door aisle | bench_l bench_l2 bench_r bench_r2 |
| wk_school+corridor | day | low end floor | step0 step10 step20 step30 left right | none |
| wk_tv, wk_tv+blue | day | lift stage screen host face low | lift host behind hero left right / sister brother mic | none |

## wk_kitchen
Floor lines 1010 (behind the table) and 1130 (beside it). The table front sorts at 1130, the anvil stands at B.TOP.
`B.live(s, on='anvil'|'cake'|None, homework=True, h=16, m=0, candles=1, cut=0, party=None, anvil_at=(x, y), steam=0, chairs=None)`.
Rosie lifts it: `on=None` and draw the anvil of wk_things in her hand; the homework stays on the table.
Chairs come with the cake. Somebody seated needs chairs=True otherwise.
ANVIL picture (c01, c08_n7): insert `B.anvil_sheet(c, t, behind=fn, lift=0, tod='day'|'clear', thing=fn)` on 1920 x 1080. behind paints the heads
between window and table: x 330 and 1560 stay free, the middle one looks over the anvil.

## wk_stairs (side view, one scale everywhere)
Order going up: tractor (Mom), train (Grandma), boat (Great-grandpa), frame 4. Step n = B.STAIRS[n], rise 40, run 90, landing y 720.
`B.live(s, door='shut'|'open'|'gone', plate='BEN'|'BE'|''|None, last='empty'|'new', lamp=0..1, glow=0..1 or dict(train=1), beyond=0..1, who='train', tilt=0)`.
c03_n8: plate='BEN' to 'BE' to 'B' to ''. c06: Grandma `s.seat('GRANDMA','sit','sit4',d=-1)` under the train, then glow, then beyond (Walter appears outside the frame).
To see frame 4 stand at `frame`, never at `landing` (the head covers it). `door='gone'`: B.front_door(c, x, y, w, h, hole=1) is the leaf for her hand.
Inserts: `B.photo(c, kind, x, y, w, name=, glow=, beyond=)` with kind tractor train boat chair new empty; picture w x .75 w round x, y.
The chair photo has no arm and does not hang on the wall: it is the memory of c06_n4 (`strain=1, t=t` shakes the chair).

## wk_living
`B.live(s, tv='names'|'show'|'fail'|'title'|'off'|fn(c, x, y, w, h), steve=True, notebook=True, lamp=0..1)`.
Front view: the TV is behind the camera and its light plays over the faces. `+tv` = over the sofa back to the screen:
`s.seat('BEN','sofa','sofa_l', wear=dict(view='back'))`. ROSIE / BAG full screen: `B.tv_picture(c, 0, 0, 1920, 1080, 'names', t)`.

## wk_school
Canteen: `B.live(s, machine=True, lift=0..470, tilt=.04, fallen=0..1, dust=0..1, shake=1, lunch=True, at=(x, y))`; it falls to the left and lies at x 750-1350.
machine=False if wk_things draws it. lunch = the red box alone on the floor (x 1010, y 1190). Tables sort at 1130.
Corridor: he comes towards us, the open canteen with machine and Rosie (step0) stays visible behind him. `B.step_mark(n)` = floor point after n steps
(floats allowed, size by s.scale(y)). `B.live(s, number=20, fallen=0..1, dust=0..1)` paints the number on his tile.
STEPS: `B.tiles(c, scroll=steps, number=20, kind='school'|'ice')`, same framing for c04_n7 and c07_n7, soles on y 700, one tile = one step = 420 px.

## wk_tv
`B.live(s, car=True, screen='title'|'names'|'show'|'fail'|fn, laugh=0..1, applause=0..1, arms=1, cameras=True, audience=1, car_lift=px)`.
Red with the car: Rosie at `lift` beside the rear bumper (car x 690-1776, y 1090). +blue = cold blue and magenta for c04: sister, brother, mic, no car.
Audience heads sort at 1300, cameras at 1262. car=False if wk_things draws the car.
