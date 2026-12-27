# Gull Rock chapter kit

Filmkit assigns line_01 onward. Give every action a unique name across the film. These examples are independent beats. For several shots on one line combine their beats and add the word cues as in filmkit.chapters.

```python
import gr_kit as q
from gr_kit import Frame,cut
def thought(s):
    with Frame(s) as f:
        f.on('BEN',emo='holding')
def siblings(s):
    with Frame(s,table=False) as f:
        f.on('ROSIE',at=(1070,1050),emo='worried')
        f.on('BEN',at=(1320,1050),d=-1,emo='holding')
def oil(s):
    with Frame(s) as f:q.hand(f)
def post(s):
    with Frame(s) as f:q.letter(f)
def steps(s):
    with Frame(s) as f:f.stairs('BEN',reverse=True,seconds=s.length/9)
def shelter(s):
    with Frame(s) as f:
        f.lantern(830,684)
        f.on('ARTHUR',emo='soft smile')
def watch(s):
    with Frame(s) as f:f.on('WARDEN',emo='worried')
CUTS=[
 ('c08_b2',[q.big_face('gr_cell:night','thought','BEN',dlg=True)]),
 ('c06_r3',[q.two_faces('gr_home:sunrise','siblings',('ROSIE',(1070,1050)),('BEN',(1320,1050)))]),
 ('c01_n2',[cut('gr_cell:sunrise','oil',q.INSERT)]),
 ('c09_n1',[cut('gr_cell','post',q.INSERT)]),
 ('c07_n7',[cut('gr_hall+stairs','steps',(650,505,1.42))]),
 ('c13_n1',[cut('gr_rock:day+landing','shelter','medium')]),
 ('c10_n11',[q.big_face('gr_yard:storm+hole','watch','WARDEN')]),
]
def hook(s):
    with Frame(s) as f:q.BARS(f)
def beacon(s):
    with Frame(s) as f:q.LAMP(f)
def silver(s):
    with Frame(s) as f:q.CLICK(f)
def chalk(s):
    with Frame(s) as f:q.BOARD(f)
def roll(s):
    with Frame(s) as f:q.LINE(f)
def missing(s):
    with Frame(s) as f:q.GAP(f)
def absent(s):
    with Frame(s) as f:q.GAP(f)
def pause(s):
    with Frame(s) as f:q.DOOR(f)
def homecoming(s):
    with Frame(s) as f:q.DOOR(f)
def butter(s):
    with Frame(s) as f:q.TOAST(f)
def alone(s):
    with Frame(s) as f:q.CUPS(f)
def together(s):
    with Frame(s) as f:q.CUPS(f)
def crossing(s):
    with Frame(s) as f:q.SWAN(f)
def oars(s):
    with Frame(s) as f:q.boat(f)
CUTS += [
 ('c01_n1',[q.reprise('gr_cell:sunrise+window','hook','BARS')]),
 ('c08_n4',[q.reprise('gr_cell:night+window','beacon','LAMP')]),
 ('c01_w1',[q.reprise('gr_hall','silver','CLICK')]),
 ('c05_n7',[q.reprise('gr_hall','chalk','BOARD')]),
 ('c01_n4',[q.reprise('gr_hall','roll','LINE')]),
 ('c07_n8',[q.reprise('gr_hall','missing','GAP')]),
 ('c12_n12',[q.reprise('gr_yard:sunrise+fog','absent','GAP')]),
 ('c05_n8',[q.reprise('gr_cell:day+reverse','pause','DOOR')]),
 ('c13_n2',[q.reprise('gr_elsie+evening','homecoming','DOOR')]),
 ('c06_n6',[q.reprise('gr_home','butter','TOAST')]),
 ('c04_n9',[q.reprise('gr_elsie+tea','alone','CUPS')]),
 ('c13_n2',[q.reprise('gr_elsie+both','together','CUPS')]),
 ('c12_n7',[q.reprise('gr_sea+fog','crossing','SWAN')]),
 ('c12_f1',[q.reprise('gr_sea+fog','oars','SWAN')]),
]
samples=dict(hook=[0,.52],silver=[.94])
def ledge(s):
    with Frame(s) as f:q.climb(f)
CUTS.append(('c01_n2',[cut('gr_cell:sunrise+outside','ledge',(1100, 630, 0.93))]))
def sill(s):
    with Frame(s) as f:q.climb(f,out=True,jar=False)
CUTS.append(('c02_n6',[cut('gr_cell:night','sill',(1200, 467, 1.25))]))
def stone(s):
    with Frame(s) as f:q.push_wall(f)
CUTS.append(('c10_n4',[cut('gr_yard:storm','stone',(1200, 748, 1.69))]))
def tide(s):
    with Frame(s) as f:q.backs(f,mom=True)
CUTS.append(('c11_n14',[cut('gr_seawall+storm','tide',(1200, 765, 1.65))]))
def chain(s):
    with Frame(s) as f:q.backs(f,many=True)
CUTS.append(('c11_n15',[cut('gr_seawall+long','chain',(1100, 675, 0.81))]))
def stop(s):
    with Frame(s) as f:q.slipper(f)
CUTS.append(('c11_n14',[cut('gr_seawall+storm','stop',(1200, 675, 1.65))]))
samples.update(ledge=[.1,.36,.52,.72],stop=[.76])
def wool(s):
    with Frame(s) as f:q.scarf_turns(f)
CUTS.append(('c04_n12',[cut('gr_cell:night','wool',(1200, 830, 1.44))]))
def iron(s):
    with Frame(s) as f:q.unhinge(f)
CUTS.append(('c09_n11',[cut('gr_corridor:storm','iron',(1215, 687, 1.19))]))
def leap(s):
    with Frame(s) as f:q.finch_run(f)
CUTS.append(('c11_n9',[cut('gr_flood+street','leap',(967, 591, 0.99))]))
def flight(s):
    with Frame(s) as f:q.race(f)
CUTS.append(('c07_n2',[cut('gr_sea+gold','flight',(1200, 638, .88))]))
samples.update(wool=[.52,.96],iron=[.1,.65],leap=[.35,.75],flight=[.15,.26,.52,.79,.95])
```

## Working with chapters

Copy individual actions into shots_c01.py through shots_c13.py. Use globally unique action names. Each CUTS entry is (line_id, beats) or (line_id, beats, cues). For three beats give two cues like [('thumbs', .32), ('climb', .63)]. A cue uses lower-case recorded words and a fallback fraction of the line. The 484 storyboard IDs count beats within a line. Keep the same order. Filmkit supplies the mouth and exact spoken bubble for dlg=True if the speaking rig is registered.

From gullrock run `ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2 PYTHONPATH=../pipeline`. Then `python3 gr_kit.py` executes this example block and renders assets/kit_*.jpg. Pass individual names such as `python3 gr_kit.py hook ledge`. Add `--check` for consecutive preview samples with Motion QA. Run `python3 sets.py` for the plate sheet. Use fk on real chapters for full stride-one motion and cut checks.

## Frame and continuity

- Frame(s, **opts) queues the live pass exactly once at context exit. Edit f.opts to change the scenery before exit. See PLACES_A/B/C for keys and controls. Use :night or :storm and the correct +variant explicitly. The plate is selected before acting starts.
- f.t is shot seconds, f.p is normalized shot time and f.s.t is absolute seconds. Across several cuts pass a common line progress to the action, for example `p = (s.t-s.shot.line['t0'])/(s.shot.line['t1']-s.shot.line['t0'])` clamped to [0,1].
- f.on, f.walk and f.seat use named marks or plate coordinates. f.carry('BORIS','page','left') uses the prop rig. Use f.actor(who,depth,fn) for a callback returning a rig. Use f.put(depth,fn) for other paint. Depth runs toward the viewer. The camera uses 2400 by 1350 plate pixels. Never add a second copy of an actor baked into a live crowd.
- cast.state(line,stage) gives light, clock in minutes, board, clicker, rain, beam, lamp_on, scarf and clothing condition. cast.clothes(who,line,stage) gives version, state and scarf. Morning means wet cuffs and shoes. None on the board means empty day field. Use gr_yard:storm+hole for the c01 escape memory, gr_yard:sunrise+fog for the count glimpse, gr_hall for Sunday in c12_n14 and gr_pier+rain for the first drops at c09_n2.
- gr_state(s.shot, clothes={'OMAR':{'version':'rain'}}, rain=True) compares declared values to continuity. Also accepts board, clicker, clock, scarf, light and state. Frame checks supplied options automatically. Use explicit props for within-line exceptions. The checker cannot read custom pixels. f.data holds current defaults.
- World colour follows the line. f.lantern(x,y,r) adds localized amber. f.beam(period=3) works over any set. From c10_n11 the kit already switches on the set beam or the overlay. f.crowd('listen',hide=[0,211]) hides Arthur and Ben for acting. f.stairs accepts custom path, reverse and seconds per step.
- cut(...,transition=True) adds a .4 second iron slide for major jumps. Chapter starts after c01 are automatic. c13 opens. Review the transition in a full render with the preceding shot installed.

## Repeats and action controls

Use q.reprise(key,action,picture) for the returning camera. Supply the matching function inside Frame. Both GAP views share the same physical mark. DOOR shifts the camera by the exact difference between the two door centers. Both pairs push by equal fractions of shot time.

- BARS(f,bend,jar=True) on +window takes bend 0–1. Omit bend to open from the first strained position. Pass jar=False on later nights. LAMP(f,lit) follows the line by default and goes dark on “isn't”. CLICK(f) uses absolute word onsets in out/words.json. count_at(line_id,seconds) returns digits and lever pressure. Keep the insert through the last number.
- LINE(f,hidden_indices), GAP(f,missing_index), BOARD(f,days,wipe=0). GAP defaults to 211 on Sunday and 2 on Thursday. Use BOARD(f,float(p)) to rub out the three, 'blank' for an erased day, wipe=p for all rows. DOOR(f,p) approaches and pauses. Use the place's door_open or open option on the later latch beat.
- CUPS(f,both) uses +tea or +both, seats and moving cups included. TOAST(f,p) includes knife, bread and hand. SWAN(f,(None,'OMAR')) uses the shared hull. boat(f,'row',('FINCH',)) includes his stroke. For scarf hauling at +flood keep the native gr_storm string crew.
- climb(f,p,out=False,jar=True) uses +outside or the ordinary cell. Match-cut around p=.5. push_wall(f,p,fall=None) sets both palms. Hand off to the set's fall=p wide for the long collapse. backs(f,p,mom=True) uses +storm. Use many=True on +long. slipper(f,p) uses the same screen direction.
- scarf_turns(f) accelerates and holds for 1.5 seconds. Pass normalized wrap progress for a multi-shot sequence. unhinge(f,p,index=2) owns the removed panel. finch_run(f,p) uses +street. race(f,p) uses +gold. Pedals release at .105, Ben jumps at .18, pushes from .36 and releases near .55, with flight peaking at .79 and landing at .96.
