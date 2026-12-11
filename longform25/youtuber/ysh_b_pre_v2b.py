"""Line-relative staging for the mall, race, Mia, castle and island chapters."""
from functools import lru_cache
import math
import random

import cairo

import autoqa as QA

import storyboard as B
import ysets as S
from ysets import box, label, line, oval, poly
from ycast import A, CAST, HEIGHT, I, K, relaxed
from ysh_a import beat, face

F = S.FLOOR


def register(r):
    def cuts(lid, stage, *entries):
        r.cut(lid, [beat(stage, *entry) for entry in entries])

    cuts("c05_n1", "mall", ((1190,695,1.04),"mall_open","wide"),
         ((1115,790,1.36),"arrival"), ((1170,800,1.25),"arrival","wide"))
    r.cut("c05_n2", [beat("mall", camera, action, "wide")
        for camera, action in (
            ((1110,884,2.70),"point_fountain"), ((785,924,2.40),"fountain"),
            ((1135,884,2.70),"point_teddy"), ((1580,892,2.12),"teddy"),
            ((1110,884,2.70),"point_elevator"), ((1182,540,2.22),"elevator"),
            ((1190,815,1.30),"found"))], min_seconds=1.5)
    cuts("c05_dad3", "mall", ((1150,790,1.20),"genius","medium",True))
    cuts("c05_n3", "pit", ((1210,777,1.19),"dive","wide"),
         ((1220,920,1.99),"lost"), ((915,1015,2.55),"watch","wide"),
         ((1020,1034,3.5),"crawl_pit","wide"), ((890,1045,5.1),"key","wide"))
    cuts("c06_n1", "track", ((1200,810,1.24),"grid","wide"), ((1480,920,2.43),"rocco"))
    cuts("c06_rocco1", "track", ((1420,907,2.04),"challenge","medium",True))
    r.cut("c06_n2", [beat("track", camera, action, "wide")
        for camera, action in (
            ((1040,955,1.95),"drive"), ((1205,822,1.22),"corner"),
            ((923,995,4.8),"steer"), ((1135,787,1.34),"shortcut"),
            ((940,945,2.17),"throw"), ((1450,918,2.27),"splash"),
            ((1360,880,1.24),"finish"))], min_seconds=1.8)
    cuts("c06_n3", "track", ((1140,830,1.32),"podium"),
         ((690,920,2.60),"mia_left"))
    cuts("c07_n1", "hall", ((1190,758,1.33),"wait"),
         ((1040,984,3.2),"sketch"))
    cuts("c07_mia1", "hall", ((883,915,2.68),"asks","medium",True))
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
        beat("castle_day",(1200,840,1.22),"battle","wide"),
        beat("castle_night",(1285,972,2.0),"approach","wide"),
        beat("castle_night",(1140,1008,3.3),"tape","wide"),
        beat("castle_night",(1260,942,2.55),"lens","wide"),
    ])
    r.cut("c08_n2", [
        beat("castle_day",(1445,877,2.0),"chat","wide"),
        beat("castle_day",(1440,923,1.95),"mia_win"),
        beat("castle_day",(1425,878,2.03),"replay"),
    ])
    cuts("c08_dad5", "castle_day", ((1430,883,1.90),"cut","medium",True))
    r.cut("c09_n1", [
        beat("island_b",(1200,675,1.03),"fly","wide"),
        beat("island_b",(1210,580,1.25),"prize","wide"),
        beat("island_b",(1245,926,2.18),"winner","wide"),
        beat("island_b",(1280,915,1.42),"staff","wide"),
        beat("surveillance",(1244,780,1.85),"monitors","wide"),
    ], min_seconds=1.5)
    cuts("c09_n2", "laundry_b", ((1255,914,2.05),"cry"),
         ((1420,921,2.15),"entry"))
    cuts("c09_tom1", "laundry_b", ((1404,916,2.10),"five","medium",True))
    cuts("c09_n3", "laundry_b", ((1256,894,3.05),"wipe"),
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
    S.castle(c, counter=False)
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
        if room == "FOYER":
            box(c,x+42,y+23,76,129,"454e63",8)
            oval(c,x+101,y+98,5,5,"a2a9b6")
            box(c,x+169,y+107,98,28,"a0a3ad",7)
            oval(c,x+233,y+98,19,13,"6f7d80")
        elif room == "KITCHEN":
            box(c,x+28,y+32,225,60,"89939e",6)
            for j in range(4):
                box(c,x+33+j*56,y+39,46,47,"576175",3)
            box(c,x+27,y+108,241,42,"a6acb0",5)
            oval(c,x+143,y+114,23,8,"606d81")
        elif room == "HALL":
            for j in range(3):
                box(c,x+25+j*94,y+36+13*j,52-8*j,112-12*j,"464f64",3)
            poly(c,((x+86,y+157),(x+250,y+157),(x+189,y+101),(x+164,y+101)),"a3a8ae")
        elif room == "BATHROOM":
            box(c,x+40,y+87,140,57,"a3aab0",13)
            oval(c,x+101,y+92,49,10,"596579")
            box(c,x+200,y+45,62,41,"788697",4)
            oval(c,x+231,y+101,34,12,"b0b7bd")
        elif room == "GUEST ROOM":
            box(c,x+45,y+49,169,87,"5b6578",10)
            box(c,x+61,y+78,183,70,"9998ab",9)
            for j in range(2):
                box(c,x+72+j*71,y+82,58,23,"b4b6c0",6)
        else:
            for j in range(2):
                box(c,x+54+j*98,y+65,85,83,"a4acb4",7)
                oval(c,x+97+j*98,y+113,26,26,"626e82")
        for k in range(6):
            line(c,((x+5,y+15+27*k),(x+291,y+15+27*k)),"647082",1)
        label(c,room,x+145,y+179,19)


STAGES = {
    "mall": lambda c: S.mall(c, counter=False, signs=False), "pit": lambda c: S.ball_pit(c, crew_signs=False), "track": S.track, "hall": hallway,
    "nursery_b": nursery, "castle_day": lambda c: S.castle(c, counter=False), "castle_night": castle_night,
    "island_b": island, "surveillance": surveillance, "laundry_b": lambda c: S.laundry(c, counter=False),
}


@lru_cache(maxsize=None)
def background(stage):
    surface = I.surf(S.W, S.H)
    STAGES[stage](cairo.Context(surface))
    return surface


def actor(c, rigs, who, x, floor, pose, t, u, mood, *, seat=None, mode="stand", mouth=None, crawl_reach=None, scale=1., distance=0.):
    pose = face(t,u,pose,mood,mood,seed=int(x)%19,mouth=mouth)
    if seat is not None:
        yaw = pose.get("motion_yaw", 0)
        pose = K.seated_pose((x,seat),floor,HEIGHT[who]*scale,pose)
        pose.update(motion_yaw=yaw)
    if mode == "crawl":
        rig = crawl(c, x, floor, pose, u, crawl_reach, distance)
    else:
        rig = B.actor(c,who,x,floor,pose,mode=mode,scale=scale)
    rigs[who] = rig
    return rig


def crawl(c, x, floor, pose, u, reach=None, distance=0.):
    from motionqa import contact, cycle
    d = -1 if pose.get("motion_yaw", 0) < 0 else 1
    stride=38
    step=distance/stride
    cycle("Leo crawl",distance,step)
    bob=1.35*math.sin(step*math.tau)**2
    hip, shoulder = (x-d*19, floor-30+bob), (x+d*20, floor-37+bob)
    hx, hy, radius = x+d*42, floor-62+bob, 30
    hands = {}
    arms = []
    oval(c, x+8*d, floor+3, 57, 8, "74566f")
    for side, sign in (("l", 1), ("r", -1)):
        if side == "r":
            c.save()
            c.translate(*hip)
            c.rotate(-.16*d)
            oval(c, 18*d, -2, 38, 20, "bf861f")
            oval(c, 18*d, -3, 36, 17, "ffd22b")
            oval(c, 13*d, -8, 23, 9, "ffde51")
            c.restore()
        progress=(step+(.5 if sign<0 else 0))%1
        hand_phase=(progress+.5)%1
        stride_x=lambda f: stride*((.25-f) if f<.5 else (f-.75))
        lift=lambda f: max(0,math.sin((f-.5)*math.tau))
        depth = 3 if side == "r" else -4
        knee = (x+d*(-14+stride_x(progress)), floor-6+depth-7*lift(progress))
        boot = (knee[0]-d*19, knee[1]-1)
        hand = (x+d*(30+stride_x(hand_phase)), floor-5+depth-9*lift(hand_phase))
        contact(("Leo crawl",side),boot,progress<.5)
        if reach and side in reach:
            hand = (x+reach[side][0]*HEIGHT["LEO"], floor+reach[side][1]*HEIGHT["LEO"])
        hands[side] = hand
        color = "efb928" if side == "l" else "ffd641"
        line(c, ((hip[0],hip[1]+depth),knee,boot), "b98420", 18)
        line(c, ((hip[0],hip[1]+depth),knee,boot), color, 14)
        oval(c, *boot, 9, 6, "fff4db")
        elbow = (shoulder[0]-4*d,(shoulder[1]+hand[1])*.5+5)
        arm = ((shoulder[0],shoulder[1]+depth),elbow,hand)
        arms.append(arm)
        line(c, arm, "b98420", 14)
        line(c, arm, color, 11)
        I.glossy_ball(c,*hand,6)
    I.glossy_ball(c,hx,hy,radius)
    I._face(c,CAST["LEO"],hx,hy,radius,dict(pose,face=.60*d),u)
    if QA._rec is not None:
        # Custom crawl geometry uses the same QA checks as the standing rig.
        sx,sy = c.user_to_device(hx,hy)
        ex,_ = c.user_to_device(hx+radius,hy)
        h = HEIGHT["LEO"]
        projected_h = h*abs(ex-sx)/radius
        projected_arms = [tuple(c.user_to_device(*p) for p in arm) for arm in arms]
        QA._rec["chars"].append(dict(
            name="LEO", head=(sx,sy,abs(ex-sx)), foot=c.user_to_device(x,floor),
            nominal=h, Hs=projected_h, sit=False, root_y=.26,
            elbow=QA._elbow_issue(projected_arms,.6*d,sy,projected_h),
            hands_rel=[((px-x)/h,(py-floor)/h) for px,py in hands.values()]))
    return {"head":(hx,hy,radius),"hands":hands}


def held_comic(c, rig, scale, side="r", *, above=False, tilt=0):
    x,y = rig["hands"][side]
    c.save()
    c.translate(x,y)
    c.rotate(tilt)
    S.comic(c,(16 if above else 48)*scale,-(77 if above else 25)*scale,scale)
    c.restore()
    I.glossy_ball(c,x,y,8 if scale >= .38 else 6)


EXTRAS = [I.Ch("EXTRA", color) for color in ("94796d","8c7660","746480","6a816c","a17f7a")]


def extra(c, index, x, y, h, pose):
    return I.draw_char(c, EXTRAS[index%len(EXTRAS)],x,y,h,pose)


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
    if action == "mall_open":
        for x, title in ((796,"CINEMA"),(1501,"GAMES"),(1906,"SNACKS")):
            box(c,x-85,584,170,47,"534763",5)
            label(c,title,x,614,25)
    car_x, car_y = 1089, 605
    line(c,((1110,304),(1110,821),(1255,821),(1255,304)),"a49bb9",8)
    for dx in (51,135):
        line(c,((car_x+dx,305),(car_x+dx,car_y)), "393a51", 5)
    box(c,car_x,car_y,186,179,"b9acbd",8)
    box(c,car_x+9,car_y+17,168,133,"61778f",4)
    poly(c,((1100,676),(1253,623),(1262,634),(1100,693)),"829aae")
    line(c,((1182,625),(1182,753)),"c0c6cc",4)
    box(c,car_x-4,car_y-3,194,14,"a3a1ba",4)
    if action == "elevator":
        c.save()
        c.translate(1102,car_y-24)
        c.rotate(math.pi/2)
        extra(c,1,0,0,154,relaxed(0,"shock"))
        c.restore()
        line(c,((1084,car_y+10),(1280,car_y+10)),"59576c",5)
    if action == "teddy":
        c.save()
        I.ell(c,1578,938,67,83)
        c.clip()
        oval(c,1578,938,68,85,"5f423c")
        extra(c,3,1581,1082,203,A.merge(A.cower(1),reach={"l":(-.24,-.54),"r":(.25,-.55)}))
        c.restore()
        for i in range(13):
            theta = math.pi*.12+i*math.pi*.061
            x,y = 1578+68*math.cos(theta),938+83*math.sin(theta)
            line(c,((x,y),(x+5*math.cos(theta),y+5*math.sin(theta))),"f4d391",4)
        box(c,1630,959,13,21,"e6bc79",3)
    if action == "fountain":
        c.save()
        c.rectangle(650,790,286,209)
        c.clip()
        extra(c,0,771,1040,151,A.merge(A.crouch(1),reach={"l":(-.21,-.48),"r":(.24,-.50)}))
        c.restore()
        # Near rim and water mask the crouched body below the eyeline.
        c.save()
        I.ell(c,950,1008,365,75)
        c.clip()
        c.set_source_surface(background("mall"))
        c.paint()
        c.restore()

    if action in ("mall_open","arrival","found","genius"):
        from ycore import registry

        r = registry()
        first = next(s.stop for s in r.shots if s.line["id"] == "c05_n1")
        last = next(s.start for s in r.shots if s.line["id"] == "c05_dad3")
        progress = I.clamp((t*30-first)/(last-first))
        number = 30_000_000 if action == "genius" else min(29_999_999,round(5_000_000+25_000_000*progress))
        S.screen(c,709,667,316,"BABY LEO",f"{number:,}",110)
        found = 99 if action == "genius" else (
            round(3+96*I.clamp(u/(shot.duration*.51))) if action == "found" else 0)
        count = f"{found} FOUND"
        for x in (1272,1420):
            box(c,x,1060,8,39,"4e4258",2)
        box(c,1260,1001,181,64,"262539",7)
        label(c,count,1350,1042,26,"e5dbae")
    elif action in ("fountain","teddy","elevator"):
        points = {"fountain":(552,1085), "teddy":(1295,1061), "elevator":(1460,737)}
        x,y = points[action]
        swing = min(u/.55,1)
        c.save()
        c.translate(x,y)
        c.rotate((1-swing)*.63)
        c.scale(.79,.79)
        B.vlog(c,0,0)
        line(c,((72,147),(30,63),(8,15)), "25212d",29)
        I.glossy_ball(c,6,9,13)
        c.restore()
        return

    direction = 1 if action == "point_teddy" or not action.startswith("point_") else -1
    pose = A.merge(relaxed(direction),reach={"r":(.30,-.57),"l":(-.20,-.48)})
    if action == "genius":
        pose = A.merge(A.cheer(u,1), reach={"r":(.35,-.68),"l":(-.36,-.79)})
    pose = face(t,u,pose,"smile","happy",mouth=speaking(shot,t),seed=3)
    leo = B.pointing_baby(direction) if action.startswith("point_") else B.baby_pose(1)
    if action in ("point_teddy","point_fountain"):
        side = "r" if direction > 0 else "l"
        leo["reach"][side] = (.48*direction,-.43 if direction > 0 else -.31)
    if action == "point_elevator":
        leo = A.merge(leo,look=(-.55,-.85),reach={"l":(-.32,-.61),"r":(.20,-.16)})
    mood = "angry" if action.startswith("point_") else "smile"
    rigs["DAD"] = B.chest_carrier(c,1115,1110,pose,face(t,u,leo,mood,mood,seed=4))
    B.vlog(c,*rigs["DAD"]["hands"]["r"])


def gold_key(c, x, y, size, angle=0):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(size,size)
    poly(c,((-52,-10),(31,-10),(31,9),(-31,9),(-31,25),(-45,25),
            (-45,12),(-58,12),(-58,0)), "92501f")
    poly(c,((-53,-7),(29,-7),(29,5),(-35,5),(-35,20),(-42,20),
            (-42,8),(-54,8)), "ffca44")
    line(c,((-49,-5),(32,-5)), "fff1a0", 3)
    c.arc(38,0,18,0,math.tau)
    c.set_source_rgb(*I.C("92501f"))
    c.set_line_width(13)
    c.stroke()
    c.arc(38,-1,18,0,math.tau)
    c.set_source_rgb(*I.C("ffd252"))
    c.set_line_width(8)
    c.stroke()
    c.restore()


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
        rig = actor(c,rigs,"LEO",x,floor,relaxed(1) if action == "crawl_pit" else B.baby_pose(1 if action != "key" else -1),
                    t,u,"happy" if action == "key" else "smile",
                    mode="sit" if action == "watch" else "crawl",
                    distance=(x-855 if action=="crawl_pit" else 965-x if action=="key" else 0))
        if action == "crawl_pit":
            for i in range(10):
                oval(c,x-54+i*13,floor+1+6*math.sin(i*2+u*4),9,9,BALL_COLORS[i%5])
        if action == "key":
            hx,hy,radius = rig["head"]
            x,y = hx-radius*.19,hy+radius*.42
            gold_key(c,x,y,.61,-.11)
            shine = 3+6*abs(math.sin(u*4))
            line(c,((x+36-shine,y-15),(x+36+shine,y-15)),"fff8c1",2)
            line(c,((x+36,y-15-shine),(x+36,y-15+shine)),"fff8c1",2)


def wheel(c, x, y, turn, spin):
    oval(c,x,y,35,37,"292732")
    oval(c,x,y,25-4*abs(turn),28,"3d3948")
    oval(c,x,y,16-3*abs(turn),19,"aca8b5")
    for i in range(5):
        a = spin+i*math.tau/5
        line(c,((x,y),(x+13*math.cos(a),y+16*math.sin(a))),"625967",3)
    oval(c,x,y,5,6,"d3cbd4")


def kart(c, rigs, x, y, u, t, *, rival=False, action="drive", mouth=0, spin=0.):
    from motionqa import vehicle
    vehicle("Rocco" if rival else "Maximum", x, y, -122 if rival else -195, 156)
    # Bent knees, hips on visible bucket seats, and floorboard behind the sill.
    color = "ec874e" if rival else "d95893"
    ground = y-58
    rider_scale = .74
    turn = -.75 if action in ("shortcut","splash") else .26
    driver = "ROCCO" if rival else "DAD"
    oval(c,x+14,y+1,173 if rival else 222,13,"5d5662")
    box(c,x-115 if rival else x-188,y-96,261 if rival else 341,65,"302e3d",17)
    for sx in ((x-7,) if rival else (x-159,x-7)):
        box(c,sx,y-162,67,98,"383442",15)
        box(c,sx+7,y-154,54,78,"514859",12)
    box(c,x-65,y-89,203,26,"544a54",9)
    for wx in ((x-83 if rival else x-153),x+106):
        wheel(c,wx+25,y-47,.2,spin)
    if not rival:
        throwing = action == "throw"
        wind = (math.sin(math.pi/2*I.clamp(u/.65)) if u < .65
                else 1-I.clamp((u-.65)/.36))
        pose = A.merge(relaxed(.35),contact_frame="kart",reach={"l":(-.24,-.45),
                       "r":(.34-.64*wind,-.46-.30*wind) if throwing else (.21,-.46)})
        mom = actor(c,rigs,"MOM",x-132,ground,pose,t,u,"happy",seat=y-93,scale=rider_scale)
        bx,by = mom["hands"]["l"]
        box(c,bx-26,by-3,63,43,"663857",9)
        oval(c,bx+5,by,33,10,"ae6690")
        for j in range(3):
            balloon(c,bx-14+19*j,by-6-5*(j%2),12)
        I.glossy_ball(c,bx,by,10)
        if throwing and u < 1.01:
            hx,hy = mom["hands"]["r"]
            balloon(c,hx+9,hy-14,25)
            I.glossy_ball(c,hx,hy,10)
        elif throwing and u < 1.73:
            p = (u-1.01)/.72
            balloon(c,x-49+400*p,y-158-345*p*(1-p)-36*p,25)
        box(c,x-83,y-170,84,104,"654954",19)
        box(c,x-78,y-162,74,92,"aa7185",15)
        leo_pose = B.pointing_baby(1) if action in ("steer","shortcut") else B.baby_pose()
        actor(c,rigs,"LEO",x-41,y-84,A.merge(leo_pose,contact_frame="kart"),t,u,"smile",mode="sit",scale=rider_scale)
        line(c,((x-68,y-128),(x-46,y-103),(x-18,y-128)),"553d51",9)
        box(c,x-51,y-110,15,13,"cfb5bd",3)
    sx = x+32
    hub_x, hub_y = sx+57+turn*5, y-151
    left = (hub_x-29,hub_y-6)
    right = (hub_x+27,hub_y+3)
    h = HEIGHT[driver]*rider_scale
    pose = A.merge(relaxed(.36), contact_frame="kart", reach={
        "l": A.to_reach(sx,ground,h,left), "r": A.to_reach(sx,ground,h,right)})
    rig = actor(c,rigs,driver,sx,ground,pose,t,u,
                "shock" if rival and action == "splash" else "happy",
                seat=y-92,mouth=mouth,scale=rider_scale)
    lx,ly = rig["hands"]["l"]
    rx,ry = rig["hands"]["r"]
    wx,wy = (lx+rx)/2,(ly+ry)/2
    width = math.hypot(rx-lx,ry-ly)/2
    line(c,((sx+40,y-75),(wx,wy)),"302e3a",8)
    c.save()
    c.translate(wx,wy)
    c.rotate(math.atan2(ry-ly,rx-lx))
    I.ell(c,0,0,width,max(10,width*.47))
    c.set_source_rgb(*I.C("25232d"))
    c.set_line_width(7)
    c.stroke()
    line(c,((-width,0),(width,0)),"3e3946",5)
    oval(c,0,0,7,5,"766d7d")
    c.restore()
    for xh,yh in ((lx,ly),(rx,ry)):
        I.glossy_ball(c,xh,yh,10)
    # Show the shin and shoe in the open footwell. The lower sill hides the soles.
    poly(c,((sx+4,y-108),(sx+62,y-110),(sx+104,y-88),(sx+101,y-75),
            (sx+61,y-88),(sx+4,y-86)),"292838" if not rival else "c36536")
    oval(c,sx+104,y-81,19,8,"e9ded8")
    nose = x+156
    rear = x-122 if rival else x-195
    poly(c,((rear,y-88),(nose-43,y-78),(nose,y-69),(nose+4,y-42),
            (nose-12,y-29),(rear+6,y-29),(rear-8,y-48)),color)
    line(c,((rear+10,y-81),(nose-49,y-72),(nose-13,y-63)),"ffb693" if rival else "ff9cc6",6)
    box(c,rear,y-39,nose-rear,13,"3c3645",5)
    label(c,"CHAOS CREW" if rival else "MAXIMUM",x-12,y-55,13)
    box(c,nose-121,y-69,25,22,"f1e2c1",3)
    label(c,"7" if rival else "1",nose-109,y-53,15,"3d3141")
    for wx in (rear+49,nose-49):
        wheel(c,wx,y-32,turn if wx> x else 0, spin)
    if rival and action == "splash":
        hx,hy,radius = rig["head"]
        splash(c,hx-radius*.52,hy-radius*.45,u)
    return rig


def balloon(c,x,y,r):
    oval(c,x,y,r,r*.88,"dc508d")
    oval(c,x-r*.34,y-r*.31,r*.29,r*.12,"ff98ba")
    poly(c,((x-4,y+r*.83),(x+4,y+r*.83),(x+9,y+r*1.06),(x-6,y+r*1.06)),"f178a9")


def splash(c,x,y,u):
    impact = .40
    if u < impact:
        balloon(c,x-500*(impact-u),y-110*(impact-u),25)
        return
    p = min((u-impact)/.53,1)
    for i in range(10):
        oval(c,x-9+i%4*11,y+14+i*7+4*math.sin(i+u*8),2.5,5,"a0dae8")
    if p < 1:
        fingers = []
        for j in range(24):
            a = j*math.tau/24
            r = (26 if j%2 else 54+9*math.sin(j*2.7))*(.65+p*.6)
            fingers.append((x+math.cos(a)*r,y+math.sin(a)*r+17*p))
        poly(c,fingers,"9adbea")
    for j in range(19):
        a = j*2.4
        r = (35+4*j)*(p+.34)
        yj = y+math.sin(a)*r+min((u-impact)**2*90,110)
        if u < 1.9+j*.03:
            oval(c,x+math.cos(a)*r,yj,3+j%4,5+j%3,"b5edf6")
    poly(c,((x-52-29*p,y-10+39*p),(x-38-29*p,y-27+39*p),
            (x-38-29*p,y-10+39*p),(x-29-29*p,y+7+39*p)),"ee78ac")


def steer_travel(u):
    return 130*u


def track(c, shot, u, t, rigs):
    from ycore import speaking
    from motionqa import mark

    action = shot.action
    if action in ("podium","mia_left"):
        for x in (705,875,1045,1215,1385,1555,1725):
            line(c,((x,1082),(x,1027)),"615366",8)
        line(c,((565,1051),(1760,1015)),"dbad9c",8)
        for i, (x,h) in enumerate(((1120,100),(1300,152),(1480,80))):
            box(c,x-90,1116-h,180,h,("a384b4","d685ac","827fa3")[i],6)
            label(c,str((2,1,3)[i]),x,1146-h,33)
        actor(c,rigs,"MOM",1120,1016,A.clap(u,1),t,u,"happy")
        dad = face(t,u,A.cheer(u,1),"happy","happy",seed=7)
        rigs["DAD"] = B.chest_carrier(c,1300,964,dad,B.baby_pose(-1))
        actor(c,rigs,"ROCCO",1480,1036,A.arms_crossed(-1),t,u,"smile")
        rig = actor(c,rigs,"MIA",640,1160,A.merge(relaxed(1),look=(.74,.23),
                    reach={"r":(.23,-.44-.10*math.exp(-u)),"l":(-.21,-.52)}),t,u,"sad")
        B.vlog(c,*rig["hands"]["r"])
        return

    if action == "steer":
        for dash_x in range(412,2200,150):
            line(c,((dash_x,913),(dash_x+68,909)),"c0b7b0",4)
        mark(c,"track lane",(1012,913))
        c.save()
        c.translate(steer_travel(u),0)
        box(c,838,945,173,134,"563c51",23)
        box(c,845,950,157,124,"ae7287",20)
        line(c,((818,958),(818,1111)),"30685e",35)
        line(c,((1035,938),(1035,1111)),"262431",50)
        actor(c,rigs,"LEO",921,1037,A.merge(B.pointing_baby(1),contact_frame="kart",reach={
            "l":(-.22,-.16),"r":(.50,-.34)}),t,u,"angry",mode="sit")
        line(c,((890,994),(912,1022),(946,995)),"563b4c",8)
        box(c,905,1014,14,16,"e1c4bb",4)
        box(c,769,1035,311,50,"da6497",10)
        c.restore()
        return
    moving = action not in ("grid","rocco","challenge")
    if action == "corner":
        poly(c,((270,1100),(700,746),(1150,669),(1960,730),(2070,911),
                (1300,838),(1020,958),(855,1199)),"5d5a69")
        line(c,((400,1090),(800,807),(1140,748),(1512,742),(1950,813)),"ddcaaa",8)
        for dx in range(7):
            oval(c,1040+dx*72,942-dx*9,32,18,"363240")
            oval(c,1040+dx*72,940-dx*9,15,8,"6e6971")
        box(c,1200,638,174,47,"4b4254",5)
        label(c,"CORNER 2",1287,669,24)
        # Rocco follows the left-hand racing line around the bend.
        c.save()
        c.translate(1500-135*u,812-21*u)
        c.rotate(-.10-.22*min(u,1))
        c.scale(-.75,.75)
        # The kart text is drawn in the forward view elsewhere.
        oval(c,0,10,66,22,"3d3a46")
        box(c,-66,-29,130,55,"ec874e",18)
        box(c,-64,-35,32,20,"302e3d",5)
        box(c,35,-35,31,20,"302e3d",5)
        box(c,-64,19,32,20,"302e3d",5)
        box(c,35,19,31,20,"302e3d",5)
        I.glossy_ball(c,-11,-1,22)
        oval(c,27,0,12,18,"443949")
        for wx in (-47,49):
            oval(c,wx,29,12,7,"817987")
            a=math.hypot(135,21)*u/(.75*12)
            line(c,((wx-9*math.cos(a),29-5*math.sin(a)),
                    (wx+9*math.cos(a),29+5*math.sin(a))),"4f495b",2)
        c.restore()
        return
    for i in range(9):
        x=i*280-100
        line(c,((x,975),(x+84,970)),"aaa2aa",4)
    mark(c,"track lane", (180,975))
    if action == "shortcut":
        impact = .70
        p = max(0,u-impact)
        for i in range(11):
            dx = i-5
            speed = (45+abs(dx)*22)*(-1 if dx < 0 else 1)
            travel = p if abs(dx)<4 else 0
            x = 870+i*53+travel*speed
            y = 964-i*7-min(130,travel*310)*max(0,1-travel*.8)
            wheel(c,x,y, .5,travel*(8+i))
    if action == "grid":
        for i in range(3):
            x,y = 1040+216*i,831-8*i
            color = ("ad6748","8e6b8c","a6976a")[i]
            box(c,x-63,y-40,127,36,"353040",10)
            box(c,x-32,y-82,44,55,"494351",8)
            extra(c,i,x-3,y-20,133,A.merge(relaxed(.42),sit=True))
            box(c,x-64,y-34,132,28,color,9)
            for wx in (x-43,x+45):
                oval(c,wx,y-7,15,17,"302d37")
            box(c,x+34,y-34,20,16,"f3e2bd",2)
            label(c,str(8+i),x+44,y-22,12,"473645")

    if action == "finish":
        mark(c,"finish paint",(1480,878))
        for row in range(2):
            for j in range(9):
                x = 1480+15*j
                y = 878+31*j+16*row
                poly(c,((x,y),(x+29,y),(x+36,y+16),(x+6,y+16)),
                     "ede1d3" if (j+row)%2 else "3c3948")
        S.screen(c,1415,518,438,"MAXIMUM WINS","BY 1 SECOND",114)
    if action not in ("rocco","challenge","splash"):
        x = (1460+u*72) if action == "finish" else 963+(63*u if moving and action != "steer" else 0)
        p = max(0,u-.70)
        bump = 30*abs(math.sin(p*15))*math.exp(-4*p)
        y = 1095 - (min(u,2.65)*141+bump if action == "shortcut" else 0)
        kart(c,rigs,x,y,u,t,action=action,spin=(x-(1460 if action=="finish" else 963))/32)
    if action not in ("throw","shortcut","drive"):
        x = (1030+u*72) if action == "finish" else 1515+(u*54 if moving else 0)
        y = 1004 if action == "finish" else 1047
        kart(c,rigs,x,y,u,t,rival=True,action=action,mouth=speaking(shot,t),
             spin=(x-(1030 if action=="finish" else 1515))/32)


def hall(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    if action == "rescue":
        # The bin has tipped forward. The comic is within reach at the lip.
        c.save()
        c.translate(1282,1043)
        c.rotate(-.77)
        box(c,-53,-5,109,57,"514c62",11)
        oval(c,-56,24,14,28,"353146")
        c.restore()
        box(c,1253,1066,59,38,"f2bb84",4)
        label(c,"DIAPERS",1283,1096,9,"60415a")
        I.glossy_ball(c,1280,1079,8)
        I._face(c,CAST["LEO"],1280,1079,8,{"emo":"smile"},0)
        pickup = 1.16
        x = 1088+min(1,u/pickup)*67
        reach = {"l":(.20,-.04),"r":(.38,-.06-.17*I.clamp((u-pickup)*3))} if u >= pickup else None
        rig = actor(c,rigs,"LEO",x,F,B.baby_pose(1),t,u,"sad",mode="crawl",crawl_reach=reach,distance=x-1088)
        if u < pickup:
            S.comic(c,1229,1076,.34)
        else:
            held_comic(c,rig,.34,above=True,tilt=.86)
        return
    if action == "trash":
        box(c,1210,946,126,156,"514c62",13)
        oval(c,1273,948,71,20,"353146")
        S.comic(c,1246,948,.47)
        poly(c,((1251,917),(1302,911),(1343,926),(1288,931)),"f8d7a4")
        poly(c,((1288,931),(1343,926),(1343,965),(1288,973)),"b78b85")
        box(c,1251,917,73,47,"f2bb84",3)
        label(c,"DIAPERS",1296,955,10,"60415a")
        I.glossy_ball(c,1266,937,11)
        I._face(c,CAST["LEO"],1266,937,11,{"emo":"smile"},0)
        poly(c,((1211,952),(1250,972),(1333,954),(1333,975),(1213,979)),"686078")
        return
    if action != "busy":
        x = 1033
        mood = "smile" if action == "asks" else "sad"
        pose = A.merge(relaxed(1),look=(.80,-.15),reach={"r":(.24,-.48),"l":(-.19,-.60)})
        rig = actor(c,rigs,"MIA",x,F,pose,t,u,mood,mouth=speaking(shot,t))
        held_comic(c,rig,.49)
    if action in ("asks","busy"):
        pose = A.merge(A.talk(u,-1),reach={"r":(.24,-.53),"l":(-.28,-.57)})
        rig = actor(c,rigs,"DAD",1347,F,pose,t,u,"smile",mouth=speaking(shot,t))
        B.vlog(c,*rig["hands"]["r"])
    if action == "sketch":
        # Pencil held at the page edge with its tip on the cover.
        hx,hy = rigs["MIA"]["hands"]["l"]
        line(c,((hx-6,hy+3),(hx+23,hy+12)), "dfbb8a",4)


def bedside(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    if action != "leo_listens":
        pose = A.merge(relaxed(1),look=(.78,-.13 if action == "lucky" else .18),
                       reach={"l":(-.21,-.42),"r":(.24,-.44)})
        rig = actor(c,rigs,"MIA",1035,F,pose,t,u,"sad",seat=1008,mouth=speaking(shot,t))
        held_comic(c,rig,.38)
    actor(c,rigs,"LEO",1315,978,A.merge(B.baby_pose(-1),look=(-.83,-.24)),
          t,u,"sad",mode="sit")
    S.crib_rail(c)


def chat(c, u):
    box(c,1497,816,365,202,"342944",13)
    box(c,1507,825,345,182,"544468",8)
    for j, (words,color) in enumerate((("Who drew this?","f2d5ee"),
               ("More Super Leo!","b6e6d3"),("Mia made it!","f6dc99"))):
        p = I.clamp((u-j*.30)*4)
        if p:
            y = 874+48*j+15*(1-p)
            oval(c,1536,y-9,9,9,color)
            label(c,words,1682,y,28,color)
    for x in (1506,1840):
        box(c,x,1015,12,79,"59425b",3)


def replay(c,u,cut):
    box(c,1510,815,351,194,"352a45",12)
    box(c,1520,825,331,174,"594668",7)
    box(c,1628,841,100,111,"966a58",9)
    S.comic(c,1679,896,.52)
    box(c,1545,966,279,5,"aca0b2",2)
    box(c,1545,966,166+14*u if not cut else 166,5,"e79abb",2)
    label(c,"PAUSED" if cut else "REPLAY",1678,949,17)
    for x in (1520,1835):
        box(c,x,1007,11,90,"53445a",3)


def cardboard_battle(c, rigs, t, u):
    for i,(start,ground,scale) in enumerate(((690,1050,.84),(1685,1088,.9),
                                            (804,1140,1.),(1500,1163,1.03),
                                            (535,1195,1.08),(1795,1198,1.08))):
        d = 1 if start < 1120 else -1
        x = start+d*min(88,u*46)
        h = (195+39*(i%3))*scale
        pose = A.merge(I.run(min(88,u*46)/(.47*h),view="three_quarter",facing=d),
                       reach={"l":(-.31,-.62),"r":(.31,-.63)},emo="happy")
        rig = I.draw_char(c,EXTRAS[i%len(EXTRAS)],x,ground,h,pose)
        hx,hy,r = rig["head"]
        box(c,hx-r*.98,hy-r*1.2,1.96*r,r*.40,"b87f56",3)
        box(c,hx-r*.84,hy-r*1.4,1.68*r,r*.27,"dbac78",4)
        poly(c,((x-h*.13,ground-h*.63),(x+h*.13,ground-h*.61),
                (x+h*.10,ground-h*.36),(x-h*.12,ground-h*.35)),"bd8a64")
        shield = rig["hands"]["l" if d > 0 else "r"]
        sx,sy = shield
        poly(c,((sx-23,sy-31),(sx+24,sy-31),(sx+21,sy+11),
                (sx,sy+27),(sx-20,sy+11)),"dfb785")
        line(c,((sx-15,sy-17),(sx+16,sy-17)), "ab7154",4)
        wx,wy = rig["hands"]["r" if d > 0 else "l"]
        tip = (wx+d*(29+12*math.sin(u*5+i)),wy-54)
        line(c,((wx,wy+9),tip),"a66d4e",13)
        line(c,((wx,wy),tip),"e4bd87",8)
        line(c,((wx-12,wy-5),(wx+14,wy+6)),"ad7552",6)
        I.glossy_ball(c,wx,wy,8)
    rig = actor(c,rigs,"DAD",1960,1184,A.merge(relaxed(-1),reach={
        "l":(-.34,-.70),"r":(.22,-.52)}),t,u,"smile",scale=.91)
    B.vlog(c,*rig["hands"]["l"])


def castle(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    if action == "battle":
        cardboard_battle(c,rigs,t,u)
        return
    mounted = action in ("lens","chat","mia_win","replay","cut") or (action == "tape" and u >= 1.15)
    if mounted:
        S.comic(c,1132,1003,.66)
        for y in (947,1052):
            poly(c,((1107,y-3),(1156,y+1),(1155,y+12),(1106,y+9)),"edcba2")
    if action not in ("mia_win","replay","cut"):
        tripod(c,1370,1125,167)
    if action in ("approach","tape","lens"):
        x = 904+min(u,2.65)*58 if action == "approach" else 1052+12*min(u,1.15)
        pose = A.merge(B.baby_pose(1),look=(.8,-.6))
        crawl_reach = None
        if action == "tape":
            press = .5-.5*math.cos(math.pi*min(u/1.15,1))
            hand = (x+32+26*press,F-9-40*press)
            crawl_reach = B.reach(pose,"LEO",x,F,l=(x+29,F-6),r=hand)["reach"]
            if not mounted:
                hx,hy = hand
                S.comic(c,hx+11,hy-51,.66)
                box(c,hx-15,hy-104,30,7,"e3bd98",2)
        if action == "lens":
            x = 1022
            crawl_reach = {"l":(.20,-.05),"r":(.34,-.05)}
        if action == "approach":
            crawl_reach = {"r":(.41,-.09)}
        rig = actor(c,rigs,"LEO",x,F,pose,t,u,"smile",mode="crawl",crawl_reach=crawl_reach,distance=x-(904 if action=="approach" else 1052) if action!="lens" else 0.)
        if action == "approach":
            held_comic(c,rig,.39,above=True,tilt=.79)
    if action in ("chat","mia_win"):
        chat(c,u if action == "chat" else 2+u)
    if action in ("replay","cut"):
        replay(c,u,action == "cut")
    if action in ("mia_win","replay","cut"):
        reach = {"l":(-.19,-.58),"r":(.22,-.53)}
        mood = "sad" if action == "cut" and u > .60 else "smile"
        actor(c,rigs,"MIA",1230,F,A.merge(relaxed(1),reach=reach,look=(.73,.03)),
              t,u,mood)
    if action in ("replay","cut"):
        pose = A.merge(relaxed(.60),look=(.86,-.1),reach={"l":(-.22,-.54),"r":(.32,-.57)})
        actor(c,rigs,"DAD",1396,F,pose,t,u,"neutral",mouth=speaking(shot,t))


def island_scene(c, shot, u, t, rigs):
    action = shot.action
    if action == "winner":
        for i,(x,y,h) in enumerate(((1135,1018,236),(1339,1007,225),(1232,1030,153))):
            pose = A.merge(A.cheer(u+i*.21,1 if i==0 else -1),emo="happy",mouth=.75,
                           reach={"l":(-.34,-.78),"r":(.34,-.79)})
            rig = extra(c,i,x,y,h,pose)
            if i == 1:
                hx,hy = rig["hands"]["r"]
                gold_key(c,hx+32,hy-10,.91,-.19+.12*math.sin(u*5))
                I.sparkles(c,hx+47,hy-16,u%1,n=4,spread=43)
                I.glossy_ball(c,hx,hy,9)
    elif action == "staff":
        for row in range(4):
            for column in range(10):
                x,y = 782+102*column+row*13,846+row*42
                h = 83+row*9
                rig = I.draw_char(c,EXTRAS[(column+row)%len(EXTRAS)],x,y,h,
                                  A.merge(relaxed(.15*(column%3-1)),emo="smile"))
                hx,hy,r = rig["head"]
                c.arc(hx,hy,r*.92,math.pi*1.05,math.pi*1.98)
                c.set_source_rgb(*I.C("d7c3a9"))
                c.set_line_width(2)
                c.stroke()
                oval(c,hx+r*.88,hy,3,5,"60546b")
                line(c,((hx+r*.88,hy),(hx+r*.64,hy+7),(hx+r*.30,hy+7)),"d7c3a9",2)
                box(c,x-6,y-36,12,7,"eadaa8",1)
    else:
        prize = action == "prize"
        x = 1120-u*(25 if prize else 52)
        y = (712 if prize else 515)+8*math.sin(u*2.7)
        K.helicopter(c,x,y,.95 if prize else .46,rotor_t=u+.18,door_open=prize)
        if prize:
            p = I.clamp((u-.59)/.40)
            c.save()
            c.translate(x,y)
            c.scale(.97,.97)
            pose = A.merge(relaxed(1),reach={"l":(-.24,-.58),
                           "r":(.25+.16*p,-.58+.32*p)})
            rig = B.chest_carrier(c,-23,0,face(t,u,pose,"happy","happy"),
                                 B.baby_pose(1,"happy"))
            kx,ky = rig["hands"]["r"]
            if u < .99:
                gold_key(c,kx+34,ky-5,.87,-.23)
                I.glossy_ball(c,kx,ky,12)
            else:
                flight = u-.99
                gold_key(c,148+301*flight,-96+26*flight+185*flight**2,
                         1.04,-.2+2*flight)
            c.restore()
    for i in range(5):
        wake_x = 650+i*288+(u*80+i*46)%300
        wake_y = 1047+i%2*67
        line(c,((wake_x,wake_y),(wake_x+39,wake_y-3),(wake_x+65,wake_y-10)),"c4f0df",4)


def monitors(c, shot, u, t, rigs):
    for n in range(6):
        x,y = 791+310*(n%3),577+205*(n//3)
        oval(c,x+19,y+20,5,5,"ff6b82" if int(u*2+n)%3 else "9b5268")
        label(c,"REC",x+46,y+24,15)
        box(c,x+10,y+39+(u*46+n*16)%112,275,3,"8991a0",1)


def laundry(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    # A little cool falloff across the laundry while the open door spills warm light.
    shade = cairo.LinearGradient(670,0,1710,0)
    shade.add_color_stop_rgba(0,.08,.10,.24,.35)
    shade.add_color_stop_rgba(1,.15,.12,.25,.12)
    c.set_source(shade)
    c.paint()
    opening = I.clamp(u/.87) if action == "entry" else 1
    if action in ("entry","five","mask"):
        edge = 1628-84*opening
        poly(c,((edge,1097),(1623,1097),(1623+107*opening,1215),
                (edge-159*opening,1215)),"b8a0a3")
        box(c,1498,711,130,386,"514960",4)
        poly(c,((1499,711),(edge,711+31*opening),(edge,1097-10*opening),
                (1499,1097)),"9e8296")
        oval(c,edge-10,908,5,5,"e0b285")
    lift = 1.0 if action in ("cry","entry","five") else (
        1-.63*I.clamp(u/.95) if action == "wipe" else .12)
    mood = "smile" if action == "mask" else "cry" if action == "cry" else "sad"
    shake = 3*math.sin(u*19)+1.2*math.sin(u*31) if action == "cry" else 0
    x_mom = 1275
    pose = A.merge(relaxed(.16),head_x=shake/HEIGHT["MOM"],look=(.55,.36 if action != "mask" else -.08),
                   head_y=shake*.005,shrug=shake*.005,
                   reach={"l":(-.16-.02*lift,-.41-.33*lift),
                          "r":(.17+.02*lift,-.42-.31*lift)})
    mom = actor(c,rigs,"MOM",x_mom,F,pose,t,u,mood,seat=1007,mouth=0)
    lx,ly = mom["hands"]["l"]
    rx,ry = mom["hands"]["r"]
    hx,hy,r = mom["head"]
    edge = hy+r*.21 if lift > .92 else min(ly,ry)-14-29*lift
    edge = max(edge,min(ly,ry)-81)
    poly(c,((lx-12,ly-7),(hx-28,edge),(hx+36,edge+2),(rx+13,ry-5),
            (rx+17,ry+52),(lx-17,ly+55)),"dac4d5")
    for i in range(3):
        xx = lx+4+i*(rx-lx)/3
        line(c,((xx,ly+18),(xx-3,ly+45)),"b49ab6",3)
    for hand in (mom["hands"]["l"],mom["hands"]["r"]):
        I.glossy_ball(c,*hand,11)
    if action in ("entry","five","mask") and opening > .45:
        pose = A.merge(A.talk(u,-1),reach={"r":(.21,-.55),"l":(-.24,-.52)})
        rig = actor(c,rigs,"TOM",1570,F,pose,t,u,"neutral",mouth=speaking(shot,t))
        x,y = rig["hands"]["l"]
        box(c,x-22,y-45,59,69,"42374c",6)
        box(c,x-17,y-40,49,54,"8497a6",4)
        for i in range(3):
            line(c,((x-10,y-28+i*12),(x+17,y-28+i*12)),"becbd2",2)
    if action == "cry":
        actor(c,rigs,"LEO",1048+min(u,1.8)*56,1111,B.baby_pose(1),t,u,"sad",mode="crawl",distance=min(u,1.8)*56)


SCENES = {
    "mall": mall, "pit": pit, "track": track, "hall": hall,
    "nursery_b": bedside, "castle_day": castle, "castle_night": castle,
    "island_b": island_scene, "surveillance": monitors, "laundry_b": laundry,
}


def play(c, shot, u, t, rigs):
    SCENES[shot.stage](c, shot, u, t, rigs)
