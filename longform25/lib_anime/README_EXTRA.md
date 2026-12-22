# Extra moves, pairs, effects and objects

filmkit films have everything here from the start: `from filmkit.lib import K, M, A, SL, FX, OB, X, XF`. Outside filmkit import the two modules once
(`import la_moves_extra as X, la_fx_extra as XF`) after lib_anime is on the path.

```python
from filmkit.lib import K, M, A, SL, FX, OB, X, XF
M.draw(c, "jog_talk", "BEN", 320, 380, .4, 1, .8)
```

Search with `M.find("jog")`, `FX.find("heal")`, `OB.find("umbrella")`. See [the index](la_extra_index.json) for tags, duration, prop states, anchors and pair defaults. The film's library_map.md translates storyboard needs into names. X and XF are direct calls. M and A entries go through M.draw and A.pair. FX and OB entries are module functions. The maps use lower-case fx and ob.

Use seconds for t, world pixels for x and floor, d=1 for right and -1 for left. Object scale m is pixels per metre, usually K.PPM * scale. Object calls return world grips. OB.where computes them without drawing. Pass the same d, view, rot, t and state. Use at= to snap one grip to the supplied coordinates.

## Last Place

See [the stopped street](sheets/extra_stop.jpg), [carry](sheets/extra_carry.jpg), [race props](sheets/extra_raceprops.jpg) and [roof](sheets/extra_glass.jpg).

- Build `crowd = X.FrozenCrowd(spots, "panic", seed=3)` once per layout from A.rows or a list of dicts with x, y, h. Call `crowd.draw(c, gone={2})` after rescuing person 2. Grade the background before painting Ben. Supply benches under seated rows.
- Combine gestures with running feet using `M.draw(c,"jog","BEN",x,floor,t,p=X.jog_with("point",t))`. Keep x fixed. For relay contact use A.pair with hand_slap or baton_pass.
- Use `X.push_rolling(c,"trolley","BEN",x,floor,t)` with cargo(c, grips) to draw contents between layers. x is the initial cart centre. Walk and run include travel. Jog stays in place.
- FX.glass_roof takes a roof rectangle with height size and width in pixels. Keep its seed constant across cuts. FX.glass_rain adds foreground shards.

## Healer

[Chain](sheets/extra_chain.jpg) · [hospital](sheets/extra_hospital.jpg) · [equipment](sheets/extra_ob_hospital.jpg) · [rolling props](sheets/extra_rolling.jpg)

```python
ch = X.hand_chain(c, ["BEN","ROSIE","OMAR"], 130, 380, t, .7)
X.chain_glow(c, ch, t / 1.5 * 1.35)
FX.heal_run(c, 0, 0, t, 11, path_=ch["path"], dur=1.5)
```

Inspect ch["touch"] for gaps on steep stairs. For heal_hand, heal_shin and chair_grab, the pair returns hit and path (heal_shin also leg, for X.leg_cast). chair_grab: the sitter of a wheelchair grabs the wrist of the one in front of him. A.pair with bed_ride places Omar behind the rolling bed and Ben cross-legged on the mattress. For push_wheelchair the pusher comes first. X.push_rolling also accepts laundry_cart or hospital_bed. Use teen or adult pushers for these fixed handle heights.

## Drawn

[Peel sequence](sheets/extra_ink.jpg) · [creatures](sheets/extra_creatures.jpg) · [dragon](sheets/extra_dragon.jpg) · [studio](sheets/extra_studio.jpg) · [moves](sheets/extra_drawn_moves.jpg)

```python
def drawing(ctx):
    X.ink_draw(ctx, "wave", "ROSIE", 0, 0, .3, 1, .8)
XF.peel(c, drawing, t, x, floor, ghost=False)
```

Paint the page first. At 1.5 seconds the drawing stands at x, floor. Use props=True for ride_bucking, broom_draw and mop. Move the bike horizontally in the shot. Wade supplies its own travel. Paint water over the shins. A.pair with hold_ladder draws a fixed ladder at x with the climber first and the helper second.

## No Look

[Flight](sheets/extra_fly.jpg) · [festival](sheets/extra_festival.jpg) · [inserts](sheets/extra_inserts.jpg)

Use glide with travel=False for a tracking camera. Start drop at the gaze change with floor at the airborne feet and cut at X.drop_time(metres). Use fly_hands, fly_carry and air_catch through A.pair. X.wear_mask modifies a pose. OB.sleep_mask draws the loose mask. XF.phone_lights takes phone positions and off=seconds since the blackout began.

## Checks

From longform25/lib_anime run one command at a time.

```sh
export FK_WORKERS=2
ulimit -v 1500000
python3 test_la_extra.py all
python3 test_la_extra.py sheet moves pairs
python3 test_la_extra.py strip jog:BEN jog_talk:OMAR:-1
```

All includes maps and index and rewrites the four status tables and JSON. Sheet without names redraws every JPG. See the sheet functions in test_la_extra.py for runnable compositions. Test exceptions are listed under X.WAIVE and X.FACE_OK. Run filmkit motion QA and inspect shot sheets after staging each scene. The library tests cannot check a film's camera, blocking, furniture or continuity.
