"""World-space track geometry and the aerial left-hand corner."""
import math
import random
from functools import lru_cache

import cairo

import ysets as S
from ysets import I, K, box, label, line, oval, poly

FINISH = 1570
SPEED = 280
TRACKING_SPEED = 188


@lru_cache(maxsize=1)
def grandstand():
    surface = I.surf(3600, 780)
    c = cairo.Context(surface)
    K.gradient(c,0,0,3600,780,"78b8cc","e1dfc2")
    for x in range(25,3600,105):
        oval(c,x,625,112,109+(x%37),"629985")
    palette = ("ecc079","e58371","75b3a3","ba96bd","eee0c5")
    rng = random.Random(612)
    for start in range(25,3600,552):
        for x in (start+39,start+482):
            line(c,((x,715),(x,372)),"435967",11)
            line(c,((x,586),(x+55,676),(x,716)),"536c79",6)
        for row in range(4):
            y = 468+49*row
            box(c,start,y+17,510,41,"5d7484",3)
            for i in range(12):
                x = start+20+42*i+(row%2)*7
                color = rng.choice(palette)
                box(c,x-11,y-10,24,27,color,8)
                oval(c,x,y-17,9,10,rng.choice(("493d43","665153","7d5c53","4e4552")))
                if (i+row)%5 == 0:
                    line(c,((x-7,y-3),(x-15,y-20)),color,6)
            line(c,((start,y+21),(start+512,y+21)),"9fb2b8",3)
        poly(c,((start-13,409),(start+34,377),(start+480,377),(start+527,409)),"445d71")
        line(c,((start-13,410),(start+527,410)),"d6c7aa",6)
        box(c,start+45,665,422,38,"466675",4)
        label(c,("MAXIMUM","CHAOS CREW")[(start//552)%2],start+256,690,22,"f4dfbf")
    return surface


def tire(c,x,y,rx=34,ry=16,angle=0):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    oval(c,0,4,rx,ry,"25303a")
    oval(c,0,0,rx,ry,"3c4651")
    oval(c,0,0,rx*.57,ry*.52,"202831")
    oval(c,0,2,rx*.40,ry*.34,"566069")
    c.restore()


def straight(c, pan, *, line_visible=False, result=False, lights=None):
    c.set_source_surface(grandstand(),pan*.73-220,0)
    c.paint()
    box(c,-700,748,4500,640,"525968")
    box(c,-700,761,4500,451,"646a76")
    for j in range(170):
        x = -610+(j*197)%4100
        y = 800+(j*103)%380
        line(c,((x,y),(x+6+j%14,y+1)),"6d737d",2)
    for x in range(-600,3700,100):
        for y in (766,1167):
            poly(c,((x,y),(x+100,y),(x+110,y+21),(x+10,y+21)),
                 "d96863" if (x//100)%2 else "f3e5d2")
    for y in (793,1158):
        line(c,((-700,y),(3800,y)),"ece6d7",4)
    for x in range(-600,3700,158):
        line(c,((x,978),(x+72,978)),"d8d0b8",5)
    for x in range(-620,3700,340):
        flag_x = x+pan*.73
        line(c,((flag_x,735),(flag_x,608)),"4d6170",5)
        poly(c,((flag_x,609),(flag_x+56,621),(flag_x,641)),"e7786d")
    for x in range(-600,3700,68):
        offset_x = x+pan*.39
        tire(c,offset_x,753)
        tire(c,offset_x,738)
    if not line_visible:
        return
    for row in range(12):
        for col in range(2):
            x = FINISH + col*20
            y = 795+row*30
            box(c,x,y,20,30,"efe7d7" if (row+col)%2 else "353b48",0)
    for x in (FINISH-62, FINISH+62):
        box(c,x-13,528,26,226,"525064",4)
        for y in range(575,744,34):
            line(c,((x-11,y),(x+11,y-22)),"7f8190",3)
    box(c,FINISH-218,504,436,117,"35364b",12)
    if result:
        S.screen(c,FINISH-206,511,412,"MAXIMUM WINS","BY 1 SECOND",103)
    else:
        label(c,"START / FINISH",FINISH,547,29,"f9e8c9")
        for j in range(5):
            oval(c,FINISH+(j-2)*41,581,13,13,"252938")
            state = "57e4a1" if lights is not None and lights >= 1.18 else "ff645e"
            if lights is not None and lights >= j*.20:
                oval(c,FINISH+(j-2)*41,580,9,9,state)


def corner(c, progress):
    K.gradient(c,0,0,2400,1400,"78aa89","a3be88")
    for x in range(200,2200,87):
        y = 557+(x*17)%459
        oval(c,x,y,12,5,"6fa086")
    # Circular bands keep the apex, kerbs and vehicles in the same track plane.
    cx, cy = 1250, 1020
    for width, color in ((368,"394851"),(344,"f1e3cb"),(306,"666b77")):
        c.arc(cx,cy,490,math.pi,math.tau)
        c.set_line_width(width)
        c.set_source_rgb(*I.C(color))
        c.stroke()
    for j in range(34):
        a = math.pi+j*math.pi/34
        for radius in (322,659):
            c.arc(cx,cy,radius,a,a+math.pi/34+.002)
            c.set_line_width(14)
            c.set_source_rgb(*I.C("e16862" if j%2 else "f7ead8"))
            c.stroke()
        if j%2:
            c.arc(cx,cy,490,a,a+math.pi/44)
            c.set_line_width(4)
            c.set_source_rgb(*I.C("ece2c6"))
            c.stroke()
    for j in range(28):
        a = math.pi+(j+.5)*math.pi/28
        tire(c,cx+302*math.cos(a),cy+302*math.sin(a),14,9,a+math.pi/2)
    box(c,1112,887,276,58,"485c58",8)
    label(c,"CORNER 2",1250,924,27,"fff2d9")
    for rival, radius, a in ((True,542,6.03-2.17*progress),
                             (False,421,6.17-1.02*progress)):
        c.save()
        x, y = cx+radius*math.cos(a), cy+radius*math.sin(a)
        from motionqa import vehicle
        vehicle("Rocco" if rival else "Maximum",x,y+40,-48,52)
        c.translate(x,y)
        c.rotate(a-math.pi/2)
        width = 19 if rival else 31
        color = "e58c56" if rival else "d2558e"
        box(c,-48,-width-2,102,2*width+11,"476460",12)
        phase = radius*(2.17 if rival else 1.02)*progress/12
        for x in (-36,32):
            for y in (-width,width-10):
                box(c,x-12,y,25,13,"29323b",3)
                for groove in range(3):
                    tread = x-9+(phase+groove*7)%21
                    line(c,((tread,y+2),(tread,y+11)),"515763",2)
        box(c,-46,-width+6,93,2*width-12,"313645",10)
        box(c,-42,-width+8,84,2*width-16,color,9)
        box(c,-18,-width+9,26,2*width-18,"49394b",6)
        for y in ((0,) if rival else (-14,14)):
            oval(c,-10,y,10,10,"eb793e" if rival else "e3d9e8")
        if not rival:
            box(c,-41,-9,18,18,"794365",5)
            oval(c,-32,0,6,6,"ffd447")
        box(c,24,-10,16,20,"f5e7cd",3)
        label(c,"7" if rival else "1",32,4,11,"47384d")
        c.restore()
