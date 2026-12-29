# Snowford set index
1. Import `wk_placesA as P` before lookup. `wk_kit.S` calls `P.live(s, **controls)` once unless flat. Pass controls in `live=dict(...)`. Callables receive f.
2. All keys have wide, medium, close, low and seat. Low is a crop. Use `P.camera(key, view)`, `P.marks(key)`, `P.walk(key)`, `P.SL.stand(key, mark)` and `P.SL.seat(key,'bench')`.
3. `wk_rink:night` adds whole, beam, rows, back, front, slide and high views. Choose +whole, +front, +back, +side, +crack, +bent, +held, +thrown, +falling or +slide. Use dusk+side for c03_n6.
4. `wk_rinkout:night` adds roof and boots views. Use the base key or +back for intact, +boots for the crowd, +collapsed after c07_n16. Use dusk for the earlier escape.
5. `wk_street:day` adds school, bus, pizza and hill views. Choose +school, +bus, +pizza, +hill or +river. Use the base key for main street.

## Shared coordinates
Plate 2400 × 1350. The camera has horizon 415, eye 2.6 m, focal length 1120. Pixels per metre = (feet_y − 415)/2.6. Use f.k(y) for character scale. The common walk rectangle is x20–2380, y945–1320. Variant hazards below override that rectangle. Seat bench faces front at 0.30 m. Live scenery goes behind actors at 15–31, people sort by floor, then dust at 1700 or flakes at 1800. Time t defaults to s.u. Use a continuous t across cuts for lamp phase.

## wk_rink
Hero (1200,1100), friend (840,1100), left/right (410/1930,1100), run/slide (220/2170,1150). Ben is 451 px at hero. Bench (220,895) except +whole. Keep the main ice lane below y945. Front doors x965/1435 at y825, back x1200 at y825 in +back, x2190 in +side. Approach each threshold along its centre. doors=0 shuts and 1 opens. Use the back view for the actual crossing.
- c07_n1–n3 use +whole, far (1200,461). Feet `P.hundred(u)` for Ben approaching over 60 m, u=0 at far, .70 at thirty remaining, 1 beside Rosie. Offset x towards friend as he approaches. Keep the bench out of this view.
- c07_n4–n8 use front. `P.roof(c,state,t,contact=650,throw=0,fall=0,crack=0,swing=.04,side=False)` is already queued. Drive state 0→1 to bend, crack 0→1 to reveal the split. +bent sets contact=766, +held sets 650. For the rise use +held and animate contact from 766 to 650. Ben crouches. The underside is flat x950–1450. `P.beam_y(1)` is 650.
- Tested held pose at hero with Scene.on ROSIE, move lift_over at t=1.6, d=-1, over=dict(reach={'l':(-.195,-1.075),'r':(.195,-1.075)}). Change expression and cape per shot. See placesA_contact.jpg. Set swing in radians and dust 0–1.
- c07_n9–n12 use +front for the exits and buried=0→1 after Omar. Use +held for ice-level reactions. The rows view is for separate crowd staging. The ice plough and loose debris belong to the shot.
- c07_n14 animate throw 0→1 on +held for a 264 px rise. c07_n15 use +slide with fall 0→1, increasing x towards the right exit. Eight bays start at fall=i*1.12/9 for i=0…7. Keep both actors ahead of the active bay. Cut to +back before the last bay. +falling defaults to .5 for a reverse insert. Omit fall entirely on the earlier intact +side.

## wk_rinkout
Hero (1200,1090), friend (825,1090), left/right x435/1980. Exit (1200,951), bench (438,939) on intact building. Keep x980–1420 clear for the landing. +boots adds twelve wk_people spectators in two groups, crowd=False disables them. Opening control `opening` 0→1, flakes=0–1, collapse=0→1. Cut after the kids clear the door. The windows and leaf disappear in stages under the snow.

## wk_street
Hero (1200,1100), friend (805,1100), left/right x330/2120. Bench (295,937). Sidewalk y1000–1200. flakes=.5.
- c02_n5 school threshold (1200,945), opening=0 closed, 1 open, None removes the leaf. The home front door is a separate prop.
- c03_n1 stop mark (930,1040). tip 0→1 rotates the shelter right about (1665,997). Keep actors left of x1000. +stop aliases +bus.
- c03_n4 river bank (790,1080). Keep feet x≤805. truck=True gives a submerged plough, False clears it, (x,y,s) moves it with y at tyre bottom. Hill uses train_x at the left end, starting 970, rising to the right along P.rail_y(x). Place the push just left of that x and keep feet on the slope. train_x=None clears the track. +rail aliases +hill.
- c03_n7 use +pizza for the dedicated sign, pizza mark (1730,1080). Avoid duplicate props when using wk_things wrappers.
