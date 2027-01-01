# Whitepan shot kit
Use `from sc_kit import *` and `line(globals(), 'c01_n2', KNOCK(7, {}, ['knock','three','times']))`. For multiple shots give cues=['word', ...] with one phrase per cut. Dialogue follows the script unless dlg=False. Reserve space above and beside the speaker.
- S(stage,view,paint) uses a set view or V(cx,cy,width). Options include pan=(dx,dy,end_zoom_factor), push=1.15, whip=V(...), tilt=dy, track=chase(...), shake=0.4, parallax='lamp' / 'branch' / 'shoulder' / 'seats' / callable(c), still=True. Use transition='out' then 'in' at chapter cuts.
- PAIR(stage, fn, left, right, ...) returns an S. SIDE (chairs and table), LOOKUP, LOOKDOWN and WALK2 also work as paint functions fn(f,left,right,...). Default BEN/JUNO, reversed for LOOKDOWN. L and R are pose dictionaries for f.on, including after=held('spoon','r'). x,y are midpoint and floor in plate pixels, gap in metres, width overrides framing. Default y=1190.
- F supplies f.p, f.u(a,b) eased progress, f.t shot clock, f.T film clock, f.id, f.word('word'), f.put(depth,draw), f.k(y), f.on, f.walk, f.sit and f.live. A/B/C are places, P people, T things. Live kwargs can be functions of f. OVER uses thing(c,x,bottom_y,ppm). held accepts T function names with ppm or a callback(c,x,y,body_height).
- KNOCK(number, hero={}, cues=('knock','three','times')), WALKNIGHT(), RUNAWAY(), SPIN(shot), REPLAY(shot,view=None), *MATCH(a,b), CROWD(f,places,mood='POLITE',gaze=(1200,800)). 

## Technique checks
These independent samples use a line ID, a shot and a sample fraction. Pass just the first two after globals() to line. For a matched cut, use line(globals(), lid, *MATCH(a,b), cues=['market']). Centre the two circles and give them the same screen diameter. REPLAY takes an S or registered action name and optional replacement view and paint.

```python
from sc_kit import *
street='sc_street'
door='sc_door:night'
talk=PAIR(street,LOOKUP,y=1130,gap=1.32)
def watch(f):
    CROWD(f,[(750,1120),(1030,1120),(1310,1120),(1590,1120)],
          ['POLITE','FLAT','HAPPY','NORMAL'],(1850,710))
def plate(f,c):
    wood(c)
    T.number_plate(c,960,540,3000,7)
a,b=MATCH(ins(mine_circle),ins(market_circle))
samples=[
 ('c01_n2',KNOCK(7,{},['knock','three','times']),.55),
 ('c03_n12',KNOCK(12),.25),
 ('c07_n6',KNOCK(9),.5),
 ('c08_n7',KNOCK(13),.55),
 ('c03_n11',WALKNIGHT(),.54),
 ('c07_n19',RUNAWAY(),.55),
 ('c03_j1',talk,.48),
 ('c04_n9',REPLAY(talk),.46),
 ('c02_n1',S(street,V(1200,895,1420),watch,parallax='branch'),.54),
 ('c06_m2',SPIN(S(door,V(1200,760,870),lambda f:f.on('BEN',(1160,1095),'asleep'),dlg=False)),.72),
 ('c06_n12',a,.9),
 ('c06_n12',b,.1),
 ('c01_n5',ins(plate,transition='out'),.88),
 ('c03_n1',PAIR(street,WALK2,gap=1.24,y=1120),.43),
 ('c03_n2',PAIR('sc_canteen',SIDE,gap=1.28,x=1430,y=1160,width=1230),.60),
 ('c01_n1',IN(door,V(1290,785,720),lambda f:f.on('BEN',(1180,1095),'asleep',reach={'r':(.20,-.56)})),.48),
 ('c07_n8',S(street,V(1100,900,850),lambda f:f.on('IVY',(1100,1130),spoon=False,reach={'r':(.23,-.58)},after=held('spoon')),push=True),.51),
]
```

## Timing and limits
- The JPGs use independent technique scenes. The four door images show the third actual word contact. Other previews use a two-second test clock. Register the first two fields only. Each call must have its own line ID in production.
- KNOCK derives the costume and expression from the chapter. The hero dictionary passes pose options to P.person. Keep the right hand and facing under kit control. Set color='rrggbb' to override the door. Door 9 in the c07 example is an assumption. Match the prior shot. Pass three plain tokens, in speech order. Missing alignment falls back to 22%, 49%, 76%.
- WALKNIGHT tracks the two gaits 3.4 m apart. Chapter 1 shows just Milo’s glow. The street supplies far shore, houses and near fence. Give live=dict(holes=[...]) for empty plots. RUNAWAY limits its gait to the available road, so use a short beat for a fast chase.
- CROWD uses one mood, a sequence of moods or a callback of the index. POLITE, FLAT, HAPPY, NORMAL, RUN and KNOCK work with the film cast. A dict per person can include mood, knock_with, emo or after. Supply people=P.KIDS for school.
- REPLAY reverses f.on and f.walk blocking around the camera centre. Pass paint= for bespoke props, seats or a different reverse angle. SPIN rolls the set and cast together. Screen overlays and speech stay upright.
- TALKBOX(c,shot,t,speaker,rigs) runs automatically after the grade. It uses short aligned phrases and checks the registered heads. Keep space beside the speaker. Keep non-speaking extras in the rigs when close. Check wide crowd dialogue by eye.
- MATCH locks two centred views. The included mine_circle and market_circle paints use the same radius at the cut. For other circles set the two V widths proportional to their diameters.
- Use transition='out' and transition='in' on adjacent boundary shots. The ring is drawn by the kit. Each chapter has a light colour wash. Set time of day on the stage itself.
