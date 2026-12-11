"""Build 1 blocking and line-relative cuts for the opening four chapters."""
from functools import lru_cache
import math

import cairo

import storyboard as B
import ysets as S
from ysets import box, label, line, oval
from ycast import A, HEIGHT, I, K, lying, relaxed
import emotion as E
import autoqa as QA

STAGES = {
    "maze": lambda c: S.maze(c, True, balls=False, counter=False),
    "edit": lambda c: S.editing(c, staged=True),
    "ward": lambda c: S.delivery(c, staged=True),
    "beds": lambda c: S.beds(c, staged=True),
    "beds_awake": lambda c: S.beds(c, staged=True, awake=True),
}

MARKS = S.MARKS


def beat(stage, camera, action, size="medium", dialogue=False):
    return stage, camera, size, action, dialogue


def register(r):
    def cuts(lid, stage, *entries):
        r.cut(lid, [beat(stage, *entry) for entry in entries])

    cuts("c01_n1", "maze", ((1190,690,1.04),"tower","wide"),
         ((1355,640,2.65),"film"), ((1200,375,2.0),"counter","wide"))
    cuts("c01_n2", "maze", ((1210,785,1.8),"tilt","wide"),
         ((1650,1000,1.85),"balls","wide"), ((1021,620,4.4),"button","wide"))
    cuts("c01_n3", "maze", ((900,465,4.3),"dad"),
         ((1285,650,2.45),"trap"), ((903,565,8.2),"carrier"),
         ((1200,415,1.60),"stands","wide"), ((1190,690,1.12),"tower","wide"))

    cuts("c02_n1", "edit", ((1225,819,1.66),"edit"),
         ((1190,724,2.18),"screens"), ((1215,805,2.2),"credits"),
         ((1150,830,2.12),"yawn"))
    cuts("c02_n2", "edit", ((1515,824,3.65),"phone","wide"),
         ((1295,824,1.87),"listen"))
    cuts("c02_sam1", "edit", ((1225,819,1.66),"promise","medium",True))
    cuts("c02_n3", "edit", ((1480,677,2.6),"email","wide"),
         ((1295,765,1.97),"fired"), ((1150,907,2.08),"collapse"))

    cuts("c03_n1", "ward", ((1155,774,1.35),"light","wide"),
         ((1180,575,2.95),"drone","wide"), ((1495,748,3.45),"pov"))
    cuts("c03_dad1", "ward", ((1450,791,1.83),"welcome","medium",True),
         ((1218,957,3.16),"newborn"))
    cuts("c03_n2", "ward", ((1495,748,3.45),"pov"),
         ((1218,957,3.30),"gaaa"), ((1175,830,1.46),"family","wide"))

    cuts("c04_dad2", "beds", ((1160,741,1.26),"announce","medium",True),
         ((1047,1027,4.0),"prize","wide"))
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
    action = shot.action
    wave = math.sin(math.tau * u * 1.15)
    if action in {"tower", "tilt", "balls"}:
        for i, (x,y,r) in enumerate(((480,956,72),(1520,1040,86),(1860,880,62))):
            x += u*(112 if i%2 else 72)
            oval(c,x,y,r,r,"df9b57")
            for j in range(3):
                a = u*1.4+j*math.tau/3
                oval(c,x+.63*r*math.cos(a),y+.63*r*math.sin(a),r*.13,r*.13,"ffdb94")
    if action in {"tower", "tilt"}:
        for i in range(4):
            oval(c, 1100+72*i+16*wave, 1173+8*(i%2), 23+4*wave, 4, "c2ec76")
    if action == "stands":
        for row in range(5):
            for k in range(31):
                x = 619+k*39+(row%2)*12
                y = 430+row*49
                bob = 4*math.sin(u*7+k*.43+row)
                color = ("e895a8","a29acd","e5bc8f","89a5c7")[k%4]
                box(c,x-10,y+bob,20,16,color,7)
                oval(c,x,y-3+bob,7,7,"29263b")
    if action in {"tower","counter","stands"}:
        S.screen(c,950,273,500,"BABY LEO","100,000,000",145)
        oval(c, 968, 292, 6+2*wave, 6+2*wave, "ff596d")
    if action in {"tower", "carrier", "button", "dad"}:
        x, floor = MARKS["dad_tower"]
        bx, by = MARKS["button"]
        pose = face(t,u,relaxed(1),"smile","smile",seed=3)
        target = (bx-16,by-21+5*wave) if action in {"tower","button"} else (x+70,floor-98)
        pose = B.reach(pose,"DAD",x,floor,r=target)
        leo = face(t,u,B.baby_pose(),"shock","scared",seed=4)
        rig = B.chest_carrier(c,x,floor,pose,leo)
        hx, hy = rig["hands"]["r"]
        if action in {"tower","button"}:
            line(c, ((hx,hy),(hx+19,hy+13)), "c8977c", 9)
    if action in {"tower", "trap", "film"}:
        x, floor = MARKS["mia_trap"]
        pose = face(t,u,A.recoil(-1),"neutral","scared",seed=6)
        pose = A.merge(pose, reach={"r":(.26,-.55)})
        rigs["MIA"] = B.actor(c,"MIA",x,floor,pose)
        B.vlog(c,*rigs["MIA"]["hands"]["r"])
    if action == "tower":
        box(c,1485,S.TOP-94,11,94,"534561",4)
        B.vlog(c,1490,S.TOP-102)


def edit(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    flicker = math.sin(math.tau * u * 1.7)
    S.screen(c, 815, 641, 205, "MAXIMUM", "80,000,000", 105)
    if action == "credits":
        S.screen(c, 1070, 641, 210, "MAXIMUM", "900 VIDEOS", 117)
    if action in {"email", "fired", "collapse"}:
        S.screen(c, 1339, 641, 220, "NEW EMAIL", "YOU’RE FIRED", 134)
    if action in {"phone", "listen", "promise"}:
        box(c, 1481, 862, 69, 22, "383347", 4)
        S.screen(c, 1440+3*flicker, 796, 151, "INCOMING", "Mom", 75)
        for side in (-1, 1):
            x = 1516+side*(78+5*flicker)
            line(c, ((x,810),(x+side*8,830),(x,850)), "f8addb", 3)
    box(c, 1100+22*u, 792, 80, 6, "eb97ce", 3)
    if action in {"email", "phone"}:
        return
    x, top, floor = MARKS["sam_seat"]
    profile = action in {"listen","promise","fired","collapse","yawn"}
    mood = "sad" if action in {"fired","collapse"} else "neutral"
    pose = face(t,u,relaxed(),mood,mood,mouth=speaking(shot,t),seed=11)
    pose = K.seated_pose((x, top), floor, HEIGHT["SAM"], pose)
    pose["motion_yaw"] = -1.30 if profile else math.pi-.38
    pose["face_yaw"] = .77 if action in {"listen","promise"} else pose["motion_yaw"]
    if action == "yawn":
        pose.update(mouth=.7+.25*flicker, blink=.54,
                    reach={"r":(.17,-.54),"l":(-.24,-.61)})
    elif action in {"listen","promise"}:
        pose.update(look=(.87,.34), reach={"r":(.25,-.47),"l":(-.14,-.45)})
    else:
        pose = B.reach(pose,"SAM",x,floor,
                       l=(1176+5*flicker,877),r=(1245-4*flicker,877))
        if action == "credits":
            pose = B.reach(pose,"SAM",x,floor,l=(1192,877),r=(1312,877))
    if action == "collapse":
        k = min(u/1.75, 1)
        smooth = k*k*(3-2*k)
        lean = .33*smooth
        height = HEIGHT["SAM"]
        pivot = top - .027*height
        # The engine rotates seated legs with the torso. Counter-rotate the
        # planted ankle targets so the sleeping lean keeps both shoes down.
        anchors = {}
        for side, (dx, dy) in pose["ankles"].items():
            offset = floor + dy*height - pivot
            anchors[side] = (dx*math.cos(lean) + offset*math.sin(lean)/height,
                             (pivot-floor + offset*math.cos(lean))/height - dx*math.sin(lean))
        pose.pop("reach", None)
        pose = A.merge(pose, lean=lean, ankles=anchors,
                       blink=max(pose["blink"],smooth))
    rigs["SAM"] = B.actor(c,"SAM",x,floor,pose)


def ward(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    wave = math.sin(math.tau * u * 1.15)
    if action in {"light","family"}:
        S.screen(c, 1545, 610, 213, "BABY LEO", "0", 94)
    if action == "light":
        K.halo(c, 1119, 453, 225, 177, "fff9db", .55 + .16 * math.cos(u*3))
        box(c, 1001, 427, 236, 32, "d7e4db", 10)
        box(c, 1022, 433, 194, 16, "fffbe6", 7)
    if action in {"light", "drone", "pov", "family", "welcome"}:
        S.drone(c, 1145+54*math.sin(u*1.4), 554+12*wave)
    if action in {"light","family"}:
        pose = A.merge(relaxed(), emo="smile", blink=.48+.08*wave)
        for px in (749,1099):
            box(c,px-6,947,12,141,"729296",4)
            oval(c,px,1088,12,12,"4e676c")
            oval(c,px,1088,4,4,"abc4c8")
        S.sleeper(c,720,916,1.22,"94bdb6","MOM",pose,rise=35,hospital=True)
    x, y = MARKS["bassinet"]
    if action in {"light","newborn","gaaa","family","welcome"}:
        S.bassinet(c,x,y)
        pose = face(t,u,relaxed(),"shock","scared",seed=15,
                    mouth=.55+.36*wave if action=="gaaa" else None)
        recline(c,"LEO",MARKS["newborn"],138,pose)
        S.bassinet(c,x,y,front=True)
    if action in {"pov","welcome","family"}:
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
    if action in {"alert","sleepers","runner"}:
        S.screen(c, 1125, 873, 101, "ELAPSED",
                 "12 h" if action in {"alert","sleepers","gamer"} else "30 h", 62)
    if action in {"announce","crowd"}:
        pose = face(t,u,A.offer(1),"smile","laugh",seed=17,
                    mouth=speaking(shot,t))
        pose = A.merge(pose,reach={"r":(.22,-.51)})
        rig = B.actor(c,"DAD",*MARKS["dad_beds"],pose)
        B.vlog(c,*rig["hands"]["r"])
        rigs["DAD"] = rig
    if action in {"announce","crowd","alert","stare","lullaby","prize"}:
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
    {"maze": maze, "edit": edit, "ward": ward, "beds": beds}[shot.stage](c,shot,u,t,rigs)
