# Gull Rock coast
Import gr_storm as P in each worker. Call P.live(s, **opts) before flush. Time t defaults to s.u in seconds.
Use P.camera(key,view), P.walk(key), P.marks(key). Add shot drift. All coordinates are 2400 × 1350.
Rain defaults on in storm scenes. Set rain=False to suppress. Wind defaults to 1. Flash takes opacity.
Enable beam=True only from c10_n11. Pass light=dict(phase=...,origin=(x,y),period=5) or s.put(1450,P.beam(s.u)).
For continuous cuts pass elapsed t. Far, middle and near rain sort at 650, 970 and 1500. Fog takes opacity.
Tests use gr_people as stand-ins for scale. Follow lines.py for who is present. Moving seats take a name or fn(c,x,seat_top,t,scale) in local space facing right.

## gr_sea
Use gr_sea+moon and P.live(s,boat='swan',ride=dict(crew=['BEN','OMAR'])) for both seats.
On +gold use ride=dict(crew=[None,'OMAR'],pedals=False,lift=185), swimmer=dict(x=740). Lift in pixels.
On +storm use x=1990,height=26,boat='ferry',ride=dict(scale=.47,tail=12). Deck crew callbacks receive feet.
On +fog use boat='row',ride=dict(crew=['FINCH'],stroke=1,d=1,wake=.4). All boats support x,y, ride scale,d,wake.
Sea marks stern,center,bow are water references only. No dry walk. Wave offsets use P.wave(x,t,height,phase,wind). Boat 810, surface mask 1300.

## gr_seawall
Use gr_seawall+storm and P.live(s,crack=.6,gap=1200,braces=(532,1800)).
Animate crack from 0 to 1 and back, move gap when shut. Slide in pixels, 0 to 16 at impact.
Back marks left,center,right at y1000. Use arthur on +end and street on pavement. No seats.
On +long use last=1 for a wall-length wave. P.holds() yields 50 x,y,scale marks. Override pusher(c,i,scale,t) at local feet 0,0.
Use +crest for spray and +after for wet dawn. Breaker at 120, stone at 730, long crowd at 750. Keep actors ahead.

## gr_flood
Use gr_flood+square and P.live(s,y=1030) for the car. Rosie at rosie or center. Rung is on the ladder.
Use +street with piano=True,x=1170 for the fence crossing. Stand at chimney. Piano lid in local space at y=-312.
For floating contacts use P.afloat(x,y,t,dict(height=14,phase=0,wind=1)). Piano rolls an additional -.07 rad.
Stairs start (1475,1050), advance (+88,-60) per tread through hill. Step is tread four. No seats.
Buildings, ladder, car, fence and steps are behind actors. Piano sorts at 928, floodwater at 1250.

## gr_elsie
On +window put Elsie at seat=(649,730),scale=.78, depth 920 behind trim 950. Ben at visitor or roses.
Use +tea or +both and s.seat('ELSIE','table','elsie'). Add arthur facing left only on +both. Table at 1140.
P.live(s,visible=(True,True)) sets cup visibility indoors. On +evening use open=0..1 and stage Arthur at center.
On +flood use P.live(s,x=1430,ride=dict(scale=.73,crew=['ELSIE','FINCH'])). Water y853. Lamp toggles the window lantern.
Scarf runs from start=(0,795) to (2100,643), sag=64,tension=.35,scarf_z=985. Use scarf=False or boat=False for inserts.

## gr_hill
Use gr_hill+road for the fork, with P.live(s,wind=.8) for the windblown petals.
Walk between road and center or stage the uphill decision at turn. No fixed seats.
Use +dawn or +fog and P.live(s,x=1805,ride=dict(scale=.89,wake=0)) at the landing.
Stand at shore for Arthur. Increase x for departure and enable wake=1. Set boat=False for the empty pier.
Water 120, ferry 730, wave mask 790, dock 910. Keep people above 910 and left of the bollard at x1327.

## Index
Append one state with a plus sign. First is default. Every place has wide, medium, close and high.
For elevated perspective append +withhigh to the listed angle state and call P.camera(key,'high').
Use the higher horizon with the named framing. Other states retain their normal geometry.

| Key | Additional views | States | Elevated example |
| --- | --- | --- | --- |
| gr_sea | — | moon, gold, storm, fog | gr_sea+moon+withhigh |
| gr_seawall | gap, far | storm, long, crest, end, after | gr_seawall+storm+withhigh |
| gr_flood | stairs, keys | square, street | gr_flood+square+withhigh |
| gr_elsie | seat, cups, door, pane | window, tea, evening, both, flood | gr_elsie+both+withhigh |
| gr_hill | landing, fork | road, dawn, fog | gr_hill+dawn+withhigh |
