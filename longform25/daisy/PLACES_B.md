# Daisy exteriors

Import `B` and `S` from `dy_kit`. The kit calls `B.live(scene, **options)` once and evaluates live functions against the frame. Static plates use `dy_front+demolition` etc. For animation use `+motion` with `live=dict(state=...)`. A bare motion bake is intentionally blank. Keep named actors in the shot unless using the built-in rider or Remy. Do not add another Ben or Remy when those are on.

All plates are 2400 × 1350. Common views are wide, medium, close, high, low. Common standing marks are center, stand, hero, left, right. Look up pixel coordinates in `B.points[key]`, crop centres and widths in `B.views[key]`, or use `B.marks(key)`, `B.camera(key, view)`, `B.walk(key)`. Controls run from 0 to 1 unless specified. The sheets follow `B.cases` in reading order. Examples assume the shot supplies its own other actors.

### dy_front
- Views include poster, gate, sign, bird, badge, crowd, crow, foreman, tower, clock, window, stairs, ball and cab.
- Marks include gate, crowd, crow, foreman, tower, worker, school and ball. Crowd feet at y1104–1158 go behind the fence at y1178. Keep x880–1920 clear for the gate. Use x570–815 for faces clear of the sign.
- States are day, evening, demolition, after and new. Use bird for the early sign and badge during demolition. New has flowers, green roof and lemonade table.
- Live accepts clock=(3,59) or '4:00', swing, lift, load, ball=(x,y), impact, hit, lean, fold, arm, dust, reveal, rider, hold, crowd, sign, workers, driver and lemonade. Crowd defaults off, machinery crew on.
- `S('dy_front+motion','poster',lambda f:None,live=dict(state='demolition',crowd=True,swing=lambda f:f.p,hit=1,reveal=1,arm=1))`

### dy_air
- Views include window, hand, rescue, ball and below. Use wide to follow both boys out.
- Marks include window, remy, ball and ben at default alignment. The floor scale is for the ring only. For moving feet use `B.ring(air=True, **options)` and 300 px/m.
- Day places the empty ring beside the raised hand. Use motion for parallax. The cab and boom are above the crop.
- Live accepts pan in pixels (try −140 to 140), swing, lift, ball=(x,y), show_ball, rider=True or 'both', hold, arm, remy=True, pencil, dust and rise. Positive pan moves the wall faster than the ball and skyline.
- `S('dy_air+motion','rescue',lambda f:None,air=True,live=dict(rider=True,remy=True,pencil=True,pan=lambda f:100*(f.p-.5)))`

### dy_city
- Views include cranes, bird and roof.
- Use roof or the common marks for actors on the terrace.
- States are day and evening. Seven black cranes carry the same bird as the fence sign.
- Live accepts rise (1 fully up) and pan in pixels. Keep pan within ±180 for all seven.
- `S('dy_city+motion','wide',lambda f:None,live=dict(state='evening',rise=lambda f:f.p))`

### dy_road
- Views include rear, side, door, eyes, mirror and hand. Set the matching state too. Hand crops the mirror.
- Marks include door, run and rear. Use y1160 or lower in the picture for people beside the parked car.
- States are rear (default), side, door (open), eyes and mirror. Mirror reverses the clock. Eyes uses Crow's face.
- Live accepts drive (away), brake bool, car_x in pixels (side wheel rotation follows travel), door, eyes from −1 to 1, child bool, arm and clock. Omit eyes for the tower reflection.
- `S('dy_road+motion','door',lambda f:None,live=dict(state='side',door=lambda f:f.p))`

### dy_street
- Views include door, mat, letter, family and roof. Use letter with the letter or old state for legible paper.
- Marks include door, knock, lena, family and mat. The middle door spans x1112–1288 and hinges at the left.
- States are day, family, plot, empty, new, letter and old. The last two are full-frame inserts from dy_things.
- Live accepts door, drop, letter bool, cases bool, gone (0–3 houses, centre first), cranes bool, rise and roof (1 suspended, 0 seated).
- `S('dy_street+motion','wide',lambda f:None,live=dict(state='new',roof=lambda f:1-f.p))`

## Demolition continuity

- c07_n9–n12. Swing 0 is away and 1 is at the stairs. Pulse impact only on the first contact. Ramp hit to 1 and keep it there. The cloud hides the window. Clock defaults to 4:00.
- c07_n13–n19. The road mirror has its own sightline. Set arm=1 on front, keep reveal=0 until n19, then ramp reveal to 1. Explicit dust overrides the window haze. Use driver=False or workers=False for replacement actors.
- c07_n20–n22. Stop at swing=1, impact=0. Lean to 1. Load=1 lowers the ball to the ground. Set rider=True for helmet, harness, tether and grip. Return load to 0, then lift to 1. B.ball_pos returns x,y,r and B.ring returns the top centre x,y. Front uses 60 px/m. The ball mark is on the ground.
- c07_n23–n25. In air use remy=True and pencil=True for the window. The shot owns the jump. At contact switch to rider='both' for dy_people.hug and move swing toward 0. Start fold only once clear, keeping lift=1. Cut to after in the dust. New removes the sign and tower.
