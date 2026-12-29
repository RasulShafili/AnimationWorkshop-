# Bellwater cast and props

Import ts_people before building the height table in each worker. The shot kit already does this. Coordinates are plate pixels, d is ±1, k is scale, t is the local move clock. Animate u from 0 to 1 within the line. The shot owns camera, depth, dialogue and travel.

```py
import ts_people as P, ts_things as T
rig = P.person(c,'ROSIE',x,y,t,d,k,'talk',bow=True)
T.clap(c,x,y,u,k,light=True)  # separate insert
```

## Characters

P.person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose) returns the library rig at foot position x,y. P.PEOPLE holds BEN 1.71 m, OMAR 1.68, ROSIE 1.55, BELL 1.69, IDA 2.04 and SPANNER 1.92. P.TOWN contains 24 mixed-age extras. Use bow=True for the stage, cord=False to remove Omar's stopwatch and cap=False when Bell loses his hat. Use move='clap' for standing applause. Pass view='back' for a rear view. The garment and hat hooks also apply to K.draw and filmkit seats. P.grip(c,rig,*labs) restores round hands after a prop. With no labels it redraws both.

## Actions

All start with (c,x,y,t=0,d=1,k=1). Pass facial overrides by keyword. Each returns a rig unless noted. Disable matching live props in ts_placesB to prevent duplicates.

- c01_n1–3 P.truck(lift=u,cat=False,ball=False) raises the pickup from the road with two hands. Reverse for landing. Cut to P.truck(reach=u) for the one-hand hold and scoop. ball=False brings the cat to the free hand. Disable both props to animate them separately. P._lift(d,lift,ground) returns the two-hand pose used by the chapter painters, with clearance in unscaled px.
- c01_n4, c02_n3, c08_n2 P.jam(lunch=False,who='BEN',opened=0). Only Rosie gets opened=u. P.pockets(u=1) puts hands away, reverse for release.
- c02_n1 P.fridge() draws the ripped door by the handle. Use door=False in the kitchen.
- c03_n2 P.car(turn=0,lift=1) lifts from 0 to 1, then turns from 0 to 1 using side, three-quarter and front drawings. Lower at turn=1. P.throw(u=0) releases the tree at .29. P.piano(move='walk') follows the carrier's gait. Advance x,y over B.step(i) and use piano=False. P.mechanic() includes the long spanner.
- c04_n3 P.wrestle(u=0,ben=None,ida=None,released=False) draws both seats and table at floor midpoint x,y. Set table=False in the fair. Ben wins at 1. Pass pose dictionaries for ben and ida. Returns (Ben, Ida) or just (Ben,) with released=True for the empty opponent chair.
- c04_n5–7, c08_n4 P.bear(drop=0,who='BEN',move='idle') carries the bear. Use move='walk' with travel. At drop=1 the bear rests at x+d*(.551*H+64*k), y for Ben.
- c07_n7–10 P.brace(view='side',slide=0,uphill=False) supports side, face and back. H=K.height('BEN',k). Side palms at x+d*.433*H, y-(.49 or .602)*H. Override reach with actual rim intersections in H units. Shot draws wheel. Slide is trail length in H, move the actor backwards. Uphill uses walk gait, advance with M.pose('walk',t,d,'BEN')['travel']*H.
- c07_n12–16 P.rescue(u=0,ida=False,ben=None,rosie=None,iron=None) returns (Ben,Rosie,Ida or None). Ledge top y. In the catch at u=0 the sock lands about 275*k px toward d from Ben. Use ida=True and animate u for the pull. The three overrides are pose dictionaries. Ben's approaching wrist locks to Rosie's at .40H forward reach.

## Returning inserts and loose props

Use the uppercase ts_kit shot factories for repeat framing. T painters take (c,x,y,...) at the insert centre unless stated.

- clap(u,k=1,light=True) contacts at .37. Pass False for the spent clap. pockets(u,k=1), jam(u,k=1,lunch=False), count(n,k=1,angle=0). Count uses the lit number's baseline, so place it on a road, wall or object.
- watch(value='10.00',k=1,wrist=False), dial(k,value,wrist) for just the clock, ticket(k=1,crossed=True), bolt(k=1,angle=0), spanner(k=1,angle=0), cap(k=1,angle=0). Angles in radians.
- van(k=1,d=1,roll=0,sink=0,wet=0,driver=False,t=0) at centre ground. Roll is signed travel divided by 88*k*d. Sink clips below y. Set driver=True for Bell inside the window. Wet and sink are fractions.
- pickup(k=1,d=1) at chassis underside, tyre bottoms y+107*k. wheel(r,roll=0) hub centre. ball(k=1), cat(k=1,d=1,t=0) and bear(k=1,d=1) at ground. fridge(k=1,d=1) at grip. jar(k=1,lunch=False,opened=0) at centre.

Review from this folder with `ulimit -v 1500000; OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 ts_people.py action action_strip`. Groups are cast, small, hold, big, lift, push, action and extra. T.review() draws the insert sheet.
