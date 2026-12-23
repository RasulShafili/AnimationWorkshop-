# Heavier · winter crossing

Import hv_gorge in sets.py and in the chapter. Resolve the stage **before** passing it to Filmkit.
Use the normal SL.bake on that resolved key. Each shot calls live once before Scene.flush.
Live draws the whole moving stage at depth −100. Add foreground actors by floor y with s.on or s.walk.
Always call live to animate the cast and inserts. Use the chapter camera for a 2–4%/s push or drift.

```python
import hv_gorge as G
stage = G.resolve("gorge:snow+station")
def action(s): G.live(s, weight="falling", drop=min(1, s.u/.72))
```

All functions below take a Cairo context, then shot seconds u. Or use G.live(s, **options) with
the matching resolved stage. Bare view names work in resolve, picture, marks, walk and camera.
Snow is the default except for land. Use gorge:day+wide and gorge:day+station for c02/c08.
G.camera(key) gives (1200,675,.8). Its optional second argument selects a crop named below.
G.marks(key)["stand"] and G.walk(key)["floor"] are plate pixels. Empty polygons mean no actors.
Shots supply all animated values. The scene clock drives waving, snow, hook shake and Ben's grip.

## +wide
- G.wide(c,u,t=.5,fall=0,sag=0,cable="tight")
- t runs from the left wheel at 0 to the fair at 1. Cut to land before the cabin reaches the wheel.
- For c06_n9 use cable="loose" and increase fall from 0 to 1. Sag adds up to 185 plate pixels.
- For c07_n2 hold fall fixed and switch to cable="ben". The slack straightens around the same pivot.
- For c07_n14 add .04 to fall and hold. Use cable="line" as the group reels t and fall down together.

## +station
- G.station(c,u,weight="hanging",turn=0) takes wheel rotation in radians.
- Use hanging, groaning, break, falling with drop=0..1 (accelerated internally), gone, new.
- For c08 set weight="new" on the day plate. Camera crops are hook and weight.
- cable="ben" or "line" replaces the iron with seated Ben. Line continues the cable off left.
- Stand on queue (307,706) or center (520,711). Keep ben (834,710) clear while held.

## +ben
- G.ben(c,u,cable="ben",damage=.5,doors=1,face=dict(emo="scared"))
- Ben is built in. Pass face overrides including mouth for dialogue. Use camera crop ben.
- Damage runs 0..1. The front plank comes away at .88. Optional plank=0..1 controls its fall.
- Set doors to 0, 1 or 2 across Omar's pushes. Pause damage, then resume with both underneath.
- Use omar (271,964) for the helper. Add his cast in the shot. Center is occupied by Ben.

## +line
- G.line(c,u,count=100,slide=0,step=0) looks along a single cable from Brock into the distance.
- Count 0 leaves the cable clear, 1 Brock, 12 includes eleven players, 15 includes three grandmothers, 100 adds Omar.
- Slide 0..1 moves everyone toward the station. Step 0..1 moves them back with alternating foot lifts.
- Use the team crop to show the first and last grips. Brock and omar marks are occupied at rest.
- The sprites cache per process. Register BROCK before first draw or the standalone preview uses TANK.

- Optional state values are grab, lean, slip, hold and walk_back. Grab settles the grip over a third of a second. Lean takes up tension over half a second. Hold keeps the pose. Slip and walk_back advance slide and step from u if left at zero.
- Animate count yourself. The six runners in the distance are background, outside the grip count. Omar uses only his right hand.

## +hands, +shoes and +face
- Use G.resolve("gorge:snow+hands") and G.live(s,slide=0) for five pairs including the patterned mittens and Brock's fists.
- Use +shoes with slide from 0 to 1 for c07_n13. Snow sprays while slide is positive.
- Use +face for c07_b1 through b4. G.live(s,face=dict(emo="sad",mouth=.7)) gives a front close-up with the car behind Ben. Feet and deck are outside the crop. Leave room above his hair on the camera move.
- Use the wide framing for all three. Do not layer another Ben over +face.

## +cabin
- G.cabin(c,u,t=.5,wave=True,swing=.06,rosie=8) uses radians about the cable carriage.
- Pass people as twelve cast IDs, back row first. None slots are vacant. An empty list empties the car.
- Rosie replaces slot 8 by default. Use rosie=None to leave the supplied list alone.
- The default list with rosie=None leaves slot 8 vacant after her exit. Use emo="scared" for the drop.
- Match fall and sag to wide. The rosie camera crop favors her default window. No external actors.

## +land
- G.land(c,u,t=0,bridge=1,door=1,rosie=None) uses golden dusk.
- Bring t from .55 to 0. Keep bridge and door at 0 until docked.
- Extend bridge to 1, then open door to 1. Set rosie=None on the cut to her walk.
- Walk ROSIE from exit (1306,1092) to center (631,1092) with the bridge fully out. Left is (267,1092).
- The static floor ends at x=998. The temporary bridge covers x=948..1425. Use camera crop exit.

## +above
- G.above(c,u,t=.5,fall=.8,sag=.3) gives a high oblique cutaway.
- Screen left is the lower platform. The river and snowbanks run under the suspended car.
- Match t and swing to wide. Fall reduces the apparent size of the car.
- Sag shifts the cable bend toward the lower edge. Keep fall fixed at the catch.
- Use the wide framing and pan along the cable. No walking area.

## Review

From longform25/heavier run one unit at a time with the command below.
Replace verify with crossing, station, arrival, crowd or details to regenerate the JPGs.
The station unit makes both shaft and deck sheets. All sheets read left to right, then down.

```sh
ulimit -v 1500000; FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 hv_gorge_test.py verify
```
