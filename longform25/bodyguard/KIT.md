# Kettle Lake shot kit

In shots_cNN.py import from bg_kit and register each line once with line(globals(), lid, shot, ...). For multiple shots give cues=['word', ...] with one lowercase phrase per cut. Dialogue defaults on for the scripted speaker. Use dlg=False on reaction cuts. Keep Greta registered as GRETA. c05_g1 splits after three words and c07_g3 advances by sentence. Other speech uses filmkit bubble avoidance. Keep open space beside the speaker and check the last frame too.

## Layout
PAIR(stage, fn, left, right, ...) returns an S with an automatic camera. SIDE, LOOKUP, LOOKDOWN and WALK2 also work as paint functions fn(f,left,right,...). Default left/right are BEN/GRETA, reversed for LOOKDOWN. L and R are pose dictionaries for f.on, including after=held('flag','r'). x,y are midpoint and floor in plate pixels, gap is in metres, width overrides framing in plate pixels. Default y=1190. Use y above 1018 numerically for the foreground cafe row.
- SIDE seats both on individual fitted chairs, Greta on a higher seat with foot support. It supplies the front table and disables the cafe's extra table fronts. Default x=1760 in the cafe. table(c,x,y,m) receives tabletop centre and pixels per metre.
- LOOKUP and LOOKDOWN set mutual gaze using actual heights. x defaults to 1200. Keep automatic width for both heads.
- WALK2 uses the left character's stride and inverts the right gait for matching distance. d=1 or -1. Default x starts 490 px before centre. The pair stops before the plate edge. Set end= in pixels to stop earlier.
- RECEIPT(new=False), MAP() and WALL(0..3,tiny=False) are slow pushes. PAPER accepts a draw(c,x,y,ppm) override. WALL uses the boiler set.
- S(stage,view,paint) takes a set view or V(cx,cy,width). Options include pan=(dx,dy,end_zoom_factor), push=1.15, whip=V(...), tilt=dy, track=chase(...), shake=0.4, parallax='lamp' / 'branch' / 'shoulder' / 'seats' / callable(c). Use transition='out' on the last shot and 'in' on the next. Colours follow the line chapter. Use :sunrise for dawn.
- F supplies f.p, f.u(a,b) eased progress, f.t shot clock, f.T film clock, f.id, f.word('word'), f.put(depth,draw), f.k(y), f.on, f.walk, f.sit and f.live. A and B are the two places modules, P people, T things. Live kwargs can be functions of f. OVER uses thing(c,x,bottom_y,ppm). held accepts T function names with ppm or a callback(c,x,y,body_height).

## Frame examples
These are independent technique tests, not production cuts. Each tuple is (line ID, shot, sample fraction). Register just the ID and shot. The corresponding JPGs are assets/kit_01.jpg through kit_17.jpg in order.

```python
from bg_kit import *
def parcel(c,x,y,m):
    box(c,x-.34*m,y-.22*m,.68*m,.22*m,'cf8246',6,5)
    rect(c,x-.03*m,y-.22*m,.06*m,.22*m,'f8d994')
def pushing(f):
    PUSH(f,'BEN',1060,1190)
    f.put(1189,lambda c:box(c,1260,805,350,385,'b57648',6,6))
def _note(c):
    box(c,490,250,940,570,'fff5c5',28,8)
    label(c,'30 DAYS',960,540,140,'713b30')
def lunch(c,x,y,m):
    oval(c,x-.52*m,y,.28*m,.06*m,'fff8df',4)
    T.sandwich(c,x-.52*m,y-.04*m,m*1.35,half=True)

examples = [
    ('c01_g2',PAIR('bg_cafe',SIDE,table=lunch,L=dict(emo='surprise'),R=dict(face_yaw=0,look=(0,0)),live=dict(mood='freeze')),.7),
    ('c01_b1',PAIR('bg_cafe',LOOKUP,x=1830,live=dict(tables=False,mood='freeze')),.7),
    ('c03_g2',PAIR('bg_lake:sunrise',LOOKDOWN,right='TOBY',L=dict(emo='sad')),.7),
    ('c02_n4',PAIR('bg_hall',WALK2,live=dict(crowd=False)),.7),
    ('c01_n6',PAIR('bg_lake:night',LOOKUP,L=dict(outside=True),R=dict(emo='scared'),transition='out'),.95),
    ('c05_g1',PAIR('bg_hall',LOOKUP,R=dict(emo='sad'),live=dict(crowd=False)),.8),
    ('c07_g3',S('bg_mill:night',V(1200,790,930),lambda f:f.on('GRETA',(1010,1170),emo='scared')),.38),
    ('c02_n3',IN('bg_hall',V(1200,795,840),lambda f:f.on('BEN',(1200,1190),after=held('chalk'),reach={'r':(.23,-.57)}),live=dict(crowd=False)),.7),
    ('c02_n6',S('bg_hall',V(1200,780,1660),lambda f:OVER(f,'BEN',1200,1160,parcel),live=dict(crowd=False)),.7),
    ('c02_n1',S('bg_hall',V(1200,887,1340),pushing,live=dict(crowd=False),shake=.4),.7),
    ('c03_n1',S('bg_lake:sunrise',V(950,725,1930),lambda f:f.on('BEN',(1230,1110),outside=True),whip=V(1330,760,1550),tilt=20,parallax='lamp',live=dict(flags=[(1520,1090)] )),.7),
    ('c04_n1',ins(lambda f,c:(wood(c),_note(c)),dlg=False),.7),
    ('c05_n2',RECEIPT(),.7),
    ('c06_n3',WALL(2),.7),
    ('c06_n10',MAP(),.7),
    ('c08_n5',RECEIPT(new=True),.7),
    ('c08_n6',WALL(3,tiny=True),.7),
]
```
- Greta in c01-c04: emo neutral is drawn as a half-lidded GLARE (kit sets P.GLARE; pose glare=False turns it off for one shot). From c05_n4 on her eyes are open and soft.
