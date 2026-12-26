# Lunchchef chapter kit

Use a unique action per shot in shots_c01.py through shots_c13.py. Filmkit assigns line_01, line_02 in CUTS order. Add cue pairs for multi-shot lines. Use the actual line text for dialogue. Rosie says “Oh, Ben. That isn't joy.” at c10_r1.

Run the twelve examples from this folder with `ulimit -v 1500000; OPENBLAS_NUM_THREADS=1 FK_WORKERS=2 PYTHONPATH=../pipeline python3 lc_kit.py`.

```python
import lc_kit as q
from lc_kit import Frame,cut
def ripple(s):
    with Frame(s) as f:q.WORM(f)
def dance(s):
    with Frame(s) as f:q.DANCE(f)
def beans(s):
    with Frame(s,set_live=False) as f:q.BEANS(f)
def hot(s):
    with Frame(s) as f:q.HOT(f)
def bite(s):
    with Frame(s,table=True) as f:
        f.taste('OMAR','sleepy',seat='left',kind='pancakes')
        f.put(1210,lambda c:q.T.dish(c,'pancakes',1490,963,'sleepy',s.u,1.2,bitten=s.u>=.55))
def tape(s):
    with Frame(s,set_live=False) as f:q.printing(f,'BRAVE')
def chair(s):
    with Frame(s) as f:q.CHAIR(f)
def ring(s):
    with Frame(s,set_live=False) as f:q.RING(f)
def pool(s):
    with Frame(s,set_live=False) as f:q.SWIM(f)
def bread(s):
    with Frame(s,set_live=False) as f:q.CHEESE(f)
def stir(s):
    with Frame(s) as f:q.OAR(f)
def truth(s):
    with Frame(s,view='mic',mic=False) as f:
        f.feed(lambda c:q.M.draw(c,'idle','ROSIE',1200,731,s.u,-1,1.68,over=q.C.wardrobe('ROSIE','winter')))
        f.on('BEN',emo='hurt')
CUTS=[
 ('c01_n1',[cut('lc_cafeteria+low+withsnow','ripple',(1170,961,1.39)),cut('lc_cafeteria+dance+withsnow','dance','wide')],[('headmaster',.5)]),
 ('c01_n2',[cut('lc_cafeteria','beans',q.INSERT,push=True)]),
 ('c02_b1',[q.big_face('lc_kitchen+snow','hot','BEN')]),
 ('c03_n2',[cut('lc_home','bite',(1500,779,2.15),push=True)]),
 ('c03_n5',[cut('lc_home','tape',q.INSERT,push=True)]),
 ('c03_n9',[cut('lc_cafeteria','chair','wall')]),
 ('c05_n10',[cut('lc_church','ring',q.INSERT,lock=True)]),
 ('c09_n7',[cut('lc_kitchen:night','pool',q.INSERT,push=True)]),
 ('c09_n8',[cut('lc_kitchen:night','bread',q.INSERT,push=True)]),
 ('c10_n5',[cut('lc_stadium','stir',(1080,820,1.42),push=True)]),
 ('c10_n7',[cut('lc_stadium','truth','screen',push=True)])]
```

## Authoring

Use `import lc_kit as q` and `from lc_kit import Frame, cut`. Each action receives Filmkit's Scene. Frame queues live layers once on exit. Filmkit flushes. Pass set options from PLACES_A/B/C.md to Frame. Pass set_live=False for opaque inserts. Place effects in world pixels with f.put(depth, painter), where painter takes a Cairo context. The clock f.t is local seconds.

- f.on(who,move,at,d,emo=...), f.walk(who,start,end), f.seat(who,seat,move) supply wardrobe and speaking mouths. Use version=None for deliberate exceptions. f.carry(who,kind,at,d,emo,**options) uses the CAST.md grips.
- f.taste(who,feeling,at,d,start=0,kind='soup',seat='left') draws one eater. Use a registered seat or omit seat for standing. Paint food separately. The current lc_things bite lands at .55 s, then chewing, .4 s hold and breath at 1.52 s, face at 1.93 s. Allow 3 s. The wrapper starts the fork at .22 s to avoid negative lift.
- f.crowd('dance') or f.crowd('still') in the hall. In the stadium use 'wait', 'spoons', 'cry' or 'phones' with a 0–1 amount. f.feed(fn) clips fn(c) inside the board. f.stairs(who,reverse=False,seconds=.44) follows the home, station or stadium treads.
- With q.INSERT and push=True use q.phone(f,left,right,speaker), q.hand(f,'box',label=q.cast.EMPTY), q.sign(f,'POTATOES'), q.printing(f,'BRAVE') or q.CHEESE(f). Use short maker labels. For the long box inscriptions use T.prop with label. q.big_face(key,action,who,at='center',dlg=True) makes a close beat. Pass dialogue only when the speaker rig is registered.
- q.cut(key,action,view,size,dlg,transition=True) requests an extra shutter for a major jump. Chapter starts c02–10 and c13 have one automatically. No shutter during the live chase. q.cut accepts world and saturation for memories. Keep actions unique. Set lock=True only for the ring.
- cast.state(line,stage) returns the end of line. cast.clothes(who,line,stage) returns a C.wardrobe version or None. Stage is optional. The version net omits Ben's bib. Use disguise before Grubb takes off her glasses and reveal after. Pick the right side of a handoff inside a line.
- q.lc_state(shot,clothes={'BEN':'net'},days=3,snow=True,spoon='BEN',ring='bag',box=q.cast.EMPTY,world='steel') compares supplied fields. Frame checks actor versions, declared grades, spoon and final box carriers, live counts and explicit snow. Read warning messages against the board. Opaque custom art and omitted props need visual checks.
- Use +snow or +withsnow for the school in c01–02 and winter, +cold for c08, :night for the c09 kitchen and +c13 in spring. Put time of day before variants. The grade cannot add missing snow to a baked plate.

## Reprise cameras

Use q.reprise(key,action,'CHAIR') as the beat and q.CHAIR(f) inside Frame. Match action names to line IDs including _g for Grubb on HOT. For a return, change only the stated details.

| Picture | Stage and choices |
|---|---|
| SWANS | lc_gate or campus_yard, six fixed extras |
| CHAIR | lc_cafeteria, who='NIA', taken=True after theft, friend='BEN' for the companion |
| HATCH | lc_cafeteria, cook overrides the c13 strip |
| WINDOW | lc_bus, wedding follows c13_n2 |
| HEDGE | lc_hill, bench follows c13_n3 |
| RING | lc_church or lc_stadium, fixed camera. Chapter cues must give it 3 seconds |
| SACK | lc_kitchen+sack+withsnow or lc_kitchen:night+sack |
| SWIM | lc_kitchen, surface print in c05, clasp below in c09 |
| BOWL | lc_stadium, full tiers above the rim |
| HOT | lc_kitchen or lc_stadium, use dlg=True for spoken lines |
| MOP | lc_kitchen+sink+withsnow, lc_stadium or lc_kitchen+c13 |
| BEANS | lc_cafeteria then lc_kitchen |
| CALL | lc_gate, lc_cafeteria, lc_stadium, Dex's phone |
| WORM | lc_cafeteria+low+withsnow, reuse amber grade in the c09 memory |

DANCE uses the school's live tabletops. Use lc_cafeteria+dance+withsnow so QA knows both table banks. OAR includes both grips and foreground soup. Use the stir camera above.
