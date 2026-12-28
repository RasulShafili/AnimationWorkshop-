# Saltby chapter kit

Each chapter owns shots_cNN.py. Import dr_kit before resolving any set. Define CUTS, unique module-level action functions and optional AIR, WAIVE, NEW_TIME as in filmkit.chapters. Replace the starter c01 dummy CUTS when writing the opening. One Frame per action, filmkit flushes it. The example table pairs a script line and a beat with a callable body. Copy the body into a named action and use the beat in CUTS. Use cues for multiple beats per line.

```python
import dr_kit as q
from dr_kit import Frame,cut

def c01_thought(s):
    with Frame(s) as f:
        f.on('BEN',emo='sad')
CUTS=[('c01_n4',[q.big_face('dr_art:day','c01_thought','BEN')])]
```

```python
examples=[
 ('c01_n4',q.big_face('dr_art:day','thought','BEN'),lambda f:f.on('BEN',emo='sad')),
 ('c01_n5',q.two_faces('dr_art:day','friends',('BEN',(950,1130)),('OMAR',(1280,1130))),
    lambda f:(f.on('BEN',at=(950,1130)),f.on('OMAR',at=(1280,1130),d=-1,emo='happy'))),
 ('c02_n2',q.reprise('dr_kitchen:night','gift'),lambda f:q.hand(f)),
 ('c03_n10',q.reprise('dr_room:night','call'),lambda f:q.phone(f)),
 ('c02_n2',q.reprise('dr_kitchen:night','mail'),lambda f:q.letter(f,name='BEN')),
 ('c02_n2',q.reprise('dr_kitchen:night','sheet'),lambda f:q.paper(f,title='SALTBY')),
 ('c03_n2',cut('dr_street:day','arrive','wide','wide',pan=(35,0)),lambda f:f.enter('BEN',at=(980,1210),gait='run')),
 ('c03_n2',cut('dr_street:day','leave','wide','wide'),lambda f:f.exit('OMAR',at=(950,1210))),
 ('c04_n1',cut('dr_street:dusk','watch','wide','wide'),lambda f:q.reaction(f,n=4)),
 ('c07_n7',q.reprise('dr_pier:storm','recall'),lambda f:q.memory(f,lambda c,t:q.T.PAGE(c,t,'bike',hand=False,brake=1))),
 ('c02_n2',q.reprise('dr_kitchen:night','quick'),lambda f:q.montage(f,q.hand,('friend',.4,q.letter))),
 ('c03_n2',cut('dr_street:day','drift','wide','wide',pan=(40,0)),lambda f:f.parallax(1280,lambda c,t:q.I.draw(c,'cat',1000,1280,420,t,'sit'))),
]
```

```python
examples += [
 ('c01_n1',q.reprise('dr_art:day','draw'),lambda f:q.PAGE(f,draw=.85+.15*f.p)),
 ('c01_n2',q.reprise('dr_art:day','pop'),lambda f:q.PAGE(f,peel=f.p)),
 ('c03_n10',q.reprise('dr_cinema:night','alone'),q.SEAT),
 ('c08_n5',q.reprise('dr_kitchen:day','again'),q.FAMILY),
 ('c07_n11',q.reprise('dr_pier:storm','fix'),q.EYEBROWS),
 ('c04_n7',cut('dr_cafe:night','chairs','six','wide'),q.CAFE),
 ('c05_n5',cut('dr_school:day','copy',(860,851,1.38)),q.CHAIR),
 ('c06_n6',q.reprise('dr_studio:day','ink'),lambda f:q.scribble(f,.55+.45*f.p)),
]
```

```python
examples += [
 ('c03_n2',cut('dr_street:day','race','wide','wide'),lambda f:q.bike_chase(f,catch=True)),
 ('c03_n2',q.reprise('dr_street:day','brakes'),q.FIX),
 ('c03_n7',cut('dr_beach:day','roll','wide','wide'),q.beach_roll),
 ('c03_n8',cut('dr_beach:dawn','rise','wide','wide'),q.bridge_rise),
 ('c07_n9',cut('dr_pier:storm','climb','wide','wide'),q.ladder),
 ('c07_n11',cut('dr_pier:storm','touch','wide','wide'),q.ladder),
 ('c07_n13',cut('dr_pier:storm','lift','wide','wide'),q.rescue),
 ('c04_n1',cut('dr_street:dusk','sell',(1000,890,1.5)),lambda f:q.cat_life(f,'sell',1000,910,360)),
]
```

## Working conventions

- Use q.cut for world shots. Pass a view name from PLACES_A/B or (cx, cy, zoom), size, dlg=True on the speaking beat, optional pan=(dx,dy) in plate pixels, push=.025 per second and transition=True for a passing page edge. The board cuts on actions, so transitions are opt-in. Use a unique action name. Repeated inserts use q.reprise and the same 1920 × 1080 lens. The grade runs once after the scene. Raw filmkit beats retain their usual camera.
- Frame automatically adds live scenery once, including animated water and furniture. Pass live options at construction or change f.opts. Use set_live=False for a custom composite. Inserts switch it off automatically. f.put(depth, painter) takes painter(c). f.parallax takes painter(c, shot_clock). No manual flush.
- f.on(who,move,at,d), f.seat(who,seat,move), f.walk(who,start,end), f.enter and f.exit use live actor marks. Use a tuple for an exact foot point. Use f.on for OMAR2 and f.seat for his chair. Use f.walk for human cast. Pass emo, over, prop, hold and after as applicable. f.on accepts m in pixels per metre and z as a sorting override. Speech uses the line speaker. Set dlg on the beat. Keep the rig in the shot.
- f.data is cast.state(line,stage), f.id is the spoken ID, f.p is the beat fraction, f.t is the beat clock. State is the end of a line. Stage disambiguates exteriors for Rosie. q.check(s.shot,clothes={'ROSIE':'yellow'},brow=-1) warns against the table. Frame also checks costume declarations, explicit top colours and discrete live states. Intermediate choices such as a dry café on the first c04_n6 beat may intentionally differ. q.montage reads the aligned line words that Filmkit also writes to words.json and falls back to beat fractions.
- q.PAGE(f,name,draw=f.p) follows the ink marks. Options must be hashable. For the opening start near .85 and end at 1. Use name=None for blank. Use peel=f.p on the next beat. For a world landing, first paint a sheet and call q.peel_world(f,name,(page_x,page_base,relative_scale),(x,floor),m). Leave room for the pop. For a close crop use zoom=1.27,center=(451,258) or zoom=1.59,center=(545,211).
- SEAT takes omar, ben or both. FAMILY takes old, black or new. Use scribble from 0 to .55 for the furious passes and .55 to 1 for the eyes. EYEBROWS times left and right on c07_n11 and the turn on c07_n12. CHAIR uses the camera in copy above. Use CAFE with six throughout and dry, floating, wet or good.
- cat_life takes sit, wave, sell, vote, queue, direct, interview, walk, sleep or door. Set x,y at the supporting surface and z for sorting. Sell supplies the counter and door uses the art room knob. The harbour festival already owns its seller. Use bike_chase then FIX. Pass p=1 for the brake recall. Use beach_roll with kneel=True and p near .5 for the short kneeling insert. Use the default broom pass then bridge_rise on the beach and the bridge view in the harbour. Use ladder for the climb and first contact, cut to EYEBROWS for the two strokes. Use rescue on the pier. Give these helpers separate beats so each can own its props.
- Review assets/kit_0.jpg through kit_7.jpg in example order. kit_pages.jpg shows all PAGE subjects. These are staging examples using synthetic shot clocks. Only use pictures that fit the storyboard.

## More matches

```python
examples += [
 ('c03_n7',cut('dr_beach:day','knees',(1030,1120,2.25)),lambda f:q.beach_roll(f,.49+.02*f.p,kneel=True)),
 ('c01_n7',cut('dr_pier:storm','promise',(1230,701,1.1)),lambda f:f.on('BEN',at=(925,1210),emo='shock')),
 ('c07_n12',q.reprise('dr_pier:storm','sorry'),q.EYEBROWS),
 ('c08_n4',q.reprise('dr_cinema:night','together'),q.SEAT),
]
```
