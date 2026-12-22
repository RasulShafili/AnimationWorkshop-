# fx helper — final report (2026-12-22)
## Ready (longform25/lib_anime)
- `la_fx.py` 50 effects: fire (flame, ground, ring, column, tornado, fireball, throw, burst), smoke, steam, dust, sparks, debris,
  explosion, water (splash, ripples, flood, wave, jet), rain, snow, ice, lightning, electric, wind, gust, twister, halo, aura,
  sparkles, focus/speed lines, impact star, shock ring, power ring (true metres), flying trail, magic cloud, beam, confetti,
  money, hearts, hologram, formulas, sound waves, music notes, emotes.
- `la_objects.py` 53 objects (hand props, standing things, vehicles) with real sizes in metres and grip points, and 18 screen
  components (ranking, scoreboard, news, ticker, chat, call, counter, timer, calendar, chalk, map, chart, gauge ...).
- `README_FX.md`, `la_fx_index.json` (121 entries with tags), `sheets/fx_*.jpg`, `sheets/objects_*.jpg`.
- `python3 test_la_fx.py all` (10 s) = tests + sheets + index.
## Use
```python
import la_fx as fx, la_objects as ob, la_cast as K, la_moves as M
r = M.draw(c, "carry", "ROSIE", x, floor, t); ob.hold2("tray", c, r, K.PPM)
fx.explosion(c, x2, floor, t - t_hit, 260)
```
Find things: `fx.find("water")`, `ob.find("news")`, `fx.info("splash")`, `ob.info("box")`.
## Checked
- Numeric, every effect, 0 failures: deterministic, draws in day and night, loop seam, no pops inside a loop (30 fps; electric and
  focus_lines are exempt, they redraw in steps on purpose), shots start/end in nothing, group clips cut nothing.
- Numeric, every object, 0 failures: grips land on the asked point (both facings, rotated), where() == draw, declared size,
  wide shots do not crash. Screens at 640 / 90 / 24 px wide; a far too long text raises an error.
- By eye: the review sheets of all groups, some at a version before small last fixes; effects on 3 library sets
  (`fx_in_scene.jpg`, neutral dummy) and in the hands / on the foot of the real cast (`fx_with_cast.jpg`).
## Not verified
- NO moving video was watched: motion was judged from 3 stills per effect plus the numbers. Look at a short clip before using a
  new effect in a big moment. The owner has not seen or approved any of these new looks.
- Of the moves only carry, phone_text, point and cruise were tried with objects. hold2 misses each hand grip by .05-.06 m there.
- Not run through filmkit or motionqa; props are not registered with motionqa automatically (`M.prop` stays the shot's job).
- Effects do not cast light on people or sets: fire next to an actor needs its own warm tint in the shot.
## Weak or missing
- Vehicle `front` views are simple (approved assets have none): background only. bike, motorbike, fishing_boat, raft, scooter,
  drone have one view. rowboat front is plain.
- Objects drawn after the figure cover the fingers; there is no finger layer.
- `flood` is a side-view band, not a perspective water floor. Rain / snow / confetti fill a rectangle and ignore roofs.
- ranking: while a row overtakes others, two rows can show the same rank for a few frames.
- Bills are own play-money design; no other currency.
