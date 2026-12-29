# Wrongkid cast
Import wk_people as P before building heights. P.person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose) returns K rig. outside=True adds Ben's scarf. cape=True from c03_n4 for ROSIE. view='back' shows BEN. BEN OMAR ROSIE MOM DAD GRANDMA YGRANDMA WALTER HOST, P.TOWN, P.HOCKEY.
Import wk_things as T. Base anchors (width in px) for anvil(c,x,y,w=220), lunchbox(c,x,y,w=100,state='shut'), machine(c,x,y,w=240), car(c,x,y,w=1040), train(c,x,y,w=815) from rear end with width per carriage, plough(c,x,y,w=886), steve(c,x,y,w=36). sandwich_arm(c,x,y,w=150,d=1,flour=False) from left edge (+1) or right (-1). 

Actions return rig unless noted. Common prefix (c,x,y,t=0,d=1,k=1), x,y feet centre. Extra pose keywords accepted. Progress 0..1. Caller positions Ben within thirty steps on strong shots.
* pull_anvil(...,u=1,table=None,draw=True) table = absolute underside y. lift_anvil(...,u=1,table=None) anvil x = x+.305*d*H, H=K.height('ROSIE',k). Suppress kitchen live props.
* carry(c,who,x,y,t,d,k,move='idle',item='lunch') items both (lunch and handles), open, mic, camera, sandwich, steve, egg, pencil, knitting, cake, book. held(c,r,item='lunch',hand=None,d=1) as after callback for single items. behind(...,k=.7) Ben runs, caller drives x.
* door(...,move='walk'), snowball(...,u=0), push_train(...,move='walk',draw=True), pull_plough(...,u=1) d points toward shore. Disable set vehicles. bus_stop(c,u=1) at street mark.
* support(...,rise=0,throw=0,draw=True,w=2400) kneeling to standing. With live roof pass draw=False, state=1, contact=T.beam_contact(y,k,rise,throw), live throw starting after throw=.33.
* overhead(...,item='machine',who='ROSIE',drop=0) also plough/train (who='GRANDMA'). try_lift(...,item='car') also machine. slide(...,u=1,rescue=False) returns (Ben,Rosie), u=dive, x=midpoint moving with shot.
* Inserts flat_hand(c,x,y,w=440,u=1,d=1), notebook(c,x,y,w=340,page='eggs',u=1) also list/excuses or title, centred. Bottom anchors cape, bag, egg(...,u=0), sandwich.

## Shot integration by line
* c01_n3/n5 use birthday(c,t,u,lift=False,**pose) at depth 1131 on wk_kitchen. In live set on=None, homework=False, chairs=False. The painter layers the real tabletop over legs and restores sleeves before drawing the load. For lift=True queue Ben separately e.g. (927,1060), behind the table. c08_n7 and c01_n1 share B.anvil_sheet via the kit.
* c02_n4 use flat_hand centred on the squeeze. c02_n5 drive door x with the gait. c03_n2 egg_test(c,x,y,w=180,u=0,d=1) anchors at table height. c03_n3 notebook page titles 'Open a door', 'Stroke a dog', 'Hug Mom'. c05_n6 'eggs' and c08_n5 'list'.
* c03_n4 train x,y is the rear wheel baseline at the left end for d=1. For push_train use y on A.rail_y(x), advance x with the gait and set train_x=None. For pull_plough use truck=False, keep the river foreground above the submerged end. Pass tip in street live instead of calling bus_stop twice.
* c04_n5/n8/n9 live machine=False, lunch=False. The machine lands upright at x+.68*d*H. Call try_lift with torso x shifted .133*d*H from the original mark to keep the machine still. Use T.lunchbox throughout for the matching gold case and teal clasp. c05_n3 live car=False. The car stays centred at x+1.555*d*H.
* c07_n5/n8/n14 support at x=1200, live state=1 when touching. Use beside(c,x,y,t,d,k,rise=1) for Ben under the low beam. Place him at 1200-222*k*d looking toward her. With support draw=False set live throw=T.smooth((throw-.33)*1.5). No second beam. c07_n15 and c03_n6 share T.slide. The rescue case compresses as the pair land. Use f.rigs(*T.slide(...)) in the queued painter. The kit SLIDE calls this painter when loaded.
* c08_n3 reunion(c,x,y,t,d,k,u=0) returns (Grandma,Walter). c08_n4 queue Walter separately beside the overhead train. No piggyback in this script.

## Recheck
From longform25/wrongkid run `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 wk_things.py`. This runs the isolated rig tests and rebuilds assets/cast_*.jpg. Positive and negative suffixes indicate d. The *_detail images check layering with larger figures. Neutral sheets isolate poses and omit the surrounding shots, crowds and witnesses.
