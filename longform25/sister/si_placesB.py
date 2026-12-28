"""Port Gladys. Import before resolving stages. Queue live(scene) once."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import SL,K
import la_nature as N
import la_props as P
from la_core import box,rect,line,poly,halo,oval,grad,label,plant
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,berry,green='32334d','fff3d5','ffc553','b74657','157174'
actions={}
def stage(name,points,zones,views,chair=None,cam=R.Cam(405,2.55,1120)):
    key='si_'+name
    def register(fn):
        floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
        seats={'chair':(*cam.world(*chair),'front',.30)} if chair else {}
        R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},floors,[],seats,framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info=name)
        def draw(L,o):
            c=L.ctx['mid']
            tod=o['tod']
            fn(c,tod,o['variant'])
            if chair:
                with cam.on(): P.chair(c,*cam.world(*chair),col='d88655',wd=.55)
            if tod in ('night','red','storm','dusk','sunrise'):
                rect(c,0,0,2400,1350,*dict(night=('101743',.48),red=('291832',.38),storm=('48476a',.27),dusk=('fa7446',.17),sunrise=('ffbeda',.09))[tod])
        return fn
    return register

def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**opts)

def patch(c,p,col,a=1):
    poly(c,p,col,0,a,False)

def dot(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)

from si_town import bay,house,sky,GAP
@stage('garden',dict(hero=(576,855),friend=(1845,855),run=(140,855),land=(1745,855),back=(2115,855),short=(1620,1140)),
       [(10,836,640,875),(1680,836,2390,875),(705,1120,1660,1205)],
       dict(gap=(1200,675,2400),low=(1830,832,1140),miss=(1580,1015,860),medium=(650,664,1240),close=(570,620,650)),
       cam=R.Cam(200,3.35,1170))
def garden(c,tod,v):
    c.save(); c.translate(-360,0); c.scale(1.16,1); bay(c,tod,450); c.restore()
    grad(c,0,925,2400,425,'6ab575','c6df70')
    for x in range(0,2400,62):
        box(c,x,729,60,235,'ffd99e',12)
        dot(c,x+30,785,5,berry)
    for i in Random(31).sample(range(55),55):
        x=630+i*20
        dot(c,x,964,53+32*sin(i*.35),['338368','509955','84b953'][i%3])
        dot(c,x,945+26*sin(i),9,'fff3ba')
    for x in range(0,630,65): box(c,x,880,65,480,'ba6646',1)
    box(c,68,987,459,392,'764451')
    line(c,[(90,1340),(497,1012),(90,1012),(497,1340)],'efab69',25)
    box(c,-20,855,660,59,green)
    for x in range(0,640,64): box(c,x,855,62,38,'52b4ae',12)
    house(c,2050,40,570,960)
    for i in range(5): box(c,1680-i*4,855+i*103,750,103,'df8c81',2)
    box(c,1680,855,740,42,cream)
    plant(c,2220,855,1.2)
    oval(c,1150,1280,529,58,green,0,.38,False)

def cushions(put,t,tod,v,squash=0,wind=1):
    def draw(c):
        for i in range(3):
            x=679+i*324
            y=1140+(65*squash if i==2 else 0)
            box(c,x,y,346,1290-y,['e57483','feac40','ed748e'][i],42,6)
            box(c,x+12,y+10,321,1269-y,'ffcd87',30,3)
            for j in range(3): dot(c,x+82+j*90,(y+1270)/2,9,berry)
        for i in range(7):
            x=1580+i*18
            line(c,[(x,1078),(x+wind*8*sin(t*4+i),1091)],cream,5)
    put(10,draw)
actions['si_garden']=cushions




DECK=[390,1200,2010]
@stage('harbour',dict(hero=(842,1170),friend=(1370,1170),left=(112,1170),right=(2270,1170),
    **{'deck'+str(i):(x,894) for i,x in enumerate(DECK)}),
    [(10,1110,2390,1335)]+[(x-295,883,x+295,905) for x in DECK],
    dict(low=(1120,888,1630),boats=(1200,735,2180),lift=(1200,640,2270)))
def harbour(c,tod,v):
    bay(c,tod,490)
    grad(c,0,1060,2400,290,'343044','595368')
    r=Random(4)
    for _ in range(490):
        x,y=r.randrange(2400),r.randrange(1070,1350)
        oval(c,x,y,r.uniform(2,11),3,r.choice(['86798b','302f41','988b87']),0,.65,False)

def fleet(put,t,tod,v,wave=1,glow=None):
    hot=tod in ('red','night') if glow is None else glow
    def draw(c):
        if hot:
            halo(c,1350,604,1700,640,'ff6028',.7*hot)
        for i in range(66):
            x=(i*281+wave*16*sin(i+t*5))%2400
            y=610+i*71%260
            line(c,[(x,y),(x+76,y)],'ffb158' if hot else cream,5,.6)
        for i,X in enumerate(DECK):
            c.save(); c.translate(X,894)
            col=[berry,green,'435993'][i]
            poly(c,[(-340,0),(-220,-40),(230,-40),(359,0)],'764747')
            poly(c,[(-389,-32),(-257,6),(265,6),(382,-41),(302,140),(230,161),(-226,161),(-312,114)],col,6)
            line(c,[(-374,-5),(-260,28),(266,28),(363,-8)],cream,23)
            line(c,[(-300,112),(-228,135),(240,135),(307,109)],gold,8)
            for x in (-195,0,195):
                dot(c,x,81,36,ink); dot(c,x,81,27,cream); dot(c,x,81,18,ink)
            if hot: halo(c,0,155,435,148,'ff6924',.46*hot)
            c.restore()
        for i in range(82):
            x=i*30
            oval(c,x,1061+wave*6*sin(i*.55+t*3),27,8,'fff0c9',0,.58,False)
    put(10,draw)
actions['si_harbour']=fleet


ROOMS=dict(hall='upstairs_hall',ben='bedroom',rosie='kids_room',kitchen='kitchen')
for suffix,src in [('', 'upstairs_hall')]+[('+'+k,v) for k,v in ROOMS.items()]:
    dst='si_home'+suffix
    for table in (S.MARKS,S.WALK,R.CAMS,R.FLOORS,R.BLOCKS):
        table[dst]=table[src]
    R.FRAMES[dst]=dict(R.FRAMES[src],low=(1200,925,1500))
R.FRAMES["si_home+hall"]["moon"]=(1100,615,590)
R.MODULE['si_home']=__file__
R.ENGINE_SETS.add('si_home')
@S.stage('si_home',native=True,info='Port Gladys family house')
def home(L,o):
    S.DRAW[ROOMS[o['variant'] or 'hall']](L,dict(o,variant=''))

WINDOWS={'ben':(805,470,240,250),'rosie':(646,446,282,248),'kitchen':(768,616,312,204)}
def indoors(put,t,tod,v,lamp=1,peas=True):
    def wash(c):
        if v in ("","hall") and tod=="night":
            rect(c,0,0,2400,1350,"181843",.34)
            c.save(); c.rectangle(1026,479,148,256); c.clip()
            grad(c,1026,479,148,256,"101631","606fa5")
            dot(c,1064,537,22,cream)
            from si_town import cone
            cone(c,1127,629,143,109)
            halo(c,1127,628,57,48,"ff6133",.42+.12*sin(t*4))
            line(c,[(1100,479),(1100,735)],cream,5)
            line(c,[(1026,605),(1174,605)],cream,5)
            c.restore()
            halo(c,1172,827,354,365,"ffc65b",lamp*.55)
        if v in WINDOWS:
            from si_town import cone,house
            X,Y,W,H=WINDOWS[v]
            late=tod=='night'
            c.save(); c.rectangle(X,Y,W,H); c.clip()
            grad(c,X,Y,W,H,*{'night':('101631','4d5b90'),'dusk':('7a4f86','ff9f7d'),'sunrise':('8fa6d8','ffc6a0'),'storm':('64727f','a7aeb0')}.get(tod,('3f8fdc','bfe3f4')))
            rect(c,X,Y+H*.62,W,H*.4,'28476f' if late else '4f7ba0' if tod=='dusk' else '58b4cf')
            for i in range(5):line(c,[(X+W*(.55+.09*i),Y+H*(.7+.05*(i%3))),(X+W*(.61+.09*i),Y+H*(.7+.05*(i%3)))],'fff4d2',2,.6)
            cone(c,X+W*.34,Y+H*.24,W*.74,H*.5)
            for i in range(5):house(c,X-6+i*W*.17,Y+H*(.66+.05*((i*3)%4)),W*.19,H*.5,i,late)
            line(c,[(X+W/2,Y),(X+W/2,Y+H)],cream,8)
            line(c,[(X,Y+H*.48),(X+W,Y+H*.48)],cream,7)
            c.restore()
        x,y={'ben':(1200,780),'rosie':(1570,720),'kitchen':(1660,690)}.get(v,(1170,845))
        halo(c,x,y,550,550,'ffbb69',lamp*(.21+.018*sin(t*3)))
        for j in range(24):
            dot(c,x+350*sin(j*27+t*.18),y+310*cos(j*7+t*.25),3,cream,lamp*.48)
    put(5,wash)
    if v=='kitchen' and peas:
        def dish(c):
            oval(c,1785,932,88,23,cream)
            for j in range(18):
                dot(c,1785+53*sin(j*3.7),924+10*cos(j),10,'7bbc39')
        put(1300,dish)
actions['si_home']=indoors

def aisle(c,y=935):
    grad(c,0,y,2400,1350-y,'788ca7','d0e6eb')
    for x in range(-900,3600,290):
        line(c,[(x,y),(x+(x-1200)*.89,1350)],cream,4,.4)
    for b in (y+52,y+142,y+302): line(c,[(0,b),(2400,b)],cream,4,.4)

WALK=[(80,1050,2320,1330)]
PAIR=dict(hero=(830,1170),friend=(1570,1170),left=(165,1170),right=(2220,1170))
@stage('museum',PAIR,WALK,dict(low=(1120,835,1680),dates=(1800,407,1160),fossil=(715,495,1430)))
def museum(c,tod,v):
    grad(c,0,0,2400,950,'263662','83c4ce')
    for x in range(0,2400,300):
        box(c,x,0,290,918,'abecff',0,2,.14)
        box(c,x+66,45,164,24,cream)
        halo(c,x+144,91,224,357,'afffff',.46)
    aisle(c)
    box(c,1240,225,1090,357,ink,30,6)
    box(c,1254,239,1062,329,'20506b',19)
    label(c,'GLADYS   •   ERUPTIONS',1785,333,60,cream)
    for j in range(4):
        x=1392+j*262
        label(c,str(1627+j*100),x,508,81,cream)
        dot(c,x,394,12,gold)
        if j: line(c,[(x-262,394),(x,394)],gold,5)
    box(c,50,876,1180,123,'394363',16)
    box(c,44,867,1192,30,'bfedec')
    def bone(a,b,w,col='ffe1ad'):
        line(c,[a,b],col,w)
        for p in (a,b): dot(c,*p,w*.7,col)
    for x,d in [(660,1),(933,1),(560,-1),(859,-1)]:
        col='c78867' if d==1 else cream
        bone((x,563),(x+d*54,710),45,col)
        bone((x+d*54,710),(x+d*34,846),33,col)
        bone((x+d*28,846),(x+d*34+64,846),29,col)
    for i in range(10):
        x=548+i*40
        line(c,[(x,465),(x-12,559),(x+10,628-3*(i-5)**2),(x+47,653-4*(i-5)**2)],cream,17)
    for j in range(66):
        u=j/65
        x=55+1028*u
        y=466+154*max(0,1-u*2.15)**2-278*max(0,(u-.84)/.16)**1.6
        dot(c,x,y,8+26*sin(pi*u*.84),'edbe89')
        dot(c,x,y-6,6+21*sin(pi*u*.84),cream)
    poly(c,[(1030,171),(1074,121),(1147,135),(1225,195),(1211,226),(1083,216)],cream)
    dot(c,1100,167,23,ink); dot(c,1191,191,9,ink)
    line(c,[(1136,201),(1211,211)],ink,5)
    for i in range(7):
        x=120+i*178
        if i: line(c,[(x-178,795),(x-89,837),(x,795)],berry,10)
        box(c,x-7,793,14,223,gold)
        dot(c,x,790,17,cream)
        oval(c,x,1015,32,8,ink)

def exhibit(put,t,tod,v,shine=1):
    put(8,lambda c:halo(c,1490+530*(.5+.5*sin(t)),401,350,215,'89edff',.26*shine))
actions['si_museum']=exhibit


@stage('tunnel',PAIR,[(40,958,2360,1320)],dict(low=(1190,860,1660),exit=(1815,714,1170)))
def tunnel(c,tod,v):
    bay(c,tod,580)
    grad(c,0,802,2400,548,'3d4157','797f91')
    for x in range(-240,2400,455):
        patch(c,[(x,1260),(x+240,1260),(x+245,1285),(x-3,1285)],cream)
    grad(c,0,0,1750,812,'151834','697590')
    for y in range(125,810,95): line(c,[(0,y),(1750,y)],ink,4,.54)
    for x in range(0,1800,360):
        box(c,x,0,49,846,'313855',2)
        box(c,x+6,520,36,116,gold,4)
        box(c,x+97,166,219,20,'c1fbff')
        halo(c,x+205,180,220,200,'8bdcff',.45)
    line(c,[(0,809),(1750,809)],'dae2e5',47)
    for x in range(0,1750,144): line(c,[(x,809),(x+69,809)],ink,46)
    patch(c,[(1690,0),(2400,0),(2400,98),(2210,140),(2030,236),(1910,427),(1860,830),(1690,830)],'303455')
    line(c,[(2400,98),(2210,140),(2030,236),(1910,427),(1860,830)],'bbb9bd',36)
    box(c,1070,266,327,124,green)
    label(c,'EXIT',1180,350,71,cream)
    line(c,[(1284,328),(1360,328),(1333,301),(1360,328),(1333,355)],cream,11)
    for x in range(1930,2500,201): box(c,x,689,22,116,ink)
    box(c,1880,682,540,29,cream)

def fumes(put,t,tod,v,smoke=None,speed=1):
    amount=(tod=='red' or v=='smoke') if smoke is None else smoke
    def cloud(c):
        for j in range(54):
            x=(j*773+t*speed*(65+j%4*21))%3400-500
            y=380+372*sin(j*3.9+t*.74)
            halo(c,x,y,493,395,['342942','433648','787087'][j%3],.83*amount)
        halo(c,1980,852,782,486,'ff6126',.88*amount)
        for i in range(28):
            dot(c,(i*351+t*speed*100)%2400,974-(i*83+t*120)%880,4,gold,.85*amount)
        halo(c,1760,440,380,660,'ffde91',(.22+.08*sin(4*t))*(1-amount))
    put(5,cloud)
    put(2000,lambda c:halo(c,1160,1320,1710,500,'aea3be',.41*amount))
actions['si_tunnel']=fumes


@stage('fair',dict(PAIR,hero=(740,1170),friend=(1650,1170)),[(80,1110,2320,1330)],dict(low=(1280,835,1580),wheel=(1160,449,1520)),chair=(315,1065))
def fair(c,tod,v):
    sky(c,tod,870)
    grad(c,0,836,2400,514,'e49663','ffdaa1')
    for i in range(22):
        dot(c,115*i,770,116+61*sin(i*2),'418675')
    for x,name,col in [(12,'LEMONADE',berry),(1710,'STRONG MAN',green)]:
        box(c,x+18,453,640,471,'784455')
        for j in range(8):
            a=x+80+80*j
            tone=cream if j%2 else col
            box(c,a-56,661,80,267,tone,1)
            poly(c,[(x+328,193),(a-69,448),(a+12,448)],tone)
            box(c,a-69,439,81,86,tone,31)
            dot(c,a-27,616,36,gold if x<100 else ink)
            dot(c,a-35,606,9,cream)
        box(c,x+14,636,640,45,'e59147')
        box(c,x+79,305,504,101,col)
        label(c,name,x+331,376,56,cream)
    r=Random(12)
    for _ in range(135):
        x,y=r.randrange(2400),r.randrange(946,1350)
        line(c,[(x,y),(x+10,y-4)],r.choice([berry,green,cream,gold]),6)
    for i in range(21):
        x=i*120
        y=36+93*sin(i*pi/20)
        line(c,[(x,y),(x+120,36+93*sin((i+1)*pi/20))],ink,5)
        poly(c,[(x,y),(x+88,y+6),(x+46,y+97)],[gold,berry,green,cream][i%4])

def rides(put,t,tod,v,spin=.19,bulbs=1):
    def wheel(c):
        x,y=1180,503
        line(c,[(964,909),(x,y),(1396,909)],ink,34)
        for r in (306,330):
            line(c,[(x+r*cos(i*pi/50),y+r*sin(i*pi/50)) for i in range(101)],berry,10)
        for j in range(12):
            a=j*pi/6+t*spin
            u,b=x+320*cos(a),y+320*sin(a)
            line(c,[(x,y),(u,b)],cream,7)
            box(c,u-49,b,98,91,ink,24)
            box(c,u-39,b+8,78,43,'94e2ec',12)
            box(c,u-54,b+39,108,59,[berry,gold,green][j%3],21)
            dot(c,u,b+64,10,cream)
            halo(c,u,b+64,67,67,'ffec86',bulbs*(.45+.38*sin(t*6+j)))
        dot(c,x,y,65,berry); dot(c,x,y,47,gold)
    put(12,wheel)
actions['si_fair']=rides

