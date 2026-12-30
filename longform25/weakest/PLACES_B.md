# Little Kettle | places B

`we_kit` imports B and queues live layers automatically. All sets have wide, medium, close and low crops. The names below add views. Choose one variant after +. Default light is day. Use :sunrise, :dusk or :night before +. For special light use +gold, +wet, +mist or +rescue, optionally followed by an underscore and the variant. +festival is the kit alias for +gold.

| Key | More views | States | Usage |
|---|---|---|---|
| we_street | hook reveal sign lamp | +truck +crane +lamp +gate +sign +wet_weak | c01_n1–2 REVEAL(), c01_n4 hoist, c03_n2 fall, c05_n5 :night+lamp, c08_n6 +wet_weak |
| we_home | door hall window bench | exterior, +hall, +room | c02_n3 DOOR(home=True), c02_n4 fall=1, c04_n5 peek and curtain, c05_n8 :night+hall |
| we_bridge | rope water | +festival +ford +wet | c04_n1 ROPE(), c04_n3 splash, c08_n4 side=-1 |
| we_roof | edge high catch pile | :dusk | c04_n7–12 impact, pile=False for T.through or seated Pip |
| we_table | duel pad gate | day +gold :night | c03_n3–5 gate_open, hop, fire and T.wrestle(table=False) |

```python
from we_kit import S, T
def duel(f): f.put(1095,lambda c:T.wrestle(c,1200,1095,f.t,table=False))
shot=S('we_table','duel',duel,live=dict(hop=lambda f:f.u(.1,.35)))
```

Coordinates are plate pixels. B.sets contains the five base painters. B.views[key] gives centre x, centre y and width. B.camera(key,name) returns the kit camera. B.marks(key)['stand'] and B.walk(key)['floor'] give points and polygons. SL.ppm(key,y)/K.PPM gives actor k. Outside the kit call B.live(scene, **opts) once per frame. SL.bake alone omits live props. All sets have hero, center, left and right. Outdoor wind defaults to 1. Progress values run from 0 to 1.

- Street, y1095 at 250 px/m. Walk y952–1320, open gate x615–1785 y865–965. No seats. Live rig at depth 50. For +truck use T.hello(c,618,1040,f.t,tyre=(712+5*sin(2*f.t),626)) at depth 1040. Pan right with reveal, or set tree=False. Avoid T.truck_hello here, which includes another truck. +crane has no load. Options driver, crane_on, truck. Lamp pivots at (1000,1070) toward the right. Keep landing strip clear. Ladder and operator belong to the shot. +gate opens with gate_open, default 1. +sign and +weak supply the two boards. hoist raises them, sign=False hides them.
- Home, y1095 at 250 px/m. Walk from y955 to 1320. Door base (1478,950), depth 943. Use T.push with draw=False, depth 974. fall rotates into the opening outside, toward camera in +hall. door=False hides the panel. Omar mark (1830,990). Hall seats bench_l and bench_r use sofa at y1020. +room clips T.balloon to the pane. Animate peek, then curtain.
- Bridge, deck y766–954, rope (1200,907) at 226.6 px/m. T.tug at k=.90. Bank signs, flags and river run behind actors. No seats. Shallows y1100–1300. +ford removes the deck. Set waders to the x positions at y1190, or () for no ripples. Splash depth 1325, side=1 right or -1 left. Actors and rope come from the shot.
- Roof, edge x25–1010 y485–521, Pip (963,515) at 186 px/m. Street y1040–1300, Ben (1210,1125) at 250 px/m. No chairs. Back leaves 1080, child 1150, front leaves 1180. Set impact for the burst. For the seated reveal disable pile and draw T.pip(c,1490,1150,f.t,-1,1.12,'sit',1) with its own leaves. Lund mark (2015,1120).
- Table, aisle y975–1030, sides x58–750 or 1660–2350 down to y1290, front walk y1190–1320. Seats ben (950,1095) facing right and champ (1450,1095) facing left at 250 px/m. Gate and fire depth 30, chairs baked, actors 1095, padded top 1166. hop moves parmesan. table=False hides the desk only. Gate opens from left, gate_open=1 by default.

Review from weakest with `ulimit -v 1500000; FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 we_placesB.py street`. Substitute home, bridge, roof or table.
