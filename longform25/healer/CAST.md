# Healer cast and objects

Import he_people in each worker **before** building the film's height table. It registers the names and installs two process-local la_cast hooks for head marks and garments. Shared source files stay unchanged.

```python
import he_people as P, he_things as T
r = P.draw(c, "BEN", 1030, 1160, t, d=1, scale=1.4, line_id="c05_n4", pull=u)
T.rolling_bed(c, x, floor, s=1, d=1, travel=dx, t=t, sparks=True)
```

Use those draw calls on separate beats. All coordinates are plate pixels. d=+1 looks right. t is local animation time, u is normalized progress. Scale 1 uses 252 px/m. Keep the shot's camera push and background under the art.

## People

P.PEOPLE contains BEN OMAR ROSIE ROSIE3 ROSIE7 AMARA PIKE VOSS IVY TEO NIA COOK WIFE HUSBAND HICCUP.
P.draw(c,who,x,floor,t=0,d=1,scale=1,move='idle',emo=None,line_id='',**pose_fields) returns a la_cast rig.
For custom blocking use p=P.pose(who,t,d,move=...,line_id=...), edit its reach etc., then P.draw(...,pose_data=p). For an existing renderer use K.draw(c,who,x,floor,p,t,scale) then P.finish(c,r,p,t) once. K.draw alone skips held props, casts and the knee plaster. For custom wear set _wear on p. Set arms_front=True for exposed grip poses.

- BEN always has two face plasters. week controls placement. hospital=True gives a gown and slippers via P.pose. Defaults on in c06 and c07 per BIBLE. Override at home if the lead changes continuity. dino starts c08_n6 including c08_r2. P.plaster(c,x,y,width,angle,dino=True) for inserts.
- gloves='lr', 'l', 'r' or ''. Defaults both in c02–05 through c05_n4, right after removal until c05_n8, bare elsewhere. Set explicitly on heals. Left has six, new=True makes both six (automatic from c08_n7 when worn). For c05_n4 animate pull=0..1 from bite to free wrist, then omit pull. T.held(c,r,lab='r',six=True) hangs a spare from a bare hand. T.glove(c,x,y,s,d,six,a) anchors at the cuff and points up at angle zero.
- TEO uses casts='lr', spoons=True in c01. move='drum' alternates hits. Stage the rail at spoon height. Both props off in later chapters. P.cast(c,r,'l') fits an extra's forearm.
- PIKE has a stick by default. Pass stick=False for a seated or grabbing pose. AMARA has a service badge. VOSS gets race=True in c07. OMAR wears the orange pack in c03_n7 through c03_n14 and c07. Override with _wear={'pack':'ee6927'} or _wear={'pack':False}.
- P.runner(i) returns a stable extra name and outfit kwargs for K.draw. T.foil(c,r,d) wraps a standing casualty. For chain contacts use the bank artist's crowd. The foil covers the arms.
- P.small_set(key,**kw) returns an SL.paint image. P.SETS maps rosie_room to bedroom:night, old_bedroom to kids_room and track to stadium_ground. Use P.SETS[key] for SL marks, A.on_floor and seats. The track is the nearest library stadium.

## Recurring inserts

Use one call per frame. Defaults x=1200, y=675, s=3, d=1 give matching compositions on a 2400×1350 plate. Background stays transparent.
- T.TOUCH(c,t,who='TEO',x=...,y=...,s=...,d=...,lift=0) takes TEO, PIKE (wrist grip), IVY, SHIN or another skin name. Lower lift to zero before starting t. T.heal(c,t,x,y,s,a) is the shared gold effect, off outside 0..3 local seconds. Clip it to receiving skin in new shots. Add the chime in audio.
- T.NOTHING(c,u,dino=False) hovers over a knee, with no light. Repeat c01_n5 and c08_n5. Cut to Ben's shrug in the chapter. Use dino=True after Rosie applies it.
- T.HANDS(c,u=1,who='ROSIE',t=0) closes the grip as u approaches 1. Use ROSIE3 at c02_n8, ROSIE at c07_n9 and the end. Leave t=0 for unlit hands. Pass local heal time for the chain.

## Staging objects

T.grip(c,r,fn,lab='r',**kw) puts a prop at the chosen wrist. Use lab='r' if d>0 else 'l'. See prop_review in he_things.py for both facings.
- fn may be T.clipboard, T.puppet (kind='fish'/'bunny'/'frog', talk=0..1), T.megaphone or T.phone. Pass d=d except for the phone, whose text always reads forward. Phone defaults to LIVE and 11 FOLLOWERS. views='9,000,000',live=False switches the display. Use a close insert for legibility.
- Floor or counter anchors (c,x,y,s) for T.kit(opened=True), T.soup_prize(boxed=False), T.parrot(d=1,t=0,talk=0), T.booth(t=0,show=True). T.carry_prize(c,x,floor,t,d,s,move='idle') draws cook plus box together.
- T.laundry_cart, T.wheelchair and T.rolling_bed take (c,x,y,s=1,d=1,travel=0). Move x yourself and pass signed displacement in pixels to travel for wheel rotation. All return the library anchors. Wheelchair takes who='PIKE' or None and t. Bed takes riders=('BEN','OMAR'), t and sparks=True for the race. Use riders=('BEN',) before Omar boards. Returned rigs are keyed by rider name. Stage the brake and jump separately.
- Review at assets/cast_*.jpg. From healer run PYTHONPATH=../pipeline:../ifn python3 he_people.py and the same for he_things.py. Supplemental bite and check sheets were made with inline calls to P.sheet.
For visible faces call T.reflected(c,t,ben_rig,patient_rig) after drawing them with the same local contact seconds as T.TOUCH. See assets/cast_gold.jpg and assets/cast_bounce.jpg.
ROSIE3 and ROSIE7 retain .95 m and 1.20 m heights. Use normal scale. Compare assets/cast_rosie670.jpg at shared scale and cast_rosie510.jpg at matched height.
