"""Raised by giants: places. Plates 2400x1350. Home is honey and plum, 20:1. Town is white, cobalt and coral in a green valley."""
from math import pi, sin, cos
from random import Random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label,plant,floor_lines,wall_clock,tree_round,hedge,string_lights
from la_nature import grass_tufts
R,S=SL.R,SL.S
marks,walk=SL.marks,SL.walk
ink,cream,honey,plum,coral,cobalt,mint,wood,pencil='30304a','fff6dc','f7bd55','6d4a7c','ef7259','3566b8','8fd0b4','a9683d','d63b36'
moves={}

def layout(key,points,y0=900,lens=None,zones=None,seats=None):
    cam=lens or R.Cam(515,1.85,1080)
    floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in (zones or [(0,y0,2400,1350)])]
    R.register('gi_'+key,cam,{k:cam.world(*xy) for k,xy in points.items()},floors,
               seats={k:(*cam.world(x,y),'front',h) for k,(x,y,h) in (seats or {}).items()})

def stage(name):
    def wrap(fn):
        key='gi_'+name
        R.MODULE[key]=__file__
        R.ENGINE_SETS.add(key)
        S.stage(key,tod='day',info=fn.__doc__ or name)(fn)
        return fn
    return wrap

def live(s,**opts):
    key,tod,v,_,_,_,empty=SL.parse(s.stage)
    if key in moves:moves[key](s.put,s.u,tod,v,empty,**opts)

# ---------- small painters
def grain(c,x,y,w,h,col,n=9,seed=0,a=.5):
    """long wood grain: this is what makes a plank look huge"""
    r=Random(seed)
    for i in range(n):
        b=y+h*(i+.5)/n
        pts=[(x+w*k/12,b+r.uniform(-.2,.2)*h/n) for k in range(13)]
        line(c,pts,col,r.uniform(2,6),a)
    for i in range(max(1,n//4)):
        a0,b0=x+w*r.uniform(.1,.9),y+h*r.uniform(.2,.8)
        for k in (1,.62,.3):oval(c,a0,b0,h*.13*k,h*.055*k,col,0,a*.8)

def shade(c,x,y,w,h=26,a=.3):oval(c,x,y,w,h,ink,0,a)

def pane(c,x,y,w,h,tod='day'):
    box(c,x-9,y-9,w+18,h+18,cream)
    top,bot={'night':('ffcf6a','ffe7a8'),'dusk':('ffb766','ffe0a0')}.get(tod,('4b6f9e','a8d4dd'))
    grad(c,x,y,w,h,top,bot)
    rect(c,x+w*.5-4,y,8,h,cream);rect(c,x,y+h*.43,w,7,cream)

def home_wall(c,tod,base):
    a,b={'night':('3b3158','5a4470'),'dusk':('e79a5c','f7c27a')}.get(tod,('ffdf9a','ffeec4'))
    grad(c,0,0,2400,base,a,b)
    for x in range(0,2400,300):
        for y in range(-40,int(base),260):
            oval(c,x+(y//260%2)*150+60,y+90,17,17,'e9a24a' if tod!='night' else '6d5684',0,.35)

def giant_window(c,tod,x,y,w,h):
    """window of a giant house: only sky and far hills"""
    box(c,x-46,y-46,w+92,h+92,plum,18,6)
    c.save();c.rectangle(x,y,w,h);c.clip()
    top,bot={'night':('18204d','42528c'),'dusk':('ee7a6a','ffd28a')}.get(tod,('62b5ea','d9f2f7'))
    grad(c,x,y,w,h,top,bot)
    if tod=='night':
        for i in range(26):oval(c,x+i*127%w,y+i*83%int(h*.7),3,3,cream,0)
        oval(c,x+w*.75,y+h*.2,52,52,'fff3c4',0)
    else:oval(c,x+w*.75,y+h*.26,70,70,'fff3b5',0,.9)
    for i,col in enumerate(('7cbf7a','5aa565')):
        poly(c,[(x-20,y+h+9)]+[(x+w*k/10,y+h*(.72+.1*i)+36*sin(k*1.1+i*2)) for k in range(11)]+[(x+w+20,y+h+9)],col if tod!='night' else '2c4a5e',0)
    c.restore()
    rect(c,x+w/2-14,y,28,h,plum)
    box(c,x-80,y+h+30,w+160,44,'8d63a0',10,5)

# ---------- table: the top of the dinner table is a wide wooden square
layout('table',dict(reel=(1010,1118),left=(640,1150),center=(1180,1170),right=(1720,1160),front=(1180,1270)),1040,
       seats=dict(reel=(1010,1100,.34)),zones=[(60,1040,2360,1350)])
@stage('table')
def table(L,o):
    """Dinner table seen by somebody eight centimetres tall."""
    c=L.ctx['mid'];tod=o['tod']
    home_wall(c,tod,960)
    giant_window(c,tod,1560,70,640,560)
    # blurred far cupboard
    for i in range(3):
        box(c,60+430*i,250,400,720,'7f5a92',20,5);box(c,95+430*i,290,330,620,'9672a9',16,4)
        oval(c,390+430*i-(i%2)*250,610,24,24,honey)
    # table: far edge, top, grain
    grad(c,0,930,2400,420,'c98552','e8ab6d')
    box(c,-20,915,2440,34,'f0bd82',4,4)
    grain(c,0,960,2400,380,'9c5a34',8,3,.45)
    for y in (1062,1218):line(c,[(0,y),(2400,y+8)],'8c4e2d',7,.6)
    if o['variant']=='box':return
    # plate rim, a wall of china
    shade(c,1560,1066,720,48)
    oval(c,1560,1010,690,92,'dfe9f2',6);oval(c,1560,996,690,86,'ffffff',4);oval(c,1560,992,560,58,'e6eef7',3)
    for i in range(18):
        t=i*2*pi/18;oval(c,1560+626*cos(t),994+73*sin(t),20,8,cobalt,0)
    if not o['empty']:
        meatball(c,1600,1010,250)
        for i in range(7):oval(c,1240+i*37,1002+i%2*13,26,20,'78b94d',3)
    # glass of milk like a tower
    grad(c,170,210,300,790,'fdfcf6','e4e4f0')
    c.save();c.restore()
    line(c,[(160,120),(176,1000),(464,1000),(480,120)],'b9d5e6',14,.9)
    oval(c,320,210,148,26,'ffffff',3);shade(c,330,1014,190,22)
    for i in range(3):line(c,[(222+i*13,300),(226+i*12,860)],'ffffff',12,.8)

def meatball(c,x,g,r):
    shade(c,x,g+6,r*1.05,30,.35)
    oval(c,x,g-r*.88,r,r*.93,'8d4a2c',6)
    oval(c,x-r*.12,g-r*1.02,r*.8,r*.68,'a85c36',0)
    q=Random(4)
    for i in range(34):
        a,b=q.uniform(0,2*pi),q.uniform(.1,.88)
        oval(c,x+cos(a)*b*r,g-r*.88+sin(a)*b*r*.9,q.uniform(6,20),q.uniform(5,13),('6f3820','c07a48','5fa044')[i%3],0,.8)
    poly(c,[(x-r*.86,g-r*1.2),(x-r*.4,g-r*1.72),(x+r*.4,g-r*1.72),(x+r*.86,g-r*1.2),(x+r*.55,g-r*1.02),(x+r*.32,g-r*.74),(x+r*.08,g-r*1.05),(x-r*.4,g-r*.9)],'d8412f',4)

def reel(c,x,g,h=112,w=150):
    """cotton reel as a chair; seat top = g-h"""
    shade(c,x,g+2,w*.62,14)
    box(c,x-w*.36,g-h+16,w*.72,h-30,cobalt,6,4)
    for i in range(7):line(c,[(x-w*.36,g-h+26+i*(h-46)/6),(x+w*.36,g-h+20+i*(h-46)/6)],'7fa4e6',4)
    for y in (g-h,g-18):box(c,x-w/2,y,w,18,'e0a566',7,4)

def table_live(put,t,tod,v,empty,seat=False):
    if seat:put(1090,lambda c:reel(c,1010,1130))
moves['gi_table']=table_live

# ---------- kitchen: shelf high over a giant room
layout('kitchen',dict(left=(420,1210),center=(1200,1225),right=(1960,1210)),1150,lens=R.Cam(900,1.0,1080),zones=[(0,1140,2400,1330)])
@stage('kitchen')
def kitchen(L,o):
    """Giant kitchen. The hero is a dot on the worktop."""
    c=L.ctx['mid'];tod=o['tod']
    home_wall(c,tod,1150)
    giant_window(c,tod,880,60,620,480)
    for x in (-40,1700):
        box(c,x,20,740,560,'7f5a92',16,5)
        for k in (0,1):
            box(c,x+24+352*k,48,338,504,'9672a9',14,4);oval(c,x+330+90*k,430,20,20,honey)
    box(c,-20,640,2440,30,wood,4,4)
    for i,(x,col) in enumerate(((140,coral),(360,mint),(560,honey),(1830,cobalt),(2060,coral),(2260,mint))):
        box(c,x-76,480,152,160,col,24,5);oval(c,x,484,76,14,cream,3)
        c.save();c.set_line_width(20);K._rgb(c,col);c.arc(x+88,560,36,-1.4,1.4);c.stroke();c.restore()
    for x in range(0,2400,150):
        for y in (690,830,970):box(c,x+4,y+4,142,132,'fdf0d2' if (x//150+y//140)%2 else 'f9ddb0',6,2)
    grad(c,0,1130,2400,220,'d99a62','b97243')
    box(c,-20,1112,2440,40,'f0bd82',6,4);grain(c,0,1160,2400,180,'8c4e2d',6,9,.4)
    # tap, kettle, bread board
    box(c,1060,1040,330,80,'9fb3c4',20,5);line(c,[(1225,1050),(1225,800),(1300,740),(1370,800),(1370,860)],'c9d6e0',40)
    box(c,1850,780,360,340,coral,70,6);line(c,[(1880,800),(1910,650),(2150,650),(2180,800)],ink,22)
    poly(c,[(1850,960),(1730,860),(1762,830),(1850,890)],coral,5);oval(c,2030,780,110,22,'ff9a80',4)
    if not o['empty']:
        box(c,180,1010,420,110,'e2b06f',50,5);poly(c,[(190,1030),(260,930),(520,930),(590,1030)],'eec48b',5)

# ---------- door foot
layout('door',dict(step=(1180,1096),left=(700,1230),right=(1720,1230),front=(1200,1290)),1140,zones=[(80,1140,2360,1350),(930,1060,1480,1110)])
def plank_step(c,x,g,n,w=560,h=9):
    """the lie: n thin planks. top = g-n*h"""
    for i in range(n):
        q=Random(i)
        a=x-w/2+q.uniform(-7,7)
        box(c,a,g-(i+1)*h,w,h+1,('d79a5e','c5854d','e3ad72')[i%3],2,2)
        line(c,[(a+20,g-(i+.5)*h),(a+w-24,g-(i+.45)*h)],'8c4e2d',1.4,.6)
@stage('door')
def door(L,o):
    """Foot of the giant door with the pencil marks."""
    c=L.ctx['mid'];tod=o['tod']
    home_wall(c,tod,1120)
    box(c,120,-80,470,1215,plum,10,6);box(c,1830,-80,470,1215,plum,10,6)      # door frame
    grad(c,560,-20,1290,1140,'b98a5e','cf9f70')
    grain(c,570,0,1270,1110,'8f6240',14,5,.38)
    for y in (-60,560):box(c,660,y,1090,500,'c4946a',14,5)
    rect(c,560,1106,1290,24,'2a2438')                                         # gap under the door
    grad(c,0,1128,2400,222,'8c5a78','b27a8c')
    floor_lines(c,1130,1350,'5e3a58',rows=(1180,1262),a=.5)
def door_live(put,t,tod,v,empty,n=17,marks_n=17,rosie=True,x=1180,top=None):
    """marks at Ben's height on the step. x is the marks' centre, planks under it."""
    def step(c):
        shade(c,x,1244,360,24);plank_step(c,x,1240,n)
        y0=1240-17*9-560 if top is None else top
        for i in range(marks_n):line(c,[(x+150,y0+i*1.5),(x+262,y0+i*1.5-1)],pencil,4)
        if marks_n:label(c,'BEN',x+318,y0+12,38,pencil)
    put(1060,step)
    if rosie:
        def lad(c):
            for i in range(6):
                y=560-i*150;line(c,[(720,y),(900,y-4)],cobalt,15)
                label(c,str(i+1),960,y,72,cobalt)
            label(c,'ROSIE',810,650,64,cobalt)
        put(20,lad)
moves['gi_door']=door_live

# ---------- shelf bedroom: matchbox drawer, books as walls
layout('shelf',dict(mirror=(1330,1165),bed=(620,1175),edge=(2050,1165),center=(1050,1200)),1080,zones=[(60,1080,2340,1290)],seats=dict(bed=(620,1130,.36)))
@stage('shelf')
def shelf(L,o):
    """Ben's room: one shelf between giant books."""
    c=L.ctx['mid'];tod=o['tod']
    home_wall(c,tod,1100);rect(c,0,0,2400,1100,plum,.45)
    for i,(x,w,h,col,tx) in enumerate(((-30,190,990,coral,'HOW TO BE TALL'),(165,160,900,cobalt,'TREES'),(1790,170,940,mint,'CLOUDS'),(1965,205,1010,honey,'COOK BIG'),(2175,250,960,coral,'BABIES'))):
        box(c,x,1090-h,w,h,col,12,6);rect(c,x+12,1090-h+60,w-24,16,cream);rect(c,x+12,1010,w-24,16,cream)
        c.save();c.translate(x+w/2,1090-h*.5);c.rotate(-pi/2);label(c,tx,0,0,72,cream);c.restore()
    grad(c,0,1080,2400,220,'d99a62','c07a48');grain(c,0,1090,2400,190,'8c4e2d',5,2,.4)
    box(c,-20,1284,2440,80,'a9683d',6,5)
    # matchbox bed
    box(c,380,985,540,170,'f1d9a8',8,5);box(c,380,1056,540,100,coral,8,5);label(c,'MATCHES',650,1106,62,cream)
    box(c,392,936,150,74,'ffffff',30,4);box(c,520,948,390,72,'7fa4e6',26,4)
    # stamp poster, button lamp, thimble with flower
    box(c,1010,520,230,290,cream,4,4)
    for i in range(12):oval(c,1010+i*21,520,8,8,plum,0);oval(c,1010+i*21,810,8,8,plum,0)
    grad(c,1034,546,182,206,'62b5ea','fff0c4');poly(c,[(1040,750),(1120,620),(1210,750)],'5aa565',2);label(c,'POST',1125,776,34,ink)
    wall_watch(c,1500,560,170)
    box(c,1610,1010,90,100,'c9d6e0',14,4);line(c,[(1655,1010),(1650,860)],'4c9c50',9);oval(c,1650,840,44,44,honey,4);oval(c,1650,840,18,18,'8d4a2c',0)
def wall_watch(c,x,y,r):
    for d in (-1,1):box(c,x-r*.42,y+(r*.8 if d>0 else -r*1.75),r*.84,r*.95,'8d4a2c',12,5)
    oval(c,x,y,r,r,'c9a24a',6);oval(c,x,y,r*.84,r*.84,cream,4)
    for i in range(12):
        t=i*pi/6;line(c,[(x+k*r*sin(t),y-k*r*cos(t)) for k in (.64,.76)],ink,7)
    line(c,[(x,y),(x+r*.4*sin(5*pi/6),y-r*.4*cos(5*pi/6))],ink,13);line(c,[(x,y),(x,y-r*.62)],ink,9);oval(c,x,y,10,10,coral)

# ---------- hill with the little town far below
layout('hill',dict(left=(560,1140),center=(1180,1150),right=(1800,1140)),1020)
def tiny_town(c,x,y,k=1,lit=False):
    q=Random(8)
    for i in range(46):
        a=x+q.uniform(-300,300)*k;b=y+q.uniform(-34,34)*k;w=q.uniform(18,30)*k
        rect(c,a,b-w*.8,w,w*.8,('fffaf0','f6e3c8','dfe9f2')[i%3]);poly(c,[(a-3,b-w*.8),(a+w/2,b-w*1.35),(a+w+3,b-w*.8)],(coral,cobalt,'d95f4c')[i%3],1)
        if lit:rect(c,a+w*.35,b-w*.5,w*.3,w*.3,'ffd85e')
    rect(c,x-10*k,y-86*k,20*k,80*k,'fffaf0');poly(c,[(x-14*k,y-86*k),(x,y-134*k),(x+14*k,y-86*k)],cobalt,1)
@stage('hill')
def hill(L,o):
    """Meadow hill over the valley."""
    c=L.ctx['mid'];tod=o['tod'];n=tod=='night'
    R.hsky(c,tod,640,sun=(1930,250,80))
    for i,cols in enumerate((('a9d6b0','8cc79b'),('8fcb86','74b873'),('78bf66','5da955'))):
        y=600+i*88
        pts=[(x*120-60,y+46*sin(x*.43+i*1.9)) for x in range(23)]
        c.save();c.move_to(-60,1360)
        for p in pts:c.line_to(*p)
        c.line_to(2600,1360);c.close_path();c.clip();grad(c,-60,y-60,2700,500,*cols);c.restore()
    line(c,[(1500,870),(1330,800),(1490,745),(1300,700)],'8fd4ee',26,.95)
    tiny_town(c,1180,800,1.1,tod!='day')
    c.save();c.move_to(-60,1360)
    for x in range(23):c.line_to(x*120-60,960-60*sin(x*.145))
    c.line_to(2600,1360);c.close_path();c.clip();grad(c,0,890,2400,460,'86cc5c','4f9d44');c.restore()
    grass_tufts(c,0,2400,1000,1340,120,3,'3f8a3c',(18,40))
    if not o['empty']:
        for i in range(24):
            x,y=(i*397)%2400,1010+(i*131)%320
            oval(c,x,y,9,8,(cream,honey,coral)[i%3],2);oval(c,x,y,3,3,honey,0)
    if n:rect(c,0,0,2400,1350,'16204f',.42)
