"""Lottery, live broadcast, and the cost of Ben's luck."""
import math
import random

from dataclasses import replace
from functools import lru_cache
from io import BytesIO

from PIL import ImageFilter

import cairo

import camera as CM
import emotion as E
from lcast import A, CAST, HEIGHT, I, K, cat, coin, draw, microphone, notebook, ticket
import lsets as S
from lsh_a import beat, bean, grip, smooth
from sets_kit import box, gradient, halo, label, line, oval, poly
from storyboard import car_key

F = S.F
STAGE = 1110


def register(r):
    # Action, set, world-space camera centre, zoom and framing.
    def cut(lid, rows, cues=()):
        r.cut(lid, [beat(stage, x, y, z, action, size, talk)
                    for action, stage, x, y, z, size, talk in rows],
              cues=cues)

    def w(action, stage, x=1200, y=745, z=1):
        return action, stage, x, y, z, "wide", False

    def m(action, stage, x, y, z=1.65):
        return action, stage, x, y, z, "medium", False

    def d(action, stage, x, y):
        return action, stage, x, y, 1.55, "medium", True

    cut("c05_n1", [w("fuel", "fuel", 1200, 750), w("buy", "shop", 1350, 835, 1.45),
                   m("pick", "shop", 1240, 856, 2.1)],
        [("dad buys", .45), ("he lets", .75)])
    cut("c05_n2", [m("odds", "draw_room", 1290, 710, 2.05), m("numbers", "draw_room", 1290, 667, 2.35),
                   w("match", "draw_room", 1300, 795, 1.3)],
        [("the tv", .43), ("then all", .75)])
    cut("c05_dad1", [d("won", "draw_room", 1160, 827)])
    cut("c05_n3", [w("faint", "draw_room", 1290, 895, 1.27)])
    cut("c05_n4", [w("crowd", "tourists", 1200, 745, .88), w("queue", "tourists", 1330, 822, 1.25)],
        [("luck tourists", .5)])
    cut("c05_n5", [m("rub", "house", 1220, 900), m("breath", "house", 1280, 900),
                   m("touch", "house", 1670, 950), m("cash", "house", 1690, 941, 2.25)],
        [("a man", .24), ("lily starts", .5), ("by lunch", .77)])
    cut("c05_n6", [w("news_air", "house", 1230, 450, 1.06), w("experiment", "lab_yard", 1280, 850, 1.4),
                   m("tally", "lab_yard", 1370, 805, 2.1), w("depart", "lab_yard", 1510, 925, 1.38)],
        [("a scientist", .24), ("he loses", .54), ("he asks", .78)])
    cut("c06_n1", [w("broadcast", "studio", 1200, 716, .95), w("live", "studio", 1170, 705, 1.31)],
        [("it's called", .47)])
    cut("c06_host1", [d("invite", "studio", 1510, 824)])
    cut("c06_n2", [w("ladder", "studio", 960, 842, 1.52), w("mirror", "studio", 970, 916, 1.64)],
        [("you smash", .49)])
    cut("c06_n3", [w("cats", "studio", 1200, 946, 1.1), m("key", "studio", 1320, 1045, 2.2),
                   w("prize", "studio", 1280, 848, 1.03)],
        [("the last", .33), ("the crowd", .67)])
    cut("c06_host2", [d("ratings", "studio", 1545, 821)])
    cut("c06_n4", [w("crack", "studio", 1480, 475, 1.65), w("swing", "studio", 1510, 724, 1.24)],
        [("a huge", .50)])
    cut("c07_n1", [w("sidestep", "studio", 1500, 790, 1.25), w("foot", "studio", 1595, 880, 1.45)],
        [("it lands", .56)])
    cut("c07_n2", [w("ambulance", "loading", 1250, 886, 1.37)])
    cut("c07_n3", [m("bedroom", "bedroom_night", 1220, 861), m("luck_book", "bedroom_night", 1154, 994, 7.0),
                   m("accident_book", "bedroom_night", 1272, 997, 7.0)],
        [("one page", .34), ("the other", .66)])
    cut("c07_n4", [m("graphs", "bedroom_night", 1215, 995, 5.8)])
    cut("c07_jay1", [d("free", "bedroom_night", 1130, 820)])
    cut("c07_n5", [m("realise", "bedroom_night", 1495, 861, 2.35), w("distance", "bedroom_night", 1250, 867, 1.52)],
        [("it comes", .5)])
    cut("c08_n1", [w("doubt", "hill", 1550, 1000, 1.5), w("bike", "hill", 1030, 952, 1.15),
                   w("swerve", "hill", 1480, 1025, 1.22)],
        [("the next day", .26), ("at the last", .67)])
    cut("c08_n2", [w("cast", "clinic", 1250, 887, 1.46), m("sign", "clinic", 1130, 929, 2.52)],
        [("he signs", .45)])
    cut("c08_jay1", [d("reassure", "clinic", 1240, 842)])
    cut("c08_n3", [m("hide", "school_hall", 1500, 879, 2.1)])
    cut("c08_n4", [w("roof", "roof", 1200, 813, 1.1), m("lunch", "roof", 1320, 934, 1.85)],
        [("you eat", .48)])
    cut("c08_n5", [w("grape", "cafeteria", 1270, 925, 1.44), w("pond", "pond", 1300, 895, 1.18),
                   w("stumble", "street", 1240, 914, 1.37)],
        [("the principal's", .33), ("everyone", .67)])
    cut("c09_n1", [w("box", "draw_room", 1220, 832, 1.34), m("plant", "draw_room", 1160, 854, 2.13),
                   w("sit", "draw_room", 1250, 889, 1.54)],
        [("his company", .34), ("he sits", .67)])
    cut("c09_dad1", [d("okay", "draw_room", 1260, 856)])
    cut("c09_n2", [m("letters", "draw_room", 1190, 920, 2.17), w("lawyers", "doorstep", 1310, 861, 1.36)],
        [("strangers", .49)])
    cut("c09_n2b", [w("shift", "doorstep", 1190, 844, 1.43), m("catalogue", "draw_room", 1515, 942, 1.91),
                    w("whisper", "night_kitchen", 1220, 864, 1.56)],
        [("lily stops", .33), ("at night", .67)])
    cut("c09_n3", [w("black_car", "doorstep", 1180, 865, 1.05), w("arrival", "doorstep", 1300, 861, 1.4)],
        [("a man", .45)])
    cut("c09_vance1", [d("offer", "doorstep", 1390, 831)])
    cut("c09_n4", [w("exchange", "market", 1210, 748, 1.05), w("green", "market", 1000, 715, 1.24),
                   w("red", "market", 1440, 786, 1.23)],
        [("every stock he", .39), ("every stock everyone", .72)])
    cut("c09_vance2", [d("smile", "market", 1250, 845)])
    cut("c09_n5", [m("billions", "market", 865, 620, 1.91), w("families", "newsroom", 1280, 776, 1.44),
                   w("jay_mom", "draw_room", 1260, 870, 1.5)],
        [("across the city", .33), ("jay's mom", .67)])
    cut("c09_n6", [m("tuesday", "newsroom", 1220, 773, 1.93), m("headline", "draw_room", 1190, 910, 2.33),
                   m("missed", "bedroom_night", 1440, 934, 2.04)],
        [("the newspapers", .32), ("you stop", .69)])

    if r.real:
        # Keep the short exchanges on screen for two seconds while retaining
        # their original WAV and lip-sync positions.
        for lid, use_lead in (("c05_dad1", False), ("c07_jay1", True), ("c08_jay1", True)):
            index = next(i for i, shot in enumerate(r.shots) if shot.line["id"] == lid)
            shot = r.shots[index]
            extra_frames = max(0, 60 - (shot.stop - shot.start))
            if use_lead:
                boundary = shot.start - extra_frames
                r.shots[index-1] = replace(r.shots[index-1], stop=boundary)
                r.shots[index] = replace(shot, start=boundary)
                r.starts[index] = boundary
            else:
                boundary = shot.stop + extra_frames
                r.shots[index] = replace(shot, stop=boundary)
                r.shots[index+1] = replace(r.shots[index+1], start=boundary)
                r.starts[index+1] = boundary


def actor(c, shot, rigs, who, point, pose, u, mood, scale=1, outfit=None):
    from lcore import speaking

    moods = [(0, mood)] if isinstance(mood, str) else [(f*shot.duration, name) for f, name in mood]
    state = E.arc(u, moods)
    blink = max(pose.get("blink", 0), state.get("blink", 0),
                E.blink_track(shot.start/30 + u, len(who)*7))
    mouth = speaking(shot, shot.start/30 + u) if shot.dialogue and shot.line["who"] == who else 0
    x, y = point
    rig = draw(c, who, x, y, A.merge(pose, state, blink=blink, mouth=mouth), scale, outfit=outfit)
    rigs[who] = rig
    return rig


def hand(pose, **targets):
    return A.merge(pose, reach={**pose.get("reach", {}), **targets})


def extra(c, x, y, height, pose, color, name="CROWD", hair=None):
    ch = I.Ch(name, color, hair=hair)
    K.shadow(c, x, y, height*.25)
    return I.draw_char(c, ch, x, y, height, pose, .22)


def note(c, x, y, title, subtitle="", size=1, angle=0):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(size, size)
    box(c, -102, -63, 207, 131, "998078", 5)
    box(c, -103, -67, 204, 130, "fff1d8", 4)
    label(c, title, 0, -32, 16, "55414d")
    label(c, subtitle, 0, -9, 12, "8e5c5f")
    for j in range(4):
        line(c, ((-84, 3+j*11), (70-j%3*10, 3+j*11)), "d4bdb1", 2)
    c.restore()


def chair(c, x, floor, seat):
    for dx in (-63, 47):
        box(c, x+dx, seat-7, 17, floor-seat+7, "805950", 4)
    box(c, x-65, seat-142, 130, 150, "a97864", 10)
    box(c, x-55, seat-132, 110, 113, "c49072", 7)
    box(c, x-68, seat-7, 136, 20, "d4a07d", 5)


def seated(c, shot, rigs, who, x, floor, seat, pose, u, mood):
    chair(c, x, floor, seat)
    return actor(c, shot, rigs, who, (x, floor),
                 K.seated_pose((x, seat), floor, HEIGHT[who], pose), u, mood)


def car(c, x, y, s=1, color="37313e", ambulance=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    K.shadow(c, 0, 0, 295)
    if ambulance:
        box(c, -270, -232, 340, 189, "f4e9dc", 17)
        poly(c, ((67,-184),(165,-184),(226,-114),(263,-103),(276,-52),(55,-52)), "f4e9dc")
        box(c, -268, -98, 538, 22, "c85a65", 4)
        box(c, -178, -176, 58, 19, "bd5461", 3)
        box(c, -159, -196, 20, 58, "bd5461", 3)
        box(c, 47, -245, 47, 16, "c85067", 5)
        box(c, -269, -207, 80, 105, "685c71", 7)
        poly(c, ((97,-171),(158,-171),(207,-116),(97,-116)), "6b7b8d")
        label(c, "AMBULANCE", -83, -59, 21, "8a5260")
    else:
        poly(c, ((-278,-108),(-170,-132),(-95,-202),(88,-200),(175,-135),
                 (258,-111),(281,-54),(251,-35),(-267,-35)), color)
        poly(c, ((-150,-132),(-88,-190),(78,-189),(151,-134)), "758097")
        line(c, ((-39,-188),(-39,-51)), "4c4656", 5)
        line(c, ((100,-171),(81,-51)), "4c4656", 5)
        line(c, ((-251,-87),(248,-86)), "90808c", 3)
        box(c, 244,-102,28,17,"ffdfab",4)
        box(c, -274,-103,23,17,"bc5969",4)
        box(c, 11,-111,27,5,"ccc0b8",2)
    for wx in (-169, 172):
        S.wheel_tire(c, wx, -36, 36)
    c.restore()


def fuel(c):
    K.pavement(c, "day")
    box(c, 850, 435, 1190, 567, "cfac99", 10)
    for x in (1170, 1470, 1770):
        K.window(c, x, 594, 248, 283, "day")
    K.door(c, 935, 1000, "74505b")
    box(c, 323, 387, 1270, 78, "91586a", 7)
    box(c, 335, 442, 1250, 27, "efd7ae", 6)
    label(c, "CORNER FUEL", 960, 438, 46, "fff2d4")
    for x in (421, 752):
        box(c, x, 462, 26, 594, "d2af9d", 5)
        box(c, x+24, 829, 86, 224, "a66167", 10)
        box(c, x+38, 848, 57, 54, "584a59", 8)
        line(c, ((x+108,870),(x+143,928),(x+136,1000),(x+110,966)), "564956", 8)


def tourists(c):
    S.house(c)
    palette = ("a38b78","695d64","997b70","827064","8c7779","a49376")
    rng = random.Random(52)
    for row in range(5):
        floor = 1082 + row*53
        base_height = 186+row*19
        for k in range(20):
            x = 34 + k*119 + (row%2)*47 + rng.uniform(-9,9)
            if k in (9,10) and row >= 2:
                x += (k-9.5)*64
            height = base_height * (.65, 1.12, .91, 1, 1.19, .78, 1.04)[(k+row*2)%7]
            if row < 3 and 1140 < x < 1430:
                continue
            facing = 1 if x < 1200 else -1
            phone = (k+row*3)%5 == 0
            pose = A.offer(facing, height=-.73, dist=.27) if phone else A.talk(k*.05, facing)
            rig = extra(c, x, floor, height, A.merge(pose, emo="happy"), palette[(k*5+row*3)%6],
                        hair=("cap",None,"long","bun","short")[((k*3)+row)%5])
            if phone:
                phone_shell(c, *rig["hands"]["r" if facing>0 else "l"], .24, back=True)
            if k in (3,16) and row == 3:
                hx,hy = rig["hands"]["r" if facing>0 else "l"]
                box(c,hx-65,hy-69,130,56,"e7d9bd",4)
                line(c,((hx,hy),(hx,hy-14)),"745c51",6)
                label(c,"TOUCH FOR LUCK?",hx,hy-37,12,"54464b")


def lab_yard(c):
    S.house(c)
    K.table(c, 1030, 945, 392, 1130)
    S.board_screen(c, 1130, 673, 465, 164, "COIN TEST", "")


def draw_room(c):
    S.kitchen(c)


def night_kitchen(c):
    K.draw_set(c, "kitchen", "night", table=False, pendant=False)
    K.pendant(c, 1320, 420, "night")
    halo(c, 1320, 860, 640, 380, "ffc68f", .33)


def doorstep(c):
    K.pavement(c, "night")
    K.sky(c, 0, 0, 2400, 900, "night")
    box(c, 694, 427, 1190, 650, "756171", 11)
    poly(c, ((632,442),(1216,200),(1950,442)), "4c405b")
    for y in range(458, 1060, 52):
        line(c, ((700,y),(1878,y)), "866c78", 3)
    K.window(c, 772, 577, 250, 238, "night")
    K.window(c, 1561, 577, 255, 238, "night")
    K.door(c, 1204, 1080, "694c61")
    box(c, 1114, 1070, 352, 28, "978091", 6)
    box(c, 1083, 1098, 408, 32, "847084", 6)
    box(c, 1462, 650, 26, 47, "bd9a7c", 5)
    halo(c, 1474, 681, 263, 286, "ffca92", .52)
    for x in (600, 1880):
        K.plant(c, x, 1080, 1.5)


def loading(c):
    K.pavement(c, "dusk")
    box(c, 378, 420, 1710, 632, "897287", 12)
    box(c, 842, 557, 664, 495, "67576c", 7)
    box(c, 880, 604, 582, 450, "b4a092", 8)
    label(c, "STUDIO  /  SERVICE EXIT", 1171, 539, 42, "ffdfbb")
    for x in (443, 1990):
        box(c, x, 775, 67, 240, "716071", 8)
        halo(c, x+35, 803, 135, 170, "ffd8a2", .37)


def clinic(c):
    K.room(c, "dcd5d5", "afaaaf", "c9b8af")
    K.window(c, 1360, 420, 450, 291, "day")
    K.cabinet(c, 470, 832, 514, 1000, "a69f9d", 3)
    box(c, 639, 488, 214, 225, "eee3d8", 8)
    label(c, "FIRST AID", 746, 542, 26, "786778")
    box(c, 714, 571, 64, 22, "ab6674", 3)
    box(c, 735, 550, 22, 65, "ab6674", 3)
    K.table(c, 1740, 897, 221)


def roof(c):
    K.sky(c, 0, 0, 2400, 1350, "day")
    rng = random.Random(38)
    for x in range(-74, 2400, 110):
        h = rng.randint(90,350)
        box(c, x, 889-h, 98, h, rng.choice(("a6a5b2","9c99ac","b39fad")), 3)
        for row in range(int(h/31)-1):
            for dx in (16, 42, 68):
                box(c, x+dx, 909-h+row*31, 13, 12, "e6cabb", 2)
    poly(c, ((0,932),(2400,932),(2400,1350),(0,1350)), "9a929e")
    box(c, 0, 843, 2400, 91, "c0a5a4", 3)
    for x in range(40, 2400, 131):
        line(c, ((x,706),(x,855)), "706c7e", 9)
    for y in (711, 769):
        line(c, ((0,y),(2400,y)), "837887", 10)
    for x,y in ((480,1030),(1730,1020),(1935,995)):
        box(c,x,y-87,145,87,"737082",7)
        box(c,x-9,y-99,164,21,"bab1b5",7)
        for yy in range(y-74,y-8,13):
            line(c,((x+12,yy),(x+133,yy)),"a39da8",3)


def school_hall(c):
    K.room(c, "cbbfb1", "a88e85")
    for x in range(420, 2030, 125):
        box(c,x,495,116,507,"96a397" if x%3 else "a99d8d",6)
        for y in (526,540,554):
            line(c,((x+29,y),(x+86,y)),"6f7776",3)
        box(c,x+87,703,8,42,"687276",3)
    box(c,1345,550,147,107,"e9d6b6",4)
    label(c,"BOOK FAIR",1418,614,20,"655461")
    for x, d, color in ((1025,-1,"a68e78"),(1770,1,"77706b"),(1990,1,"8b816b")):
        extra(c,x,1065,273,walking(.6,d),color,hair="short")


def cafeteria(c):
    K.room(c, "e6c5ae", "b68e83")
    for x in (419, 1510):
        K.window(c, x, 394, 451, 291, "day")
        for dx, color in ((-60,"8b7770"),(99,"8c846c")):
            chair(c,x+dx,1057,956)
            pose = K.seated_pose((x+dx,956),1057,268,A.talk(.13,1 if dx < 0 else -1))
            extra(c,x+dx,1057,268,pose,color,hair="short")
        K.table(c, x+43, 941, 359)
        for dx in (-60,99):
            oval(c,x+dx,939,28,8,"f5dfc4")
            oval(c,x+dx+4,935,12,5,"b58b61")
    K.cabinet(c, 912, 780, 502, 1000, "a68677", 3)
    box(c, 950, 500, 427, 124, "f6dcb7", 7)
    label(c, "SCHOOL LUNCH", 1163, 574, 38, "74596a")
    for x in (981,1090,1220,1330):
        box(c,x,756,72,23,"b99b7e",3)
        for j in range(4):
            oval(c,x+10+j*16,753,8,6,("c69058","87915e")[j%2])


def pond(c):
    K.sky(c, 0, 0, 2400, 1350, "day")
    gradient(c,0,682,2400,668,"a5ae87","839a7f")
    for x in range(110,2400,310):
        K.plant(c,x,741,2.2)
    poly(c, ((0,896),(776,871),(1230,1026),(1430,1232),(0,1326)), "af9e9a")
    oval(c, 1670, 1119, 568, 213, "6f8f9a")
    oval(c, 1710, 1120, 510, 190, "82a6ab")
    for x,y in ((1410,1074),(1720,1206),(1980,1098),(2050,1170)):
        line(c, ((x-65,y),(x+60,y-2)), "abc8c4", 4)


def newsroom(c):
    K.room(c, "978999", "746879", "9b909b")
    K.table(c, 900, 1004, 644)
    box(c, 749, 515, 901, 466, "514859", 19)
    box(c, 766, 532, 867, 423, "333044", 9)
    box(c, 1152, 957, 100, 37, "5b5263", 5)


SETS = dict(fuel=fuel, tourists=tourists, lab_yard=lab_yard, draw_room=draw_room,
            night_kitchen=night_kitchen, doorstep=doorstep, loading=loading, clinic=clinic,
            roof=roof, cafeteria=cafeteria, pond=pond, newsroom=newsroom)


SETS["school_hall"] = school_hall


def studio_background(c):
    S.studio(c, audience=False)


SETS["studio"] = studio_background


@lru_cache(maxsize=1)
def studio_audience():
    surface=I.surf(S.W,S.H)
    c=cairo.Context(surface)
    for row, (floor, height) in enumerate(((1234,310),(1350,366),(1450,410))):
        box(c,0,floor-18,S.W,55,"55495c",5)
        for x in range(-40+row*88,2490,160+row*27):
            if row<2 and 430<x<1930:
                continue
            seat=floor-height*.32
            oval(c,x,seat-height*.53,height*.126,height*.134,"23212c")
            box(c,x-height*.17,seat-height*.40,height*.34,height*.42,"7e687a",22)
            box(c,x-height*.18,seat-height*.24,height*.36,height*.29,"54435e",18)
            line(c,((x-height*.12,seat),(x-height*.13,floor)),"49394e",8)
            line(c,((x+height*.12,seat),(x+height*.13,floor)),"49394e",8)
    buf=BytesIO()
    I.to_pil(surface).convert("RGBA").filter(ImageFilter.GaussianBlur(5)).save(buf,format="PNG")
    buf.seek(0)
    return cairo.ImageSurface.create_from_png(buf)


def bake(stage):
    surface = I.surf(S.W, S.H)
    SETS[stage](cairo.Context(surface))
    return I.to_pil(surface).convert("RGB")


def phone_shell(c, x, y, s=1, back=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    box(c, -48, -139, 96, 153, "403643", 12)
    box(c, -41, -132, 82, 138, "645865" if back else "efe2db", 8)
    if back:
        oval(c, -25, -114, 8, 8, "2d2939")
    else:
        label(c, "MISSED CALLS", 0, -105, 9, "756479")
        for j in range(3):
            label(c, "JAY", -8, -81+j*23, 14, "57485e")
            oval(c, 27, -86+j*23, 4, 4, "b76577")
        box(c,-14,-5,28,3,"9a8291",2)
    c.restore()


def walking(u, direction=1, speed=.8):
    pose = I.walk(u, speed, facing=direction)
    swing = .035*math.sin(u*10*speed)*direction
    return hand(pose,l=(-.21+swing,-.34),r=(.21-swing,-.34))


def lottery_tv(c, count, odds=False):
    S.board_screen(c, 1050, 511, 510, 222, "CITY DRAW  /  JACKPOT", "")
    box(c, 1283, 733, 39, 27, "665766", 4)
    box(c, 1235, 755, 136, 12, "705d64", 5)
    if odds:
        label(c, "JACKPOT ODDS", 1305, 648, 24, "ecd1be")
        label(c, "1 IN 292,000,000", 1305, 697, 38, "a2dfb0")
        return
    for j, number in enumerate(("04", "12", "23", "31", "49", "07")):
        x = 1112+j*77
        oval(c, x, 675, 29, 29, "bdddb0" if j < count else "51495e")
        if j < count:
            label(c, number, x, 686, 28, "343746")


def falling(c, shot, rigs, who, x, floor, fraction, u, direction=1, support=0):
    # Rotate around the planted soles and draw a new ground shadow once down.
    h = HEIGHT[who]
    c.save()
    c.translate(x, floor)
    c.rotate(direction * (math.pi/2 - support) * fraction)
    pose = hand(bean(0, look=(.2*direction,-.6), blink=smooth((fraction-.56)*2.6), root_y=.15*fraction),
                l=(-.23,-.53), r=(.24,-.48))
    rig = actor(c, shot, rigs, who, (0, 0), pose, u, [(0,"shock"),(.45,"sad")])
    if who == "DAD":
        grip(c, who, rig, "r", lambda c,hx,hy: ticket(c,hx+22,hy-10,.65))
    c.restore()


def lottery(c, shot, u, p, rigs):
    a = shot.action
    if a == "fuel":
        car(c, 1610, 1148, .84, "865965")
        actor(c, shot, rigs, "DAD", (813+161*p, 1120), walking(u), u, "smile", .85)
        actor(c, shot, rigs, "BEN", (635+161*p, 1120), walking(u), u, "happy", .85)
        return
    if a in {"buy", "pick"}:
        extra(c, 1460, 1002, 415, A.merge(A.offer(-1), emo="smile"), "9a7562", hair="cap")
        K.cabinet(c, 1340, 893, 220, 1020, "74917f", 2)
        dad = actor(c, shot, rigs, "DAD", (1585, F), hand(bean(-1), l=(-.31,-.47)), u, "smile")
        ben = actor(c, shot, rigs, "BEN", (1155, F),
                    hand(bean(1, look=(.85,.55)), r=(.36,-.57-.04*math.sin(u*6))), u, "happy")
        if a == "buy":
            grip(c, "DAD", dad, "l", lambda c,x,y: ticket(c,x-28,y-18,.66))
        else:
            x,y = ben["hands"]["r"]
            ticket(c, x+53, y+4, .99)
            line(c, ((x-7,y-20),(x+23,y+14)), "a66a52", 6)
        return
    if a in {"odds", "numbers", "match", "won", "faint"}:
        c.save()
        if a=="faint":
            c.translate(0,-82)
        lottery_tv(c, 6 if a in {"match","won","faint"} else 1+int(p>.49), a=="odds")
        c.restore()
        if a in {"odds", "numbers"}:
            return
        if a == "faint":
            f1, f2 = smooth(p*4.1), smooth((p-.26)*4.45)
            falling(c, shot, rigs, "DAD", 1020, F-14, f1, u, support=.09)
            falling(c, shot, rigs, "MOM", 1690-158*f2, F-6-41*f2, f2, u, -1, .16)
            actor(c, shot, rigs, "BEN", (1810, F), A.hands_on_head(u,-1), u, "shock", .98)
            return
        dad = actor(c, shot, rigs, "DAD", (1005, F),
                    hand(A.fist_pump(u,1) if a=="won" else bean(1),
                         r=(.30,-.68-.09*smooth(p))), u, [(0,"shock"),(.38,"happy")])
        grip(c, "DAD", dad, "r", lambda c,x,y: ticket(c,x+30,y-16,.80))
        if a == "match":
            actor(c, shot, rigs, "BEN", (1530, F), A.recoil(-1), u, [(0,"shock"),(.62,"happy")])
            actor(c, shot, rigs, "MOM", (1807, F), A.hands_on_head(u,-1), u, "happy")
        return
    if a in {"crowd", "queue"}:
        actor(c, shot, rigs, "BEN", (1290, 1017), A.hug_self(u,-1), u, "shock", .91)
        return
    if a in {"rub","breath"}:
        ben = actor(c, shot, rigs, "BEN", (1300, 1130), bean(-1, look=(-.55,-.15)), u,
                    [(0,"smile"),(.7,"shock")])
        hx, hy, radius = ben["head"]
        x = 1052 if a == "rub" else 1000
        h = 401 if a=="rub" else 442
        target = (hx-radius*.67+17*math.sin(u*6), hy-radius*.80) if a=="rub" else (hx-radius-70,hy+36)
        rig = extra(c, x, 1130, h, hand(A.talk(u,1), r=A.to_reach(x,1130,h,target)),
                    "9d7884" if a=="rub" else "877467", hair="bun" if a=="rub" else "cap")
        if a == "breath":
            tx, ty = rig["hands"]["r"]
            ticket(c, tx+14,ty-6,.60)
            for dy in (-8, 5, 17):
                line(c, ((hx-radius*.68-5,hy+29+dy),(tx+54+8*math.sin(u*8+dy),ty+dy)),
                     "f2e4da", 2.4)
        return
    if a in {"touch","cash"}:
        K.table(c, 1458, 1009, 450, 1130)
        box(c,1509,893,196,116,"f2d7a5",6)
        label(c,"$1 A TOUCH",1607,949,28,"684750")
        box(c,1737,900,83,109,"b8b3a3",16)
        box(c,1742,893,73,13,"8a756e",5)
        rng = random.Random(200)
        for j in range(int((4 if a=="touch" else 10)+p*10)):
            x,y = 1752+rng.random()*35, 995-j*4
            box(c,x,y,28,9,"82926b" if j%2 else "a9b889",2)
        line(c,((1750,910),(1748,992)),"f4e8d5",4)
        label(c, "$"+str(int(400 if a=="cash" else 35+185*p)),1779,974,16,"524855")
        actor(c, shot, rigs, "LILY", (1430,1130), A.offer(1,dist=.32), u, "happy")
        return
    if a == "news_air":
        for x,y,s,direction in ((910,264,1,1),(1740,426,.77,-1)):
            helicopter(c,x+250*p*direction,y+17*math.sin(u*2),s,direction,u)
        return

    actor(c, shot, rigs, "BEN", (1015,1130), bean(1,look=(.75,-.15)), u, "neutral", .92)
    x = 1650+280*p if a=="depart" else 1630
    pose = walking(u,1) if a=="depart" else hand(bean(-1), l=(-.29,-.56+.06*math.sin(u*13)))
    lab = extra(c,x,1130,442,A.merge(pose,emo="sad" if a=="depart" else "neutral"),
                "e6dfda",hair="short")
    cx,cy = lab["collar"]
    line(c,((cx-22,cy+12),(cx+1,cy+64),(cx+23,cy+12)),"ad9ea8",4)
    box(c,cx+15,cy+61,24,14,"a79bab",2)
    if a=="depart":
        sx,sy=lab["hands"]["r"]
        box(c,sx-15,sy-3,30,19,"63535d",5)
        box(c,sx-44,sy+11,88,94,"80675f",11)
        label(c,"0 / 1000 WINS",1362,808,37,"bce2ae")
        box(c,sx-34,sy+24,68,65,"997e72",6)
    else:
        hx,hy = lab["hands"]["l"]
        arc = (u*2.7)%1
        coin(c,hx-24*arc,hy-275*arc*(1-arc),13, arc<.5)
        label(c,f"0 / {1000 if a=='tally' else int(1000*p)} WINS",1362,808,37,"bce2ae")


def helicopter(c,x,y,s,d,u):
    c.save()
    c.translate(x,y)
    c.scale(d*s,s)
    poly(c,((-57,-8),(-157,-53),(-174,-44),(-151,-15),(-48,27)),"867286")
    oval(c,6,0,76,38,"66586c")
    oval(c,42,-7,37,25,"a1abb8")
    box(c,-48,9,81,19,"ba6971",3)
    label(c,"NEWS", -10,24,14,"fff1d9")
    line(c,((-40,29),(-51,48),(59,48),(53,32)),"53465c",5)
    line(c,((0,-32),(0,-61)),"564758",6)
    line(c,((-132*math.cos(u*34),-61),(132*math.cos(u*34),-61)),"5c4d61",5)
    line(c,((-164,-55),(-163,-25)),"69536a",4)
    c.restore()


def stage_light(c,x,y,angle=0,glow=True):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    if glow:
        halo(c, 0, 66, 154, 172, "ffca92", .34)
    poly(c,((-39,-43),(37,-43),(55,36),(-55,36)),"514658")
    box(c,-36,-35,72,13,"817288",5)
    oval(c,0,36,55,17,"c5a18e")
    oval(c,0,42,42,11,"ffdeac")
    c.restore()


def studio_scene(c, shot, u, p, rigs):
    a = shot.action
    if a == "live":
        S.board_screen(c,1040,676,405,115,"LIVE VIEWERS","10,000,000")
    if a == "crack":
        line(c,((1510,332),(1510,419),(1536,448)),"433749",8)
        line(c,((1630,332),(1629,407),(1604,432)),"403544",8)
        stage_light(c,1559,480,.18+.12*p)
        S.lightning(c,((1626,404),(1648,421),(1612,451),(1631,472)),4)
        return
    if a == "key":
        x=1240+186*p
        moving_cat(c,x,1132,1.82,u)
        car_key(c,x+43*1.82,1132-40*1.82,1.12)
        return
    if a in {"ladder","mirror","cats","prize","broadcast","live","invite"}:
        ladder_x=1010 if a=="ladder" else 622
        for d in (-1,1):
            line(c,((ladder_x+18+d*17,STAGE-410),(ladder_x+38+d*130,STAGE-29)),"887384",12)
        S.stage_ladder(c,ladder_x,STAGE)
    if a in {"crack","swing","sidestep"}:
        theta = .48*math.sin((u+(.42 if a=="sidestep" else 0))*3.6)
        drop = smooth((p-.61)*2.7) if a=="sidestep" else 0
        swing_x,swing_y=1510+240*math.sin(theta),332+240*math.cos(theta)
        x,y=swing_x*(1-drop)+1706*drop,swing_y*(1-drop)+1008*drop
        line(c,((1510,332),(1510+240*math.sin(theta),332+240*math.cos(theta))),"403546",7)
        stage_light(c,x,y,theta)
    if a in {"cats","prize"}:
        for j in range(13):
            x=465+j*113+p*180
            y=1153+(j%2)*40
            moving_cat(c,x,y,1.42,u+j*.19)
            if j==12:
                car_key(c,x+61,y-57,.75)
        if a=="prize":
            car(c,1031,1091,1.24,"955e77")
            for j in range(25):
                particles(c,j,u,1050,785,spiral=True)
    if a == "mirror":
        mx=1223
        if p < .43:
            K.shadow(c,mx,STAGE,105)
            box(c,mx-67,STAGE-320,134,302,"a98170",11)
            box(c,mx-56,STAGE-309,112,274,"cfc7d5",8)
            line(c,((mx-44,876),(mx+40,820)),"f0e5e5",8)
            for dx in (-1,1):
                line(c,((mx+dx*49,943),(mx+dx*82,STAGE)),"8f6e68",10)
        else:
            S.mirror(c,mx,STAGE)
            coin(c,mx+27,1058,24)
            for j in range(13):
                particles(c,j,(p-.43)*2,mx,946,shards=True)
    if a == "ladder":
        x=795+420*smooth(p)
        actor(c,shot,rigs,"BEN",(x,STAGE),walking(u),u,"happy")
        if p>.32:
            for j in range(31):
                particles(c,j,(p-.32)*2.8,925,729,spiral=True)
        return
    if a == "mirror":
        swing=smooth(p/.43)
        pose=hand(bean(1),r=(.27+.12*swing,-.93+.42*swing))
        ben=actor(c,shot,rigs,"BEN",(1070,STAGE),pose,u,"shock")
        x,y=ben["hands"]["r"]
        line(c,((x,y),(x+46+24*swing,y-86+87*swing)),"876255",12)
        box(c,x+19+24*swing,y-96+87*swing,55,20,"756677",5)
        return
    if a in {"sidestep", "foot", "swing"}:
        x=1470-260*(smooth(p*2.6) if a=="sidestep" else int(a=="foot"))
        actor(c,shot,rigs,"BEN",(x,STAGE),walking(u,-1) if a=="sidestep" else A.recoil(1),u,"scared")
    elif a not in {"ratings","invite","prize"}:
        actor(c,shot,rigs,"BEN",(1300,STAGE),A.hug_self(u,-1) if a=="live" else bean(1),u,"smile")
    if a != "cats":
        hx=1720 if a not in {"broadcast","prize"} else 1600
        host=actor(c,shot,rigs,"HOST",(hx,STAGE),
                   hand(A.recoil(-1) if a=="foot" else A.talk(u,-1,.85),l=(-.20,-.67)),
                   u,"scared" if a=="foot" else "shock" if a in {"swing","sidestep"} else "happy")
        if a=="foot":
            stage_light(c,1706,1093-85*(1-smooth(p*4)), -1.35, False)
        grip(c,"HOST",host,"l",lambda c,x,y: microphone(c,x,y,1.16))


def moving_cat(c,x,y,s,u):
    # The tail and all four legs share the body's transform.
    c.save()
    K.shadow(c,x,y,39*s)
    c.translate(x,y)
    c.scale(s,s)
    stride=math.sin(u*12)
    for j,hip in enumerate((-24,16,-20,20)):
        advance=stride*(1 if j in (0,3) else -1)*10
        line(c,((hip,-30),(hip+advance*.55,-15),(hip+advance,-4)),
             "26222e" if j<2 else "3c3546",7)
    c.save()
    c.rectangle(-75,-78,136,53)
    c.clip()
    cat(c,0,0)
    c.restore()
    oval(c,-4,-29,29,11,"302a38")
    c.restore()


def particles(c,j,t,x,y,*,spiral=False,shards=False):
    phase=j*2.399
    speed=50+j%7*38
    xx=x+math.cos(phase)*speed*t
    yy=y-(85+j%6*29)*t+(106 if spiral else 238)*t*t
    if yy>1130:
        yy=1130
    color=("efb974","e8abc3","f4ddac","bab0d4")[j%4]
    if shards:
        poly(c,((xx,yy),(xx+17,yy+4),(xx+4,yy-17)),"e0d5dc")
    else:
        line(c,((xx,yy),(xx+11*math.cos(phase+t*8),yy+9*math.sin(phase+t*8))),color,5)


def spread(c,x,y,s,title):
    c.save()
    c.translate(x,y)
    c.transform(cairo.Matrix(1,0,-.27,.56,0,0))
    oval(c,1,12*s,81*s,62*s,"617b9f")
    notebook(c,0,0,s,title,("2","4","8"))
    c.restore()


def turn(c,shot,u,p,rigs):
    a=shot.action
    if a=="ambulance":
        car(c,1490,1120,1.38,ambulance=True)
        x=855+420*smooth(p)
        c.save()
        c.rectangle(0,0,1175,1350)
        c.clip()
        # The rolling bed and patient's transform share the same anchor.
        for dx in (-134,128):
            line(c,((x+dx,968),(x+dx*.86,1094)),"77717c",11)
            oval(c,x+dx*.86,1100,14,14,"4b4352")
        line(c,((x-131,976),(x+129,1084)),"746778",8)
        line(c,((x+126,976),(x-129,1084)),"746778",8)
        box(c,x-175,937,377,46,"a7919c",11)
        box(c,x-170,928,365,27,"e3d1cb",11)
        oval(c,x-119,928,51,19,"f7e2d2")
        c.save()
        c.translate(x+204,871)
        c.rotate(-math.pi/2)
        actor(c,shot,rigs,"HOST",(0,0),hand(bean(0),l=(-.2,-.58),r=(.15,-.44)),u,"smile",.88)
        c.restore()
        box(c,x-41,882,225,48,"b4a39f",13)
        extra(c,x-255,1120,440,A.merge(walking(u),emo="neutral",
                                       reach={"r":(.22,-.42)}),"8d7479")
        c.restore()
        box(c,522,893,88,56,"57495c",7)
        line(c,((563,943),(509,1116),(563,945),(611,1116)),"635365",7)
        return

    ben = a in {"bedroom","realise","distance"}
    jay = a in {"bedroom","free","distance"}
    shift=16*(1-smooth(p)) if a=="bedroom" else 0
    poly(c,((1045,966),(1451,966),(1480,1019),(1036,1019)),"809ec5")
    for x in range(1070,1450,48):
        line(c,((x,968),(x+13,1018)),"a4b8d4",2)
    line(c,((1038,1019),(1479,1019)),"99afd0",3)
    spread(c,1154-shift,994,.55,"YOUR LUCK")
    spread(c,1272+shift,997,.55,"ACCIDENTS NEAR YOU")
    if jay:
        pose=hand(bean(1,look=(.82,.35)),r=(.37,-.48)) if a=="bedroom" else A.talk(u,1,.3)
        actor(c,shot,rigs,"JAY",(943,F),pose,u,"sad")
    if ben:
        pose=A.recoil(-1) if a=="realise" and p<.40 else A.look_down_shame(-1)
        actor(c,shot,rigs,"BEN",(1514 if a!="distance" else 1560,F),pose,u,
              [(0,"shock"),(.42,"shame")] if a=="realise" else "sad")


def bike_at(c,x,y,u,angle):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    K.bicycle(c,0,0,.90,"a76666")
    for dx in (-57,55):
        line(c,((dx-9*math.sin(u*20),-25),(dx+9*math.sin(u*20),-12)),"c0afb7",2)
    c.restore()


def injury(c,shot,u,p,rigs):
    a=shot.action
    if a in {"doubt","bike","swerve"}:
        x=1365+72*smooth(p) if a=="swerve" else 1370
        y=S.hill_y(x)+59
        actors = [("BEN",x,y,A.recoil(-1) if a!="doubt" else A.hug_self(u,-1))]
        if a=="swerve":
            actors.append(("JAY",1688,S.hill_y(1688)+93,A.recoil(-1)))
        for who,xx,yy,pose in actors:
            actor(c,shot,rigs,who,(xx,yy),pose,u,"scared")
        if a in {"bike","swerve"}:
            bx=485+690*p if a=="bike" else 1175+409*p
            by=S.hill_y(bx)+68+(38*smooth((p-.25)/.57) if a=="swerve" else 0)
            bike_at(c,bx,by,u,.137-.24*smooth((p-.27)*3) if a=="swerve" else .137)
        return
    if a in {"cast","sign","reassure","hide"}:
        if a!="hide":
            pose=hand(bean(0,look=(.36,.49)),r=(.06,-.51),
                      l=(-.10+.019*math.sin(u*7),-.49)) if a=="sign" else hand(A.talk(u,1,.28),r=(.05,-.52))
            jay=actor(c,shot,rigs,"JAY",(1120,F),pose,u,"smile" if a=="reassure" else "sad")
            cx,cy=jay["collar"]
            wx,wy=jay["hands"]["r"]
            wx -= 42
            line(c,((cx-25,cy+2),(wx+33,wy+26),(cx+24,cy+4)),"77635d",8)
            box(c,wx-18,wy-14,72,36,"b19e97",10)
            box(c,wx-17,wy-17,70,34,"f4e9dc",10)
            for dx in (0,15,31):
                line(c,((wx+dx-7,wy-15),(wx+dx+7,wy+15)),"d6c6bc",2)
            if a=="sign":
                px,py=jay["hands"]["l"]
                line(c,((px-5,py-17),(wx+20+7*math.sin(u*7),wy+5)),"755972",5)
            if a!="sign" or p>.50:
                label(c,"ow",wx+19,wy+6,15,"71576b")
        if a in {"cast","hide"}:
            actor(c,shot,rigs,"BEN",(1511,F),A.look_down_shame(-1),u,"shame")
        return
    if a in {"roof","lunch"}:
        rig=seated(c,shot,rigs,"BEN",1280,F,1001,
                   hand(bean(-1,look=(-.16,.40)),l=(-.22+.053*smooth(p),-.39-.26*smooth(p))),u,"sad")
        def sandwich(c,x,y):
            poly(c,((x-19,y+2),(x+22,y-24),(x+26,y+8)),"e2ad75")
            line(c,((x-10,y+3),(x+24,y+1)),"77936a",5)
        box(c,1394,1091,85,40,"947275",7)
        box(c,1391,1086,91,13,"c58a79",4)
        line(c,((1422,1090),(1425,1078),(1446,1078),(1450,1090)),"e0bca5",4)
        grip(c,"BEN",rig,"l",sandwich)
        return
    if a=="grape":
        oval(c,1143,F-5,10,8,"9b6e99")
        slip=smooth((p-.13)/.40)
        settle=smooth((p-.53)/.28)
        x=1143+151*slip
        # Keep the rig's shadow on the floor while its hips arc and settle.
        rise=133*slip-73*math.sin(math.pi*slip)
        pose=A.merge(hand(A.recoil(1),r=(.36,-.63)),emo="shock",
                     root_y=rise/398, lean=-.83*slip+.65*settle,
                     ankles={"l":(.03+.21*slip,-.28*slip+.17*settle),
                             "r":(.13+.27*slip,-.36*slip+.25*settle)})
        lady=I.Ch("LUNCH LADY","ae8273",hair="bun")
        rig=I.draw_char(c,lady,x,F,398,pose,.22)
        tx,ty=rig["hands"]["r"]
        loose=I.clamp((p-.21)/.67)
        if loose:
            tx=1285+320*loose
            ty=854-360*math.sin(math.pi*loose)+237*loose
        c.save()
        c.translate(tx,ty)
        c.rotate(loose*math.tau*.55)
        box(c,-62,-7,124,16,"8d6e7b",5)
        c.restore()
        for j in range(5):
            oval(c,tx-38+j*15+(j-2)*52*loose,
                 ty-13-(60+j*14)*math.sin(math.pi*loose),11,7,
                 ("d1a275","ab715d","84956e")[j%3])
        for i,(kid_x,kid_y) in enumerate(((760,1090),(1770,1115))):
            gasp=smooth((p-.2-i*.035)/.22)
            extra(c,kid_x,kid_y,260,hand(bean(1 if i==0 else -1,
                  emo="shock" if gasp>.13 else "neutral"),
                  l=(-.16-.08*gasp,-.16-.50*gasp),
                  r=(.15+.08*gasp,-.16-.52*gasp)),("917981","87816d")[i],hair="short")
        return
    if a=="pond":
        f=smooth(p)
        extra(c,675+383*f,1137,440,A.merge(I.run(u,.9),emo="shock"),"978373",hair="short")
        c.save()
        if p>.54:
            c.move_to(0,0)
            c.line_to(2400,0)
            c.line_to(2400,1078)
            c.line_to(0,1078)
            c.close_path()
            c.clip()
        car(c,890+560*f,1039+118*f,.82,"8b758b")
        c.restore()
        if p>.49:
            for j in range(23):
                dx=(j-11)*12
                yy=1075-(1-abs(p-.67)*2.8)*((j*31)%104)
                oval(c,1406+dx*(1+p),yy,3+j%5,7+j%6,"d3e5dc")
            line(c,((1212,1084),(1405,1107),(1651,1096)),"b6d2cb",6)
        return
    actor(c,shot,rigs,"BEN",(975+395*p,1150),walking(u),u,"shame")
    for j,(x,y) in enumerate(((1450,1060),(1770,1153))):
        pose=A.recoil(1-j*2)
        f=smooth((p-j*.39)*1.8)
        c.save()
        c.translate(x+43*f,y)
        c.rotate((.33 if j==0 else -.43)*f)
        extra(c,0,0,345 if j==0 else 434,A.merge(pose,emo="shock"),("a38a79","85747a")[j],hair="long")
        c.restore()


def office_box(c,x,y,s=1):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    poly(c,((-112,-65),(78,-63),(112,-37),(-86,-36)),"9c745e")
    K.plant(c,-44,-44,.7)
    K.cup(c,51,-49,"b19f9a",.85)
    poly(c,((-112,-64),(-87,-37),(-87,58),(-112,31)),"a47a61")
    box(c,-88,-40,197,99,"c89671",5)
    line(c,((-83,-30),(104,-30)),"dfae85",3)
    box(c,-11,-17,43,9,"896758",4)
    c.restore()


def newscast(c,p,headline):
    box(c,777,544,845,399,"6f607a",9)
    gradient(c,778,545,843,398,"81728b","584c66")
    for x in range(845,1570,81):
        h=91+(x*31)%127
        box(c,x,852-h,66,h,"82768a",4)
        for j in range(int(h/30)):
            box(c,x+13,872-h+j*27,13,10,"c1a59d",2)
    extra(c,1165,899,281,A.merge(A.talk(p*3),emo="sad"),"947b78",hair="long")
    box(c,777,839,845,97,"d2a8a2",3)
    box(c,777,839,115,97,"955769",3)
    label(c,"CITY",834,894,21,"fff1d9")
    label(c,headline,1253,883,31,"554254")
    label(c,"MARKET CLOSE  •  CITY NEWS",1253,918,17,"704e60")


def home_and_market(c,shot,u,p,rigs):
    a=shot.action
    if a in {"box","plant"}:
        dad=actor(c,shot,rigs,"DAD",(1080+(180*p if a=="box" else 80),F),
                  hand(walking(u) if a=="box" else bean(-1),l=(-.232,-.4),r=(.23,-.4)),
                  u,[(0,"sad"),(.71,"smile")])
        lx,ly=dad["hands"]["l"]
        rx,ry=dad["hands"]["r"]
        office_box(c,(lx+rx)/2,(ly+ry)/2-26)
        for x,y in ((lx,ly),(rx,ry)):
            I._mitten(c,CAST["DAD"],x,y,HEIGHT["DAD"],0,grip=True)
        if a=="box":
            actor(c,shot,rigs,"BEN",(1555,F),A.hug_self(u,-1),u,"shock")
        return
    if a in {"sit","okay","letters","catalogue","whisper","jay_mom","headline"}:
        if a in {"sit","okay","whisper"}:
            seated(c,shot,rigs,"DAD",1125,F,966,A.talk(u,1,.2),u,"smile" if a=="okay" else "sad")
        if a in {"sit","whisper"}:
            if a=="whisper":
                seated(c,shot,rigs,"MOM",1375,F,972,A.hug_self(u,-1),u,"sad")
            else:
                actor(c,shot,rigs,"BEN",(1525,F),A.hug_self(u,-1),u,"sad")

        if a=="jay_mom":
            extra(c,1040,F,426,A.merge(A.slump(1),emo="sad"),"a68080",hair="bun")
            actor(c,shot,rigs,"JAY",(1324,F),A.look_down_shame(-1),u,"sad")
        S.kitchen_table(c)
        if a in {"sit","okay"}:
            office_box(c,1325,890,.62)
        if a in {"letters","catalogue","headline","jay_mom","whisper"}:
            poly(c,((983,884),(1417,884),(1466,931),(928,931)),"ca987f")
            line(c,((928,931),(1466,931)),"e4b597",4)
        if a=="letters":
            for j in range(3+int(p*8)):
                c.save()
                c.translate(1143+(j%3)*63,906-j*1.3)
                c.transform(cairo.Matrix(1,0,-.19,.41,0,0))
                note(c,0,0,"NOTICE OF CLAIM","CITY CIVIL COURT",.72,(j%5-2)*.12)
                c.restore()
        if a=="catalogue":
            slide=smooth(p)
            x=1460+93*slide
            y=925+66*slide
            box(c,1476,965,117,141,"9d796e",8)
            box(c,1480,957,111,22,"82615d",8)
            box(c,1496,981,80,109,"b88d76",5)
            pose=hand(bean(-1, look=(-.54,.36)),
                      l=A.to_reach(1670,F,HEIGHT["LILY"],(x+38,y)))
            lily=actor(c,shot,rigs,"LILY",(1670,F),pose,u,"sad")
            c.save()
            c.rectangle(0,0,2400,974)
            c.clip()
            c.translate(x,y)
            c.transform(cairo.Matrix(1,0,-.23,.56,0,0))
            note(c,0,0,"TOY CATALOGUE","WINTER EDITION",.69,-.10)
            for dx in (-36,0,36):
                oval(c,dx,13,9,10,"c1938c")
            c.restore()
            I._mitten(c,CAST["LILY"],*lily["hands"]["l"],HEIGHT["LILY"],0,grip=True)
        if a=="whisper":
            note(c,1270,927,"MORTGAGE","PAYMENT DUE",.6)
            poly(c,((0,0),(845,0),(968,1350),(0,1350)),"4f4055")
            poly(c,((1640,0),(2400,0),(2400,1350),(1538,1350)),"594759")
            line(c,((848,0),(971,1350)),"83636d",14)
            line(c,((1631,0),(1529,1350)),"8d6c73",15)
        if a=="jay_mom":
            note(c,1220,917,"SAVINGS STATEMENT","BALANCE  $0.00",.73)
        if a=="headline":
            c.save()
            c.translate(1192,905)
            c.transform(cairo.Matrix(1,0,-.24,.61,0,0))
            note(c,0,0,"THE BAD LUCK BOY","THE CITY HERALD",1.55,-.02)
            box(c,-43,-8,86,78,"9d919f",4)
            c.rectangle(-41,-6,82,75)
            c.clip()
            draw(c,"BEN",0,141,bean(0,emo="sad"),.40)
            c.restore()
        return
    if a in {"lawyers","shift","black_car","arrival","offer"}:
        if a=="lawyers":
            for j,x in enumerate((960,1240,1510)):
                suit=extra(c,x,1140-j*7,446,A.merge(A.offer(1 if j==0 else -1),emo="neutral"),
                           ("76616a","837a78","99857b")[j],hair="short")
                xx,yy=suit["hands"]["r" if j==0 else "l"]
                note(c,xx,yy-21,"LEGAL NOTICE","SIGNATURE REQUIRED",.49,(j-1)*.18)
            return
        if a=="shift":
            x=1320-245*p
            mom=actor(c,shot,rigs,"MOM",(x,1140),hand(walking(u,-1),l=(-.29,-.39),r=(.21,-.48)),u,"sad",outfit="649086")
            xx,yy=mom["collar"]
            poly(c,((xx-24,yy-3),(xx+24,yy-3),(xx,yy+28)),"426e63")
            box(c,xx+16,yy+52,35,20,"ebddce",4)
            label(c,"RN",xx+33,yy+68,11,"52695e")
            sx,sy=mom["hands"]["l"]
            box(c,sx-16,sy,32,20,"7f6675",5)
            box(c,sx-51,sy+16,102,67,"9a7888",11)
            return
        car_x=580+482*smooth(p) if a=="black_car" else 890
        car(c,car_x,1218,1.28,"35313e")
        halo(c,car_x+354,1100,157,71,"f6c791",.23)
        if a=="arrival":
            f=1-smooth((p-.2)*1.8)
            poly(c,((902,1051),(902,1161),(902+104*f,1142),(902+104*f,1029)), "554b5b")
        if a!="black_car":
            actor(c,shot,rigs,"VANCE",(957+548*smooth(p),1228-93*smooth(p)) if a=="arrival" else (1510,1135),
                    walking(u) if a=="arrival" else A.offer(-1),u,"smile")
            if a=="offer":
                actor(c,shot,rigs,"BEN",(1230,1100),A.hug_self(u,1),u,"scared",.97)
        return
    if a in {"exchange","green","red","smile","billions"}:
        box(c,390,274,1634,66,"312d40",6)
        label(c,"CITY EXCHANGE  /  LIVE TRADING",1210,331,48,"e1c8bc")
        if a in {"green","red"}:
            for col in (range(1) if a=="green" else range(1,5)):
                for row in range(4):
                    x=620+col*283
                    y=459+row*53
                    val=int((16+(col*29+row*18)%79)*(.45+.55*smooth(p)))
                    box(c,x-93,y-34,186,40,"312d40",3)
                    label(c,("+" if a=="green" else "−")+f"{val}.{row+2}%",x,y,38,
                          "9ee3a4" if a=="green" else "f78c95")
        if a=="billions":
            S.board_screen(c,714,588,350,140,"VANCE  /  SESSION GAIN","+$3.0B")
            return
        if a in {"red","exchange"}:
            for j,x in enumerate((595,838,1667,1915)):
                trader=extra(c,x,1120,419,A.merge(A.hands_on_head(u+j*.23,1 if j<2 else -1),
                                                 emo="shock"),("947a73","8d767c","806d77","a58b7f")[j],
                             hair=("cap","long","short","bun")[j])
                if a=="red":
                    xx,yy=trader["hands"]["r"]
                    note(c,xx+16,yy-50,"SELL ORDER","REJECTED",.33,.2)
        actor(c,shot,rigs,"BEN",(1095,F),A.slump(1),u,"sad")
        actor(c,shot,rigs,"VANCE",(1375,F),A.talk(u,-1,.53),u,"smile")
        return
    if a in {"families","tuesday"}:
        newscast(c,p,"400 FAMILIES LOSE SAVINGS" if a=="families" else "BLACK TUESDAY")
        return
    if a=="missed":
        ben=actor(c,shot,rigs,"BEN",(1510,F),
                  hand(bean(-1,look=(.12,.51) if p<.63 else (.79,.20)),
                       l=(-.34,-.53+.21*smooth((p-.52)*2.1))),u,"shame")
        grip(c,"BEN",ben,"l",lambda c,x,y:phone_shell(c,x-12,y,.67))
        return


def move(cam,shot,u):
    if shot.action in {"foot","crack"}:
        return CM.shake(cam,u,.34,11,.39)
    if shot.action=="bike":
        cam["cx"] += 230*smooth(u/shot.duration)
    if shot.action=="swerve":
        cam["cx"] += 112*smooth(u/shot.duration)
    return cam


def play(c,shot,u,t,rigs):
    p=I.clamp(u/shot.duration)
    ch=shot.line["ch"]
    if shot.stage=="studio":
        studio_scene(c,shot,u,p,rigs)
        if shot.action in {"broadcast","live","prize","swing","sidestep"}:
            c.set_source_surface(studio_audience())
            c.paint()
    elif ch=="c05":
        lottery(c,shot,u,p,rigs)
    elif ch=="c07":
        turn(c,shot,u,p,rigs)
    elif ch=="c08":
        injury(c,shot,u,p,rigs)
    else:
        home_and_market(c,shot,u,p,rigs)
