# School locations

Import `lc_school as P` in each worker before resolving keys. Use SL.bake and Scene as usual.
Call `P.live(s, **opts)` once before s.flush(). Time is s.u in seconds. Static plates omit the live furniture.
P.marks(key), P.walk(key), P.camera(key, view) follow SL. All have wide, medium, close and high.
High crops the elevated master. Add your shot drift or push. All coordinates are on 2400 × 1350.
From lunchchef run `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 lc_school_test.py kitchen` or substitute cafeteria, gate, field.

## lc_kitchen
Use `lc_kitchen+sink+withsnow`, +stove, +hatch, +door or +table for near tap, pots, shutter, door jambs or deep prep surface.  
Rear bay0–bay3 run left to right. See P.angles for station order. Default stove/hatch/sink/door. Use left, center, right between rear 912 and front 1340.  
Use +sack+withsnow for `s.seat(grubb,'sit','sack')`. Door leaves the floor clear. Sack frames the lower left with potatoes. Default pot and sign crops target the rear wall.  
Use +steam for ordinary white vapour, +cold for steel snow, :night for one lamp, +c13 for Frank and sign. Append +withcold, +withsnow or +withc13 to angles.  
`P.live(s, water=True, shutter=.4, steam=False)` controls tap, shutter 0–1 and rear pots. Pass mood='SAD. AND ALSO FINE.' for the hatch sign. Supply Ben’s coloured steam separately.

## lc_cafeteria
`P.live(s, count=2000, mood='dance')` draws the hatch and distant pupils plus 12 rigs at 905. Set count to 600, 900, 2000 or 6000.  
Use mood eat, dance, hum, swans, sleepy, cry or still as option or +variant. +grey defaults to still. Append +withsnow for snowy windows.  
Use `s.seat(nia,'table','left',eat=False)` and right for a companion. Chairs at 1090, table 1305. For the theft use chair=False and stand at wall.  
Use crowd=False for clear radiator and serve marks. Walk aisle to center in front. Views wall, sign and radiator. Use shutter=0–1 or cook='A BIT IN LOVE' for the c13 sign.  
Use `lc_cafeteria+c13` for default NERVOUS. The wall seats are separate from the crowd. Supply named pupils, hand props and final actor colour grading in the shot.

## lc_gate
Use `lc_gate+line` for the queue past the bus stop and two customers afloat. Plain key leaves paving clear. Use :dusk for window lights or +snow for winter.  
`P.live(s, queue=20, boat=True, bob=1, advance=.3)` moves water at 737, pupils at 747–1000 and boat at 1128. Ease advance from 0 to 1.  
Stand gate, stop, bank or cross left to center to right on dry paving. Use bench with sofa at the shelter when the queue is off.  
Pass broken=1 then 2 for the panes at (75,581) and (248,581). +broken shows both. +fixed shows the replacement glass.  
Use panes, stop or boat crops. Add the football, moving bus and named people in the shot.

## lc_field
Use `lc_field+mud` for autumn and +fog for the 0–0 match. Use +snow for the buried goal and +aerial without people for the untouched pitch.  
Walk left to right across center, stand keeper near the net or spot in front. No seats. Views goal, boots and clock.  
`P.live(s, fog=.8, clock='100:00')` layers the scoreboard and moving mist at 880 and foreground haze at 1360. Supply clock text per shot.  
For +snow use `P.live(s, drifts=['left','right'], depth=1, flakes=80)`. Ease depth 0–1. Moving people take (x,y) pairs instead of marks, snow sorts at y+2.  
Leave drifts empty without actors. Supply the ball and keeper contact in the shot. Aerial is an overhead insert with its own scale.

## School inserts and live layers
- Use +stove with a solo cook at right. Steam defaults on here. Pass steam=False before adding Ben’s coloured steam or showing cold food. +sink looks past soap and dishes, water=True opens the tap. +table and +corner share the two-wall view. +sack keeps the Grubb seat.
- For a kitchen hatch, pass mood='dance' or any cafeteria mood. Other mood strings still set the cook sign. Combine a sign with hall_mood='hum'. Night empties the hall. crowd=False removes pupils. shutter=1 closes the slats.
- In the cafeteria, server=draw_ben calls draw_ben(c,t) in plate pixels behind the sill and shutter. Fit the head within x=816–1584 and y=278–543. The sheet uses a stand-in at (1200,716), scale=295/K.PPM. Avoid adding the same actor at serve.
- Use lc_cafeteria+low for dancers, +six for a close row in any mood and +gallery for the high corner. These are wide inserts with their own furniture. Skip wall seats and named actors. Pass crowd=False on +gallery to show all the empty tables. Swans walk instead of sitting.
- Run the sheet command above with views for the new hall inserts. The four relevant sheets are placesA_kitchen, placesA_cafeteria, placesA_views and placesA_field in assets.
