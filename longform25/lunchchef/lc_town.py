"""Lunchchef home and town stages. Import before resolving keys, call live(scene) once."""
from math import sin, cos, pi
import random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import (box,rect,oval,line,poly,grad,halo,label,plant,wall_frame,
                     floor_lines,wall_clock,hedge,tree_round,house_row)
import la_props as P

R,S=SL.R,SL.S
cam=R.Cam(510,1.85,1080)
ink,cream,gold,wood,red='29354c','fff2cf','ffc35d','995944','cf4745'
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
moves={}

def stage(name,points,views,zones=((0,940,2400,1350),),seats=None,tod='day',lens=cam):
    def register(fn):
        key='lc_'+name
        floors=[[lens.world(x,y) for x,y in ((a,b),(d,b),(d,e),(a,e))]
                for a,b,d,e in zones]
        R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},floors,[],
                   {k:(*lens.world(x,y),'front',h) for k,(x,y,h) in (seats or {}).items()},
                   framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        S.stage(key,native=True,tod=tod,info=fn.__doc__ or name)(fn)
        return fn
    return register

def live(s,**opts):
    key,tod=SL.parse(s.stage)[:2]
    if key in moves:
        moves[key](s.put,s.u,tod,**opts)

def bricks(c,x,y,w,h,col):
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()
    rect(c,x,y,w,h,col)
    rng=random.Random(77)
    for j,b in enumerate(range(y,y+h,47)):
        for a in range(x-54*(j%2),x+w,108):
            box(c,a,b,105,44,rng.choice([cream,ink]),4,1,rng.uniform(.04,.18))
    c.restore()

def snow(c,y):
    grad(c,0,y,2400,1350-y,'91a8ca','e1eaff')
    rng=random.Random(1)
    for i in range(120):
        oval(c,rng.randrange(2400),rng.randrange(y,1350),rng.randrange(3,38),3,'ffffff',0,.31)

def pane(c,x,y,w,h,col,trim='899aba'):
    box(c,x-16,y-16,w+32,h+32,trim,6,5)
    grad(c,x,y,w,h,*col)
    for f in (.22,.32):
        line(c,[(x+w*f,y+h*.72),(x+w*(f+.33),y+.14*h)],cream,12,.12)
    rect(c,x+w*.5-7,y,14,h,trim)
    rect(c,x,y+h*.32,w,14,trim)
    box(c,x-30,y+h,w+60,24,trim)

def panel(c,x,y,w,h,col,knob=True):
    box(c,x,y,w,h,col,4,5)
    for j in (.07,.54):
        box(c,x+.12*w,y+j*h,.76*w,h*.38,ink,6,2,.4)
        box(c,x+.14*w,y+j*h+8,.72*w,h*.38-12,col,4,2)
    if knob:
        oval(c,x+.87*w,y+.55*h,16,17,gold)
        oval(c,x+.86*w,y+.54*h,6,5,cream,0)

@stage('omar',dict(center=(882,1100),omar=(1630,1100),bell=(1112,947),step=(1460,947),
                   gate=(300,1230),guest=(485,1050)),
       dict(low=(1260,977,1240),bell=(1010,633,540),cases=(606,648,770),banner=(1320,239,1360)),
       ((0,1000,2400,1350),(910,930,1740,1000)),tod='night')
def omar(L,o):
    """Garden in moonlight."""
    c=L.ctx['mid']
    grad(c,0,0,2400,990,'101a38','6777a1')
    halo(c,199,194,235,240,'bae5ff',.55)
    oval(c,199,194,67,67,'edfbff',0)
    for x in (56,266,2160,2390):
        tree_round(c,x,960,1.6,x,bare=True)
    snow(c,881)
    for x in range(0,2400,54):
        box(c,x,692,48,272,'495475',11)
        box(c,x-4,686,56,24,'c5d6ed')
    bricks(c,339,96,1722,863,'485073')
    box(c,282,70,1836,69,'252e50')
    box(c,272,43,1856,42,'cadaef',20)
    for x in (350,2000):
        box(c,x,130,47,828,'7380a1')
    for x in (452,1688):
        pane(c,x,383,262,403,('15203d','394466'))
        box(c,x-30,775,322,20,'d8ecff')
    box(c,1050,300,536,626,'8994ae')
    box(c,1080,326,476,598,'141b35')
    box(c,904,902,833,94,'596989')
    box(c,892,912,857,43,'abbfde')
    for x in (0,1790):
        hedge(c,x,x+615,967,150,'314762')
        for i in range(6):
            oval(c,x+56+i*100,837+9*sin(i),76,27,'cfdef0',0)
    box(c,981,590,58,88,ink)
    oval(c,1010,633,21,21,'fce4a3')
    halo(c,1010,633,66,66,gold,.36)

def garden(put,t,tod,party=False,opening=0,prints=0,press=0,tracks=0):
    def draw(c):
        if party:
            for x in (452,1688):
                pane(c,x,383,262,403,('997559','ffd997'))
                halo(c,x+130,566,401,370,gold,.26)
            box(c,739,163,1135,113,'fffbe9',3)
            label(c,'GOODBYE',1306,251,88,ink)
            pts=[(i*100,82+63*abs(sin(i*pi/12))) for i in range(25)]
            line(c,pts,ink,5)
            for x,y in pts:
                oval(c,x,y+12,11,16,cream)
                halo(c,x,y+14,48,52,gold,.55)
        else:
            for x,y,w,h,col in [(550,554,143,229,'865e58'),(465,636,140,147,'647794')]:
                box(c,x+35,y-28,64,40,ink)
                box(c,x+43,y-20,48,24,'283551')
                box(c,x,y,w,h,col,17)
                for a in (x+20,x+w-34):
                    rect(c,a,y,12,h,'282944',.65)
                box(c,x+55,y+23,35,24,'dacead')
            rect(c,452,515,262,269,'162451',.24)
            rect(c,576,510,14,275,'899aba')
        if party: grad(c,1081,327,474,592,'8a6350','ffdca1')
        w=476*(1-.94*opening)
        panel(c,1080,326,w,598,'346263',opening<.85)
        if press: oval(c,1010,633,15,15,gold,1,press)
        for i in range(int(tracks)):
            oval(c,315+68*i+(-1)**i*21,1230-19*i+(-1)**i*8,23,11,"697e9e",0)
        if prints:
            for x in (882,1630):
                for dx in (-38,38):
                    oval(c,x+dx,1100,26,13,'64799f',0)
            for i in range(max(0,int(prints)-1)):
                oval(c,1580-42*i+(-1)**i*25,1084-i*15,19,10,'64799f',0)
    put(901,draw)
moves['lc_omar']=garden

def room(c,tod):
    grad(c,0,0,2400,935,'c89767','ffe6b2')
    grad(c,0,920,2400,430,'b37354','f0b777')
    floor_lines(c,920,1350,'985947')
    for y,h in ((0,57),(888,35)):
        box(c,-8,y,2420,h,cream)
    if tod!='day': rect(c,0,0,2400,1350,'31426a',.53)

def lamp(c,x,y):
    line(c,[(x,0),(x,y)],ink,9)
    halo(c,x,y+120,523,641,gold,.48)
    oval(c,x,y,36,49,cream,0)
    poly(c,[(x-105,y),(x-46,y-78),(x+46,y-78),(x+105,y)],ink)
    oval(c,x,y,103,13,'ffe287',2)

def doors(c,x,y,w,h,opening=0,col='a85b44'):
    box(c,x-17,y-18,w+34,h+18,cream)
    grad(c,x,y,w,h,'343048','75617a')
    panel(c,x,y,w*(1-.94*opening),h,col,opening<.84)

@stage('home',dict(center=(674,1100),hall=(1350,1050),end=(2250,1050),
                   front=(1460,1290),cook=(975,1020)),
       dict(low=(1700,960,1320),fridge=(240,380,1100),hall=(1740,684,1350)),
       ((0,980,2400,1350),),dict(fridge=(230,960,1.65),left=(1490,1080,.43),right=(1990,1080,.43)))
def home(L,o):
    c=L.ctx['mid']
    room(c,o['tod'])
    box(c,42,559,378,419,'93c6bd',34)
    box(c,42,559,378,139,'b9e3cf',31)
    for y in (604,744):
        box(c,362,y,23,74,cream)
    for i in range(3):
        box(c,97+i*63,748+i%2*45,59,80,cream)
        oval(c,127+i*63,756+i%2*45,10,10,[red,gold,ink][i])
    pane(c,505,304,392,296,('83cfee','fff5ca') if o['tod']=='day' else ('212843','64738f'),cream)
    if o["tod"]!="day":
        for x in range(518,892,48): oval(c,x,589,28,12,"e3ecff",0)
        for i in range(24): oval(c,519+83*i%360,316+47*i%250,4,4,"f9fbff",0)
    for i in range(3):
        x=439+207*i
        box(c,x,741,206,216,'b16d4e')
        box(c,x+16,757,175,181,'d38c60')
        oval(c,x+101,788,10,10,gold)
    box(c,426,702,642,48,cream)
    plant(c,525,704,.62)
    box(c,751,610,178,97,'da5844',28)
    box(c,782,601,115,20,ink)
    wall_clock(c,1020,402,74)
    lamp(c,668,183)
    for x in range(1120,2081,320):
        box(c,x-20,336,306,590,'785453')
    if o['tod']!='day':
        rect(c,0,0,2400,1350,'25375c',.21)

def dinner(c):
    for x in (1210,2200): box(c,x,1000,55,209,wood)
    box(c,1149,972,1180,104,wood)
    box(c,1110,910,1258,110,'efc581',21)
    for x in (1490,1990):
        oval(c,x,963,135,36,'fff8ea')
        oval(c,x,963,99,23,'e7ded5',1)

def domestic(put,t,tod,openings=(0,0,0,0),table=False):
    def draw(c):
        for i,x in enumerate(range(1120,2081,320)):
            doors(c,x,356,266,566,openings[i],'ac7053' if tod=='day' else '785861')
        if table:
            for x in (1490,1990):
                box(c,x-113,739,226,214,wood,21)
                for a in (-90,68): box(c,x+a,946,22,137,wood)
                box(c,x-123,931,246,32,'d39057')
    put(900,draw)
    if table: put(1209,dinner)
moves['lc_home']=domestic

@stage('town',dict(center=(861,1100),right=(1560,1100),poster=(358,985),exit=(2300,1230)),
       dict(low=(1200,1005,1210),clock=(1200,368,1280),poster=(1810,595,900)))
def town(L,o):
    c=L.ctx['mid']
    tod=o['tod']
    R.hsky(c,tod,920)
    house_row(c,900,random.Random(9),lit=.75,hmin=300,hmax=469)
    grad(c,0,889,2400,461,'946453','ebbe82')
    floor_lines(c,890,1350,wood)
    bricks(c,420,302,1560,604,'b65945')
    box(c,388,265,1624,50,cream)
    for x in (473,1640):
        pane(c,x,370,288,400,('7b5255','ffd38a'),cream)
    bricks(c,821,78,758,829,'a75342')
    poly(c,[(750,106),(1200,-33),(1650,106)],ink)
    for x in (822,1514):
        box(c,x,105,64,800,cream)
    for x in (1030,1200):
        panel(c,x,670,170,227,'457572')
    for i in range(3): box(c,867-42*i,881+17*i,666+84*i,22,'c1a794')
    if tod!='day': rect(c,0,0,2400,1350,'142150',.55 if tod=='night' else .24)
    for x in (306,2094):
        box(c,x-11,405,22,526,ink)
        box(c,x-38,865,76,65,ink)
        box(c,x-43,327,86,110,cream)
        poly(c,[(x-62,331),(x,268),(x+62,331)],ink)
        halo(c,x,374,219,256,gold,.68)

def clockboard(put,t,tod,days=28,flip=0,hour=19,posters=2,winter=None,week=None,curl=0):
    def draw(c):
        if (winter if winter is not None else days<=9):
            snow(c,935)
            if tod=='day': rect(c,0,0,2400,1350,'7894aa',.48)
            for x,w,y in [(383,431,267),(1586,431,267),(746,908,102)]:
                box(c,x,y-17,w,26,'eff8ff')
        for x in (1800,600)[:posters]:
            box(c,x-152,403,304,391,cream,3,6)
            for j,s in enumerate(('THE','HAPPY','DINNER')):
                label(c,s,x,469+j*62,58,red if j==1 else ink)
            oval(c,x,697,93,77,'e89039')
            oval(c,x,687,93,76,gold)
            for a in (-32,32): oval(c,x+a,669,9,14,ink)
            line(c,[(x-41,706),(x-26,722),(x,728),(x+26,722),(x+41,706)],ink,8)
            if days==3:
                box(c,x-123,746,246,66,ink)
                label(c,'40,000',x,798,55,cream)
            if curl:
                poly(c,[(x+151,795-82*curl),(x+151-82*curl,795),(x+151-82*curl,795-82*curl)],'efcf99')
        if week is not None:
            from datetime import date,timedelta
            box(c,1630,380,340,407,cream)
            label(c,'NOV / DEC',1800,432,45,ink)
            for i in range(49):
                x,y=1667+i%7*44,469+i//7*47
                if i//7==week: box(c,x-21,y-22,42,44,gold,2,1)
                label(c,str((date(2026,11,2)+timedelta(days=i)).day),x,y+12,32,ink)
            return
        for r,col in ((207,ink),(192,gold),(182,'fffefa')):
            oval(c,1200,272,r,r,col)
        for i in range(60):
            a=i*pi/30
            def pt(r): return 1200+r*sin(a),272-r*cos(a)
            line(c,[pt(171),pt(147 if i%5==0 else 162)],ink,7 if i%5==0 else 2)
        for a,r in ((hour*pi/6,100),(hour%1*2*pi,135)):
            line(c,[(1200,272),(1200+r*sin(a),272-r*cos(a))],ink,14)
        oval(c,1200,272,14,14,red)
        box(c,908,492,584,156,ink,13)
        n=int(days)+(0<flip<.5)
        c.save()
        c.translate(1200,569)
        c.scale(1,max(.025,abs(cos(pi*flip))))
        box(c,-272,-65,544,130,'3e495b')
        label(c,str(n)+(' DAY' if n==1 else ' DAYS'),0,40,112,cream)
        c.restore()
        line(c,[(915,569),(1485,569)],ink,4,.8)
    put(930,draw)
moves['lc_town']=clockboard

@stage('bridge',dict(center=(1305,955),right=(1510,955),west=(240,955),east=(2190,955)),
       dict(low=(1160,945,1450),bus=(1835,737,1110),medic=(530,733,800)),
       ((0,913,2400,983),),lens=R.Cam(555,3.5,1080))
def bridge(L,o):
    c=L.ctx['mid']
    R.hsky(c,o['tod'],688)
    house_row(c,660,random.Random(15),lit=.6)
    grad(c,0,650,2400,700,'91bdcd','344366')
    rng=random.Random(16)
    for i in range(138):
        x,y=rng.randrange(2400),rng.randrange(1010,1350)
        line(c,[(x,y),(x+rng.randrange(16,143),y)],cream,4,.32)
    for x in (112,2012):
        bricks(c,x,962,276,388,'544763')
        box(c,x-36,1001,348,73,'75758b')
    for x in (249,2150):
        box(c,x-48,119,96,789,'8b454b')
        box(c,x-64,94,128,56,'934550')
        oval(c,x,94,18,17,gold)
    pts=[]
    for x in range(-50,2501,50):
        y=538-386*((x-1200)/950)**2 if 250<=x<=2150 else 152+abs(x-(250 if x<250 else 2150))
        pts.append((x,y))
        line(c,[(x,y),(x,795)],'664d62',5)
    line(c,pts,'863e48',22)
    for x in range(0,2400,38): rect(c,x,733,6,78,ink)
    rect(c,0,731,2400,12,ink)
    grad(c,0,795,2400,176,'454559','777781')
    for x in range(0,2400,143): rect(c,x,846,90,6,cream)
    box(c,-10,904,2420,107,'aa9893')
    box(c,-10,980,2420,51,'4d3f58')
    rect(c,0,0,2400,1350,'465875' if o['tod']=='day' else '27254c',.29)

def traffic(put,t,tod,bus=1710,jam=True,flash=None):
    def draw(c):
        def vehicle(x,col,is_bus=False):
            c.save()
            c.translate(x,875)
            c.scale(91/180,91/180)
            with cam.on():
                c.translate(-1200,-cam.zy(6))
                (P.school_bus if is_bus else P.car_side)(c,0,6,col=col)
            c.restore()
        vehicle(bus,'efac3d',True)
        if jam:
            for x,col in ((64,'b24449'),(1033,'79a495')):
                vehicle(x,col)
            box(c,313,650,339,201,'f9f7e8',14)
            poly(c,[(646,681),(735,681),(799,771),(823,787),(823,850),(646,850)],'fff9ea')
            poly(c,[(669,699),(726,699),(768,766),(669,766)],'46617c')
            rect(c,316,793,502,23,red)
            label(c,'AMBULANCE',486,777,39,ink)
            for i in range(3):
                c.save()
                c.translate(482,704)
                c.rotate(pi*i/3)
                rect(c,-12,-39,24,78,'3873ad')
                c.restore()
            for x in (407,729):
                for r,col in ((37,ink),(19,'c7cbd6')): oval(c,x,840,r,r,col)
            box(c,580,633,61,19,red)
            halo(c,610,638,133,112,'ff4744',flash if flash is not None else .5+.45*sin(t*15))
    put(875,draw)
    def rail(c):
        for x in range(0,2401,120): box(c,x,916,10,71,ink,2)
        box(c,-10,911,2420,11,"984851",3)
    put(984,rail)
moves['lc_bridge']=traffic

def bench(c,x,y,w=708):
    for a in (x-w/2+38,x+w/2-76):
        box(c,a,y-196,38,197,'673f39')
    for b in (y-207,y-148):
        box(c,x-w/2,b,w,59,wood)
        rect(c,x-w/2+10,b+6,w-20,9,'c98751')
    box(c,x-w/2-15,y-88,w+30,38,'dca565')
    box(c,x-w/2-15,y-60,w+30,22,'864b35')

@stage('church',dict(center=(1005,1054),empty=(1395,1054),aisle=(1190,1250),ring=(1555,1110)),
       dict(low=(1190,953,1120),ring=(1830,1004,480),pair=(1200,795,1150)),
       ((794,944,1606,1350),(0,1120,2400,1350)),
       dict(pew=(1960,1080,.22),guest=(392,1080,.22)))
def church(L,o):
    """Wedding hall in the town hall (was a church until 2027-01-01, owner's faith): no altar, candles or stained glass."""
    c=L.ctx['mid']
    dusk=o['tod']=='dusk'
    grad(c,0,0,2400,907,'f0dfc2','e3c6a2')
    box(c,-20,676,2440,231,'8fb0a3',0,4)
    for x in range(20,2400,170): box(c,x,706,134,170,'a3c1b3',6,3)
    box(c,-20,660,2440,24,cream,4,3)
    grad(c,0,907,2400,443,'b98a66','dcb78d')
    floor_lines(c,907,1350,'94674a')
    poly(c,[(934,907),(1466,907),(1780,1350),(620,1350)],'5b8f95')
    poly(c,[(958,907),(1442,907),(1740,1350),(660,1350)],'74a8ab',0)
    for x in (270,2130):
        pane(c,x-150,190,300,420,('6d86ab','c9a9b0') if dusk else ('a9d3ea','eaf4f2'),cream)
        for d in (-1,1):
            x0=x+d*196
            poly(c,[(x0-52,150),(x0+52,150),(x0+46,640),(x0-46,640)],'d98a80')
            for k in (-22,4,28): line(c,[(x0+k,160),(x0+k*.9,630)],'b96a66',4,.55)
            box(c,x0-58,440,116,24,gold,8,3)
        box(c,x-276,128,552,30,wood,12)
    oval(c,1200,330,300,182,'f7e9d2',4)
    rect(c,900,330,600,577,'f7e9d2')
    for x in range(940,1500,65): line(c,[(x,345-165*max(0,1-((x-1200)/300)**2)**.5),(x,880)],'dcc4a0',6,.55)
    rng=random.Random(11)
    def bloom(x,y,r):
        col=rng.choice(('ef8f8a','f6c0b4','fff2cf','f0b45e'))
        for i in range(5): oval(c,x+r*.62*cos(i*1.257),y+r*.62*sin(i*1.257),r*.52,r*.52,col,2)
        oval(c,x,y,r*.34,r*.34,'e9a13f',0)
    arch=[(892,880-i*58) for i in range(10)]+[(1200-308*cos(i*pi/14),330-190*sin(i*pi/14)) for i in range(15)]+[(1508,358+i*58) for i in range(10)]
    for x,y in arch:
        for d in (-1,1): oval(c,x+d*26,y+9*d,30,17,'6f9f74',2)
    for x,y in arch: bloom(x+rng.uniform(-9,9),y+rng.uniform(-7,7),rng.uniform(25,35))
    box(c,985,212,430,92,'fff8e6',14,4)
    label(c,'BELL  &  GUS',1200,277,54,'953647')
    for x0,x1 in ((-20,1200),(1200,2420)):
        pts=[(x0+(x1-x0)*i/16,-14+112*sin(i*pi/16)) for i in range(17)]
        line(c,pts,'7a5a4a',4)
        for x,y in pts[1:-1]:
            halo(c,x,y+16,56,56,gold,.42 if dusk else .30)
            oval(c,x,y+16,11,14,'ffe59a',2)
    box(c,918,725,564,182,'fffaf0',6)
    for i in range(1,9): line(c,[(918+i*63,765),(918+i*63,900)],'d9cdb8',5,.7)
    box(c,885,697,630,52,'fffdf7',12)
    for w,y,h,col in ((196,617,80,'fff6ea'),(140,549,70,'f7c9c0'),(88,491,60,'fff6ea')):
        box(c,1200-w/2,y,w,h,col,10,4)
        for i in range(int(w/28)+1): oval(c,1200-w/2+14+i*(w-28)/max(1,int(w/28)),y+6,13,10,'fffdf7',2)
    bloom(1200,478,22)
    for x in (934,1466):
        box(c,x-22,628,44,70,'86b3c4',12,4)
        for dx,dy in ((-25,-16),(24,-18),(0,-42)):
            line(c,[(x,632),(x+dx,612+dy)],'6f9f74',6)
            bloom(x+dx,606+dy,26)
    for x in (396,2004): bench(c,x,1080)
    if dusk: rect(c,0,0,2400,1350,'242341',.47)

def vows(put,t,tod,ring=False,flicker=.5):
    def draw(c):
        if ring:
            c.save()
            c.translate(0,65)
            oval(c,1830,955,36,10,ink,0,.38)
            oval(c,1830,944,30,14,'df9323',3)
            oval(c,1830,940,30,13,'ffe065',2)
            oval(c,1830,940,19,7,'b17742',2)
            oval(c,1814,932,7,3,'ffffff',0)
            c.restore()
    put(922,draw)
moves['lc_church']=vows

@stage('hill',dict(center=(690,1095),right=(1710,1095),cross=(1200,1250)),
       dict(low=(1200,960,1380),bench=(1200,875,1370)),
       ((0,947,791,1350),(1609,947,2400,1350),(0,1140,2400,1350)),
       dict(left=(1030,1080,.22),neighbour=(1370,1080,.22)))
def hill(L,o):
    c=L.ctx['mid']
    R.hsky(c,'day',884,sun=(1270,242,99))
    house_row(c,839,random.Random(2))
    grad(c,0,811,2400,539,'87a550','d5d568')
    for x,col,roof in ((-148,'ffdfa8','ac4b40'),(1588,'f0b58c','664957')):
        w=960
        box(c,x,302,w,563,col)
        poly(c,[(x-26,312),(x+w*.16,13),(x+w*.84,13),(x+w+26,312)],roof,4)
        for i in range(1,4):
            line(c,[(x-26+i*44,312-i*70),(x+w+26-i*44,312-i*70)],ink,3,.3)
        box(c,x+w*.68,-15,93,138,'c9876a')
        panel(c,x+333,382,290,485,roof)
        for a in (x+48,x+689):
            pane(c,a,425,213,269,('699ab4','c7e1de'),cream)
        for a in (x+104,x+804): plant(c,a,898,1)
    for x in range(0,2400,68):
        if 808<x<1550: continue
        box(c,x,747,54,191,cream,21)
    for x in (0,1560): box(c,x,798,845,29,cream)
    box(c,34,525,356,108,'347464')
    label(c,'HILL ROAD',212,597,55,cream)
    box(c,187,632,29,323,'75604e')
    grad(c,0,1157,2400,193,'c6a977','ead6aa')
    floor_lines(c,1158,1350,wood,rows=(1267,))
    rng=random.Random(78)
    for i in range(96):
        oval(c,rng.randrange(2400),rng.randrange(960,1156),11,5,rng.choice([gold,wood,'e99536']),0)

def gardens(put,t,tod,state='hedge',height=1):
    def draw(c):
        if state=='bench':
            bench(c,1200,1080)
            for x in (900,1500):
                for j in range(6):
                    oval(c,x+j*9,1120+13*sin(j),10,9,cream,1)
        elif state=='hedge' and height>0:
            oval(c,1210,1097,350,38,ink,0,.22)
            c.save()
            c.translate(0,1098)
            c.scale(1,height)
            hedge(c,907,1493,0,695,"46723c")
            rng=random.Random(22)
            for j in range(20):
                col=("426d38","598235","6c9539","81a439","9bb743")[j//4]
                for i in range(14):
                    a=925+i*42+rng.randrange(-10,11)
                    b=-50-33*j+rng.randrange(-19,20)
                    oval(c,a,b,47,51,col,0)
                    oval(c,a+9,b+24,12,7,cream,0,.15)
            c.restore()
        elif state!='gone' and height>0: raise ValueError(state)
        if state!='bench':
            for i in range(21):
                oval(c,865+i*33,1090+29*sin(i*8),16,8,'537a36',1)
    put(1060,draw)
moves['lc_hill']=gardens

@stage('bath',dict(center=(1420,1105),side=(1970,1080),entry=(410,1140)),
       dict(low=(1200,970,1340),mirror=(1045,475,990)),((0,1010,2400,1350),))
def bath(L,o):
    c=L.ctx['mid']
    room(c,'night')
    for y in range(-40,910,119):
        for x in range(-20,2400,119):
            box(c,x,y,117,117,'90b2ba' if y!=436 else '4a777d',3,1)
    box(c,552,123,983,602,'406179',66,6)
    grad(c,590,160,905,531,'52728a','b1c2cb')
    for x in (666,1040,1414):
        box(c,x-69,66,138,73,cream,31)
        halo(c,x,107,230,186,cream,.6)
    for x in (183,1801):
        box(c,x,392,345,22,ink)
        box(c,x+37,376,246,402,'df9881' if x<500 else 'e5daba',15)
        rect(c,x+39,714,242,23,'894f5d',.5)
    box(c,691,771,721,207,'457782')
    for x in (716,1054):
        box(c,x,799,330,162,'65989c')
        oval(c,x+165,847,10,10,cream)
    box(c,519,741,1069,70,'f3ece1',21)
    oval(c,1043,758,300,36,'bbc9d1')
    for x in (659,696):
        box(c,x,609,10,97,cream)
        box(c,x-5,589,22,51,red if x<680 else gold)
    box(c,635,669,85,86,'d3a361')
    plant(c,1547,745,.48)
    rect(c,0,0,2400,1350,'273255',.24)

def glass(put,t,tod,reflect=None,pose=None,glint=.16):
    def draw(c):
        c.save()
        c.rectangle(590,160,905,531)
        c.clip()
        if reflect:
            c.save()
            c.translate(2086,0)
            c.scale(-1,1)
            K.draw(c,reflect,1043,880,pose=pose,t=t,scale=370/K.PPM)
            c.restore()
        for x,w in ((660,45),(728,16),(1200,60)):
            line(c,[(x,666),(x+250,132)],cream,w,glint)
        c.restore()
        box(c,1024,665,37,86,"acb8c0")
        box(c,1018,656,111,30,"e8f4fa")
    put(980,draw)
moves['lc_bath']=glass

@stage('door',dict(center=(904,1076),omar=(1518,1076),tape=(1310,985),exit=(2130,1175)),
       dict(low=(1200,966,1360),label=(1200,617,655)),tod='night')
def bedroom(L,o):
    c=L.ctx['mid']
    room(c,'night')
    for x in range(0,2400,86):
        rect(c,x,58,26,830,cream,.09)
    for x in (286,1752):
        wall_frame(c,x,294,342,244,seed=x)
    box(c,965,301,470,631,'49374b')
    plant(c,423,956,1.7)
    box(c,1780,706,503,249,wood)
    for i in range(2):
        box(c,1801,725+i*110,461,97,'ce906e')
        oval(c,2031,774+i*110,14,14,gold)
    plant(c,1980,708,.84)
    lamp(c,1951,141)
    rect(c,0,0,2400,1350,'21244b',.36)

def potatoes(put,t,tod,opening=0,tape=0):
    def draw(c):
        doors(c,990,327,420,591,opening,'80545a')
        if tape:
            c.save()
            c.translate(990,16)
            c.scale(.644*(1-.94*opening),1)
            c.rectangle(108,560,435*tape,110)
            c.clip()
            box(c,111,569,430,94,'fffdee',3)
            label(c,'POTATOES',326,642,77,ink)
            c.restore()
    put(921,draw)
moves['lc_door']=potatoes

@stage('stairs',dict(center=(1550,1090),top=(837,827),middle=(1007,905),last=(1177,983),
                     bottom=(1360,1061),watch=(1880,1100),passby=(2120,1260)),
       dict(low=(1430,1010,1480),steps=(1070,793,1260)),
       ((763,808,932,844),(933,886,1102,922),(1103,964,1272,1000),
        (1274,1040,2400,1350),(0,1150,2400,1350)),lens=R.Cam(-1820,9.6,3100))
def stairs(L,o):
    c=L.ctx['mid']
    room(c,'night')
    pane(c,1680,282,466,439,('65748e','cad5db'))
    for x in range(1699,2130,36):
        oval(c,x,710+sin(x)*5,25,12,'e2efff',0)
    wall_frame(c,1110,119,342,263)
    plant(c,2225,965,1.34)
    for i in range(8):
        x=-87+i*170
        y=437+i*78
        box(c,x,y,170,1116-y,'856359',2)
        box(c,x-2,y-12,186,36,'d4ab86')
        box(c,x+16,y+57,138,1040-y,'755047')
        box(c,x+14,y-391,24,380,'895b51')
    line(c,[(0,79),(1188,625)],ink,42)
    line(c,[(0,77),(1188,623)],'af7354',32)
    box(c,1142,598,49,363,'91604b')
    oval(c,1167,597,39,39,'c98e56')
    rect(c,0,0,2400,1350,'435579',.41)

def landing(put,t,tod,flakes=1):
    def draw(c):
        for i in range(48):
            x=1692+(i*167+sin(t+i)*10)%436
            y=295+(i*83+t*(45+i%4*20))%400
            if abs(x-1913)>13 and abs(y-429)>20:
                oval(c,x,y,3+i%3,4,'ffffff',0,.83*flakes)
    put(780,draw)
moves['lc_stairs']=landing
