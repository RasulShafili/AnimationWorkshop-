# Gull Rock prison sets
Import `gr_prison as P` before camera lookup in every worker. Call `P.live(s, **options)` exactly once per frame, including stills. Baked plates alone omit live scenery. Depth increases with feet y. All sets have left, center, right and SL.walk polygons. Use SL.camera(key, view) and add the shot drift. All progress values run from 0 to 1.

## gr_cell
- `gr_cell:sunrise` faces the window from the entrance. `+reverse` faces the iron door. `+side` shows both. `+bed` looks past the near quilt. `+outside` has a cliff shelf at y1100. `+window` fills the frame.
- `P.live(s, open=p, lamp_on=True, bar_z=700)` puts the window at 150. Set lamp_on=False when the light dies. Weather follows storm unless overridden by weather=False.
- `x,y,k=P.windows[v]` for variant v (empty string for default). Thumb centers are (x+k*(320-160*p), y+250*k) and (x+k*(480+160*p), y+250*k). Draw thumbs above bar_z and outside body below. Use only P.bars for this window.
- Walk x735–1665, y945–1330 around the table. Seats ben and arthur are for normal interiors, with hanging feet on the mattress. Avoid ben on +bed. Marks door on +reverse and sill on default. Use +window for inserts only.
- `P.live(s, door_open=p, drawer=p, suitcase=False)` opens the reverse door and drawer and frees the case for hand animation. Default case at (1728,981), depth 1120.

## gr_hall
- `P.live(s, mood='line', hide=[211], days=3, hour=7, minute=0, scarf=True)` leaves Ben's prints. Default mood=None leaves the room free. Use scarf from c04_n12.
- Use gr_people.LINE indices 0 Arthur, 1 Tina, 2 Finch, 3 Boris, 211 Ben. P.spot(i) gives feet for the twenty P.FRONT slots at scale .64. Rear spots are head centers. Hide anyone drawn separately.
- `mood='read'` builds long tables. For a seated pair use +breakfast with mood=None and seats bench_l and bench_r, table depth 1180. Other moods are hostile, listen and look_left.
- Board at (655,68) and clock at (427,227) draw at depth 100. Set days=9,4,3,None or 365. wipe=1 clears all names. +stairs replaces the board with a door controlled by door_open.
- Marks stairs, laundry and warden. Walk y942–1330. Keep Holt in front of the crowd at depth >1130. Use camera gap for both counts.

## gr_yard
- `P.live(s, fall=p, hour=6, minute=45, beam=False)` on gr_yard:storm. Run p smoothly across c10_n5. Slab rotates outward, impact near .72, splash clears at 1.
- +hole starts open. +fog adds fog=1. Set beam=True from c10_n11, flash for lightning, gate for opening. Weather follows storm. Set wet=False on dry days.
- `P.live(s, mood='line', hide=[2], state='muddy', fall=1)` leaves Finch's slot next to Tina. Same spot, scale and gap camera as hall. Default crowd state wet.
- Walk x45–2010, y949–1330. Marks gate and push. Seat stone on the right block. Keep the central lane clear to see the impact.
- Sea, clock, wall and fog at 50, crowd 1130, rain 1800, flash 1900. Use state='dry' for dry actors.

## gr_corridor
- `P.live(s, index=2, open=p)` slides door 212. Numbered marks cell0 through cell5 run from 210 through 215.
- `P.live(s, removed=[0,1,2])` reveals beds and windows behind removed doors.
- +bare or doors=False removes all six. +gallery adds an iron rail, also works with doors=False.
- Panels at depth 80, foreground rail at 1450. Use seat bench on the right.
- Walk x45–1940, y947–1340. Approach the last two doors along the back edge above the bench.

## gr_rock
- `P.live(s, beam=False, gulls=9000, lamp_on=True)` sets the flock and town light. Storm defaults to lamp off.
- +cliff puts the barred window at (186,96), scale .92. Animate open. Use guard below the window.
- +landing uses the island wide with the dock in front. Seat post on the rope bollard. Walk x721–2290, y1024–1340.
- +fog adds fog=1. Use beam=True for the turning light. Set weather=False to suppress storm rain.
- Island and dock at 100, close gull at 1164, cover rock at 1200, rain at 1800. cover=False clears the left edge.

## Index
All keys support wide, medium, close, high and seat. High and low are framing presets. Use +variants to change scenery.

| Key | Extra cameras | States and variants |
|---|---|---|
| gr_cell | low | sunrise, day, night, storm · reverse, side, bed, outside, window |
| gr_hall | board, clock, gap | sunrise, day · board, stairs, breakfast · line, read, hostile, listen, look_left |
| gr_corridor | low | day, night, storm · gallery, bare |
| gr_yard | gap, tower | storm, sunrise, day · intact, falling, hole, fog |
| gr_rock | island, cliff | night, sunrise, storm, day · cliff, landing, fog |
