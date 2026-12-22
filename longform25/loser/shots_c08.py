"""A normal hug, an honest loss, and a very small heartbeat."""
from math import sin,cos,pi
import lo_kit as K
import lo_fx as F
import lo_kit_c2 as sports
from lo_sets_home import cupcake
from lo_kit import act,idle,walking,H,PPM,seg,ease,lerp,box,oval,line
from lo_kit_cx import beat,cue,reach,watch

Y="party_yard+mirror"
def b(name,x,y,z,stage="kitchen",d=False):
    return beat(stage,"cx_"+name,x,y,z,d)

try:
    import shots_c02 as picnic
except ModuleNotFoundError as err:
    if err.name!="shots_c02": raise
    picnic=None
import shots_c01 as opening
mirror=next(b[1] for _,beats,*_ in opening.CUTS for b in beats if b[3]=="c01_yard")
rematch=(1351,869,4.4)
if picnic:
    rematch=next(bs[0][1] for lid,bs,*_ in picnic.CUTS if lid=="c02_l1")
    mirror=next(bs[0][1] for lid,bs,*_ in picnic.CUTS if lid=="c02_n1")

CUTS=[
 ("c08_n1",[b("mend",913,886,2.12),b("gold",932,891,12),b("proud",902,820,3.18)],[("back together",.33),("mom says",.7)]),
 ("c08_n2",[b("run",850,927,1.86),b("hug",758,886,2.08),b("hold",765,811,4.22)],[("she complains",.36),("she doesn't",.72)]),
 ("c08_n3",[b("field",1200,783,1.03,"stadium"),b("water",1220,920,2.08,"stadium+bench"),
            b("goal",1200,794,1.03,"stadium")],[("you carry",.34),("omar scores",.61)]),
 ("c08_n4",[b("park",1100,936,1.92,"park"),b("bingo",1075,985,4.5,"park"),b("wink",1040,935,5.2,"park")],[("every tuesday",.3),("she winks",.72)]),
 ("c08_l1",[b("rematch",*rematch,Y,True)],None),
 ("c08_n5",[b("mirror",*mirror,Y),b("pin",1330,913,4.12,Y),b("cake",1300,899,4.65,Y),b("clap",1320,865,1.33,Y)],[("you lose",.22),("face first",.48),("this time",.72)]),
 ("c08_n6",[b("quiet",1315,894,5.1,Y),b("thump",1235,878,2.58,Y),b("ten",1200,675,.8,Y)],[("something",.3),("rosie checks",.66)]),
 ("c08_n7",[b("look",1132,853,4.32,Y),b("grin",1134,848,4.21,Y)],[("to become",.47)])]
INSERTS={"cx_ten"}
AIR={"cx_run","cx_hug","cx_hold"}

def mend(k):
    q=ease(seg(k.lu,1.4,3.2))
    lift=ease(seg(k.lu,4.66,5.8))
    h=H("BEN")
    palm=(931,920-28*lift)
    tip=(928-26*lift,903-24*lift)
    act(k,"MOM",805,1120,idle(k,1,"smile",look=(.4,.7),reach={"r":reach(805,1120,H("MOM"),(tip[0]-21,tip[1]-22))}))
    r=act(k,"BEN",1024,1120,idle(k,-1,"smile",look=(-.4,.65),palms="l",reach={"l":reach(1024,1120,h,palm)}))
    x,y=r["hands"]["l"]
    F.glass_bird(k.c,x,y-6,PPM,"glued" if q>.62 else "cracked",t=k.t)
    c=k.c
    c.save();c.translate(*tip);c.rotate(-.76)
    K.poly(c,[(-4,-12),(4,-12),(0,0)],"eeac49",1)
    box(c,-9,-38,18,27,"fff8ed",4,1)
    box(c,-9,-31,18,9,"eda33b",1,0)
    c.restore()
    F.sparkle(k.c,x-4,y-28,7,max(0,1-abs(k.lu-3.94)*2))

def embrace(k):
    h=H("BEN")
    rh=H("ROSIE")
    t=k.lu
    lift=ease(seg(t,1.05,1.82))
    x=710
    y=1120-53*lift+3*sin(t*4)*lift
    dx=max(0,1.02-t)*rh*.58*sin(.65)*1.03/.4
    rx=x+94+dx
    close=ease(seg(t,.55,1.04))
    palm=lerp((790,932),(rx+22,y-.47*rh),close)
    p=idle(k,1,"happy",look=(.52,-.27),lean=.035-.11*lift,reach={"l":reach(x,1120,h,palm),"r":(.245,-.51)})
    v=walking(k,-1,1.03,"smile",True) if dx else idle(k,-1,"happy",lean=-.04)
    v.update(reach={"r":reach(rx,y,rh,lerp((rx-75,y-184),(x-10,909),close)),"l":(-.2,-.56)},
             watch="x1",no_shadow=True,mouth=.32+.29*sin(t*19) if 2.32<t<4 else 0)
    oval(k.c,rx,1120,67,9,"513044",0,.16)
    act(k,"BEN",x,1120,p)
    act(k,"ROSIE",rx,y,v)

def match(k):
    if k.a=="cx_water":
        x=K.walk_from(k,H("BEN"),1050,1,.93)
        p=walking(k,1,.93,"smile",motion_yaw=.08,face_yaw=.53)
        level=-.425+p.get("root_y",0)
        p.update(reach={"l":(-.095,level),"r":(.175,level)},
                 elbows={"l":(-.18,level-.07),"r":(.2,level-.07)})
        r=act(k,"BEN",x,1120,p)
        l,y=r["hands"]["l"]
        sports.water_crate(k.c,(l+r["hands"]["r"][0])/2,y-6)
        return
    a=cue(k,"scores",4.12) if k.a=="cx_goal" else -1
    s=K.sc_at("stadium",1150)
    h=H("OMAR")*s
    x=1110
    hit=seg(a,-.16,0)
    p=sports.kick_pose(1,hit)
    p.update(motion_yaw=.48, elbows={"l":(-.21,-.515),"r":(.13,-.49)},
             reach={"l":(-.30,-.42),"r":(.27,-.54)})
    if a>.57:
        p=idle(k,-1,"happy",reach={"l":(-.364,-.665),"r":(.19,-.9)},look=(-.85,0))
    omar=act(k,"OMAR",x,1150,p,s)
    if a>.57:
        fx,fy=omar["hands"]["l"]
        line(k.c,[(fx,fy),(fx-20,fy-5)],"30251f",9)
    keeper=idle(k,1,"shock",motion_yaw=.13,lean=.32*ease(seg(a,0,.42)),reach={"l":(-.24,-.66),"r":(.26,-.84)})
    sports.player(k,"keeper",1,1270,886,keeper,K.sc_at("stadium",886))
    for i,bx in enumerate([470,666,1730,1920]):
        sports.player(k,("green","maroon")[i%2],i+2,bx,1050,K.A.cheer(k.t+i,1) if a>.6 and i%2==0 else idle(k,1 if i<2 else -1,"sad" if a>.6 else "neutral"),K.sc_at("stadium",1050))
    q=seg(a,0,.56)
    bx=lerp(x+.18*h,790,q)
    by=lerp(1123,858,q)-204*sin(pi*q)
    sports.ball(k.c,bx,by,27-9*q,k.t*16 if a>0 else 0,lerp(1150,877,q))

def park(k):
    away=ease(seg(k.lu,3.5,4.27))
    x=1040
    p=dict(emo="smile",motion_yaw=.03,face_yaw=.06,look=(.37,.56-away*.63),cane=False,
           reach={"l":(.099,-.51),"r":(.317+.062*away,-.53-.095*away)},noblink=True)
    act(k,"BEN",1440,1150,idle(k,-1,"smile",look=(-.4,.5)))
    r=act(k,"PIM",x,1150,p)
    cx,cy=r["hands"]["l"]
    F.bingo_card(k.c,cx+28,cy-7,PPM,marked=[(i,1) for i in range(4)],w_m=.26)
    dx,dy=r["hands"]["r"]
    F.dabber(k.c,dx,dy+15,PPM,-.4)
    if 5.02<k.lu<5.98:
        hx,hy,rad=r["head"]
        _,eyes=K.I.eye_geom(p)
        _,ex,ey,rx,ry,_=eyes[0]
        u,v=hx+rad*ex,hy+rad*ey
        oval(k.c,u,v,rad*rx*1.08,rad*ry*1.12,"201c26",0)
        line(k.c,[(u-10,v+1),(u,v-3),(u+10,v+1)],"fff9ff",2.6)

def family(k,clap):
    for i,(name,x) in enumerate([("MOM",831),("ROSIE",997),("OMAR",1630),("DAD",1824)]):
        if k.a=="cx_mirror" and mirror[2]>=1.7 and name in ("MOM","DAD"):
            continue
        if (k.a=="cx_rematch" and name in ("MOM","DAD")) or (k.a in ("cx_look","cx_grin","cx_thump","cx_pin") and name!="ROSIE"):  # loD: off frame right in the c02_l1 framing (EDGE_CUT)
            continue
        d=1 if i<2 else -1
        spread=.019+.085*abs(sin(k.t*10+i*.62)) if clap else .147
        p=dict(motion_yaw=.74*d if clap else .17*d,face_yaw=.49*d,emo="happy" if clap else "smile",look=(.7*d,.28),
               reach={s:((.156 if clap else .054)*d+sign*spread,-.565) for s,sign in zip("lr",(-1,1))})
        if name=="OMAR" and k.a=="cx_rematch":
            p.update(reach={"l":(-.23,-.74),"r":(.12,-.45)},elbows={"l":(-.23,-.55),"r":(.22,-.49)})
        if name=="ROSIE":
            p["watch"]="x10" if k.shot.id.startswith("c08_n7") else "x1"
            if k.a=="cx_thump": p.update(look=(.3,.89),reach={"l":(.024,-.57),"r":(.18,-.445)})
        act(k,name,x,1090,p,.94)

def yard(k):
    a=k.a[3:]
    if a=="ten":
        watch(k,"x1","x10","times",6.52,"park")
        return
    after=k.shot.id.startswith(("c08_n6","c08_n7"))
    t=9 if after else -1 if a=="rematch" else k.lu
    family(k,a=="clap")
    h=H("BEN")
    x=1350
    y=1120
    top=y-.452*h
    m=K.mv("arm_wrestle_lose",max(0,(t-1.14)*1.05),x,y,h)
    ben,lily=m["cast"]
    bp=ben["pose"]
    lp=lily["pose"]
    dip=ease(seg(t,4.32,5.15))*(1-ease(seg(t,5.68,6.54)))
    if a not in ("mirror","pin"):
        for e,d in ((ben,1),(lily,-1)):
            pp=e["pose"]
            pp.pop("elbows",None)
            pp.update(reach={s:(d*.14+sign*.063,(top-e["y"])/H(e["who"])-.037) for s,sign in zip("lr",(-1,1))})
        bp.update(lean=.39*dip,root_x=-.069*dip,upright=True,emo="shock" if dip>.15 else "smile",blink=dip)
        lp.update(emo="happy",mouth=.3 if t>4 else 0)
    if a=="cake":
        bp.update(face_yaw=.17,look=(.42,.62))
    if after:
        bp.update(face_yaw=-.55 if a in ("look","grin") else .07,emo="shock" if a in ("thump","look") else "smile",look=(-.62,-.14))
    K.play_move(k,m)
    r=k.rigs["BEN"]
    hx,hy,rad=r["head"]
    if a not in ("rematch","mirror","pin"):
        press=ease(seg(t,4.94,5.22))
        cupcake(k.c,1322,top,17-5*press)
    if t>=5.04:
        lift=ease(seg(t,5.68,6.54)) if a=="cake" else 1.
        smear=lerp((1322,top-25),(hx+bp.get("face_yaw",.2)*.36*rad,hy+.69*rad),lift)
        for i in range(5):
            oval(k.c,smear[0]+(i-2)*.12*rad,smear[1]+.045*rad*sin(i*4),.135*rad,.076*rad,"ffb4c7",.5)
    age=cue(k,"thump",3.4) if a=="thump" else -1
    if a=="thump":
        cx,cy=K.chest(r)
        k.post.append(lambda:F.thump(k.c,cx,cy,h,age,.46))
    if a in ("rematch","mirror","pin"): return
    for i in range(2):
        cx=1371+22*i
        dx,dy,rot=F.thump_rattle(age,(cx,top),K.chest(r),i,4,8)
        k.c.save();k.c.translate(cx+dx,top+dy);k.c.rotate(rot)
        box(k.c,-9,-24,18,24,"fff9ec",2,1)
        box(k.c,-9,-17,18,5,"ef8e72",0,0)
        k.c.restore()

ACT={}
for fn,names in [(mend,"mend gold proud"),(embrace,"run hug hold"),(match,"field water goal"),(park,"park bingo wink"),(yard,"rematch mirror pin cake clap quiet thump ten look grin")]:
    ACT.update({"cx_"+n:fn for n in names.split()})


def move(cam,shot,u):
    if shot.action in ACT and shot.action not in INSERTS:
        cam=dict(cam)
        cam["cx"]-=48*shot.drift*u/cam["z"]
    return cam
