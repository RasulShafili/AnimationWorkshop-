"""Friday, a glimpse of Saturday, back to Monday."""
import math
import hv_kit as q
from hv_kit import Frame, cut, ramp, bell, A, M, K, cast, rope, sandwich

F="hv_field:day"
D="gorge:day+station"
S="gorge:snow+"
H="hv_kitchen:day"
PAN={"c01_grips":(1090,27,1.03),"c01_strand":(220,-45,1.03),
     "c01_ink":(0,0,1.05)}
CUTS=[
 ("c01_n1",[cut(F,"c01_team",(824,817,1.22),"full"),
            cut(F,"c01_grips",(458,785,3.1),"close"),
            cut(F,"c01_reveal",q.FIRST_CAM,"wide"),
            cut(F,"c01_bite",(1880,728,2.55),"close")],
  [("pulling",.32),("on the other",.56),("you're",.78)]),
 ("c01_b1",[cut(F,"c01_ask",(1870,680,3.28),"close",True)]),
 ("c01_n2",[cut(F,"c01_peer",(1710,817,1.65)),
            cut(F,"c01_ink",(1807,833,18.),"close"),
            cut(D,"c01_iron",(1374,805,1.48),"close"),
            cut("hv_zoo","c01_ear","wide","wide")],
           [("but",.24),("seven",.58),("that's",.76)]),
 ("c01_n3",[cut(H,"c01_monday","table",sweep="back"),
            cut(S+"wide","c01_span","wide","wide",sweep="forward"),
            cut(S+"cabin","c01_twelve","wide"),
            cut(S+"above","c01_strand",(1090,710,.96),"wide")],
           [("and",.4),("twelve",.6),("gorge",.78)]),
 ("c01_n4",[cut(S+"station","c01_anchor","wide","wide"),
            cut(S+"ben","c01_split",(872,585,.94),"close")],[("and",.5)]),
 ("c01_n5",[cut(H,"c01_rock",(1660,820,1.23),"full",sweep="back"),
            cut(H,"c01_tap",(1380,1070,3.55),"close")],[("and",.53)])]

def move(camera,shot,u):
    if shot.action=="c01_team":
        k=ramp(u,.08,1.48)
        return dict(camera,cx=camera["cx"]*(1-k)+1200*k,
                    cy=camera["cy"]*(1-k)+675*k,z=camera["z"]*(1-k)+(.8+.011*u)*k)
    return camera

def friday(s):
    action=s.shot.action
    now=s.t-s.shot.line["t0"]
    last=action not in ("c01_team","c01_grips","c01_reveal","c01_bite")
    ask=action=="c01_ask"
    with Frame(s,sink=.60) as f:
        for i,w in enumerate(cast.TEAM):
            x=222+124*i
            y=984+i*8
            h=K.height(w,s.scale(y))
            def strain(p,w=w,x=x,y=y,h=h):
                return A.touch(p,w,x,y,s.scale(y),l=(x+.055*h,783+x*.024),r=(x+.157*h,785+x*.024))
            f.on(w,"pull",(x,y),1,t=now+i*.13,over=strain)
        lift=0 if last else bell(s.u,f.said("eating")-.34,f.said("sandwich")+1.05)
        def bite(p):
            face=dict(emo="neutral",blink=.69+.055*math.sin(now*2),
                      motion_yaw=-.22,face_yaw=-.47,look=(-.7,0))
            chew=.105*(1-math.cos(now*5)) if now>5.7 else 0
            q.own_mouth(face,0,.55*f.voice("BEN") if ask else chew,width=.85)
            return A.touch({**p,**face},"BEN",1940,1100,s.scale(1100),
                           l=(1820,829),r=(1935,836-33*lift))
        f.on("BEN","idle","ben",-1,over=bite)
        def grips(c):
            hands=[(w,lab) for w in cast.TEAM for lab in ("l","r")]+[("BEN","l")]
            pts=sorted(s.rigs[w]["hands"][lab] for w,lab in hands)
            rope(c,[(-20,782),*pts],17)
            for w,lab in hands: q.fist(c,w,s.rigs[w],lab)
            r=s.rigs["BEN"]
            f.mark(c,r)
            x,y=r["hands"]["r"]
            sandwich(c,x-24,y-23,.92,int(last or s.u>f.said("sandwich")+.22),-.11)
            q.grasp(c,"BEN",r,"r",-1)
        f.put(1150,grips)

c01_team=c01_grips=c01_reveal=c01_bite=c01_ask=c01_peer=c01_ink=friday

def c01_iron(s):
    with Frame(s,turn=.13*s.u): pass

def c01_ear(s):
    with Frame(s,mode="idle"): pass

def c01_span(s):
    with Frame(s,t=.46+.018*(s.t-s.shot.line["t0"]-3)): pass
c01_strand=c01_span

def c01_twelve(s):
    with Frame(s,t=.46+.018*(s.t-s.shot.line["t0"]-3),rear_rail=True): pass

def c01_anchor(s):
    with Frame(s,cable="ben",damage=.04): pass

def c01_split(s):
    with Frame(s,cable="ben",damage=.04+.53*ramp(s.u,.2,1.8),
               face=dict(emo="scared",look_y=ramp(s.u,.25,.42))): pass

def c01_monday(s):
    with Frame(s,memory=True,plates=3) as f:
        a=bell(s.u,.33,1.1) if f.id=="c01_n3" else bell(s.t-s.shot.line["t0"],.45,3.73)
        f.seat("BEN","end_l","table",over=dict(lean=-.14*a,emo="smile"))
        f.seat("ROSIE","table_r",emo="happy")
        if f.id=="c01_n5":
            dt=s.u-f.said("one")
            def chair(c):
                for x in (1341,1457):
                    for d in (-1,1):
                        if 0<dt<.22:
                            q.line(c,[(x+d*12,1136),(x+d*(12+31*bell(dt,0,.22)),1114)],"955a35",5)
            f.put(1190,chair)
c01_rock=c01_tap=c01_monday

# Intentional macro of graphite on rope fist. Face outside the crop.
# Opening pullback passes the edge of Ben’s head for frames 23–24.
WAIVE={"HEAD_EDGE":{"c01_ink","c01_team"}}
