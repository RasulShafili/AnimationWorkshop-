# Midnight chapter kit

Use one Frame per action. The scene clock s.u runs in seconds from the cut. The examples below run with `OPENBLAS_NUM_THREADS=1 python3 mn_kit.py examples` in this directory. Copy individual actions and cut entries into the matching chapter.

```python
import mn_kit as q
from mn_kit import Frame, cut, frame
CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
kitchen="mn_kitchen:day"
night="mn_hall:night+stage"
wide=(1200,675,.80)

# 1
def kitchen_lock(s):
    with Frame(s) as f:
        click=q.LOCK(f)
        f.on("BEN",at="ben",over=dict(face_yaw=0,blink=0,mouth=0,look=(0,0)))
CUTS.append(("c01_n2",[cut(kitchen,"kitchen_lock",frame(kitchen,("BEN","ben"),size="close"),"close")]))

# 2
def real_clasp(s):
    with Frame(s) as f:
        f.handshake((1200,1190))
CUTS.append(("c01_n4",[cut(kitchen,"real_clasp",(1200,800,2.7))]))

# 3
def breakfast(s):
    q.dialogue(s,("BEN","ben"),("OMAR","omar"))
CUTS.append(("c01_o1",[cut(kitchen,"breakfast",(1180,711,2.32),dlg=True)]))

# 4
def secret(s):
    with Frame(s) as f:
        q.whisper(f,(1200,1190))
CUTS.append(("c02_n8",[cut(kitchen,"secret",(1200,745,3.3),"close")]))

# 5
def wish(s):
    q.promise_left(s)
CUTS.append(("c03_n8",[cut("mn_hall:dusk+stage","wish",q.PROMISE_CAM,"close")]))

# 6
def cross(s):
    with Frame(s,memory=True,ben_crossed=False) as f:
        f.put(805,lambda c:q.strike(c,s.u/1.2))
CUTS.append(("c05_n7",[cut("mn_hall:dusk+poster","cross","poster")]))

# 7
def december(s):
    with Frame(s) as f:
        f.put(2000,lambda c:q.gallery(c,s.u>.5))
CUTS.append(("c06_n7",[cut("mn_phone:day+list","december",wide)]))

# 8
def zero(s):
    with Frame(s) as f:
        q.UNPAIR(f)
        f.seat("BEN","left",over=dict(face_yaw=0,blink=0,mouth=0,look=(0,0)))
CUTS.append(("c07_n8",[cut("mn_hall:night+face","zero",q.seat_frame(night,("BEN","left"),size="close"),"close")]))

# 9
def stranger(s):
    q.promise_right(s)
CUTS.append(("c07_n9",[cut(night,"stranger",q.PROMISE_CAM,"close")]))

# 10
def call_him(s):
    with Frame(s) as f:
        f.put(2100,lambda c:q.palm(c,1190,673,2.48,call=True,time=f.data["time"]))
CUTS.append(("c08_n8",[cut("mn_bedroom:night","call_him",wide)]))
SAMPLES=[11,25,27,21,23,24,26,1,22,18]
```

## Acting

Use `f.on(who,move,mark,d,emo=name)` or `f.seat(who,seat,emo=name)`. In a close-up keep the head at 40–55% of picture height. Supply a tighter camera than the default medium. Use `f.said("word")` for shot seconds, `f.voice(who)` for speech and `f.put(depth,draw)` for props. Draw hand props in `after(c,r)` at `r["hands"]["l"]` or `"r"`. Keep the hand over the grip with `q.M._hand(c,who,r,side)`.

| emo | performance |
|---|---|
| laughing | eyes shut, tipped head, wide laugh with teeth, tongue and tears |
| stranger | lowered lids and a small polite smile, eyes stay neutral |
| heartbroken | open mouth, trembling lower lip and wet eyes |
| waiting | lifted gaze and hopeful smile |
| ashamed | downcast eyes |
| forced | smile fails between .35 and .94 seconds |
| relief | wide open smile with lifted cheeks and tears |
| milk | puffed cheeks, wide eyes and two streams with droplets |

Use the named emotions above through Frame (for example, `f.on("BEN",emo="laughing")`) to include the custom face drawing. For the final laugh use the same `laughing` key.

The standard K emotions also work. `over` may be a dictionary or function of pose. For a timed collapse use `emo="forced",feeling_start=delay`. Use `f.arm_around("BEN","OMAR",at,d)`, `f.handshake(at,d)` or `q.whisper(f,at,d)` with a midpoint. The handshake grips from .4 to 1.7 seconds. Keep Ben on the left with d=1 in the film. Set d=-1 for a mirror check.

Cast IDs are BEN, OMAR, ROSIE, MOM, OMUM, WEST, MIDDLE, LEE, CASHIER and BOY1 through BOY4. Use `q.dog(c,x,floor,k,d)`. The same 80 people are drawn by the hall audience variant. Kitchen l/r, stairs step/next and hall left/right are real seats. See PLACES.md. Use one Frame per shot, including inserts. It queues P.live once. Do not add a second selfie Ben.

## Continuity and time

`cast.TABLE` follows lines.py order. `cast.state(lid,stage,day)` returns look IDs, time, weather, cuff, coin, mic and poster flags. `cast.clothes(who,lid,stage)` returns M.draw arguments. Frame supplies all three. For a deliberate memory use `memory=True` and `look_name` on the actor. For day shots pass day=1..31 or use the c06 porch key. Towel shots stay cropped at the knot. Use `q.mn_state(shot,watch="08:12",clothes={"BEN":"towel"},coin=True,jam=True,poster=False,weather="snow")` to compare intended values. The check compares supplied metadata, not pixels.

Use `q.clock(lid,stage,s.t)` for wrist, panel and remaining count. Frame exposes `f.data["time"]`, `f.panel`, `f.count`. Absolute seconds come from the master. Use `q.countdown(t)` for the crowd and `q.count_cues()` for tick times. Per research/durable/mn_LEAD.md, default timing follows Ten, Nine, Three, Two and One in out/global.json with six equal intervals from Nine to Three. Zero lands .6 seconds after One. Start the n8 eye shot at that cue. No voice edit is needed in this mode.

For the alternate ten-real-second cut use `real=True` on Frame, clock, countdown and count_cues throughout the sequence. `start,mono=q.countdown_audio(44100)` supplies a ten-second float voice replacement. Mute the original n6, o2 and n7 clips before placing it. Allow a held audience reaction before start. This is an optional mix helper. No timeline or audio files are changed.

LOCK is registered before Ben. Cut in with a centred close camera. Its return is the shot-relative click time, .79 seconds after start. Add just one dry click in the chapter sound plan. UNPAIR is restricted to c07_n8. For shot 12 call `q.UNPAIR(f,preview=True)` for intact reflections only. No sound sting. Use `q.PROMISE_CAM` with promise_left for 80 and promise_right for 15 and 177. The camera stays centred. `q.thumbnail_left(c,x,y,h)` and `q.thumbnail_right(c,x,y,h)` draw literal halves of the original PNG for reference. The live compositions use the film wardrobe and rigs.

For ROLL put `roll=True` on the incoming cut only after 56, 84 and 110. The previous picture rolls away over .35 seconds. No transition after the poster strike.

## Props and sets

All Cairo props begin with c,x,y,k unless noted. k is a scale multiplier. Draw a matched prop once. Put the artwork at the correct depth for support and hands.

- `card` centres one card. `cards` takes state fan, missing, falling or floor. u runs 0 to 1, drop uses local units. `sock(reveal=...)` exposes seven clubs. `magic_box(opened=...,dots=31)` rests on its base. `ear` uses the same upper V throughout.
- `phone(owner="ROSIE")` has a pink star case. Ben’s default has the family photo. For the display set back=False and supply screen(c) in a centred 74 by 154 clip. `photo(family=False)`, `fridge`, `cube`, `snacks`, `milk(level=.8)`, `cake`, `umbrella(opened=False)`, `chess(u=0)`, `dog`, `pen` and `palm(call=False,progress=1,time=...)` use the same scale convention. For the stairs hide the writing until the later reveal.
- On mn_list use `f.put(2000,lambda c:q.lists(c,selected=True,deleted=u))`. u runs 0 to 1. Use `entry` for a single handwritten instruction sheet. On mn_phone:day+list draw `gallery(c)`. `day_card(c,day,x,y,k,closed=False)` paints a 480 by 270 tile from kit_days.jpg. Day 20 has both door positions.
- `snowball(c,u,path=None,k=1)` draws one ball and returns its centre. Use `bank_path()` to copy the eight contacts and set point zero to the actual release hand. Impact i is at i/7. The last four points assume the BOYS idle at one through four.
- Use `mn_hall:dusk+stage+withpull` with Frame(pull=u) to slide one chair into the left seat. Append +nobox when the box has left the table. The normal hall key includes the box. `chair(c,x,floor)` draws a separate chair. `mic_switch(c,on=False)` defaults to the stage switch. `strike(c,u)` animates the poster in world coordinates. Frame takes mic_on, ben_crossed, rain and reaction.
- `assets/kit_photos.jpg` and `assets/kit_days.jpg` are runtime atlases. Rebuild with `python3 mn_kit.py photos gallery`. Run `python3 sets.py` to check all storyboard keys. Run `python3 mn_kit.py faces frames pairs props signatures extras examples` for review sheets, then `python3 mn_kit.py motion` for 900 frames of in-memory QA. Set OPENBLAS_NUM_THREADS=1 and use the workspace memory limit.

## Hand and eye continuity

Use rig `r` for Ben’s anatomical left wrist and `l` for the right writing hand on either facing. The palm already faces Ben with the thumb on the left. Rotate the insert as a unit. Keep x scale positive so the ink and watch read normally. The pen anchor is its tip.

Check `assets/kit_palms.jpg`, `kit_wrists.jpg`, `kit_expressions.jpg`, `kit_polite.jpg` and `kit_unpair.jpg` for the revised drawings. UNPAIR keeps Ben’s spiky silhouette in place as Omar’s glasses slide out of the iris.

## Close hands (mnfix2, assets/kit_inserts.jpg)
All take (c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1). Angle is radians clockwise. Use facing=-1 to reflect the drawing. Skin accepts "BEN", "OMAR" or a hex fill. Sleeve accepts a hex colour.
- point, swipe, photo_thumb and mitten start at the tip and extend down. Index width 24*k, thumb 36*k, mitten 90*k. Paint after the phone, photo or bell.
- writing_hand and marker_hand start at the nib. Wrist is at (+142,-29)*k. Replace the pen AND old hand. Marker and mitten default to Omar. Existing pen is a standalone prop.
- watch_hand starts at the dial, with time="00:00". Fingers extend 220*k up, sleeve down. Use angle=1.57 for a hand extending right. Watch width 99*k.
- For an offer use after=q._offer and the original r reach in Frame. The kit transfers this to anatomical right. Frame.handshake handles either blocking direction.

### Pillow inserts for shots_c08
Paint after the blanket. The defaults use the existing pillow marks. Override elbow=(x,y), blanket=(x,y) for other blocking. The phone screen callback works like phone(). The second arm and the photo grip use the same blue.
```python
q.bed_arm(c,x,790,back=lid!="o1",screen=screen)
q.bed_arm(c,min(1012,xx-7),yy+6,mode="eye",angle=-.3)
q.bed_arm(c,1011-29*v,918,mode="photo",draw_prop=False)
```
The last call assumes photo(c,932,892,.83) is already down. Omit draw_prop=False to include a print. See assets/kit_bed.jpg, a preview from the chapter 8 calls.
