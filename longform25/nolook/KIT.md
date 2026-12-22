# No Look chapter kit

Use one action per beat in shots_cNN.py. These ten short blocking tests use actual line IDs. Adapt marks to the final sets and performances. CUTS here demonstrates isolated shots. Keep the final cut list in script order, including all omitted beats and their word cues.

```python
import nl_kit as q
from nl_kit import Frame, cut, frame
CUTS = []
AIR = {"rise", "memory", "train", "rescue", "moon"}
WAIVE, NEW_TIME = {}, set()

# 1. A metre above grass
def rise(s):
    with Frame(s) as f:
        f.fly("lift_off", "center", metres=1)
CUTS.append(("c01_n2",[cut("lawn:night+tent","rise",(1120,710,1.20),"full")]))

# 2. A walking path through moving elbows
def corridor(s):
    with Frame(s) as f:
        f.crowd([(920,952),(1200,952),(1480,952)],"mean")
        f.walk("BEN",(840,1140),(1660,1140))
CUTS.append(("c02_n6",[cut("corridor:day","corridor",(1200,897,1.48),"wide")]))

# 3. Garden memory
def memory(s):
    with Frame(s) as f:
        f.fly("carry",(944,812),(1510,734),ground=1080,
              who="LBEN",passenger="LROSIE")
CUTS.append(("c02_n7",[cut("garden:night","memory",(1200,650,1.64),"full")]))

# 4. Dialogue master
pair = ("ROSIE",(940,1020)), ("BEN",(1220,1015))
garden = "garden:dusk"
def question(s):
    with Frame(s,live={"extra":{"ang":0}}) as f:
        if "swing" in q.SL.marks(s.stage)["seats"]:
            f.seat("ROSIE","swing")
            f.on("BEN",at=pair[1][1],d=-1)
        else:
            f.dialogue(*pair)
CUTS.append(("c02_r1",[cut(garden,"question",frame(garden,*pair),dlg=True)]))

# 5. Reverse on Ben, same axis
def answer(s):
    with Frame(s) as f:
        f.on("BEN","talk",pair[1][1],d=-1,side=-1,over={"emo":"neutral"})
CUTS.append(("c02_b1",[cut(garden,"answer",frame(garden,pair[1],size="close"),"close",True)]))

# 6. Passing roofs
def train(s):
    with Frame(s) as f:
        f.fly("glide",(655,660),(1660,582),ground=1000)
    q.sets.live(s)
CUTS.append(("c03_n2",[cut("roofs:night","train",(1200,620,.98),"wide")]))

# 7. Chest camera
def arrival(s):
    with Frame(s) as f:
        f.walk("MAX",(870,1110),(1450,1110))
CUTS.append(("c03_n9",[cut("corridor:day","arrival",(1200,917,1.84),"full")]))

# 8. Alder, eyes closed
def rescue(s):
    with Frame(s) as f:
        f.fly("carry",(1150,665),(1370,960),passenger="ALDER",ground=1080)
CUTS.append(("c04_n2",[cut("alder:night","rescue",(1200,625,1.32),"full")]))

# 9. Someone is still looking
def dummy(s):
    with Frame(s,live={"crowd":"shut"}) as f:
        f.on("DAD",at=(1200,1090),child=True,shut=True,look=-1)
CUTS.append(("c07_n10",[cut("lawn:night","dummy",(1200,638,2.6),"close")]))

# 10. Hand in hand
def moon(s):
    with Frame(s) as f:
        f.fly("hands",(910,670),(1640,590),ground=1000)
CUTS.append(("c08_n7",[cut("roofs:night","moon",(1200,612,1.16),"wide")]))
```

## Running the checks

From longform25/nolook in Bash, use one process at a time. The example runner reads the first Python block above. It substitutes the example actions in memory, uses two seconds per beat and estimated words, and never writes the film timeline. The sets check lists current stand-ins. Restart Python to pick up new helper modules.

```sh
ulimit -v 1500000
export PYTHONPATH=../pipeline:. OPENBLAS_NUM_THREADS=1 FK_WORKERS=2 PYTHONDONTWRITEBYTECODE=1
python3 nl_kit.py sets
python3 nl_kit.py examples
python3 nl_kit.py qa
```

The example sheet is assets/kit_examples.jpg. The other sheets show cast, held objects, inserts, flights and repeats. QA checks each example independently at stride 1. Run normal filmkit QA and sheets on the actual chapter cuts for transitions, speech and timing.

## Working rules

- Import q and use Frame around **all** people in one action. Bare s.on or K.draw bypasses the scar, timed costume and watcher checks. For a manual pose use q.face(who)(pose) as an update and q.costume(c,rig,f.data,f.t) afterwards.
- Use cut so sets.stage resolves the storyboard name before filmkit asks for a camera. Size controls depth blur. Give frame one or more (name, mark) pairs and full, medium or close. Named marks are in q.SL.marks(q.sets.stage(key))["stand"]. Use the helpers' at functions for elevated marks. Put airborne feet in plate pixels and pass ground as the floor y for scale.
- For a moving set use Frame(s,live={}) or call q.sets.live(s) once after queuing. The former also accepts festival crowd and solo cues, or extra for nl_places. Do not add scenery twice. Library stand-ins use Scene.flush. Keep any external extras within the same queue.
- f.dialogue(left,right) picks the current voice, turns both people inward and keeps the axis. Each argument is (name, mark). Reuse the action and camera on two dialogue lines with dlg=True. f.on(..., side=-1) requests the left bubble through bubble_face. Filmkit can move it to clear a head. f.walk returns the walk with arrival time .t1. f.seat uses a named seat. For moving swing seats use nl_places_home.swing_sit and the same ang as the live layer.
- Named roles are BEN, LBEN, ROSIE, LROSIE, OMAR, MAX, ALDER, DINNER, CARETAKER, HEAD, MOM, DAD, CAMERAMAN. f.on("DAD",child=True,shut=True,baby_shut=False,look=-1) controls Dad and baby separately. Use the front view. Give CAMERAMAN the actual camera with hold or the set camera and set lens_down=True only when aimed down.
- f.crowd(marks,state,delay=.08,d=1) reuses 18 cast.TOWN identities. States are open, closed, mean, thanks. Use delay=0 for closed from the first picture. Festival crowd cues use the nl_fest names look, shut, shutsmile, flap, slow. Frame(s,live={"crowd":"shut"}) checks the live Sea when present. Use live={"extra":{"eyes":"shut"}} for the hall and live={"crowd":"shut"} for tower_air. Turn every phone and crane lens away too.

## Flight and cut grammar

f.fly accepts lift_off, hover, glide, hands, carry and drop. end is optional, travel lasts seconds or the beat length. Carry uses the passenger's upright foot anchor, hands uses Ben's. Rosie wears the mask by default. Other passengers shut their eyes. Hover and glide start already airborne. Never interpolate a drop sideways. Start drop at the airborne feet, ground at the landing depth, metres at the actual fall distance. The impact changes to face_down at q.X.drop_time(metres). Cut earlier for a cake, piano or mid-air catch. List airborne actions in AIR.

Frame checks everyone it knows at exit. q.no_watchers(shot) replays a loaded filmkit Shot at stride 1, or give seconds=.3 for one sample. It warns on open faces turned toward the flight anchor and checks Max's lens independently. Register outside people and optics with f.watch(name,x,d,closed), where d=0 can see either way. f.cat(at,masked=True) and f.lens(at,on=False) draw and register. The test assumes a horizontal line of sight. Examine every frame for painted faces, windows, reflected eyes, manual head turns, obstructions, screens and anything outside Frame. A covered lens must also look covered on screen.

Use one chapter overlay hook for the whole film. Define a real action even for an insert. Supply the action names from your cuts. The close and opening halves meet under a fully closed lid. Eye inserts open in .28 s. Put the dry tink on the opening in the audio edit. Cut to drop immediately.

```python
def peek(s):
    pass
def overlay(c,shot,u,t,camera):
    q.overlay(c,shot,u,t,camera,inserts={"peek":"human","cat_eye":"cat","camera_eye":"lens"},
              close={"stage_mic"},open_={"sunrise"})
```

For the exact stage repeat, import stage_ots, stage_mic and move from nl_kit in one chapter only. Both lines use q.repeats() with the same local seconds, camera and OTS plate. Match durations in the edit where possible. If adding the eyelid to one mic shot, end the identical section before the eyelid begins.

```python
from nl_kit import stage_ots, stage_mic, move
CUTS += [("c01_n5",q.repeats(),[("close their eyes",.66)]),
         ("c07_n3",q.repeats(),[("with a microphone",.66)])]
```

## Props

- f.on("ROSIE",hold=("sleep_mask","r")) for a loose grip. mask=0 covers eyes, mask=1 pushes it up. Use move mask_on or q.X.mask_arm on a rope pose. q.mask(c,x,y,m,needles=True,back=False) centres the loose mask. m is pixels per metre.
- f.umbrella(at,size=2,begin=.4) opens in .29 s with Omar's hand fixed to the grip. For custom poses use q.umbrella(c,x,y,m,size,t). Size 1–4 spans 1, 2, 3.2 and 5.4 metres. Time FWUMP to the opening.
- q.plate(c,x,y,m,state) centres an overhead insert, full / gone / soaked / ben. Use the street painter's own biscuit_plate for perspective sill shots. q.rope(c,x,y,m,threads=3,h=2) hangs from the top. Pass 3, 2, 1, 0 at the breaks. q.poster(c,x,y,m) centres the festival poster. q.puddings(c,x,y,m) sits on a table line. f.on("DINNER","flap",after=q.spoons) uses both hands.
- q.screen("prove" or "watch" or "black" or "video",s.u) returns a callback for q.OB.tv or q.OB.phone. Use hold=("phone","r",dict(screen=q.screen("video",s.u))) on a matching hand pose. video=fn(c,w,h,t) replaces the default night clip.

## Continuity

| Chapter | Cast and eyes | Mask, wind and world |
|---|---|---|
| c01 | Ben 17, scar and blue sneakers. Hide him from the crowd during lift. | Night festival. Reuse the stage pair in c07. |
| c02 | LBEN 7 and LROSIE 4 in memory. Ben always has his scar. Omar shuts both eyes. | Drawn eyes on the yellow mask. Rosie is 14 in the present. |
| c03 | Max 17 in white, polite, chest LED on. | Clock wrong until n3. Chocolate gone n6. Small umbrella then beach at n8. |
| c04 | Alder 81, closed eyes in rescue, striped pyjamas, nightcap and red slippers. Plaster starts n6. | One viewer ends the rescue. Mask in box. |
| c05 | Max still recording. Check the last peeking eye separately. | Needles in mask band. Hall test with 400 eyes shut until the peek. |
| c06 | Omar stays beside Ben, quiet. | Huge umbrella n5. Mask on pillow then gone n9. Clock stops and biscuits soak n7. |
| c07 | Same stage. Camera switches off m2 at Frame switch=.45 seconds by default. Alder uses a crutch. Baby and Rosie are separate last watchers. | Size 4 umbrella. Clock 9:08. Mask from pocket n14, down n15. Coral balloon stays torn. |
| c08 | Max off. Plaster and standing crutch retained unless the shot shows recovery. Cats masked until last window. | Mask pushed up n1, BEN plate n4, nine o'clock n5, mask down n6. Cut away from flight before the cat looks. |
