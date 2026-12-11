"""Build 1 blocking and line-relative cuts for the opening four chapters."""
from functools import lru_cache
import math

import cairo

import storyboard as B
import ysets as S
import v2b_sets as V
from ysets import box, label, line, oval
from ycast import A, HEIGHT, I, K, lying, relaxed
import emotion as E
import autoqa as QA

STAGES = {
    "maze": S.hook_arena,
    "edit": lambda c: S.edit_room(c, "desk"),
    "edit_side": lambda c: S.edit_room(c, "side"),
    "edit_front": lambda c: S.edit_room(c, "front"),
    "ward": V.ward,
    "beds": lambda c: V.dorm(c, False),
    "beds_awake": lambda c: V.dorm(c, True),
}

MARKS = S.MARKS


def beat(stage, camera, action, size="medium", dialogue=False):
    return stage, camera, size, action, dialogue


def register(r):
    def cuts(lid, stage, *entries):
        r.cut(lid, [beat(stage, *entry) for entry in entries])

    def timed(lid, stage, entries, cues):
        r.cut(lid, [beat(stage, *entry) for entry in entries], cues=cues)

    def from_start(lid, seconds):
        line = r.lines[lid]
        stop = r.lines[r.line_order[r.line_order.index(lid)+1]]["t0"]
        start = 0 if lid == "c01_n1" else line["t0"]
        return seconds / (stop-start)

    timed("c01_n1", "maze", [
        ((1200,740,.82),"crane","wide"), ((904,571,10.7),"baby","wide"),
        ((620,1056,1.81),"tilt","wide"), ((1810,1028,1.73),"lanes","wide")],
        [(None,from_start("c01_n1",4)),(None,from_start("c01_n1",5.35)),
         (None,.5+from_start("c01_n1",5.35)/2)])
    timed("c01_n2", "maze", [
        ((1335,662,2.54),"trap","wide"), ((1210,1127,2.05),"pool","wide"),
        ((1035,608,8.8),"button","wide")],
        [("under the trapdoor",.35),("and your dad's",.72,-.20)])
    timed("c01_n3", "maze", [
        ((1280,362,2.28),"countdown","wide"), ((947,450,5.4),"dad","wide"),
        ((1095,614,1.96),"two_shot","wide"), ((880,566,8.85),"shock","wide"),
        ((1360,638,3.05),"mia_smile","wide"), ((1200,355,3.02),"counter","wide")],
        [(None,.18),(None,.35),(None,.50),(None,.68),
         (None,1-from_start("c01_n3",2))])

    r.cut("c02_n1", [
        beat("edit",(960,729,1.95),"match","wide"),
        beat("edit",(1055,801,1.19),"ots","wide"),
        beat("edit_side",(1221,885,3.05),"typing","wide"),
        beat("edit_front",(1110,806,1.39),"credits","wide")])
    timed("c02_n2", "edit", [((1382,851,9.0),"phone","wide"),
         ((1280,853,2.36),"listen","wide")], [("you always",.52)])
    cuts("c02_sam1", "edit_front", ((1164,817,2.68),"promise","medium",True))
    r.cut("c02_n3", [
        beat("edit",(1456,735,5.4),"email","wide"),
        beat("edit_side",(1149,817,5.1),"fired","wide"),
        beat("edit_side",(1225,909,1.96),"collapse","wide")],
        cues=[("the explosion",.36),("you put",.63,-.20)])

    timed("c03_n1", "ward", [((1160,680,1.55),"light","wide"),
         ((1500,758,3.45),"pov","wide")], [("and a giant",.60)])
    cuts("c03_dad1", "ward", ((1450,791,1.83),"welcome","medium",True))
    cuts("c03_n2", "ward", ((1218,941,4.15),"newborn","wide"),
         ((1218,957,3.30),"gaaa"), ((1175,830,1.46),"family","wide"))

    cuts("c04_dad2", "beds", ((1160,741,1.26),"announce","medium",True))
    cuts("c04_n1", "beds", ((1200,720,1.20),"crowd","wide"),
         ((1149,1015,3.2),"alert"), ((1435,994,2.40),"sleepers","wide"),
         ((1745,1020,2.58),"gamer","wide"))
    cuts("c04_n2", "beds", ((1140,973,6.15),"stare","wide"),
         ((1307,967,4.6),"runner","wide"), ((1145,1004,3.5),"lullaby"),
         ((1370,984,4.0),"out","wide"), ((1200,380,2.85),"viral","wide"))


@lru_cache(maxsize=None)
def background(stage):
    surface = I.surf(S.W, S.H)
    STAGES[stage](cairo.Context(surface))
    return surface


def face(t, u, pose, first, second, *, mouth=None, seed=0, change=.85):
    params = E.arc(u, [(0, first), (change, second)])
    params["blink"] = max(params.get("blink", 0), E.blink_track(t, seed))
    if mouth is not None:
        params["mouth"] = mouth
    return A.merge(pose, **params)


def recline(c, who, mark, height, pose):
    lying(c, who, *mark, height, pose)
    if QA._rec is not None:
        # The engine measures the transformed horizontal radius only. With
        # the mattress rig rotated 90 degrees it reports a radius near zero.
        record = QA._rec["chars"][-1]
        sx, sy, _ = record["head"]
        unit_x, unit_y = c.user_to_device_distance(1, 0)
        projected_height = height * math.hypot(unit_x, unit_y)
        record["Hs"] = projected_height
        record["head"] = sx, sy, projected_height * (.2295 if who == "LEO" else .15)
        record["sit"] = True


def maze(c, shot, u, t, rigs):
    from ysh_c import RACERS, roller
    from ysh_b import tripod
    from motionqa import contact, cycle

    action = shot.action
    wide = action in {"crane","tilt","lanes","pool"}
    for row in range(6):
        for j in range(16):
            x=62+147*j+13*(row%2)
            y=352+row*44
            glow=.5+.5*math.sin(t*7+row*11+j*8)
            if (row+j)%3==0:
                oval(c,x,y,2+2*glow,2+2*glow,"dbebff")
            else:
                line(c,((x,y+8),(x+7,y+5+6*math.sin(t*6+j))),"d9acb8",2)
    def draw_lane(row):
        if not wide or action == "pool":
            return
        floor = S.HOOK_LANES[row]
        for j in range(3 if row < 2 else 2):
            speed = 29 if row == 2 else 62+row*9
            distance = t*speed
            for member in range(2):
                origin = (55, 477, 1600)[j] if row < 2 else (35, 1660)[j]
                x=origin+49*member+distance
                height = 53 if member == 0 else 42
                stride = height*.81
                phase=distance/stride+member*.5
                key = ("maze runner",row,j,member)
                cycle(key,distance,phase)
                ankles={}
                for side, offset in (("l",0),("r",.5)):
                    step=(phase+offset)%1
                    stride_x=(.25-step) if step<=.5 else (step-.75)
                    ankles[side]=(stride_x*stride/height, -.038-.14*max(0,math.sin((step-.5)*math.tau)))
                pose=A.merge(relaxed(1),motion_yaw=.87,ankles=ankles)
                rig = I.draw_char(c,RACERS[(2*j+member+row)%len(RACERS)],x,floor,height,pose,t)
                for side, point in rig["ankles"].items():
                    contact((key,side),point,ankles[side][1]==-.038)
        x,r,speed = ((890,35,74),(1265,42,82),(690,50,-11))[row]
        travel = speed*t
        roller(c,x+travel,floor-r,r,travel/r)

    S.hook_floor(c, draw_lane if wide else None, u if wide else None)
    if action in {"crane","countdown","counter"}:
        count=min(100_000_000,99_999_710+int(t*11.7))
        value="100,000,000" if action == "counter" else f"{count:,}"
        if action=="countdown":
            number = 10 - min(2, int(3*u/shot.duration))
            S.screen(c,950,273,500,"TRAPDOOR COUNTDOWN",str(number),145)
            for index, digit in enumerate((10, 9, 8)):
                oval(c,1169+31*index,397,8,3,"ffc778" if digit == number else "665074")
        else:
            S.screen(c,950,273,500,"BABY LEO",value,145)
        c.save()
        c.rectangle(1472,278,173,137)
        c.clip()
        box(c,1472,278,173,137,"252538",9)
        words=("GO MIA!","MAXIMUM!","100M!","LEO!","WE SEE YOU!")
        for j in range(7):
            line_index=j+int(u*1.85)
            label(c,words[line_index%len(words)],1558,297+j*23-(u*42)%23,13,"d8c1e7")
        c.restore()
    if action in {"crane","counter","countdown"}:
        for j in range(57):
            x=(29+j*109+u*(18+(j%8)*9))%S.W
            y=150+(31*j+u*(44+j%13))%561
            line(c,((x,y),(x+4*math.sin(u*8+j),y+5)),("deaf96","d884ad","a2cbdf")[j%3],3)
    c.save()
    compression = 1
    if action == "crane":
        p = I.clamp(u/shot.duration)
        # Foreshorten the structure below the deck while the performers,
        # button and rails share the same deck transform.
        compression = .60+.40*p
        c.translate(0,(1246-S.TOP)*(1-compression))
    S.hook_platform(c, compression)
    if action in {"crane","trap","two_shot","mia_smile"}:
        x,floor=MARKS["mia_trap"]
        wave=math.sin(u*8)
        pose=face(t,u,relaxed(-1),"smile","happy",seed=6)
        pose=A.merge(pose,braid_swing=.072*math.sin(u*8-.70),
                     reach={"l":(-.28-.045*wave,-.82+.065*wave),"r":(.17,-.43)})
        if action == "mia_smile":
            pose = face(t,u,relaxed(-1),"smile","happy",seed=6,mouth=0)
            pose.update(face_yaw=-.20,look=(-.52+.42*I.clamp(u/1.2),-.12),
                        braid_swing=.044*math.sin(u*3.2))
        rigs["MIA"]=B.actor(c,"MIA",x,floor,pose)
        tripod(c,1504,S.TOP,125)
    if action in {"crane","baby","button","dad","shock","two_shot"}:
        x,floor=MARKS["dad_tower"]
        bx,by=MARKS["button"]
        dad=face(t,u,relaxed(1),"smile","smile",seed=3)
        dad=B.reach(dad,"DAD",x,floor,r=(bx-17,by-34+4*math.sin(u*2)))
        if action=="dad":
            dad.update(emo="happy",mouth=.43+.10*math.sin(u*2))
        if action=="shock":
            dad.update(face_yaw=.92)
        if action=="two_shot":
            dad.update(face_yaw=.72,look=(.8,.18))
        leo=face(t,u,B.baby_pose(),"neutral","shock" if action=="shock" else "scared",
                 seed=4,change=.56, mouth=0)
        if action=="baby":
            leo.update(emo="neutral", look=(.23,-.42))
        elif action=="shock":
            p = I.clamp(u/.85)
            leo.update(face_yaw=.45*(1-p),look=(.65*(1-p),.26*(1-p)))
        rig=B.chest_carrier(c,x,floor,dad,leo)
        rigs["DAD"]=rig
        hx,hy=rig["hands"]["r"]
        if action=="button":
            c.save()
            c.translate(hx,hy)
            c.rotate(.76)
            box(c,-1,-5,29,9,"15131b",4)
            box(c,4,-4,22,6,"34313d",3)
            oval(c,3,4,10,8,"26232e")
            line(c,((-2,6),(6,6)),"4b4651",2)
            c.restore()
    c.restore()


def monitor(c,x,title,value,u):
    if value == "100,000,000":
        c.save()
        c.translate(x+7,656)
        c.scale(236/500,236/500)
        S.screen(c,0,0,500,title,value,145)
        c.restore()
        box(c,x+14,737,222,28,"3e354a",4)
        for tool in range(6):
            box(c,x+23+tool*33,745,19,11,"746582",2)
    else:
        box(c,x+7,632,236,142,"e65fa7",7)
        box(c,x+11,636,228,134,"261b39",5)
        label(c,title,x+125,679,19,"ff98d4")
        label(c,value,x+125,727,25 if len(value)<11 else 22)
    box(c,x+11,778,228,44,"30253e",4)
    for lane in range(3):
        for clip in range(7):
            bx=x+16+clip*31
            color=("bc688e","6693a7","ae846d")[(lane+clip//3)%3]
            box(c,bx,781+lane*13,28-(clip*5+lane*6)%12,8,color,2)
    playhead=x+18+(u*28)%210
    line(c,((playhead,776),(playhead,819)),"d5eafa",1.4)


def phone_insert(c, action, u):
    c.save()
    declined = action == "listen" and u > .65
    buzz = 0 if declined else 1.75*math.sin(u*43)
    c.translate(1382+buzz,852)
    c.rotate(-.11)
    box(c,-57,-26,114,52,"211e30",7)
    box(c,-52,-22,104,43,"765a9b",5)
    label(c,"CALL DECLINED" if declined else "INCOMING: Mom",0,-4,10,"fff2ef")
    oval(c,-29,10,6,4,"99d0a5")
    oval(c,29,10,6,4,"ee8493")
    c.restore()


def edit(c, shot, u, t, rigs):
    from ycore import speaking

    a=shot.action
    if not hasattr(shot, "stage"):
        phone_insert(c, a, u)
        return
    front=shot.stage=="edit_front"
    side=shot.stage=="edit_side"
    if not front and not side:
        monitor(c,790,"BABY LEO" if a=="match" else "MAXIMUM",
                "100,000,000" if a=="match" else "80,000,000",u)
        monitor(c,1057,"MAXIMUM","900 VIDEOS" if a=="credits" else "",u)
        monitor(c,1324,"NEW EMAIL" if a in {"email","fired","collapse"} else "EXPORT",
                "YOU’RE FIRED" if a in {"email","fired","collapse"} else "RENDER QUEUE",u)
        if a in {"match","ots","typing","credits"}:
            for j in range(15):
                angle=j*2.399
                pulse=.75+.25*math.sin(u*7-j*.35)
                r=(11+j*1.5)*pulse
                oval(c,1174+1.32*r*math.cos(angle),700+.52*r*math.sin(angle),
                     8+pulse*7,4+pulse*4,("ffb267","f37562","ffdf94")[j%3])
        if a in {"phone","listen"}:
            phone_insert(c, a, u)
    if a in {"match","phone","email"}:
        return
    x,top,floor=(1165,1002,1100) if front else (1141,1002,1100) if side else (1203,992,1100)
    if not front:
        # The chair pedestal sits below the seat and in front of the desk legs.
        line(c,((x,top+10),(x,floor-16)),"322d43",12)
        line(c,((x-59,floor-9),(x,floor-16),(x+65,floor-9)),"332d46",9)
        for dx in (-59,65):
            oval(c,x+dx,floor-5,8,6,"282639")
        if a not in {"ots","listen"}:
            box(c,x-81,top-169,47,166,"514261",18)
        box(c,x-75,top-8,141,21,"665176",8)
    mood="sad" if a in {"fired","collapse","promise"} else "neutral"
    pose=K.seated_pose((x,top),floor,HEIGHT["SAM"],face(
        t,u,relaxed(),mood,mood,mouth=speaking(shot,t),seed=11))
    yaw=.22 if front else math.pi-.32 if a in {"ots","listen"} else 1.12 if side else .61
    pose.update(motion_yaw=yaw,face_yaw=yaw)
    tap=math.sin(u*19)
    pose=B.reach(pose,"SAM",x,floor,l=(1168,877-4*max(0,tap)),
                 r=(1312,877-3*max(0,-tap)) if a in {"listen","typing"} else (1242,877-4*max(0,-tap)))
    if side:
        pose["ankles"]={"l":(.093,-.038),"r":(.185,-.038)}
        pose=B.reach(pose,"SAM",x,floor,l=(1226,873-3*max(0,tap)),
                     r=(1290,875-4*max(0,-tap)))
    if a=="listen":
        p=I.clamp(u/.65)
        p=p*p*(3-2*p)
        pose=B.reach(pose,"SAM",x,floor,r=(1312+65*p,877-11*p))
        pose.update(look=(.85,.48))
    if a=="promise":
        pose.update(reach={"l":(-.20,-.47),"r":(.27,-.49)},look=(.52,.48))
    if a=="fired":
        ease=math.sin(math.pi*I.clamp(u/shot.duration))**2
        pose=B.reach(pose,"SAM",x,floor,l=(1210-19*ease,877-86*ease))
        pose["blink"]=max(pose["blink"],.45+.31*ease)
    if a=="collapse":
        p=I.clamp(u/1.65)
        ease=p*p*(3-2*p)
        pose.update(lean=.38*ease,head_x=.04*ease,blink=max(pose["blink"],ease),plant_seated_feet=True)
        pose=B.reach(pose,"SAM",x,floor,l=(1225+39*ease,863),r=(1290+4*ease,868))
    c.push_group()
    rigs["SAM"]=B.actor(c,"SAM",x,floor,pose)
    silhouette=c.pop_group()
    c.set_source(silhouette)
    c.paint()
    light=cairo.RadialGradient(x+28,801,4,x+28,801,140)
    light.add_color_stop_rgba(0,.58,.75,1,.27)
    light.add_color_stop_rgba(1,.58,.75,1,0)
    c.set_source(light)
    c.mask(silhouette)
    if a in {"ots","listen"}:
        box(c,x-80,top-178,158,183,"504161",23)
        box(c,x-64,top-159,126,145,"625173",19)
        line(c,((x-47,top-146),(x-57,top-29)), "9074a0",4)
    if front:
        for leg in (844,1450):
            box(c,leg,965,22,135,"473b51",3)
        S.poly(c,((839,941),(1474,941),(1525,987),(793,987)),"615473")
        box(c,793,982,732,22,"473d59",5)
        for dx in (-1,1):
            box(c,x+dx*220-116,867,232,99,"28273c",11)
            line(c,((x+dx*220-103,874),(x+dx*220+102,874)),"8273aa",6)
            box(c,x+dx*220-17,960,34,17,"383147",5)
        box(c,x-105,882,210,95,"302c45",10)
    if a=="collapse":
        c.set_source_rgba(1,1,1,I.clamp((u-shot.duration+.24)/.20))
        c.paint()


def ward(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    wave = math.sin(math.tau * u * 1.15)
    if action in {"light","family"}:
        box(c,1538,602,226,52,"82a9a8",5)
        label(c,"DELIVERY 03",1651,635,19,"edf5e8")
    if action == "light":
        K.halo(c, 1119, 453, 225, 177, "fff9db", .55 + .16 * math.cos(u*3))
        box(c, 1001, 427, 236, 32, "d7e4db", 10)
        box(c, 1022, 433, 194, 16, "fffbe6", 7)
    if action in {"light", "drone", "pov", "family", "welcome"}:
        V.drone(c, 1145+30*math.sin(t*1.4), 554+7*math.sin(t*4), t)
    if action in {"light","family","welcome","pov","newborn","gaaa"}:
        pose = A.merge(relaxed(1), emo="smile", blink=.48+.08*wave)
        for px in (749,1099):
            box(c,px-6,947,12,141,"729296",4)
            oval(c,px,1088,12,12,"4e676c")
            oval(c,px,1088,4,4,"abc4c8")
        S.sleeper(c,720,916,1.22,"94bdb6","MOM",pose,rise=35,hospital=True)
        V.hospital_rails(c)
    x, y = MARKS["bassinet"]
    if action in {"light","newborn","gaaa","family","welcome","pov"}:
        S.bassinet(c,x,y)
        pose = face(t,u,relaxed(),"shock","scared",seed=15,
                    mouth=.55+.36*wave if action=="gaaa" else None)
        recline(c,"LEO",MARKS["newborn"],138,pose)
        V.newborn_quilt(c,x,y)
        S.bassinet(c,x,y,front=True)
    if action in {"light","pov","welcome","family"}:
        x, floor = MARKS["dad_ward"]
        pose = face(t,u,relaxed(-1),"neutral","smile",seed=16,
                    mouth=speaking(shot,t) if action=="welcome" else 0)
        pose = A.merge(pose, lean=-.22-.06*wave, look=(-.8,.4),
                       reach={"r":(-.24,-.49)})
        rig = B.actor(c,"DAD",x,floor,pose,scale=1.15)
        B.vlog(c,*rig["hands"]["r"])
        rigs["DAD"] = rig


def beds(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    if action == "viral":
        values = ("4,981,062", "4,999,912", "5,000,000")
        value = values[min(int(u*2),2)]
    else:
        value = "21,640"
    if action in {"viral","crowd"}:
        S.screen(c,978,322,444,"BABY LEO",value,112)
    if action in {"announce","crowd"}:
        pose = face(t,u,A.offer(1),"smile","laugh",seed=17,
                    mouth=speaking(shot,t))
        pose = A.merge(pose,reach={"r":(.22,-.51)})
        rig = B.actor(c,"DAD",*MARKS["dad_beds"],pose)
        B.vlog(c,*rig["hands"]["r"])
        rigs["DAD"] = rig
    if action != "viral":
        line(c,((1217,895),(1217,1042)),"776177",6)
        oval(c,1217,1042,20,5,"806477")
        hours = "30 h" if action in {"runner","stare","lullaby","out"} else "12 h" if action in {"alert","sleepers","gamer"} else "00 h"
        S.screen(c,1168,833,98,"ELAPSED",hours,62)
    if action in {"announce","crowd","alert","stare","lullaby","prize","runner","sleepers","out"}:
        pose = face(t,u,B.baby_pose(1),"neutral","smile",seed=18,
                    mouth=.52+.43*math.sin(math.tau*u*1.1)**2 if action=="lullaby" else 0)
        B.actor(c,"LEO",1149,1040,pose,mode="sit")
        if action == "lullaby":
            for i in range(4):
                phase = (u*.75+i*.24)%1
                label(c,"♪",1177+phase*135,963-75*phase+9*i,24,"fff2c5")
                oval(c,1184+phase*135,946-75*phase+9*i,3,3,"fff2c5")
    if action != "viral":
        sleep = action == "out"
        blink = min(1,.38+u*.62) if action=="out" else 1. if sleep else .54 if action in {"runner","stare","lullaby","sleepers","gamer"} else .14
        pose = A.merge(relaxed(-1),blink=blink,look=(-.85,.05),emo="smile")
        drop = min(1,u/.9) if action=="out" else float(sleep)
        S.sleeper(c,1240,1037,1.13,"ab91b8",1,pose,rise=22*(1-drop))
        box(c,1387,1004,48,20,"f9f2e5",4)
        label(c,"26.2",1411,1019,13,"66435c")
    if action=="gamer":
        # His shoulder and hip rest on the rug, with knees bent.
        oval(c,1753,1112,151,12,"a87591")
        K.line(c,((1705,1082),(1791,1084),(1832,1071),(1870,1092)),"302a44",24)
        oval(c,1875,1094,25,11,"fff1e2")
        oval(c,1725,1086,61,20,"894957")
        K.line(c,((1720,1076),(1670,1099),(1639,1100)),"894957",14)
        S.pillow_head(c,"TOM",1643,1071,32,A.merge(relaxed(),blink=1,mouth=.21+.17*math.sin(u*6)))


def play(c, shot, u, t, rigs):
    {"maze": maze, "edit": edit, "edit_front": edit, "edit_side": edit, "ward": ward, "beds": beds}[shot.stage](c,shot,u,t,rigs)
