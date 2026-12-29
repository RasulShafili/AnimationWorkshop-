# Bellwater shot kit
Use `from ts_kit import *` in shots_cNN.py. Sister syntax. Register with `line(globals(),lid,S(...),S(...),cues=["word"])`.
S(stage,view,paint,size='medium',pan=(dx,dy,endZoom),track=None,mem=False,air=False,live={},dlg=None).
Use push='fast', whip='close' or whip=V(x,y,width), tilt=-180 (up), shake=True or shake=.45 (impact fraction),
parallax='lamp' / 'branch' / 'shoulder' / 'seats'. track=chase(x0,cy,speed=1,d=1,move='run',lead=0,k=1)
or track=follow(lambda u,T:(x,y),up=200,lead=50). f.t local, f.T film, f.p fraction, f.u(a,b) eased.
Returning shots CLAP(lit=True,times=1), COUNT(n), POCKETS(out=False,almost=False), JAM(lunch=False),
WATCH(value='00:10',wrist=False), WHEEL(), SEAT(). Pass mem=True for flashback.

## Examples
Each expression below is one shot. Put one or more after the line ID. Use one cue per cut.
```python
from ts_kit import *
fair='ts_fair:dusk'
pair=lambda f:(f.on('BEN','hero'),f.on('ROSIE','friend',d=-1))
examples=[
 WATCH('10.00'),
 WATCH('23:59',wrist=True),
 WHEEL(lamps=.85),
 WHEEL('day',lamps=0,build=.68,rot=0),
 S(fair,V(950,747,1000),pair,push='fast'),
 S(fair,V(950,815,920),pair,whip=V(1450,815,920)),
 S(fair,'medium',pair,tilt=-180,parallax='branch'),
 S(fair,'wide',pair,shake=.5,parallax='lamp'),
 S(fair,V(1200,852,1400),lambda f:f.town([(675,1130),(1100,1130),(1550,1130)]),live=dict(table=False),mem=True),
 S(fair,V(900,860,1240),lambda f:f.walk('BEN',600,1750,1130,k=1),live=dict(table=False),track=chase(600,860,move='walk',k=1,end=1750)),
 S(fair,'medium',pair,track=follow(lambda u,T:(965+100*u,1130),up=280),parallax='shoulder'),
 ins(lambda f,c:(wood(c),T.ticket(c,960,540,3))),
 CLAP(),
 CLAP(False,4),
 COUNT(10),
 POCKETS(),
 JAM(),
 JAM(lunch=True),
 SEAT(),
 SEAT(final=True,live=dict(applause=1),hands='clap',over=dict(emo='happy')),
 WATCH("23:59",stop="00.00"),
 POCKETS(out=True),
 COUNT(0,mem=True),
 S(fair,"wide",pair,parallax="seats",transition="out"),
]
```

## Builder notes
- Each chapter defines CUTS via line(). Use actual line IDs and cue phrases from lines.py. Only split where filmkit has enough words. Silence a reaction with dlg=False. Use AIR and WAIVE only with a reason in the chapter.
- V takes centre x, centre y and width in plate pixels. A plain shot eases in by 3% per second plus the pan factor. Use push='fast' for an early shock, or a numeric end multiplier. Tilt takes signed plate pixels. Whip takes a second named view or V on the same plate. The whip crosses the middle 36% of the shot. Shake peaks at the supplied fraction and lasts 0.38 s.
- Match chase to walk including move, d, speed, k, who, t0 and end. Numeric follow starts at B.step(first) and advances one step per rate. A callable follow takes local and absolute seconds. Allow space for filmkit edge clamping. Parallax accepts a screen-space painter taking c or any of the four presets. Check the full move for face clearance.
- One world wash per chapter follows the ID. Choose the actual time of day in the set key. Add transition='out' on the last outgoing shot and transition='in' on the first following shot. The seven matches are rim to insect, July leaf, fair bulbs, drop to bulb, crossed ticket, rolling rim and sparks to morning. Keep the centre clear around the cut. No outgoing effect after c08.
- f.on(who,at,move,d,**pose) accepts a mark or feet (x,y). f.sit(who,seat,move='sofa',over=pose) uses the set chair. f.walk(who,x0,x1,y,move='walk') stops on arrival. f.put(depth,painter) draws painter(c). f.town takes a list of feet. f.crowd forwards to Scene.crowd. f.word(word,n=0) returns signed seconds since the indexed word. f.live runs once automatically, with live=dict(...) values evaluated as functions of f if callable. Call it explicitly for overrides.
- P, T, A and B are ts_people, ts_things, ts_placesA and ts_placesB. ins takes a painter (f,c) covering 1920 by 1080. Keep the subject inside the central 80%. For a count attached to a moving object use T.count at that object's anchor. COUNT and WATCH accept functions of f as values. WATCH with stop shows both clocks. CLAP emits light on the first cycle only. For the four failed tries use lit=False and times=4.
- WHEEL uses the roofs plate. build is the fraction of cabins installed. roll is signed displacement, rot is clockwise radians, riders and lamps pass to A. SEAT reserves front for Ben. Use empty=True for the dark hall, final=True for the full gallery. hands defaults to pockets, 'clap' animates applause and 'knees' keeps the original seated pose. Pass paint(f) to replace Ben while retaining the same lens.
- assets/kit_0.jpg through kit_5.jpg follow the example order, four shots per page. The two bridge sheets show either side of the cut against a test plate.
