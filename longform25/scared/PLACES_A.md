# Whitepan • places A

Import `sc_placesA as P` before resolving stages. In sc_kit use `S(key,view,paint,live=dict(...))`. The kit queues live once. For a raw Filmkit Scene call `P.live(s, **opts)` once before flush. A bare SL.bake supplies only the landscape. Use `:day`, `:dusk`, `:night`, `:sunrise` or `+dawn` on each key. Filmkit rejects `:dawn`.
Coordinates are plate pixels at 2400 × 1350. In each set center (1200,1095), left/hero (910,1095), right (1490,1095). Common views are wide, medium, close, low and high. P.views gives raw (cx,cy,width), P.camera gives the Filmkit zoom. Angles are crops of the same projection. Live t defaults to s.u. Drift values are pixels. Use the kit camera push separately.
Each review sheet has day, dusk, night, dawn and two night tests in reading order. See assets/placesA_phone.jpg for 320-wide checks.

## sc_street
- All common views plus house on 12. Step (850,960), window (690,966), road (1220,1160), lake (340,975) at scroll zero.
- 6000 px track. From left to right 12, 8, 9, 1, 2, 3, 4, 5, 6, 7. Feet at (P.door_x(n,scroll),960). Increasing scroll 0 to 3600 moves the camera right.
- curtains 0 open to 1 shut, lights, open, eyes, handle take scalars or dictionaries keyed by integer number. mail_eyes=True adds letterbox eyes. front=False clears the near fence.
- holes=[numbers] includes low fences. fences=[numbers] adds them before departure. sink 0..1 drops 12. collapse 0..1 takes plates left to right. Keep actors ahead of 40+6480*collapse-scroll plus a 540 px margin. Clear the cast before the final plates fall.
- c04_n4 uses `S('sc_street:sunrise','house',paint,live=dict(sink=lambda f:f.p,eyes=False,lights=0))`. For c01_n1 use scroll=3600 and lights={7:1}.

## sc_door
- All common views plus handle. Step (1140,1095), knock (1280,1095), inside (1550,1095). Use inside only with a fully open door.
- close (1410,765,540) for c01_n2, c03_n12, c07_n6 and c08_n7. Closed hand centre P.KNOCK (1440,790). Ben at knock facing right with scale 250/K.PPM and reach={'r':(160/435,-305/435),'l':(-.13,-.37)} at contact. Retract between hits.
- number=7 red, 12 green, last=True yellow 7. color overrides with six hex digits. open, handle, light and curtains 0..1. eyes opens the mail slot, window_eyes controls the side window. drift shifts bike and planter.
- knocks=[a,b,c] takes the three line-derived beat offsets in the clock passed as t. Rings expand at P.KNOCK. Finish them before swinging the door. light=1 lights the crack before opening.
- c08_n7 uses `S('sc_door:night','close',paint,live=dict(number=7,last=True,knocks=beats))`. For c08_n8 switch to medium with light=1 and open=lambda f:f.p.

## sc_living
- All common views plus side and entry. Hide (1040,1000), dog (690,1000), door (1880,980).
- Sofa back draws at depth 1100. Hide adult faces at x650..1350 y1000. side=True reveals the family and dog left of x1270. Pair it with view side.
- Front seats sofa_l (820,1022) and sofa_r (1190,1022) are hip points, floor 1140. Use standard sofa only with drift=0 for sitting.
- open, light, curtains 0..1, number, knocks, throw=True and drift for sofa parallax. Entry isolates the door from inside.
- c01_n3 and c07_n3 use `S('sc_living:night','side',paint,live=dict(side=True,light=1))`.

## sc_hole
- All common views. Lip (1210,1030), fence approach (540,990), plate (1670,1020). Keep feet at y1030 or lower on screen across the middle.
- High frames the rim and close frames the number. Pink water motion follows t. Day, dusk, night and dawn available.
- fence=True places rails and lamps behind the pit. number=7 selects loose brass, number=False hides it.
- dust 0..1 produces a short settling cloud. drift moves the near curb. Keep the plate clear of feet.
- c01_n4 uses `S('sc_hole:dusk','high',paint,live=dict(number=7,fence=True))`.

## sc_newtown
- All common views plus house. Step (850,960), window (690,966), road (1220,1160), lake (340,975).
- Same track as Orchard Street with 7 and 12 swapped. Yellow 7 at x850. Use P.door_x(n,scroll,new=True).
- Day and dawn are warm stone, dusk and night have lit lanterns. Bunting follows t. Day lamps are off.
- scroll 0..3600, open, curtains, eyes, mail_eyes, lights, handle and front as on sc_street. Leave the ground intact.
- c08_n6 uses `S('sc_newtown:night','wide',paint,live=dict(scroll=lambda f:1600*(1-f.p),lights={7:1}))`.
