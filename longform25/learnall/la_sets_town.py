"""POWERS town exteriors, workshop and reusable story props. Coordinates in world pixels."""
import la_sets as S
import math
import random
import cairo
from la_sets import (W,H,INK,CREAM,hexmix,box,oval,poly,rect,line,grad,halo,shadow,label,sky,
    city_skyline,tree_round,plant,wall_clock,floor_lines,stage,mk,rc,hs_at,dk,lt,asset,fin)
from gatekit import Gate
from longform25.assetlib.vehicles import school_bus, van
from longform25.assetlib.street import bus_stop, bench, traffic_light, lamp_post, fire_hydrant
from longform25.assetlib.animals import pigeon

NAMES = ["garage","garage+kite_burnt","garage+kite_new","school_roof:sunrise",
         "school_roof:storm","school_roof:night","school_roof_edge:sunrise","school_roof_edge:night","school_front","park","park:dusk",
         "train_track","main_street","main_street:dusk+blackout","main_street:dusk+crash",
         "main_street+rebuilt"]
STEEL="465576"
GOLD="ffbe45"
RED="ed4252"
WHITE="fffaf1"


def eye(c,x,y,r):
    oval(c,x,y,r,r,WHITE,.8)
    oval(c,x+r*.22,y,r*.68,r*.72,INK,.4)
    oval(c,x+r*.4,y-r*.32,r*.23,r*.23,WHITE,0,out=False)


def wildlife(c,x,y,phase=0):
    c.save()
    c.translate(x,y)
    c.rectangle(0,0,640,360)
    c.clip()
    grad(c,0,0,640,360,"f7a869","fff6be")
    oval(c,508,118,69,69,"fff5bb",0,out=False)
    poly(c,[(0,180),(190,107),(324,166),(570,124),(640,160),(640,300),(0,300)],"d69a5a")
    grad(c,0,194,640,168,"f4c95a","e18a41")
    for j in range(5):
        a=(j*211-110*phase)%900-100
        line(c,[(a,205),(a-8,115),(a+32,85)],"836043",8)
        oval(c,a+4,87,83,19,"8b8e43")
    shadow(c,336,298,218)
    c.translate(320,205+7*math.sin(phase*math.tau))
    fur="ed9e2e"
    c.move_to(-84,-9)
    c.curve_to(-176,-67,-192,55,-274,-9)
    c.set_source_rgb(.91,.56,.15)
    c.set_line_width(14)
    c.stroke()
    line(c,[(-258,2),(-274,-9)],INK,14)
    for j in range(4):
        d=(-1)**j
        u=math.cos(math.tau*phase+j//2*.72)
        a=d*77
        b=a+d*(10+49*u)
        v=b+d*57*u
        z=86-42*abs(u)
        col=fur if j>=2 else "b67029"
        line(c,[(a,0),(b,30),(v,z),(v+17,z)],col,15)
        for k in range(3):
            oval(c,a+(b-a)*k/3,10*k,3,3,INK,1)
    oval(c,0,0,109,31,fur)
    line(c,[(76,0),(132,-25)],fur,44)
    oval(c,117,-48,10,11,INK)
    oval(c,140,-28,31,27,fur)
    oval(c,160,-15,19,10,CREAM)
    oval(c,176,-20,6,4,INK)
    eye(c,149,-33,6)
    line(c,[(150,-27),(156,-14)],INK,3)
    for j in range(36):
        oval(c,(j*53)%181-90,(j*19)%31-16,3.3,3,INK,.5)
    c.restore()


def goldfish(c,x,g):
    c.save()
    c.translate(x,g)
    oval(c,0,-44,54,46,"bfeaf3")
    oval(c,0,-42,49,38,"7ad4ed",1)
    oval(c,0,-81,36,5,"e3fffe",1)
    oval(c,0,-4,31,5,"ace1eb",1)
    for j in range(9):
        oval(c,j*7-28,-14-abs(j-4)*1.5,5,3,("eee3cf","b99178")[j%2],.6)
    poly(c,[(-9,-43),(-33,-58),(-29,-43),(-34,-29)],"eb6531",1)
    poly(c,[(-7,-49),(-10,-63),(10,-51)],"eb6531",1)
    oval(c,4,-43,20,13,"ff9726",1)
    oval(c,0,-38,7,4,"ffd76a",1)
    eye(c,15,-46,5)
    for j in range(3):
        oval(c,28+j%2*5,-50-j*8,2+j*.5,2+j*.5,"e4ffff",.5)
    line(c,[(-39,-68),(-45,-55),(-46,-45)],WHITE,5,.8)
    c.restore()


def terrarium(c,x,y,s,chameleon=False,k=1):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    box(c,0,0,280,170,STEEL,6)
    grad(c,6,8,268,151,"85cfc9","e8ffda")
    for j in range(17):
        oval(c,18+15*j,146,11,7+j%4,"caaa77",1)
    for d in (1,-1):
        for j in range(4):
            line(c,[(140+d*92,144),(140+d*(63+j*13),99-j*14)],"418767",4)
            oval(c,140+d*(63+j*13),99-j*14,11,22,"4d9e63",1)
    line(c,[(42,141),(94,100),(211,89)],"926347",9)
    if chameleon:
        oval(c,148,92,63,13,"68a949",1)
        line(c,[(95,96),(202,89)],"c8df63",2)
        c.push_group()
        c.move_to(132,72)
        c.curve_to(77,103,82,41,106,55)
        c.curve_to(120,64,101,72,101,63)
        c.set_source_rgb(.22,.57,.24)
        c.set_line_width(6)
        c.stroke()
        oval(c,147,61,33,20,"8bd645",1)
        for dx in (129,157):
            line(c,[(dx,61),(dx+7,78),(dx+15,78)],"439445",5)
            line(c,[(dx+4,50),(dx+9,58)],"d8ef69",4)
        poly(c,[(161,63),(164,30),(198,60),(193,68),(171,69)],"9dde46",1)
        eye(c,179,51,9)
        line(c,[(179,62),(186,64),(195,62)],INK,1)
        c.pop_group_to_source()
        c.paint_with_alpha(k)
    else:
        c.save()
        c.translate(140,108-38*k)
        for d in (-1,1):
            for j in (-1,1):
                line(c,[(d*4,j*8),(d*16,j*6),(d*21,j*15)],"53a343",4)
                for a in (-1,0,1):
                    dx,dy=d*(21+a*4),j*(19-abs(a))
                    line(c,[(d*21,j*15),(dx,dy)],"65b440",1.4)
                    oval(c,dx,dy,1.4,1.4,"a7e458",.5)
        line(c,[(0,10),(1,24),(8,32),(18,34)],"74b94c",4)
        oval(c,0,0,8,17,"91d947",1)
        oval(c,0,-17,12,9,"9ce348",1)
        for a in (-7,7):
            eye(c,a,-20,4)
        line(c,[(-4,-14),(0,-12),(4,-14)],INK,1)
        for j in range(4):
            oval(c,0,j*5-6,2,2,"52973e",.4)
        c.restore()
    for a in (25,47,244):
        line(c,[(a,17),(a-14,83)],WHITE,6,.45)
    box(c,-2,0,284,9,"34435a",2,1)
    c.restore()


def exterior(L,base=760,lit=True):
    c=L.ctx["sky"]
    t=L.tod
    if t in ("sunrise","storm"):
        storm=t=="storm"
        grad(c,0,0,W,H,*([ "233055","8796b2"] if storm else ["7f8edb","ffd89d"]))
        if not storm:
            halo(c,1610,545,680,600,"ffbe89",.9)
            oval(c,1610,545,116,116,"fff3c5",0,out=False)
        soft_clouds(c,storm)
    else:
        sky(c,0,0,W,H,t)
    f=L.ctx["far"]
    if base is not None:
        city_skyline(f,-50,2450,base,random.Random(20),t,110,320,
                     ("57618a","404970","697399") if t in ("storm","night") else
                     ("afbbd6","9faecb","c4c7dd"),.44 if lit and t!="day" else 0)
    return L.ctx["mid"]


def soft_clouds(c,storm=False,y0=0,y1=360,n=11,seed=4):
    """laC C0: clouds as soft radial puffs (the old flat alpha ellipses left seam lines through the sky)."""
    rng=random.Random(seed)
    for j in range(n):
        cx,cy=rng.uniform(-100,2500),rng.uniform(y0,y1)
        s=rng.uniform(.8,1.5)*(1.4 if storm else 1)
        col="2a3558" if storm else "ffe6d4"
        for dx,dy,r in ((-150,10,110),(-40,-20,150),(90,-5,130),(190,15,90),(30,30,170)):
            halo(c,cx+dx*s,cy+dy*s,r*s*1.3,r*s*(.55 if not storm else .75),col,.55 if storm else .32)


def town_below(c,y0,y1,tod,seed=31,x0=-40,x1=2440):
    """laC C0: the town seen FROM ABOVE (we are on a school roof): rows of roofs, trees and streets from the hazy
    horizon y0 down to y1; nearer rows bigger. Rooftops show their top planes (looking down)."""
    rng=random.Random(seed)
    dark=tod in ("storm","night")
    haze=("6a7499" if dark else "f3cfb6")
    grad(c,x0,y0-6,x1-x0,y1-y0+6,haze,"4b5a70" if dark else "c9c79a")   # the ground between the houses
    rows=max(9,int((y1-y0)/34))
    for r in range(rows):
        k=r/(rows-1)
        y=y0+(y1-y0)*(k**1.35)
        s=.22+.85*k*max(1,(y1-y0)/300)**.5
        a=.45+.55*k
        street_col="5c6582" if dark else "d6c3b8"
        rect(c,x0,y+10*s,x1-x0,9*s,street_col,a*.7)
        x=x0+rng.uniform(-60,0)
        while x<x1:
            w=rng.uniform(70,150)*s
            if rng.random()<.22:                                   # a tree puff between the houses
                col=("3d5a52","4a6a5e")[rng.random()<.5] if dark else ("8dbd7a","79ad6c")[rng.random()<.5]
                oval(c,x+w*.4,y-6*s,w*.42,w*.32,col,0,a,out=False)
                x+=w*.8; continue
            wall=rng.choice(("e9d3bf","d9c1ae","f0e1cf","c9b9b0")) if not dark else rng.choice(("4a5475","525c7d","434c6a"))
            roof=rng.choice(("c8735f","b5654f","8f6f6a","a77f6d","7b8aa0")) if not dark else rng.choice(("394260","3f3b58","323a55"))
            hh=rng.uniform(16,30)*s
            rect(c,x,y-hh,w,hh,hexmix(wall,haze,1-a),1)             # front wall
            poly(c,[(x-4*s,y-hh),(x+w+4*s,y-hh),(x+w-6*s,y-hh-22*s),(x+6*s,y-hh-22*s)],hexmix(roof,haze,1-a),1.2,1)
            for wx in range(int(x+8*s),int(x+w-10*s),max(int(22*s),6)):
                on=dark and rng.random()<.35
                rect(c,wx,y-hh*.7,max(6*s,2),max(8*s,2),"ffd98a" if on else hexmix("7f95b2",haze,1-a),1)
            x+=w+rng.uniform(4,22)*s
    halo(c,1200,y0,1500,90,haze,.55)


def ground(c,y,col="e7d6bc",bot="b5a9a6"):
    grad(c,0,y,W,H-y,col,bot)
    floor_lines(c,y,H,dk(col,.14),300,rows=(y+65,y+155,y+283,y+450))


def register(name,floor,h,stands,top,blocks=(),seats=None,seat_y=None,areas=None,native=False,**points):
    m=mk(floor,stands,yref=floor,href=h,seats=seats or {},
         seat_floors={k:seat_y or floor for k in seats or {}},**points)
    return stage(name,m,dict(floor=areas or [rc(0,W,top,H)],block=list(blocks)),native)


def gate(c,G,angle=0):
    G.floor_strip(c,"c8bfae")
    G.posts(c,"566581",lintel=G.hinge!="both")
    G.leaf(c,angle,"427e89",brace=False)


def kite(c,x,y,state="",s=1):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    top,left,right,bottom=(0,-144),(-168,0),(168,0),(0,212)
    line(c,[top,right,bottom,left,top],"f6d888",3)
    if state=="kite_new":
        poly(c,[top,right,bottom],"d2243f")
    burnt=state=="kite_burnt"
    # laC c06 QA: the burn eats the whole lower-left of the paper wing (it read as intact at insert scale)
    edge=[(-10,180),(-34,158),(-28,128),(-60,112),(-70,84),(-102,72),(-110,48),(-138,38),(-150,16),left]
    poly(c,[top,bottom]+(edge if burnt else [left]),"f33b46")
    if burnt:
        line(c,[bottom]+edge,"6b3a1e",22,.55)
        line(c,[bottom]+edge,"2a1a1e",9)
    line(c,[left,right],"edbf79",5)
    line(c,[top,bottom],"dfa662",5)
    # laC C0: hand-lettered black MARKER on the red paper, ~2.5x the old size, three lines inside the paper half
    strokes=dict(W="0018355860",E="60000868 0434",F="600008 0444",
                 I="0060 3038 0868",N="08006860",S="600004646808",H="0008 6068 0464",
                 T="0060 3038",O="10205061675818070110",G="6010010718686444",
                 R="08005061635404 3468")
    if burnt:
        c.save(); c.new_path(); c.move_to(*top)
        for q in [bottom]+edge:
            c.line_to(*q)
        c.close_path(); c.clip()
    for txt,cy,x0 in (("WE",-76,-50),("FINISH",-46,-102),("IT",8,-48),("TOGETHER",36,-116)):
        for j,ch in enumerate(txt):
            if ch==" ":
                continue
            c.save()
            c.translate(x0+j*(14 if len(txt)>6 else 15),cy+math.sin(j*1.7)*1.4)
            c.rotate(-.05+.05*math.sin(5*j))
            for stroke in strokes.get(ch,"").split():
                line(c,[(int(a)*1.85,int(b)*3.0) for a,b in zip(stroke[::2],stroke[1::2])],"201a22",3.6)
            c.restore()
    if burnt:
        c.restore()
    line(c,[(0,212),(11,242),(-8,272),(1,292)],"956148",2)
    for a,b in ((10,240),(-8,270)):
        poly(c,[(a-14,b-6),(a+14,b+6),(a+14,b-6),(a-14,b+6)],GOLD,1)
    c.restore()


@register("garage",1120,443,dict(ben=990,dad=1240,rosie=1510,kite=630,tools=1870),1000,
          [("workbench",840,2110,1000,1040)],paper=(480,422),bench_top=810)
def garage(L,o):
    f,c=L.ctx["far"],L.ctx["mid"]
    grad(f,0,0,W,1000,"e1e6dd","becbc5")
    for x in range(0,2400,300):
        rect(f,x,0,16,1000,"99a9ad")
    grad(f,0,0,W,70,"9aa3a6","b9c2c1")                     # laC C0: ceiling beam band + joists
    for x in range(60,W,240):
        rect(f,x,0,26,70,"8b9496")
    rect(f,0,66,W,6,"7e878a")
    for x in (540,1670):
        line(f,[(x-150,70),(x-150,82)],STEEL,5); line(f,[(x+150,70),(x+150,82)],STEEL,5)   # drop rods
        box(f,x-213,80,426,32,STEEL)
        box(f,x-208,109,416,18,WHITE)
        halo(f,x,148,390,190,WHITE,.65)
    # roll-up garage door on the right wall (ribbed panels, handle, track)
    box(f,2150,150,290,850,"c9cfd2",3,3)
    for y in range(176,1000,46):
        rect(f,2152,y,288,5,"a9b1b5"); rect(f,2152,y+5,288,3,"e2e6e8")
    box(f,2140,134,310,26,"7d878c",3); box(f,2270,930,70,14,STEEL,4)
    for x in (2136,2444):
        rect(f,x,150,10,850,"7d878c")
    ground(c,1000)
    box(c,835,270,1260,405,"ac7854")
    for x in range(859,2090,25):
        for y in range(287,666,25):
            oval(c,x,y,3,3,"684835",0,out=False)
    for j in range(10):
        x=920+j*119
        box(c,x-6,339,12,173,"c4ced7")
        box(c,x-14,447,28,90,(RED,STEEL,GOLD)[j%3])
        if j%2:
            box(c,x-44,334,88,27,"627184")
        else:
            oval(c,x,338,25,25,"d8dce1")
            box(c,x-12,307,24,39,"996548",2)
    for x in (863,2023):
        box(c,x,830,51,210,"734636")
    box(c,836,857,1260,79,"b97046")
    for x in range(850,2070,250):
        box(c,x,866,230,60,"d49059")
        box(c,x+70,881,90,12,STEEL)
    box(c,820,810,1290,48,"edb275")
    box(c,898,699,219,111,RED)
    box(c,956,681,99,23,STEEL)
    box(c,988,735,36,38,CREAM)
    for x in (1780,1875,1970):
        box(c,x,717,79,93,"9ab3c1")
        box(c,x-4,712,87,12,GOLD)
        rect(c,x,742,79,33,WHITE)
    box(c,1260,744,42,66,WHITE)
    box(c,1270,717,22,28,RED)
    for x in (274,660):
        line(c,[(x,666),(x,746),(x+62,666)],STEEL,11)
    box(c,172,651,615,26,"ad704a")
    if o.get("kite",True):                             # hangs from a nail by a string loop (not on its tip)
        kite(c,480,412,o.get("variant"))
    line(c,[(480,226),(468,262),(480,270),(492,262),(480,226)],"7b5a40",2.5)
    oval(c,480,226,6,6,"8c96a3"); oval(c,478,224,2,2,WHITE,0,out=False)
    wall_clock(c,1465,175,56)
    # broom + paint cans (left corner), a kid's bike against the wall, a step ladder leaning by the door
    line(c,[(40,590),(92,985)],"a9764c",10)
    poly(c,[(70,965),(118,960),(130,1005),(62,1008)],"d8b25a",2)
    for i in range(14):
        line(c,[(72+4*i,1004),(70+4.5*i,1012)],"b08d3f",2)

    for j in range(3):
        box(c,111,916-j*104,358,104,"394051",32)
        for i in range(8):
            line(c,[(150+37*i,933-j*104),(127+37*i,1001-j*104)],"25283b",7)
    from longform25.assetlib.vehicles import bicycle
    asset(bicycle,c,640,1000,1,dict(),s=200)
    for x,yy,col in ((710,1000,"4d82c9"),(772,1000,"e05a47")):  # paint cans by the bike
        box(c,x,yy-62,52,62,"d3d8dc",5); rect(c,x,yy-46,52,26,col); oval(c,x+26,yy-62,26,6,"aeb5ba")
    for sd in (0,46):                                   # step ladder leaning on the wall left of the door
        line(c,[(2050+sd,1000),(2100+sd,330)],"c5ccd2",9)
    for j in range(8):
        y=950-j*85
        x=2050+(1000-y)*50/670
        line(c,[(x,y),(x+46,y)],"aeb7be",7)


ROOF_DOOR=Gate(196,408,920,517,eye_y=350)
SCHOOL_GATE=Gate(447,686,899,623,"both",eye_y=350)


@register("school_roof",1005,310,dict(door=(302,920),kyle=(506,990),ben=(1190,1005),mast=(1680,1005),edge=(1040,1024)),
          920,[("ac",607,861,920,976),("mast",1880,1990,925,1000),("ac",2080,2370,920,1010)],
          dict(ben=(1040,1030),dad=(1340,1030)),1127,areas=[rc(0,W,920,1030)],
          native=True,tip=(1935,137),gate=ROOF_DOOR)
def roof(L,o):
    c=exterior(L,None)
    dark=L.tod in ("storm","night")
    f=L.ctx["far"]                                     # laC C0: town seen from above, far below the parapet
    city_skyline(f,-50,2450,600,random.Random(20),L.tod,26,95,
                 ("57618a","404970","697399") if dark else ("d9c3c4","cdb8c0","e3cfc8"),.4 if dark else 0)
    town_below(f,600,880,L.tod)
    ground(c,920,"adb4c3","888fa6")
    box(c,0,861,W,60,"9799aa")
    box(c,-5,845,W+10,18,CREAM)
    box(c,-10,407,557,513,"d99e81")
    for y in range(434,920,38):
        line(c,[(0,y),(540,y)],"b07a69",2)
    box(c,-10,387,580,35,STEEL)
    box(c,196,517,212,403,INK)
    gate(c,ROOF_DOOR,o.get("angle",0))
    if not o.get("angle"):
        box(c,337,713,55,13,CREAM)
    box(c,214,442,176,49,STEEL)
    label(c,"ROOF",302,476,29,WHITE)
    for x in (611,2100):
        shadow(c,x+119,974,190)
        box(c,x,741,241,232,"acbbca")
        box(c,x-5,735,251,18,CREAM)
        oval(c,x+120,859,93,93,STEEL)
        for j in range(8):
            c.save()
            c.translate(x+120,859)
            c.rotate(j*math.pi/4)
            oval(c,35,0,44,12,"8297ad",2)
            c.restore()
        oval(c,x+120,859,18,18,CREAM)
        for j in range(8):
            line(c,[(x+21,786+j*21),(x+220,786+j*21)],"c9d6df",3)
    mast_col="92a6c3" if dark else STEEL
    line(c,[(1935,137),(1935,969)],mast_col,17)
    for j in range(4):
        y=221+57*j
        line(c,[(1830-14*j,y),(2040+14*j,y)],mast_col,9)
    line(c,[(1837,968),(1935,606),(2023,968)],mast_col,8)
    box(c,1822,954,220,38,STEEL)
    oval(c,1935,137,10,12,RED)
    halo(c,1935,137,50,50,RED,.9)
    for j in range(3):
        line(c,[(1935,505+24*j),(2170,560+24*j),(2410,518+24*j)],INK,4)
    box(c,-5,1060,W+10,310,"b66d5d")
    for x in range(0,W,145):
        rect(c,x,1060,3,300,"975349")
    for y in range(1110,H,50):
        rect(c,0,y,W,3,"975349")
    box(c,-8,1030,2416,48,"ebc697",3)
    for x in range(40,W,415):
        box(c,x,1190,330,220,CREAM)
        for a in (13,171):
            rect(c,x+a,1203,145,174,"6385a3")
    if dark:
        rect(c,0,0,W,H,"1a2250",.45 if L.tod=="storm" else .6)
        halo(c,1935,137,68,68,RED,.72)
        oval(c,1935,137,7,9,"ffac72",1)
    else:
        halo(c,1580,592,850,530,"ffc183",.31)
    if L.tod=="storm":
        storm_fx(L)


def storm_fx(L,flash=(1500,170)):
    """laC C0 storm: darker cloud bank, lightning glow inside the clouds, rain streaks (near layer)."""
    s=L.ctx["sky"]
    soft_clouds(s,True,-60,260,9,seed=8)
    s.save(); s.set_operator(cairo.OPERATOR_ADD)
    halo(s,flash[0],flash[1],520,240,"6f7fc8",.55)
    halo(s,flash[0]+60,flash[1]-20,180,90,"c9d3ff",.5)
    s.restore()
    n=L.ctx["near"]
    for j in range(520):
        x,y=j*683%2460,(j*71)%1400
        line(n,[(x,y),(x-13,y+44)],"cfe2fa",2,.30)


@register("school_roof_edge",600,359,dict(ben=(1000,600),dad=(1300,600)),560,
          [],dict(ben=(1000,600),dad=(1300,600)),600,areas=[rc(-50,1540,560,600)],native=True,
          street=1290,cornice=600)
def roof_edge(L,o):
    """laC C0: SIDE/HIGH angle of the school roof edge for the hook (c01), the low point (c06_n10) and the mirror
    (c08_n4): Ben sits on the cornice (seat line y 600, Ben 359 px), legs dangle over a facade that drops three
    floors to the street with tiny cars, students and the bus stop; the town lies far below to the right."""
    tod=L.tod
    dark=tod in ("storm","night")
    exterior(L,None)
    sk=L.ctx["sky"]
    f,c=L.ctx["far"],L.ctx["mid"]
    city_skyline(f,-50,2450,430,random.Random(22),tod,22,80,
                 ("57618a","404970","697399") if dark else ("d9c3c4","cdb8c0","e3cfc8"),.4 if dark else 0)
    town_below(f,430,1350,tod,seed=37)
    # street far below (perspective: tiny), runs across the whole frame
    rect(f,-50,1262,2500,100,"8a8fa3" if not dark else "3a4058")
    rect(f,-50,1252,2500,12,"cfc3b6" if not dark else "59607a")
    for x in range(-40,2450,120):
        rect(f,x,1306,60,5,CREAM if not dark else "8088a8",.8)
    rng=random.Random(5)
    for j,(x,col) in enumerate(((1620,"e2574c"),(1840,"3f7fbf"),(2120,"f2c14e"),(2300,"7fa86a"))):
        y=1290 if j%2 else 1330
        box(f,x,y-22,76,20,col,6,1.5); box(f,x+14,y-34,44,14,hexmix(col,"ffffff",.3),5,1.5)
        oval(f,x+16,y-1,7,7,INK,0,out=False); oval(f,x+60,y-1,7,7,INK,0,out=False)
    # tiny students filming on the sidewalk below (heads + hoodies, greys/browns), phones up
    for j,x in enumerate((1590,1640,1700,1760,1980,2040,2210)):
        y=1252
        col=("8d8a86","7a5f4b","a39c92","6e665f","94785f","b3a99c","85705d")[j]
        box(f,x-6,y-22,12,16,col,3,1); oval(f,x,y-28,6,6,"1b1820",0,out=False)
        rect(f,x+3,y-40,5,8,"dfe7f2")
    # school building: roof deck strip behind the edge (door shed, AC, mast) seen from above-side
    poly(c,[(-60,520),(1560,520),(1540,600),(-60,600)],"aeb4c4",2)
    for x in range(40,1540,170):
        line(c,[(x,522),(x-14,598)],"9aa1b4",2)
    box(c,40,300,330,228,"d99e81",4); box(c,30,286,350,22,STEEL,3)
    box(c,150,370,110,158,"3c7d88",3); box(c,170,330,70,26,STEEL,3); label(c,"ROOF",205,344,18,WHITE)
    box(c,520,430,150,96,"acbbca",3); oval(c,595,478,36,36,STEEL)
    mast_col="92a6c3" if dark else STEEL
    line(c,[(1380,60),(1380,522)],mast_col,12)
    for j in range(3):
        line(c,[(1320-8*j,120+40*j),(1440+8*j,120+40*j)],mast_col,6)
    oval(c,1380,60,8,9,RED); halo(c,1380,60,40,40,RED,.8)
    # cornice (the edge he sits on)
    box(c,-60,586,1630,30,"ebc697",3)
    rect(c,-60,612,1625,8,"c79c71")
    # facade drops three floors, narrowing downward (we look down the wall)
    floors=[(620,900),(900,1095),(1095,1252)]
    def xr(y):                                          # right edge of the wall converges below
        return 1556-(y-620)*.2
    poly(c,[(-60,620),(xr(620),620),(xr(1252),1252),(-60,1252)],"b66d5d",2)
    for y0,y1 in floors:
        k=(y1-y0)/280
        rect(c,-60,y0,xr(y0)+60,5,"975349")
        n=int((xr(y0)+60)//(330*k))
        for i in range(n):
            x=-20+i*330*k*1.02
            box(c,x,y0+40*k,250*k,(y1-y0)-90*k,CREAM,3,1.5)
            for a_ in (12*k,128*k):
                rect(c,x+a_,y0+52*k,110*k,(y1-y0)-114*k,"6385a3" if not dark else "2b3c58")
                rect(c,x+a_,y0+52*k,110*k,14*k,"86a4c0" if not dark else "3a4d6c",.7)
    for y in range(640,1252,34):
        line(c,[(-60,y),(xr(y),y)],"a45f50",1.2,.5)
    poly(c,[(xr(620),620),(xr(620)+26,612),(xr(1252)+12,1252),(xr(1252),1252)],"8f5146",1.5)
    # bus stop + school sign at the foot of the wall
    box(c,700,1196,180,8,STEEL,2); line(c,[(712,1204),(712,1252)],STEEL,4); line(c,[(868,1204),(868,1252)],STEEL,4)
    box(c,980,1214,140,24,"263343",4); label(c,"SCHOOL",1050,1227,15,WHITE)
    if dark:
        rect(c,0,0,W,H,"1a2250",.42 if tod=="storm" else .58)
        rect(f,0,0,W,H,"1a2250",.35)
        halo(c,1380,60,60,60,RED,.7)
    else:
        halo(sk,1750,330,700,420,"ffbe89",.8)
        oval(sk,1750,330,96,96,"fff3c5",0,out=False)
    if tod=="storm":
        storm_fx(L,(1900,160))


@register("school_front",1050,225,dict(gate=(566,899),stop=(280,967),rosie=510,curb=737,crowd=183),
          899,[("shelter",0,434,908,955),("bus",789,2371,993,1050)],
          dict(stop=(188,899)),955,gate=SCHOOL_GATE,bus=(1580,1050))
def front(L,o):
    c=exterior(L,796)
    f=L.ctx["far"]
    box(f,87,170,2226,628,"e6ac84")
    box(f,63,157,2274,34,"a45f53")
    for j in range(14):
        for r in range(3):
            if j in (2,3) and r==2:
                continue
            x,y=142+j*153,225+r*193
            box(f,x,y,121,139,CREAM)
            for a in (7,63):
                grad(f,x+a,y+8,51,123,"6391b4","bbe4ea")
    box(f,382,594,280,203,STEEL)
    gate(f,Gate(382,662,796,594,"both",post_w=10,post_over=3,eye_y=350))
    for x in (394,530):
        box(f,x,610,119,182,"79acbd")
    box(f,300,493,445,96,"904758")
    label(f,"MAPLE HIGH",522,557,53,CREAM)
    for x in (55,940,2020,2330):
        tree_round(f,x,825,1.25,x)
    ground(c,796)
    for a,b in ((0,337),(710,2400)):
        for x in range(a,b,25):
            line(c,[(x,716),(x,899)],STEEL,6)
        for y in (735,873):
            line(c,[(a,y),(b,y)],STEEL,11)
    gate(c,SCHOOL_GATE,o.get("angle",1.43))
    grad(c,0,1000,W,350,"9397a8","636b83")
    for x in range(-80,W,305):
        rect(c,x,1225,174,11,CREAM)
    asset(bus_stop,c,216,955,s=113)
    if o.get("bus",True):
        asset(school_bus,c,1580,1050,s=225/1.72)


def duck(c,x,y,d):
    c.save()
    c.translate(x,y)
    c.scale(d,1)
    oval(c,0,0,63,8,"baf8fa",1,.62)
    poly(c,[(-23,-10),(-56,-31),(-41,-7)],"694f49",2)
    oval(c,0,-13,43,18,"916241",2)
    oval(c,-9,-15,31,11,"dcc1a2",1)
    line(c,[(30,-21),(30,-34)],CREAM,20)
    oval(c,32,-39,19,18,"258171",2)
    oval(c,54,-35,14,5,GOLD,1)
    eye(c,39,-44,5)
    line(c,[(-48,0),(42,0)],"bdf6ff",4)
    c.restore()


def climbing_frame(c,base=990):
    """laC C0: a real playground frame, ~3.8 m (173 px/m at its depth): deck at 2.2 m with railings and a roof,
    a front ladder up to the deck, a slide down to the left, monkey bars to the right on a 2nd ladder."""
    deck=604
    post,rail,rung="d9473f","2f8f9d","f2c14e"
    # slide (behind the left post)
    poly(c,[(1800,deck+6),(1830,deck+6),(1590,base-14),(1540,base-14)],"3fa7d8",3)
    poly(c,[(1540,base-14),(1590,base-14),(1600,base-2),(1512,base-2)],"3fa7d8",3)
    line(c,[(1800,deck-40),(1545,base-50)],"2a86b6",8); line(c,[(1830,deck-40),(1592,base-50)],"2a86b6",8)
    # posts + roof
    for x in (1800,2080):
        line(c,[(x,340+40),(x,base)],post,24)
    poly(c,[(1770,412),(1940,320),(2110,412)],"f2c14e",3)
    poly(c,[(1790,412),(2090,412),(2090,428),(1790,428)],"e0a53a",2)
    # deck (2.2 m) + railings (0.9 m)
    box(c,1790,deck,300,26,"b07a4c",3,3)
    for y in (deck-150,deck-84):
        line(c,[(1800,y),(2080,y)],rail,12)
    for x in range(1830,2070,36):
        line(c,[(x,deck-150),(x,deck)],rail,6)
    # front ladder to the deck (under it), rails + rungs
    for x in (1898,1982):
        line(c,[(x,deck+20),(x,base)],rail,13)
    for y in range(deck+70,base-10,62):
        line(c,[(1898,y),(1982,y)],rung,10)
    # monkey bars to the right at deck height on a 2nd ladder
    for y in (deck-8,deck+12):
        line(c,[(2080,y),(2370,y)],rail,11)
    for x in range(2110,2360,38):
        line(c,[(x,deck-8),(x,deck+12)],rung,9)
    for x in (2320,2380):
        line(c,[(x,deck-8),(x,base)],post,16)
    for y in range(deck+60,base-10,62):
        line(c,[(2320,y),(2380,y)],rung,9)
    for x in (1800,2080,2320,2380,1898,1982):
        oval(c,x,base,22,7,"c99a5a",0,.5,out=False)


@register("park",1070,343,dict(pond=(540,980),birds=905,bench=1240,catch=1650,
          mother=2240,frame=1970),940,[("bench",981,1298,940,965),("frame",1540,2400,950,1000)],
          dict(omar=(1040,884),ben=(1300,884)),965,water=(400,821),platform=(1940,604),deck=(1800,2080,604))
def park(L,o):
    c=exterior(L,740)
    grad(c,0,740,W,610,"bce681","71b562")
    for x in range(20,2400,194):
        tree_round(c,x,753,1.12+.42*math.sin(x),x)
    oval(c,297,822,634,112,"659853")
    oval(c,297,817,619,101,"60c2db")
    for j in range(35):
        x=40+(j*367)%722
        y=767+(j*89)%111
        line(c,[(x,y),(x+41,y)],"c3fffa",3,.64)
    for a in ((135,820,1),(360,865,-1),(651,810,-1)):
        duck(c,*a)
    grad(c,0,945,W,405,"f0d29f","d5aa7f")
    asset(bench,c,1144,965,s=171)
    oval(c,2010,1022,596,143,"f8dc91")
    for j in range(45):
        oval(c,1510+(j*367)%882,974+j*19%118,6,3,"dfa756",0,out=False)
    climbing_frame(c)
    if o.get("birds",True):
        for j in range(7):
            x,y=430+j*104,1080+j*71%151
            shadow(c,x,y,52)
            asset(pigeon,c,x,y,(-1)**j,s=hs_at("park",y)/1.72)


def commuter(c,dx=0):
    # 3.8 m high, 20 m leading car. Rear continues out of shot.
    c.save()
    c.translate(dx,0)
    for x in (4,173,1610,1780):
        oval(c,x,876,74,74,INK)
        oval(c,x,876,44,44,"8594a4")
        oval(c,x,876,20,20,STEEL)
    box(c,-920,749,2890,114,INK)
    poly(c,[(-980,380),(1830,380),(1984,441),(2150,701),(2115,805),(-980,805)],"f5f4e9")
    poly(c,[(-980,443),(1980,443),(2110,653),(-980,653)],"23435d")
    poly(c,[(-980,701),(1870,701),(2115,660),(2140,707),(1870,764),(-980,764)],RED)
    for x in range(-270,1250,310):
        box(c,x,465,262,162,"6db4d5",24)
        line(c,[(x+27,546),(x+233,546)],STEEL,7)
        line(c,[(x+92,478),(x+43,603)],WHITE,14,.23)
    box(c,1340,417,212,370,RED)
    for x in (1353,1450):
        box(c,x,458,86,175,"355276")
    poly(c,[(1675,462),(1960,462),(2062,628),(1675,628)],"87c9da")
    line(c,[(1903,464),(1970,626)],INK,12)
    box(c,2023,708,85,34,"fff1ae")
    halo(c,2090,730,140,86,"ffeaa3",.6)
    label(c,"METRO",1135,746,43,WHITE)
    for x in (270,820,1400):
        box(c,x,340,318,40,STEEL)
    # pantograph from the roof up to the contact wire (y 235)
    box(c,560,360,120,22,STEEL,3)
    line(c,[(580,362),(640,300),(590,240)],"3a4150",8)
    line(c,[(660,362),(600,300),(650,240)],"3a4150",8)
    box(c,560,232,130,10,"2b2f3a",3)
    c.restore()


@register("train_track",950,258,dict(race=(1390,1070),wave=(1795,1070),start=(300,1070)),
          988,driver_window=(1680,465,221,160))
def track(L,o):
    c=exterior(L,648)
    grad(c,0,648,W,702,"97c460","d2db76")
    for x in range(60,W,260):                           # laC C0: a hedge row + small trees in the fields
        oval(c,x,664,140,22,"7fb257",0,out=False)
    for x in (300,1150,2050):
        tree_round(c,x,672,.55,x)
    for x in range(120,W,710):
        line(c,[(x,83),(x,790)],STEEL,17)
        line(c,[(x-83,160),(x+83,160)],STEEL,10)
    for y in (149,235):
        line(c,[(0,y),(W,y)],INK,5)
    grad(c,0,820,W,180,"bab5a5","908a8a")
    rng_=random.Random(12)
    for j in range(900):                                # gravel ballast
        x,y=rng_.uniform(0,W),rng_.uniform(824,1000)
        oval(c,x,y,rng_.uniform(3,7),rng_.uniform(2,4),rng_.choice(("8d8780","cfc9bd","a49d93","77716c")),0,out=False)
    for x in range(0,W,112):
        box(c,x,865,79,132,"896856",3)
    for y in (866,950):
        box(c,-4,y,W+8,23,"66738a",2)
        rect(c,0,y,W,6,"e5e7f0")
    if o.get("train",True):
        commuter(c)
    grad(c,0,1000,W,250,"e8cea4","dcb88a")
    rng=random.Random(44)
    for j in range(95):
        x=rng.randrange(W)
        y=rng.randrange(1260,1365)
        line(c,[(x-13,y-28),(x,y),(x+15,y-36)],"759d47",5)
    n=L.ctx["near"]                                     # foreground fence (near plane, below the runners' feet)
    for x in range(-40,W+60,200):
        box(n,x,1235,22,130,"8a6a4e",3,2)
    for y in (1262,1306):
        line(n,[(-40,y),(W+40,y)],"9aa3a8",4)


def shops(c,dark=False):
    for j,(col,title) in enumerate(zip(("e79471","e9cc81","67bcae","ce8292"),("BAKERY","TV","","CAFE"))):
        x=j*600
        box(c,x,126,600,755,col,2)
        box(c,x-3,110,606,32,dk(col),2)
        for a in (43,226,409):
            box(c,x+a,184,145,204,CREAM,3)
            for u in (7,76):
                rect(c,x+a+u,194,62,184,INK if dark else "a6d3e7")
        box(c,x+30,517,540,364,CREAM)
        for a in (43,388):
            rect(c,x+a,532,330 if a==43 else 169,339,INK if dark else "6599b4")
        box(c,x+19,410,562,103,dk(col,.53))
        label(c,title,x+300,480,53,WHITE)
        for a in (83,273,469):
            line(c,[(x+a+46,557),(x+a,675)],WHITE,14,.10 if dark else .25)
        box(c,x+404,703,11,71,"cbb689",4)
        if j in (0,3):
            for y in (732,836):
                box(c,x+52,y,312,12,"a57a5b")
                for i in range(5):
                    a=x+84+i*60
                    if j==0:
                        oval(c,a,y-15,26,15,"865d42" if dark else "d29047")
                        for u in (-9,2,13):
                            line(c,[(a+u,y-21),(a+u-4,y-12)],CREAM,3,.65)
                    else:
                        box(c,a-14,y-38,28,38,"df8667" if i%2 else CREAM)
                        oval(c,a,y-37,14,4,"86543f")
        if j==1:
            box(c,734,774,151,28,STEEL)
            box(c,657,799,300,72,"96654b")
            box(c,661,590,294,186,"222839")
            if not dark:
                grad(c,672,600,272,153,"315a96","779ac8")
                label(c,"HERO OR HAZARD?",808,688,23,WHITE)


def fruit(c,x,y,apple=False):
    oval(c,x,y,11,11,RED if apple else "ff8817",1)
    oval(c,x-4,y-4,3,2,"ffe5ac",0,out=False)
    if apple:
        line(c,[(x,y-9),(x+4,y-16)],"497338",3)


@register("main_street",1000,312,dict(patel=1930,ben=1500,omar=1720,signal=350,road=(1120,1165)),
          881,[("stand",1230,1810,881,969),("signal",58,142,881,965)],
          sign=(1520,556),tv=(672,600,272,153),van=(960,986))
def van_lights(c,x,y,hazard=1.,beam=True,s=177):
    """laC C0: delivery van (asset van, facing right, anchor (x, y) ground middle) headlight beam + amber hazards.
    Shots animating the van call this after asset(van,...) with the same x, y."""
    k=s/177
    hx,hy=x+380*k,y-170*k
    if beam:
        g=cairo.LinearGradient(hx,hy,hx+700*k,hy)
        g.add_color_stop_rgba(0,1,.95,.75,.42); g.add_color_stop_rgba(1,1,.95,.75,0)
        c.move_to(hx,hy-14*k); c.line_to(hx+760*k,hy-110*k); c.line_to(hx+760*k,hy+150*k); c.line_to(hx,hy+14*k)
        c.close_path(); c.set_source(g); c.fill()
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    halo(c,hx,hy,60*k,40*k,"fff4cf",.9)
    for ax,ay in ((x-425*k,y-120*k),(x+395*k,y-128*k)):
        halo(c,ax,ay,64*k,52*k,"ffa21e",.9*hazard)
    c.restore()


def crash_props(c,under=False):
    """laC C0: the impact at PATEL'S — tipped/broken crates, a fruit PILE at the van nose and a trail rolling into
    the road (no even confetti). under=True draws the parts behind the van (pile on the sidewalk)."""
    rng=random.Random(9)
    if under:
        c.save(); c.translate(1700,958); c.rotate(.38)                     # crate shoved and tipped by the nose
        box(c,-90,-118,181,118,"b3794c")
        for y in (-115,-69,-23):
            box(c,-90,y,181,38,"dda162")
        c.restore()
        for j in range(70):                                               # the heap at the impact
            a=rng.uniform(0,math.pi); r=rng.uniform(0,1)**.6
            x=1700+math.cos(a)*170*r; y=975-math.sin(a)*70*r
            fruit(c,x,y,j%3==0)
        return
    for dx,dy,ang,w in ((1830,1000,-.5,150),(1900,1010,.25,120),(1650,1012,.9,90)):   # broken planks
        c.save(); c.translate(dx,dy); c.rotate(ang)
        box(c,-w/2,-9,w,18,"dda162",3,2); line(c,[(w/2-14,-9),(w/2,0),(w/2-10,9)],"8a5a35",2)
        c.restore()
    c.save(); c.translate(1990,1005); c.rotate(-.12)                       # a second crate on its side, split
    poly(c,[(-80,-70),(70,-80),(86,0),(-70,8)],"b3794c",2)
    line(c,[(-60,-40),(70,-46)],"8a5a35",4); line(c,[(-20,-75),(0,4)],"8a5a35",3)
    c.restore()
    for j in range(46):                                                   # trail rolling into the road
        k=(j/45)**1.4
        x=1760+k*560+rng.uniform(-40,40)*(1+k); y=1000+k*250+rng.uniform(-20,20)
        shadow(c,x,y+11,22); fruit(c,x,y,j%4==0)
    for j in range(24):
        x,y=1690+rng.uniform(-120,140),1000+rng.uniform(0,40)
        shadow(c,x,y+11,22); fruit(c,x,y,j%3==1)


def van_damage(c,x=1190,y=986,s=177):
    """crumpled hood and a cracked headlight on the van nose (asset van at x, y)."""
    k=s/177
    nx=x+442*k
    poly(c,[(nx-190*k,y-176*k),(nx-120*k,y-196*k),(nx-92*k,y-184*k),(nx-60*k,y-204*k),(nx-14*k,y-176*k),
            (nx-8*k,y-150*k),(nx-190*k,y-158*k)],"ee7a2e",2.5)                       # hood buckled up into a tent
    for a_,b_ in (((nx-120*k,y-196*k),(nx-110*k,y-160*k)),((nx-60*k,y-204*k),(nx-70*k,y-158*k)),
                  ((nx-92*k,y-184*k),(nx-40*k,y-166*k))):
        line(c,[a_,b_],"9c4314",3)
    hx,hy=x+380*k,y-170*k
    for ang in (.3,1.2,2.4,3.6,5.0):
        line(c,[(hx,hy),(hx+20*k*math.cos(ang),hy+12*k*math.sin(ang))],WHITE,2)


@register("main_street",1000,312,dict(patel=1930,ben=1500,omar=1720,signal=350,road=(1120,1165)),
          881,[("stand",1230,1810,881,969),("signal",58,142,881,965)],
          sign=(1520,556),tv=(672,600,272,153),van=(1190,986))
def street(L,o):
    v=o.get("variant")
    crash=v=="crash"
    off=crash or v=="blackout"
    c=exterior(L,800,not off)
    shops(L.ctx["far"],off)
    if off:                                            # laC C0 blackout: facades darker, desaturated toward purple
        f=L.ctx["far"]
        f.save(); f.set_operator(cairo.OPERATOR_ATOP); rect(f,0,100,W,800,"3a2c5c",.34); f.restore()
    ground(c,881)
    grad(c,0,977,W,373,"83899d","596479")
    for x in range(0,W,330):
        rect(c,x,1230,178,12,CREAM)
    asset(traffic_light,c,100,955,st=dict(color="off" if off else "green"),s=169)
    asset(fire_hydrant,c,2230,933,s=165)
    for x in (1250,1780):
        line(c,[(x,508),(x+(-60 if crash and x==1780 else 0),950)],"985537",20)
    c.save()
    c.translate(1510,540)
    if crash:
        c.rotate(.12)
    for j in range(12):
        box(c,j*55-330,-34,55,109,CREAM if j%2 else RED)
    box(c,-174,-63,348,87,"268567" if v=="rebuilt" else "a4384c")
    label(c,"PATEL'S",0,-1,57,WHITE)
    if v=="rebuilt":
        for x in (-142,142):
            oval(c,x,-19,9,9,GOLD)
    c.restore()
    for j in range(3):
        if crash and j==2:
            continue
        x=1232+j*192
        box(c,x,820,181,140,"b3794c")
        for k in range(14):
            fruit(c,x+17+k%7*24,815-k//7*20,j==1)
        for y in (823,869,915):
            box(c,x,y,181,38,"dda162")
    if crash:
        crash_props(c,under=True)
        if o.get("van",True):
            asset(van,c,1190,986,s=177)
            van_damage(c)
            van_lights(c,1190,986)
        crash_props(c)


S.painter_ready(__name__)
