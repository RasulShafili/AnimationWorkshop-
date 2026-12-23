# Say No extra stages
At the end of sets.py add the three lines below. Unique keys avoid clashing with the built-in fallback painters. Call sets.live(s, **opts) once per shot frame before Scene.flush. Time is shot seconds.

```python
import sn_extra as E
OWN.update({k.split(":")[0]: v.split(":")[0] for k,v in E.ROUTES.items()})
LIVE.update({v.split(":")[0]: E.live for v in E.ROUTES.values()})
```

## bus:day → sn_extra_bus:day
c02_n2 view two, BEN at hero facing right. E.live(s,speed=0,face=dict(face_yaw=-.7)) for the stopped bus. Animate face_yaw for refusal.
c03_n1 view driver, ramp pedal 0..1, look=(.4,1.) inside face. Use speed=650 (px/s) or pass distance/max(s.u,.001) for acceleration.
c05_n4 seat front with sit, boy stands at boy, Ben takes front. Other seats rear, middle, spare. Walk aisle in front of the seat fronts. Driver drawn once by live, override driver with cast ID or None. No other passengers baked.

## field:day → sn_extra_field:day
c02_n3 and c05_n4 use p1..p11 (E.TEAM keys), hero on left. Use full width with little drift, or view team. E.live(s,score=(0,9)) for c05 only. c03_n3 use left/right, view pair. c03_n5 carry is a group centre, band a close framing. Animate players, ball, band and carries in chapter. Seats bench1, bench2 and bench3 use sofa behind walk zone. Spectators baked behind rail.

## cinema:night → sn_extra_cinema:night
c03_n6 full width. E.live(s) animates the film. See cinema() in sn_extra_test.py for Kevin and exact depth. Seat BEN and OMAR with sofa, wear=E.BACK at ben and omar. For Omar add over=E.SNACK, hold=('popcorn','r'). Kevin stands on the seat cushion at kevin, queued at its floor. Walk only side aisles.

## Moves
Import sn_extra_moves once before move lookup. For c02_n6 use sn_band with props=True to draw a loose band between both hands. For c07_n14 sn_tread faces d=-1, floor about .58 actor heights below surface, draw water over body. Use sn_harbour.armbands(c,r,ppm,1) for screen-left only. Existing sn_harbour.omar already handles its own float and pole actions. Choose one actor path per shot.

For c03_n2 and c04_n7 use s.on('PIKE','sn_pushup','mat',props=True). The mat belongs to the shot. Allow .5 heights left and .72 right for d=1. Pass t=s.u*.55 for exhaustion. One cycle takes 1.2 move seconds. The props flag adds flat palms.

For inserts sn_pole takes bands=2 through c07_n5 and bands=1 from c07_n6. props=True draws an isolated pole and bands. With existing scenery use props=False, put the pole over the actor at r['x'] + r['d'] * .218 * r['h'], then sn_extra_moves.lock(c,r,bands) before foreground water. Freeze t for c07_n5. No smile. The harbour painter owns waves and the release.

Review in sayno with ulimit -v 1500000 followed by OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 sn_extra_test.py bus. Substitute field, cinema, water, push or pole. Push checks wrists and ankles in both directions.
