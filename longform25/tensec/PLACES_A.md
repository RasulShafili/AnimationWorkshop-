# Bellwater set index
1. Import `ts_kit` before camera lookup. Its S calls `ts_placesA.live(s, **opts)` once. A plain SL.bake omits moving scenery.
2. `ts_street:night+side` maps the hill. Use +up, +down, +high, +bakery, +run, +shore, +bench or +after. Views include high, gate, tower, bakery and lake.
3. `ts_wheel:night+whole` shows the full ride. Use +roofs, +build, +low, +top, +hub, +rim or +bench. Views include whole, low, top, hub and rim.
4. `ts_tower:storm` starts at the foot. Use +low, +inside, +clock or +ledge. Views include low, steps, clock and ledge.
5. All have wide, medium, close and day, dusk, storm, night, sunrise. Use one variant per key and `live=dict(...)` in S.

```python
from ts_kit import S
S('ts_street:night+side','wide',lambda f:None,'wide',live=dict(roll=lambda f:400+980*f.p,rosie=0))
S('ts_tower:night+ledge','ledge',lambda f:f.on('BEN','right'),live=dict(door=lambda f:f.p))
```

## Common placement
2400 × 1350 plate pixels. Marks hero, center, left and right. Normal feet y1095, 250 px/m, k≈.99. Use f.on for automatic scale. SL.walk(stage) supplies floor polygons. The plate is behind live scenery, then people sort by feet y. Use f.put above the scenery for contacts. +bench on street or wheel has front seats ben, omar or a single center seat steps. Bench z800, top y980. Walk around the ends or across y1220.

## Main Street
- c07_n1–n10 runs left to right. Use +side, +high or +after at ~30 px/m, x0–2000, feet at A.slope(x)+83. Marks gate 208, bakery 854, tower 1250 and lake 1940. +high uses the same side map with the high crop. The bare key uses a foreground scale for reaction shots.
- Street roll is **absolute hub x**. None omits the wheel. Radius 449, bottom A.slope(x)+54. At roll=1380 the crown stops beside the tower. Use roll=1820 for the water, then return to 1380. Default angle (roll−1380)/r. Set rosie=0 for the continuous roll. The scene draws the clock, lamps, sign, skid lines and wheel in that order at z34.
- c07_n5 use +bakery or +run at y1095, x50–2350. Fall and sign progress are separate `fall` and `sign` values 0–1. Lamp base (334,926), sign center (1160,270). Both follow damage if omitted. +shore replaces the shops with water. Close wheel radius 3750, bottom y1095, try roll=-420. Tracks grow via tracks=0..1. Use posts=1..0 to extinguish street lamps. +after defaults to damage=1, use tracks=1 for both furrows.
- +up looks at the fair and includes its own wheel. +down looks toward the sailboat. Use center lane x910–1490 at y1095. These directions omit the rolling side wheel.

## Big Wheel
- Shared `wheel(c,x,y,r,rot,damage,lamps,riders)` takes clockwise radians and 0–1 damage and light. +whole and +build use y1190, ~36 px/m, x0–2400. +roofs has a foreground deck y1260 x255–2145. Wheel, stands and rooftop foreground are at z40. +top, +hub and +low are inserts. Keep unrelated people out of these. +rim uses normal foreground marks.
- On ts_wheel only, roll is a displacement from WHEELS[variant] or the default (1200,612,524). Explicit rot overrides spin and roll angle. Use stand=False, spin=0 during departure including the first frame. Set cabins=0..20 for c03_n7. WHEEL in the kit supplies build fraction and the repeated rooftop lens.
- riders=False clears the ride. True places Rosie alone at the nearest crown and a crowd elsewhere. 'rosie' keeps her alone without the crowd. **For continuous movement** use riders=dict(rosie=0,crowd=True) to lock her to cabin zero. True reselects the highest cabin. Cabin j has hinge (x+.867*r*sin(a), y−.867*r*cos(a)), a=rot+j*pi/10. Swing is limited to .19 radians.
- c07_n11 use +top, wide, rot=0 and door=0..1. doors={10:1} opens a second lower cabin. Use hide_rosie=True when drawing her separately. At rest on +top her feet are at (1200,1319). The detached shoe and evacuation are shot work.

## Clock tower
- c06_n1 foot seats ben and omar together or steps alone, move sofa. Foot y1095 x0–2400. Flags and lighting at z25 use flags=1..0 and lamps=1..0. +low shows the exterior from below with a y1270 foreground.
- c07_n12 +inside (+stairs or +steps) has 15 treads s0–s14. A.stair(j) gives (190+153*j,1300−64*j). Use a separate placement per tread. first=186 ends on 200. Numbers z27.
- +clock (+face) centers the dial at (743,575). hour and minute drive both hands, e.g. minute=-1, 0 or -2. Morning defaults two minutes slow. +ledge puts the face at (530,575), opening x1002–1390 and cabin at x1960. Ledge feet y1095, edge x1490, end x1530. Clock and cabin z30 behind actors. Use riders=False to clear Rosie for the grip. At rot=0 her cabin feet are near (1960,1095). Animate her step out and the catch in the shot.
