import mn_kit as q
from mn_kit import Frame, ramp as R, bell as H, local, oval, box, text, line
CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
B,O="BEN","OMAR"
W=(1200,675,.81)

def row(lid,fn,*beats):
    shots=[]
    for i,(stage,cam,*cue) in enumerate(beats):
        name=CH+"_"+lid+"_"+str(i+1)
        globals()[name]=lambda s,i=i:fn(s,i,s.u,s.u/s.length)
        shots.append(q.cut(stage,name,cam,"close" if isinstance(cam,tuple) and cam[2]>3 else "medium",False))
    CUTS.append((CH+"_"+lid,shots,[(b[2],i/len(beats),*b[3:]) for i,b in enumerate(beats[1:],1)]))

def reach(s,who,pos,**hands):
    x,y=s.xy(pos)
    return lambda p:q.A.touch(dict(p,face_yaw=0,motion_yaw=0) if len(hands)==2 or pos==(1810,980) else p,who,x,y,s.scale(y),**hands)


CH="c06"
S="mn_stairs:night"
G="mn_phone:day+list"
P="mn_porch:day+"
def stairs(s,i,t,u):
    with Frame(s) as f:
        if f.id.endswith("n1") and i==1:
            def time(c):
                with local(c,1200,675,1,-.14):
                    box(c,-1700,-320,1710,640,"1a61c1",120,18)
                    box(c,-100,-240,1800,480,"fed0a9",90,15)
                    q.watch(c,0,0,27,"23:10")
                    q.point(c,430-116*R(u,.12,.7),185,6.4,angle=-.12)
            f.put(2200,time)
            return
        pair=f.id.endswith(("n3","n7"))
        crying=f.id.endswith("n7")
        def show(c,r):
            x,y=r["hands"]["r"]
            q.phone(c,x,y-29,.5,"ROSIE",False,lambda c:q.day_card(c,20,-37,-22,.155))
            q.grasp(c,"ROSIE",r,"r")
        if pair and not crying:
            lift=R(u,.34,.83)
            f.seat("ROSIE","next",move="sit_down",d=-1,emo="sad",after=show,over=dict(mouth=0,reach={"r":(-.23-.05*lift,-.32-.17*lift),"l":(-.04,-.28)},face_roll=-.08*lift))
        wait=f.id.endswith("n2")
        gaze=R(u,.07,.63)
        f.seat(B,"step",move="sad_sofa",emo="heartbroken" if crying and u>.26 else "sad",
               over=dict(head_x=.018*q.math.sin(t*1.65),
                         look=(.7*gaze if pair or wait else 0,.8-.66*gaze if pair else .8),
                         face_roll=.15*R(u,.08,.72),blink=.98*H(u,.17,.35) if crying else
                         .94*H(u,.55,.71) if wait else 0 if pair else .93*H(u,.24,.92)))
row("n1",stairs,(S,(1100,810,1.92)),(S,W,"it's"),(S,(1090,665,4.3),"in fifty"))
row("n2",stairs,(S,(1220,737,1.11)))
def clips(s,i,t,u):
    if not i:return stairs(s,i,t,u)
    with Frame(s) as f:
        def grid(c):
            q.gallery(c,u>.62)
            if i==1:q.point(c,427,1410-1260*R(u,.49,.94),5.1,sleeve="cd6e91",angle=-.22)
        f.put(2000,grid)
row("n3",clips,(S,(1220,789,2.24)),(G,W,"she's filmed"))

def overlay(c,shot,u,t,camera):
    # Playback metadata stays fixed inside Rosie's full-screen phone video.
    if not (shot.id.startswith("c06_") and shot.stage.startswith(P)):return
    day=shot.stage.split("+")[1].lstrip("inout")
    box(c,93,75,145,102,"342139",23,0,.89)
    text(c,165,126,day,71,"fff7df")

def record(s,i,t,u):
    with Frame(s) as f:
        day=f.day
        def prop(c,r):
            x,y=r["hands"]["l"]
            if day==1:q.cake(c,x,y,1.02)
            if day==31:q.cards(c,x,y,.56)
            if day in (1,31):q.grasp(c,O,r,"l")
        v=H(u,.24,.84)
        k=R(u,.23,.64)
        if day==2 or day==31:
            f.on(B,at=(905,1010),emo="stranger",over=(lambda p:dict(reach(s,B,(905,1010),r=(976+73*k,792-28*k))(p),emo="neutral",blink=.39)) if day==2 else dict(face_yaw=.6*k))
        if day==14:
            def wool(c,r):
                y=668+(34*k if i==2 else 0)
                box(c,1111,y,178,48,"a5283b",19,3)
                for x in (1140,1150,1245,1255):line(c,[(x,y+3),(x,y+45)],"ffb55a",5)
                q.grasp(c,O,r,"l")
            f.on(O,at="visitor",d=-1,emo="sad",after=wool,over=lambda p:dict(reach(s,O,"visitor",l=(1118,697+(34*k if i==2 else 0)))(p),mouth=v,blink=.9*H(u,.2,.6),face_roll=.09))
            def glass(c):
                box(c,850,370,710,670,"c2e5ed",0,0,.14)
                for x in (1020,1060,1440):line(c,[(x,405),(x-190,958)],"ffffff",17,.36)
            f.put(1500,glass)
        else:
            f.on(O,at="visitor",d=-1,emo="waiting" if day!=9 else "forced",feeling_start=t*.67,
                 over=lambda p:dict(reach(s,O,"visitor",l=(1090,811-55*k))(p),face_roll=.14*v,mouth=.48*H(u,.63,.86)),after=prop)
row("n4",record,(P+"out1",(1200,669,3.09)),(P+"in2",(1058,727,2.7),"day two"))
row("n5",record,(P+"out9",(1170,742,1.87)),(P+"in14",(1190,712,2.68),"day fourteen"),(P+"out14",(1200,686,4.19),"so he"))

def closed(s,i,t,u):
    with Frame(s) as f:
        if i<2:
            k=R(u,.27,.85) if i else 0
            f.on(O,at="visitor",d=-1,emo="sad" if i else "waiting",
                 over=reach(s,O,"visitor",l=(1056+84*k,748+126*k)))
            if not i:
                def shut(c):
                    v=R(t,f.said("close")-.31,f.said("door")-.07)
                    if v:
                        with local(c,1518,330,1):
                            c.scale(v,1)
                            box(c,-638,0,640,782,"337263",3,6)
                            for y in (58,439):box(c,-570,y,494,270,"235656",5,7)
                            oval(c,-566,380,32,32,"ffbc51","523537",5)
                f.put(1600,shut)
        else:
            def ring(c):
                k=R(u,.02,.41)-R(u,.65,.99)
                q.mitten(c,1370+104*k,786-138*k,.68,O,"493c48",.66)
            f.put(1700,ring)
row("n6",closed,(P+"in20",(1224,730,2.12)),(P+"out20+withclosed",(1200,678,.94),"he stands",-1.02),(P+"out20+withclosed",(1450,675,7.7),"then",.55))
def knew(s,i,t,u):
    (stairs,record,clips)[i](s,i,t,u)
row("n7",knew,(S,(1055,666,4.36)),(P+"in31",(1031,683,2.89),"and he"),(G,W,"thirty-one"))
def decision(s,i,t,u):
    with Frame(s) as f:
        def draw(c):
            if i<2:
                q.lists(c,selected=i or u>.44,deleted=R(u,.3,.88) if i else 0)
                if not i or u<.35:
                    box(c,1740,136,349,94,"b33451" if i else "68528b",26)
                    text(c,1914,183,"Delete 21" if i else "Select all",49,"fff5dc")
                press=R(u,.02,.29 if i else .42)-R(u,.41 if i else .49,.83)
                q.point(c,1938,1420-1225*press,4.5,angle=-.16)
            else:
                # Hide the ink until midnight. The nib travels along two short lines.
                q.palm(c,1040,677,3.75,progress=0,time="23:10",rot=-.15)
                def nib(u):
                    turn=R(u,.43,.56)
                    v=R(u,0,.43)-turn+R(u,.56,1)
                    x=864+344*v+12*q.math.sin(73*u)
                    return x,614+138*turn-95*H(u,.43,.56)+23*q.math.sin(115*u)-.15*(x-1040)
                for lo,hi in ((0,.43),(.56,1)):              # the ink follows the nib, too scribbled to read yet
                    pts=[nib(lo+(hi-lo)*n/90) for n in range(91) if lo+(hi-lo)*n/90<=u]
                    if len(pts)>1:line(c,pts,'28385b',6)
                x,y=nib(u)
                q.writing_hand(c,x,y,3.64,angle=.09)
        f.put(2200,draw)
row("n8",decision,("mn_list",W),("mn_list",W,"you delete"),(S,W,"then"))
# Cut from the empty tread to the arrival named by "But Rosie sits down next to you".
# Rosie lowers herself onto the next tread and stays there through the phone insert.
WAIVE["CUT_GONE"]={"c06_n3_01"}
# Rosie plants on the upper tread during sit_down (9150–9175). Its 933 floor
# reference falls outside the flat landing zone. Shoes stay on the stair.
WAIVE["FEET_OFF_FLOOR"]={"c06_n3_01"}
