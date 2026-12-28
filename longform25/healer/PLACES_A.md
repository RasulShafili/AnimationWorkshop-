# St. Wren’s interiors

## Five-line index
- Import `he_inside as P` before SL.bake in every worker. Use `P.camera(key, view)`, `P.marks(key)`, `P.walk(key)` and call `P.live(s, **options)` once before flush. All keys have wide, medium, close and accept :day, :night, :dusk.
- `he_ward` or append _left, _right, _high, _low. Views BEDS, ivy, show. States +grey, +rain, +curtain, +show. Use `P.live(s, patients=6)`.
- `he_corridor` or _low has lift, linen, vend. Use `P.live(s, lift=1, cart=1190)`. Use _stairs for rail and _desk for counter.
- `he_room` has bed, visitor, valley. Use `P.live(s, patient="BEN")`. Use _high for pillow and curtain.
- `he_canteen` or _low has pot, prize, bowl. Add +prize or use `P.live(s, prize=True, steam=1)`.

## Ward
Use the base BEDS view (1200,675,0.8) for c03_n13 day 0, c04_n8 day+grey 6, c06_n8 night 1 and c08_n2 dusk 0. Match the same subtle push in the shot. Leave the middle clear. For a named patient use cast={1:"BEN"} with patients=1. Beds are numbered 1–6 from left to right. The parameter counts occupied beds from 1, then cast overrides individual slots. Use registered cast IDs. For detail shots supply your own acting and plaster overlays.

The beds are live. Each sorts at its wheel line, then the curtain at +8. Use left, center, right or ivy in the aisle. edge1 to edge6 are reserved seat anchors outside the walk lane. Use the built-in patient drawing for tucked-in figures. On bed 4 use curtain=0..1, with +curtain keeping the gathered fabric at zero. Use :day+rain for moving rain. Use :night+show with puppets=True for two talking sock puppets, or supply the story fish separately. Stage front at 1000, opening x970–1450, bottom y698. Animate light from 0 to 1 for the lamp wash and beams.

## Corridor
Use vend, left, center, right in front. Lift and linen recesses take lift and linen marks. Open lift=1 or cupboard=1 before entering, animate each from 0 to 1. Doors sort at 927. Seats wait and shelf. Set parrot=True for the vending gag. Cart takes x pixels at y1220, full=0 or 1. For hand contact use X.push_rolling instead of cart.
Use step0 through step8 individually on _stairs descending to the right, from left to right landing. Rail sorts at 1196, rail=False hides it. On _desk seat reception or stand right behind the counter at 1085. Approach from left.

## Room
Use nurse, visitor, foot, window or door. Seat chair facing left or chair2 front. The original hospital_room bed_edge, lying and rects.monitor are retained. Patient defaults to absent. Set patient to the registered Pike ID and awake=True, or use sleeping Ben. Pulse defaults to 72. Monitor at 913, patient at 1046, quilt at 1062, near rail in front. The high view is a separate foot-of-bed composition with an upright patient, left and right visitors, chair and curtain=0..1.

## Canteen
Use cook behind the hatch at 1004, left or queue out front. Seat diner with table and d=1 facing the bowl. Table front at 1170. Pot and trophy sort at 1006. peek=True lets two peas spy on diners. Set pot=False for an empty counter and prize=False when the cook carries OB.gold_ladle away. The diner bowl is at (468,789).

Run from the film directory with `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 he_inside_test.py ward`. Replace ward with corridor, room or canteen. Sheets show full plates with library stand-ins.
