# Little Kettle cast and props

Import `we_people as P` before reading heights. Use `we_things as T` for the action painters. The shot kit exports both aliases. The shared actor arguments are `c,x,y,t,d,k` with feet in plate pixels, the move clock, facing ±1 and scale. Progress is 0 to 1 except the cumulative rope count. Use the chapter cue clock or `f.u(a,b)` for progress.

```python
from we_kit import P, T
f.put(985, lambda c: T.row(c, ['OMAR','MAYOR',*P.BAND],1160,985,f.T,1,1,f.step(),755,2220))
f.put(1010, lambda c: T.ting(c,1450,1010,f.t,-1,.87,beat=f.step()%1,scarf=True,mic=True))
```

`P.person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose)` returns a rig. Pass `scarf=True` for Ben from c04. The kit handles this for f.on and f.walk. For manual dialogue register the returned rig in f.s.rigs and pass the speaker's mouth from f.face. Use `tool=False` after Omar hands over his screwdriver. A walking pose normally needs world travel from the caller.

BEN, ROSIE, OMAR, PIP, MAYOR, LUND, CHAMPION and DRIVER join P.BAND (DRUM TRUMPET1 TRUMPET2 TUBA TEACHER), P.FIFTY (BIG0 through BIG49) and P.TOWN (TOWN0 through TOWN35). P.PEOPLE lists all 99. The cast module installs the belt, chain, suit stitching, freckles and yawn in the current worker.

## Returning pictures

Use DOOR, REVEAL, TING, BALLOON, CATCH and ROPE from we_kit for the matched camera views. The following calls paint the individual elements.

- c01_n1..n2 — `T.hello(c,618,1040,f.t,tyre=(712+5*sin(2*f.t),626))` for we_street's live truck. For a standalone load use `T.truck_hello(c,x,y,t,d,k,reveal=0,tree=True)`. Reveal 0 hides the hoist and 1 exposes it. `T.truck(c,x,y,k,d)` and `T.hook(c,x,y,k,d)` share a bottom centre at tyre level. Driver uses P.person with move='wave' inside the cab clip.
- c01_n3, c02_n3, c07_n11, c08_n7 — `T.push(c,x,y,t,d,k,fall=0,home=False,scarf=False,draw=True)` uses the door's bottom centre. For the live door use draw=False and (1478,950), d=1, k=.93 at the station or 1 at home. Feed fall to both actors and live layer. `T.door(c,x,y,k=1,fall=0,d=1,home=False)` is 250 by 540 at k=1.
- c02_n6, c06_n3, c07_n12..n16 — `T.ting(c,x,y,t,d,k,beat=0,seated=False,scarf=False,mic=False)`. Strike at 0, withdraw, strike at 1. Hold at -.5. Seated draws the bench, mic adds a stand. `T.triangle(c,x,y,k,d)` takes the cord grip. `T.beater(c,x,y,tx,ty,k)` aims from grip to target, 85k reach. `T.ring(c,x,y,k,u)` starts at contact.
- c04_n1..n3 and c08_n4 — `T.tug(c,x,y,t,d,k,count=5,team=('BEN',),step=0)` takes rope midpoint x and floor y. Returns two lists. Count selects the visible Big Kettle file. `T.nose(c,x,y,t,d,k,u)` releases a short rope section. `T.falling(c,x,y,u,k=1,d=1,count=50)` takes the river centre and nearest waterline. Use a wide crop about 3200k across. The group has five rows and clips at the water.
- c04_n5..c08_n3 — `T.balloon(c,x,y,k=1,shrink=0,t=0,d=1,peek=False)` uses the tie point, height about 1100k. Full at 0, collapsed at 1. Peek opens the eyes. Draw the tether in the set.
- c04_n7..n11 — `T.pip(c,x,y,t,d,k,mode='stand',u=0)` accepts stand, spread, jump and sit. Supply actual airborne feet in jump. Sit includes the pile. `T.through(c,x,y,t,d,k,u)` anchors Ben's feet and includes falling Pip and both leaf layers. Set live pile=False for those combined pictures. `T.leaves(c,x,y,k=1,front=False,burst=0)` uses base centre. `T.catch(c,x,y,k,t,d)` uses the midpoint between palms.
- c07_n5..n16 — `T.pull(c,who,x,y,t,d,k,step=0,rope_y=None,draw=True,steel=False,**pose)` and `T.row(c,names,x,y,t,d,k,step=0,rope_y=None,end=None,spacing=203,steel=False,sync=True,**pose)`. Start feet at step zero. Face the valley and travel -52*d*k per count. Pass f.step() directly. The helpers ease the fraction once. First name is closest to the valley. Default cable height y-230*k. With draw=False paint T.rope(c,points,w,steel), then T.grips(c,rig) on each actor. Use T.cable_grip(c,x,y,k,u,d) between palms and T.fray(c,x,y,k,u) at the last strand for inserts.

## Other actions

All names below take the shared actor arguments unless specified.

- c02_n4..n5 — T.omar holds the screwdriver with angle=-.74 radians. T.screwdriver(c,x,y,k,d,angle) takes the grip. T.schoolbag and T.half_cat(lift=1) include Ben. The hind paws stay on the floor.
- c03_n1..n2 — T.bicycle(who=P.TOWN[0]) holds the returned bike by bars and seat. T.lamp(c,x,y,k,fall,d) uses the base. Avoid a second lamp on the live lamp variant. T.ladder(c,x,y,k) uses the base. T.on_ladder(rung=4,dinner=False) includes ladder, platform, Omar and screwdriver. Dinner adds tray, carton and spoon.
- c03_n3..n5 — `T.wrestle(c,1200,1095,t,1,1,yawn,sweat,table=False)` at depth 1095 uses we_table's two seats and live pads. Default table=True draws its own stools and table on a clear floor. Returns Ben and champion rigs.
- c04_n10 — T.lund includes the rake. T.rake(c,x,y,k,d,angle) takes the handle midpoint.
- c05_n2..n6 — T.lift_chair(lift=0) raises the legs to knee level at 1. T.handoff(u=0) uses ground midpoint. Omar at -d gives Ben the screwdriver at .46.
- c06_n1..n4 — T.band(c,who,x,y,t,d,k,beat=0,seated=False) takes a P.BAND name and includes the instrument or baton. Seated adds a bench. T.drum, T.trumpet and T.tuba take c,x,y,k, with d for brass. Anchors are drumhead centre and mouthpiece. T.microphone(c,x,y,k,d,stand=False,height=290) takes grip or stand base.
- c07_n5 — T.drag(end=None) takes hip x and paving y. Move x with the shot and pass the cable endpoint x.
- c08_n2 — P.hug(c,x,y,t,d,k) returns the library pair with Ben's scarf.
- c08_n5 — T.carry_ladder(move='walk',solo=False,travel=False) takes midpoint x. Use travel=True for automatic travel from the start x, or move x using Ben's walk distance. Solo uses Omar's distance. Both carriers share a planted foot clock.

Review assets/cast_faces.jpg, cast_contact.jpg, cast_pizza.jpg, cast_river.jpg and cast_strip_*.jpg. These are isolated checks. Verify crops, depth, floor height, camera and live layers in the finished shots.
