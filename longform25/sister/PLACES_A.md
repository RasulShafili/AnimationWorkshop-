# Port Gladys set index
Import `si_town as P` in each worker before stage lookup. Use `SL.bake(key)`, queue `P.live(s, **controls)` once and let Filmkit flush.
All keys support wide, medium, close and low. Use `P.camera(key, view)` with a shot push or drift. Low is a crop. Times of day include day, sunrise, dusk, storm, night and red.
`P.marks(key)` gives stand and seats, `P.walk(key)` gives floor polygons. Coordinates use 2400 × 1350. Live time defaults to s.u and accepts t for continuity.
`P.lava(t, level, top=985, bottom=1350)` returns a Cairo painter. Live scenery queues surfaces behind actors at depth 20 and warm light over them at 2000.
From sister run `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 si_town_test.py steps` and substitute town, tower or gladys.

## si_steps
Use poster on sunrise for c01_n1, dusk for the warm c02_n5 memory, storm for c05_n6 and day for c08_n5/n7.
Reuse hero on the landing for every age. Walk left through hero and friend to right. Seat chair is on the left.
Default poster looks up to school. Use +high with high for the reverse descent. Use strip on default hero for all four ages.
Use +side with poster for the full run or track a tighter crop. Only step0 to step23 and the chair apply here.
STAIRS[i] = (555+78*i,1046-29*i). Allow 23 intervals at 0.36 s per step for 8.28 s.
Drive foot contacts by tread index. Scene.walk keeps a fixed y and cannot climb. Other variants use landing marks only.
Birds drift with wind=1. The distant rail and chair are baked.

## si_town
For c07_n1 use sunrise+party, level=0 and front_x=550+820*u with eased line progress u in [0,1].
P.front(t,x) returns the same painter if queued separately at 21. The pot travels with the nose.
Place people at wrong (bakery left) and safe (statue right) during the crossing. Clear both before full flood.
The uphill road enters behind the stall beside the left lamp. Use the same wide angle for the van approach.
Use +party for c03_n5 and c07_n1. Set party=True, cake=True and animate level from 0 to 1. Use red+lava for c07_n5.
Walk hero to friend to front on dry pavement only. Seat chair is at the right. Counter mark is behind the bakery table at depth 1075 when dry.
Use route with +roofs or +lava. Jump roof → lamp → bus → statue. Keep bus_x=1410 for the registered landing.
Use bakery and cake crops. Flags respond to wind and candles flicker. Bus paints at 10. Flooded table paints at 15.
The street is the same plate across variants. The bakery is an exterior stall with open space below the counter.

## si_tower
Use gap for c07_n15–17 both ways. GAP gives edges 640 and 1680 at y 855. Match these to the garden in the shot kit.
Walk run to hero on the left and land to friend to back on the right. No floor in the gap and no seats.
Use red+lake for c07_n12, level=0..1 for rising fire and swing=.18 for bell amplitude in radians.
Bell paints at 5. Use bell for an insert and pair on the right for the return dialogue.
Keep actor scale at the takeoff value during the jump. The arc belongs to the shot.

## si_gladys
Use wide for c02_n1 and c03_n5, night+breath for c04_n8, sunrise+mouth with burn=.72 for c06_n8.
Use +rumble, +smoke, +mouth, +sparks and +river or animate eruption=0..1. Breath is a separate glow preset.
Use crater or socks for details. Wind controls sway, burn controls flames and level overrides the river. All three parameter names are lowercase.
Walk hero to left or right to friend on separate roofs. No seats. Keep the centre clear.
Vent and stones paint at 3, laundry at 7. The foreground pool stays below the roof marks.
