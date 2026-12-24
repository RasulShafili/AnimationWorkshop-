# Strongmom chapter kit

Use one Frame per action. The examples below run in the film directory with `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 sm_kit.py examples`. Copy only your cuts into your chapter. Use unique action names.

```python
import sm_kit as q
from sm_kit import Frame, cut, frame
CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
home='sm_kitchen:dusk'
street='sm_street:day+window'
yard='sm_yard:dusk'
under='sm_square:day+under+empty'
face='sm_square:day+face+empty'
SAMPLES=[8,23,24,26,19,16,22,18,21,23]

def demo_window(s):
    q.thumbnail(s)
CUTS.append(('c01_n1',[cut(street,'demo_window',(1200,675,.8),'wide')]))

demo_offer=q.jar_shot('c01_n3')
CUTS.append(('c01_n3',[cut(home,'demo_offer',q.JAR_CAM,'close')]))

def demo_ask(s):
    with Frame(s) as f:
        f.on('MOM','talk','window',-1,feeling='sweet_helpless')
CUTS.append(('c01_m1',[cut(home,'demo_ask',frame(home,('MOM','window'),size='close'),'close',True)]))

def demo_bus(s):
    with Frame(s,set_live=False) as f:
        f.lift('bus',x=1200,g=1250,h=410)
CUTS.append(('c03_n2',[cut('sm_road:day','demo_bus',(1200,675,.8),'wide')]))

def demo_sea(s):
    with Frame(s,mode='carry',progress=.32*s.u,x=1120+61*s.u,y=1150-61*s.u):
        pass
CUTS.append(('c03_n7',[cut('sm_beach:day+behind','demo_sea',(1200,675,.8),'wide')]))

demo_wait=q.jar_shot('c04_n8')
CUTS.append(('c04_n8',[cut(home,'demo_wait',q.JAR_CAM,'close')]))

def demo_rosie(s):
    with Frame(s) as f:
        f.on('ROSIE','talk','rosie',1,feeling='quiet_anger')
CUTS.append(('c05_r1',[cut(yard,'demo_rosie',frame(yard,('ROSIE','rosie'),size='close'),'close',True)]))

def demo_drop(s):
    with Frame(s,set_live=False) as f:
        f.lift('jolt',x=1100,g=1230,h=865,t=s.u)
CUTS.append(('c07_n7',[cut(under,'demo_drop',(1200,675,.8),'full')]))

def demo_scratch(s):
    with Frame(s) as f:
        f.put(2100,lambda c:q.nose(c,940,660,525,left=q.ramp(s.u,.2,.78),relief=s.u>.8))
CUTS.append(('c07_n9',[cut(face,'demo_scratch',(1200,675,.8),'close')]))

demo_rest=q.jar_shot('c08_n1')
CUTS.append(('c08_n1',[cut(home,'demo_rest',q.JAR_CAM,'close')]))
```

## Scene contract

- `Frame(s, **opts)` queues P.live once on exit. Use `set_live=False` when replacing the live load, e.g. a bus, bridge, tower or piano. See PLACES.md for options. Do not flush. Use `f.put(depth, lambda c: ...)` for props, higher depth nearer. All anchors in 2400 × 1350 world pixels. `f.t` is seconds from cut, `f.said('word')` is that word's time in this shot, `f.voice('MOM')` is mouth aperture.
- `f.on(who,move,mark,d,feeling=...,amount=...,over=...)`, `f.seat(who,seat,move='sofa',d=None)`, `f.walk(who,start,end,t0=.2)`. Mark may be (x,floor). At the table use move='table'. `f.dialogue(('BEN','fridge'),('MOM','window'))` chooses the talker, left looks right. `dlg=True` on cut enables speech and bubbles. `frame` and `seat_frame` take (name,mark) pairs, size full / medium / close. Make emotional beats single close shots.
- `cut(key,action,view,size,dlg,tear=True)` only on the incoming shot 76. Use plain cuts elsewhere. `TEAR(c,u,previous)` operates at 1920 × 1080. Frame 75 should end on ticket one.
- Shot 8 / 94 / 191 use the three jar actions and JAR_CAM above. Match base 79%, lid centre 42%. Keep the same push. `jar_shot(line,lid=0)` returns an action. Use another angle for the opening click.

## People and acting

BEN 17, MOM, MOM10 in dungarees, MOMSEA for water, MOMICE for trembling hands with ice via Frame, LBEN four, GRANDMA, OMAR, ROSIE, MAYOR, PIANO, SOFA, LATE, DRIVER, FISHER. `q.cast.QUEUE` is Q1–Q6, `q.cast.FIRE` is FIRE1–FIRE4, `q.cast.CROWD` gives 48 named extras. Use the same IDs in callbacks. Cast installs a film-local costume painter at import. Keep cream over teal and the car red. P.live defaults to a second parked car on street, so pass neighbor=False while carrying it.

| feeling | use |
|---|---|
| sweet_helpless | Thursday request |
| bored_carrying | effortless load |
| proud_smug | Ben with lid |
| jaw_drop | discovery |
| delighted | success |
| itch | amount 0–1 intensifies |
| relief | exhale |
| exhausted | low lids |
| tearful_smile | one tear |
| ashamed | looking down |
| quiet_anger | Rosie |
| understanding | amount 0–1 from reading to realisation |

`q.expression(name,amount)` gives pose overrides. `q.acting(who,name,amount,over)` returns a callable. Frame accepts feeling and amount, defaulting to elapsed seconds since feeling_start. Use `q.ramp(f.t,a,b)` to set the acting pace. Dialogue drives the mouth.

## Lifts

`f.lift(thing,x=1200,g=1170,h=510,d=1,t=f.t)` draws Mom plus the thing, registers her rig. Raw `q.hold(c,thing,contacts=None,**options)` returns that rig. x and g are foot centre and floor. h is standing height. d is ±1. Set back=True for a rear view. Use walk=True only with matching travel (about .77 h per second of walk time). The car includes shopping. Loads are car, shed, bus, whale, piano, boat, bridge, move (hugging tower), tower and jolt. Bridge is a close insert. Keep P.live's fixed hinge for a wide.

- Contacts override the default underside with one or two (x,y) points from screen left to right. They define the centre and angle at rest. Send paint=False if using an external object, or a painter (c,0,0) in Mom's 418 px local scale. Match the external object's transformation. lift 0–1 brings her out of a crouch. lean sets stone slope. For the move translate x with the tower.
- Tower insert at x=1100, g=1230, h=865. Use t=0 before release, t=.05–.93 for release and return, t>=1.35 on jolt to keep the lower height. Drop begins at .34. Dust, palms, load and knees follow t. Keep set_live=False with the built-in stone. For P.live stone use paint=False with contacts at P.edge(lean,view,x) and matching lean. P.live beach mode='carry' already includes Mom. Keep progress and x/y moving together. Beach keeps 200 across two groups. phones=False for buckets, phones=0.0 through 1.0 for the staggered phone reveal.

## Inserts

First arguments are c,x,y,k unless specified. Start from assets/kit_hands.jpg. Hands have long sleeves intended to leave frame.
- palm contact, d and angle. point tip, skin='BEN', angle in radians. grip at lid centre. jar_grip at base, lid 0 sealed, .38 twisted, 1 off, skin='MOM' or 'BEN'. stamp_hand at impression, press 0–1. ice_hands at pair centre, t seconds.
- nose(c,x,y,r,left,approach,relief) includes Mom. Use r=355 or 620, approach 0–1 to touch, left 0–1 across nose, relief=True after the rub. ten(c,x,y,k,progress) opens the hands over blue sleeves in ten steps, progress 0–1. fingers for a single palm, opened 0–5.
- ticket centre, number 1–413, optional handwriting triple and stamped. Keep 413 hidden until c06. sign centre, number 1–412 or None for off. machine, stamp, pot and jar use P's base convention and p scale. spoons draws three. note centre. phones(c,share,close=False) on +empty, share 0 down to 1 up.
- `q.cast.TABLE[line]` provides wardrobe, tower, jar, sign and car. `q.sm_state(s.shot,clothes={'MOM':'cream'},sign=32,jar='open',car='red',tower='before')` checks declared fields. Frame checks supplied number/state and wardrobe overrides. Pass the actual values for custom props. The checker cannot inspect arbitrary Cairo drawings.

## Checks

Run sm_kit.py with tasks faces, hands, details, lifts, sets, live, examples or qa. qa runs motion checks on all 90 frames of each example using the real line timing and a synthetic three-second shot. Use fk qa and fk sheet on rendered chapters as well.

## Shared drawings updated by smfix1

- Mom’s itch stays wide-eyed through amount .89 and squeezes shut at 1. Use amount .65–.82 during a rub. Pass a 0–1 ramp for relief so the breath and shoulder drop play through. Exhausted keeps the inner brows raised. Sweet helpless uses a soft smile.
- Reserve nose_big for c07 close-ups. The complete insert accepts q.nose(c,x,y,r,left,approach,relief,d=-1,t=f.t,nose_big=True). The default facing is +1. Use numeric relief 0–1 to animate the exhale. For a tower pose pass nose_big=True in over and use q._nose_center(p) in head space with the same face_yaw, mom_face and mom_amount. Keep face_roll zero or rotate the finger with the head.
- Jolt and q.FX.dust share the film’s soft landing effect. The square keeps the phone order and counts across three depths. For the live tower hug use paint=False, d=-1, x=1225-55*shift, g=1093, h=79. The standalone move paints its own corner.
- Comparisons are in research/durable/smfix1_*.jpg. The chapter sheet samples the working chapter files during production.

## Shared corrections for chapter reviewers

Use `import sm_kit as q`. Angles are radians, times in seconds except the
normalized expression amount. Review sheets in assets start with kit_.

- `q.one_finger(c,x,y,k=1,skin="BEN",sleeve=None,angle=None,facing=1,show_sleeve=True)`
  anchors the index tip. Default tilt mirrors with facing. Skin accepts BEN, MOM, OMAR
  or six hex digits. Existing point calls use this palm. Pass angle=-1.22 for
  the nose from screen right and angle=.8 for a ticket from below left.
- `q.ticket(c,x,y,k,number,handwriting=None,stamped=False)` keeps its 970 × 940
  master. With no override it uses q.TICKETS for 1 piano, 9 fishing boat,
  30 bridge, 106 sofa, 200 man and 412 tower. Pass stamped=True for DONE.
  A custom triple suppresses the little picture. Ordinary slips only use
  the first string. A blank triple leaves all answer lines empty.
  For 413 omit the triple to show Tuesday and all of Mom's handwriting.
  Printed question baseline -102, handwritten baselines -7, 177, 361.
  Remove chapter-added Helper and Day labels and duplicate illustrations.
- Q1 has the blond pixie cut. P.citizen(...,soup=True) chooses the pot by
  citizen index. P.pot(c,x,y,p,t,variant=32) includes the spoon.
- Use feeling='quiet_cry', 'tired_proud' or 'effort' for Mom and 'listening'
  for Ben. Pass amount=u (shot fraction) for tear travel or nods.
  Use mouth=0 for the silent beat. See kit_emotion.jpg.
- `q.dry_face(c,x,y,k=1,t=0,d=1)` places the cuff edge on the tear.
  Animate x,y for approach and retreat. d=1 reaches from the right.
  For a head radius r use k=.0036*r. See kit_wipe.jpg.
- `q.cafe_window(t)` returns a 1650 × 680 Cairo surface. Paint at .1
  scale at (1626,971) in the square. `q.bus_inside(t)` and
  `q.beach_blur(t)` return 2400 × 1350 background surfaces. Use
  `c.set_source_surface(q.bus_inside(t),0,0)` then `c.paint()`.
  The bus leaves room for a driver in the middle.
- `q.shoes_flat(c,1445,1180,.59,d=1,lift=0)` draws both shoes centered
  at the sole line. Second shoe rises by lift local pixels.
  These locations and shoes are also in sm_places.

### Framing used in the two Study sheets

The Study images exercise optional inserts in a temporary harness. Chapter
reviewers still need to call the helpers. No shot files were changed here.

- Bus at the current 1.56 zoom. Center the surface at (1200,667) with scale
  .58 in place of the brown wall. Keep DRIVER and wheel in front.
- Beach on +empty or set_live=False. For shot.camera = (x,y,z), center
  the surface on (x,y-83/z) with scale 1/z. For either plate use
  `with q.local(c,cx,cy,scale):` then set_source_surface at (-1200,-675)
  and paint. Avoid a second crowd over the blurred plate.
- At c07_n12_02 get x,y,r from s.rigs['MOM']['head'] after the lift.
  For contact use q.dry_face(c,x+.02*r,y+.37*r,.0036*r,t).
  Close eyes with blink=1 and set mouth=0. Switch to tired_proud after
  the wipe to keep the tear gone. On Ben remove old blink and roll overrides.
- q.point preserves legacy wrist placement for bare hands. The legacy
  ticket angle/scale pairs (-.65,1.45) and (-.4,1.15) follow the right
  margin of the master ticket. Use q.one_finger for an exact tip position.
  The old handwritten piano, boat and sofa descriptions now select their
  proper request numbers even if a draft call still supplies 27, 83 or 105.
