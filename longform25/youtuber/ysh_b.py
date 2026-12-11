"""Line-relative staging for the mall, race, Mia, castle and island chapters."""
from functools import lru_cache
import math
import random

import cairo

import storyboard as B
import ysets as S
from ysets import box, label, line, oval, poly
from ycast import A, HEIGHT, I, K, relaxed
from ysh_a import beat, face

F = S.FLOOR


def register(r):
    def cuts(lid, stage, *entries):
        r.cut(lid, [beat(stage, *entry) for entry in entries])

    cuts("c05_n1", "mall", ((1190,730,1.13),"mall_open","wide"),
         ((1140,900,2.15),"arrival"), ((870,948,2.45),"fountain","wide"))
    cuts("c05_n2", "mall", ((1125,884,2.05),"point"), ((935,934,2.45),"fountain","wide"),
         ((1575,875,2.15),"teddy"), ((1175,467,2.9),"elevator"),
         ((1220,995,2.7),"found","wide"))
    cuts("c05_dad3", "mall", ((1284,808,1.88),"genius","medium",True),
         ((1565,565,3.05),"million","wide"))
    cuts("c05_n3", "pit", ((1210,777,1.19),"dive","wide"),
         ((1180,918,2.2),"lost"), ((937,1015,2.55),"watch","wide"),
         ((1020,1034,3.5),"crawl_pit","wide"), ((890,1045,5.1),"key","wide"))
    cuts("c06_n1", "track", ((1200,810,1.24),"grid","wide"), ((1464,937,2.8),"rocco"))
    cuts("c06_rocco1", "track", ((1420,930,2.13),"challenge","medium",True),
         ((1020,934,2.40),"family_react"))
    cuts("c06_n2", "track", ((1100,942,1.61),"drive"),
         ((1100,959,2.4),"steer"), ((1180,933,1.65),"shortcut"),
         ((1170,932,1.55),"throw"), ((1485,927,2.35),"splash"),
         ((1300,929,1.37),"finish","wide"))
    cuts("c06_n3", "track", ((1235,867,1.42),"podium"),
         ((675,1001,3.1),"mia_left"))
    cuts("c07_n1", "hall", ((1200,844,1.48),"wait"),
         ((1040,984,3.2),"sketch"))
    cuts("c07_mia1", "hall", ((1110,940,2.27),"asks","medium",True))
    cuts("c07_dad4", "hall", ((1387,868,2.2),"busy","medium",True))
    r.cut("c07_n2", [
        beat("hall",(1250,983,2.6),"trash","wide"),
        beat("hall",(1136,1033,4.6),"rescue","wide"),
        beat("nursery_b",(1230,958,2.06),"bedside"),
        beat("nursery_b",(1270,929,2.3),"bedside"),
    ])
    cuts("c07_mia2", "nursery_b", ((1135,923,2.40),"lucky","medium",True))
    cuts("c07_n3", "nursery_b", ((1317,957,4.2),"leo_listens","wide"),
         ((1117,930,3.38),"mia_listens"))
    r.cut("c08_n1", [
        beat("castle_day",(1200,820,1.32),"set","wide"),
        beat("castle_night",(1285,972,2.0),"approach","wide"),
        beat("castle_night",(1140,1008,3.3),"tape","wide"),
        beat("castle_night",(1260,942,2.55),"lens","wide"),
    ])
    r.cut("c08_n2", [
        beat("castle_day",(1445,877,2.0),"chat","wide"),
        beat("castle_day",(1425,929,2.22),"mia_win"),
        beat("castle_day",(1420,886,2.17),"replay"),
    ])
    cuts("c08_dad5", "castle_day", ((1415,888,2.18),"cut","medium",True))
    r.cut("c09_n1", [
        beat("island_b",(1200,738,1.18),"fly","wide"),
        beat("island_b",(1035,516,1.65),"prize","wide"),
        beat("surveillance",(1320,775,1.95),"monitors","wide"),
    ])
    cuts("c09_n2", "laundry_b", ((1255,914,2.05),"cry"),
         ((1420,921,2.15),"entry"))
    cuts("c09_tom1", "laundry_b", ((1404,916,2.10),"five","medium",True))
    cuts("c09_n3", "laundry_b", ((1275,944,3.1),"wipe"),
         ((1378,922,2.18),"mask"))


def hallway(c):
    S.wall(c, "night")
    K.door(c, 1370, F, "75647f", glass=True)
    box(c, 1280, 395, 190, 64, "34283f", 9)
    K.halo(c, 1375, 430, 153, 73, "ff528f", .47)
    box(c, 1290, 404, 170, 45, "bf3c66", 6)
    label(c, "ON AIR", 1375, 435, 28)
    for x in (560, 1810):
        K.door(c, x, F, "57506b")
        box(c, x-64, 722, 127, 29, "9a809b", 5)
    for y in (945, 969):
        line(c, ((0,y),(1160,y)), "8c7394", 4)
    for x in (790, 1710):
        box(c,x,623,130,165,"4a3e58",8)
        poly(c,((x+14,752),(x+73,658),(x+114,752)),"a978a4")


def nursery(c):
    K.draw_set(c,"bedroom","night")
    K.halo(c,1562,895,545,406,"ffbf80",.48)
    K.table(c,1525,970,175,F,"8e6473")
    line(c,((1610,963),(1610,800)),"ad817c",9)
    oval(c,1610,961,33,7,"af8581")
    poly(c,((1565,823),(1584,756),(1636,756),(1658,823)),"f2c487")
    oval(c,1612,823,44,8,"ffc890")
    K.seat(c,1035,1008,F,180,"9c76a6")
    S.cot(c,1167,967,347,F,"bc9ebe")


def castle_night(c):
    S.castle(c)
    c.set_source_rgba(.09,.10,.24,.54)
    c.paint()
    K.halo(c,1130,1000,235,185,"ffbb79",.23)


def island(c):
    S.island(c, helicopter=False)


def surveillance(c):
    S.wall(c,"night")
    K.table(c,740,1002,1030,F,"514157")
    box(c,775,558,963,448,"292433",16)
    for index, room in enumerate(("FOYER", "KITCHEN", "HALL", "BATHROOM", "GUEST ROOM", "LAUNDRY")):
        x, y = 791+310*(index%3), 577+205*(index//3)
        box(c,x,y,297,193,"535d6f",8)
        poly(c,((x+8,y+112),(x+287,y+102),(x+287,y+185),(x+8,y+185)),"76828d")
        box(c,x+28+(index%2)*134,y+32,101,102,"414a60",5)
        box(c,x+145-(index%2)*100,y+101,108,57,"a0a3ad",10)
        for k in range(6):
            line(c,((x+5,y+15+27*k),(x+291,y+15+27*k)),"647082",1)
        label(c,room,x+145,y+179,19)


STAGES = {
    "mall": S.mall, "pit": S.ball_pit, "track": S.track, "hall": hallway,
    "nursery_b": nursery, "castle_day": S.castle, "castle_night": castle_night,
    "island_b": island, "surveillance": surveillance, "laundry_b": S.laundry,
}


@lru_cache(maxsize=None)
def background(stage):
    surface = I.surf(S.W, S.H)
    STAGES[stage](cairo.Context(surface))
    return surface


def actor(c, rigs, who, x, floor, pose, t, u, mood, *, seat=None, mode="stand", mouth=None):
    pose = face(t,u,pose,mood,mood,seed=int(x)%19,mouth=mouth)
    if seat is not None:
        yaw = pose.get("motion_yaw", 0)
        pose = K.seated_pose((x,seat),floor,HEIGHT[who],pose)
        pose.update(motion_yaw=yaw)
    rig = B.actor(c,who,x,floor,pose,mode=mode)
    rigs[who] = rig
    return rig


EXTRAS = [I.Ch("EXTRA", color) for color in ("94796d","8c7660","746480","6a816c","a17f7a")]


def extra(c, index, x, y, h, pose):
    I.draw_char(c, EXTRAS[index%len(EXTRAS)],x,y,h,pose)


def tripod(c, x, floor, height=224):
    y = floor-height
    for dx in (-40,0,49):
        line(c,((x,y),(x-4,y+54),(x+dx,floor)), "383241", 8)
    B.vlog(c,x,y)


def mall(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    for jet, dx in enumerate((-195,-125,0,125,195)):
        for j in range(9):
            p = (u*1.02+j/9+jet*.13)%1
            x = 946+dx*(.04+.96*p)
            y = 998-109*4*p*(1-p)+abs(dx)*.23*4*p*(1-p)+7*p
            oval(c,x,y,2.5,4.4,"d9f8fa")
        oval(c,946+dx,1008,14+11*((u*1.18+jet*.3)%1),4,"a9e0eb")
    box(c, 1100,284,165,36,"474457",7)
    label(c,"▲  2",1182,311,24,"eacaaa")
    if action in ("elevator","mall_open"):
        # The mezzanine landing sits directly above the lift doors.
        box(c,1083,367,202,13,"706883",4)
        extra(c, 1, 1192,367,79,A.cower(-1))
    if action in ("teddy","mall_open"):
        extra(c, 3, 1456,1061,195,A.cower(-1))
        oval(c,1460,1044,76,49,"dba77b")
    if action in ("fountain","mall_open"):
        extra(c, 0, 741,1011,141,A.crouch(1))
        oval(c,760,1031,91,38,"6f7293")
    count = "99 FOUND" if action in ("found","genius","million") else ("00 FOUND" if action in ("mall_open","arrival") else "98 FOUND")
    box(c, 1198,977,179,112,"574962",9)
    box(c, 1206,983,163,48,"262539",5)
    label(c,count,1287,1016,24,"e5dbae")
    number = "30,000,000" if action in ("genius","million") else "29,999,901"
    S.screen(c,1350,492,430,"BABY LEO",number)
    if action not in ("mall_open","arrival","point","found","genius"):
        return
    x = 1125 + (17*u if action in ("mall_open","arrival") else 4*math.sin(2*u))
    floor = 1110
    pose = relaxed(-1 if action == "point" else 1)
    pose = A.merge(pose,reach={"r": (.30,-.57), "l": (-.20,-.48)})
    if action == "genius":
        pose = A.merge(A.cheer(u,1), reach={"r":(.35,-.68),"l":(-.36,-.79)})
    pose = face(t,u,pose,"smile","happy",mouth=speaking(shot,t),seed=3)
    leo = B.pointing_baby(-1) if action in ("point","found") else B.baby_pose(1)
    leo = face(t,u,leo,"smile","smile",seed=4)
    rigs["DAD"] = B.chest_carrier(c,x,floor,pose,leo)
    B.vlog(c,*rigs["DAD"]["hands"]["r"])


BALL_COLORS = ("fa789d","ffc854","9fe8c6","8cb7ee","da84ef")
_rng = random.Random(77)
BALLS = tuple((_rng.uniform(-1,1),_rng.uniform(0,1),_rng.randrange(5))
              for _ in range(340))


def pit(c, shot, u, t, rigs):
    action = shot.action
    spot = 1020+57*math.sin(u*2.7)
    for index, (x,y,dy,h) in enumerate(((1240,875,29,230),(1530,925,64,256),(1780,965,44,260))):
        if action not in ("dive","lost") and index != 0:
            continue
        sink = min(1,u*.82) if action == "dive" else 1
        ground = y + sink*dy + .60*h
        c.save()
        c.rectangle(x-160,y-240,320,290)
        c.clip()
        extra(c,index,x,ground,h,A.merge(A.hands_on_head(-1 if index%2 else 1),emo="shock"))
        c.restore()
    for dx,dy,color in BALLS:
        x = 1200+760*dx
        y = 841+302*dy
        if ((x-1200)/785)**2+((y-944)/228)**2 >= 1:
            continue
        ripples = math.exp(-((x-spot)/185)**2)*math.sin(x*.065-u*9+dy*8)
        y += 11*ripples
        radius = 8+9*dy
        oval(c,x,y,radius,radius,BALL_COLORS[color])
        oval(c,x-radius*.30,y-radius*.42,2.8,2.1,"fff1cb")
    # Near padded rim obscures the ball field and supports Leo as he watches.
    line(c,((518,1085),(643,1143),(822,1181),(1050,1206),
            (1315,1206),(1560,1185),(1790,1132),(1890,1082)),"5c527c",35)
    line(c,((518,1077),(643,1135),(822,1173),(1050,1198),
            (1315,1198),(1560,1177),(1790,1124),(1890,1074)),"9b86bb",14)
    if action in ("watch","crawl_pit","key"):
        x = {"watch":842,"crawl_pit":855+min(u,3.4)*64,"key":965-min(u,3.4)*35}[action]
        floor = {"watch":1169,"crawl_pit":1111,"key":1155}[action]
        rig = actor(c,rigs,"LEO",x,floor,B.baby_pose(1 if action != "key" else -1),
                    t,u,"happy" if action == "key" else "smile",
                    mode="sit" if action != "crawl_pit" else "crawl")
        if action == "crawl_pit":
            for i in range(10):
                oval(c,x-54+i*13,floor+1+6*math.sin(i*2+u*4),9,9,BALL_COLORS[i%5])
        if action == "key":
            hx,hy,radius = rig["head"]
            x,y = hx-radius*.11,hy+radius*.33
            line(c,((x,y),(x-42,y+11),(x-46,y+22)), "855321",9)
            line(c,((x,y-2),(x-42,y+9),(x-46,y+20)), "ffd65e",5)
            oval(c,x+6,y,10,9,"f7ba44")
            oval(c,x+6,y,5,4,"8c5a2d")
