"""Storyboard sets and prop marks in the shared IFNation world coordinates."""
import math
import random

import cairo

from ycast import A, I, K, lying, relaxed, CAST, accessories, PAJAMAS

box, oval, line, poly = K.box, K.oval, K.line, K.poly
W, H = K.W, K.H
FLOOR = 1100
TOP = 782

# World anchors are shared with the set furniture and approved blocking.
MARKS = {
    "dad_tower": (900, TOP), "mia_trap": (1285, TOP-13),
    "button": (1021, TOP-163), "sam_seat": (1130, 1002, FLOOR),
    "mom_bed": (1148, 898), "bassinet": (1115, 977), "newborn": (1294, 962),
    "dad_ward": (1540, FLOOR), "dad_beds": (815, FLOOR),
    "leo_bed": (1149, 1032), "runner_bed": (1598, 1030),
    "gamer_floor": (1875, 1095),
}



def label(c, words, x, y, size=34, color="fff2ef"):
    c.select_font_face("DejaVu Sans", 0, 1)
    c.set_font_size(size)
    c.move_to(x-c.text_extents(words).x_advance/2, y)
    c.set_source_rgb(*I.C(color))
    c.show_text(words)


def screen(c, x, y, w, title, value, h=130):
    box(c, x, y, w, h, "e65fa7", 14)
    box(c, x+8, y+8, w-16, h-16, "261b39", 10)
    label(c, title, x+w/2, y+h*.37, h*.20, "ff98d4")
    label(c, value, x+w/2, y+h*.78, min(w*.119, h*.38))


def wall(c, theme, floor=FLOOR):
    colors = {
        "night": ("403a65", "65537d", "726281"),
        "clinic": ("e2f7f5", "9ccec9", "b2d9d7"),
        "pink": ("64345f", "a34783", "845e9b"),
        "blue": ("727799", "a6a6c0", "aba2b0"),
    }
    K.room(c, *colors[theme], seam=floor)
    for x in (350, 780, 1210, 1640, 2070):
        box(c, x-116, 170, 232, 14, "e3bbe0", 5)


def editing(c, *, staged=False):
    wall(c, "night")
    K.window(c, 475, 288, 450, 355, "night", trim="776584")
    K.door(c, 1990, FLOOR, "635779")
    for leg in (799,1565):
        box(c,leg,888,25,212,"5c4254",3)
    poly(c,((824,816),(1558,816),(1612,884),(779,884)),"726078")
    box(c,779,880,833,26,"473d59",6)
    for i in range(3):
        x = 790+i*267
        box(c, x+113, 790, 27, 95, "383347")
        box(c, x, 625, 250, 205, "292637", 12)
        box(c, x+10, 635, 230, 140, "564267")
        for j in range(12):
            a = j*math.tau/12
            oval(c, x+124+math.cos(a)*48, 705+math.sin(a)*37, 24, 18, ["ee744c","f9b765","f37a93"][j%3])
        for j in range(3):
            box(c, x+15+j*24, 783+j*10, 151-j*18, 7, ("bf6b9a","75a2c6","d6a973")[j], 3)
    if not staged:
        screen(c, 1607, 737, 165, "INCOMING", "Mom", 93)
    box(c, 1420, 536, 190, 53, "292637", 8)
    label(c, "2:00 AM", 1515, 575, 33)
    K.seat(c, 1130, 1002, FLOOR, 177, "75578d")
    box(c, 1150, 867, 131, 19, "353041", 4)
    for row in range(2):
        for key in range(11):
            box(c,1155+11*key,870+7*row,8,5,"a6a1b7",1)
    oval(c, 1312, 877, 19, 11, "3c344b")
    line(c, ((1311,869),(1311,874)), "b7a9be", 2)


def cot(c, x, y, w, ground, color="ca9ad0"):
    for dx in (13, w-31):
        box(c, x+dx, y+15, 18, ground-y-15, "55516d")
    box(c, x, y, w, 39, color, 13)
    box(c, x+10, y-15, w*.35, 23, "ffefd9", 9)


def delivery(c, *, staged=False):
    wall(c, "clinic")
    box(c, 651, 439, 1098, 316, "c7e4df", 18)
    line(c, ((680, 444), (1740, 444)), "769b9e", 10)
    for x in (*range(675, 856, 29), *range(1505, 1744, 29)):
        box(c, x, 446, 35, 335, "a4cfca" if x % 2 else "8bbab6", 12)
    # Vital-signs monitor and wheeled IV pole.
    line(c, ((914, 1025), (914, 657)), "729296", 12)
    box(c, 819, 619, 189, 105, "476368", 12)
    box(c, 830, 630, 167, 82, "183a40", 8)
    line(c, ((840, 674), (868, 674), (876, 660), (888, 693),
             (907, 643), (921, 674), (951, 674)), "84efb0", 4)
    label(c, "78", 974, 665, 17, "a2f0c2")
    line(c, ((1117, 1040), (1156, 1023), (1194, 1040)), "527a82", 9)
    line(c, ((1156, 1023), (1156, 610), (1111, 610)), "527a82", 8)
    box(c, 1091, 629, 40, 75, "dff6f1", 8)
    box(c, 1096, 663, 30, 34, "afddde", 4)
    c.move_to(1111, 704)
    c.curve_to(1111, 766, 1094, 809, 1057, 852)
    c.set_source_rgb(*I.C("79a8a8"))
    c.set_line_width(3)
    c.stroke()
    if staged:
        return
    bed(c, 710, 904, 467, 1.22, "a7c8ce")
    box(c, 752, 855, 397, 83, "f1f9ef", 17)
    box(c, 789, 866, 110, 65, "d7edeb", 15)
    if not staged:
        lying(c, "MOM", 1148, 898, 355, relaxed(emo="sad"))
    if not staged:
        hospital_blanket(c)
    for x in (737, 1118):
        oval(c, x, 982, 12, 12, "4e676c")
    if not staged:
        drone(c, 1145, 554)


def hospital_blanket(c):
    box(c, 909, 852, 250, 79, "94bdb6", 14)
    line(c, ((917,857),(917,926)), "d5eae3", 5)
    line(c, ((976,875),(976,915)), "a6d0c7", 3)


def bassinet(c, x, y, front=False):
    if not front:
        for dx in (37, 169):
            line(c, ((x+dx, y+22), (x+dx, FLOOR-9)), "61828c", 10)
            oval(c, x+dx, FLOOR-7, 12, 12, "536b76")
        line(c, ((x+25,y+65),(x+181,y+65)), "a5bfc5", 8)
        box(c, x, y, 206, 32, "79a7b1", 9)
        box(c, x+7, y-9, 192, 25, "edf7f1", 10)
        box(c, x+10, y-18, 70, 26, "fff9e9", 8)
        return
    c.move_to(x-6, y-47)
    c.line_to(x+212, y-47)
    c.line_to(x+194, y+21)
    c.line_to(x+13, y+21)
    c.close_path()
    c.set_source_rgba(*I.C("bde5e5"), .27)
    c.fill()
    line(c, ((x-6,y-47),(x+13,y+21),(x+194,y+21),(x+212,y-47)), "8fb6bf", 4)
    line(c, ((x-6,y-47),(x+212,y-47)), "d7f4f1", 5)


def drone(c, x, y):
    for side in (-1, 1):
        line(c, ((x,y),(x+side*103,y-32)), "37344c", 13)
        oval(c, x+side*103, y-38, 55, 7, "abaebd")
        box(c, x+side*103-9, y-37, 18, 25, "595572")
    box(c, x-48,y-20,96,41,"544968",12)
    oval(c,x,y+20,16,14,"292239")
    oval(c,x+35,y,5,5,"ff485d")


def bed(c, x, y, w, z, color):
    """Side-on wooden frame, raised mattress and pillow."""
    for dx in (12*z, w-19*z):
        box(c, x+dx, y+21*z, 8*z, 18*z, "51405e", 2*z)
    box(c, x, y-43*z, 9*z, 76*z, "69516b", 3*z)
    box(c, x, y+9*z, w, 19*z, "786179", 4*z)
    box(c, x+7*z, y-34*z, w-13*z, 50*z, "f1dce9", 7*z)
    box(c, x+w-9*z, y-20*z, 9*z, 48*z, "69516b", 3*z)
    box(c, x+15*z, y-30*z, 62*z, 36*z, color, 6*z)


def blanket(c, x, y, w, z, color):
    box(c, x, y-31*z, w, 48*z, color, 7*z)
    line(c, ((x+7*z,y-29*z),(x+7*z,y+12*z)), "f4dbe9", 3*z)
    for i in range(1, 4):
        dx = w*i/4
        line(c, ((x+dx,y-9*z),(x+dx+4*z,y+4*z)), "d4b5d1", 2*z)


def pillow_head(c, who, x, y, r, pose):
    ch = PAJAMAS[who % len(PAJAMAS)] if isinstance(who, int) else CAST[who]
    I.glossy_ball(c, x, y, r, ch.head)
    I._face(c, ch, x, y, r, pose, 0)
    if isinstance(who, str):
        accessories(c, who, {"head": (x, y, r)}, pose)


def sleeper(c, x, y, z, color, who, pose, rise=0, hospital=False):
    """Side view with the pillow and blanket nested inside the mattress."""
    c.save()
    c.translate(x, y)
    c.scale(z, z)
    if not hospital:
        oval(c, 170, 52, 184, 10, "aa7898")
        for leg in (24, 311):
            box(c, leg, 15, 11, 37, "53425e", 3)
    box(c, 0, -83-rise, 12, 109+rise, "705775", 5)
    poly(c, ((0,0),(35,-34),(356,-34),(330,0)), "fff2ea")
    box(c, 0, -1, 333, 23, "dfc6d9", 7)
    box(c, 0, 21, 333, 10, "806184", 4)
    c.save()
    c.translate(55, -29-rise)
    c.rotate(.17)
    box(c,-45,-20,96,34,"fff5e5",11)
    c.restore()
    if rise:
        poly(c, ((17,-10),(17,-63-rise),(118,-12)), "f4e5e7")
    pillow_head(c, who, 59, -40-rise, 31, pose)
    c.move_to(82,-53-rise)
    c.curve_to(119,-59-rise,141,-36,185,-36)
    c.line_to(321,-34)
    c.curve_to(343,-34,337,-9,324,11)
    c.line_to(86,11)
    c.curve_to(79,-5,87,-22-rise,82,-53-rise)
    c.close_path()
    I.fill_line(c,I.C(color),2,I.C("8e708c"))
    line(c, ((86,-54-rise),(88,-17),(85,7)), "f0dce9", 5)
    for j in (147, 211, 275):
        line(c, ((j,-33),(j-7,7)), "ddbdd6", 2)
    c.restore()


def beds(c, *, staged=False, awake=False):
    wall(c, "pink", floor=476)
    for row in range(7):
        z = .26 + .054*row
        y = 515 + 7*row*row + 37*row
        for col in range(10):
            x = 1200+(col-4.5)*(112+23*row) + (28 if row%2 else 0)
            if row >= 5 and 720 < x < 1810:
                continue
            color = ("ae799d","8796a8","9c82ac","bc9580")[(col+row)%4]
            pose = relaxed(0, "laugh" if awake else "neutral")
            pose.update(blink=1 if awake or (col+row)%5 else .60)
            sleeper(c,x,y,z,color,col+row,pose,rise=14 if awake else 0)
    bed(c, 985, 1040, 220, .95, "f7d4df")
    box(c, 1000, 1001, 94, 31, "fff3cf", 10)
    label(c, "$100,000", 1047, 1022, 17, "684b60")
    if not staged:
        sleeper(c,1240,1039,1.12,"ab91b8",1,relaxed())

def mall(c, *, counter=True, signs=True):
    wall(c, "night")
    for y in (480, 840):
        for x, title in ((250,"TOYS"),(635,"CINEMA"),(1340,"GAMES"),(1745,"SNACKS")):
            box(c,x,y-240,322,235,"596483",5)
            for n in range(4):
                box(c,x+20+n*74,y-163,56,129,("677f9b","99759c")[n%2],2)
            if signs:
                label(c,title,x+161,y-187,30)
        line(c,((100,y),(2290,y)),"c2a8cb",9)
    box(c,1060,260,245,575,"b4a6c5")
    box(c,1078,305,209,520,"65667f")
    line(c,((1182,308),(1182,826)),"a89cb9",6)
    oval(c, 950, 1035, 370, 80, "6f7293")
    oval(c, 950, 1008, 365, 75, "94b9cd")
    oval(c, 950, 1008, 326, 53, "567da5")
    oval(c, 946, 1004, 45, 12, "a5d0dd")
    for dx in (-195, -125, 0, 125, 195):
        end = 946+dx
        for color, width, offset in (("7fb1cf", 11, 2), ("d7f6fa", 4, 0)):
            c.move_to(946+dx*.035, 998+offset)
            c.curve_to(946+dx*.14-4, 813+abs(dx)*.25, end-dx*.25,
                       839+abs(dx)*.25, end, 1005+offset)
            c.set_source_rgb(*I.C(color))
            c.set_line_width(width)
            c.stroke()
        oval(c, end, 1007, 19, 5, "a9e0eb")
        for j in range(4):
            oval(c, end+(j-1.5)*8, 997-(j%2)*11, 2, 4, "d1f4fa")
    for dx in (-103,103):
        oval(c,1575+dx,692,50,54,"ba875d")
    oval(c,1575,926,160,155,"ba875d")
    oval(c,1575,759,128,112,"cb9669")
    oval(c,1575,805,64,44,"efd0a6")
    for dx in (-47,47):
        oval(c,1575+dx,750,13,15,"473440")
    oval(c,1575,791,22,12,"694b42")
    for dx in (-116,116):
        oval(c,1575+dx,1044,77,49,"dba77b")
    if counter:
        screen(c, 1350,492,430,"BABY LEO","30,000,000")


def ball_pit(c, *, crew_signs=True):
    wall(c, "pink")
    screen(c, 920,410,560,"BALL PIT","10,000,000")
    for x in (290, 1700):
        K.table(c,x,934,330,FLOOR,"aa77a4")
        for i in range(4):
            box(c,x+14+i*78,869,65,65,("b58fca","e6a9cd")[i%2],8)
            oval(c,x+46+i*78,900,12,12,("ffd471","9adfce")[i%2])
        if crew_signs:
            box(c,x+61,546,208,110,"6d4578",10)
            label(c,"BALL CREW",x+165,612,25)
    oval(c,1200,975,825,272,"706694")
    oval(c,1200,944,806,238,"3c304a")
    rng = random.Random(54)
    for _ in range(3100):
        y = rng.uniform(719,1144)
        x = rng.uniform(410,1990)
        if ((x-1200)/785)**2+((y-944)/227)**2 < 1:
            r = 6+(y-719)*.023
            oval(c,x,y,r,r,rng.choice(("fa789d","ffc854","9fe8c6","8cb7ee","da84ef")))
    return 944


def track(c):
    K.gradient(c,0,0,W,H,"96dbf0","e6ebdb")
    for i in range(19):
        x = i*140
        oval(c,x,559,112,127,"8dc99d")
    poly(c,((0,645),(2400,576),(2400,1350),(0,1350)),"777583")
    for y in (695, 1070, 1270):
        line(c, ((0,y+100),(2400,y-25)), "e8dcc5", 15)
    for x in range(30,2370,75):
        oval(c,x,720,42,35,"44414f")
        oval(c,x,713,21,16,"282734")
    for i in range(9):
        x = 290+i*220
        line(c,((x,651),(x,362)), "5c5670", 6)
        poly(c,((x,365),(x+78,379),(x,409)),("ef8279","ffcd72","b785a6")[i%3])
    for y in (484,545,606):
        box(c,234,y,1932,51,"686578",5)
        for i in range(35):
            x = 260+i*54+(y%7)*3
            oval(c,x,y+20,17,17,("a38b75","897986","ad7f7d","719183","c5a175")[(i+y)%5])
            I.glossy_ball(c,x,y-4,10,base=(.18+.045*(i%3),.13+.028*(i%3),.14))
    for j in range(12):
        x,y=438+22*j,824+24*j
        for row in range(2):
            poly(c,((x+row*22,y-row*9),(x+22+row*22,y+8-row*9),
                    (x+44+row*22,y+32-row*9),(x+22+row*22,y+24-row*9)),
                 "e8dfc9" if (j+row)%2 else "3d3848")

def kart(c,x,y,color,front=False,wide=False):
    if wide:
        box(c,x-150,y-84 if front else y-105,298,51 if front else 43,color,16)
        if not front:
            box(c,x+19,y-155,76,121,"474252",18)
    if front:
        box(c,x-134,y-85,268,55,color,18)
        line(c,((x+55,y-79),(x+80,y-161)),"373144",9)
        oval(c,x+82,y-164,33,12,"4f4856")
        for dx in (-92,92):
            oval(c,x+dx,y-31,42,38,"33313d")
            oval(c,x+dx,y-31,17,17,"a8a3aa")
    else:
        box(c,x-98,y-155,77,121,"474252",18)
        box(c,x-111,y-99,166,28,"494452")


def comic(c,x,y,s=1.):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    box(c,-62,-85,124,170,"fff2ba",7)
    box(c,-51,-74,102,42,"955bcc",4)
    label(c,"SUPER LEO",0,-47,15)
    poly(c,((-2,-10),(-43,57),(39,47),(21,-9)),"e97099")
    I.glossy_ball(c,7,9,24)
    for dx in (-8,8):
        oval(c,7+dx,8,4,6,"ffffff")
    c.restore()


def nursery(c):
    K.draw_set(c,"bedroom","night")
    box(c, 1684, 874, 112, 46, "494759", 7)
    label(c, "6:00", 1735, 905, 23, "c4ebc1")
    K.seat(c,1035,1008,FLOOR,180,"9c76a6")
    cot(c,1167,967,347,FLOOR,"bc9ebe")
    screen(c, 1390,668,218,"BABY LEO","30,000,000",86)
    box(c, 1135,515,146,50,"962d65")
    label(c,"ON AIR",1208,550,28)


def crib_rail(c):
    for x in range(1173,1520,34):
        box(c,x,946,9,69,"d5acc9",4)
    box(c,1165,937,354,16,"e9c6e1",6)


def castle(c, *, counter=True):
    wall(c,"pink")
    for x in (525, 1420):
        box(c,x,557,321,538,"bf8b63",4)
        for i in range(4):
            box(c,x+i*83,512,65,73,"d6a67d",4)
        box(c,x+130,690,62,119,"744f4d")
        for y in (840,930,1040):
            line(c,((x+9,y),(x+309,y)),"a87455",4)
    box(c,846,654,574,441,"d1a17a",4)
    box(c,1010,725,245,370,"986752",15)
    for x in range(1040,1250,44):
        line(c,((x,750),(x,1090)),"805142",3)
    for x in (624,1630):
        line(c,((x,508),(x,348)),"76495f",7)
        poly(c,((x,351),(x+119,375),(x,416)),"e786a5")
    if counter:
        screen(c, 1512,741,349,"BABY LEO","30,000,000",106)


def island(c, *, helicopter=True):
    K.gradient(c,0,0,W,H,"89d3ed","4daebc")
    box(c,0,598,W,752,"5cc8ca",0)
    oval(c,1290,897,701,207,"9be5d6")
    oval(c,1290,871,630,166,"f0cb89")
    oval(c,1290,826,481,104,"8cc78a")
    for i in range(8):
        x = 975+i*88
        y = 846-18*(i%3)
        line(c,((x,y),(x+20,y-105)),"93654c",12)
        for dx,dy in ((-49,17),(-32,-29),(32,-27),(52,10)):
            oval(c,x+20+dx*.65,y-106+dy,32,12,"4f9c69")
    for x,y in ((490,788),(570,1020),(1870,785),(1800,1000),(1690,1041)):
        line(c,((x-37,y),(x+49,y-9)), "a0e4dd",4)
    box(c,1324,838,134,40,"a47e61",5)
    poly(c,((1308,840),(1391,783),(1476,840)),"c78e70")
    box(c,1373,845,30,33,"654b55",3)
    if helicopter:
        K.helicopter(c,790,463,.65,door_open=False)


def laundry(c, *, counter=True):
    wall(c,"blue")
    K.door(c,1525,FLOOR,"9788a9")
    box(c,675,530,582,24,"81677a")
    for i in range(8):
        x = 699+i*65
        box(c,x,453-10*(i%3),42,77+10*(i%3),("ad87be","a3c3c8","df9bb6")[i%3])
    for x in (730,988):
        box(c,x,816,245,284,"d8cedc",15)
        box(c,x+5,825,234,41,"b5a9bf",6)
        oval(c,x+122,972,81,80,"a99cb7")
        oval(c,x+122,972,65,64,"626780")
        oval(c,x+101,950,28,20,"8b96ab")
    if counter:
        screen(c, 1690,730,238,"BABY LEO","30,000,000",94)
    K.seat(c,1275,1007,FLOOR,170,"a0739e")


def kitchen(c):
    K.draw_set(c,"kitchen","night",table=False)
    K.table(c,878,964,592,FLOOR,"a97d74")
    screen(c,1432,848,230,"BABY LEO","30,000,000",94)


def maze(c, platform=False, *, balls=True, counter=True):
    K.gradient(c,0,0,W,H,"38385e","8e94b7")
    for row in range(7):
        y = 335+row*47
        box(c,0,y,W,39,("727498","8887aa")[row%2],0)
        for x in range(20,W,29):
            oval(c,x+(row%2)*13,y+10,3,4,("d9a6ca","a7cdeb","f2d694")[(x+row)%3])
    box(c,0,665,W,685,"77a687",0)
    for row in range(5):
        y = 700+row*112
        for col in range(7):
            x = -30+col*362+(row%2)*120
            shade = ("bd7fd1","75bad0","daa0c6")[(row+col)%3]
            poly(c,((x,y),(x+32,y-27),(x+258,y-27),(x+231,y)),shade)
            box(c,x,y,230,38,shade,3)
            box(c,x,y,34,91,shade,3)
    oval(c,1210,1190,360,96,"49976e")
    oval(c,1210,1177,330,76,"a8db52")
    for x,y,r in (((500,956,86),(1640,1060,103),(1890,837,58)) if balls else ()):
        oval(c,x,y,r,r,"dfc076")
        line(c,((x-r*.64,y+r*.50),(x,y-r*.22),(x+r*.52,y-r*.77)),"fce7a5",8)
    if counter:
        screen(c,950,273,500,"BABY LEO","100,000,000",145)
    if platform:
        for x in (866,1515):
            box(c,x,TOP,39,421,"93749c",4)
        for j in range(5):
            y=TOP+72+j*67
            line(c,((891,y),(1535,y+52)),"b095b4",12)
        box(c,811,TOP,797,53,"a784ac",5)
        box(c,1167,TOP-13,242,22,"d86883",5)
        for x in (836,1560):
            box(c,x,TOP-86,13,86,"dbb9d5",4)
        box(c,990,TOP-138,65,138,"6f5c81")
        box(c,978,TOP-152,88,22,"b7a0bd")
        oval(c,1021,TOP-157,29,13,"ef496d")


def park(c):
    K.gradient(c,0,0,W,H,"a6dff0","fcf1cc")
    for x in range(60,2400,140):
        oval(c,x,584,132,147,"a7ca94")
    box(c,0,620,W,730,"b6d39c",0)
    oval(c,1650,825,732,209,"86b9a7")
    oval(c,1650,812,696,178,"8dcbd3")
    for i,(x,y) in enumerate(((1470,849),(1590,800),(1670,837),(1750,854))):
        s=1 if i==0 else .65
        oval(c,x,y,31*s,16*s,"ffebae")
        oval(c,x-21*s,y-13*s,14*s,14*s,"ffebae")
        oval(c,x-34*s,y-10*s,8*s,4*s,"dc9364")
        oval(c,x-24*s,y-16*s,2*s,2*s,"493548")
        line(c,((x+34*s,y+8),(x+73*s,y+4)),"c9e6df",3)
    poly(c,((0,1070),(2400,1018),(2400,1350),(0,1350)),"e6d3ac")
    K.seat(c,1135,1011,FLOOR,470,"b7886e")
    for i in range(60):
        x=(i*193)%2380
        y=938+(i*17)%101
        if x<840 or x>1480:
            oval(c,x,y,5,4,("e9a2b7","f3dda6","fff4e0")[i%3])


def studio(c):
    """Thumbnail-matched pink treatment of the shared studio layout."""
    K.draw_set(c, "studio", "night")
    for x in (294,1839):
        box(c,x,179,232,785,"79446e",10)
        for dx in range(16,221,25):
            box(c,x+dx,201,6,734,"cf589a",2)
    for x in (545,1738):
        K.halo(c,x,527,209,266,"ff50b2",.54)
    for x in (680, 1605):
        box(c,x,368,12,335,"ff72bd",5)
    screen(c,692,373,906,"BABY LEO","100,000,000",318)
    for x in (540,1740):
        oval(c,x,527,60,60,"f697d2")
        oval(c,x,527,48,48,"614263")
        line(c,((x,587),(x,1000)),"5d3b63",7)


def hook_arena(c):
    """Night stadium, with walkable cross-aisles behind the scaffold."""
    K.gradient(c,0,0,W,H,"10132f","596087")
    for x in (240, 755, 1650, 2170):
        line(c,((x,338),(x,120)), "656b93", 10)
        for side in (-1,1):
            c.move_to(x,145)
            c.line_to(x+side*24,146)
            c.line_to(x+side*490,755)
            c.line_to(x+side*310,755)
            c.close_path()
            c.set_source_rgba(.65,.75,1,.10)
            c.fill()
        box(c,x-68,113,136,43,"313651",6)
        for j in range(6):
            box(c,x-60+j*20,119,15,27,"f9eac5",3)
    for row in range(7):
        y=335+row*44
        box(c,0,y,W,43,("384263","42496c")[row%2],0)
        line(c,((0,y+42),(W,y+42)),"657299",3)
        for j in range(76):
            x=j*32+13+(row%2)*14
            if j%16 in (0,1):
                continue
            color=("c67d91","9a93c4","dcb884","75ac9f","b693af")[((j*7)^row)%5]
            oval(c,x,y+27,9,12,color)
            oval(c,x,y+14,7,8,("25213a","45323e","30283c")[(j+row)%3])
    for x,words in ((465,"MAXIMUM"),(1840,"100M!")):
        box(c,x-112,498,224,57,"71345d",5)
        label(c,words,x,536,28,"ffe8c8")
    poly(c,((0,642),(W,642),(W,H),(0,H)),"527e77")


HOOK_LANES = (870, 1083, 1298)
FOAM = (
    ("75acd2", "4b749d", "304d72"),
    ("c991c3", "956290", "634667"),
    ("e8a1a6", "b77082", "814f66"),
    ("f2c080", "ad7c57", "785344"),
)


def foam_wall(c, x, ground, width, height, palette):
    light, mid, dark = palette
    top = ground-height
    # The wall has a thick top and a rounded front shoulder. Its base and
    # directional shadow share the footprint on the lane floor.
    poly(c,((x+15,ground-24),(x+width+57,ground-27),
            (x+width+142,ground+35),(x+86,ground+40),(x,ground)), "365e59")
    poly(c,((x+width-12,top+15),(x+width+52,top-21),
            (x+width+52,ground-34),(x+width-12,ground-2)), dark)
    I.rrect(c,x,top,width,height,18)
    face=cairo.LinearGradient(0,top,0,ground)
    for stop,color in ((0,light),(.21,mid),(.84,mid),(1,dark)):
        face.add_color_stop_rgb(stop,*I.C(color))
    c.set_source(face)
    c.fill()
    c.move_to(x+5,top+12)
    c.curve_to(x+11,top+2,x+42,top-32,x+63,top-35)
    c.line_to(x+width+24,top-35)
    c.curve_to(x+width+63,top-35,x+width+61,top-23,x+width+49,top-14)
    c.line_to(x+width-5,top+22)
    c.curve_to(x+width-18,top+13,x+18,top+13,x+5,top+12)
    c.close_path()
    I.fill_line(c,I.C(light),2,I.C(mid))
    for seam in range(78,int(width)-24,78):
        c.move_to(x+seam+49,top-34)
        c.curve_to(x+seam+36,top-22,x+seam+11,top-6,x+seam,top+14)
        c.line_to(x+seam,ground-9)
        c.set_line_width(2.5)
        c.set_source_rgb(*I.C(dark))
        c.stroke()
    line(c,((x+15,ground-12),(x+width-15,ground-12)),dark,3)


def hook_floor(c, draw_lane=None, elapsed=None):
    for row, floor in enumerate(HOOK_LANES):
        ground = floor-82
        # Stagger the cross-aisles so adjacent corridors have alternating
        # entrances. Foreground walls occlude the lane behind them.
        spans = (
            ((-70,620),(705,485),(1314,395),(1870,550)),
            ((-72,415),(495,489),(1112,599),(1850,590)),
            ((-75,360),(397,305),(1695,298),(2117,307)),
        )[row]
        poly(c,((0,ground-17),(W,ground-17),(W,floor+29),(0,floor+29)),
             ("5e8980","689287","6b9689")[row])
        for col,(x,width) in enumerate(spans):
            palette = FOAM[(col+2*row)%len(FOAM)]
            height = 110+row*13
            if (col+row)%2 == 0:
                # A rear-facing return creates a turn at the end of the span.
                foam_wall(c,x+42,ground-51,60,height,palette)
            foam_wall(c,x,ground,width,height,palette)
        if draw_lane is not None:
            draw_lane(row)
    oval(c,1210,1190,392,117,"375c5b")
    oval(c,1210,1179,371,102,"808c8d")
    oval(c,1210,1187,348,87,"315b54")
    oval(c,1210,1199,331,70,"619834")
    oval(c,1210,1205,307,58,"9bcc4b")
    if elapsed is not None:
        for j in range(10):
            x = 961+54*j
            y = 1198+21*math.sin(j*1.7)
            radius = 3+4*((elapsed*.9+j*.37)%1)
            oval(c,x,y,radius*1.5,radius*.61,"ceec86")


def hook_platform(c, compression=1):
    from ysh_c import scaffold

    if compression < 1:
        deck_edge = TOP+37
        c.save()
        c.rectangle(0,deck_edge,W,H)
        c.clip()
        c.translate(0,deck_edge)
        c.scale(1,(compression*(1246-TOP)-37)/(1246-deck_edge))
        c.translate(0,-deck_edge)
        scaffold(c)
        c.restore()
        c.save()
        c.rectangle(0,0,W,deck_edge)
        c.clip()
        scaffold(c)
        c.restore()
    else:
        scaffold(c)
    for x in range(822,1590,125):
        line(c,((x,TOP),(x,TOP-78)),"c7b7ce",7)
    line(c,((822,TOP-77),(1578,TOP-77)),"c7b7ce",9)
    line(c,((822,TOP-40),(1578,TOP-40)),"a393b1",5)


def edit_room(c, view):
    wall(c, "night", floor=1065)
    K.window(c, 462, 455, 385, 276, "night", trim="504970")
    for i in range(10):
        x=853+i*116
        line(c,((x,423),(x,1055)),"645572",2)
    for j in range(12):
        x=483+j*27
        height=30+(37*j)%101
        box(c,x,704-height,24,height,"2a2948",0)
        for k in range(2,height//13):
            box(c,x+4+(k%2)*9,695-k*13,4,4,"dfb583",1)
    # Duvet, sheet and pillow sit on the raised mattress and timber frame.
    oval(c,661,1091,308,31,"51445d")
    for x in (425,830,907):
        box(c,x,969,19,111,"382f48",3)
    box(c,412,827,35,184,"503955",10)
    box(c,412,957,509,51,"674657",7)
    poly(c,((410,901),(510,864),(842,864),(925,916),(925,966),(410,966)),"b9adc7")
    poly(c,((410,901),(510,864),(842,864),(925,916),(410,916)),"e1ccd9")
    box(c,446,880,134,37,"f1dce1",15)
    line(c,((464,898),(497,889),(551,894)),"cfb3c6",3)
    poly(c,((559,893),(621,878),(684,894),(763,875),(844,885),
            (921,925),(910,996),(833,977),(776,994),(680,966),(604,985)),"755994")
    poly(c,((559,893),(621,878),(684,894),(763,875),(844,885),(921,925),
            (816,939),(760,922),(695,942),(623,925),(574,934)),"9b78ac")
    for fold in (((582,910),(622,894),(685,911)),((735,904),(777,890),(841,910)),
                 ((790,940),(820,955),(889,943)),((620,943),(666,933),(684,954))):
        line(c,fold,"b897c0",3)
    for x,y,title,ink in ((880,491,"MAXIMUM","df769e"), (1177,401,"ORBITAL","91acd8"),
                          (1500,529,"AFTER HOURS","f4ad80")):
        box(c,x-5,y-5,177,126,"42334f",5)
        box(c,x,y,167,117,"342b51",2)
        oval(c,x+103,y+37,19,18,ink)
        poly(c,((x+6,y+86),(x+53,y+43),(x+83,y+72),(x+117,y+53),(x+161,y+87)),ink)
        label(c,title,x+83,y+104,13,"fff3e1")
    for x,y in ((925,693),(1467,698)):
        box(c,x,y,234,13,"4b394e",3)
        for post in (x+17,x+202):
            poly(c,((post,y+10),(post+18,y+10),(post,y+38)),"402f47")
        for i in range(3):
            dx=x+92+42*i
            box(c,dx,y-23,37,22,("4e475f","5d6888","725c72")[i],4)
            line(c,((dx+6,y-16),(dx+20,y-16)),"a48aa6",2)
            oval(c,dx+28,y-11,2,2,"a2f0ad")
        for i,color in enumerate(("aa7b9a","ca996f")):
            dx=x+24+32*i
            box(c,dx-8,y-26,16,24,color,4)
            oval(c,dx,y-35,9,10,color)
            oval(c,dx-3,y-35,1.3,1.3,"332a42")
            oval(c,dx+3,y-35,1.3,1.3,"332a42")
        c.move_to(x+177,y)
        c.curve_to(x+174,y+69,x+227,y+70,x+217,y+11)
        c.set_source_rgb(*I.C("35283f"))
        c.set_line_width(4)
        c.stroke()
    box(c,1359,570,126,53,"33263d",7)
    label(c,"2:00 AM",1422,604,24,"f5a399")
    c.move_to(850,476)
    c.curve_to(1070,539,1145,444,1286,490)
    c.curve_to(1420,536,1545,487,1698,453)
    c.set_source_rgb(*I.C("3d324d"))
    c.set_line_width(4)
    c.stroke()
    for x,y in ((884,485),(938,494),(992,494),(1046,488),(1100,479),(1154,475),
                (1208,477),(1262,484),(1316,499),(1370,510),(1424,512),
                (1478,507),(1532,495),(1586,481),(1640,466)):
        K.halo(c,x,y+6,15,18,"ffc489",.25)
        oval(c,x,y+5,4,6,"ffe3ad")
    poly(c,((551,1111),(1124,1111),(1301,1260),(419,1260)),"4e426a")
    poly(c,((574,1120),(1101,1120),(1248,1245),(467,1245)),"766089")
    line(c,((489,1233),(1228,1233)),"aa82a3",4)
    oval(c,763,1113,104,16,"53435f")
    poly(c,((682,1106),(719,1087),(747,1096),(770,1080),(807,1091),(838,1111),
            (771,1122),(716,1116)),"ae7c99")
    line(c,((717,1104),(748,1108),(772,1100),(807,1104)),"ca9ab2",4)
    poly(c,((934,1095),(1041,1095),(1071,1123),(916,1123)),"c69d80")
    poly(c,((916,1123),(1071,1123),(1071,1133),(916,1133)),"876355")
    label(c,"PIZZA",991,1119,14,"834c61")
    for x,y in ((871,1111),(1501,1108),(1583,1121)):
        oval(c,x+8,y+16,20,5,"4a3b56")
        box(c,x,y-13,16,29,"ad617e",3)
        oval(c,x+8,y-13,8,3,"dbc5d0")
        line(c,((x+4,y+9),(x+12,y-5)),"f4b6ad",2)
    for x in (966,1032,1481,1540):
        line(c,((x,889),(x+5,973),(x+31,1045),(x+68,1039)),"353047",4)
    if view == "side":
        # Long side of the desktop recedes toward the window.
        poly(c,((1210,888),(1275,823),(1773,823),(1657,888)),"6e5c75")
        box(c,1210,886,449,21,"50425a",4)
        for x in (1233,1619):
            box(c,x,908,20,192,"4a3b51",3)
        for x,y in ((1382,819),(1504,812),(1601,803)):
            line(c,((x,y+38),(x+24,y+38),(x+34,y-64)), "363147",6)
            poly(c,((x+12,y-134),(x+43,y-148),(x+70,y-12),(x+34,y+4)),"222638")
            line(c,((x+15,y-125),(x+37,y-12)),"a58ad0",4)
        poly(c,((1211,879),(1264,879),(1297,855),(1258,854)),"302d3d")
        for j in range(4):
            line(c,((1228+j*12,874),(1253+j*10,858)),"a795ad",2)
        oval(c,1295,876,19,8,"302b41")
        oval(c,1558,869,65,10,"9a6e66")
        box(c,1519,863-32,15,32,"c07783",3)
        oval(c,1526,831,7,2,"dab5aa")
        poly(c,((1324,866),(1381,853),(1429,858),(1371,874)),"c29d78")
        line(c,((1324,866),(1371,874),(1429,858)),"947258",4)
        K.halo(c,1568,765,275,190,"f2b188",.18)
        line(c,((1602,868),(1599,773),(1568,746)),"775d6b",7)
        poly(c,((1567,735),(1601,749),(1587,772),(1547,753)),"dba67d")
        return
    if view == "front":
        K.seat(c, 1165, 1002, FLOOR, 176, "604f77")
        K.halo(c,1486,905,213,184,"f6b281",.19)
        line(c,((1454,1026),(1454,916),(1487,886)),"786073",8)
        poly(c,((1473,876),(1498,883),(1517,906),(1465,902)),"dfaa82")
        return
    for leg in (799,1565):
        box(c,leg,888,25,212,"5c4254",3)
    poly(c,((824,816),(1558,816),(1612,884),(779,884)),"726078")
    box(c,779,880,833,26,"473d59",6)
    for i in range(3):
        x=790+i*267
        box(c,x+112,799,27,79,"353043",3)
        box(c,x+75,872,101,11,"353043",4)
        box(c,x,625,250,205,"2c293d",9)
    oval(c,1517,863,76,12,"a67169")
    K.halo(c,1514,788,220,130,"fac890",.16)
    line(c,((1575,859),(1565,761),(1518,740)),"795f73",8)
    poly(c,((1503,729),(1538,743),(1524,766),(1481,749)),"dca47b")
    for x,y in ((823,865),(1412,854)):
        box(c,x,y-43,20,43,"cb7c83",4)
        oval(c,x+10,y-43,10,3,"d8cce0")
        line(c,((x+4,y-13),(x+15,y-29)),"ffdab0",3)
    poly(c,((849,827),(972,822),(1033,859),(906,869)),"c09377")
    box(c,905,859,128,12,"987161",2)
    label(c,"PIZZA",942,849,13,"975163")
    for i in range(6):
        line(c,((1150+i*21,877),(1161+i*21,881)),"a6a1b7",4)
    oval(c,1312,877,19,11,"3c344b")
