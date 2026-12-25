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
    # easter egg: the jam jar nobody is allowed to open easily (our strong mom film)
    box(c,1650,506,104,134,'c8324a',18,5);box(c,1642,484,120,34,honey,8,4);box(c,1660,548,84,52,cream,4,3);label(c,'JAM',1702,575,34,ink)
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
    for i,(x,w,h,col,tx) in enumerate(((-30,190,990,coral,'HOW TO BE TALL'),(165,160,900,cobalt,'SAY NO 638x'),(1790,170,940,mint,"FLY (DON'T LOOK)"),(1965,205,1010,honey,'COOK BIG'),(2175,250,960,coral,'BABIES'))):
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
    if n:
        rect(c,0,0,2400,1350,'16204f',.30);q=Random(5)
        for i in range(34):
            a,b=1180+q.uniform(-310,310),795+q.uniform(-34,34);oval(c,a,b,4,4,'ffe08a',0);halo(c,a,b,26,26,'ffd06a',.35)

# ---------- normal people's scale kitchen of the giants: used when Mom and Dad are alone
layout('home',dict(left=(520,1190),center=(1200,1190),right=(1880,1190),stand=(2060,1130)),1040,
       seats={k:(x,1080,.30) for k,x in zip(('left','middle','right'),(800,1200,1600))},zones=[(0,1040,2400,1090),(0,1090,560,1350),(1840,1090,2400,1350)])
@stage('home')
def home(L,o):
    """The giants' kitchen at their own scale: a warm small room."""
    c=L.ctx['mid'];tod=o['tod']
    home_wall(c,tod,900)
    if o['variant'] in (None,'','bare'):giant_window(c,tod,900,120,600,430)
    for x in (60,1720):
        box(c,x,150,600,330,'7f5a92',12,5)
        for k in (0,1):box(c,x+18+286*k,170,272,290,'9672a9',10,3);oval(c,x+262+74*k,390,12,12,honey)
        box(c,x,640,600,270,'7f5a92',12,5)
        for k in (0,1,2):box(c,x+16+194*k,664,182,226,'9672a9',10,3)
        box(c,x-14,618,628,30,'f0bd82',5,3)
    for i,col in enumerate((coral,mint,honey)):box(c,160+130*i,548,84,70,col,12,3)
    plant(c,2130,618,.9)
    grad(c,0,900,2400,450,'a8708e','d3a0a8');rect(c,0,888,2400,18,plum);floor_lines(c,900,1350,'7a4a68',a=.5)
    for x in (800,1200,1600) if o['variant']!='bare' else ():
        box(c,x-84,770,168,130,coral,18,4)
        for a in (x-72,x+56):box(c,a,790,16,300,wood,3,2)
        box(c,x-92,984,184,22,wood,6,3)
    if o['variant']=='bare':return                          # no table: a close-up brings its own
    f=L.front(1215)
    for x in (560,1790):box(f,x,1000,50,235,wood,4,3)
    box(f,500,960,1400,44,'e3a066',12,4);grain(f,510,964,1380,36,'9c5a34',3,1,.4)
    line(c,[(1200,0),(1200,170)],ink,6);poly(c,[(1070,290),(1150,170),(1250,170),(1330,290)],honey,5);oval(c,1200,292,40,18,'fff8d8',2)
    if tod=='night':L.lights.append(('mid',1200,420,760,'ffc668',.55))
def season(c,k):
    """what Mom sees through the window: 0 winter 1 spring 2 summer 3 autumn, night"""
    x,y,w,h=900,120,600,430
    box(c,x-46,y-46,w+92,h+92,plum,18,6)
    c.save();c.rectangle(x,y,w,h);c.clip();grad(c,x,y,w,h,'18204d','42528c')
    oval(c,x+w*.78,y+h*.22,40,40,'fff3c4',0)
    poly(c,[(x,y+h)]+[(x+w*i/10,y+h*.74+22*sin(i*1.1)) for i in range(11)]+[(x+w,y+h)],('dfe8f5','4f7f5a','3b6f4c','8a6a44')[k],0)
    line(c,[(x+150,y+h),(x+156,y+190)],'3a2a34',24)
    for i in range(16):
        q=Random(i);a,b=x+150+q.uniform(-110,110),y+150+q.uniform(-80,70)
        if k:oval(c,a,b,44,36,('','f3b1cf','5aa565','e88b3a')[k],0,.9)
        else:line(c,[(x+156,y+230),(a,b)],'3a2a34',6)
    q=Random(9)
    for i in range(30 if k in (0,3) else 0):oval(c,x+q.uniform(0,w),y+q.uniform(0,h),6,6 if k==0 else 4,'ffffff' if k==0 else 'e88b3a',0)
    c.restore();rect(c,x+w/2-14,y,28,h,plum);box(c,x-80,y+h+30,w+160,44,'8d63a0',10,5)

# ---------- the town
def broken_pane(c,x,y,w,h):
    box(c,x-9,y-9,w+18,h+18,cream);rect(c,x,y,w,h,'2b2b45')
    for a,b,d,e in ((0,0,.42,.30),(1,0,.55,.42),(0,1,.36,.66),(1,1,.62,.78)):poly(c,[(x+w*a,y+h*b),(x+w*d,y+h*b),(x+w*(a+d)/2,y+h*(b+e)/2),(x+w*a,y+h*e)],'a8d4dd',1.5)
    rect(c,x+w*.5-4,y,8,h,cream);rect(c,x,y+h*.43,w,7,cream)
def house(c,x,g,w,h,col='fffaf0',roof=coral,tod='day',shut=0,seed=0,door=True,broken=False):
    rect(c,x-6,g-6,w+12,12,ink,.25)
    box(c,x,g-h,w,h,col,3,4);rect(c,x+w*.8,g-h+3,w*.2-3,h-6,'7d86a8',.22)
    poly(c,[(x-26,g-h+6),(x+w*.16,g-h-w*.42),(x+w*.84,g-h-w*.42),(x+w+26,g-h+6)],roof,4)
    for i in range(1,4):line(c,[(x-26+i*w*.045,g-h+6-i*w*.1),(x+w+26-i*w*.045,g-h+6-i*w*.1)],ink,2,.3)
    box(c,x+w*.68,g-h-w*.52,w*.1,w*.24,'c9876a',3,3)
    n=2 if w<330 else 3;m=max(1,int(h//230))
    for r in range(m):
        for i in range(n):
            if door and r==m-1 and i==n//2:continue
            a=x+w*(i+.5)/n-34;b=g-h+42+r*200
            broken_pane(c,a,b,68,92) if broken else pane(c,a,b,68,92,tod)
            for d in (-1,1):
                sx=a+(34+d*(56-39*shut))-17
                box(c,sx,b-6,34,104,cobalt if seed%2 else '4f9c86',4,2)
                for k in range(5):line(c,[(sx+5,b+8+k*19),(sx+29,b+8+k*19)],ink,1.5,.4)
    if door:
        a=x+w*(n//2+.5)/n
        box(c,a-50,g-172,100,172,cream,5,3);box(c,a-41,g-162,82,162,('d9603f',cobalt,'4f9c86')[seed%3],5,3);oval(c,a+27,g-80,6,6,honey)

def church(c,x,g,h,roof=0,arrow=True):
    """body left, tower right; roof=lift of the nave roof in px"""
    w=h*.62
    box(c,x-w,g-h*.42,w,h*.42,'fffaf0',4,4)
    for i in range(3):
        a=x-w+w*(i+.5)/3;oval(c,a,g-h*.27,h*.045,h*.06,'4b6f9e',3);rect(c,a-h*.045,g-h*.27,h*.09,h*.15,'4b6f9e')
    if roof>4:rect(c,x-w+6,g-h*.42-2,w-12,10,ink)
    poly(c,[(x-w-22,g-h*.41-roof),(x-w+w*.14,g-h*.62-roof),(x-4,g-h*.62-roof),(x+4,g-h*.41-roof)],coral,4)
    box(c,x,g-h*.74,h*.2,h*.74,'fffdf6',4,4)
    oval(c,x+h*.1,g-h*.6,h*.055,h*.055,cream,4);line(c,[(x+h*.1,g-h*.6),(x+h*.1,g-h*.64)],ink,4);line(c,[(x+h*.1,g-h*.6),(x+h*.125,g-h*.585)],ink,4)
    poly(c,[(x-14,g-h*.73),(x+h*.1,g-h*.98),(x+h*.2+14,g-h*.73)],cobalt,4)
    if arrow:gold_arrow(c,x+h*.1,g-h*.98,h/900)
def gold_arrow(c,x,y,k=1,ang=0):
    """weather arrow; (x,y) = foot of its pole"""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(k,k)
    line(c,[(0,0),(0,-96)],'b8801f',11);line(c,[(-92,-70),(84,-70)],'b8801f',17);line(c,[(-92,-70),(84,-70)],'ffd24a',10)
    poly(c,[(70,-98),(128,-70),(70,-42)],'ffd24a',4)
    for d in (-1,1):poly(c,[(-112,-70+d*30),(-62,-70+d*4),(-40,-70+d*4),(-86,-70+d*30)],'ffd24a',3)
    oval(c,0,-100,10,10,'ffd24a',3);c.restore()

def cobbles(c,g,tod):
    a,b=('f1dfbd','d9b98f')
    grad(c,0,g,2400,1350-g,a,b)
    q=Random(5)
    for i in range(95):
        y=g+18+(1350-g)*(i/95)**1.25;x=q.uniform(-20,2400);w=18+44*(y-g)/(1351-g)
        oval(c,x,y,w,w*.27,'b99168',0,.22)
def far_hills(c,g,tod):
    for i,col in enumerate(('a6d3ae','83c37c')):
        poly(c,[(-60,g+30)]+[(x*150-60,g-190+i*80+44*sin(x*.6+2*i)) for x in range(18)]+[(2500,g+30)],col,0)

street=dict(left=(560,1190),center=(1200,1200),right=(1840,1190),omar=(1420,1190),front=(1200,1290))
for v in ('','+edge','+fence','+bare','+smash'):layout('town'+v,street,1085)
for v in ('+river','+riverx'):layout('town'+v,dict(left=(420,1235),center=(1180,1240),right=(1900,1235),wade=(1200,1120)),1090)
for v in ('+high','+highx'):layout('town'+v,dict(left=(560,1300),center=(1200,1300),right=(1840,1300)),1200,lens=R.Cam(700,6,1080))
@stage('town')
def town(L,o):
    """White town with cobalt and coral roofs."""
    c=L.ctx['mid'];tod=o['tod'];v=o['variant'];br=v in ('smash','riverx','highx');bare=v in ('bare','smash');v={'smash':'','bare':'','riverx':'river','highx':'high'}.get(v,v);sky={'night':'night','dusk':'dusk'}.get(tod,'day')
    R.hsky(c,tod,900,sun=(1980,200,80));far_hills(c,1062 if v!='river' else 850,tod)
    if v=='high':                                              # over the roofs: a giant stands behind them
        for i in range(9):house(c,-90+i*290,1230+(i%3)*26,250,250+i%4*40,('fffaf0','f8e6cc','e6eef8')[i%3],(coral,cobalt,'d95f4c')[i%3],tod,broken=br,seed=i,door=False)
        for i in range(5):tree_round(c,170+i*530,1330,.8,i)
        cobble_y=1270;cobbles(c,cobble_y,tod)
    elif v=='river':
        for i in range(7):house(c,-60+i*372,880,300,250+i%3*50,('fffaf0','f8e6cc','e6eef8')[i%3],(coral,cobalt,'d95f4c')[i%3],tod,broken=br,seed=i)
        box(c,-20,872,2440,56,'d8c3a0',4,4)
        for i in range(17):rect(c,i*150,876,4,48,'a98a62',.6)
        grad(c,0,928,2400,250,'4aa8d8','9adcf0')
        for i in range(42):
            x,y=(i*331)%2400,945+(i*57)%200;line(c,[(x,y),(x+50+i%3*30,y)],'e6fbff',5,.6)
        box(c,-20,1170,2440,40,'e3d0ae',4,4);cobbles(c,1206,tod)
    else:
        if v=='edge':
            for i,(x,w,h) in enumerate(((-120,330,380),(230,300,300),(1880,300,310),(2200,330,390))):house(c,x,1090,w,h,('fffaf0','f8e6cc','e6eef8')[i%3],(coral,cobalt)[i%2],tod,broken=br,seed=i)
            poly(c,[(520,1100),(1890,1100),(1600,930),(860,930)],'7fc46a',0)
        else:
            for i,(x,w,h) in enumerate(((-150,340,430),(210,300,350),(1250,320,360),(1590,330,440),(1960,290,350),(2270,300,420))):house(c,x,1090,w,h,('fffaf0','f8e6cc','e6eef8')[i%3],(coral,cobalt,'d95f4c')[i%3],tod,broken=br,seed=i)
            church(c,860,1086,700,arrow=not bare)
            tree_round(c,1130,1092,1.15,3)
        cobbles(c,1088,tod)
        for x in (560,1880) if v!='edge' else (560,1840):
            box(c,x-9,820,18,300,ink,4,2);box(c,x-30,752,60,76,'ffe08a' if tod!='day' else 'dfe9f2',10,4);poly(c,[(x-38,752),(x,716),(x+38,752)],ink,2)
            if tod!='day':halo(c,x,790,190,190,'ffd06a',.5)
    # easter egg: the pigeon that is in every film
    if v not in ('edge','high','river') and tod!='night':oval(c,1880,696,34,22,'8f9bb5',3);oval(c,1908,672,15,15,'8f9bb5',3);poly(c,[(1920,670),(1936,676),(1920,680)],honey,2);oval(c,1912,669,3,3,ink,0);poly(c,[(1850,694),(1818,706),(1852,708)],'6f7b98',2)
    if tod=='night':
        L.lights.append(('mid',560,800,500,'ffc668',.4));L.lights.append(('mid',1880,800,500,'ffc668',.4))
def fence(c,x,g,n=9,done=5):
    for y in (g-150,g-66):rect(c,x-10,y,n*62+10,16,'fbfbf4' if done>=n else 'cda06a')
    for i in range(n):
        a=x+i*62;poly(c,[(a,g),(a,g-190),(a+22,g-216),(a+44,g-190),(a+44,g)],'fffef8' if i<done else 'cda06a',3)
def flood(c,y,t=0,a=.88):
    """rising water in a street"""
    c.save();c.move_to(-10,1360)
    for i in range(69):c.line_to(i*40-10,y+9*sin(i*.7+t*3)+5*sin(i*1.9-t*2))
    c.line_to(2710,1360);c.close_path();K._rgb(c,'4fb4e0',a);c.fill();c.restore()
    line(c,[(i*40-10,y+9*sin(i*.7+t*3)+5*sin(i*1.9-t*2)) for i in range(69)],'effcff',10,.9)
    for i in range(22):
        x,b=(i*397+40*t)%2400,y+40+(i*61)%200;line(c,[(x,b),(x+70,b)],'d9f6ff',5,.5)
def town_live(put,t,tod,v,empty,painted=None,water=None,nave=0):
    if v=='fence' or painted is not None:put(1130,lambda c:fence(c,1500,1140,11,5 if painted is None else painted))
    if water is not None:put(1240,lambda c:flood(c,water,t))
moves['gi_town']=town_live

# ---------- Omar's house
layout('omar',dict(door=(1950,1160),left=(420,1200),center=(1150,1240),right=(1700,1200),piano=(560,1130)),1020,
       seats={k:(x,1080,.30) for k,x in zip(('left','middle','right'),(860,1160,1460))},zones=[(0,1010,2400,1095),(0,1095,640,1350),(1690,1095,2400,1350),(0,1250,2400,1350)])
@stage('omar')
def omar(L,o):
    """Omar's small kitchen: everything has the right size."""
    c=L.ctx['mid'];tod=o['tod'];n=tod=='night'
    grad(c,0,0,2400,900,*(('2c4a6b','44688a') if n else ('d5eef0','eef8ee')))
    for x in range(0,2400,120):rect(c,x,0,46,900,'ffffff' if not n else '5c80a0',.35)
    rect(c,0,872,2400,34,'fffdf4');grad(c,0,904,2400,450,*(('7a5a50','9a7460') if n else ('d99e6a','f0c48e')));floor_lines(c,904,1350,'9c5a34',a=.5)
    pane(c,1000,220,420,330,'day')
    # easter egg: a medal for the last place
    poly(c,[(1610,330),(1640,330),(1668,420),(1650,424)],cobalt,2);poly(c,[(1694,330),(1664,330),(1638,420),(1656,424)],coral,2);oval(c,1652,456,40,40,honey,4);label(c,'LAST',1652,458,26,ink)
    if n:rect(c,1000,220,420,330,'172050',.75);oval(c,1320,300,34,34,'fff3c4',0)
    for d,x in ((-1,936),(1,1384)):poly(c,[(x,190),(x+100,190),(x+100-18*d,560),(x,580)],honey,4)
    box(c,1810,300,300,580,'fffdf4',6,4);box(c,1830,320,260,562,'e8c79a',6,4);box(c,1862,356,196,200,'d9b080',6,3);box(c,1862,600,196,240,'d9b080',6,3);oval(c,1860,590,13,13,honey)
    if o['variant']=='clear':
        box(c,620,640,300,26,wood,4,3);box(c,620,470,300,26,wood,4,3);plant(c,240,904,1.5)
        poly(c,[(520,1330),(700,1010),(1640,1010),(1820,1330)],'8fd0b4',5);poly(c,[(600,1296),(750,1036),(1590,1036),(1740,1296)],'b9e4cf',0)
    elif o['variant']!='bed':
        box(c,620,640,300,26,wood,4,3);box(c,620,470,300,26,wood,4,3)
        for x in (860,1160,1460):
            box(c,x-78,776,156,120,'4f9c86',16,4)
            for a in (x-66,x+50):box(c,a,790,16,300,wood,3,2)
            box(c,x-88,984,176,22,wood,6,3)
        f=L.front(1215)
        for x in (660,1620):box(f,x,1000,44,230,wood,4,3)
        box(f,600,960,1120,40,'f3c488',12,4)
        for x,col in ((760,coral),(1100,cobalt),(1560,honey)):box(f,x,912,58,48,col,10,3)
    else:
        box(c,420,560,60,500,wood,8,4);box(c,1500,690,56,370,wood,8,4);box(c,440,860,1080,150,'fffdf4',22,4);box(c,770,836,750,190,'8fb7e8',26,4);box(c,480,800,260,100,'ffffff',34,4)
        for i in range(6):rect(c,790+i*122,842,54,178,'ffffff',.35)
    if n:L.lights.append(('mid',1210,380,620,'9fc4ff',.25))
def omar_live(put,t,tod,v,empty,jump=0,marks_n=0,ben=False):
    if v!='bed':
        def cups(c):
            for i,(x,y) in enumerate(((650,640),(720,640),(800,640),(660,470),(750,470),(840,470))):
                col=(coral,honey,"e6eef8",mint,plum,coral)[i];b=y-abs(sin(t*19+i*1.3))*46*jump
                box(c,x,b-54,52,54,col,8,3);c.save();c.set_line_width(8);K._rgb(c,col);c.arc(x+56,b-28,13,-1.4,1.4);c.stroke();c.restore()
        put(20,cups)
    def door_marks(c):
        for i in range(8):line(c,[(2046,640-i*32),(2084,639-i*32)],'4f9c86',5)
        label(c,'OMAR',2015,690,28,'4f9c86')
        if ben:line(c,[(1960,352),(2030,351)],pencil,7);label(c,'BEN',1925,352,30,pencil)
    put(21,door_marks)
moves['gi_omar']=omar_live

# ---------- football field, box
layout('field',dict(ball=(700,1190),left=(480,1190),center=(1200,1190),goal=(1900,1110)),1000)
@stage('field')
def field(L,o):
    """Village football field."""
    c=L.ctx['mid'];tod=o['tod']
    R.hsky(c,tod,820,sun=(420,210,78));far_hills(c,860,tod)
    for i in range(5):house(c,80+i*250,850,150,120,'fffaf0',(coral,cobalt)[i%2],tod,seed=i,door=False)
    hedge(c,0,2400,880,70)
    for i in range(6):
        y0,y1=(880+ (i*i)*13,880+((i+1)**2)*13);rect(c,0,y0,2400,y1-y0+1,('7cc85c','69b84f')[i%2])
    line(c,[(0,1290),(2400,1290)],cream,12,.9)
    for a,b in ((1690,690),(2210,690)):line(c,[(a,1100),(a,b)],'ffffff',20)
    line(c,[(1682,690),(2218,690)],'ffffff',20)
    for i in range(11):line(c,[(1700+i*50,700),(1740+i*44,1060)],'ffffff',3,.6)
    for i in range(8):line(c,[(1700,710+i*48),(2200,710+i*48)],'ffffff',3,.6)
layout('box',dict(left=(660,1170),center=(1200,1180),right=(1740,1170)),1050)
@stage('box')
def lunch(L,o):
    """Inside the open lunchbox: tiny cubes of sandwich like a little city."""
    c=L.ctx['mid']
    grad(c,0,0,2400,560,'141b45','3a4683')
    for i in range(70):oval(c,(i*397)%2400,(i*89)%430,3,3,cream,0,.8)
    box(c,-60,430,2520,560,'c9372f',30,8);box(c,-20,480,2440,500,'a82a28',20,4)
    grad(c,0,930,2400,420,'f3e8d4','cbb596')
    cubes(c,range(8))
    L.lights.append(('mid',1200,900,900,'ffbf5e',.5))
def cube(c,x,y,s,seed=0):
    """one tiny sandwich cube, bottom centre"""
    h=s*.9
    for a,b,col in ((0,.36,'e9b878'),(.36,.5,'7cc04f'),(.5,.64,'e8574a'),(.64,1,'f3cd92')):box(c,x-s/2,y-h*b,s,h*(b-a)+1,col,s*.05,2)
    poly(c,[(x-s/2,y-h),(x-s*.34,y-h*1.22),(x+s*.62,y-h*1.22),(x+s/2,y-h)],'fae0b0',2)
    poly(c,[(x+s/2,y-h),(x+s*.62,y-h*1.22),(x+s*.62,y-h*.22),(x+s/2,y)],'b9834c',2)
def cubes(c,rows):
    for r in rows:
        s=46+r*13;y=975+r*r*4.1+r*16;gap=s*1.36;n=int(2500/gap)+2
        for i in range(n):
            x=i*gap-(r%2)*gap*.5
            if 2<=r and abs(x-1200)<620+0*r and r>3:continue
            cube(c,x,y,s,i)
