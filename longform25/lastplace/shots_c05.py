"""Omar's nine seconds."""
import math
from filmkit.lib import FX
import lp_kit as q
from lp_kit import Frame, cut, line, oval, rect, poly, label, INK, WHITE, CRIM, GOLD
from filmkit.lib import M, K
from functools import lru_cache
import lp_crowd as CR
import lp_sets_track as TRK

BENCH, DAY, DUSK, EVENING = "track:day+bench", "track:day", "track:dusk", "track:dusk+bench"
CUTS = []
NEW_TIME = set()
WAIVE = {}
AIR = set()


def smooth(t):
    t = min(1.,max(0.,t))
    return t*t*(3-2*t)


@lru_cache(None)
def fans(mood):
    """The school watches on the big day. Same people in every race shot."""
    return CR.Seated(DAY,TRK.stand_spots(),mood,1)


def hand_colour(name):
    import la_cast
    return la_cast.spec(q.wardrobe.IDS.get(name,name))["skin"]


def grin(c,r,yaw=0.,k=1.):
    """A big open smile over the small rig mouth."""
    x,y,z=r["head"]
    x+=z*.36*yaw
    y+=z*.47
    w,h=z*.36*(1-.25*abs(yaw)),z*.34*k
    c.save()
    c.new_path()
    c.move_to(x-w,y-z*.05)
    c.curve_to(x-w*.4,y+z*.03,x+w*.4,y+z*.03,x+w,y-z*.05)
    c.curve_to(x+w*.95,y+h*1.35,x-w*.95,y+h*1.35,x-w,y-z*.05)
    c.close_path()
    c.set_source_rgb(*q.R.I.C("76202f"))
    c.fill_preserve()
    c.save()
    c.clip()
    oval(c,x,y+h*.95,w*.62,h*.42,"ea7286",0)
    poly(c,[(x-w,y-z*.12),(x+w,y-z*.12),(x+w*.9,y+z*.075),(x-w*.9,y+z*.075)],WHITE,0)
    c.restore()
    c.set_source_rgb(*q.R.I.C(INK))
    c.set_line_width(z*.035)
    c.stroke()
    c.restore()


def bag(c,x,y):
    poly(c,[(x-19,y-23),(x+19,y-23),(x+16,y+23),(x-16,y+23)],CRIM)
    for a in (-20,20):
        line(c,[(x-17,y+a),(x+17,y+a)],GOLD,4)
    oval(c,x,y,13,10,"ffcc51",1)
    oval(c,x+3,y-2,6,4,"ffecad",1)


def selection(s):
    t=s.u
    reverse=s.shot.action=="pigeon_test"
    close=s.shot.action=="yes_you"
    with Frame(s) as f:
        walk=min(t,1.57) if not (reverse or close) else 1.57
        x=1000+q.wardrobe.HEIGHT["COACH"]*q.mark(BENCH,(1000,887))["scale"]*(
            M.pose("walk",walk,1,"COACH")["travel"]-M.pose("walk",1.57,1,"COACH")["travel"])
        if not reverse: f.on("COACH","point" if close and t>.6 else "walk" if walk<1.57 else "idle",
             (x,887),bubble=1,over=dict(look=(1,.3),emo="focused",**(
             dict(reach={"r":(.22+.13*smooth((t-.5)*4),-.47-.07*smooth((t-.5)*4))}) if close and t>.5 else {})))
        if close:
            def finger(c):
                k=smooth((t-.62)*7)
                if k:
                    x0,y0=s.rigs["COACH"]["hands"]["r"]
                    for w,col in ((17,INK),(12,hand_colour("COACH"))):
                        line(c,[(x0+5,y0-2),(x0+9+25*k,y0-5)],col,w)
            f.still.append((888,finger))
            return
        turn=1 if reverse else smooth((t-3.55)/.55) if not close else 0
        f.seat("OMAR","sit","omar",-1,over=dict(face_yaw=-.65+1.35*turn,
               look=(-1+2*turn,.25 if turn else -.4),emo="surprised" if turn else "happy"))
        def snack(c):
            r=s.rigs["OMAR"]
            bag(c,*r["hands"]["l"])
            a,b,z=r["head"]
            u,v=a+z*(-.18+.36*turn),b+.50*z        # half a crisp between the lips
            poly(c,[(u-7,v-2),(u+7,v-2),(u+5,v+9),(u,v+13),(u-6,v+8)],"ffd459",1.6)
        f.still.extend([(850,snack),(840,lambda c:q.pigeon(c,1590,771,104,t,-1,step=t*1.4,eye=True))])


pigeon_test=yes_you=selection
CUTS.extend([
    ("c05_n1",[cut(BENCH,"selection",(920,699,1.74)),
               cut(BENCH,"pigeon_test",(1440,690,2.5))],[("behind him",.77)]),
    ("c05_c1",[cut(BENCH,"yes_you",(1045,595,4.76),dlg=True)])])


def obstacle(c):
    """A hurdle that lies flat. Nobody has put it up."""
    for a in (1120,1236):
        line(c,[(a,1052),(a-74,1036)],INK,13)
        line(c,[(a,1052),(a-74,1036)],"7d8794",7)
    poly(c,[(1100,1040),(1256,1040),(1266,1068),(1094,1068)],WHITE,4)
    for i in range(4):
        a=1100+i*42
        poly(c,[(a,1043),(a+20,1043),(a+18,1065),(a-3,1065)],CRIM,0)


def cones(c,t,xs=(1150,1050,950),y=1062):
    """Training slalom. Each cone tips over when he reaches it."""
    for i,x in enumerate(xs):
        k=smooth((t-.36-.12*i)/.34)
        c.save()
        c.translate(x-95*k,y-70*math.sin(math.pi*k))
        c.rotate(-1.62*k-.7*math.sin(math.pi*k))
        poly(c,[(-34,0),(34,0),(34,-9),(-34,-9)],"e0632f",3)
        poly(c,[(-24,-9),(24,-9),(7,-82),(-7,-82)],"f47b3c",3)
        poly(c,[(-18,-32),(18,-32),(12,-56),(-12,-56)],WHITE,0)
        c.restore()


def spill(f,t,name="OMAR",x=976,y=1056,d=1):
    p=M.pose("trip",t,d,q.wardrobe.IDS[name])
    pos=q.mark(f.key,(x,y))
    pos["x"]+=pos["scale"]*q.wardrobe.HEIGHT[name]*p["travel"]
    f.on(name,"idle",pos,d,p=p,wear=dict(pack=False))


def practice(s):
    with Frame(s) as f:
        f.still.append((1048,obstacle))
        spill(f,s.u)


def surrender(s):
    t=s.u
    with Frame(s) as f:
        k=smooth((t-.28)/.48)
        f.on("OMAR","idle",(1060,1056),wear=dict(pack=False),
             over=dict(emo="sad",look=(.75,.95 if t>.7 else .4),reach={"r":(.44,-.70+.05*k)}))
        def bin_(c):
            x,y=s.rigs["OMAR"]["hands"]["r"]
            rim=915
            if t<1.3:                                 # over the opening, then down into it
                c.save()
                c.rectangle(0,0,2400,rim)
                c.clip()
                bag(c,x+4,y-16+150*smooth((t-.76)/.5))
                c.restore()
            a=x+4
            poly(c,[(a-62,rim),(a+62,rim),(a+48,1056),(a-48,1056)],"247571")
            line(c,[(a-65,rim),(a+65,rim)],INK,13)
            for i in range(-2,3):
                line(c,[(a+i*20,937),(a+i*18,1036)],"499a89",6)
        f.still.append((1057,bin_))


def encore(s):
    with Frame(s) as f:
        f.still.append((1064,lambda c:cones(c,s.u)))
        spill(f,s.u,x=1390,d=-1)


def rise(s):
    t=s.u
    with Frame(s) as f:
        f.still.append((1064,lambda c:cones(c,9.)))
        k=smooth((t-1.15)/.3)
        f.on("OMAR","get_up",(1210,1056),-1,wear=dict(pack=False),phase=.02,
             over=dict(emo="focused",**(dict(reach={"l":(-.18-.08*k,-.42-.46*k)}) if k else {})))
        def plaster(c):
            a,b,z=s.rigs["OMAR"]["head"]
            for ang in (.5,-.5):
                c.save()
                c.translate(a+z*.42,b+z*.42)
                c.rotate(ang)
                rect(c,-z*.2,-z*.07,z*.4,z*.14,"f3d2a4")
                c.restore()
        f.still.append((1065,plaster))


AIR.update({"practice","encore"})
NEW_TIME.update({"c05_n2_01","c05_n2_02","c05_n2_03","c05_n2_04"})
CUTS.append(("c05_n2",[cut(DAY,"practice",(1210,885,1.78),"full"),
    cut(DUSK,"surrender",(1150,866,2.4),"full"),cut(DUSK,"encore",(1110,900,1.75),"full"),
    cut(DUSK,"rise",(1150,880,2.35),"full")],
    [("He gives",.32),("He falls",.52),("He always",.76)]))

START="track:day+start"


def blocks(s):
    t=s.u
    with Frame(s) as f:
        for i,name in enumerate(("OMAR","LANE1","LANE2","LANE3")):
            at=q.mark(START,"lane"+str(8-i))
            tm=max(0,t-1.19-i*.045)
            who=q.wardrobe.IDS[name]
            p=M.pose("run",tm,1,who) if tm else q.Moves.start_block(t,1,who,smooth((t-.5)*2))
            at["x"]+=at["scale"]*K.height(who)*p.get("travel",0)
            f.on(name,"idle",at,p=p,hold=("baton","r") if not i else None,
                 over=dict(mouth=.35 if not i else .1))


def anchor(s):
    with Frame(s) as f:
        f.crowd(fans("race"))
        f.on("LANE4","idle",(1190,932),-1,over=dict(look=(-1,0),emo="focused"))
        f.on("LANE5","nervous",(1665,944),-1,over=dict(look=(-1,0)))
        f.on("LANE6","idle",(1530,868),-1,phase=.7,over=dict(look=(-1,0)))
        f.on("BEN","nervous",(1430,1056),-1,over=dict(look=(-1,0)))


def pile(s):
    t=s.u
    with Frame(s) as f:
        f.crowd(fans("gasp"))
        for i,(x,y,late) in enumerate(((905,836,0.),(760,884,.10),(850,932,.2))):
            spill(f,t+.16-late,"LANE"+str(i+1),x,y)
        def cloud(c):
            for j,(x,y,at,size) in enumerate(((1130,866,.46,330),(1060,914,.56,400),(1190,944,.68,360))):
                if at<t<at+.9:
                    FX.dust(c,x,y,t-at,size,seed=j)
        f.still.append((954,cloud))
        def stars(c):
            if t>.95:
                for i in (1,2,3):
                    a,b,z=s.rigs["LANE"+str(i)]["head"]
                    for j in range(3):
                        g=t*5+j*2.1+i
                        q.R.star(c,a+z*1.05*math.cos(g),b-z*1.05+z*.26*math.sin(g),z*.26,"ffd23f",2)
        f.still.append((955,stars))


def alone(s):
    with Frame(s,extra=dict(bunting=1)) as f:
        f.crowd(fans("cheer"))
        f.on("OMAR","run",(563,1056),path=True,hold=("baton","r"),
             over=dict(blink=1.,mouth=.5))
        if s.u<.9:
            f.still.append((1046,lambda c:FX.dust(c,520,1046,s.u,280)))


JOY0,JOYV=430,.62


def joy_x(u):
    return JOY0+K.height("OMAR",q.mark(DAY,(JOY0,1056))["scale"])*(M.pose("run",u*JOYV,1,"OMAR")["travel"]-M.pose("run",0,1,"OMAR")["travel"])


def joy(s):
    """He leads and he still runs. Left: nobody. Right: nobody. Then the biggest smile in the film."""
    t=s.u
    left=smooth((t-.25)*4)-smooth((t-.95)*4)
    win=smooth((t-1.55)*4)
    yaw=.6-1.15*left
    with Frame(s) as f:
        f.crowd(fans("cheer"))
        p=M.pose("run",t*JOYV,1,"OMAR")
        def runner(c):
            z=q.mark(DAY,(JOY0,1056))["scale"]
            r=q.actor(c,"OMAR","run",joy_x(t),1056,t*JOYV,1,z,s.shot.id[:6],p=p,
                over=s._face("OMAR",dict(emo="happy" if win>.5 else "smile",face_yaw=yaw,look=(1-2*left,-.1),
                    reach={"l":(.10-.42*win,-.56-.36*win)})))
            q.prop(c,"baton",*r["hands"]["l"],K.PPM*z)
            if win>.5:
                grin(c,r,yaw,.75+.3*abs(math.sin(t*9)))
            r["d"]=1
            s.rigs["OMAR"]=r
        f.still.append((1056,runner))


AIR.update({"blocks","pile"})
NEW_TIME.update({"c05_n3_01","c05_n3_02","c05_n3_03","c05_n3_04","c05_o0_01"})
CUTS.extend([("c05_n3",[cut(START,"blocks",(858,885,1.53),"full"),
    cut(DAY,"anchor",(1400,800,2.2)),cut(DAY,"pile",(1080,800,1.62),"wide"),
    cut(DAY,"alone",(1100,812,1.42),"full")],
    [("You run",.3),("The other",.5),("There's",.74)]),
    ("c05_o0",[cut(DAY,"joy",(620,742,1.66),dlg=True)])])
# The trip rig rotates onto its stomach. Its elbows point up as the palms brace against the track.
WAIVE["ELBOW"]={"practice","encore","pile"}


def changeover(s):
    # Two exchanges on the yellow baton: first near the finish, then on the far side of the stand (camera: move()).
    late=s.u>=1.
    giver,receiver=("RELAY1","RELAY2") if late else ("OMAR","RELAY1")
    t=s.u-int(late)-.56
    x0=640 if late else 1200
    with Frame(s,extra=dict(bunting=1)) as f:
        f.crowd(fans("race"))
        for i,name in enumerate((giver,receiver)):
            dt=max(0,t) if i else min(0,t)
            who=q.wardrobe.IDS[name]
            h=q.mark(DAY,(1200,1056))["scale"]*K.height(who)
            p=M.pose("run",dt,1,who) if dt else M.pose("idle",s.u,1,who)
            side=1 if i else -1
            x=x0+side*h*.284+h*p.get("travel",0.)
            p.update(reach={("r","l")[i]:(-side*.31,-174/h)},look=(-1 if i and t<0 else 1,0))
            f.on(name,"idle",(x,1056),p=p,hold=("baton","l" if i else "r") if i==int(t>=0) else None)


def noise(c,x,y,t,size=1.,both=False):
    """Sound rings of the radio."""
    for side in ((1,-1) if both else (1,)):
        for i in range(3):
            a=(t*1.6+i/3)%1
            r=size*(16+46*a)
            for w,col in ((9,"d9861c"),(5,"ffe07a")):
                line(c,[(x+side*r*math.cos(b),y+r*math.sin(b)) for b in (-.7,-.35,0,.35,.7)],col,w*size**.5*(1-.4*a),1-a*a)


def call(s):
    t=s.u
    loud=smooth((t-.2)*5)
    with Frame(s) as f:
        def kit(c):
            q.prop(c,"pack",1240+2.4*loud*math.sin(t*61),782-3*loud*abs(math.sin(t*23)),192,"open",angle=.025*loud*math.sin(t*47))
            if loud:
                on=.5+.5*math.sin(t*19)
                for i in range(10):
                    oval(c,1246,711,3+2*i,3+2*i,"ff5a3a",0,.12*on,out=False)
                noise(c,1262,694,t,1.,True)
        f.still.append((836,kit))


BAL="balcony:day"
STOP="track:stop"


def railing(s):
    """The left post is torn off. The rail tips out and takes the girl with it."""
    t=s.u
    a=.055+.03*math.sin(t*16)*max(0,1-t)+.10*smooth((t-1.35)/.35)+.13*smooth((t-3.1)/1.6)+.006*math.sin(t*21)
    px,py=1485,232
    def pt(u,v):                                      # u along the rail from the right post, v up
        return px-u*math.cos(a)+v*math.sin(a),py+u*math.sin(a)-v*math.cos(a)
    with Frame(s,extra=dict(rail=False)) as f:
        at=q.LP.high(BAL,"girl")
        at["x"]+=20-40*a
        h=K.height(q.wardrobe.IDS["GIRL"],at["scale"])
        hands=[pt(px-at["x"]+o,104) for o in (30,-24)]
        f.on("GIRL","idle",at,over=dict(emo="scared",mouth=.6,look=(-.5,1),face_yaw=-.35,
            reach={z:((x-at["x"])/h,(y-at["floor"])/h) for z,(x,y) in zip("lr",hands)}))
        def broken(c):
            for j in range(3):                        # stubs that stay in the slab
                x=915+j*47
                line(c,[(x,232),(x-5+7*j,196+9*j)],q.NAVY,8)
            for w,col in ((13,q.NAVY),):
                line(c,[pt(0,0),pt(430,0)],col,10)
            for j in range(10):
                line(c,[pt(j*47.5,0),pt(j*47.5,104)],q.NAVY,8)
            line(c,[pt(-6,106),pt(452,106)],INK,20)
            line(c,[pt(-6,106),pt(452,106)],"7e4b42",15)
            for o in (30,-24):                        # fingers over the rail
                x,y=pt(px-at["x"]+o,108)
                oval(c,x,y,9,8,hand_colour("GIRL"),2)
            for pts in ([(926,240),(958,262),(948,286),(990,318),(984,352)],[(958,262),(1004,268),(1030,292)],[(1052,240),(1066,268),(1050,296)]):
                line(c,pts,"6b5a55",5)
            for i in range(14):                       # crumbs
                k=(t*1.1+i*.37)%1
                if t>.2+i*.08:
                    r=4+i%4*2
                    oval(c,930+(i*53)%210,300+620*k*k,r,r*.8,"b7a08c",1.5)
        f.still.append((301,broken))


def decision(s):
    go=s.shot.action=="leave"
    close=s.shot.action=="glance"
    with Frame(s,dust=.55) as f:
        f.crowd(fans("cheer"))
        f.on("OMAR","cheer",(1490,908),-1,over=dict(emo="happy",mouth=.85,look=(-1,.35)))
        f.still.append((909,lambda c:grin(c,s.rigs["OMAR"],-.45,.9)))
        f.on("RELAY2","run",(1018,1056),phase=.14,hold=("baton","r"),
             over=dict(reach={"r":(.34,-.51)}))
        if go:
            f.on("BEN","run",(1244,1056),path=True,trail=True,over=dict(emo="focused"))
        elif close:
            f.on("BEN","jog_tired",(1244,1056),1,
                 over=dict(emo="sad",look=(.75,-.55)))
        else:
            f.on("BEN","jog_tired",(1244,1056),-1,
                 over=dict(emo="shock",look=(-1,.36),reach={"l":(-.32,-.51)}))


glance=leave=decision
NEW_TIME.add("c05_n4_01")
CUTS.extend([("c05_n4",[cut(DAY,"changeover",(1200,775,1.65),"wide"),
                        cut(BENCH,"call",(1240,718,7.1))],[("And the radio",.43)]),
    ("c05_n5",[cut(BAL,"railing",(1215,236,2.6),"wide"),
               cut(STOP,"decision",(1230,806,1.6),"wide"),
               cut(STOP,"glance",(1411,775,3.2))],[("The world",.49),("You look",.68)]),
    ("c05_n6",[cut(STOP,"leave",(1510,806,1.34),"full")])])


def safe_lawn(s):
    with Frame(s,extra=dict(rail=False)) as f:
        f.on("GIRL","sit_floor",(800,1090),over=dict(emo="shock",look=(.95,-.3)))
        t=s.u
        def wreck(c):
            """Lands on the lawn, bounces once and stays there, bent and flat."""
            k=min(t/.72,1)
            hop=max(0,1-(t-.72)*2.4) if t>.72 else 0
            c.save()
            c.translate(1330,1075-900*(1-k*k)-42*abs(math.sin(9*max(0,t-.72)))*hop)
            c.rotate(-.55*(1-k)-.05)
            c.transform(q.cairo.Matrix(1,0,-.55*k,1-.45*k,0,0))
            bend=lambda x:26*max(0,1-abs(x-40)/190)
            for j in range(-5,6):
                x=j*47
                line(c,[(x,-104+bend(x)),(x+(9 if j%3==1 else 0),0)],q.NAVY,9)
            line(c,[(x,0) for x in (-250,250)],q.NAVY,10)
            pts=[(x,-104+bend(x)) for x in range(-262,263,20)]
            line(c,pts,INK,21)
            line(c,pts,"7e4b42",16)
            c.restore()
            if .72<t<1.6: FX.dust(c,1320,1085,t-.72,330)
        f.still.append((1086,wreck))


def beaten(s):
    with Frame(s) as f:
        f.crowd(fans("cheer"))
        f.on("BEN","crawl",(1020,1056),p=q.Moves.crawl(.3+.05*math.sin(s.u*3)),
             over=dict(emo="sad",look=(.3,.88),mouth=.32))
        f.thing("baton",(1220,1048),angle=1.51)
        for i,y in enumerate((832,937,863,976,918)):
            name="LANE"+str(i+1)
            who=q.wardrobe.IDS[name]
            speed=M.pose("sprint",1,1,who)["travel"]*K.height(who)*q.mark(DAY,(0,y))["scale"]
            f.on(name,"sprint",(1050-(2.18+i*.44)*speed,y),path=True,phase=i*.09)


def headband(c,a,b):
    """Soft band hanging between his two hands."""
    (x0,y0),(x1,y1)=sorted((a,b))
    for sag,back in ((30,True),(46,False)):
        pts=[(x0+(x1-x0)*i/12,y0+(y1-y0)*i/12+sag*4*(i/12)*(1-i/12)) for i in range(13)]
        for w,col in (((13,INK),(9,"cdb46f")) if back else ((15,INK),(11,"f7dc92"),(4,CRIM))):
            line(c,pts,col,w)


def regret(s):
    """The bench where the coach chose him. Omar sits with the band, Ben stands."""
    t=s.u
    last=s.shot.action=="cant_look"
    away=smooth((t-1.9)/.7) if last else 0
    with Frame(s) as f:
        nod=.16*max(0,math.sin((t-.25)*7))*(t<1.5) if last else 0
        f.seat("OMAR","sad_sit","omar",-1,bubble=-1,
             over=dict(emo="sad",look=(-.85+1.2*away,-.35+1.25*away+nod*3),
                       face_yaw=-.6+1.0*away,reach={"l":(-.20,-.36),"r":(.02,-.35)}))
        def band(c):
            r=s.rigs["OMAR"]["hands"]
            headband(c,r["l"],r["r"])
            for p in (r["l"],r["r"]):
                oval(c,*p,9,9,hand_colour("OMAR"),2)
        f.still.append((838,band))
        f.on("BEN","slump",(985,905),1,bubble=1,over=dict(emo="sad",look=(.85,.35)))


only_four=cant_look=regret
AIR.add("beaten")
NEW_TIME.add("c05_o1_01")
CUTS.extend([("c05_n7",[cut(BAL,"safe_lawn",(1110,900,1.8),"full"),
                         cut(DAY,"beaten",(1150,850,1.5),"wide")],[("But you",.27)]),
    ("c05_o1",[cut(EVENING,"regret",(1130,715,2.2),dlg=True)]),
    ("c05_b1",[cut(EVENING,"only_four",(1040,640,4.0),dlg=True)]),
    ("c05_o2",[cut(EVENING,"cant_look",(1095,690,2.75),dlg=True)])])


def gift(s):
    insert=s.shot.action=="banana"
    t=4.2+s.u if insert else s.u
    fl=907
    with Frame(s) as f:
        z=q.mark(EVENING,(1200,fl))["scale"]
        m=z*K.PPM
        def walk(t):
            return K.height("OMAR",z)*M.pose("walk",t,1,"OMAR")["travel"]
        x=960+walk(min(t,1.58))-walk(1.58)
        f.on("BEN","idle",(1440,fl),-1,over=dict(emo="sad",look=(-.65,.68)))
        if t<2.2:
            f.on("OMAR","walk" if t<1.58 else "idle",(x,fl),
                 over=dict(emo="sad",look=(.9,.4),reach={"r":(.28,-.93*m/K.height("OMAR",z)+.21*smooth((t-1.6)/.5))}))
        else:
            f.on("OMAR","walk",(960-walk(t-2.2),fl),-1,phase=-2.2,over=dict(emo="sad",look=(-.5,.65)))
        f.thing("trolley",(x+.28*K.height("OMAR",z)+.52*m,fl),"single")


banana=gift


CALLS=((.35,"MY CAT!",-150,-70),(1.0,"MY KEYS!",-140,-134),(1.75,"MY GLASSES!",-46,-196))


def louder(s):
    """Three people call at once. He turns the radio up."""
    t=s.u
    with Frame(s) as f:
        f.thing("trolley",(1194,907),"single")
        m=q.mark(EVENING,(1194,907))["scale"]*K.PPM
        rx,ry=1194+.32*m,907-.80*m                     # the radio in the basket
        k=smooth((t-2.54)/.67)
        z=q.mark(EVENING,(1385,907))["scale"]
        h=K.height("BEN",z)
        f.on("BEN","idle",(1385,907),-1,
             over=dict(emo="focused" if k>.6 else "sad",look=(-.84,.51),
                       reach={"l":(-.15+((rx+20-1385)/h+.15)*k,-.33+((ry-907)/h+.33)*k)}))
        def voices(c):
            noise(c,rx,ry-.20*m,t*(1+.6*k),.8+.35*k,True)
            for i,(at,text,dx,dy) in enumerate(CALLS):
                g=smooth((t-at)*6)
                if not g: continue
                w=len(text)*9.6+24
                c.save()
                c.translate(rx+dx+2*math.sin(t*31+i),ry+dy+2*math.cos(t*27+i))
                c.scale(g*(1+.10*k),g*(1+.10*k))
                poly(c,[(w*.30,14),(w*.44,14),(w*.46+16,38)],WHITE,3)
                for grow,col in ((3,INK),(0,WHITE)):
                    q.R.S.box(c,-w/2-grow,-19-grow,w+2*grow,38+2*grow,col,12,0)
                label(c,text,0,7,19,CRIM)
                c.restore()
        f.still.append((908,voices))


NEW_TIME.add("c05_n8_01")
CUTS.extend([("c05_n8",[cut(EVENING,"gift",(1150,752,1.62),"full"),
                         cut(EVENING,"banana",(1185,745,6.2))],[("On top",.65)]),
    ("c05_n9",[cut(EVENING,"louder",(1210,684,2.42))])])

# At 1.00 the cut matches two races in separate exchange zones on the same baton.
WAIVE["POP"]={"changeover"}
# School uniform by design. Omar alone wears a band and glasses.
WAIVE["LOOKALIKE"]={"changeover","decision","glance","leave"}
# Elevated balcony feet on slab y=233. The child braces both elbows against the bending rail.
WAIVE["FEET_OFF_FLOOR"]={"railing"}
WAIVE["ELBOW"].add("railing")
# The detector selects a smaller panel inside the bag. EMERGENCY fits the cream patch.
WAIVE["TEXT_OUT"]={"call"}
# Both boys go still after the loss. The voice, eyes, nod and look away carry the scene.
WAIVE["FROZEN"]={"regret","cant_look"}

# He exits frame left on foot before the banana insert.
WAIVE["HEAD_EDGE"]={"gift"}


def move(camera,shot,u):
    if shot.action=="changeover" and u>=1.:
        camera.update(cx=690+30*u,cy=800,z=1.5+.03*u)      # second exchange zone, in front of the stand
    if shot.action=="joy":
        camera["cx"]=joy_x(u)+80
    if shot.action=="cant_look":
        camera["cx"]=1095+2*u
    return camera
