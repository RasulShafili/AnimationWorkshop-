"""Park family cold open, the perks, and Mister Maple (chapters 1–3)."""
from gprops import *
from sets import _clock

K = "kitchen_base"
KN = "kitchen_night_base"
LIVING = "park_living"
TVSET = "park_living_tv"
MERCH = "maple_street_day"


def news_street(c, w, h):
    isets.neighborhood(c, w, h, False)
    isets.street_light(c, 2235, 1060, False)
    isets.van(c, 412, 1154, .99)
    isets.van(c, 1960, 1094, .82, color=isets.TEAL)


SETS["news_street"] = news_street
STREET = "news_street"
PORCH = "street"


def a(who, x, yf=1160, face=0., look=None, **pose):
    return dict(who=who, x=x, yf=yf, face=face,
                look=look if look is not None else (face, .12), **pose)


def wide(x=1200, y=730, z=1.03):
    return x, y, z


def med(x, y=815, z=1.68):
    return x, y, z


def close(x, y=757, z=2.7):
    return x, y, z


def fx(fn):
    return lambda f, c: fn(c)


def leo_portrait(c, x, yf, height):
    pose = dict(face=.08, emo="smile")
    draw_char(c, CAST["LEO"], x, yf, height, pose)
    hx, hy, radius = head_geometry(x, yf, height, pose)
    costume(c, "LEO", hx, hy, radius, x, yf, height, pose, behind=False)


@B
def art(f, c):
    isets.fridge_art(c, fourth_alpha=1,
                    photo_alpha=1-.23*ease((f.t-tw("c02_n16"))/4),
                    portrait=leo_portrait)


def plate(c, x, y, s=1.):
    isets.oval(c, x, y, 45*s, 14*s, "fff1d6", "92765e")
    isets.oval(c, x, y, 30*s, 8*s, "e6dcc5")


def spoon(c, x, y, s=1., tilt=-.35):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    box(c, -41, -4, 66, 8, "9caeb8", 4, "697d89")
    isets.oval(c, 37, 0, 19, 12, "c8d7df", "697d89")
    isets.oval(c, 38, -2, 12, 5, "e8f2f9")
    c.restore()


def bowl(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-57, -24); c.curve_to(-47, 37, 47, 37, 57, -24); c.close_path()
    fill_line(c, C("d46659"), 3, C("834844"))
    isets.oval(c, 0, -24, 57, 16, "ffe8c4", "834844")
    for dx, dy in ((-28, -22), (-14, -27), (-1, -17), (9, -31), (24, -24), (35, -18)):
        isets.oval(c, dx, dy, 8, 4, "c9954e", "a47741")
    c.restore()


def controller(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, -52, -22, 104, 42, "444354", 16, "262533")
    for dx in (-38, 38):
        isets.oval(c, dx, 10, 17, 27, "545468", "272533")
    box(c, -35, -5, 22, 6, "20212a", 2)
    box(c, -27, -13, 6, 22, "20212a", 2)
    for dx, dy, col in ((26, -10, "cc7874"), (36, 0, "84bc87"), (16, 0, "e3b860")):
        isets.oval(c, dx, dy, 4, 4, col)
    c.restore()


def hand(f, who, side):
    return f.hands[who]["hands"][side]


def juice(c, x, y):
    box(c, x-19, y-54, 38, 54, "f8b66a", 3, "9d5734")
    isets.oval(c, x, y-24, 11, 10, "f28e45")
    isets.line(c, [(x+6, y-52), (x+6, y-68), (x+13, y-72)], C("f4eee6"), 4)


def obscured(f, c):
    """Defocused foreground shoulder for the cereal and salt viewpoints."""
    im = I.surf(510, 850)
    ctx = cairo.Context(im)
    p = dict(motion_yaw=-2.45, face_yaw=-2.45)
    hx, hy, r = head_geometry(260, 1130, 950, p)
    costume(ctx, "MOM", hx, hy, r, 260, 1130, 950, p, behind=True)
    draw_char(ctx, CAST["MOM"], 260, 1130, 950, p, f.t)
    shadow = I.from_pil(I.to_pil(im).filter(ImageFilter.GaussianBlur(15)))
    c.set_source_surface(shadow, 1405, 465)
    c.paint()


# ---- c01 / three plates
X("c01_n1", None, K, wide(1270, 735), None, [a("LEO", 590, 1190, act="walk", speed=.75), a("MOM", 1455, 1189, -.22, (0,.95))], [art])
X("c01_n1", "Mom", K, med(1380, 867, 1.5), None, [a("MOM", 1628, 1198, -.45, (-.7,.9), motion_yaw=-.43, reach={"l":(-.4,-.311)})], [art])
X("c01_n1", "One", K, close(1105, 975, 2.75), None, [], [art])
X("c01_n1", "That's", K, wide(1235, 749), None, [a("LEO", 646, 1223, .5), a("MOM", 1495, 1150, -.15, (0,.9)), a("DAD", 1780, 1190, -.3, (0,.9)), a("MIA", 1975, 1180, -.5, (-.4,.45))], [art])
X("c01_leo1", None, K, med(810, 801, 1.9), None, [a("LEO", 715, 1218, .5, emo="sad"), a("MOM", 1230, 1138, .6, (.8,.42))], [art])
X("c01_n2", None, K, wide(1260, 750), None, [a("LEO", 780, 1220, .6, emo="shock"), a("MOM", 1755, 1160, -.6, (.15,1), act="walk", facing=-1, speed=.40)], [art])
X("c01_n2", "Well", K, med(1040, 830, 1.51), None, [a("LEO", lambda f: 780-185*ease((f.u-.24)/.7), 1242, .5, act="jump", delay=.75, duration=1.52, emo="shock"), a("MOM", 1195, 1160, -.6, (.25,1), act="walk", facing=-1, speed=.47)], [art])
SALT_X, SALT_Y = 1334, 755
DAD_X, DAD_FLOOR = 1640, 1190


def salt_reach(f):
    extend = ease((f.p-.12)/.43)
    return 1574 + (SALT_X-1574)*extend, 875 + (SALT_Y-875)*ease(extend/.63)


@B
def salt_shelf(f, c):
    box(c, 1265, 773, 122, 13, "b98253", 4, "845842")
    box(c, 1274, 786, 11, 26, "946043", 3)


def dad_for_salt(f, c):
    x, y = hand(f, "DAD", "l") if f.p >= .55 else (SALT_X, SALT_Y)
    box(c, x-13, y-12, 26, 30, "f8eee1", 6, "8b8280")
    box(c, x-12, y-16, 24, 9, "9ea7a7", 4)


def reaching_arm(f):
    x, y = salt_reach(f)
    return {"l": ((x-DAD_X)/HT["DAD"], (y-DAD_FLOOR)/HT["DAD"])}


X("c01_n2", "Dad", K, med(1440, 820, 1.8), None, [
    a("LEO", 1430, 1180, .45, (.87,.12), motion_yaw=.46, emo="shock",
      lean_path=lambda f: -.27*ease((f.p-.15)/.28)),
    a("DAD", DAD_X, DAD_FLOOR, -.4, (-1,-.12), motion_yaw=-.45, reach_path=reaching_arm),
], [art, salt_shelf, dad_for_salt])
X("c01_n2", "Only", K, med(731, 1024, 2.2), None, [a("LEO", 855, 1220, -.55, (-.75,1)), a("BISCUIT", 611, 1228)], [art])
X("c01_n3", None, K, med(1200, 830, 1.34), None, [a("LEO", 650, 1224, .72, emo="sad"), a("MOM", 1140, 1150, .3, (.55,.55)), a("DAD", 1500, 1220, .38, (.45,.5)), a("MIA", 1790, 1200, -.5, (-.45,.12)), a("BISCUIT", 450, 1227)], [art])
X("c01_n3", "But", K, close(650, 804), None, [a("LEO", 650, 1224, .55, emo="sad")], [art])

# ---- c02 / invisible at home, visible at school
X("c02_n1", None, LIVING, med(1000), None, [a("LEO", 1050, 1235, emo="happy", act="jump", duration=1.3), a("BISCUIT", 755, 1235)])
X("c02_n2", None, LIVING, wide(955), None, [a("MOM", 1000, 1164, -.6, (-.85,.52), emo="angry", mouth=.54, la=(-1.05,-.27))])
X("c02_n2", "Then", K, med(1380, 815), None, [a("MOM", 1460, 1152, -.4, (-.45,.9), motion_yaw=-.33, reach={"l":(-.20,-.48),"r":(-.125,-.49)})], [art, fx(lambda c: plate(c, 1338, 854, 1.25))])
X("c02_n2", "You", K, wide(1700, 770, 1.45), None, [a("LEO", 1669, 977, -.45, (-.68,.55), sit=True, nochair=True, motion_yaw=-.26, reach={"l":(-.16,-.4)}, emo="happy"), a("MOM", 1980, 1165, .15, (.55,.9))], [art, fx(lambda c: bowl(c, 1562, 844, .74)), lambda f,c: spoon(c, *hand(f, "LEO", "l"), .83)])
X("c02_n2", "sees", K, med(1220, 824, 2.2), None, [a("MOM", 1470, 1138, -.5, (-.9,.62), emo="shock")], [art, lambda f,c: spoon(c, 1150, 835+15*math.sin(f.u*2), 1.12)])
X("c02_n2", "decides", K, close(1460, 655), None, [a("MOM", 1460, 1140, .55, (.8,.15), blink=.63, emo="sad")], [art])
X("c02_n3", None, LIVING, close(1320, 570, 2.8), None, [], [fx(lambda c: (_clock(c, 1320, 570, 89, (2,0)), isets.line(c, [(1230, 667),(1410,667)], C("987456"), 6)))], grade="night")
def gaming(f, c):
    left, ly = hand(f, "LEO", "l")
    right, ry = hand(f, "LEO", "r")
    controller(c, (left+right)/2, (ly+ry)/2-22, .74)
    strength = .21+.045*math.sin(f.u*5)
    isets.halo(c, 706, 830, 245, "b8e7ff", strength*.45)
    isets.halo(c, 1140, 940, 340, "a9dcff", strength)
    box(c, 1034, 1080, 365, 27, "5b4d54", 6)
    for x in (1054, 1350):
        box(c, x, 1107, 21, 110, "50474f", 5)
    box(c, 1180, 1051, 87, 29, "313545", 4)
    isets.poly(c, [(1050,825),(1370,879),(1370,1057),(1050,1047)], "222634", "171c27")
    isets.poly(c, [(1066,848),(1340,895),(1340,1041),(1066,1033)], "657c94", "314a69")
    isets.poly(c, [(1066,962),(1151,925),(1250,979),(1340,947),(1340,1041),(1066,1033)], "94c7ce")
    box(c, 1106, 895, 33, 8, "ddf4e1", 3)


X("c02_n3", "you're", LIVING, med(995, 865, 1.61), None, [
    a("LEO", 661, 1080, .7, (.92,.48), sit=True, nochair=True,
      motion_yaw=.78, seat_contact=1,
      ankles={"l":(.071,-.045), "r":(.164,-.041)},
      reach={"l":(.023,-.345), "r":(.157,-.345)}),
], [B(fx(lambda c: box(c, 572, 954, 205, 34, "83ae97", 11, "638e7d"))), gaming], grade="night")
X("c02_n3", "Dad", LIVING, wide(1115, 756, 1.04), None, [a("DAD", 1730, 1200, -.53, (-.8,.3), act="walk", facing=-1, speed=.38, hold="cup")], [lambda f,c: controller(c, 670, 894+7*math.sin(f.u*3), .72)], grade="night")
X("c02_dad1", None, LIVING, med(1440, 770, 1.7), None, [a("DAD", 1430, 1200, -.65, (-1,.25), emo="shock", hold="cup")], grade="night", off=-0.16)
X("c02_n4", None, LIVING, med(1705, 768, 1.4), None, [a("DAD", 1450, 1170, .55, (.85,0), act="walk", speed=.66, hold="cup")], grade="night")
X("c02_n5", None, "hallway", wide(), None, [a("LEO", 740, 1190, .62, (.8,0)), a("PUPIL", 1210, 1190, -.64, (-.9,0), act="wave", face_yaw=-.6)])
X("c02_n5", "Your", "hallway", med(1130, 830), None, [a("LEO", 926, 1175, .68, (.9,0)), a("THEO", 1335, 1175, -.66, (-.94,0), emo="shock")])
X("c02_n5", "So", PORCH, wide(1400), (1490,730,1.07), [a("LEO", 905, 1230, act="walk", speed=.51), a("THEO", 580, 1230, act="walk", speed=.51)])
PORCH_PAIR = [a("LEO", 1332, 1190, -.65, (-.75,-.22)), a("THEO", 1060, 1190, -.66, (-.88,-.13))]
PORCH_MOM = a("MOM", 695, 1165, .56, (.42,.45))
X("c02_mom1", None, PORCH, med(942, 805, 1.53), None, [PORCH_MOM, *PORCH_PAIR])
X("c02_n6", None, PORCH, med(1050, 812, 1.53), None, [PORCH_MOM, PORCH_PAIR[1], a("LEO", 1395, 1190, -.4, (-.7,-.1), act="wave", la=(-1.55,-.8))])
X("c02_theo1", None, PORCH, med(1080, 819, 1.75), None, [PORCH_MOM, PORCH_PAIR[0], a("THEO", 1060, 1190, .56, (.9,.06), act="point")])
X("c02_mom2", None, PORCH, close(695, 715, 2.2), None, [dict(PORCH_MOM, emo="smile")])
X("c02_n7", None, PORCH, close(1110, 1040, 2.55), None, [a("THEO", 1060, 1190, -.3, (.15,.9), emo="shock")], [lambda f,c: juice(c, 1125+38*ease(f.u), min(1190, 996+460*max(0,f.u-.43)**2))])

def dolls(f, c):
    x, y = 1128, 250
    isets.line(c, [(x, 10), (x, y)], C("534356"), 9)
    isets.oval(c, x, y, 237, 27, "8d644d", "4d3c42")
    isets.oval(c, x, y+6, 50, 23, "d3ab71", "684f48")
    for dx, col in ((-138,"cc688f"), (116,"9474ad")):
        isets.oval(c, x+dx, y-47, 19, 20, "cf9a75", "765047")
        isets.poly(c, [(x+dx-12,y-30),(x+dx+12,y-30),(x+dx+23,y-5),(x+dx-23,y-5)], col, "694759")
    isets.oval(c, x-7, y-12, 34, 6, "fff2da", "845e48")
    isets.oval(c, x-7, y-22, 15, 10, "eeae8d", "845e48")


X("c02_n8", None, "leo_room", med(1310, 925, 1.52), None, [a("MIA", 1310, 1190, .25, (.55,.4), hold="box", emo="smile")])
X("c02_n8", "Now", "leo_room", med(1280, 881, 1.56), None, [a("LEO", 1200, 1225, .5, (.72,.52), hold="box", emo="smile")])
X("c02_n8", "Her", LIVING, (1130, 285, 2.39), None, [], [dolls], off=0.1)
X("c02_n8", "tells", LIVING, med(1010, 826, 1.5), None, [a("MIA", 910, 1210, .6, (.7,-.7), act="point", emo="shock", mouth=.55), a("DAD", 1300, 1225, -.5, (-.8,.57), hold="cup")])


def basketball(c, x, y, scale=1.):
    c.save(); c.translate(x, y); c.scale(scale, scale)
    isets.oval(c, 0, 0, 26, 26, "da8b49", "86523c")
    isets.oval(c, 0, 0, 10, 25, "d38a4c", "86523c")
    isets.line(c, [(-24,4),(24,-4)], C("86523c"), 3)
    c.restore()


def study(f, c):
    def game(c, x, y, w, h, f):
        box(c, x, y, w, h, "d9ad7b", 0)
        isets.line(c, [(x+w*.5,y),(x+w*.5,y+h)], C("fff1d6"), 5)
        box(c, x, y+h*.83, w, 4, "f7e6d3", 0)
        phase = (f.t*.72) % 1
        direction = 1 if int(f.t*.72) % 2 == 0 else -1
        travel = phase if direction == 1 else 1-phase
        for who, xx, facing in (("PLAYER", .24, 1), ("PUPIL", .76, -1)):
            passing = (direction == facing and phase < .25) or (direction != facing and phase > .75)
            pose = dict(motion_yaw=.50*facing,
                        reach={"r" if facing > 0 else "l": (.24*facing, -.52)} if passing else {},
                        look=(.95*facing,.25))
            draw_char(c, CAST[who], x+w*xx, y+h*.87, h*.67, pose, f.t)
        gorilla_costume(c, x+w*(.45+.10*f.p), y+h*.89, h*.79, f.t)
        basketball(c, x+w*(.34+.32*travel), y+h*(.53-.10*math.sin(math.pi*travel)), h/385)
    tv(c, 698, 415, 990, game, f)


def door(f, c, closing=False):
    x, y, w, h = 1732, 559, 271, 537
    box(c, x-9, y-8, w+18, h+10, "936754", 5)
    box(c, x, y, w, h, "495852", 4)
    k = ease(f.u/1.2)
    edge = x+w*(.38+.62*(k if closing else 1-k))
    isets.poly(c, [(x,y),(edge,y+21*(1-k)),(edge,y+h-6),(x,y+h)], "a26d55", "6e4c46")
    isets.oval(c, edge-21, y+h*.6, 7, 9, "e8c17a", "73523d")


X("c02_n9", None, LIVING, med(1210, 710, 1.66), None, [], [study])
X("c02_n9", "gorilla", LIVING, close(1190, 698, 2.45), None, [], [study])
X("c02_n9", "About", LIVING, med(1165, 880, 1.43), None, [a("THEO", 740, 1220, .65, (1,-.25)), a("PUPIL", 1690, 1209, -.6, (-1,-.18))], [B(study)])
X("c02_n9", "Your", K, wide(1620, 762, 1.3), None, [a("LEO", 1560, 1170, .6, (.9,.36), motion_yaw=.62, reach={"r":(.29,-.42)})], [art, B(door)])
X("c02_n9", "Mom", K, med(1850, 835, 1.55), None, [a("MOM", 1555, 1170, .62, (.78,.58), hold="phone")], [art, B(lambda f,c: door(f,c,True))])
X("c02_n10", None, K, med(665, 1030, 2.3), None, [a("LEO", 783, 1214, -.52, (-.8,.95)), a("BISCUIT", lambda f: 408+min(f.u,2)*77, 1223, dog_pose="walk")], [art])
X("c02_n10", "nose", K, close(665, 1066, 3.), None, [a("LEO", 824, 1215, -.6), a("BISCUIT", 580, 1219, dog_pose="wag")], [art])
X("c02_n10", "smells", K, med(790, 1030, 1.97), None, [a("LEO", 893, 1222, -.65, (-.8,.65), emo="smile"), a("BISCUIT", 642, 1235, dog_pose="sit")], [art], off=-0.1)
X("c02_n10", "Now", K, wide(1300, 815), None, [a("LEO", 1540, 1230, -.5, (-.83,.75), height=510, sit=True, nochair=True, **LAP), a("BISCUIT", 1735, 1239, dog_pose="sit"), a("MOM", 1050, 1240, -.07, (0,1), sit=True, **LAP), a("DAD", 755, 1227, -.12, (0,1), sit=True, **LAP), a("MIA", 1940, 1210, -.45, (0,.55), sit=True, **LAP)], [art])
X("c02_n10", "one", K, med(1650, 1017, 2.17), None, [a("LEO", 1540, 1230, .63, (.9,.85), height=510, sit=True, nochair=True, **LAP), a("BISCUIT", 1735, 1239, dog_pose="sit")], [art], n=2)
X("c02_n11", None, K, med(425, 737, 1.65), None, [a("LEO", 640, 1180, -.7, (-.85,-.14))], [art])
X("c02_n11", "It", K, (355, 756, 4.9), None, [], [art])
X("c02_n11", "Mom", K, (382, 799, 6.1), None, [], [art])
X("c02_n11", "decide", K, close(640, 750), None, [a("LEO", 640, 1180, -.62, (-.89,.15), emo="smile")], [art])

PARENTS = [a("MOM", 900, 1220, .51, (.8,0), sit=True, hold="cup"), a("DAD", 1320, 1225, -.51, (-.8,0), sit=True, hold="cup")]
LISTEN = a("LEO", 1690, 1130, -.7, (-.87,.17), emo="sad")
X("c02_n12", None, KN, wide(1260, 750, 1.19), None, [*PARENTS, LISTEN], [art], grade="night")
X("c02_n12", "Mom", KN, med(1110, 860, 1.64), None, PARENTS, [art], grade="night")
X("c02_dad2", None, KN, med(1270, 820, 1.95), None, PARENTS, [art], grade="night")
X("c02_mom3", None, KN, med(950, 815, 1.93), None, [dict(PARENTS[0], emo="smile"), PARENTS[1]], [art], grade="night")
X("c02_n13", None, KN, med(1475, 790, 1.57), None, [*PARENTS, LISTEN], [art], grade="night")
X("c02_n13", "Nobody", KN, close(1690, 701), None, [LISTEN], [art], grade="night")

FRIENDS = [a("LEO", 999, 1180, .61, (.86,-.07), emo="smile"),
           a("THEO", 1405, 1180, -.59, (-.83,0))]
X("c02_n14", None, PORCH, med(1190, 794, 1.55), None, FRIENDS)
X("c02_n14", "shrugs", PORCH, med(1360, 801, 1.94), None, [FRIENDS[0], dict(FRIENDS[1], la=(-.94,-.8), ra=(.92,.75))], off=-0.15)
X("c02_theo2", None, PORCH, med(1315, 796, 1.85), None, FRIENDS)
X("c02_n15", None, PORCH, close(999, 731), None, [dict(FRIENDS[0], emo="shock")])
X("c02_n16", None, "leo_room", med(1160), None, [a("LEO", 1180, 1205, -.3, (-.35,.7), hold="phone")], [fx(lambda c: (box(c, 893, 536, 206, 108, "fff4df", 6), txt(c, "Dentist", 996, 573, 27), txt(c, "×     ×", 996, 615, 34, C("b64b50"))))])
X("c02_n16", "eaten", K, med(1400, 905, 1.72), None, [a("LEO", 1490, 1195, -.62, (-.7,.7), emo="happy")], [art, fx(lambda c: (cake(c, 1380, 1010, 0, 0, s=.64), plate(c, 1300, 1030, .64)))])
X("c02_n16", "Nobody", PORCH, wide(1340, 732, 1.12), None, [a("LEO", 960, 1210, .6, act="walk", speed=.7), a("BISCUIT", lambda f: 740+I.feet_lock(I.walk(f.u,.7),520), 1218, dog_pose="walk")])
X("c02_n16", "There's", K, (350, 567, 4.2), None, [], [art])
X("c02_n16", "figure", K, close(649, 736), None, [a("LEO", 650, 1180, -.66, (-.9,-.1))], [art], grade="warm")


# ---- c03 / the camera can only see the bowl
def carry_bowl(f, c):
    x, y = hand(f, "LEO", "r")
    bowl(c, x+24, y-8, .84)


def upload(title="Our house is haunted", count=None, portrait=None):
    def effect(f, c):
        def screen(c, x, y, w, h, f):
            box(c, x, y, w, .63*h, "aeccad", 0)
            box(c, x, y+.49*h, w, .14*h, "e7bf91", 0)
            for i in range(3):
                box(c, x+8+i*w/3, y+.51*h, w*.28, h*.1, "c39167", 2)
            if portrait:
                draw_char(c, CAST[portrait], x+w*.5, y+h*.5, h*.38, {}, f.t)
                costume(c, portrait, x+w*.5, y+h*(.5-.38*.85), h*.38*.15,
                        x+w*.5, y+h*.5, h*.38, {}, behind=False)
            else:
                bowl(c, x+w*(.36+.24*f.p), y+.37*h, .67)
            box(c, x, y+.63*h, w, h*.37, "faf1e7", 0)
            txt(c, title, x+w*.5, y+.73*h, w*.079)
            if count:
                txt(c, count, x+w*.5, y+.84*h, w*.073, C("665061"))
            else:
                box(c,x+w*.37,y+h*.8,w*.26,h*.09,"a94f55",8)
                txt(c,"Post",x+w*.5,y+h*.86,w*.069,(1,1,1))
        c.save()
        c.translate(1140, 997)
        c.rotate(-.08)
        phone(c, 0, -220, .81, screen, f)
        c.restore()
    return effect


X("c03_n1", None, K, wide(1220, 750, 1.16), None, [a("LEO", 840, 1182, .55, (.75,.2), motion_yaw=.63, reach={"r":(.25,-.43)}), a("MOM", 1570, 1200, .02, (-.17,1), hold="phone_out")], [art, carry_bowl])
X("c03_n2", None, K, med(1140, 842, 1.54), None, [a("LEO", 830, 1175, act="walk", speed=.32, reach={"r":(.23,-.39)}), a("MOM", 1590, 1175, .02, (-.17,1), hold="phone_out")], [art, carry_bowl])
X("c03_n2", "Cameras", K, med(1140, 790, 1.67), None, [a("LEO", 1020, 1175, .55, motion_yaw=.56, reach={"r":(.27,-.43)})], [art, carry_bowl, obscured])
X("c03_n2", "So", K, close(1140, 772, 2.38), None, [], [art, upload("")])
X("c03_n2", "She", K, close(1140, 816, 2.55), None, [], [art, upload()])
X("c03_n3", None, K, close(1140, 820, 2.46), None, [], [art, upload(count="4,000,000 views")])
X("c03_n3", "By", STREET, wide(1190, 720), (1220,730,1.11), [], [fx(lambda c: isets.crowd(c, 9, 30, left=640,right=1700,back=1000,front=1120))], n=2)

INTERVIEW = [a("REPORTER", 1090, 1218, .55, (.88,.14), motion_yaw=.61, reach={"r":(.22,-.59)}),
             a("LEO", 1420, 1220, -.56, (-.87,-.14))]
def mic(f, c):
    x,y = hand(f, "REPORTER", "r")
    box(c,x-9,y-37,18,53,"5c5a68",5,"292732")
    isets.oval(c,x,y-39,16,15,"363341","222029")


def hedge_tv(f, c):
    def insert(c, x, y, w, h, f):
        box(c, x, y, w, h, "c7d9cf", 1)
        box(c, x, y+h*.68, w, h*.17, "b0a896", 0)
        c.save()
        c.translate(x+w*.75, y+h*.72)
        c.scale(w*.24, h*.43)
        c.move_to(-.96, 0)
        c.curve_to(-1.13,-.24,-1.02,-.62,-.74,-.72)
        c.curve_to(-.61,-1.05,-.34,-1.03,-.18,-.89)
        c.curve_to(.05,-1.14,.41,-1.04,.52,-.86)
        c.curve_to(.83,-.88,1.04,-.62,.95,-.41)
        c.curve_to(1.03,-.19,.94,-.05,.82,0)
        c.close_path()
        fill_line(c, C("567953"), .016, C("3f603d"))
        for dx, dy, rx, ry in ((-.65,-.45,.19,.13),(-.40,-.70,.23,.14),
                               (-.03,-.77,.22,.16),(.36,-.64,.25,.15),
                               (.65,-.47,.16,.11),(.32,-.34,.30,.18),(-.37,-.29,.28,.13)):
            ell(c, dx, dy, rx, ry)
            c.set_source_rgba(.48,.60,.35,.40); c.fill()
        c.restore()
        h_rep = h*.69
        result = draw_char(c, CAST["REPORTER"], x+w*.33, y+h*.76, h_rep,
                           dict(motion_yaw=.71, look=(.9,.12), mouth=.6,
                                reach={"r":(.36,-.51)}), f.t)
        mx, my = result["hands"]["r"]
        c.save(); c.translate(mx,my); c.rotate(-.22)
        box(c,-12,-6,44,12,"454452",5,"292732")
        isets.oval(c,33,0,14,10,"343442","25232a")
        c.restore()
        box(c,x,y+h*.76,w,h*.2,"fcf4e7",0)
        box(c,x+w*.025,y+h*.792,w*.12,h*.12,"b6414b",3)
        txt(c,"LIVE",x+w*.085,y+h*.876,h*.067,(1,1,1))
        txt(c,"MAPLE STREET",x+w*.19,y+h*.89,h*.077,anchor=0)
    tv(c, 700, 478, 880, insert, f)


X("c03_n4", None, STREET, wide(1230, 769, 1.26), None, INTERVIEW, [mic])
X("c03_n4", "asks", STREET, med(1250, 809, 1.77), None, INTERVIEW, [mic])
X("c03_n4", "You", STREET, close(1415, 758), None, [dict(INTERVIEW[1], mouth=.65, emo="sad"), INTERVIEW[0]], [mic], n=3)
X("c03_n4", "On", LIVING, med(1140, 744, 1.9), None, [], [hedge_tv], n=2, off=0.2)
X("c03_n5", None, K, close(1140, 822, 2.44), None, [], [art, upload("Mister Maple", "Trending on Maple Street")])


def lawn_at_night(c, w, h):
    isets.neighborhood(c, w, h, True)
    isets.street_light(c, 2235, 1060, True)
    isets.van(c, 412, 1154, .99, night=True)


SETS["lawn_at_night"] = lawn_at_night


def street_sign(c):
    box(c, 1790, 680, 17, 405, "7f867e", 4)
    box(c, 1623, 668, 354, 67, "599275", 9, "426956")
    txt(c, "MAPLE STREET", 1800, 713, 32, (1,1,1))


X("c03_n5", "Because", STREET, med(1790, 740, 1.84), None, [], [fx(street_sign)])


def piano_note(f, c):
    x, y = hand(f, "LEO", "r")
    isets.oval(c,x,y+5,9,3,"c29f81")


PIANO = a("LEO", 1421, 1086, -.6, (-.76,.7), motion_yaw=-.75, reach={"r":(-.21,-.426)})
X("c03_n6", None, LIVING, wide(1200, 731), None, [PIANO, a("BISCUIT", 1602, 1175)], grade="night")
X("c03_n6", "Every", LIVING, med(1380, 811, 1.85), None, [PIANO], [piano_note, fx(lambda c:_clock(c, 1544, 604, 53, (9,0)))], grade="night")
X("c03_n6", "Two", "lawn_at_night", wide(1220, 717), None, [], [fx(lambda c: isets.crowd(c, 49, 55, left=620,right=1720,back=975,front=1130,height=175,night=True))], grade="night")
X("c03_n6", "week", "lawn_at_night", wide(1210, 782), (1250,790,1.09), [], [fx(lambda c: isets.crowd(c, 160, 55, left=260,right=2240,back=967,front=1210,height=185,night=True))], grade="night")


def magnets(f, c):
    text = "HELLO" if f.p < .27 else "BOO" if f.p < .49 else "PIZZA PLEASE"
    for i, letter in enumerate(text):
        row, k = divmod(i, 6)
        if letter != " ":
            x,y = 248+k*40, 888+row*44
            box(c,x,y,35,34,("d3a443","ca7775","779279")[i%3],5,"a88368")
            txt(c,letter,x+18,y+25,23)


def pizza(c, x, y, s=1.):
    isets.oval(c,x,y,80*s,27*s,"c79058","946347")
    isets.oval(c,x,y-5*s,70*s,22*s,"f9ce79","c8704e")
    for dx,dy in [(-.4,.05),(.41,-.08),(.1,.11),(-.2,-.15),(.32,.13)]:
        isets.oval(c,x+dx*106*s,y+dy*80*s,9*s,5*s,"bf6757")


X("c03_n7", None, K, (347, 863, 4.15), None, [], [art, magnets])
X("c03_n7", "Dad", K, med(1465, 825, 1.75), None, [a("DAD", 1450, 1198, -.48, (-.56,.57), hold="phone", mouth=.49)], [art])
X("c03_n7", "eat", K, med(1533, 867, 1.67), None, [a("LEO", 1540, 1230, -.55, (-.78,.65), height=510, sit=True, nochair=True, emo="happy", **LAP), a("BISCUIT", 1750, 1240, dog_pose="sit")], [art, fx(lambda c:pizza(c,1392,1026,.76))])
X("c03_n7", "internet", K, close(1140, 822, 2.45), None, [], [art, upload("Mister Maple", "1,200,000 likes")], off=0.18)


def sold(c):
    box(c, 1115, 975, 425, 136, "cfa27c", 5, "9e735c")
    box(c, 1156, 1002, 332, 55, "fff2ce", 6, "ac785b")
    txt(c,"SOLD OUT",1322,1040,32,C("ba5d57"))


def contract(c):
    box(c, 1130, 846, 283, 174, "fbf1df", 6, "aa927e")
    txt(c,"GHOST NETWORK",1271,891,23)
    txt(c,"Location agreement",1271,920,21)
    txt(c,"$40,000",1271,967,37)
    isets.line(c,[(1167,997),(1382,997)],C("a89888"),2)


X("c03_n8", None, MERCH, med(1350, 819, 1.48), None, [a("DAD", 1600, 1190, -.58, (-.89,.48), emo="happy"), a("PUPIL", 1020, 1210, .52, (.83,.29))])
X("c03_n8", "They", MERCH, med(1330, 877, 2.1), None, [], [fx(sold)])
X("c03_n8", "Then", TVSET, wide(1190, 777), None, [a("DAD", 1120, 1220, .52, (.82,.56)), a("CREW", 1720, 1230, -.55, (-.83,.49), hold="box")])
X("c03_n8", "forty", TVSET, close(1260, 1030, 2.88), None, [], [fx(lambda c:(table(c,1070,1515,1024), box(c, 1144, 981, 17, 42, "735c4f", 3), box(c, 1377, 981, 17, 42, "735c4f", 3), contract(c)))], off=0.14)


def sleeper(f, c):
    box(c, 843, 1011, 694, 167, "aa7e5f", 15, "795b53")
    box(c, 860, 958, 664, 94, "f2e1be", 21, "856858")
    box(c, 871, 956, 166, 68, "f8eacc", 16, "b59e90")
    c.save();c.translate(947, 992);c.rotate(-math.pi/2)
    I.glossy_ball(c, 0, 0, 46, CAST["MOM"].head)
    I._face(c, CAST["MOM"], 0, 0, 46, {"blink":1}, f.t)
    c.restore()
    box(c, 994, 965, 520, 109, "be8185", 22, "93636c")


X("c03_n9", None, "hospital", med(1180, 802, 1.5), None, [a("MOM", 1170, 1190, .43, (.72,.3), hold="box")])
X("c03_n9", "For", "bedroom", med(1185, 880, 1.68), None, [], [sleeper, fx(lambda c:_clock(c,1430,704,59,(8,0)))])
X("c03_n9", "You", "bedroom", wide(1320, 779, 1.26), None, [a("LEO", 1600, 1177, -.58, (-.83,.57), emo="smile")], [sleeper])
X("c03_n10", None, STREET, wide(1260, 755, 1.14), None, [a("THEO", 1030, 1224, act="walk", speed=.4, emo="sad")])
X("c03_n10", "Every", STREET, med(1180, 795, 1.57), None, [dict(INTERVIEW[0],x=930), a("THEO", 1280, 1218, -.59, (-.84,-.12), emo="sad")], [mic])
X("c03_leo1", None, PORCH, med(1195, 808, 1.63), None, [dict(FRIENDS[0],emo="sad"), dict(FRIENDS[1],emo="sad")])


def meter(c, x, y, reading="—"):
    box(c,x-139,y,278,155,"525464",14,"30313e")
    box(c,x-114,y+26,157,81,"b6c79e",7,"303841")
    txt(c,reading,x-36,y+77,24,C("3c554d"))
    for i in range(3):
        isets.oval(c,x+84,y+37+29*i,10,10,("b86b64","ddae66","7a9e7a")[i],"353a49")
    isets.line(c, [(x+101,y+149),(x+119,y+183),(x+167,y+183)], C("373341"), 7)


GRAVES = a("GRAVES", 1310, 1205, .23, (.34,.04))
X("c03_n11", None, TVSET, wide(1230, 753, 1.16), None, [dict(GRAVES,x=1050,act="walk",speed=.4), a("CREW", 1740, 1210, -.6, (-.8,.03))], grade="night")
X("c03_n11", "Nine", LIVING, close(1140, 795, 2.35), None, [], [upload("Gus Graves", "9,000,000 subscribers", "GRAVES")])
X("c03_n11", "Headlamp", TVSET, med(1310, 775, 1.8), None, [GRAVES], grade="night")
X("c03_n11", "He", TVSET, med(1390, 788, 1.55), None, [dict(GRAVES,mouth=.45,ra=(.95,.21)), a("CREW", 1710, 1209, -.6, (-.82,0))], grade="night")
X("c03_graves1", None, TVSET, med(1310, 737, 1.96), None, [GRAVES], grade="night")
X("c03_n12", None, TVSET, med(1330, 985, 1.72), None, [], [fx(lambda c: (table(c,1040,1610,1008),meter(c,1330,850,"19 Hz")))], grade="night")
X("c03_n12", "Graves", TVSET, med(1405, 841, 1.6), None, [dict(GRAVES,x=1060,face=.58,look=(.78,.62),hold="box")], [fx(lambda c:(table(c,1240,1650,1025),meter(c,1435,868,"SCAN")))], grade="night")
X("c03_n12", "finds", TVSET, close(1435, 940, 2.9), None, [], [fx(lambda c:(table(c,1240,1650,1025),meter(c,1435,868,"NO SIGNAL")))], grade="night")
X("c03_n12", "Because", TVSET, close(1600, 760, 2.55), None, [a("LEO", 1600, 1220, -.62, (-.8,.43),emo="smile")], grade="night", off=0.08)
X("c03_n13", None, TVSET, wide(1710, 745, 1.23), None, [a("GRAVES", 1594, 1170, .66, (.88,-.23)), a("LEO", 1110, 1240, .58, (.89,.02))], [fx(lambda c:_clock(c,1655,445,55,(11,57)))], grade="night")
X("c03_n13", "Fifty", TVSET, med(1650, 855, 1.75), None, [], [fx(lambda c: (box(c, 1412, 701, 473, 266,"282633",16,"473944"), box(c,1440,731,417,210,"78675d",8),txt(c,"GRAVES LIVE AT MIDNIGHT",1649,800,26,(1,1,1)),txt(c,"50,000,000 expected",1649,868,27,(1,1,1))))], grade="night")
X("c03_n13", "And", TVSET, med(1745, 802, 1.72), None, [dict(GRAVES,x=1610,yf=1165,motion_yaw=.64,reach={"r":(.26,-.56)},look=(.9,-.5))], grade="night")
