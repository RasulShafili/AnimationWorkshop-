"""Line-relative staging for the mall, race, Mia, castle and island chapters."""
from functools import lru_cache
import math
import random

import cairo

import autoqa as QA

import storyboard as B
import ysets as S
import v2b_sets as V
import v2b_track as Race
from ysets import box, label, line, oval, poly
from ycast import A, CAST, HEIGHT, I, K, mark_stance, relaxed, traveled_run
from ysh_a import beat, face

F = S.FLOOR


def register(r):
    def cuts(lid, stage, *entries):
        r.cut(lid, [beat(stage, *entry) for entry in entries])

    cuts("c05_n1", "mall", ((1190,695,1.04),"mall_open","wide"),
         ((1045,858,2.28),"arrival"), ((1635,677,1.58),"mall_venue","wide"))
    r.cut("c05_n2", [beat("mall", camera, action, "wide")
        for camera, action in (
            ((1110,884,2.70),"point_fountain"), ((785,924,2.40),"fountain"),
            ((1135,884,2.70),"point_teddy"), ((1580,892,2.12),"teddy"),
            ((1110,884,2.70),"point_elevator"), ((1182,540,2.22),"elevator"),
            ((1190,815,1.30),"found"))], min_seconds=1.5)
    cuts("c05_dad3", "mall", ((1150,790,1.20),"genius","medium",True))
    cuts("c05_n3", "pit", ((1210,777,1.19),"dive","wide"),
         ((1375,920,1.95),"lost","wide"), ((915,1015,2.55),"watch","wide"),
         ((1020,1034,3.5),"crawl_pit","wide"), ((890,1045,5.1),"key","wide"))
    cuts("c06_n1", "track", ((1200,874,1.18),"grid","wide"), ((1560,865,2.70),"rocco"))
    cuts("c06_rocco1", "track", ((1528,837,2.29),"challenge","medium",True))
    r.cut("c06_n2", [beat("track", camera, action, "wide")
        for camera, action in (
            ((1100,929,1.66),"drive"), ((1250,682,1.12),"corner"),
            ((1005,923,3.9),"steer"), ((1094,861,1.13),"shortcut"),
            ((1205,895,1.55),"throw"), ((1435,870,2.52),"splash"),
            ((1495,829,1.15),"finish"))], cues=[
                ("rocco always",.28), ("you point right",.46,-.39),
                ("dad cuts",.54), ("mom hits",.64),
                (None,.76), ("maximum wins",.85)])
    cuts("c06_n3", "track", ((1320,851,1.51),"podium"),
         ((700,987,2.63),"mia_left"))
    cuts("c07_n1", "hall", ((1190,758,1.33),"wait"),
         ((1040,984,3.2),"sketch"))
    cuts("c07_mia1", "hall", ((883,915,2.68),"asks","medium",True))
    cuts("c07_dad4", "hall", ((1387,868,2.2),"busy","medium",True))
    r.cut("c07_n2", [
        beat("hall",(1250,983,2.6),"trash","wide"),
        beat("hall",(1136,1033,4.6),"rescue","wide"),
        beat("nursery_b",(1255,934,1.69),"bedside"),
        beat("nursery_b",(1270,929,2.3),"bedside"),
    ])
    cuts("c07_mia2", "nursery_b", ((1135,923,2.40),"lucky","medium",True))
    cuts("c07_n3", "nursery_b", ((1240,948,2.25),"leo_listens","wide"),
         ((1117,930,3.38),"mia_listens"))
    r.cut("c08_n1", [
        beat("castle_day",(1220,853,1.32),"battle","wide"),
        beat("castle_day",(901,901,2.08),"catapult","wide"),
        beat("castle_night",(1130,970,2.24),"approach","wide"),
        beat("castle_night",(1152,1005,3.32),"tape","wide"),
    ], cues=[("the next challenge",.27),("at night",.49),("and tape",.65)])
    r.cut("c08_n2", [
        beat("castle_day",(1445,877,2.0),"chat","wide"),
        beat("castle_day",(1440,923,1.95),"mia_win"),
        beat("castle_day",(1425,878,2.03),"replay"),
    ])
    cuts("c08_dad5", "castle_day", ((1430,883,1.90),"cut","medium",True))
    r.cut("c09_n1", [
        beat("island_b",(1220,570,1.10),"prize","wide"),
        beat("giveaway_beach",(1230,926,2.38),"winner","wide"),
        beat("giveaway_beach",(1240,906,1.74),"staff","wide"),
        beat("surveillance",(1244,780,1.85),"monitors","wide"),
    ], cues=[("a billion",.42),("forty staff",.57),("a camera",.72)])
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
        K.door(c, x, F, "57506b", glass=True)
        box(c, x-64, 722, 127, 29, "9a809b", 5)
    for y in (945, 969):
        line(c, ((0,y),(1160,y)), "8c7394", 4)
    for x, title in ((790,"ISLAND GIVEAWAY"), (1592,"CHAOS CREW")):
        box(c,x,611,146,175,"322b42",7)
        box(c,x+7,618,132,160,"9b6787",3)
        oval(c,x+96,655,18,18,"f3c498")
        poly(c,((x+7,737),(x+57,668),(x+104,737)),"654d73")
        poly(c,((x+66,737),(x+109,685),(x+139,737)),"805b80")
        label(c,title,x+73,759,11)
    for x in (697,1728):
        K.plant(c,x,F,.86)
    for x in (574,914,1472,1798):
        box(c,x,540,119,14,"d2b2ae",4)
        K.halo(c,x+60,557,110,140,"e9c4a3",.16)
    for x in range(120,2300,197):
        line(c,((x,F),(1190+(x-1190)*1.73,S.H)),"726080",3)


def plush(c,x,y,r,color):
    oval(c,x,y+r*.94,r*.85,r,color)
    for d in (-1,1):
        oval(c,x+d*r*.66,y-r*.63,r*.35,r*.35,color)
        oval(c,x+d*r*.64,y+r*1.44,r*.41,r*.41,color)
    oval(c,x,y,r,r*.89,color)
    oval(c,x,y+r*.26,r*.45,r*.29,"edc4ac")
    for d in (-1,1):
        oval(c,x+d*r*.34,y-r*.12,2,2,"534559")
    oval(c,x,y+r*.16,3,2,"755565")


def nursery(c):
    K.draw_set(c,"bedroom","night")
    K.halo(c,1562,895,545,406,"ffbf80",.48)
    K.table(c,1525,970,175,F,"8e6473")
    line(c,((1610,963),(1610,800)),"ad817c",9)
    oval(c,1610,961,33,7,"af8581")
    poly(c,((1565,823),(1584,756),(1636,756),(1658,823)),"f2c487")
    oval(c,1612,823,44,8,"ffc890")
    K.window(c,1123,602,303,164,"night",trim="6a587b")
    oval(c,1351,717,16,16,"ffe6bb")
    oval(c,1357,712,14,14,"2a3255")
    oval(c,1262,1075,384,57,"8a648d")
    oval(c,1262,1075,344,44,"b088aa")
    for x,sign in ((1112,1),(1436,-1)):
        poly(c,((x,583),(x+sign*65,583),(x+sign*45,686),
                (x+sign*63,807),(x-sign*18,813),(x-sign*12,684)),"887199")
        for i in range(4):
            dx=sign*(7+i*13)
            line(c,((x+dx,592),(x+dx*.55,680),(x+dx*.85,797)),"a18aac",3)
        line(c,((x-sign*10,688),(x+sign*43,682)),"e2b58e",6)
    line(c,((1100,585),(1455,585)),"c6a3b1",6)
    for i,(x,y) in enumerate(((824,698),(908,711),(1515,672))):
        box(c,x,y,58,69,"a87d91",5)
        box(c,x+5,y+5,48,59,"d1b0b9",3)
        oval(c,x+29,y+31,14,14,("e3ad7b","c598b2","b0c7ac")[i])
        oval(c,x+26,y+27,11,11,"d1b0b9")
        oval(c,x+40,y+44,3,3,"f6d6ac")
    box(c,751,958,219,132,"735a79",8)
    box(c,743,949,234,15,"b38ca2",5)
    for j in range(3):
        box(c,765,969+j*36,191,29,"9b748d",5)
        oval(c,859,983+j*36,14,4,"dfba97")
    box(c,1720,759,203,335,"75627f",9)
    for j in range(3):
        y=831+j*101
        box(c,1733,y-55,178,68,"584c70",6)
        for k in range(5):
            box(c,1742+k*16,y-32-k%3*8,13,39+k%3*8,
                ("ba8d9d","b4a0b6","a5af89")[k%3],2)
        plush(c,1871,y-19,17,("d3a084","b395b9","aabb95")[j])
        box(c,1713,y+9,218,13,"ab829b",4)
    plush(c,763,925,24,"cb9e8e")
    plush(c,1528,1058,19,"d1af87")
    K.seat(c,1035,1042,F,142,"9c76a6")
    S.cot(c,1167,967,347,F,"bc9ebe")
    line(c,((1456,955),(1456,754),(1350,742),(1322,742)),"af8cac",6)
    line(c,((1258,766),(1322,746),(1384,766)),"e1a9bc",4)
    for i,(x,y) in enumerate(((1258,810),(1322,833),(1384,801))):
        line(c,((x,765),(x,y-10)),"caabc2",2)
        oval(c,x,y,13,10,("f3c395","d39dbb","aed2c3")[i])
        oval(c,x+5,y-6,8,8,("c38392","f2d09d","788daa")[i])
    for i in range(3):
        box(c,1508+i*27,1055-i*6,25,26,("b98097","e3b184","829aab")[i],4)


def castle_set(c):
    S.castle(c, counter=False)
    for x,d,color in ((826,1,"ae6486"),(1443,-1,"698f83")):
        line(c,((x,706),(x,513)),"7b5264",7)
        poly(c,((x,521),(x+96*d,536),(x+68*d,554),(x+96*d,576),(x,568)),color)
        line(c,((x,523),(x+89*d,537)),"e6b9aa",3)
    for x in (564,1483):
        for y in range(839,1065,52):
            line(c,((x,y),(x+66,y+9),(x+146,y)),"cea27a",3)
    for x in (455,1767):
        box(c,x,902,145,189,"6e596b",5)
        box(c,x+9,912,127,167,"987083",4)
        for y in (947,1025):
            line(c,((x+17,y),(x+128,y)),"c99daa",5)
    for x,y in ((671,1097),(1611,1107),(1810,1162)):
        oval(c,x,y,51,10,"89718b")
        for i in range(4):
            oval(c,x-29+i*19,y-6-(i%2)*10,13,12,"dfcfbb")


def castle_night(c):
    castle_set(c)
    c.set_source_rgba(.035,.045,.15,.76)
    c.paint()
    K.halo(c,1130,1000,260,207,"e4b293",.34)


def island(c):
    S.island(c, helicopter=False)
    for x,y,scale in ((678,939,.62),(1551,1066,.87),(1920,927,.76)):
        c.save()
        c.translate(x,y)
        c.scale(scale,scale)
        poly(c,((-72,7),(59,7),(85,-7),(-89,-7)),"f0e5d9")
        line(c,((0,-8),(0,-81)),"69657a",4)
        poly(c,((4,-77),(49,-14),(4,-14)),"fff1cb")
        poly(c,((-4,-62),(-51,-14),(-4,-14)),"e59da6")
        line(c,((-79,14),(-11,15),(54,10)),"c1eee2",4)
        c.restore()
    box(c,1404,833,72,47,"e7ba9d",4)
    poly(c,((1396,837),(1439,805),(1484,837)),"a66562")
    for x in (1416,1444):
        box(c,x,846,14,22,"7a7885",2)
    for x in (1283,1323,1497):
        oval(c,x,879,29,10,"729c6c")


def giveaway_beach(c):
    K.gradient(c,0,0,S.W,S.H,"8cdbef","e3f5da")
    oval(c,1800,435,86,86,"fff1b5")
    for x,y in ((532,497),(1020,420),(1504,500)):
        for j in range(4):
            oval(c,x+j*48,y-j%2*16,72,19,"e9f5e9")
    box(c,0,675,S.W,675,"69bcc9",0)
    for j in range(13):
        x= j*213
        line(c,((x,716+j%3*31),(x+86,713+j%3*31),(x+149,716+j%3*31)),"b7e4e1",4)
    poly(c,((0,919),(620,839),(1260,804),(1760,821),(2400,899),(2400,1350),(0,1350)),"eac88f")
    line(c,((0,915),(620,837),(1260,799),(1760,817),(2400,896)),"eaf2ce",12)
    for x,y,d in ((656,1000,1),(1776,1024,-1),(1972,902,-1)):
        line(c,((x,y),(x+44*d,y-143),(x+92*d,y-250)),"95744f",25)
        for j in range(5):
            a=math.pi*(.98+j*.30)
            tx,ty=x+92*d+105*math.cos(a),y-238+47*math.sin(a)
            poly(c,((x+92*d,y-250),(tx,ty-20),(tx+52,ty+5),
                    (x+92*d,y-236)),("4e9c74","73ad6d")[j%2])
    for i in range(83):
        oval(c,(i*197)%2400,907+i*43%400,2+i%5,2,"cbaa79")
    for x in (912,1544):
        box(c,x,913,12,170,"a78361",3)
        poly(c,((x+6,915),(x+118,935),(x+92,965),(x+6,949)),"dd836b")
        label(c,"ISLAND",x+55,942,13,"fff3d6")


def laundry_set(c):
    S.laundry(c,counter=False)
    for x,y in ((863,807),(1113,807),(1692,1088)):
        poly(c,((x-54,y-45),(x+54,y-45),(x+41,y),(x-41,y)),"a68395")
        oval(c,x,y-45,54,9,"71576f")
        for i in range(6):
            dx=x-38+i*15
            line(c,((dx,y-31),(dx*.81+x*.19,y-8)),"d2b0b8",4)
        oval(c,x-20,y-49,25,9,"d0c3dc")
        oval(c,x+21,y-48,23,7,"b0c9c8")
    box(c,706,627,410,17,"8c7796",3)
    for i in range(6):
        x=743+i*55
        for j in range(3):
            box(c,x,618-10*j,50,11,("b8b9ce","c9a9c2","eed3ce")[(i+j)%3],4)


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
    "mall": V.mall, "pit": V.pit, "track": lambda c: None, "hall": hallway,
    "nursery_b": nursery, "castle_day": castle_set, "castle_night": castle_night,
    "island_b": island, "giveaway_beach": giveaway_beach, "surveillance": surveillance, "laundry_b": laundry_set,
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
    car_x, car_y = 1089, 605
    line(c,((1110,304),(1110,821),(1255,821),(1255,304)),"a49bb9",8)
    for dx in (51,135):
        line(c,((car_x+dx,305),(car_x+dx,car_y)), "393a51", 5)
    box(c,car_x,car_y,186,179,"b9acbd",8)
    box(c,car_x+9,car_y+17,168,133,"61778f",4)
    poly(c,((1100,676),(1253,623),(1262,634),(1100,693)),"829aae")
    line(c,((1182,625),(1182,753)),"c0c6cc",4)
    box(c,car_x-4,car_y-3,194,14,"a3a1ba",4)
    if action == "mall_venue":
        box(c,1471,503,358,54,"443855",8)
        label(c,"HIDE & SEEK",1650,526,14,"f4d0c3")
        label(c,"$1,000,000",1650,550,23,"fff0d4")
        return
    if action == "elevator":
        c.save()
        c.translate(1102,car_y-7)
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
        extra(c,0,767,1030-13*math.sin(math.pi*I.clamp(u/.75)),178,A.merge(A.crouch(1),reach={"l":(-.21,-.48),"r":(.24,-.50)}))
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
        sink = I.clamp(u*.83-index*.11) if action == "dive" else 1
        if action == "dive":
            y -= (1-sink)**2*83
        x += 32*math.sin(u*1.9+index)*(sink if action=="dive" else 1)
        ground = y + sink*dy + .60*h
        c.save()
        c.rectangle(x-160,y-240,320,290)
        c.clip()
        stroke = math.sin(u*6+index)
        pose = A.merge(relaxed(-1 if index%2 else 1),emo="shock",
                       reach={"l":(-.26-.20*stroke,-.47+.11*stroke),
                              "r":(.26-.20*stroke,-.47-.11*stroke)})
        extra(c,index,x,ground,h,pose)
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
    vehicle("Rocco" if rival else "Maximum", x, y, -130 if rival else -226, 167, height=253)
    # Bent knees, hips on visible bucket seats, and floorboard behind the sill.
    color = "ec874e" if rival else "d95893"
    ground = y-29
    rider_scale = .62
    turn = .52 if action == "shortcut" else .16
    driver = "ROCCO" if rival else "DAD"
    oval(c,x+14,y+1,173 if rival else 222,13,"5d5662")
    box(c,x-115 if rival else x-188,y-96,261 if rival else 341,65,"302e3d",17)
    for sx in ((x+4,) if rival else (x-169,x+5)):
        box(c,sx,y-162,67,98,"383442",15)
        box(c,sx+7,y-154,54,78,"514859",12)
    box(c,x-65,y-89,203,26,"544a54",9)
    for wx in ((x-83 if rival else x-153),x+106):
        wheel(c,wx+25,y-47,.2,spin)
    if not rival:
        throwing = action == "throw"
        wind = (math.sin(math.pi/2*I.clamp(u/.56)) if u < .56
                else 1-I.clamp((u-.56)/.28))
        follow = math.sin(math.pi*I.clamp((u-.73)/.49))
        pose = A.merge(relaxed(.35),helmet=True,contact_frame="kart",reach={"l":(-.24,-.45),
                       "r":(.30-.73*wind+.18*follow,-.48-.23*wind-.09*follow) if throwing else (.21,-.46)})
        mom = actor(c,rigs,"MOM",x-138,ground,pose,t,u,"happy",seat=y-75,scale=rider_scale)
        bx,by = mom["hands"]["l"]
        box(c,bx-26,by-3,63,43,"663857",9)
        oval(c,bx+5,by,33,10,"ae6690")
        for j in range(3):
            balloon(c,bx-14+19*j,by-6-5*(j%2),12)
        I.glossy_ball(c,bx,by,10)
        if throwing and u < .91:
            hx,hy = mom["hands"]["r"]
            balloon(c,hx+9,hy-14,21)
            I.glossy_ball(c,hx,hy,10)
        box(c,x-83,y-170,84,104,"654954",19)
        box(c,x-78,y-162,74,92,"aa7185",15)
        leo_pose = B.pointing_baby(1) if action in ("steer","shortcut") else B.baby_pose()
        actor(c,rigs,"LEO",x-41,y-78,A.merge(leo_pose,contact_frame="kart"),t,u,"smile",mode="sit",scale=rider_scale)
        line(c,((x-59,y-109),(x-43,y-85),(x-22,y-109)),"553d51",6)
        box(c,x-49,y-92,13,11,"cfb5bd",3)
    sx = x+32
    hub_x, hub_y = sx+57+turn*5, y-129
    left = (hub_x-29,hub_y-6)
    right = (hub_x+27,hub_y+3)
    h = HEIGHT[driver]*rider_scale
    pose = A.merge(relaxed(.36), helmet=True, contact_frame="kart", reach={
        "l": A.to_reach(sx,ground,h,left), "r": A.to_reach(sx,ground,h,right)})
    rig = actor(c,rigs,driver,sx,ground,pose,t,u,
                "shock" if rival and action == "splash" else "happy",
                seat=y-75,mouth=mouth,scale=rider_scale)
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
    nose = x+156
    rear = x-122 if rival else x-195
    poly(c,((rear,y-88),(nose-43,y-78),(nose,y-69),(nose+4,y-42),
            (nose-12,y-29),(rear+6,y-29),(rear-8,y-48)),color)
    line(c,((rear+10,y-81),(nose-49,y-72),(nose-13,y-63)),"ffb693" if rival else "ff9cc6",6)
    box(c,rear-10,y-40,nose-rear+23,13,"282f3c",6)
    box(c,rear+12,y-63,nose-rear-29,18,"77415e" if not rival else "a65c40",7)
    line(c,((rear-8,y-36),(rear-17,y-45),(rear-16,y-65),(rear+9,y-72)), "c9bac1",5)
    line(c,((nose-11,y-41),(nose+18,y-43),(nose+18,y-56),(nose+2,y-62)), "d1c0c0",5)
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
    impact = 0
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


def race_pan(shot, u):
    if shot.action in {"drive","steer","throw","splash"}:
        return Race.TRACKING_SPEED*u*.91
    return 0


def bounce(u):
    return 2.4*math.sin(17*u)+1.2*math.sin(29*u)


def track(c, shot, u, t, rigs):
    from ycore import speaking
    from motionqa import mark

    action = shot.action
    progress = I.clamp(u / max(shot.duration-1/30, .01))
    pan = race_pan(shot,u)
    if action == "corner":
        Race.corner(c,progress)
        return
    line_visible = action in {"grid","finish","podium"}
    Race.straight(c,pan,line_visible=line_visible,
                  result=action=="podium" or (action=="finish" and u>=1.35),
                  lights=min(u,1.17) if action=="grid" else None)
    if line_visible:
        mark(c,"finish paint",(Race.FINISH,795))
    mark(c,"track lane",(1422,978))
    if action in ("podium","mia_left"):
        K.gradient(c,0,978,2400,422,"746679","5d536c")
        if action == "mia_left":
            for y in range(945,1120,22):
                line(c,((355,y),(1045,y-23)),"69717c",2)
            for x in range(360,1065,24):
                line(c,((x,948),(x-24,1119)),"67717b",2)
            for x in (409,895):
                line(c,((x,1122),(x,937)),"4e5765",12)
            line(c,((344,955),(1069,935)),"aba6ad",8)
            oval(c,652,1158,71,12,"4a465b")
            rig = actor(c,rigs,"MIA",650,1158,A.merge(relaxed(1),look=(.74,.23),
                        reach={"r":(.25,-.41),"l":(-.21,-.52)}),t,u,"sad")
            B.vlog(c,*rig["hands"]["r"],on=False)
            return
        for i,(x,h) in enumerate(((1120,100),(1300,152),(1480,80))):
            box(c,x-89,1116-h,178,h,("a384b4","d685ac","827fa3")[i],6)
            box(c,x-89,1116-h,178,13,"e1b5c8",4)
            label(c,str((2,1,3)[i]),x,1146-h,33)
        actor(c,rigs,"MOM",1120,1016,A.clap(u,1),t,u,"happy")
        dad = face(t,u,A.cheer(u,1),"happy","happy",seed=7)
        rigs["DAD"] = B.chest_carrier(c,1300,964,dad,B.baby_pose(-1))
        actor(c,rigs,"ROCCO",1480,1036,A.arms_crossed(-1),t,u,"smile")
        return

    if action == "finish":
        # Both nose tips reach the same world stripe, one second apart.
        winner = Race.FINISH-160+Race.SPEED*(u-.35)
        rival = winner-Race.SPEED
        kart(c,rigs,rival,864+bounce(u),u,t,rival=True,spin=u*Race.SPEED/35)
        kart(c,rigs,winner,1131+bounce(u),u,t,spin=u*Race.SPEED/35)
        return
    if action in ("grid","rocco","challenge"):
        if action == "grid":
            kart(c,rigs,1500,1109,u,t)
        kart(c,rigs,871 if action=="grid" else 1515,1066 if action=="grid" else 943,u,t,rival=True,
             action=action,mouth=speaking(shot,t))
        return

    distance = Race.TRACKING_SPEED*u
    if action == "shortcut":
        x = 683+844*progress
        y = 1107-232*progress+bounce(u)
        # The inner barrier sits across the shortcut entrance. The front
        # bumper reaches it as the kart climbs diagonally into the opening.
        impact = (1194-156-683)/844
        for j in range(8):
            ground = 797+j*25
            p = max(0,progress-impact-.015*abs(j-6))
            dx = p*(61+18*j) if j>=2 else 0
            dy = p*(j-5)*57 if j>=2 else 0
            hop = abs(math.sin(p*22))*55*math.exp(-4*p) if dx else 0
            oval(c,1194+dx,ground+dy+7,24,6,"404953")
            Race.tire(c,1194+dx,ground+dy-hop,25,13,dx/25)
        kart(c,rigs,x,y,u,t,action=action,spin=math.hypot(844,257)*progress/35)
        return
    if action == "splash":
        kart(c,rigs,1406+distance,926+bounce(u),u,t,rival=True,
             action=action,spin=distance/35)
        return
    if action == "throw":
        rival = kart(c,rigs,1510+distance,906+bounce(u),u,t,rival=True,
                     spin=distance/35)
        kart(c,rigs,1030+distance,1095+bounce(u),u,t,action=action,spin=distance/35)
        if u>=.91:
            p = I.clamp((u-.91)/max(.20,shot.duration-.91))
            hx,hy,_=rival["head"]
            if p<1:
                balloon(c,945+distance+(hx-945-distance)*p,
                        897+(hy-897)*p-300*p*(1-p),21)

        return
    kart(c,rigs,1010+distance,1069+bounce(u),u,t,action=action,spin=distance/35)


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
    if action == "wait":
        # Behind Mia, a crew member carries a coiled cable to the studio.
        x = 739+83*u
        distance = x-739
        h = 151
        crew = extra(c,3,x,F-25,h,A.merge(
            I.walk(distance/(.43*h),facing=1),
            reach={"l":(-.18,-.44),"r":(.23,-.49)}))
        hx,hy = crew["hands"]["r"]
        c.set_source_rgb(*I.C("382e45"))
        c.set_line_width(3)
        for radius in (11,15,19):
            c.arc(hx,hy+17,radius,0,math.tau)
            c.stroke()
        line(c,((hx+16,hy+24),(hx+26,hy+39),(hx+22,hy+50)),"382e45",3)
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
    if action in {"bedside","lucky","leo_listens","mia_listens"}:
        pose = A.merge(relaxed(1),look=(.78,-.13 if action == "lucky" else .18),
                       reach={"l":(-.20,-.31),"r":(.25,-.40)})
        pose=K.seated_pose((1035,1042),F,HEIGHT["MIA"],pose)
        pose.update(motion_yaw=.74,ankles={"l":(.08,-.038),"r":(.23,-.038)})
        rig = actor(c,rigs,"MIA",1035,F,pose,t,u,"sad",mouth=speaking(shot,t))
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


def catapult(c,t,launch):
    x,y=741,1119
    progress=I.clamp((t-.25)/1.12)
    throw=I.ease((t-.18)/.28) if launch else 0
    oval(c,x,y,122,15,"815c72")
    line(c,((x-107,y-16),(x+111,y-16)),"795648",21)
    line(c,((x-71,y-17),(x-13,y-112),(x+64,y-17)),"996748",21)
    line(c,((x-71,y-17),(x-13,y-112),(x+64,y-17)),"cd9a69",12)
    dx,dy=-85+155*throw,-15-61*throw
    sx,sy=x-13+dx,y-108+dy
    line(c,((x-13-dx*.6,y-108-dy*.6),(sx,sy)),"ae7750",15)
    oval(c,sx,sy,26,10,"765348")
    if not launch or t<.25:
        oval(c,sx,sy-12,13,12,"f6e6cb")
    if launch and .25<=t<1.37:
        for i in range(3):
            q=I.clamp(progress-i*.095)
            px=sx+q*(419+22*i)
            py=sy-244*4*q*(1-q)+52*q
            oval(c,px,py,12,10,"f0debf")
            line(c,((px-6,py+4),(px-1,py-3),(px+5,py+4)),"ceac8d",2)
    for dx in (-83,84):
        oval(c,x+dx,y-12,21,21,"79536a")
        oval(c,x+dx,y-12,10,10,"c8a078")


def cardboard_battle(c, rigs, t, u, launch):
    for i,x in enumerate((461,521,579,638,703,766,1490,1557,1621,1694,1754,1818,1885)):
        ground=1081+(i%2)*11
        K.shadow(c,x,ground,25)
        pose=A.merge(A.cheer(u+i*.15,1 if x<1120 else -1),emo="happy",mouth=.65)
        extra(c,i%len(EXTRAS),x,ground,78+10*(i%3),pose)
    for i,(start,ground,scale) in enumerate(((888,1103,.84),(1685,1111,.9),
                                            (951,1154,1.),(1470,1157,1.03),
                                            (510,1191,1.08),(1863,1190,1.08))):
        d = 1 if start < 1120 else -1
        x = start+d*min(133,u*46)
        h = (195+39*(i%3))*scale
        running=u*46<133
        pose=traveled_run(u*46,h,d,view="three_quarter") if running else relaxed(d)
        pose=A.merge(pose,reach={"l":(-.31,-.62),"r":(.31,-.63)},emo="happy")
        rig=I.draw_char(c,EXTRAS[i%len(EXTRAS)],x,ground,h,pose)
        if running:
            mark_stance(("castle",i),rig,pose)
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
    catapult(c,u,launch)
    rig = actor(c,rigs,"DAD",1912 if not launch else 1193,1204,A.merge(relaxed(-1),reach={
        "l":(-.34,-.70),"r":(.22,-.52)}),t,u,"smile",scale=.91)
    B.vlog(c,*rig["hands"]["l"])


def castle(c, shot, u, t, rigs):
    from ycore import speaking

    action = shot.action
    if action in {"battle","catapult"}:
        cardboard_battle(c,rigs,t,u,action=="catapult")
        return
    mounted = action in ("lens","chat","mia_win","replay","cut") or (action == "tape" and u >= 1.15)
    if mounted:
        S.comic(c,1132,1000,.66)
        for y in (946,1051):
            poly(c,((1107,y-3),(1156,y+1),(1155,y+12),(1106,y+9)),"edcba2")
    if action not in ("mia_win","replay","cut"):
        tripod(c,1370,1125,167)
    if action in ("approach","tape","lens"):
        x = 756+296*I.clamp(u/(shot.duration-1/30)) if action == "approach" else 1052
        pose = A.merge(B.baby_pose(1),look=(.8,-.6))
        crawl_reach = None
        if action == "tape":
            press = .5-.5*math.cos(math.pi*min(u/1.15,1))
            hand = (x+25+44*press,F-9-40*press)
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
        rig = actor(c,rigs,"LEO",x,F,pose,t,u,"smile",mode="crawl",crawl_reach=crawl_reach,distance=x-(756 if action=="approach" else 1052) if action!="lens" else 0.)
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
                x,y = 782+102*column+row*13,890+row*49
                h = 80+row*7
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
    if action in {"fly","prize"}:
        unit=(.95 if prize else .46)*12*K.PX_PER_METRE/800
        for ry,alpha in ((23,.13),(16,.18),(9,.14)):
            I.ell(c,x-28*unit,y-165*unit,366*unit,ry*unit)
            c.set_source_rgba(.22,.26,.34,alpha)
            c.fill()
    if action in {"winner","staff"}:
        return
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
    "island_b": island_scene, "giveaway_beach": island_scene, "surveillance": monitors, "laundry_b": laundry,
}


def play(c, shot, u, t, rigs):
    SCENES[shot.stage](c, shot, u, t, rigs)
