# Heavier chapter kit

Import from the film folder. Use one Frame per action and let filmkit flush. Actions have the shot clock s.u in seconds. These ten examples are executable.

```python
import hv_kit as q
from hv_kit import Frame, cut, frame, first_picture, first_cut
CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
AT = {"false_fine":.43, "reverse":3.48, "waddle":1.35}

# 1. Same beat for c01_n1 and c04_n1
CUTS.append(("c01_n1",[first_cut()]))

# 2. Talk and listen
yard="hv_yard:day"
def ask(s):
    with Frame(s) as f:
        f.dialogue(("BEN","scale"),("OMAR","omar"))
CUTS.append(("c03_o1",[cut(yard,"ask",frame(yard,("BEN","scale"),("OMAR","omar")),dlg=True)]))

# 3. One false fine, on the voice
def false_fine(s):
    with Frame(s,fine="voice") as f:
        f.on("BEN","talk","scale")
CUTS.append(("c03_b1",[cut(yard,"false_fine",frame(yard,("BEN","scale"),size="full"),"full",True)]))

# 4. Pencil insert
def write(s):
    with Frame(s) as f:
        f.hand(1060,795,3.65,write=q.ramp(s.u,0,1.1))
CUTS.append(("c03_n2",[cut(yard,"write",(1200,725,1.03),"close")]))

# 5. Door walk
def waddle(s):
    with Frame(s,prints=0) as f:
        f.walk("BEN",(500,1120),(1750,1120))
CUTS.append(("c03_n9",[cut("hv_park:day","waddle","wide","wide")]))

# 6. Midnight visit
def visit(s):
    with Frame(s) as f:
        f.seat("BEN","mat",emo="sad")
        f.on("OMAR",at="right",d=-1,after=lambda c,r:q.page(c,r["hands"]["r"][0]+33,r["hands"]["r"][1],.22))
CUTS.append(("c05_n2",[cut("hv_buses:night","visit","bed")]))

# 7. Dad's handwriting
def letter(s):
    with Frame(s) as f:
        f.put(1500,lambda c:q.envelope(c,1200,690,2.48,"open"))
CUTS.append(("c05_n8",[cut("hv_buses:night","letter","wide","close")]))

# 8. Saturday window
def window(s):
    with Frame(s): pass
CUTS.append(("c06_n3",[cut("hv_kitchen:day","window",(856,611,4.6),"close")]))

# 9. Reverse uses line time even across cuts
def reverse(s):
    with Frame(s,damage=.85,cable="line"): pass
CUTS.append(("c07_n13",[cut("gorge:snow+face","reverse",(610,1110,3.45),"close")]))

# 10. Signed plaster
def signed(s):
    with Frame(s) as f:
        f.on("OMAR","idle","omar",emo="focused")
CUTS.append(("c08_n2",[cut(yard,"signed",frame(yard,("OMAR","omar"),size="full"),"full")]))
```

## Contract

- Use `from hv_kit import Frame, cut, frame, seat_frame`. The frame and seat_frame functions take (name, mark) pairs and size full, medium or close. cut takes key, action name, view name or camera triple, size and dialogue flag. For a SWEEP add `sweep="forward"` or `sweep="back"` to the **incoming** cut, with a unique action name. Full output composites the outgoing picture under a .4 second pivot. QA preview omits the wipe. Rescue and reunion c07 always cut straight. Import first_picture alongside first_cut in the chapter that uses it.
- Frame.on(who, move, at, d), seat(who, seat, move, d), walk(who, start, end, t0), row(people, marks), pair(name, who, at), put(y, fn), said(word, n) and voice(who) use Filmkit coordinates. on and walk accept over(p) returning pose changes and after(c, rig) for attached objects. For library objects use hold=("phone","r"). Use back_cello=True on a standing carrier. For crowds use s.crowd with people=q.cast.PUPILS. Frame invokes the live set once. Pass GORGE.md or PLACES.md options to Frame or use set_live=False for custom drawing.
- Pass the exact storyboard key to cut. q.G and q.P give access to the two set modules. All 31 keys bake. sets.MISSING records any fallback. Field rope defaults off, kitchen plates and window note follow the line. Passenger and puller identity uses the gorge seed order through a film-local adapter. For Ben in +ben and +face use Frame alone, including dlg=True on speaking beats. Pass cable="line" when the crowd grips. Set damage, count, motion, cable, door and bridge progress in the chapter. Give rosie=None on her exit. No extra Ben over +face.
- q.cast.TEAM is TEAM0 through TEAM10 (jerseys 1–11). GRANS contains GRAN0 through GRAN2. LINE indexes Brock 0, team 1–11, grannies 12–14, TOWN 15–98 and Omar 99. q.cast.state(line,stage) is the end state. q.cast.clothes(who,line,stage) supplies outfit arguments. Frame adds the pencil, hood, plaster, graphite and doors. For the binding shot use doors=False until attached. For another time within a shot pass memory=True with explicit overrides. q.hv_state(shot,number=...,doors=...,plaster=...,plates=...,snow=...) returns discrepancies and emits StateWarning. Frame checks declared overrides automatically. This checks data, not pixels painted by custom callbacks.
- The signature clock lives in q.signature(line,seconds). Automatic for the first false fine, Wednesday kitchen, Friday kitchen, Mom and c07_n13. Frame.thunk is the local onset for a **single** low soft sound on c02_b2, c03_b1, c03_n6, c03_b2, c04_n2 and c08_m1. Chapter sound pass supplies audio. Pantomime defaults to “fine” or “slept”. Set fine=.45 for a local cue, fine=False to omit. Do not retrigger on reaction cuts. Only c07_n13 relaxes the chest and fades ink, timed against the line even across cuts. For the two pencil updates use Frame(write=.5) on an actor or f.hand(write=progress) on an insert. The latter clips strokes at the pencil tip. Other hands follow f.number automatically.
- Prop functions take Cairo context and plate pixels. q.hand(c,x,y,k,number,alpha), q.graphite(c,x,y,width,number), q.page(c,x,y,k,"book" or "letter"), q.envelope(c,x,y,k,state) for post/desk/pocket/open, q.sandwich(c,x,y,k,bites,rot), q.flying(c,start,end,u), q.rope(c,points,width), q.plank(c,x,y,k), q.plate, q.note, q.umbrella, q.cello, q.goose and q.snapshot. Attach using r["hands"]["l"] or ["r"]. Omar holds things only in "r" from c04_n7. q.doors(c,r) and q.plaster(c,r,signed=True) follow a rig. q.crack, q.imprint and q.ground(c,x,y,k,level,beat,loose) are for inserts. loose accepts stone, washer, spoon or None.
- Run from heavier with `export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1` and `ulimit -v 1500000` before each Python command. `python3 hv_kit.py sets` bakes storyboard keys, `python3 hv_kit.py examples` renders this block, `python3 hv_kit.py qa c03_b1` samples every frame of a short isolated test. These fixtures use real word offsets with a local start and do not author CUTS for the film.

## Shoulder hold and insert hands
```python
with Frame(s, sink=.6) as f:
    f.arm_around("BEN", "OMAR", (1850, 1090), d=-1, amount=1,
                 over={"OMAR": dict(emo="sad"), "BEN": dict(emo="shock")})
```
This queues both people once. The point is the midpoint at floor height.
Use d=-1 for Ben on the right, d=1 for Ben on the left. Animate amount from 0 to 1
for the reach and reverse to release. Each over entry can also be a pose function.
The helper is for standing teens of similar height, before the injury.

`hand(..., write=u)` shows Omar's pencil grip. ×20 and ×50 always omit the pencil.
`page(..., kind="book")` includes Omar's brown fingers at insert scale (k ≥ .75).
`kind="letter"` uses Ben's fingers. Override with grip=True/False or skin="a8714c".
Small pages held by actors retain their own rig hands. The c05 full-page callbacks
skip the former loose oval and the small extra marked fist.
