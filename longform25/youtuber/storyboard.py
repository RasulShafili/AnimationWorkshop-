"""One staged keyframe per chapter. Run with python3 -B storyboard.py."""
import math

import cairo
from PIL import Image, ImageDraw, ImageFont

from ycast import A, HERE, HEIGHT, I, K, draw, lying, relaxed
import autoqa as QA
import camera as CM
from lines import L
import ysets as S
from ysets import box, label, line, oval, poly

F = S.FLOOR
T = S.TOP
DIALOGUE = {key: words for _, key, speaker, words in L if speaker != "N"}


def actor(c, who, x, floor, pose, **options):
    return draw(c, who, x, floor, pose, **options)


def reach(pose, who, x, floor, **targets):
    return A.merge(pose, reach={side: A.to_reach(x, floor, HEIGHT[who], target)
                                for side, target in targets.items()})


def seated(c, who, x, top, floor, pose):
    return actor(c, who, x, floor, K.seated_pose((x, top), floor, HEIGHT[who], pose))


def bubble(c, key, rig, x, y):
    hx, hy, r = rig["head"]
    tail = c.user_to_device(hx + (.77*r if x > hx else -.77*r), hy+r*.62)
    c.save()
    c.identity_matrix()
    words = DIALOGUE[key]
    I.bubble(c, words, len(words.split()), x, y, tail, 5, size=50, maxw=750)
    c.restore()


def vlog(c, x, y, on=True):
    box(c,x-23,y-35,100,53,"362b44",9)
    box(c,x-39,y-29,23,35,"55405e",5)
    box(c,x+8,y-29,58,28,"1b1728",4)
    oval(c,x+20,y-15,4,4,"ff4165" if on else "615a6a")
    label(c,"REC" if on else "OFF",x+44,y-10,13,
          "fff2ef" if on else "c8c1cf")
    oval(c,x+10,y-38,18,8,"665a70")


def baby_pose(d=0, emo="smile"):
    return A.merge(relaxed(d, emo), reach={"l": (-.23,-.14), "r": (.23,-.14)})


def pointing_baby(d):
    near, far = ("l", "r") if d < 0 else ("r", "l")
    return A.merge(baby_pose(d), reach={near: (d*.37,-.32), far: (-d*.20,-.16)})


def chest_carrier(c, x, floor, dad_pose, baby_pose):
    rig = actor(c,"DAD",x,floor,dad_pose)
    for side in (-1, 1):
        line(c, ((x+side*40,floor-265),(x+side*39,floor-227),
                 (x+side*25,floor-161)), "41304a", 15)
        line(c, ((x+side*40,floor-264),(x+side*39,floor-227),
                 (x+side*25,floor-161)), "b48b9a", 8)
    actor(c,"LEO",x+3,floor-136,baby_pose,mode="sit")
    c.move_to(x-35,floor-183)
    c.curve_to(x-13,floor-168,x+17,floor-169,x+38,floor-183)
    c.curve_to(x+34,floor-141,x+19,floor-153,x+12,floor-146)
    c.curve_to(x-10,floor-137,x-32,floor-151,x-35,floor-183)
    c.close_path()
    I.fill_line(c, I.C("956e87"), 3, I.C("4a364d"))
    return rig


def c01(c):
    S.maze(c, True)
    dad = reach(A.merge(A.recoil(1), emo="scared"),"DAD",900,T,r=(1017,T-180))
    chest_carrier(c,900,T,dad,baby_pose(0, "scared"))
    actor(c,"MIA",1285,T-13,A.recoil(-1))
    vlog(c,1490,T-102)
    box(c,1485,T-94,11,94,"534561",4)


def c02(c):
    S.editing(c)
    rig = seated(c,"SAM",1130,1002,F,A.merge(A.slump(1),look=(.8,.3)))
    bubble(c,"c02_sam1",rig,620,365)


def c03(c):
    S.delivery(c)
    S.bassinet(c, 1115, 977)
    lying(c, "LEO", 1294, 962, 138, A.merge(relaxed(emo="scared"), look=(0,-.7)))
    S.bassinet(c, 1115, 977, front=True)
    dad = A.merge(relaxed(-1, "smile"), lean=-.35, look=(-.85,.5))
    rig = actor(c, "DAD", 1540, F, A.merge(dad, reach={"r": (-.26,-.50)}),
                scale=1.15)
    vlog(c, *rig["hands"]["r"])
    bubble(c,"c03_dad1",rig,1500,115)


def c04(c):
    S.beds(c)
    dad = A.merge(relaxed(1, "smile"), reach={"r": (.22,-.51)})
    rig = actor(c, "DAD", 815, F, dad)
    vlog(c, *rig["hands"]["r"])
    actor(c, "LEO", 1149, 1032,
          A.merge(baby_pose(1), look=(.95,0), blink=0), mode="sit")


def c05(c):
    S.mall(c)
    rig = chest_carrier(c,1188,F,A.cheer(.1,1),pointing_baby(-1))
    bubble(c,"c05_dad3",rig,497,279)
    vlog(c,1060,905)
    box(c,1053,911,14,189,"594965",4)
    box(c,843,1077,206,45,"52526f",5)
    label(c,"99 FOUND",946,1108,26)


def c06(c):
    S.track(c)
    S.kart(c,997,1060,"dc639e",wide=True)
    S.kart(c,1465,1080,"f79457")
    seated(c,"DAD",1045,961,1030,reach(relaxed(1),"DAD",1045,1030,r=(1093,896)))
    seated(c,"MOM",922,967,1030,A.merge(relaxed(1, "laugh"), reach={"l": (-.16,-.36), "r": (.28,-.61)}))
    actor(c,"LEO",1083,943,baby_pose(1, "scared"),mode="sit")
    rocco = seated(c,"ROCCO",1465,981,1050,reach(A.merge(A.talk(.2,-1),emo="shock"),"ROCCO",1465,1050,r=(1547,915)))
    S.kart(c,997,1060,"dc639e",True,wide=True)
    S.kart(c,1465,1080,"f79457",True)
    mia = actor(c,"MIA",1746,1170,A.merge(A.offer(-1),emo="sad"))
    vlog(c,*mia["hands"]["l"])
    bubble(c,"c06_rocco1",rocco,1480,315)
    hx,hy,r = rocco["head"]
    impact = (hx-r*.55,hy-r*.71)
    x,y = impact
    poly(c, ((x-28,y+6),(x-13,y-7),(x-39,y-25),(x-7,y-20),
             (x+1,y-46),(x+13,y-16),(x+42,y-28),(x+25,y-5),
             (x+47,y+13),(x+18,y+11),(x+12,y+32),(x-3,y+13)),
         "9adbea")
    for dx,dy in ((-54,-22),(-41,-46),(-20,-64),(27,-47),(51,-23),(39,36),(25,58)):
        line(c, ((x+dx*.86,y+dy*.86),(x+dx,y+dy)), "c4f2fa", 5)
    for dx,dy in ((-24,-8),(-11,-21),(19,-11)):
        line(c, ((x+dx-7,y+dy+5),(x+dx,y+dy),(x+dx+6,y+dy+3)), "e975ac", 5)
    # The torn pink skin and tied neck remain visible through the splash.
    poly(c, ((x-55,y-14),(x-38,y-21),(x-27,y-15),(x-38,y-12),
             (x-35,y-5),(x-50,y-7),(x-60,y+1),(x-58,y-7)), "ee78ac")
    for dx,dy in ((-25,69),(-14,81),(24,63)):
        oval(c,x+dx,y+dy,4,8,"8ecfe5")


def c07(c):
    S.nursery(c)
    rig = seated(c,"MIA",1035,1008,F,A.merge(A.hug_self(.1,1,"sad"),hold="book",look=(.9,.2)))
    S.comic(c,1040,930,.53)
    actor(c,"LEO",1315,991,A.merge(baby_pose(-1, "sad"),look=(-.9,-.4)),mode="sit")
    S.crib_rail(c)
    bubble(c,"c07_mia2",rig,560,286)


def c08(c):
    S.castle(c)
    S.comic(c,1132,894,.94)
    for y in (819,966):
        box(c,1104,y,56,17,"e3b997",2)
    actor(c,"LEO",1114,1094,A.merge(A.fists_clenched(.1,1),emo="angry"),mode="crawl")
    box(c,1497,1001,15,94,"59425b",3)
    box(c,1864,1001,15,94,"59425b",3)
    box(c,1498,858,389,154,"342944",13)
    for i,words in enumerate(("Who drew this?","More Super Leo!","Mia made it!")):
        label(c,words,1693,893+i*43,27,("f2d5ee","b6e6d3","f6dc99")[i])


def c09(c):
    S.laundry(c)
    mom = seated(c,"MOM",1275,1007,F,A.merge(relaxed(-1, "sad"), look=(-.5,.65), reach={"l": (-.21,-.22)}))
    x,y = mom["hands"]["l"]
    box(c,x-18,y-42,37,61,"4f415a",7)
    box(c,x-14,y-37,29,44,"c4aecb",4)
    rig = actor(c,"TOM",1568,F,A.merge(A.talk(.2,-1),hold="book",emo="neutral"))
    bubble(c,"c09_tom1",rig,1350,160)


def c10(c):
    S.kitchen(c)
    poly(c,((995,882),(1301,882),(1360,959),(970,959)),"fff0d6")
    label(c,"THE MAZE   /   PAGE 4",1162,914,23,"53425b")
    label(c,"MIA: TRAPDOOR. REAL TEARS.",1162,946,19,"a5465c")
    actor(c,"LEO",930,964,A.merge(baby_pose(1, "scared"),look=(1,.75)),mode="sit")


def c11(c):
    S.maze(c)
    box(c,1690,541,122,265,"817193",4)
    for y in range(563,797,34):
        line(c,((1711,y),(1790,y)),"bea8c2",8)
    chest_carrier(c,1141,1098,A.merge(I.run(.16,facing=1),emo="shock"),
                  pointing_baby(1))
    actor(c,"MIA",1435,1115,A.merge(I.run(.28,facing=1),emo="laugh"))
    actor(c,"ROCCO",800,936,A.merge(A.recoil(1),emo="scared"),scale=.75)
    box(c,782,962,226,64,"75bad0",6)


def c12(c):
    S.maze(c,True)
    crouch = A.crouch(1, "sad", hands={"l": (-.15,-.30), "r": (.20,-.26)})
    dad = actor(c,"DAD",1110,T,A.merge(crouch,look=(.85,.9)))
    x,y = dad["hands"]["l"]
    box(c,x-56,y-14,59,73,"fff0d6",4)
    mia = actor(c,"MIA",1380,T,A.merge(relaxed(-1, "sad"),
                reach={"l": (-.16,-.47), "r": (.05,-.47)}))
    x,y = mia["hands"]["l"]
    S.comic(c,x+15,y-4,.40)
    steps = A.merge(relaxed(1,"scared"), reach={"l": (-.27,-.43), "r": (.25,-.43)})
    rig = actor(c,"LEO",1230,T,steps,mode="wobble")
    x,y = rig["hands"]["r"]
    line(c,((x-6,y+17),(x+9,y-15)),"4c3952",8)
    oval(c,x+11,y-19,10,12,"5c4d67")
    vlog(c,1505,T-105,False)
    box(c,1510,T-94,11,94,"534561",4)
    bubble(c,"c12_leo1",rig,1090,460)


def c13(c):
    S.park(c)
    seated(c,"DAD",988,1011,F,A.merge(A.hug_self(.1,1,"laugh"),look=(1,.1)))
    seated(c,"MOM",1295,1011,F,A.merge(A.talk(.1,-1),emo="smile",hold="phone"))
    rig = seated(c,"MIA",1136,1011,F,A.merge(A.talk(.1,1),emo="smile",hold="book"))
    S.comic(c,1140,964,.53)
    actor(c,"LEO",1215,1100,relaxed(-1, "smile"),mode="wobble")
    bubble(c,"c13_mia3",rig,820,210)


PANELS = [
    ("c01","Dad's finger hovers over the trapdoor button.", c01, CM.cam(1190,690,1.04)),
    ("c02","Sam lets Mom's call wait at 2 a.m.", c02, CM.cam(1225,819,1.66)),
    ("c03","Leo wakes up in the middle of a vlog.", c03, CM.cam(1185,800,1.75)),
    ("c04","Leo outlasts the last adult.", c04, CM.cam(1210,715,1.32)),
    ("c05","Leo points out the mall's last hiding spots.", c05, CM.cam(1210,798,1.46)),
    ("c06","A water balloon catches Rocco at the turn.", c06, CM.cam(1250,815,1.42)),
    ("c07","Mia tells Leo how it feels to be left out.", c07, CM.cam(1292,863,1.83)),
    ("c08","Leo puts Mia's comic on the castle gate.", c08, CM.cam(1325,861,1.61)),
    ("c09","Tom calls Jenna back to set.", c09, CM.cam(1340,850,1.63)),
    ("c10","Leo reads what Dad plans to do to Mia.", c10, CM.cam(1210,892,2.03)),
    ("c11","Leo guides Dad through the stadium maze.", c11, CM.cam(1230,708,1.15)),
    ("c12","Leo says his first word. Dad switches off REC.", c12, CM.cam(1200,595,1.78)),
    ("c13","Mia asks Leo to be in her next comic.", c13, CM.cam(1280,876,1.64)),
]


def sheet():
    QA.watch(I, heights=HEIGHT)
    width, height, gap = 512, 288, 12
    result = Image.new("RGB", (3*width+4*gap, 44+math.ceil(len(PANELS)/3)*334), "#211d2b")
    labels = ImageDraw.Draw(result)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf",17)
    labels.text((gap,12), "WHAT IF YOU WERE REBORN AS A FAMOUS YOUTUBER'S BABY?", font=font)
    caption_font = ImageFont.truetype("DejaVuSans-Bold.ttf",15)
    failures = []
    for i,(sid, caption, scene, camera) in enumerate(PANELS):
        sf = I.surf(CM.OW,CM.OH)
        c = cairo.Context(sf)
        CM.apply(c,camera)
        QA.begin(sid,wide=sid in {"c01","c04","c08","c10","c11"})
        scene(c)
        issues = QA.end()
        if issues:
            failures.extend((sid, code, detail) for code, detail in issues)
        row,col = divmod(i,3)
        x,y = gap+col*(width+gap),44+row*334
        result.paste(I.to_pil(sf).convert("RGB").resize((width,height),Image.Resampling.LANCZOS),(x,y))
        labels.text((x+3,y+height+8), f"{sid}  {caption}",font=caption_font)
    result.save(HERE/"out/storyboard.jpg",quality=94)
    for sid, code, detail in failures:
        print(sid, code, detail)
    print("Storyboard",result.size,len(PANELS),"panels",f"— {len(failures)} autoqa issues")
    return not failures


if __name__ == "__main__":
    raise SystemExit(0 if sheet() else 1)
