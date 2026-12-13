"""Storyboard environments and props. Positions use the IFN world pixel scale."""
import math
import random
from functools import lru_cache
from PIL import Image

import cairo

from bcast import HEIGHT, I, K, draw, relaxed, star
from sets_kit import box, oval, poly, line, label

F = K.FLOOR
W, H = K.W, K.H


def screen(c, x, y, w, title, value, color="273043"):
    box(c, x, y, w, 132, "464154", 13)
    box(c, x+8, y+8, w-16, 116, color, 9)
    label(c, title, x+w/2, y+42, 26, "f4d7a6")
    label(c, value, x+w/2, y+101, 48, "fff7e2")


def bathroom(c):
    K.room(c, "b9d6d0", "729c98", "b6a99c", seam=1000)
    for y in range(250, 1000, 92):
        line(c, ((0,y),(W,y)), "94bab4", 2)
        for x in range(0, W, 130):
            line(c, ((x,y),(x,y+92)), "9dc1bd", 2)
    K.window(c, 560, 287, 310, 298, "day")
    K.door(c, 1650, 1000, "b67855")
    K.rug(c, 1260, 1155, 660, "d8957c")
    K.cabinet(c, 715, 865, 340, 1050, "5f9388", 2)
    box(c, 692, 830, 383, 45, "fff4dd", 14)
    oval(c, 880, 844, 98, 14, "c6ded9")
    line(c, ((886,845),(886,801),(903,792),(917,814)), "606c74", 10)
    box(c, 753, 510, 253, 288, "fbefce", 50)
    box(c, 767, 525, 225, 258, "a6cece", 44)
    line(c, ((799,657),(905,545)), "d5eddf", 7)
    K.plant(c, 685, 1000, .8)
    line(c, ((1440,720),(1586,720)), "887364", 11)
    box(c, 1460, 715, 106, 126, "dd9678", 7)
    line(c, ((1468,816),(1556,816)), "f5bf96", 6)


def scale(c, x, y, value, wide=218):
    """The face of the scale slopes toward camera, below the standing surface."""
    poly(c, ((x-wide/2,y),(x+wide/2,y),(x+wide*.60,y+38),(x-wide*.60,y+38)), "d3ddd7")
    box(c, x-wide*.60,y+35,wide*1.2,40,"62747a",8)
    box(c, x-61,y+39,122,29,"26383d",11)
    label(c, value,x,y+63,26,"ffedb9")


def bathroom_scale(c, x, y, ending):
    poly(c, ((x-141,y),(x+141,y),(x+167,y+38),(x-167,y+38)), "dee8de")
    box(c,x-167,y+33,334,41,"637579",10)
    oval(c,x,y+52,65,19,"f9f0d8")
    for i in range(-3,4):
        line(c,((x+i*13,y+40+abs(i)),(x+i*13,y+45+abs(i))),"778a82",2)
    if ending:
        line(c,((x,y+63),(x+30,y+43)),"a45f56",3)
        label(c,"LB",x-22,y+65,15,"384b4a")
    else:
        line(c,((x-49,y+58),(x-39,y+43)),"a45f56",3)
        label(c,"10 LB",x+8,y+66,23,"384b4a")


def school_street(c):
    K.pavement(c,"day")
    K.facade(c,-105,770,"ELM BOOKS","cfc3cf","9f7882","day")
    K.facade(c,695,848,"PINEWOOD MARKET","edcfaa","9f7657","day")
    K.facade(c,1570,830,"SCHOOL LIBRARY","bbd1c2","6f9689","day")
    K.streetlamp(c,290,1110)
    K.streetlamp(c,2140,1110)
    for x in (441, 1545, 2260):
        K.plant(c,x,1075,.95)
    for x in (1780,1890,2000):
        box(c,x,1240,72,12,"f4dbab",4)



def school_departure(c):
    box(c,0,0,2400,1350,"b3d7e5",0)
    vanishing = (1730,810)
    poly(c,((0,810),(2400,810),(2400,1350),(0,1350)),"c4b7a6")
    poly(c,(vanishing,(2400,1350),(590,1350)),"62717a")
    for edge in ((590,1350),(2400,1350)):
        line(c,(vanishing,edge),"eee0c6",11)
    for a,b in ((.18,.22),(.32,.40),(.55,.69),(.87,1)):
        line(c,tuple((1730+(1450-1730)*v,810+540*v) for v in (a,b)),"efd49a",9)
    poly(c,((1330,318),(1650,529),(1698,829),(1330,1003)),"baa397")
    for i in range(4):
        x = 1362+i*66
        y = 526+i*25
        poly(c,((x,y),(x+34,y+12),(x+48,y+139),(x,y+149)),"877483")
        poly(c,((x+5,y+12),(x+29,y+21),(x+37,y+121),(x+5,y+130)),"a3bac2")
    poly(c,((1840,572),(2158,285),(2400,273),(2400,1013),(2158,1043),(1840,872)),
         "a6b9af")
    line(c,((1840,872),(2158,1043),(2400,1013)),"839b90",8)
    K.facade(c,-105,770,"ELM BOOKS","cfc3cf","9f7882","day",ground=1085)
    K.facade(c,663,685,"PINEWOOD MARKET","edcfaa","9f7657","day",ground=1001)
    K.facade(c,2148,505,"SCHOOL LIBRARY","bbd1c2","6f9689","day",ground=1028)
    for x,y in ((285,1110),(2086,1000),(626,1078)):
        K.streetlamp(c,x,y)
    for x,y in ((1960,955),(2230,1090),(96,1104)):
        K.plant(c,x,y,.62)


# A side plane with a finite vanishing point. A point (u,v) in bus
# coordinates maps to (a*u, v+b*u)/(1+q*u).
_BUS_SIDE_A, _BUS_SIDE_B, _BUS_SIDE_Q = .23,-.11,.00022
_BUS_SIDE_TOP = 920


@lru_cache(maxsize=1)
def _departure_side():
    surface = I.surf(3088,_BUS_SIDE_TOP)
    ctx = cairo.Context(surface)
    ctx.translate(0,_BUS_SIDE_TOP)
    _bus_shell(ctx)
    for i in range(10):
        _bus_glass(ctx,31+i*203,-720,187,322,split=True)
    line(ctx,((26,-740),(2370,-740)),"c88718",8)
    # Invert the side's homography for Pillow. The top offset is applied
    # at both ends so the image and the animated tires share ground y=0.
    a,b,q = _BUS_SIDE_A,_BUS_SIDE_B,_BUS_SIDE_Q
    top = _BUS_SIDE_TOP
    inverse = (1/a,0,0,(-b-top*q)/a,1,0,-q/a,0)
    projected = I.to_pil(surface).transform((448,top),Image.Transform.PERSPECTIVE,
                                           inverse,Image.Resampling.BICUBIC)
    return I.from_pil(projected)


def departing_bus(c, seconds):
    """Rear three-quarter body advancing along the road toward its vanishing point."""
    distance = seconds*4.2
    perspective = 4.6/(4.6+distance)
    x = 1730+(1160-1730)*perspective
    ground = 810+(1310-810)*perspective
    c.save()
    c.translate(x,ground)
    c.scale(1.03*perspective,1.03*perspective)
    poly(c,((-12,0),(461,0),(906,-172),(566,-186),(120,-28)),"536168")
    c.save()
    c.translate(473,0)
    a,b,q = _BUS_SIDE_A,_BUS_SIDE_B,_BUS_SIDE_Q
    for axle in (BUS_REAR_AXLE,2700):
        depth = 1+q*axle
        c.save()
        c.translate(a*axle/depth,(b*axle-125)/depth)
        c.transform(cairo.Matrix(a/depth**2,(b+125*q)/depth**2,0,1/depth))
        _bus_tire(c,0,0,dual=axle==BUS_REAR_AXLE,spin=distance/.48)
        c.restore()
    c.set_source_surface(_departure_side(),0,-_BUS_SIDE_TOP)
    c.paint()
    c.restore()
    c.scale(.735,1)
    _bus_tire(c,97,-125,dual=True,spin=distance/.48)
    _bus_tire(c,554,-125,dual=True,spin=distance/.48)
    _bus_face(c,False,False)
    c.restore()


def hallway(c):
    K.room(c, "e4cda9", "9f735c", "bc9f8a")
    for i,x in enumerate(range(66, 2230, 130)):
        box(c,x,470,126,525,("657e76","678786","7b8b83")[i%3],4)
        for y in (505,522,539,822,839,856):
            line(c,((x+22,y),(x+88,y)),"b6c7af",3)
        box(c,x+97,670,12,58,"ede0b6",3)
    K.poster(c,990,330,365,115,"FIELD DAY","bc683e")
    K.poster(c,1760,347,270,96,"SCIENCE FAIR","8c776f")
    K.seat(c,445,1054,1170,310,"ad7f61",back=False)
    K.plant(c,2110,1085,.82)


def gym(c, cracked=False):
    K.room(c,"edce9b","b98057","ce9d62",seam=855)
    for i in range(14):
        x = i*205-150
        line(c,((1200+(x-1200)*.57,855),(x,1350)),"ba884f",3)
    for y in (913,976,1063,1184,1320):
        line(c,((0,y),(W,y)),"b78555",3)
    for x in (235, 1710):
        K.window(c,x,245,415,345,"day")
    for y in (688,738,788):
        box(c,1690,y,620,34,"b8754c",5)
    K.poster(c, 1060, 374, 282, 110, "SCHOOL GYM", "997353")
    oval(c,1190,1160,560,69,"d8ab76")
    line(c,((0,1120),(W,1120)),"f6dcaf",4)
    if cracked:
        crack(c, ((465,1295),(695,1218),(775,1227),(924,1122),(1041,1129),
                  (1165,1076),(1290,1102),(1455,1000),(1610,980)), 11)


def crack(c, points, weight=8):
    line(c, points, "e7b38b", weight+8)
    line(c, points, "45353a", weight)
    x,y = points[len(points)//2]
    line(c, ((x,y),(x+39,y+52),(x+110,y+64)), "604544", max(3,weight*.5))


def nurse(c):
    K.room(c,"cce1d7","77a69d","b6abab")
    K.window(c,505,312,380,360,"day")
    K.door(c,1750,1000,"83a69c")
    K.cabinet(c,1450,828,270,1020,"7ca69d")
    K.poster(c, 1045,435,275,116,"NURSE","699888")
    box(c,552,913,470,103,"668f88",14)
    box(c,555,889,465,47,"edf6df",13)
    box(c,580,989,23,108,"777b75")
    box(c,967,989,23,108,"777b75")
    box(c,621,869,128,34,"fff9ec",12)
    box(c,1575,749,97,79,"f6ebd8",6)
    box(c,1614,760,19,57,"bf6d6a",3)
    box(c,1594,779,57,19,"bf6d6a",3)
    scale(c,1170,1090,"50 LB")


def principal(c):
    K.room(c,"d7cab3","ae8764")
    K.window(c,470,360,415,430,"day")
    K.poster(c,1060,405,385,118,"PRINCIPAL","877862")
    K.seat(c,1330,1000,1120,180,"76595d")
    K.table(c,1110,913,520)
    K.books(c,1250,909)
    K.cabinet(c,666,810,220,1012,"b0886d",3)
    K.frame(c,1480,406,141,132)
    K.clock(c,1475,300)
    K.plant(c,1700,1000)
    K.door(c,1840,1000)


def trees(c, y, step=186):
    for i,x in enumerate(range(-120,2500,step)):
        r=80+17*(i%4)
        box(c,x-11,y-116,22,120,"85694f",8)
        oval(c,x,y-147,r,r*.90,("8db27b","9cbb79","86a976")[i%3])
        oval(c,x-29,y-175,r*.47,r*.45,"aac38b")


def field(c):
    K.sky(c,0,0,W,H,"day")
    poly(c,((0,590),(300,430),(562,476),(815,415),(1350,550),(1940,401),(2400,539),(2400,880),(0,880)),"9db799")
    trees(c,725)
    K.gradient(c,0,714,W,H-714,"a6be71","698e58")
    for x in range(-100,2500,310):
        line(c,((1200+(x-1200)*.49,741),(x,1350)),"d3d5a1",4)
    for y in (785,851,1100,1280):
        line(c,((0,y),(W,y)),"cbd39a",3)
    K.poster(c,850,590,361,105,"FIELD DAY","ad6847")



STAIR_TREADS = tuple((799+112*i,1130-47*(min(i,3)+max(0,i-6))) for i in range(11))


def stairwell(c):
    K.room(c,"dcc4a8","b38971","b28771")
    K.window(c,835,370,485,428,"day")
    K.door(c,450,1000,"ac765a")
    for i,(center,y) in enumerate(STAIR_TREADS):
        if 3 < i <= 6:
            continue
        x = center-54
        width = 448 if i==3 else 112
        box(c,x,y,width+1,1176-y,"ad7862",1)
        box(c,x,y,width+1,15,"d5aa81",2)
        if i==3:
            line(c,((x+8,y+32),(x+width-8,y+32)),"b78566",4)
    for center,y in STAIR_TREADS:
        line(c,((center+16,y),(center+16,y-196)),"614c4d",9)
    line(c,tuple((STAIR_TREADS[i][0]+16,STAIR_TREADS[i][1]-196)
                 for i in (0,3,6,10)),"694d4e",17)
    K.frame(c,1478,280,232,170)
    K.plant(c,555,1130)



def stairwell_low(c):
    K.room(c,"d6b398","ab7c64","a27762")
    # The eye sits under the bottom tread. Parallel edges converge into the
    # stairwell, and the back edge of each slab projects below its front edge.
    poly(c,((0,0),(2400,0),(1570,500),(1020,553),(0,308)),"ecdbc2")
    poly(c,((0,308),(1020,553),(1007,1350),(0,1350)),"ae8472")
    poly(c,((2400,0),(1570,500),(1512,1350),(2400,1350)),"bc9077")
    line(c,((0,308),(1020,553),(1570,500),(2400,0)),"99715e",10)
    K.halo(c,790,355,390,202,"fff0c0",.68)
    oval(c,790,355,245,48,"c7a984")
    oval(c,790,363,225,37,"fff1c8")
    oval(c,790,365,203,29,"fff8e4")
    K.window(c,1305,644,255,208,"day")
    # Exposed stringers and slab soffits, with narrow nosings at Ben's feet.
    poly(c,((453,1157),(875,1017),(923,1025),(475,1200)),"694c49")
    poly(c,((816,1265),(1356,1015),(1397,1026),(841,1320)),"74504b")
    for i,(x,y) in reversed(list(enumerate(STAIR_TREADS[:4]))):
        left = x-342-i*11
        right = x+174-i*13
        depth = 113-i*13
        retreat = 148-i*15
        poly(c,((left,y),(right,y),(right,y+23),(left,y+27)),"bd916f")
        poly(c,((left,y+27),(right,y+23),(right+retreat,y+depth+14),
                (left+retreat+52,y+depth+29)),"78564d")
        for f in (.32,.69):
            line(c,((left+(right-left)*f,y+25),
                    (left+retreat+52+(right-left-52)*f,y+depth+22)),"8e6756",3)
        line(c,((left,y),(right,y)),"ebc39c",8)
    for x,y,h in ((184,1330,368),(484,1181,300),(687,1103,257),(893,1024,211)):
        line(c,((x,y),(x,y-h)),"664843",17)
    line(c,((0,1006),(184,962),(484,881),(687,846),(893,813)),"6f4c46",24)
    for x,y,h in ((1534,1350,403),(1327,1203,351),(1181,1091,292)):
        line(c,((x,y),(x,y-h)),"775047",19)
    line(c,((1699,1030),(1534,947),(1327,852),(1181,799)),"775047",25)


def piano(c, x, y, *, side=False, low=False, detail=False):
    """The front keyboard faces Ben on the right. All three casters reach the support."""
    c.save()
    c.translate(x,y)
    depth = .84 if side else 1
    c.scale(1,depth*.83)
    if detail:
        for top_x, top_y, foot_x, foot_y in ((-31,-147,-32,-28),(-187,-105,-177,-4),(81,-102,84,-4)):
            c.move_to(top_x-22,top_y)
            c.line_to(top_x+20,top_y)
            c.curve_to(top_x+21,top_y+27,foot_x+16,foot_y-45,foot_x+11,foot_y-18)
            c.curve_to(foot_x+20,foot_y-12,foot_x+15,foot_y-3,foot_x+8,foot_y-3)
            c.line_to(foot_x-12,foot_y-3)
            c.curve_to(foot_x-21,foot_y-8,foot_x-12,foot_y-18,foot_x-10,foot_y-23)
            c.curve_to(foot_x-11,foot_y-52,top_x-27,top_y+20,top_x-22,top_y)
            c.close_path()
            K.finish(c,"332938",3)
            line(c,((top_x-9,top_y+13),(foot_x-4,foot_y-24)),"826877",6)
            oval(c,foot_x,foot_y,13,7,"b68d6a")
    else:
        for top_x, top_y, foot_x in ((-187,-105,-89), (60,-99,88), (15,-126,31)):
            poly(c,((top_x-21,top_y),(top_x+20,top_y),(foot_x+12,-6),
                    (foot_x-12,-6)),"302733")
            line(c,((top_x-9,top_y+10),(foot_x-5,-11)),"6c5364",6)
            oval(c,foot_x,-5,13,6,"aa8062")
    c.move_to(111,-108)
    c.line_to(-218,-108)
    c.curve_to(-362,-112,-355,-202,-247,-234)
    c.curve_to(-130,-248,-45,-197,39,-195)
    c.line_to(111,-176)
    c.close_path()
    K.finish(c,"211d28",6)
    c.move_to(111,-148)
    c.line_to(-209,-146)
    c.curve_to(-340,-149,-345,-198,-247,-234)
    c.curve_to(-130,-248,-45,-197,39,-195)
    c.line_to(111,-176)
    c.close_path()
    K.finish(c,"48394e",4)
    if low:
        poly(c,((-298,-135),(-226,-109),(111,-108),(83,-85),(-214,-89)),
             "312736")
    if detail:
        c.move_to(-309,-179)
        c.curve_to(-307,-140,-260,-122,-206,-121)
        c.line_to(92,-121)
        c.set_source_rgb(*I.C("877080"))
        c.set_line_width(5)
        c.stroke()
    else:
        line(c,((-298,-149),(-224,-139),(72,-139)),"796174",6)
    c.move_to(89,-199)
    c.line_to(-247,-234)
    c.curve_to(-340,-250,-307,-330,-255,-338)
    c.curve_to(-156,-351,-16,-267,92,-211)
    c.close_path()
    K.finish(c,"332838",6)
    line(c,((-244,-229),(-96,-192),(80,-196)),"bc8b50",5)
    line(c,((-56,-191),(-106,-269)),"1f1b26",13)
    line(c,((-56,-191),(-106,-269)),"c29160",7)
    oval(c,-55,-192,9,5,"d6a579")
    poly(c,((34,-167),(111,-179),(112,-143),(35,-129)),"f0e3cc")
    if detail:
        poly(c,((35,-129),(112,-143),(112,-130),(35,-117)),"73616d")
        line(c,((35,-128),(112,-142)),"f2d9bc",3)
    for i in range(1,12):
        frac = i/12
        xx = 34+77*frac
        yy = -167-12*frac
        line(c,((xx,yy),(xx,yy+35)),"554857",2)
        if i%5 not in (0,3):
            line(c,((xx+2,yy),(xx+2,yy+17)),"292330",4)
    c.restore()


BUS_REAR_AXLE = 610
BUS_TIRE_RADIUS = 125
BUS_BUMPER_SEAT = (-72, -157)
BUS_INK = "23252a"


def _bus_shell(c):
    c.move_to(0,-126)
    c.line_to(0,-782)
    c.curve_to(0,-818,24,-836,62,-836)
    c.line_to(2398,-836)
    c.curve_to(2451,-836,2472,-808,2484,-769)
    c.line_to(2578,-500)
    c.line_to(3010,-460)
    c.curve_to(3056,-456,3077,-430,3080,-389)
    c.line_to(3080,-126)
    for axle in (2700,BUS_REAR_AXLE):
        c.line_to(axle+158,-126)
        c.arc_negative(axle,-126,158,0,-math.pi)
    c.line_to(0,-126)
    c.close_path()
    paint = cairo.LinearGradient(0,-836,0,-126)
    for offset, color in ((0,"ffda66"),(.43,"f7b500"),(1,"d8890e")):
        paint.add_color_stop_rgb(offset,*I.C(color))
    c.set_source(paint)
    c.fill_preserve()
    c.set_source_rgb(*I.C("795019"))
    c.set_line_width(5)
    c.stroke()


def _bus_tire(c, x, y, dual=False, spin=0):
    if dual:
        box(c,x-140,y-122,264,244,"17181d",97)
        oval(c,x-16,y,124,125,"202126")
    oval(c,x,y,125,125,"292a2f")
    oval(c,x,y,98,98,"37383e")
    oval(c,x,y,64,64,"a8b2b9")
    oval(c,x,y,44,44,"737f88")
    for n in range(8):
        angle=spin+n*math.tau/8
        oval(c,x+53*math.cos(angle),y+53*math.sin(angle),5,5,"e4e9ea")
    oval(c,x,y,21,21,"c6cfd1")
    if spin:
        angle = spin+.47
        line(c,((x+83*math.cos(angle),y+83*math.sin(angle)),
                (x+94*math.cos(angle),y+94*math.sin(angle))),"6c747d",8)


def _bus_glass(c, x, y, w, h, *, rider=None, split=False, sticker=False, driving=False):
    box(c,x,y,w,h,BUS_INK,12)
    box(c,x+8,y+8,w-16,h-16,"b3d8e6",7)
    c.save()
    c.rectangle(x+9,y+9,w-18,h-18)
    c.clip()
    if rider:
        center=x+w*.53
        seat=y+h+94
        floor=seat+int(HEIGHT[rider]*.32)
        box(c,center-78,y+h-42,143,155,"547076",16)
        pose=K.seated_pose((center,seat),floor,HEIGHT[rider],relaxed(.32,"neutral" if driving else "scared"))
        draw(c,rider,center,floor,pose)
        if sticker:
            star(c,x+w*.78,y+h-35,15)
        if driving:
            oval(c,x+w*.77,y+h-20,33,11,"313941")
    poly(c,((x+20,y+15),(x+68,y+15),(x+27,y+73),(x+14,y+73)),"d9eef1")
    c.restore()
    if split:
        line(c,((x+7,y+h*.48),(x+w-7,y+h*.48)),BUS_INK,7)


def _bus_face(c, front, driver):
    """Projected end panel, with width supplied by the caller's affine transform."""
    box(c,0,-832,650,706,"e8a513" if front else "f4b529",52)
    box(c,126,-807,398,72,BUS_INK,12)
    label(c,"SCHOOL BUS",325,-756,48,"ffde6c")
    for x in (47,104,546,603):
        oval(c,x,-774,22,22,"ab2928" if x in (47,603) else "ff9d27")
        oval(c,x-4,-780,8,6,"ffd08a")
    if front:
        for x in (26,330):
            _bus_glass(c,x,-719,294,199,rider="DRIVER" if driver and x==330 else None,driving=True)
        box(c,0,-460,650,334,"edaa1b",24)
        box(c,128,-397,394,194,BUS_INK,19)
        for y in range(-376,-218,25):
            line(c,((148,y),(502,y)),"555961",6)
        for x in (65,585):
            oval(c,x,-290,40,40,BUS_INK)
            oval(c,x,-290,30,30,"fff2cc")
            oval(c,x-8,-299,12,9,"fffbed")
    else:
        box(c,191,-719,268,552,"d99511",9)
        _bus_glass(c,207,-699,236,202)
        label(c,"EMERGENCY DOOR",325,-461,24,"432e1a")
        box(c,398,-379,39,12,BUS_INK,4)
        for x in (71,579):
            for y,color in ((-381,"aa2828"),(-312,"d74432"),(-245,"e8e9df")):
                oval(c,x,y,25,25,BUS_INK)
                oval(c,x,y,19,19,color)
        label(c,"27",102,-181,36,"432e1a")
    box(c,-8,-157,666,51,BUS_INK,8)
    line(c,((4,-147),(646,-147)),"52565c",4)


def bus(c, x, ground, *, tilt=0, passengers=0, driver=False,
        star_at_glass=False, view="side", scale=1, entry=None, compression=0):
    """A conventional bus. Local origin is under the rear wall in broadside."""
    c.save()
    c.translate(x,ground)
    c.rotate(tilt)
    c.scale(scale,scale)
    if view == "rear":
        c.save()
        c.transform(cairo.Matrix(.97,0,.04,1,0,0))
        _bus_tire(c,105,-125,dual=True)
        _bus_tire(c,550,-125,dual=True)
        _bus_face(c,False,False)
        c.restore()
        c.restore()
        return
    front = view == "front"
    if not tilt:
        for axle in (BUS_REAR_AXLE,2700):
            px,py=(axle*.81,axle*.084) if front else (axle,0)
            oval(c,px,py+2,145,16,"65717c")
    if front:
        c.transform(cairo.Matrix(.81,.084,0,1,0,0))
        # The far front wheel shares the same ground plane as the near wheel.
        c.save()
        c.translate(242,-113)
        _bus_tire(c,2700,-125)
        c.restore()
        poly(c,((62,-836),(335,-953),(2671,-953),(2398,-836)),"ffda70")
        poly(c,((2398,-836),(2671,-953),(2715,-944),(2442,-827)),"f7c343")
        poly(c,((2552,-500),(3080,-460),(3353,-577),(2825,-617)),"ffc942")
    for axle in (BUS_REAR_AXLE,2700):
        oval(c,axle,-126,151,145,"292830")
        squash = compression*(.035 if axle == BUS_REAR_AXLE else .16)
        c.save()
        c.translate(axle,-compression*(13 if axle==BUS_REAR_AXLE else 114))
        c.scale(1+squash*.46,1-squash)
        _bus_tire(c,0,-125,dual=axle==BUS_REAR_AXLE)
        c.restore()
    _bus_shell(c)
    line(c,((26,-740),(2370,-740)),"c88718",5)
    for i in range(10):
        wx=31+i*203
        rider=("LILY" if i==0 else "EXTRA") if i<passengers else None
        _bus_glass(c,wx,-720,187,322,rider=rider,split=True,sticker=i==0 and star_at_glass)
    # Entry is immediately aft of the front axle.
    if front and entry:
        box(c,2072,-724,222,580,BUS_INK,10)
        c.save()
        c.rectangle(2092,-711,182,552)
        c.clip()
        box(c,2090,-714,190,560,"6f615c",1)
        for y in (-210,-160):
            box(c,2090,y,190,15,"bda283",2)
        c.restore()
        line(c,((2090,-710),(2090,-157),(2277,-157),(2277,-710),(2090,-710)),BUS_INK,13)
        box(c,2275,-711,15,550,"dba02c",4)
        entry(c)
    elif front:
        box(c,2072,-724,222,580,BUS_INK,10)
        for wx in (2083,2187):
            box(c,wx,-711,96,550,"dba02c",5)
            _bus_glass(c,wx+6,-704,84,290)
            _bus_glass(c,wx+6,-394,84,181)
    poly(c,((2311,-722),(2469,-722),(2543,-502),(2509,-403),(2311,-403)),BUS_INK)
    c.save()
    c.move_to(2320,-713)
    c.line_to(2463,-713)
    c.line_to(2533,-503)
    c.line_to(2503,-412)
    c.line_to(2320,-412)
    c.close_path()
    c.clip()
    _bus_glass(c,2312,-722,250,319,rider="DRIVER" if driver and not front else None,driving=True)
    c.restore()
    for y in (-386,-298,-169):
        rail_sections = ((12,2057),(2305,2489)) if front else ((12,2489),)
        for start,end in rail_sections:
            if y < -250 or start > BUS_REAR_AXLE:
                line(c,((start,y),(end,y)),BUS_INK,10)
            else:
                for a,b in ((start,450),(770,end)):
                    line(c,((a,y),(b,y)),BUS_INK,10)
    label(c,"PINEWOOD SCHOOL DISTRICT",1400,-325,34,"3d2b17")
    label(c,"27",2371,-324,34,"3d2b17")
    # The folded arm is flush against the driver-side panel.
    if not front:
        sx,sy=940,-350
        box(c,sx-54,sy-21,39,36,BUS_INK,4)
        poly(c,[(sx+36*math.cos((i+.5)*math.pi/4),sy+36*math.sin((i+.5)*math.pi/4))
                for i in range(8)],"b93632")
        label(c,"STOP",sx,sy+8,21,"fff6e3")
    box(c,2549,-420,307,13,"d28b17",5)
    for hx in range(2851,2980,22):
        line(c,((hx,-354),(hx,-328)),"a76b1e",5)
    box(c,3014,-335,56,46,"fff0bb",10)
    box(c,3048,-278,25,23,"e19225",5)
    box(c,-115,-157,174,48,BUS_INK,8)
    line(c,((-104,-147),(15,-147)),"52565c",4)
    box(c,2984,-155,131,46,BUS_INK,8)
    box(c,0,-263,27,69,"ab2828",5)
    if front:
        c.save()
        # The hood face starts forward of the cab face. Shear the intervening
        # height so their projected widths share one vanishing direction.
        c.save()
        c.transform(cairo.Matrix(.42,-.18,.30,1,2702,0))
        c.rectangle(0,-900,680,399)
        c.clip()
        _bus_face(c,True,driver)
        c.restore()
        c.transform(cairo.Matrix(.42,-.18,0,1,3080,0))
        c.rectangle(-12,-460,689,375)
        c.clip()
        _bus_face(c,True,False)
        c.restore()
    line(c,((2514,-479),(2605,-552),(2647,-553)),BUS_INK,11)
    box(c,2631,-591,44,86,"31343a",12)
    box(c,2640,-582,22,65,"80949d",7)
    if front:
        line(c,((2760,-731),(2842,-771),(2865,-765)),BUS_INK,10)
        box(c,2850,-799,37,74,"363940",10)
    c.restore()


def bus_interior(c):
    K.room(c,"edca83","98724c","9b8f86",seam=899)
    for x in range(320,1550,335):
        K.window(c,x,386,298,265,"day","b88744")
        K.seat(c,x+125,963,1120,206,"757b63")
        line(c,((x+295,654),(x+295,1010)),"ae834a",11)
    line(c,((170,255),(2240,255)),"77584c",15)
    box(c,2010,400,280,597,"aa8051",17)
    box(c,2035,430,230,290,"a6c8bd",14)
    label(c,"EXIT",2150,378,46,"8d3f38")



def dashboard(c):
    # The mounting pedestal joins the control panel to the bus floor.
    poly(c,((1647,1058),(1839,1058),(1835,1127),(1657,1127)),"53494c")
    line(c,((1663,1086),(1669,1119),(1818,1119)),"69605f",8)
    poly(c,((1472,996),(1570,948),(1825,939),(1974,979),
            (1905,1086),(1490,1089)), "51474a")
    poly(c,((1472,996),(1570,948),(1825,939),(1974,979),
            (1904,1016),(1510,1031)), "857872")
    poly(c,((1552,986),(1596,955),(1742,949),(1784,977),
            (1726,1001),(1562,1008)), "373740")
    for x,y,r in ((1606,978,17),(1651,975,22),(1701,972,16)):
        oval(c,x,y,r,r*.47,"a7aaa3")
        oval(c,x,y,r-2,r*.39,"303742")
        line(c,((x,y),(x+r*.6,y-r*.23)),"f8bc75",2)
    for x in range(1818,1910,14):
        line(c,((x,978),(x-16,994)),"51494b",4)
    line(c,((1510,1031),(1904,1016)), "aca299", 4)

def studio(c, *, sign_y=350):
    K.room(c,"85768d","4c445d","777188",seam=752)
    for y in (270,337,404,471):
        box(c,47,y,2306,66,"635875",3)
        for x in range(57,2350,67):
            oval(c,x+(y%2)*24,y+33,12,11,("ccab9d","b78691","a4a4aa")[(x+y)%3])
    for x in (545,1240,1890):
        poly(c,((x-39,237),(x+44,237),(x+210,1041),(x-242,1041)),"d1b7c8")
    box(c,0,752,W,598,"777188",0)
    poly(c,((87,1053),(2290,1053),(2400,1268),(0,1268)),"a59eab")
    line(c,((0,1268),(2400,1268)),"ddd1c2",7)
    for x in range(100,2400,265):
        line(c,((x,1056),(1200+(x-1200)*1.25,1268)),"b6aab6",3)
    box(c,731,sign_y,939,170,"51435d",16)
    label(c,"PINEWOOD",1200,sign_y+115,104,"fff3df")
    screen(c, 1475, 554, 325, "LIVE  /  SCALE", "1,500 LB")


def elevator(c, front=False):
    x,y,w,h=862,420,756,678
    if front:
        c.set_source_rgba(*I.C("c2e7de"),.22)
        c.rectangle(x,y,w,h)
        c.fill()
        for dx in (0,13,w*.51,w-14,w):
            line(c,((x+dx,y),(x+dx,y+h)),"647a7e",9)
        line(c,((x,y+h),(x+w,y+h)),"63737a",13)
        line(c,((x+31,y+265),(x+201,y+95)),"daeee0",5)
        line(c,((x+w-211,y+270),(x+w-63,y+121)),"daeee0",5)
        return
    K.room(c,"dfc6ad","a38a83","bca5a1",seam=977)
    for xx in (106,1879):
        box(c,xx,384,407,496,"748986",18)
        K.poster(c,xx+26,398,355,90,"TOP FLOOR","ba8064")
        for i in range(3):
            line(c,((xx+18,564+i*90),(xx+387,564+i*90)),"bcd1bc",6)
    box(c,x-38,y-35,w+76,h+66,"747d80",18)
    box(c,x,y,w,h,"a4c2bb",6)
    box(c,x+23,y+114,w-46,h-128,"acc9bd",2)
    screen(c, 953, 299, 405, "ELEVATOR CAPACITY", "MAX 2,500 LB")
    line(c,((1270,173),(1270,256),(1256,270)),"514957",8)
    line(c,((1277,277),(1270,289),(1270,298)),"514957",8)
    K.plant(c,550,1082)
    K.plant(c,1900,1082)


def bridge(c, fractured=False):
    K.sky(c,0,0,W,H,"day")
    poly(c,((0,765),(190,554),(425,591),(645,511),(985,598),(1285,550),(1560,604),(1950,505),(2400,656),(2400,1000),(0,1000)),"b2c393")
    trees(c,749,225)
    K.gradient(c,0,820,W,530,"79b7bb","5195a8")
    rng=random.Random(21)
    for _ in range(90):
        x,y=rng.randrange(W),rng.randrange(855,1350)
        line(c,((x,y),(x+rng.randrange(22,135),y)),"96c9c5",3)
    poly(c,((0,928),(366,840),(602,925),(564,1003),(0,1128)),"839a6e")
    for x in (396,1120):
        poly(c,((x,1030),(x+165,1030),(x+187,1320),(x-21,1320)),"796f69")
        for y in (1100,1177,1248):
            line(c,((x-4,y),(x+171,y)),"a49181",5)
    edge = 1450 if fractured else 1515
    poly(c,((0,872),(edge,872),(edge,974),(edge-9,1040),(0,1040)),"a49a88")
    line(c,((0,983),(edge-2,983)),"746a65",13)
    line(c,((0,929),(edge-10,929)),"d4ba83",8)
    for x in range(40,edge-(352 if fractured else 150),160):
        box(c,x,755,29,125,"827966",5)
    rail_end = edge-(316 if fractured else 143)
    for y in (770,816):
        line(c,((0,y),(rail_end,y),(rail_end+42,y+37)),"8d806a",11)
        if fractured:
            poly(c,((rail_end+38,y+30),(rail_end+62,y+47),
                    (rail_end+44,y+44),(rail_end+46,y+52)),"8d806a")
    if fractured:
        crack(c,((edge-229,1008),(edge-193,968),(edge-118,973),(edge-81,909),(edge-3,920)),8)
        for i in range(6):
            x,y=edge+19+i*18,1007+i*25
            poly(c,((x,y),(x+24,y+4),(x+9,y+16)),"8d7b71")


def news(c, x, y):
    box(c,x,y,392,220,"514657",12)
    box(c,x+12,y+12,368,181,"9cb6aa",8)
    c.save()
    c.rectangle(x+12,y+12,368,181)
    c.clip()
    draw(c,"BEN",x+169,y+308,relaxed(.37,"sad"),load=.53,scale=.70)
    c.restore()
    box(c,x+23,y+23,69,29,"b3484c",4)
    label(c,"LIVE",x+57,y+45,21,"fff2d8")
    box(c,x+14,y+144,365,46,"ece0ca",2)
    label(c,"BEN CLAIMS 1,200 LB",x+194,y+177,25,"463642")
