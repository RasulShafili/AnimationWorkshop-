# Daisy C sets
Import `dy_placesC as C` or use `from dy_kit import *`. The kit calls `C.live` automatically once per scene frame. Plain Filmkit scenes need `C.live(s, **options)` including when all options are defaults. The bare plates omit moving objects. For manual composition, merge `C.parts(stage,t,**options)` by floor y with people and plate fronts. Coordinates use the 2400 × 1350 plate.
Every key includes wide, medium and close. Extra views below. Use +evening or :dusk, +morning or :sunrise. Marks are standing unless listed as seats. See assets/placesC_*.jpg.

## dy_canteen · c02_n10–12 and c06_n1–4, n10
- Views include hatch, menu, pot, table and pencil.
- Marks include center, plum, pot, queue, menu. Use seats ben and remy with sofa. Hatch top y=645. Menu pin (1910,519).
- Day by default. Use +evening for the single kitchen lamp. Set inside=True with PLUM at pot for scrubbing. Otherwise place her at plum.
- Live controls are swing in radians (automatic by default), near, focus, turn, steam and fill from 0 to 1, inside and letters booleans. Keep letters=False through c06_n2.
- Use `S('dy_canteen+evening','pencil',lambda f:None,live=dict(near=1,turn=1,swing=0,focus=lambda f:f.u(0,.5),letters=True))` for c06_n3. Use T.ins_fit at c06_n4.

## dy_home · c03_n9–12 and c05_n1
- Views include fridge, pot and table.
- Marks include center, dot, ben and fridge. Seats left and right. Table surface y=824–880. Yellow pencil centre (1159,721).
- Evening by default with zero drawings. Use +morning for nineteen.
- Live controls are dragons=0..19, pot=True for the cup of forty and extra=True for the added yellow half. `C.dragon(c,x,y,size,i)` paints one drawing without paper, centred, i=0..18.
- Use `S('dy_home','pot',lambda f:f.on('DOT','dot','point'),live=dict(extra=True))` before she takes it. Turn extra off at the handoff.

## dy_empty · c02_n2–3, c06_n9 and c08_n5
- Views include case, track, first and last. Track horizontally from x=480 to 1920 at y=590 and width 950.
- Marks include center, left, right, dot and crow. The single glass case is at (1200,598.4), 400 pixels per metre.
- Night by default. Use +c08 or +full for the two staggered rows of ten and nine.
- Live controls are inside='his' for the stolen pencil, inside=None for empty, open=0..1, case=False to supply your own and dust=False to stop motes. Only dust affects the gallery.
- Use `S('dy_empty','medium',lambda f:f.on('CROW','right','think',-1),live=dict(inside=None))` after the theft.

## dy_hall · c01_n4 and c02_n2, n4
- Views include clocks, piano, stairs and curtain.
- Marks include center, hide, stairs, piano and clock. Hide sorts behind the live drape, y=1100.
- Night. At hide the closed drape leaves an eye and shoes visible. Use curtain=.28 for a wider peek.
- Live controls are curtain=0..1, torch=True for a wandering beam, False or (x,y), shadow=0..1 for the approaching silhouette and reflection=None or the reflected Ben x coordinate.
- Use `S('dy_hall','curtain',lambda f:f.on('BEN','hide','think',-1),live=dict(torch=False,shadow=lambda f:f.p))`.

## dy_hill · c02_n1, n4
- Views include house, gate and wall.
- Marks include center, gate, wall, behind and run. The left wall cap is at y=546 and the gate spans x=695..1705 at y=1030.
- Night by default. Use :day or +day for the dare.
- Live controls are angle in radians (0 shut, positive away) and birds=True. The wall occludes actors behind y=1032.
- Use `S('dy_hill','wide',lambda f:f.on('BEN','wall','think'))`. Stage the climb separately with the wall cap as the contact target.

## dy_remy · c06_n11
- Views include bell, door, window and walk.
- Marks include center, bell, walk and door. Face left at bell. The button target C.BELL is (1370,719).
- Dusk. The door stays closed. The upper window and street lamp share the same plate.
- The live control watch=True adds the moving curly silhouette clipped to the upstairs window.
- Use `S('dy_remy','window',lambda f:None,live=dict(watch=True))` after the interrupted reach.

## dy_bus · c05_n1
- Views include pair and driver.
- Marks include center, driver_talk, entry and aisle. Seats driver and back face right. C.wheel_hands() gives steering targets.
- Day. Base and +driver both look across the front of the bus.
- Live controls are wheel in radians, humming for vibration and go above zero for strap sway. The outdoor view stays fixed.
- Use `S('dy_bus','pair',lambda f:(f.sit('DRIVER','driver','table'),f.on('BEN','driver_talk','talk',-1)))`.
