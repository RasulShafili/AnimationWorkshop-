"""One approval still per scene. Run with python3 -B storyboard.py."""
import math
import random

import cairo
from PIL import Image, ImageDraw, ImageFont

from bcast import A, HERE, HEIGHT, I, K, cane, draw, pack_bounds, relaxed, star
import autoqa as QA
import camera as CM
from lines import L
import bsets as S
from bsets import box, label, line, oval, poly

F = S.F
DIALOGUE = {key: words for _,key,speaker,words in L if speaker != "N"}


def reach(pose, who, x, floor, **targets):
    return A.merge(pose, reach={side:A.to_reach(x,floor,HEIGHT[who],point)
                                for side,point in targets.items()})


def sit(c, who, x, seat, floor, pose, **options):
    p = K.seated_pose((x,seat),floor,HEIGHT[who]*options.get("scale",1),pose)
    p.update(motion_yaw=pose.get("motion_yaw",0), plant_seated_feet=True)
    return draw(c,who,x,floor,p,**options)


def say(c, key, rig, x, y, maxw=625):
    hx,hy,r = rig["head"]
    direction = x-c.user_to_device(hx,hy)[0]
    target = c.user_to_device(hx+math.copysign(r*.79,direction),hy+r*.43)
    c.save()
    c.identity_matrix()
    words=DIALOGUE[key]
    I.bubble(c,words,len(words.split()),x,y,target,5,size=47,maxw=maxw)
    c.restore()


def axe(c, hand, angle):
    x,y=hand
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    line(c,((0,55),(0,-100)),"8e623d",12)
    line(c,((3,42),(3,-77)),"d2a575",3)
    poly(c,((-11,-117),(42,-121),(51,-84),(-12,-90)),"af4642")
    line(c,((42,-118),(50,-86)),"e3dad0",8)
    c.restore()


BRIDGE_BUS_SCALE = .39
BRIDGE_BUS_ANGLE = math.radians(23)
BRIDGE_CONTACT = (1428, 898)


def bridge_bus_point(point, angle=BRIDGE_BUS_ANGLE, contact=BRIDGE_CONTACT,
                     scale=BRIDGE_BUS_SCALE):
    # Keep the rear hub directly above the contact patch after rotation.
    x = (point[0]-S.BUS_REAR_AXLE)*scale
    y = (point[1]+S.BUS_TIRE_RADIUS)*scale
    return (contact[0]+x*math.cos(angle)-y*math.sin(angle),
            contact[1]-S.BUS_TIRE_RADIUS*scale+x*math.sin(angle)+y*math.cos(angle))


def wreck(c, *, passengers=0, star_at_glass=False, with_ben=False):
    x,y=bridge_bus_point((0,0))
    S.bus(c,x,y,tilt=BRIDGE_BUS_ANGLE,scale=BRIDGE_BUS_SCALE,
          passengers=passengers,star_at_glass=star_at_glass)
    if with_ben:
        ben_on_bumper(c,*bridge_bus_point(S.BUS_BUMPER_SEAT),BRIDGE_BUS_SCALE)


def ben_on_bumper(c, x, y, scale, rear=False):
    pose=A.merge(relaxed(0 if rear else 1,"scared"),
                 motion_yaw=.17 if rear else .72,face_yaw=-.31,
                 reach={"l":(-.23,-.42),"r":(.24,-.44)})
    sit(c,"BEN",x,y,y+140*scale,pose,load=1,scale=scale)


def broken_end(c):
    # Torn near-side rail bends away from the opening and below the deck lip.
    box(c,1307,924,24,81,"827966",4)
    poly(c,((1317,931),(1394,936),(1442,970),(1418,964),(1426,982),(1382,954),(1317,947)),"8d806a")
    poly(c,((1318,972),(1388,976),(1423,1004),(1403,996),(1409,1012),(1378,991),(1318,988)),"8d806a")


def c01(c):
    S.bridge(c,True)
    broken_end(c)
    wreck(c,passengers=7,with_ben=True)
    for x,y,w in ((407,815,69),(389,852,88),(465,900,55)):
        line(c,((x,y),(x+w,y)),"e9dec1",6)
    rig=draw(c,"JAY",880,904,A.merge(I.run(.31,view="profile",facing=1),emo="scared",
                                      reach={"l":(-.19,-.43),"r":(.21,-.58)}),scale=.47)
    c.save()
    c.translate(*rig["hands"]["r"])
    c.scale(.47,.47)
    axe(c,(0,0),.75)
    c.restore()

def bathroom_pair(c, ending=False):
    S.bathroom(c)
    S.bathroom_scale(c,1220,1094,ending)
    ben=A.merge(relaxed(-1,"smile" if ending else "shock"), motion_yaw=-.57,
                face_yaw=.45,look=(.6,.64))
    ben=reach(ben,"BEN",1220,1116,l=(1148,907),r=(1238,990))
    draw(c,"BEN",1220,1116,ben,tagged=False,replacement=ending)
    lily=reach(A.offer(-1),"LILY",1370,F,l=(1263,924),r=(1423,983))
    rig=draw(c,"LILY",1370,F,A.merge(lily,emo="smile",look=(-.83,-.2)))
    x,y=rig["hands"]["l"]
    line(c,((x,y+2),(x-5,y+19)),"ead3a5",4)
    star(c,x-5,y+24,12)
    if not ending:
        say(c,"c02_lily1",rig,1420,366)


def c02(c):
    bathroom_pair(c)


def c03(c):
    S.nurse(c)
    draw(c,"BEN",1170,1110,A.merge(A.shrug(-1),emo="laugh",look=(-1,.49),motion_yaw=-.83))
    c.save()
    c.translate(1334,1110)
    c.rotate(math.pi/2)
    pose=A.merge(relaxed(0,"smile"),face_yaw=-.18,
                 reach={"l":(-.13,-.57),"r":(.13,-.48)})
    rig=draw(c,"JAY",0,0,pose,scale=.96)
    hx,hy,r=rig["head"]
    c.restore()
    say(c,"c03_jay1",{"head":(1334-hy,1110+hx,r)},1545,425)


def c04(c):
    S.school_street(c)
    for x,y,w in ((1050,1060,149),(1102,1110,103),(1092,1153,132)):
        line(c,((x,y),(x+w,y)),"cfc3a8",7)
    S.bus(c,970,1195,view="front",driver=True,scale=.41)

    ground=1202
    yaw=1.35
    load=.52
    ben=A.merge(I.walk(.17,facing=1),motion_yaw=yaw,emo="laugh",look=(.7,-.34),
                lean=0,root_x=0,root_y=0,bob=0,
                reach={"l":(-.19,-.55),"r":(.22,-.45)})
    draw(c,"BEN",767,ground,ben,load=load)
    bx,by,bw,_=pack_bounds(math.sin(yaw),load)
    top=ground-.665*HEIGHT["BEN"]+by*HEIGHT["BEN"]
    seat=767+(bx+bw*.31)*HEIGHT["BEN"]*(1+.14*load)
    lily=A.merge(relaxed(0,"laugh"),motion_yaw=.45,
                 reach={"l":(-.13,-.53),"r":(.26,-.92)})
    rig=sit(c,"LILY",seat,top+8,top+113,lily)
    say(c,"c04_lily2",rig,610,330)

def rope(c,points):
    line(c,points,"573c35",17)
    line(c,points,"bc9464",10)
    line(c,[(x,y-2) for x,y in points],"d6b286",3)


def c05(c):
    S.field(c)
    # Replace the distant preset lettering with larger painted lettering.
    box(c,151,593,329,72,"ad6847",4)
    label(c,"FIELD DAY",315,643,45,"fff2d7")
    oval(c,986,1135,227,77,"8e684c")
    oval(c,1003,1141,162,49,"a57956")
    rng=random.Random(44)
    for row in range(10):
        for col in range(19):
            x=1200+col*59+(row%2)*24+rng.randrange(-9,10)
            y=748+row*38+rng.randrange(-7,8)
            p=A.merge(A.pull(.13,-1),emo="shock",lean=.24,
                      ankles={"l":(-.16,-.04),"r":(.18,-.04)})
            draw(c,"EXTRA",x,y,p,scale=.14+row*.011)

    team=[(935+i*137,1118+i*4) for i in range(10)]
    a,b=(712,1007),(2250,1047)
    def line_y(x):
        return a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0])
    rope(c,[a,b])
    for i,(x,y) in enumerate(team):
        h=237
        p=A.merge(A.pull(.19,-1),emo="shock",lean=.41 if i<3 else .26,
                  ankles={"l":(-.27,-.039),"r":(.12,-.075 if i<3 else -.039)},
                  reach={side:((px-x)/h,(line_y(px)-y)/h)
                         for side,px in (("l",x-62),("r",x-19))})
        draw(c,"EXTRA",x,y,p,scale=h/HEIGHT["EXTRA"])
        if i<3:
            line(c,((x-65,y-2),(x+24,y-10)),"d0a077",5)
            for dx,dy in ((-44,-22),(-24,-37),(28,-27)):
                oval(c,x+dx,y+dy,5,8,"b58b61")
    p=reach(A.merge(relaxed(1,"smile"),motion_yaw=.65,look=(1,0)),
            "BEN",647,1164,l=(677,1006),r=a)
    rope(c,((677,1006),a))
    seat=K.seated_pose((647,1161),1164,HEIGHT["BEN"],p)
    seat.update(motion_yaw=.65,ankles={"l":(.14,-.039),"r":(.23,-.039)})
    draw(c,"BEN",647,1164,seat,load=.27)


def fire_truck(c, hitch, ground):
    c.save()
    c.translate(hitch,ground)
    for x,y,w in ((953,-92,144),(973,-177,144),(1000,-261,107)):
        line(c,((x,y),(x+w,y)),"d9cbd7",8)
    box(c,0,-153,1011,70,"693a45",10)
    box(c,32,-340,327,234,"c24745",26)
    box(c,332,-307,663,201,"b64a4b",16)
    box(c,46,-320,130,94,"b8d8d6",8)
    box(c,187,-320,122,94,"789ca4",7)
    line(c,((179,-324),(179,-120)),"834043",5)
    box(c,0,-155,94,25,"d5d4c7",5)
    box(c,34,-192,52,24,"fff3bf",6)
    for x in (416,595,774):
        box(c,x,-286,145,132,"b7b3aa",8)
        for y in range(-267,-164,18):
            line(c,((x+8,y),(x+137,y)),"858689",4)
    box(c,387,-228,571,48,"b54e4b",2)
    label(c,"FIRE RESCUE",670,-195,34,"fff1cb")
    for x in (230,834):
        oval(c,x,-68,68,68,"34303e")
        oval(c,x,-68,41,41,"929096")
        line(c,((x-27,-84),(x+25,-55)),"ded6cb",7)
    for y in (-364,-330):
        line(c,((417,y),(965,y)),"ded8cb",8)
    for x in range(422,969,42):
        line(c,((x,-363),(x+12,-331)),"b8b1ac",6)
    box(c,92,-363,82,20,"f48170",6)
    oval(c,11,-142,12,9,"615862")
    c.restore()


def c06(c):
    K.room(c,"645976","47445f","827c91",seam=1000)
    poly(c,((154,1038),(2230,1038),(2399,1298),(0,1298)),"a49bad")
    for x in (235,668,1100,1533,1966,2260):
        line(c,((x,1041),(1200+(x-1200)*1.18,1297)),"bab0bd",4)
    for x in (575,1230,1920):
        box(c,x,225,124,25,"f0d5b8",7)
        line(c,((x+62,185),(x+62,224)),"37344e",8)
    for row in range(4):
        y=325+row*64
        box(c,245,y,1930,59,"514962",3)
        for col in range(35):
            x=272+54*col+(row%2)*15
            oval(c,x,y+43,15,18,("b69d8c","977780","807487","aa846e")[(row+col)%4])
            oval(c,x,y+21,11,12,"313040")
    screen_x=1440
    S.screen(c,screen_x,602,500,"LIVE  /  SCALE","1,500 LB")
    S.scale(c,826,1149,"1,500 LB",562)
    hitch,ground=1155,1136
    fire_truck(c,hitch,ground)
    b=(hitch+11,ground-142)
    a=(867,965)
    close=(827,961.12)
    p=reach(A.merge(A.pull(.18,-1),motion_yaw=.52,emo="laugh"),
            "BEN",777,1157,l=close,r=a)
    rope(c,(close,a,b))
    draw(c,"BEN",777,1157,p,load=.41)
    p=reach(A.merge(relaxed(1,"laugh"),motion_yaw=.27,look=(.8,.4)),
            "HOST",444,1132,l=(358,916),r=(482,836))
    rig=draw(c,"HOST",444,1132,p)
    x,y=rig["hands"]["r"]
    line(c,((x-4,y+15),(x+6,y-28)),"524354",12)
    oval(c,x+7,y-32,11,14,"39323d")


def falling_pose(d, emotion):
    return A.merge(relaxed(d,emotion),motion_yaw=d*.43, look=(.15,-.68),
                   reach={"l":(-.25,-1.0),"r":(.26,-.98)},arms_back=True)


def c07(c):
    K.room(c,"ddd0bb","a38a83","bca5a1",seam=977)
    box(c,658,110,1084,1240,"565665",18)
    for x in (730,1670):
        line(c,((x,113),(x,1350)),"a5a0a3",15)
        for y in range(163,1300,119):
            line(c,((x-47,y+57),(x-47,y)),"ded0bd",7)
    for x in (360,1790):
        box(c,x,330,250,46,"958678",4)
        box(c,x,720,250,46,"958678",4)
    box(c,799,537,840,630,"4f636a",22)
    box(c,814,556,810,591,"a6c7bd",15)
    poly(c,((871,998),(1569,998),(1622,1141),(817,1141)),"89a8a3")
    line(c,((1225,124),(1225,265),(1213,316),(1186,339)),"30303e",13)
    c.move_to(1210,542)
    c.curve_to(1214,433,1395,471,1337,358)
    c.curve_to(1317,315,1285,379,1251,356)
    c.set_source_rgb(*I.C("2d2b39"))
    c.set_line_width(13)
    c.stroke()
    for x,y in ((1197,348),(1247,352),(1629,676),(811,807)):
        for dx,dy in ((-24,-34),(33,-32),(41,16),(-25,32)):
            line(c,((x,y),(x+dx,y+dy)),"f3a84f",6)
        oval(c,x,y,10,11,"fff2a3")

    for i in range(12):
        row,col=divmod(i,6)
        x=878+col*133+row*29
        y=1025+row*61
        draw(c,"EXTRA",x,y,falling_pose((-1)**i,"shock"),scale=.60)
    draw(c,"BEN",1057,1135,falling_pose(1,"scared"),load=.49)
    p=reach(falling_pose(-1,"scared"),"COLE",1423,1135,l=(1325,699),r=(1514,798))
    rig=draw(c,"COLE",1423,1135,p)
    x,y=rig["hands"]["r"]
    c.save()
    c.translate(x,y)
    c.rotate(-.32)
    cane(c,(0,0),310)
    c.restore()
    for x in (817,1622):
        line(c,((x,559),(x,1156)),"738e8e",12)
    for x in (766,1661):
        for y in (621,733,864,1003):
            line(c,((x,y-57),(x,y)),"d6bca2",5)
    for x,y in ((838,643),(1534,726)):
        line(c,((x,y+86),(x+78,y)),"d4e7d7",6)
    box(c,797,1138,847,33,"536c70",7)
    box(c,801,539,836,35,"657c82",8)

def c08(c):
    S.gym(c,True)
    for x,y in ((1255,1127),(1320,1115),(1368,1149)):
        poly(c,((x-34,y),(x-12,y-44),(x+12,y-43),(x+42,y)),"906e58")
        line(c,((x-8,y-40),(x+1,y-29),(x+11,y-37)),"cb796a",7)
    ben=draw(c,"BEN",1035,1123,A.merge(A.look_down_shame(1),look=(.38,.9)),load=.53)
    jay=draw(c,"JAY",1465,1121,A.merge(A.plead(.2,-1),emo="sad"))
    draw(c,"EXTRA",1690,1095,A.merge(A.hands_on_hips(-1),emo="angry"))
    say(c,"c08_ben1",ben,649,275)
    say(c,"c08_jay4",jay,1359,247)


def c09(c):
    K.draw_set(c,"kitchen","night",table=False,pendant=False)
    hole=((778,365),(875,347),(926,292),(1014,306),(1095,242),(1259,278),
          (1302,324),(1434,335),(1517,393),(1460,453),(1360,440),(1292,470),
          (1180,448),(1060,473),(970,449),(898,467))
    poly(c,hole,"8d746d")
    poly(c,tuple((1200+(x-1200)*.9,370+(y-370)*.77) for x,y in hole),"302d40")
    for x,y,a in ((923,442,50),(1043,453,26),(1350,438,-38),(1389,402,-85)):
        line(c,((x,y),(x+a,y+43)),"a38a74",10)
    for x,y,dx in ((904,1149,108),(1088,1094,156),(1173,1190,92),(1323,1142,116)):
        poly(c,((x,y),(x+dx,y-18),(x+dx+44,y+19),(x-16,y+44)),"b08061")
        line(c,((x+8,y+15),(x+dx,y-3)),"d2a07b",4)
    rng=random.Random(8)
    for _ in range(85):
        x,y=rng.uniform(815,1510),rng.uniform(455,1180)
        c.set_source_rgba(.98,.81,.65,.20)
        c.arc(x,y,rng.uniform(1,6),0,math.tau)
        c.fill()
    ben=reach(A.merge(A.crouch(1,"shame"),look=(.36,.83)),"BEN",1060,F,
              l=(997,958),r=(1155,981))
    draw(c,"BEN",1060,F,ben,load=.69)
    p=reach(A.merge(A.look_down_shame(-1),emo="sad"),"DAD",1538,F,l=(1452,903),r=(1598,953))
    rig=draw(c,"DAD",1538,F,p)
    x,y=rig["hands"]["l"]
    poly(c,((x-98,y+14),(x-85,y-12),(x+6,y-11),(x+23,y+10),(x-16,y+25)),"b38d67")
    line(c,((x-83,y+6),(x-2,y)),"e0b993",4)
    say(c,"c09_dad3",rig,1502,230,maxw=620)


def c10(c):
    K.draw_set(c,"garage","night")
    K.halo(c,1096,870,510,380,"f7d8a6",.38)
    K.seat(c,1070,1000,F,171,"76605b",back=False)
    K.table(c,1212,1001,250, F,"946951")
    x,y=1341,984
    box(c,x-26,y-21,52,24,"bd6462",6)
    oval(c,x,y-21,29,17,"f7cfad")
    line(c,((x,y-25),(x,y-61)),"e49969",7)
    K.halo(c,x,y-73,59,88,"ffdf90",.47)
    oval(c,x,y-72,6,13,"ffdc80")
    pose=reach(A.merge(A.slump(1),look=(.69,.90)),"BEN",1070,F,l=(1012,1003),r=(1150,968))
    rig=sit(c,"BEN",1070,1000,F,pose,load=.80)
    x,y=rig["hands"]["r"]
    box(c,x-10,y-24,108,38,"3e3a4a",7)
    box(c,x-5,y-20,98,30,"aab9aa",5)
    label(c,"0 MESSAGES",x+44,y+2,14,"38434c")


def river_crowd(c):
    # The bank is a distant strip below the approach to the bridge.
    poly(c,((0,1024),(357,1013),(644,1053),(577,1172),(0,1244)),"91a477")
    for row in range(6):
        for i in range(50):
            x=14+i*10+(row%2)*4
            y=1052+row*17+int(x*.043)
            color=("9f6963","af8c6e","d7bc93","6d6173")[(i*7+row)%4]
            line(c,((x-2,y+6),(x-3,y+11)),"484453",2)
            line(c,((x+2,y+6),(x+3,y+11)),"484453",2)
            box(c,x-3,y-3,6,10,color,2)
            oval(c,x,y-7,3.7,4.5,"35313e")


def c11(c):
    S.bridge(c,True)
    river_crowd(c)
    poly(c,((0,678),(369,626),(549,651),(546,674),(0,711)),"897f78")
    for x,y in ((87,692),(168,678),(251,668)):
        c.save()
        c.translate(x,y)
        c.scale(.065,.065)
        fire_truck(c,0,0)
        c.restore()
    broken_end(c)
    wreck(c,passengers=7,star_at_glass=True)
    K.helicopter(c,1748,442,.34,door_open=False)
    box(c,1709,480,112,44,"a64647",8)
    label(c,"LIVE",1765,511,29,"fff1d7")
    p=A.merge(A.shout(.1,1,at=True),emo="scared",
              reach={"l":(-.13,-.43),"r":(.35,-.54)})
    rig=draw(c,"JAY",780,904,p,scale=.47)
    draw(c,"BEN",963,904,A.merge(I.walk(.12,facing=1),emo="scared",motion_yaw=1.11),load=1,scale=.47)
    say(c,"c11_jay3",rig,702,228,maxw=690)


def c12(c):
    S.bridge(c,True)
    broken_end(c)
    wreck(c)
    bumper=bridge_bus_point(S.BUS_BUMPER_SEAT)
    c.save()
    c.translate(*bumper)
    c.translate(0,65)
    c.scale(.53,.53)
    c.translate(-bumper[0],-bumper[1])
    bumper=(bumper[0],bumper[1]-65/.53)
    oval(c,855,920,226,31,"877c70")
    # Place Ben on his back, with Lily seated directly against his chest.
    ox,oy=1020,880
    angle=-1.34
    def deck(point):
        x,y=point
        return (ox+x*math.cos(angle)-y*math.sin(angle),
                oy+x*math.sin(angle)+y*math.cos(angle))
    def to_ben(point):
        dx,dy=point[0]-ox,point[1]-oy
        return (dx*math.cos(angle)+dy*math.sin(angle),
                -dx*math.sin(angle)+dy*math.cos(angle))
    ben_pose=A.merge(relaxed(0,"scared"),motion_yaw=.04,face_yaw=-.14,
                     ankles={"l":(-.097,-.08),"r":(.055,-.039)},
                     reach={side:tuple(v/HEIGHT["BEN"] for v in to_ben(point))
                            for side,point in (("l",(770,804)),("r",(824,818)))})
    c.save()
    c.translate(ox,oy)
    c.rotate(angle)
    rig=draw(c,"BEN",0,0,ben_pose,load=1,tagged=False)
    c.restore()
    lx,seat=797,deck((0,-230))[1]+4
    lily_pose=A.merge(relaxed(-1,"scared"),motion_yaw=-.34,lean=-.14,
                      reach={"l":(-.15,-.42),"r":(.11,-.57)})
    lr=sit(c,"LILY",lx,seat,oy+24,lily_pose,scale=1)
    star(c,lr["hands"]["r"][0]+4,lr["hands"]["r"][1],11)
    for side,hand in rig["hands"].items():
        x,y=deck(hand)
        start=(x-9,y+28) if side=="l" else (x+18,y+23)
        line(c,(start,(x,y+3)),"173e7b",19)
        line(c,(start,(x,y+3)),"2479ef",13)
        oval(c,x,y,10,10,"cc916c")

    pack=deck((26,-183))
    line(c,(pack,bumper),"4a4334",18)
    line(c,(pack,bumper),"c1a776",10)
    line(c,(bumper,(bumper[0]+14,bumper[1]+9)),"c1a776",10)
    strike=tuple(a+.58*(b-a) for a,b in zip(pack,bumper))
    grip=(strike[0]-78,strike[1]-77)
    down=math.atan2(strike[1]-grip[1],strike[0]-grip[0])-math.atan2(-101,46)
    sh=math.hypot(78,77)/math.hypot(46,101)
    off=(grip[0]-math.sin(down)*32*sh,grip[1]+math.cos(down)*32*sh)
    jay=reach(A.merge(relaxed(1,"scared"),motion_yaw=.52,lean=.19),
              "JAY",925,919,l=off,r=grip)
    jr=draw(c,"JAY",925,919,jay)
    c.save()
    c.translate(*jr["hands"]["r"])
    c.scale(sh,sh)
    axe(c,(0,0),down)
    c.restore()
    for dx,dy in ((-16,17),(-13,-19),(13,-13)):
        line(c,(strike,(strike[0]+dx,strike[1]+dy)),"ffe2a4",4)
    c.restore()

def c13(c):
    bathroom_pair(c,True)


PANELS = [
    ("c01","Ben braces the bus. Jay runs toward him.",c01,CM.cam(1285,787,.79,.015)),
    ("c02","Lily gives the ten-pound pack a lucky star.",c02,CM.cam(1230,843,1.55)),
    ("c03","Jay tries to lift the pack at the nurse’s office.",c03,CM.cam(1250,822,1.49)),
    ("c04","Lily rides her throne to school.",c04,CM.cam(1210,800,.96)),
    ("c05","Ben sits down. The whole school slides.",c05,CM.cam(1230,820,.85)),
    ("c06","Ben pulls a fire truck on live TV.",c06,CM.cam(1200,763,.83)),
    ("c07","The glass elevator drops.",c07,CM.cam(1220,697,.94)),
    ("c08","Ben blames Jay while the floor cracks.",c08,CM.cam(1246,834,1.55)),
    ("c09","Dad picks up a piece of Grandpa’s table.",c09,CM.cam(1220,763,1.27)),
    ("c10","Ben spends his birthday in the garage.",c10,CM.cam(1149,865,2.10)),
    ("c11","The school bus hangs over the river.",c11,CM.cam(1285,760,.79)),
    ("c12","Jay swings at the caught strap.",c12,CM.cam(1430,805,.93)),
    ("c13","Lily clips the star onto a new school bag.",c13,CM.cam(1230,843,1.55)),
]


def sheet():
    QA.watch(I,heights=HEIGHT)
    w,h,gap,row_height=512,288,12,334
    result=Image.new("RGB",(3*w+4*gap,44+math.ceil(len(PANELS)/3)*row_height),"#242032")
    labels=ImageDraw.Draw(result)
    title=ImageFont.truetype("DejaVuSans-Bold.ttf",18)
    caption=ImageFont.truetype("DejaVuSans-Bold.ttf",15)
    labels.text((gap,12),"WHAT IF YOUR BACKPACK GOT 10 POUNDS HEAVIER EVERY DAY?",font=title)
    issues=[]
    for i,(sid,caption_text,scene,camera) in enumerate(PANELS):
        sf=I.surf(CM.OW,CM.OH)
        c=cairo.Context(sf)
        CM.apply(c,CM.push(camera,.4,2))
        QA.begin(sid,wide=sid in {"c01","c05","c06","c11","c12"})
        scene(c)
        issues.extend((sid,code,detail) for code,detail in QA.end())
        row,col=divmod(i,3)
        x,y=gap+col*(w+gap),44+row*row_height
        result.paste(I.to_pil(sf).convert("RGB").resize((w,h),Image.Resampling.LANCZOS),(x,y))
        del c, sf
        labels.text((x+3,y+h+8),f"{sid}  {caption_text}",font=caption)
    result.save(HERE/"out/storyboard.jpg",quality=94)
    for issue in issues:
        print(*issue)
    print(f"{result.size[0]} × {result.size[1]}, {len(PANELS)} panels, {len(issues)} autoqa issues")
    return not issues


if __name__ == "__main__":
    raise SystemExit(0 if sheet() else 1)
