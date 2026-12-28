# Drawn cast and recurring pictures

Import from the film directory after filmkit loads. Import dr_people before resolving MAYOR, HOST or BELL. It registers them in memory and sets Rosie’s puffs and Ben’s hair for this film. Calls paint immediately. Queue them in the correct depth layer with s.put. Pass a live Cairo context, world positions in px, m in px per metre and a continuous animation clock t. Drive story changes from the line and spoken cue. Keep the same clock across matching cuts.

```python
import dr_people as P, dr_ink as I, dr_things as T
P.draw(c, "BEN", 670, 940, 300, t, ch=7)
I.cradle(c, 1230, 960, 193, t, P.rosie, lift=.55)
```

## People

P.draw(c, who, x, floor, m, t, move='idle', d=1, ch=1, outside=False, prop=None, lab='r', **kw) returns the rig. Use numeric chapters. Normal people follow M.draw with scale m/K.PPM. Pass over, wear, outfit, seat or the move’s own keywords. For sitting, give seat=(x, cushion_top). Dialogue shots must supply the mouth from the speaker clock. The wrapper does not place speech bubbles.

- BEN gets ink fingers, then sleeve spots to elbows from 3. OMAR gets wet shoes 4 through 7. Choose prop='kit' or 'mop' for brown case or case with mop. ROSIE wears yellow with outside=True. Use P.rosie only as the cradle callback.
- MAYOR has his gold chain. BELL uses prop='broom' on a level floor. HOST smiles in coral. TEACHER has a red scarf. P.crowd(c,x,floor,m,t,n=5,seed=7) paints a mixed umbrella row centred on x. Leave 1.27 m per person.
- Hand props take the specified hand. Keep it free of other holds. If overriding reach, keep that hand at the grip. For a rig already drawn at the correct costume and scale, P.details(c,r,m,t,ch) adds stains, chain or wet highlights once.
- OMAR2 uses I.omar_two(c,x,floor,m,t,move='idle',d=1,bow=0,tape=0). Animate bow from 0 to 1 and back. The 1.93 m copy uses X.omar_two, including banana hands and no blink. Pass tape=1,outfit='apron' in 8. For a peel or tear, paint him at 0,0 inside the callback.

## Ink

I.draw(c,name,x,base,m,t,view=None,d=1,**kw). Most bases are floor or waterline. A moon uses the bottom of its bounding box. Flip with d=-1. Coordinates for local targets are metres, y up. I.WIDTH gives rough widths for framing, not collision bounds. Use I.peel, I.tear and I.inked with XF signatures. Example for a fish returning to paper follows.

```python
def fish(q):
    I.draw(q, 'fish', 0, 0, 340, t)
I.tear(c, fish, elapsed_since_rip, x, floor)
```

| Name | Blocking and controls |
|---|---|
| cat | sit, stretch, walk, wave, interview or door as view. Translate walk about .25 m/s. blink=1 closes eyes. Interview holds TV mic by default, mic=False for a reporter. door accepts target=(.32,.33) and turn in radians. |
| fish, study | Flapping rules fish and three banana hand studies. |
| bike | Translate toward d, speed=1 for gallop. Animate brake 0 to 1 at the wheel, end speed=0. |
| sandwich | Opens and snaps on a loop. Override open_=0 for a timed bite. Put crisp packet between slices from the right. |
| pony | Five hooves on baseline. Leave the breathing nose bubble clear. |
| bridge | step in turns for walking feet, proud 0 to 1. The kink is 12 m right of centre. |
| statue | Hands hidden behind the torso. Pedestal included. |
| whale | sing 0 to 1, mood -1 to 1, dive 0 to 1, view='deep' for belly. Allow 5.6 m above water for puffs. |
| moon | glow_=1 at night, fold 0 to 1. |
| knight | fear=1. I.hide(c,x,floor,m,t,u,d=1) takes the knight behind Ben as u goes 0 to 1. Draw Ben second. |
| dragon | Coil uses twice the supplied m internally. Follow dr_harbour.tower with half the tower scale, identical h,r,turns on both layers. Paint layer='back', tower, layer='front'. Use tight, hold_lamp and brow. |
| small, head, hands | Shared rearing dragon, face and cupped hands. brow=-1 until c07_n12 then +1 on face and body. Use wet=1 for tears. |

I.door_cat(c,t,opening) supplies a stool and tracks the brass knob on dr_town.art_live in stage space. Queue after the door with the same opening fraction. Ease slowly through 0 to .065 for contact, then release as the leaf swings. I.descend(c,x,chin,m,t,lower,**kw) lowers the head six metres over lower=0..1 and returns face grips. When dr_pier already positions the head, use lower=1 and do not overlay a second head. I.cradle takes an actor(c,x,hip,m,t) callback between claw layers. Lift is in metres.

## Returning inserts

Use the 1920 × 1080 picture plane. Keep a subtle camera drift. No second cinema or desk plate behind the inserts is needed.

- T.PAGE(c,t,name='cat') shows the completed drawing. For blank use name=None. Use name='omar2' or the names above. hand=False clears the pen. tip=(x,y) is in 960 × 540 design units. artist(q) replaces the subject with custom art at local base 0,0. For c01_n2 pass peel=elapsed_since_lift and hand=False. For the three opening crops use zoom 1, 1.27, 1.59 around design centres (480,270), (451,258), (545,211).
- T.SEAT(c,t,state='omar') saves left seat 12. Use 'ben' to save the right seat, 'both' for the payoff.
- T.FAMILY(c,t,state='old') takes 'black' or 'new'. For the transition animate black=0..1 with hand=True. The black print remains after the top sheet is eaten.
- T.EYEBROWS(c,t,fix=0,pen=False) returns face grips in output px. Animate fix to 1 only on c07_n12. For the two pen strokes on c07_n11 use pen='left' then pen='right' on the angry face.

Review assets/cast_hook.jpg at 320 px per panel. cast_actions shows stages of door, hide and brake. cast_ink, cast_people, cast_pictures, cast_extras and cast_seat cover the other looks.

## Round 2 ink
The tower uses turns=3, h=31.5 and r=3.2 on both layers. Pass rise=0..1 for the entrance and down=0..1 for descent. The small dragon has black wings and body too. The cat keeps its existing hand targets. Untaped idle Omar Two combs his hair and grins. A custom reach or tape leaves both hands available to the rig. Bow lowers the hand before the full lean.
