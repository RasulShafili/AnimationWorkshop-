"""Production backgrounds for the ward, sleep challenge and shopping mall."""
import math
import random

import ysets as S
from ysets import I, K, box, label, line, oval, poly
from ycast import relaxed


def ward(c):
    S.delivery(c, staged=True)
    box(c, 872, 457, 604, 151, "749da3", 8)
    K.gradient(c, 882, 467, 584, 130, "8ab9d3", "edf7e3")
    for x in range(895, 1470, 39):
        h = 14 + x % 41
        box(c, x, 596-h, 33, h, "a0bfc4", 2)
    for x in (1074, 1271):
        box(c, x, 464, 8, 134, "dae9e4")
    box(c, 863, 598, 622, 12, "f3f9ee", 3)
    for x in (545, 1785):
        box(c, x, 855, 141, 231, "5a8b8f", 8)
        for y in (876, 947, 1018):
            box(c, x+6, y, 129, 61, "92bcb8", 4)
            box(c, x+52, y+9, 37, 5, "52777e", 2)
        box(c, x-7, 850, 155, 18, "ddeddf", 4)
    for i in range(7):
        x, y = 607+(i-3)*11, 733+(i*17)%34
        line(c, ((615,822),(x,y)), "628f61", 3)
        oval(c, x, y, 11, 8, ("e68c96","edc46b","fff1da")[i%3])
        oval(c, x, y, 4, 4, "bc796f")
    poly(c, ((592,796),(639,796),(631,850),(601,850)), "9b81a3")
    box(c, 1788, 815, 43, 34, "edf4e8", 5)
    box(c, 1846, 832, 61, 17, "c1dbd2", 3)


def hospital_rails(c):
    for x in (756, 912, 1088):
        line(c, ((x,937),(x,969)), "647f8b", 9)
    line(c, ((754,935),(1089,935)), "d5e8ec", 11)
    line(c, ((754,953),(1089,953)), "97bdc1", 7)



def newborn_quilt(c,x,y):
    c.move_to(x+102,y-40)
    c.curve_to(x+121,y-42,x+163,y-39,x+178,y-34)
    c.curve_to(x+185,y-24,x+183,y-9,x+175,y-6)
    c.line_to(x+105,y-5)
    c.curve_to(x+99,y-7,x+98,y-33,x+102,y-40)
    c.close_path()
    I.fill_line(c,I.C("dfa8c2"),2,I.C("a67494"))
    line(c,((x+109,y-39),(x+109,y-7)),"ffe1e9",4)
    for px in (x+128,x+151,x+172):
        line(c,((px,y-36),(px-4,y-10)),"eec6d8",2)

def drone(c, x, y, elapsed):
    S.drone(c, x, y)
    for side in (-1, 1):
        hub = x+side*103
        angle = elapsed*47+side*.8
        dx, dy = math.cos(angle)*53, math.sin(angle)*8
        line(c, ((hub-dx,y-38-dy),(hub+dx,y-38+dy)), "efe8ed", 4)
        oval(c, hub, y-38, 6, 4, "374255")
    oval(c, x+2, y+20, 9, 9, "55677d")
    oval(c, x+4, y+17, 3, 3, "bacdd6")


def dorm(c, awake):
    S.wall(c, "pink", floor=468)
    box(c, 0, 395, 2400, 65, "382a49")
    for x in range(180, 2380, 235):
        box(c, x, 418, 128, 11, "f6cbd6", 4)
        box(c, x+114, 479, 65, 46, "635674", 4)
    for row in range(10):
        z = .18 + .032*row
        y = 527+25*row+3.2*row**2
        spacing = 85+17*row
        for col in range(10):
            x = 1150+(col-4.5)*spacing
            if row >= 7:
                x += -90 if col<5 else 300
            shade = ("ae799d","8796a8","9c82ac","bf9789")[(col+row)%4]
            pose = relaxed(0,"laugh" if awake else "neutral")
            pose["blink"] = .15 if awake else .97
            S.sleeper(c,x,y,z,shade,col+row,pose,rise=12 if awake else 0)
    for x, y, z in ((567,880,.52),(1703,835,.42),(1950,980,.66)):
        I.draw_char(c, S.PAJAMAS[1], x,y,295*z,relaxed(1))
        for dx in (-29, 0, 25):
            line(c, ((x+51,y-122*z),(x+51+dx*z,y)), "372f42", 4)
        box(c,x+38,y-154*z,35,28*z,"372f42",4)
        oval(c,x+65,y-145*z,3,3,"fc7485")
    S.bed(c,985,1040,220,.95,"f7d4df")
    box(c,1000,1001,94,31,"fff3cf",10)
    label(c,"$100,000",1047,1022,17,"684b60")


def mall(c):
    S.mall(c,counter=False,signs=False)
    for y in (480,840):
        for j, (x, title) in enumerate(((250,"TOYS"),(635,"CINEMA"),(1340,"GAMES"),(1745,"SNACKS"))):
            if y==840 and j==2:
                box(c,x+9,y-225,104,31,"362d4c",4)
                label(c,title,x+61,y-203,15,"f8dcbf")
                continue
            box(c,x,y-234,322,226,"463d65",8)
            box(c,x+8,y-225,306,31,"362d4c",4)
            label(c,title,x+161,y-201,18,"f8dcbf")
            for k in range(3):
                left = x+17+k*98
                K.gradient(c,left,y-181,91,151,"c09d91","755e83")
                for shelf in range(3):
                    sy = y-133+shelf*42
                    line(c,((left,sy),(left+91,sy)),"ebc5a4",4)
                    for piece in range(3):
                        px = left+10+piece*25
                        height = 12+(j*5+k*9+piece*7+shelf*3)%17
                        box(c,px,sy-height,13+(piece%2)*6,height,"efb78c" if (piece+shelf)%2 else "a4c1c2",2)
                line(c,((left+10,y-170),(left+34,y-147)),"f4d5bf",2)
    for x in range(240,2120,83):
        if 1040<x<1310:
            continue
        box(c,x,459,81,38,"65718d",2)
        line(c,((x,455),(x+81,455)),"a7a0b6",3)
        line(c,((x+7,488),(x+62,467)),"8e97ae",2)
    for y in (735,766):
        poly(c,((1772,y),(2118,y-265),(2163,y-265),(1813,y)), "41405a")
        line(c,((1770,y-23),(2118,y-286),(2168,y-286)), "b1a4bd",7)
        for j in range(13):
            x = 1787+j*26
            line(c,((x,y-j*20),(x+33,y-j*20)),"84778e",3)
    for x in (582,1887):
        box(c,x-30,970,63,61,"998099",8)
        for i in range(8):
            oval(c,x+(i-4)*9,942+(i*11)%45,12,26,("547c79","6e9480")[i%2])
        for bx in (x-105,x+76):
            box(c,bx,1031,9,36,"433950",2)
        box(c,x-118,1021,213,14,"ad7992",5)


def pit(c):
    S.ball_pit(c,crew_signs=False)
    for x in (556,716,876,1520,1680,1840):
        line(c,((x,620),(x,803)),"706486",8)
    for y in range(625,785,19):
        for left,right in ((556,887),(1518,1840)):
            line(c,((left,y),(right,y+13)),"9b89a8",2)
    for x in range(558,886,19):
        for dx in (0,962):
            line(c,((x+dx,620),(x+dx,764)),"9581a0",2)
    poly(c,((1510,620),(1570,620),(1693,811),(1635,821)),"eba35d")
    line(c,((1510,620),(1635,821),(1686,828)),"ffcb89",9)
    line(c,((1569,620),(1693,811)),"d57e6a",9)
    for x, y in ((575,851),(1835,865)):
        I.draw_char(c,S.PAJAMAS[1],x,y,159,relaxed(1))
        box(c,x-13,y-103,26,16,"f2e1c3",3)
        label(c,"CREW",x,y-92,7,"736174")
