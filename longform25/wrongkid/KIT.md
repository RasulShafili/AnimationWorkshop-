# Snowford shot kit

Use `from wk_kit import *` and `line(globals(),'c01_n1',ANVIL(),S('wk_kitchen','medium',lambda f:f.on('BEN')),cues=['family'])`. One cue per cut. S(stage,view,paint,size='medium',pan=(dx,dy,end_zoom),live=dict(...),dlg=None,air=False,mem=False). View name or V(cx,cy,width). Same F as sister. A = placesA, B = placesB, P = people, T = things. Automatic live once. Pass live values or lambda f: value. For manual live use flat=True.

Camera keywords on S and ins
* push='fast' or push=1.25, whip=V(x,y,w) or whip='close' from starting view, tilt=-300, shake=True or shake=.6 at 60%.
* track=chase(x0,cy,speed=1,d=1,move='run',lead=0,who='BEN',k=1,t0=0,end=None) or track=follow(lambda u,T:(x,y),up=220,lead=60). Match walk scale k.
* parallax='lamp' / 'branch' / 'shoulder' / 'seats' or callable(c) in 1920x1080 coordinates. transition='out' then transition='in' on the next shot.

Callbacks returning S
* ANVIL(paint=None,**kw), STAIRS(paint=None,**kw) take optional paint(f). Pass live= for set state.
* FACE('anvil' / 'car' / 'beam',emo='sad'), STEPS(number=30,run=False), BEHIND(), SLIDE(rescue=False), NOTEBOOK(day=1). All take camera keywords.

## Executable examples

```python
from wk_kit import *
street='wk_street'
pair=lambda f:(f.on('BEN',(870,1100),outside=True),f.on('ROSIE',(1430,1100),d=-1,cape=True))
runner=lambda f:f.walk('BEN',620,1840,1100,'run',speed=.46,k=1,outside=True)
examples=[
 ('c01_n4',FACE()),
 ('c05_n4',FACE('car')),
 ('c07_n5',FACE('beam')),
 ('c02_n2',STAIRS()),
 ('c04_n7',STEPS(30)),
 ('c07_n7',STEPS(32,True)),
 ('c03_n5',BEHIND()),
 ('c03_n6',SLIDE()),
 ('c07_n15',SLIDE(True)),
 ('c03_n2',NOTEBOOK(9)),
 ('c03_n5',S(street,V(870,820,1130),lambda f:f.on('BEN',(870,1100),outside=True),push='fast',parallax='branch')),
 ('c03_n5',S(street,V(870,850,1420),pair,whip=V(1430,850,1420))),
 ('c03_n5',S(street,V(1160,980,1300),pair,tilt=-300,parallax='lamp')),
 ('c03_n5',S(street,V(680,875,1130),runner,track=chase(620,875,.46,lead=60),parallax='branch')),
 ('c07_n3',S('wk_rink','medium',lambda f:f.on('ROSIE',cape=True),shake=True,parallax='seats',live=dict(crack=1))),
 ('c06_n2',S('wk_stairs','p_train',lambda f:None,'wide',mem=True)),
 ('c03_n5',S(street,'medium',lambda f:f.town([(810+i*217,1100) for i in range(5)]),parallax='shoulder')),
 ('c05_n6',ins(lambda f,c:(wood(c),T.notebook(c,960,540,680)),transition='out')),
 ('c01_n1',ANVIL()),
 ('c08_n7',ANVIL()),
 ('c02_n3',S('wk_kitchen:dusk+birthday',V(1130,818,1680),lambda f:f.sit('BEN','seat_l','table'),live=dict(on='cake'),transition='in')),
]
```

## Blocking and timing

- f.id is the line id. f.t is local time, f.T is film time, f.p is shot progress, f.u(a,b) eases a fraction range. f.word(w,n=0) is signed time since the nth occurrence on that line. Choose a word present in the aligned transcript.
- f.on(who,at='hero',move='idle',d=1,z=None,k=None,after=None,**pose) uses marks or (x,y), scales to floor and supplies speaking mouth. after(c,rig) runs immediately after drawing. f.walk(who,x0,x1,y,move='walk',d=None,speed=1,t0=0,stop='idle',...) stops at target. Pass outside=True on Ben and cape=True on Rosie from c03_n4.
- f.sit(who,seat,move='sofa',d=None,over=None) needs a visible seat. f.put(depth,draw) queues draw(c). f.rigs(ben,rosie) registers a pair for bubbles. f.town and f.crowd take (x,y) pairs, optional who list, seed, move or walk. f.live(**options) suppresses the automatic live pass.
- ANVIL() uses the sheet. At c08 it switches to clear light and walking Ben. behind(f,c) replaces Ben. Supplying paint(f) instead selects the physical kitchen table for set blocking. STAIRS uses the real wall, default empty final frame. Use live to change its pictures. FACE uses the same face anchor with the beam overhead. STEPS accepts one numeral or a sequence in crossing order. Keep running inserts under eight seconds. SLIDE ends before the final bays drop. Cut to the back door for the exit. NOTEBOOK uses T.notebook with page='eggs' by default, day=1 animates the breakage.
- Chapter light is a light wash over native set lighting. Use the storyboard's object match cuts at chapter boundaries. The optional knitted wipe pairs out and in across a cut, best on narration. Render examples individually, as several demonstrate alternatives on the same line.
- For the storyboard match cuts, transition=('out',draw) paired with ('in',draw) takes a screen-space draw(c,amount). Amount eases from 0 to 1 at the cut, then back to 0. Draw the same shape in the same position at 1. Match cheese to wool, handle to pole, brass to mic, tile to landing, pencil to lock, snow to ceiling and boots to morning. With no transition the shot cuts directly.
