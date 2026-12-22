"""The eyes in the crowd. The stage pair is replayed in chapter seven."""
import math
import nl_kit as q
from nl_kit import Frame, cut, stage_ots, stage_mic
from nl_fest_tower import rosie

TENT = "lawn:night+tent"
CUTS = [
    ("c01_n1", [cut("tower_air:night","promise",(1500,953,2.35),"wide"),
                cut("tower_air:night","torn_silk",(1200,675,.84),"wide"),
                cut("festival:night","witnesses",(1200,675,.84),"wide"),
                cut("lawn:night","trapped",(1200,735,2.8),"close")],
     [("broken",.31),("thirty thousand",.46),("and that's",.77)]),
]
PAN = {"sunrise":(-235,40,1.30,"ease"),"taunts":(0,10,1.16)}
AIR = {"promise","c01_unseen","fridge"}
WAIVE, NEW_TIME = {}, set()

def promise(s):
    v = min(1,max(0,(s.u/s.length-.12)*1.3))
    h = 34+.36*v*v*(3-2*v)
    with Frame(s,live=dict(h=h)) as f:
        def hang(c):
            r = rosie(c,s.u,h,over=dict(emo="scared",look=(-.4,.85)))
            q.costume(c,r,f.data,s.u)
            s.rigs["ROSIE"] = r
        s.put(1300,hang)

def torn_silk(s):
    with Frame(s,live=dict(h=41.6,blow=1.)):
        pass

def witnesses(s):
    with Frame(s,live={"crowd":"look"}):
        pass

def trapped(s):
    with Frame(s,live={"crowd":"look"}) as f:
        f.on("BEN","look_around","hero",over=dict(emo="scared"))

CUTS += [
    ("c01_n2",[cut(TENT,"c01_unseen",(1360,550,1.00),"full")]),
    ("c01_n3",[cut(TENT,"canvas",(1886,735,5.2),"close"),
               cut(TENT,"fridge",(1630,520,1.03),"full")],[("and you drop",.4)]),
]

def c01_unseen(s):
    with Frame(s,live={}) as f:
        drift = min(1,max(0,(s.u-1.55)/(s.length-1.8)))
        f.fly("lift_off",(1075+593*drift*drift*(3-2*drift),1015),metres=1.72)

def canvas(s):
    # The eye is out on "eyes" (.7 s), then the canvas gives way to the second one.
    a=min(1,s.u/.62); b=min(1,max(0,(s.u-.95)/.5))
    a,b=(v*v*(3-2*v) for v in (a,b))
    with Frame(s,live=dict(peek=.001+.999*a)):
        def flap(c):
            edge=1926-76*a-34*b
            def x(k,y):                       # stripes in soft folds, tighter towards the edge
                return edge+24*(y-700)/600-k*(46+k*2.2)+5*math.sin(y*.012+k*1.7+s.u*2)
            ys=range(380,1041,30)
            for k in range(9,-1,-1):
                pts=[(x(k,y),y) for y in ys]+[(x(k+1,y),y) for y in reversed(ys)]
                q.K._poly(c,pts,"8d4a68" if k%2 else "a5a4e0")
                q.K._poly(c,[(x(k+.72,y),y) for y in ys]+[(x(k+1,y),y) for y in reversed(ys)],"723a58" if k%2 else "8b89cc")
            q.line(c,[(x(0,y),y) for y in ys],"4b2f4a",9)
            q.line(c,[(x(0,y)-5,y) for y in ys],"d9d4f6",4)
            # Her fingers hold the canvas open.
            for i in range(3):
                q.oval(c,x(0,742+i*9)-4,742+i*9,8.5,4.6,"d79a6c","6b3f35",1.6)
        s.put(1330,flap)

def fridge(s):
    m = s.scale(1015)*q.K.PPM
    impact = q.X.drop_time(.85)      # feet are in the tiers, not on the topper
    with Frame(s,live=dict(peek=1,cake=max(0,s.u-impact) if s.u>=impact else None)) as f:
        f.fly("drop",(1668,1015-1.72*m),ground=1015,metres=1.21)

CUTS += [
    ("c01_n4",[cut("corridor:day","taunts",(1200,920,1.19),"wide"),
               cut("cafeteria:day","c01_pudding",(800,812,1.95),"close")],[("the whole town",.53)]),
    ("c01_n5",q.repeats(),[("close their eyes",.66)]),
    ("c01_n6",[cut("school_roof:dawn","sunrise",(1030,690,1.60),"wide")]),
]

def taunts(s):
    with Frame(s,live={}) as f:
        for i,(x,y) in enumerate([(762,1170),(900,1060),(1010,974),(1395,967),(1550,1066),(1710,1185)]):
            f.on(q.cast.TOWN[[1,4,7,10,13,16][i]],"flap",(x,y),1 if i<3 else -1,t=s.u+i*.19)
        f.on("BEN","talk",(1200,1080),over=dict(emo="focused" if s.u<1.6 else "sad"))

def c01_pudding(s):
    with Frame(s,live={}) as f:
        # He leans in over the end of the table: "I can fly." They stop, then laugh.
        f.on("BEN","talk",(985,s.xy("aisle")[1]+18),d=-1,over=dict(emo="focused" if s.u<1.15 else "sad",lean=-.06*min(1,s.u*2)))
        s.put(1100,lambda c:q.puddings(c,640,889,207))
        for i in range(3):
            f.seat(q.cast.TOWN[[1,4,7,10,13,16][i]],"t1_far%d"%(i+1),
                   over=dict(emo="laugh" if s.u>.52+.12*i else "surprise", **(dict(reach={"r":(.21,-.60),"l":(-.12,-.29)}) if i==1 else {})),
                   hold=("spoon","r") if i==1 else None)

def sunrise(s):
    with Frame(s,live={}) as f:
        f.seat("BEN","edge_sit","sad_sofa",over=dict(look=(.65 if s.u<2 else -.7,.8),lean=.09*min(1,s.u/3),emo="sad" if s.u<3.25 else "shame"))

def overlay(c,shot,u,t,camera):
    q.overlay(c,shot,u,t,camera,close={"stage_mic"} if shot.line["id"]=="c01_n5" else (),
              open_={"sunrise"})

def move(camera,shot,u):
    if shot.action=="promise":
        v = min(1,max(0,(u/shot.duration-.12)*1.3))
        v = v*v*(3-2*v)
        return dict(camera,cx=1535-335*v,cy=1012-337*v+400*v*(1-v),z=3.0-2.16*v)
    return q.move(camera,shot,u)

# Rosie balances with her free arm behind her. Ben is prone on the
# sloping table after the splat, so the standing elbow test is inverted.
# The girl edges out from behind the canvas; her feet are below the frame.
WAIVE = {"ARM_DIR":{"promise"}, "ELBOW":{"fridge"}, "SLIDE_NO_STEPS":{"canvas"}}
