# Little Kettle shot kit
Use `from we_kit import *` and `line(globals(),lid,S(stage,view,paint),TING(),cues=['Ting'])`. One cue per cut. P people, T things, A placesA, B placesB.
S(stage,view,paint,size='medium',pan=(dx,dy,endZoom),track=None,mem=False,air=False,live={},dlg=None).
Use view name or V(cx,cy,width). push='fast', whip=V(x,y,width), tilt=-180, shake=.45, parallax='lamp'/'branch'/'shoulder'/'seats', track=chase(x0,cy,speed=1,d=1,move='run',lead=0,k=1). transition='out' then 'in' at chapter cuts.
paint(f) uses f.on(who,(x,y),move,d), f.walk(who,x0,x1,y), f.town([(x,y),...]), f.put(depth,lambda c:...), f.sit, f.live. Automatic scarf from c04 for f.on and f.walk. ins(lambda f,c: ...) uses 1920x1080. f.t local, f.T film, f.p fraction, f.u(a,b) eased, f.word(word,n=0) elapsed.
DOOR(home=False,fall=0), TING(), REVEAL(kind='crane'/'omar'/'lamp'), BALLOON(shrink=0,tod='gold'), CATCH(), ROPE(rescue=False,tod='gold'). Each accepts mem=True and camera options. DOOR, REVEAL, BALLOON and ROPE take paint= for extra action. Pass a function of f for shrink or fall.
BEATS[lid] absolute word starts, TINGS seven rescue beats, step(f.T) continuous 0..6. First hit stops payout. Use live=dict(height=lambda f:lift(f.T,.068),turn=lambda f:travel(f.T)*52/70) for wide valley scale .068. T.row and A.lift both ease the same fractional step internally. travel(f.T) is the eased count for custom knot marks. Alignment reads note in c02 and Ding in c06. c07_n15 is a mention only.

## Frame examples
Each tuple pairs a line ID with a shot. Register selected shots with line.
```python
from we_kit import *
examples = [
('c01_n3', DOOR()),
('c02_n3', DOOR(home=True)),
('c02_n6', TING()),
('c06_n3', TING()),
('c07_n12', TING()),
('c01_n2', REVEAL()),
('c02_n4', REVEAL('omar')),
('c03_n2', REVEAL('lamp')),
('c04_n5', BALLOON()),
('c05_n1', BALLOON(tod='night')),
('c04_n9', CATCH()),
('c07_n11', CATCH(mem=True)),
('c04_n1', ROPE()),
('c07_n13', ROPE(rescue=True)),
('c07_n14', S('we_valley:day+fog','wide',lambda f:None,live=dict(height=lambda f:lift(f.T,.068),turn=lambda f:travel(f.T)*52/70))),
('c03_n1', S('we_square:day',V(1200,900,1280),lambda f:f.town([(840,1095),(1200,1095),(1550,1095)]),parallax='branch')),
('c08_n3', BALLOON(shrink=lambda f:f.u(),tod='day')),
('c07_n15', TING(hold=True)),
('c07_b3', DOOR()),
('c07_n16', ROPE(rescue=True)),
('c08_n4', ROPE(tod='day')),
('c03_n1', ins(lambda f,c:(wood(c),T.screwdriver(c,865,680,4)))),
('c03_n1', S('we_square:day',V(960,850,1380),lambda f:f.walk('BEN',640,1560,1095,k=1),track=chase(640,850,move='walk',end=1560,lead=150))),
('c01_n4', S('we_square:day','wide',lambda f:f.crowd(275,2130,1030,1220,rows=2,per_row=6))),
]
```

Use DOOR() on c07_n11 and c07_b3 for the microphone pose. In other chapters it pushes. TING(hold=True) keeps the striker off the steel. The close-up reads film time, so include the actual aligned onset in the shot. c07_n12 arrests the line. The six rises are n13 twice, n14 three times and n16 once. For a dock close-up set height to lift(f.T,.96) plus the starting offset for that view.
ROPE shows the leading section in profile with the rest continuing offscreen. Pass team=('BEN','OMAR',...) to change the bridge left side. Use T.falling for the splash cut. Rescue includes Ben through n10 and the red jumpers from n13, so use that profile after they join. Pass tod='day' after rain. Use f.crowd(x0,x1,y0,y1,rows=2,per_row=6) for reaction crowds.
