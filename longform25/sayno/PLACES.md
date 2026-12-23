# Say No places

Import `sn_places as P` before resolving stages in each worker. Existing `SL.bake(stage)` handles the registered static plates.
Queue `P.live(s, ...)` once per frame on the chapter's Filmkit Scene, before its normal flush. Use shot seconds `s.u`.
Query `P.marks(key)`, `P.walk(key)` and `P.camera(key, view)`. Walk polygons describe fixed scenery. Keep moving actors clear of live props.
Review from this directory with `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 sn_places_test.py kitchen`. Substitute any sheet stem without `place_`.

## sn_kitchen
Use `:day` at breakfast, `:dusk` in the evening and `:night` at c06_n9.
`P.live(s, boxes=26, frame=False)` reaches the pendant at c03_n10. Earlier counts are 0, 1, 4 and 11.
At 400 keep Ben on path or hall. Use `s.seat("ROSIE","sofa","stairs")` at the left.
Use sofa on table_l/table_r and table on end_l/end_r. The table sorts ahead of all four.
At c08_n5 use frame=True and view page. Other views include table and stairs.

## sn_bakery
Use `:day` before closing and `:night` at c04_n4.
`P.live(s, rolls=900)` fills 80 shelf positions then spreads the rest on the floor.
Use till behind the counter or bell at its open end, hero for Ben, door on the right.
The counter and bread rows sort by floor. Keep the catch between bell and hero.
Use view catch and seat stool. Mrs. Bell is free when Ben returns.

## sn_front
Use `:night` at c04_n3 and `:day` at c08_n2.
`P.live(s, light=True, blind=0, inside=baker_id)` clips the supplied cast ID behind glass.
Increase blind from 0 to 1 in shot seconds. Set light=False for the CLOSED sign.
Use hero outside, door for the entrance or left for an approach. Seat bench sits beside the bookshop.
Use view blind. The bell mark is a reference for the glass. Avoid adding a second baker.

## sn_studio
Use `:day` for warm studio lighting even during the night broadcast.
`P.live(s, smiling=False, lamp_fall=0)` supplies 40 seated spectators and the hanging light.
Seat Ben on gold with sofa. Use host and camera for the host and operator. Views are air and lamp.
Switch smiling=True at c06_n3. Advance lamp_fall linearly from 0 to 1 at c06_n5 for an accelerating drop.
For the operator pass `over=dict(emo="smile",face_yaw=0), after=lambda c,r:P.tears(c,r,s.u)` to s.on.

## sn_town
Use `:night`. `P.live(s, people="smile_still", fire=True, lost=True)` includes the owner and boy.
At c06_n6 use views lost and shop. The flame stays on the cafe awning. The owner waves.
Use people=None for an empty street. Only after c07_r2 use "shock", then "run" in a fresh beat.
The boy and owner marks match the live cast. Keep Omar out of this crowd.
Use left, center, right or front. Seats are bench_l/r and cafe_l/r. The cafe table sorts over sitters.

## sn_gym
Use `:day` at c03_n2 and `:night` for the return at c04_n7.
The mat, climbing ropes and clock are static. Use view pike.
Use mat for Pike, coach for the observer, hero_from and hero_to for the cross.
The mat is flush with the court. Supply Pike's exercise in the shot.
Use bleach1 or bleach2 with sofa for the right bleachers.

## sn_chess
Use `:day` at c02_n3 and c03_n5.
Use table on seats left and right for the original two members.
Add Ben with sofa on president for the third member.
The board and pieces are in the table front layer. Use view board.
Use door, hero or other outside the chair blocks.

## sn_zoo
`P.live(s, pose="waddle", d=1)` moves Kevin from kevin by 0.6 body heights per second.
Other poses are idle, look, held and None. Use views pool or hold, seat bench and marks hero or keeper.
The held option draws Omar at omar with both hands around Kevin. Omit a separate Omar.
For a speaking Omar use pose=None and `s.on("OMAR","idle","omar",over=P.HOLD,after=lambda c,r:P.held(c,r,s.u))`.
Elsewhere call `P.kevin(c,x,floor,height_px,s.u,"look")` through s.put at floor depth.

## sn_engine
Use `:day` at c04_n2 and view cab.
`P.live(s, driver="BEN", flash=True)` clips Ben inside the windshield with both hands on the wheel.
Omit driver for an empty cab. Seat passenger accepts sofa. The dashboard sits in front.
Use hero and crew beside the vehicle. Keep walkers outside the truck block.
Use a camera push for the front insert. The street plate is stationary.
