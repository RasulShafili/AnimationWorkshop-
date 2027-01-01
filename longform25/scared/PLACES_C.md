# Whitepan sets C

Import `from sc_kit import S, C`. S calls C.live once before flush. Raw filmkit uses `C.live(scene, **options)`. Animation controls use 0..1 unless marked otherwise. Pass `lambda f: f.p` for a line-local ramp. Use `:night` for teal nights. A bare bake omits crowds and live chairs. Use `+motion` with live options to avoid baking scenery twice on animated shots. Set `state='market'` etc. in live to override the variant.
Plate pixels are 2400 × 1350. Common views are wide, medium, close, low and high, all crops of one perspective. Common marks are stand and center (1200,1095), hero and left (910,1095), right (1490,1095), except on sc_cut. Use `C.camera(key, view)`, `C.marks(key)`, `C.walk(key)` and `C.SL.seat(key, seat)`. See assets/placesC_*.jpg for examples, in reading order from C.cases.

### sc_square
- Views include clock (1200,223), bell (1200,380), high over the acting circle.
- Marks include tower (1440,790), ring (1200,925), exit (2070,1095). Run right along y1095.
- States are :night+market, +stopped, +empty, +sinking and +dust. The central disk and right exit remain solid.
- Live accepts crowd bool, stop, sink, dust, rings, swing phase and clock=(3,19) or '9:00'. Sink or dust clears the dancers.
- c07_n14 uses `S('sc_square:night+motion','high',paint,live=dict(sink=lambda f:f.p))`. For c07_n18 use +dust and animate rings.

### sc_hill
- Views include town (1040,490), bus (1970,826) and high.
- Marks include road (650,990), bus (2000,1010). Keep principals between x900 and 1490. Clear crowd for the bus insert.
- States are day, :night+lights, :night+dust and +lake. The last hides bus and crowd.
- Live accepts crowd and bus booleans, lights, sink, dust and rings. Seven bands hold 304 houses, outside first.
- c07_n9 uses `S('sc_hill:night+motion','town',paint,live=dict(crowd=False,bus=False,sink=lambda f:f.p))`.

### sc_pump
- Views include wheel, note, map, photo and stairs. The note, map, stick and portrait use sc_things.
- Marks include wheel (647,1010), switch (966,1010), map (1330,1010), stairs (1840,1060).
- States are :night, :night+running and :night+flood. The default wheel is off.
- Live running sets rotation speed and switch position. Water covers the stair treads from the bottom up.
- c06_n4 uses `S('sc_pump:night+motion','wheel',paint,live=dict(running=1))`. Cut to note for the signature.

### sc_cut
- Views include mine and bed. The street uses a separate horizon at y235.
- Marks are center, stand and bed (1200,451), left and hero (774,451), right (1640,451). Only y410..461 is walkable.
- States are day, :night, +thin and +flood. The bed already contains the sleeping hero.
- Live accepts water, thin and wave. The last carries three arcs up the riser into the mattress.
- c06_n6 uses `S('sc_cut:night+motion','wide',paint,live=dict(water=.7,thin=.6,wave=lambda f:f.p))`.

### sc_hall
- Views include stage and row. Use stage (1200,726), door (490,802) and aisle (1200,945).
- Seats r0L0..6, r1L0..5, r2L0..4, r3L0..3 and R equivalents use floor y829/938/1070/1240 and hip y774/867/979/1123. From x1200 move left or right 410 plus index × 115/139/163/187.
- States are closed and +open. The live audience leaves r3L0 empty. For a named sitter reserve their seat in empty and use f.sit with move='sit'.
- Live accepts door, lean, shoes, crowd bool and empty tuple. With crowd=False the chairs remain.
- c05_n3 uses `S('sc_hall','wide',paint,live=dict(door=lambda f:f.p,lean=lambda f:f.p))`. Use shoes for c05_n4.

### sc_lake
- Views include house (1860,572) and high. The path climbs right.
- Marks include path (1600,991), steps (1960,912). Seats ledgeL and ledgeR have x950/1390, hip y964 and floor y1070.
- States are day, :night and +ledge. Use the ledge variant for either seat.
- Live accepts ledge and torch booleans. Torch supplies a moving reflection on the water. Add the hand torch separately.
- c03_n7 uses `S('sc_lake+ledge','medium',lambda f:(f.sit('BEN','ledgeL'),f.sit('JUNO','ledgeR',d=-1)))`.
