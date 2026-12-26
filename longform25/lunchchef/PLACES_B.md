# Home and town
Import `lc_town as B` in every worker before stage resolution. Call `B.live(s, **opts)` once before flush.
Use `B.camera(s.stage, view)` with wide, medium, close, low (lower crop on action) or listed inserts. Add drift in the shot.
All positions in 2400 × 1350 pixels. B.marks, B.walk and B.bake follow SL. Stands only unless seats listed.
Sheets use library Ben and Omar as scale tests. Shot owners supply cast, props in hands, snow FX and acting.

## lc_omar
Use :night with party=True for c07, default dark hall with cases for c09.
Stand center and omar in snow, guest at left, gate for exit. Bell and step marks are raised.
Animate opening 0–1, prints 1–6 for departing trail, tracks=0–12 for solo approach. Leave press=0.
Bell target (1010,633), box base (1420,944). Keep actors in front of layer 901.
Views banner, bell, cases and low for footprints.

## lc_home
Use :day for c03 and :night for snowy dinner. Stand center, cook, hall, end, front.
s.seat("OMAR","sofa","fridge") perches him above the magnets.
Pass openings=(0,0,0,0), each 1 open to 0 shut, left to right. Layer 900.
table=True enables left/right sofa seats. Dinner layer 1209, cross at front only.
Views fridge, hall, low. Plates at (1490,963) and (1990,963), paint food after 1209.

## lc_town
Stand center/right, poster or exit. Square starts at 940.
days=28,9,3,1,0 for c04,c07,c08,c09,c10 respectively. Winter defaults on from 9 down.
Use :dusk then :night except :day for c08. Set decimal hour=12 for noon, default 19.
posters=0/1/2, flip=.001 to 1 counts from days+1 to days. Layer 930. curl=0–1 lifts poster corners. For c01 use week=0–6, posters=0, winter=True before clock installation.
Views clock and poster for details, low for square.

## lc_bridge
Use :day for approach, :dusk for jam. Stand west, center, right, east.
Walk along pavement at 955 between traffic 875 and rail 984.
jam=False and bus=x animate the bus centre left to right, ending at 1710.
Default jam=True adds ambulance and cars. flash=0–1 overrides automatic beacon.
Views bus, medic, low. Use the separate bus interior for Gus.

## lc_church
Use :day at three, :dusk at five. Miss Bell at center, leave empty clear.
Enter via aisle and stop at ring. Walk across in front below y1120.
Sofa seats guest and pew. Keep pew vacant when ring=True.
Ring rests at (1830,1005). Candle flicker=0 for still beats. Layer 922.
Views pair, low and ring.

## lc_hill
Use :day and state="hedge", "gone" or "bench" after thaw.
Stand center and right in separate gardens. Cross on pavement via cross.
height=1 to 0 trims the hedge. Layer 1060.
Use sofa seats left and neighbour only with bench.
Views bench and low.

## lc_bath
Stand entry, center or side. Walk y>1010. Cool c06 light.
For practice use reflect="BEN", pose=face_dict. No reflection by default.
Use K.draw with view="back" at center for the foreground as in the test.
Layer 980 includes faucet and glint=.16. Avoid a second front-facing Ben.
Views mirror for reflected face, low for floor.

## lc_door
Use :night. Stand center and omar, then tape and exit. Walk y>970.
opening=0 closed, 1 open. Layer 921.
Animate tape from 0 to 1 as Omar applies it.
Closed label centre (1200,632), knob (1355,652).
Views label and low.

## lc_stairs
Use top, middle, last then bottom at 78 px vertical intervals.
Stand watch or center. Walk across the front at passby.
Animate the fall explicitly between tread zones. Do not use a horizontal walk.
flakes=1 outside, 0 freezes snowfall. Window layer 780.
Views steps and low.
