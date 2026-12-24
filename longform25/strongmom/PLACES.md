# Strongmom places

Import `sm_places as P` before resolving keys. Bake the plate, then call `P.live(s, **options)` once before Scene.flush. The static plate alone omits live objects.
Use `P.marks(key)['stand']`, `P.marks(key)['seats']`, `P.walk(key)` or `P.SL.ppm(key,y)`. All coordinates are on 2400 × 1350. Insert the time before the variant, e.g. `sm_square:day+under`.
Seats below take `s.seat(who,'table',mark)` or `'sofa'` for crate and couch. All other marks are standing. A higher floor y paints later. Use a shot push or drift.
Rebuild a sheet from this folder with `ulimit -v 1500000; FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 -B sm_places_test.py square`. Other names match assets/places_*.jpg.

## sm_square
- Default or +wide gives 40 px/m at the tower. Use state='before', 'moved', 'open', 'cranes' or 'repaired'. Animate shift=0→1 for the 55 px move left.
- Set time=(9,5) through (9,45), lean=0→1 on collapse and phones_down=0→1 to lower phones. Use :night+empty with state='moved' for the overnight view.
- Walk the front strip then approach mom and ben at the near rim. The live tower sorts at 800. +under and +face show the stone with mom left of ben. Face feet are offscreen.
- For a catch use `s.on(who,'lift_over','mom',t=2,over=P.palms(lean,'under',who))` and `P.live(s,lean=lean)`. Match 'face' or 'wide' to the variant. Wide contact only at full lean, default shift, open or cranes.
- +back uses hole=0→1 and stand marks exit and ben. Fire crew at 975. Append +empty for your own crew or spectators. No seats.

## sm_street
- :day or :dusk, +turned for the rotation endpoint, +window for inside looking out. Sill and plant paint at 1500. Stay below y=1216 inside the view.
- Walk from door to front or drive. The shed at 861 takes shed_lift in px. Put Omar above that layer in the opening at x=1990, feet 839 minus lift.
- Silver car at 919 takes neighbor_lift in px. Use neighbor=False for red car shots. Queue sorts at 1040. Keep the front strip clear for walking.
- length=0/1/2/3 gives 0/3/7/13 waiting, soup=True adds pots. +empty hides the line. desk_on=True for service without a sign or number=412 for both.
- Seat boss and lunch at 1090 behind station at 1160. Worktop y=934. stamped=False removes the red stamp when held. P.stamp(c,x,y,p) uses base centre.

## sm_kitchen
- Use :dusk, :night or :sunrise. Walk behind the chair backs from fridge via window to stairs. Use front on the right to get around the table.
- P.live(s,lift=0,tickets=True) puts the dispenser on the fridge. Omit tickets before the ending. Lift in px raises both at depth 931.
- Seats left, middle, right at 1090. Chair backs at 1020, table at 1220. Table spans x=565–1825 with surface y=948.
- Queue table objects at 1221, e.g. `s.put(1221,lambda c:P.jar(c,1195,948,.42))`. Use P.machine(c,x,y,p) for the Tuesday dispenser.
- Picture window faces the silver car and shed. Use the street window variant for the red car reveal.

## sm_beach
- Default mode='sand'. Use mode='gone' for people alone or 'swim' offshore. P.whale(c,x,y,p,t) draws from centre belly, nose right, t in seconds.
- 200 people in four cached rows at depth 988. phones=True swaps buckets for phones. +empty clears them. No seats.
- +behind and +side default to mode='carry' and paint Mom themselves. Pass who for the film's barefoot rig. Do not queue a second Mom.
- Animate x, y and progress (walk seconds) together. Default contact at x=1240, feet y=1150. Scale follows distance. Keep y above 680 numerically.
- Stand marks mom and ben on the sand, shore behind the crowd. Use +empty for crossings. Offshore paints at 575, land at y.

## sm_road
- Rear view. Walk blind → rail → path along the clear foreground. No seats.
- Bus starts centred at (1200,1082). Rear bumper bottom y=986. Draw the carrier on the near side.
- P.live(s,splash=1) cycles mud on the shot clock. Set splash=0 for still mud.
- Use lift in pixels for the release. Lower it before driving away.
- Animate away=0→1. Bus sorts at 1082−360×away. P.bus(c,x,g,p) draws just the vehicle.

## sm_yard
- Use :dusk. The static plate includes all crates and the sign.
- Enter from gate on the right and walk toward ben, then across front.
- Seat Mom with `s.seat(who,'sofa','crate')`. Floor 1100, seat top 1005.
- Kneel at rosie on her left. Keep arms and ice above the upturned box.
- Side stacks sit behind actors. Corner crates sort at 1410. P.crate(c,x,g,w,h,False) gives another inverted box.

## sm_harbour
- Walk edge → mom → omar across the quay. Vessel at 900 behind quay at 925. Use lift in pixels for boat and drainage. Keep lift near 180 to retain the mast.
- +bridge splits the walk zones. Stand omar left at the pin, mom right. No seats outdoors. Bridge draws at 937.
- Animate lift=0→1 on the bridge only. Pivot (632,940), right pin (632+1218 cos a,940−1218 sin a), a=.31×lift.
- +room has piano, mom and guest marks. Use piano_lift and lift in px for piano and sofa, slide for sofa x offset. Keep clear of shifted furniture.
- Seat guest_l and guest_r only at rest. Move sitter rigs with sofa during lifts. Piano depth 976, sofa back 1041 and arms 1147.

## Inserts and loose objects
- P.jar(c,x,y,p,lid) anchors the base. lid=0 sealed, .38 twisted, 1 lifted right. Insert (1200,1064,4.8) keeps lid visible.
- P.ticket(c,x,y,p,number=413,handwriting=None,stamped=False) anchors paper centre. Use p=1.32 for insert or .06 handheld. 412 and 413 have defaults. Override with three answer strings.
- P.car(c,x,y,m,colour='red') uses OB.car base and returns its anchors. m is pixels/metre. P.boat, P.piano and P.sofa use the same units.
- P.crane(c,x,y,tip,hook) takes wheel ground and two xy pairs. P.pot(c,x,y,p,t) uses 250p px/m and shot seconds.
- P.flashback(c,x,y,p,lift) draws tractor and unhurt dog. Lift is in local pixels before scaling. P.tractor and P.dog work separately.
