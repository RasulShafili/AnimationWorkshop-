# Weakest cast
Import we_people as P before building HEIGHT. P.person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose) returns rig at feet x,y. Use scarf=True on BEN from c04. tool=False removes Omar's belt screwdriver. P.hug(c,x,y,t,d,k) includes scarf.
BEN ROSIE OMAR PIP MAYOR LUND CHAMPION DRIVER and P.BAND (DRUM TRUMPET1 TRUMPET2 TUBA TEACHER), P.FIFTY (BIG0..49), P.TOWN (TOWN0..35). All registered.
## we_things as W 
W.door(c,x,y,k=1,fall=0,d=1,home=False) centre bottom, 250 wide 540 high, falls towards d. W.push(c,x,y,t,d,k,fall=0,home=False,scarf=False) includes door, same anchor. W.balloon(c,x,y,k=1,shrink=0,t=0,d=1) bottom centre, height 1080k. W.leaves(c,x,y,k=1,front=False) base centre 760 wide.
W.truck(c,x,y,k=1,d=1) centre bottom tyres. W.hook(c,x,y,k=1) same anchor. W.lamp(c,x,y,k=1,fall=0,d=1) base. W.ladder(c,x,y,k=1) base.

W.truck_hello(c,x,y,t,d,k,reveal=0,tree=True) Ben feet, hook hidden at 0 and visible at 1. W.push(...,draw=False) for we_square actual door use (1478,950,t,1,.93). W.omar(c,x,y,t,d,k,angle=-.74) holds tool.
W.ting(c,x,y,t,d,k,beat=0,seated=False,scarf=False,mic=False) strike at beat 0, release then strike at 1. W.triangle(c,x,y,k,d) cord grip.
W.pull(c,who,x,y,t,d,k,step=0,rope_y=None,draw=True,steel=False,**pose) or W.row(c,names,x,y,t,d,k,step=0,rope_y=None,end=None,spacing=203,steel=False,sync=True,**pose). Cumulative fractional step. Base feet at step 0, travels -52*d*k per beat. Cable height defaults y-230*k. First name nearest valley. W.tug(c,x,y,t,d,k,count=5,team=('BEN',),step=0) midpoint x, floor y. W.falling(c,x,y,u,k=1,d=1,count=50) river centre and waterline.

W.hello(c,x,y,t,d,k,tyre=(X,Y)) actor only for a live tyre. Use k such that H=430*k and tyre bottom near (x+94*d*k,y-438*k).
W.half_cat, bicycle, lund, on_ladder, carry_ladder, lift_chair, drag and wrestle all take (c,x,y,t,d,k). half_cat and lift_chair add lift=0..1. on_ladder includes ladder, rung=4. carry_ladder midpoint moves with caller. drag takes hip x, paving y and end=rope endpoint x. wrestle includes seats/table, yawn=0..1, sweat=0..1. Use W.wrestle(c,1200,1095,t,1,1,yawn,sweat,table=False) on we_table at depth 1095 with live table enabled. Set pile=False for we_roof if using through or seated Pip.
W.pip(c,x,y,t,d,k,mode='stand',u=0) stand/spread/jump/sit. Jump takes actual airborne feet. Sit includes leaves. W.through(c,x,y,t,d,k,u=0) Ben feet, Pip falls into his arms then leaves. W.catch(c,x,y,k,t,d) overhead palm midpoint.
W.band(c,who,x,y,t,d,k,beat=0,seated=False) includes instrument, optional seat, use P.BAND. W.microphone(c,x,y,k,d,stand=False,height=290) grip or base.

W.handoff(c,x,y,t,d,k,u) midpoint on ground, Omar gives Ben the screwdriver at u=.46. W.nose(c,x,y,t,d,k,u) Ben releases short rope segment. W.fray(c,x,y,k,u) rope centre insert. W.cable_grip(c,x,y,k,u,d) both sleeves enter from -d, origin between grips. W.schoolbag(c,x,y,t,d,k). Use dinner=True on on_ladder and solo=True on carry_ladder for Omar alone.
