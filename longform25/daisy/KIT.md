# daisy shot kit (dykt)
```text
from dy_kit import *
line(globals(),'c03_n14',HAND('CROW',up=1))
line(globals(),'c01_n7',S('dy_room9_row','row',walks),S('dy_room9_row','close',shoes),NOSE2NOSE('dy_room9_row',ear=(.7,.85)),cues=['stops','bends'])
```
One `line(NS, line id, shot, shot..., cues=[one phrase per cut])` per line of lines.py. Modules: A/B/C places, P people, T things.
Try one frame without rendering the film: add a sample below and run `python3 kit_test.py 7` (picture: assets/kit_07.jpg).

## Shots
- `S(stage, view, paint, **opt)`: view = name from PLACES_*.md or `V(cx,cy,width)` in plate px. `ins(paint(f,c))` = drawn insert, 1920x1080.
  Options: `pan=(dx,dy,zoom)`, `push=1.15` or `'fast'`, `whip=V(..)`, `tilt=dy`, `track=chase(...)`, `shake=.4` (moment 0..1), `parallax='shoulder'|'seats'|'lamp'|'branch'|fn(c)`,
  `live=dict(...)` for the set (values may be functions of f), `mem=True` (gold memory), `transition='out'|'in'`, `dlg=False`, `locked=True`.
  **Without pan every shot moves by itself** (push in, pull out, drift left/right, by turns). `still=True` stands for 1.5 s, then breathes in.
- `f`: `f.p` 0..1, `f.t` seconds, `f.u(a,b)` eased, `f.word('please')` seconds since the word, `f.on(who,(x,y),move,d,**pose)`, `f.walk`, `f.sit`, `f.put(y,fn(c))`, `f.live(...)`.
- `IN(stage,view,paint,k=1.3)` drives in. `PAIR(stage,fn,left,right)` with fn = SIDE, LOOKUP, LOOKDOWN, WALK2. `OTS(stage,back,face)` over the shoulder.
  `MATCH(a,b)`, `REPLAY(shot)`, `SPIN(shot)`, `CROWD(f,places,mood)`, `f.town(places)`, `held('ladle','r')` as after=, `ONE`, `PUSH`, `OVER`.
- `BUBBLE_AT['c07_c4']=(x,y,size)` pins a bubble. Otherwise it looks for a free place beside the speaker and never covers a registered face.
- No cut can be longer than 5 s. A line with ONE shot, or the same shot object twice in a row, runs on as one picture (time, camera, action), no jump.
- Chapter change: last shot `transition='out'`, first shot of the next chapter `transition='in'` (board sponge). Chapter light is automatic.

## Pictures of this film
- `HAND(who,stage,up=...)` THE raised hand. Head and body are at the same place for everybody, do not change the framing. up: number, `(u0,u1,height)` or fn(f);
  0 beside the body, **.55 at the ear**, 1 straight up. `scratch=(u0,u1)`. `window=True` arm out of the round window. `front(f,c)`, `back(f)`, `emo=`, pose words.
  Ear then scratch: `up=(.1,.5,.55), scratch=(.6,.9)`. Crow gets a child's worried eyes by himself (`child=False` or emo= to change), Remy in the window gets hats, dust and no scarf. The default stage is dy_room9_row.
- `NOSE2NOSE(stage,big,small,bend=(.05,.55),ear=(u0,u1))` the tall man comes down into the picture. Dialogue after it: `bend=1`.
- `LEAN(f,None,mode,(u0,u1))` inside a paint function, for the whole class on its chairs (dy_room9 views), skip=['BEN']; or places=[(x,y)..].
  Modes forward, back, wall, left, right, both, laugh. wall, left, right, both need places (people stand).
- `DOMINO(f,None,at=(u0,u1),start=-1,end=1)` heads turn one by one, -1 left, 0 at us, 1 right; order=[...] for your own row.
- Everywhere a pair means moments of the shot: `(u0,u1)` goes 0 to 1, `(u0,u1,height)` ends at height.
- `BALLRIDE(high=(0,1),swing=.05,with_='REMY',tower=(u0,u1),wide=True,hands=(u0,u1))` helmet, harness, chain, city planes, crowd. HERO= / WITH= pose words of the two. Needs no set of its own.
- `MIRROR('tower'|'eyes'|'both',zoom=(.2,1),hand=1)` driving mirror; EYES=dict(pose) for his look.
- `RACK(stage,view,near(f,c),far(f),focus=(u0,u1[,u2,u3]))` focus goes to the near thing (and back).
- `*CROSS(now,then,view,paint_now,paint_then,order='NON')` cross-cut, one camera goes on through all cuts: len(order)-1 cues.
- `GROW(at=(.34,.66))` c06_n8, needs 5 s or more: give the same object twice, `g=GROW(); line(globals(),'c06_n8',g,g,map_shot,cues=['street','last of all'])`. `soften(c,r)`, `soft_layer(c,paint,r)`, `iron_ball`, `chain`, `crowd_below`, `far_crane`, `crow_mark`, `brick_wall` are free to use.

## Samples (number = assets/kit_NN.jpg)
(line id, shot, moment 0..1, which cut, seconds)
```python
from dy_kit import *
room='dy_room9';row='dy_room9_row'
def menu(f,c):
    c.save();c.translate(1330,-60);c.rotate(.09*sin(1.7*f.t))
    for i in range(13):stroke(c,[(0,i*40),(0,i*40+40)],('d8433a','fff6e6')[i%2],14)
    T.pencil(c,0,660,9,3600,pi/2,half='hers',letters=True);c.restore()
def plum(f):f.on('PLUM',(1000,1120),'idle',1,emo='smile')
def wall_now(f):LEAN(f,[(620+i*165,1010) for i in range(8)],'wall',1,seed=3)
def laugh_old(f):LEAN(f,None,'laugh',1)
fence=[(430+i*170,1180) for i in range(10)]
def left_arms(f):LEAN(f,fence,'left',(.05,.5),seated=False)
def plate(f,c):wood(c);T.case(c,960,560,5200,light=1)
talk=PAIR('dy_front:day+demolition',LOOKUP,'BEN','CROW',y=1230,x=1160,L=dict(reach={'l':(-.13,-.50),'r':(.14,-.50)},arms_front=True),R=dict(emo='sad',reach={'l':(-.24,-.55),'r':(.08,-.48)},arms_front=True))
samples=[
 ('c03_n14',HAND('CROW',up=1),.6),
 ('c04_n7',HAND('BEN',up=(.1,.5,.55),scratch=(.6,.9)),.75),
 ('c06_n5',HAND('CROW7','dy_room9_old_row',up=1,emo='sad'),.6),
 ('c07_n14',HAND('REMY',window=True,up=1),.6),
 ('c07_n18',HAND('CROW','dy_front:day+demolition',up=1),.6),
 ('c01_n7',NOSE2NOSE(row,ear=(.7,.85)),.95),
 ('c03_n2',S(room,'wide',lambda f:LEAN(f,None,'forward')),.9),
 ('c04_n2',S(room,'medium',lambda f:DOMINO(f,None,start=-1,end=1)),.5),
 ('c07_n22',S('dy_front:day+demolition',V(1000,1010,1150),left_arms),.8),
 ('c07_n22',BALLRIDE(high=(.3,.9),hands=1),.7),
 ('c07_n25',BALLRIDE(high=.9,with_='REMY',crowd=False,swing=.13,tower=.45),.7),
 ('c07_n21',BALLRIDE(high=(0,1,.45),wide=True),.5),
 ('c07_n13',MIRROR('both'),.95),
 ('c06_n2',RACK('dy_canteen','medium',menu,plum,focus=(.3,.6)),.95),
 ('c07_n7',CROSS(room+'_back',room+'_old','wide',wall_now,laugh_old),.5,1),
 ('c06_n8',GROW(),.9,0,8),
 ('c01_c4',OTS(row,'BEN','CROW',y=1110),.9),
 ('c02_n1',ins(plate,transition='out'),.90),
 ('c03_n1',ins(plate,transition='in'),.16),
 ('c08_c1',talk,.9),
 ('c07_b5',BALLRIDE(high=1,tower=.5),.95),
 ('c04_n7',HAND('REMY',up=(0,.9),d=-1,x=1150),.28),
]
```
