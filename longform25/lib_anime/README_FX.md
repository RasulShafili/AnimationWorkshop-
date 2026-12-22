# la_fx + la_objects — shared effects, props and in-world graphics
Look first: `sheets/fx_*.jpg` (each effect at 3 times + night), `sheets/objects_*.jpg`. Search: `la_fx_index.json` or
`python3 -c "import la_fx as fx; print(fx.find('water')); print(fx.info('splash'))"`.

## Effects (la_fx.py)
```python
sys.path.append(".../longform25/lib_anime"); import la_fx as fx
fx.fire_ground(c, x, floor_y, t, 120, width=600)                  # loop: t = any clock in seconds
fx.explosion(c, x, floor_y, t - t_hit, 260, night=1)              # shot: t = seconds since the event, nothing before / after
```
One signature: `fx.<name>(c, x, y, t, size, *, night=0, seed=0, ...)`, all in px of the context.
- **loop** seamless over its period. **shot** starts and ends in nothing. **hold** grows, then stays (ice: `melt` ends it).
- Anchor per effect: ground = floor line, hand, foot, centre, frame = top-left of a picture region.
- Actor inside? `layer="back"`, actor, `layer="front"`: fire_ring, fire_column, fire_tornado, wind_tornado, power_ring.
- Behind the actor: halo, aura, speed_lines, flying_trail. In front: magic_cloud, dust, emote, impact_star.
- `night` is for plates that are ALREADY dark. Do not also run the shot's night grade over the effect.
- Costume change: swap the actor while `fx.magic_cover(t) == 1` (t .5 to .8).
- True ground circle: `fx.power_ring(c, x, y, t, px_per_m, radius_m=3, wall_y=...)` uses the la_core camera; other cameras:
  give `yv, vx, foc`. `fx.in_ring(px, py, x, y, px_per_m, 3)` says who stands inside.
- Flying: `path = fx.trail_points(foot_at, t)`, `foot_at(time) -> (x, y)`; the ribbon ends exactly on the foot.
- Particles that stay in the world (dust_trail, speed_lines) suit shots where the camera follows the mover.

Test: `python3 test_la_fx.py [group|name]` (15 s for all; determinism, loop seam, pops, clean start/end, no cut edges).
New effect: write it under `@fx(...)`, add a line to `DEMO` in the test, run test, `sheet <name>`, `index`.

## Objects (la_objects.py): hand props, standing things, vehicles
```python
import la_objects as ob
r = M.draw(c, "carry", "ROSIE", x, floor, t);  g = ob.hold2("tray", c, r, m)          # both hands; g["gap"] = miss in metres
r = M.draw(c, "phone_text", "BEN", x, floor, t);  ob.hold("phone", c, r, m, "r", view="back")
ob.car(c, x, floor_y, m, d=-1, driver=True, wheel_angle=ob.roll("car", x - x0, m), night=1)
```
- `m` = px per metre at that depth: `la_cast.PPM * scale` for a figure, `la_core.P(floor_y)` on a library set.
- Every call returns all grip points in screen px; `ob.where(name, x, y, m, ...)` gives them without drawing, to pose arms first.
- `at=` chooses which grip lands on (x, y); `view=`, `d=-1` (text is never mirrored), `rot=`, `night=`. `ob.info("box")`.
- An object drawn after the figure covers the fingers. For fingers in front, draw it before the figure.
- Vehicle side / 3/4 / rear views are the owner-approved assetlib drawings. The `front` views are new and much simpler:
  background traffic only, no hero shots.
- Inside things: scan_gate and rowboat are drawn in two parts round the person (layer= / front=, see their docs).

## In-world graphics (screens that write or count)
```python
ob.board(c, x, floor_y, m, screen=lambda c, w, h: ob.ranking(c, w, h, t, rows=ROWS, change={"BEN": 9999}, t0=1))
ob.phone(c, hx, hy, m, screen=lambda c, w, h: ob.chat(c, w, h, t, messages=(("them", "RUN"), ("me", "why"))))
```
Fit any rectangle: phone, tablet, laptop, tv, board, blackboard, or a full-frame insert (translate, then call it).
ranking scoreboard ticker news chat call viral counter timer calendar chalk chart city_map search gauge progress photo phone_home.
`t` = seconds since it appeared; without t it is complete. `chalk` and `chart` return the tip, so a hand can follow it.
Text shrinks to its panel; a text far too long raises AssertionError: shorten it.

Test: `python3 test_la_fx.py obj` (2 s), everything + sheets + index: `python3 test_la_fx.py all` (10 s).
On sets: `sheets/fx_in_scene.jpg`; with the real cast: `sheets/fx_with_cast.jpg`.
