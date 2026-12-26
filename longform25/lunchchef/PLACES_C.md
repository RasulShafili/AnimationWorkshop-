# Finale staging

Import `lc_people` and `lc_final as C` before stage lookup in each worker. Call `C.live(s, **opts)` once before flush. Use plain stage keys. Light and weather are live. All use 2400×1350 coordinates, `t` defaults to scene seconds. Use continuous seconds across cuts. Set camera separately with `C.camera(key, name)` and add shot drift. All have wide, medium, close, high. Travel sets use `view="high"` with near_l and near_r on the landing or aisle. Use the indicated paths within the registered floor union. Scene sorts people by feet over the live environment at 0. Seats take sofa or sad_sofa.

## lc_stadium
- `C.live(s,view="pitch",screen="19:00",rope=.3,snow=1)` places the pot behind left/right. Rope runs 0–1. Screen accepts text or fn(c) clipped to x920–1480 y61–338.
- `view="high",blue=1` looks down from deck and ladder. Add the oar and steam with the actors. Use view="mic" at mic, mic=False for handheld. Walk across y1170.
- `view="row9"` or "row30" fills seven seats except free=(2,3,4). Put Gus or Bell at s2, leave s3 empty and use s4 for another lead. Set free explicitly for different blocking.
- Animate spoons, cry and phones separately 0–1. Hold phones=.005 for one, .01 for two, 1 for all. Stage Dex and named hands separately in close shots.
- `view="steps"` descends top to foot on (690+100i,730+37i), i=0..11. Use view="door" for the truck at door. Snow paints at 1400. Extra cameras pitch, row9, row30, steps, screen.

## lc_station
- `C.live(s,view="stairs",clock="19:59",depart=0)` climbs first to last at (258+78i,1062-30i), i=0..9.
- Use default view for platform. Increase depart from 0 through .64 for shrinking red lights, then to 1 for the hill and disappearance.
- Walk left to right along y1200, stop at edge or lamp. Bench seats bench and end. Use parked=True for distant Gus and bus.
- `C.live(s,depart=1,clock="20:00",snow=1)` holds the empty line. Set sunrise=True and supply morning clock for dawn.
- Additional cameras stairs, hill and clock. High looks down over the empty line from the footbridge.

## lc_train
- `C.live(s,speed=550,snow=1)` moves the forest and poles behind glass. Supply t for continuous travel.
- Seat Omar at omar and Walter at walter. Spare seat spare. Use window for the exterior insert.
- Walk left to right at y1240 in front of seats via aisle. Hold lunch box and phone in actor layers.
- `C.live(s,stop=True,sunrise=True)` holds the quiet station beyond the window. Snow continues outside.
- For deceleration drive t by integrated travel at constant speed before cutting to stop. High reverses along the aisle.

## lc_bus
- `C.live(s,state="racing",door=0)` uses driver, passenger and guest seats. Door opens to 1. Set distance=0 while boarding.
- Gus at driver uses `over={"reach":{"l":(-.195,-.42),"r":(.195,-.42)}}`. Wheel and dashboard at 1390. Disable with wheel=False.
- `view="outside",riders=("GUS","BEN")` clips riders to glass. Use window camera. Parked curb to door at y1110. Avoid duplicate riders.
- States normal, racing and wedding. Racing defaults to distance=t*1210 px and snow=1. Distance drives scenery, wheels and spray.
- Wedding aisle uses left/right at y1180 and lc_people.wardrobe for the couple. Outside wedding riders dress automatically. Extra camera aisle.
