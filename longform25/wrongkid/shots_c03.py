"""Winter practice. Reprise the run, the slide and the stair wall."""
from wk_kit import *
G=globals()
# The BUS ad and its letters rotate together. The axis-aligned detector
# associates the label with a different panel for one frame of the fall.
WAIVE={'TEXT_OUT':{'c03_n1_02'},
       # Ben is now the photographer. His sleeve enters the POV.
       'CUT_GONE':{'c03_n7_04'},
       # The camera passes Grandma as it climbs from Ben to the plate.
       'HEAD_EDGE':{'c03_n8_01'}}
BUS='wk_street:day+bus'
PIZ='wk_street:day+pizza'
ICE='wk_rink:dusk+side'
def stop(f):
    fall=f.s.shot.action.endswith('a2')
    u=f.u(.14,.62) if fall else 0
    def timetable(c,r):
        T.held(c,r)
        x,y=r['hands']['r']
        box(c,x-9,y-65,68,73,'fffff1',4,3)
        rect(c,x-6,y-62,62,16,'178c81')
        for j in range(4):
            stroke(c,[(x+5,y-39+9*j),(x+46,y-39+9*j)],'778795',3)
        grasp(c,'BEN',r,'r')
    f.on('BEN',(592,1040),outside=True,emo='surprise' if fall else 'neutral',
         after=timetable,look=(1,-.15 if fall else .54),reach={'r':(.215,-.55-.07*u)})
    f.on('ROSIE',(993,1040),lean=.13*(1-u),emo='surprise' if u>.15 else 'smile',
         reach={'r':(.263,-.6+.21*u)})
    if fall:
        def bus(c):
            x=2460-3850*f.u(.34,1)
            box(c,x,476,1270,427,'f79d39',53,8)
            for i in range(7):box(c,x+29+i*174,525,158,172,'3b627b',19,6)
            rect(c,x+5,742,1259,29,'fff4c2')
            for a in (212,1040):
                oval(c,x+a,892,78,78,'252744',6);oval(c,x+a,892,43,43,'b9c9d4',5)
                stroke(c,[(x+a,892),(x+a+35*cos(x/78),892+35*sin(x/78))],'495062',8)
        f.put(12,bus)
def pitch(f):
    f.on('BEN',(600,1060),'kneel',outside=True,emo='surprise',after=T.held)
    def throw(c):
        u=f.u(.09,.39);v=max(0,(f.p-.39)/.56)
        r=P.person(c,'ROSIE',936,1080,f.t,1,f.k(1080),lean=.19*u-.08,
                   reach={'r':(.24+.084*u,-.57-.21*u)},look=(1,-.45),emo='focused')
        x,y=r['hands']['r']
        oval(c,x+13+1340*v,y-19-634*v+348*v*v,22,22,'ffffff',3)
    f.put(1080,throw)
def snowman(f):
    def draw(c):
        rect(c,771,625,27,488,'955c36')
        box(c,449,444,678,201,'147369',23,8);label(c,'PINE HILL',784,572,74,'ffffff')
        for y,r in [(989,201),(772,152),(550,130)]:oval(c,1400,y,r,r,'edfaff',6)
        for j in (-1,1):oval(c,1400+j*52,552,14,17,'302740',2)
        poly(c,[(1390,580),(1400,611),(1538,613)],'fc8332',4)
        stroke(c,[(1348,620),(1400,642),(1452,620)],'303047',8)
        u=f.u(.25,.52)
        v=f.u(.52,.68)                                             # it lands on his head and stays there like a bun
        for j in range(9):
            if 0<v<1:oval(c,1400+(j-4)*46*v,440-70*sin(pi*v)*(1+j%3*.5),13*(1-v),13*(1-v),'ffffff',2)
        oval(c,240+1160*u,120+262*u+10*sin(pi*v),62,62-8*sin(pi*v),'ffffff',4)
    f.put(1200,draw)
line(G,'c03_n1',S(BUS,V(882,800,1050),stop),S(BUS,V(1320,588,2120),stop,tilt=119,
     live=dict(tip=lambda f:f.u(.14,.62)),shake=.62),
     S('wk_street',V(860,850,1200),pitch,whip=V(1320,659,1880)),
     S('wk_street',V(1090,724,1650),snowman,push=1.08),cues=['and the bus','she throws','they find'])

def dozen(f,c):
    wood(c);T.notebook(c,468,531,535,'eggs',0)
    # The bottom half is blank until Day Nine.
    rect(c,310,529,366,273,T.paper)
    for j in range(5):rect(c,310,540+j*50,366,3,'b6d3dc')
    box(c,840,315,920,408,'97bfaa',32,9)
    for i in range(12):
        x=925+148*(i%6);y=501+171*(i//6)
        oval(c,x,y-39,65,67,'56877b',3);T.egg(c,x,y,95)
    h=392*(1-f.u(.05,.7))
    box(c,840,304,920,h+36,'bbd6a8',17,6)
    arm(c,1880,-65,1630,335+h,'3081d9',108);palm(c,1630,335+h,4)
def test(f,c):
    blur(c,'7d5256','efb56c')
    P.person(c,'BEN',483,1510,f.t,k=3,emo='surprise',look=(.9,.5))
    P.person(c,'ROSIE',1283,1560,f.t,-1,3.4,emo='focused',look=(-.1,.9))
    box(c,-90,811,2170,406,'e4ad70',12,8)
    # The close view keeps the shoulders and both sleeves connected.
    u=f.u(.26,.67);v=smooth((u-.45)/.55)
    T.egg(c,1280,942,132,v)
    for j in (-1,1):
        x=1280+j*(166-49*smooth(u/.45)+77*v)
        arm(c,1280+j*167,678,x,844,'ee7fb0',111)
        palm(c,x,844,3.9,skin='ROSIE')
    oval(c,446,375,57,29,'ffb02e',3)
def survivor(f,c):
    wood(c);T.notebook(c,651,540,728,'eggs',1)
    for i in range(12):
        x=437+90*(i%6);y=393+i//6*83
        for j in (-1,1):
            stroke(c,[(x-16,y-16*j),(x+16,y+16*j)],'b53b34',6)
    T.egg(c,1390,692,212)
    for j,col in [(-1,'327ddb'),(1,'f77ba4')]:
        x=1390+j*(217-55*f.u())
        arm(c,x+j*174,1220,x,566,col);palm(c,x,566,5)
def steve(f,c):
    blur(c,'864b49','fabe70')
    P.person(c,'ROSIE',1470,1580,f.t,-1,3.6,emo='happy',look=(-.85,.45))
    box(c,-90,835,2160,469,'e7ad69',0,8)
    y=375-400*(1-f.u(.07,.65))
    oval(c,763,462,220,280,'fff0d8',17)
    c.save();c.rectangle(0,416,1920,590);c.clip();T.steve(c,763,892,500);c.restore()
    c.save();c.rectangle(400,-500,770,y+551);c.clip();T.steve(c,763,892+y-375,500);c.restore()
    x=536-634*f.u(.65,1)
    arm(c,-100,145,x,y-64,'347dda');palm(c,x,y-64)
line(G,'c03_n2',ins(dozen),ins(test),ins(survivor),ins(steve),cues=['day one','day nine','you call'])
def page(name):
    def draw(f,c):
        wood(c);T.notebook(c,939,540,784,name)
        # Show the direction of the slow stroke on the drawing itself.
        if 'dog' in name:
            a=984+203*f.u(.13,.58)
            stroke(c,[(984,494),(a,494),(a-20,479)],'217f77',9)
            stroke(c,[(a,494),(a-20,509)],'217f77',9)
        if 'door' in name:
            a=1036+107*f.u(.14,.57)
            stroke(c,[(1015,582),(a,599),(a-19,575)],'ef9340',10)
        if 'Mom' in name:
            stroke(c,[(870,544),(910,604-52*f.u(.11,.51)),(1014,535)],'483445',12)
        x=745+388*f.u(.42,.87)
        y=939
        stroke(c,[(745,y),(x,y)],'cd4137',9)
        arm(c,2330,757,x+310,y-151,'327dcc',139)
        stroke(c,[(x,y),(x+428,y-214)],'f79325',34);palm(c,x+310,y-151,5)
        w=914*(1-f.u(0,.15))
        if w>1:box(c,544,73,w,927,'fff6dc',2,3)
    return ins(draw)
line(G,'c03_n3',page('Open a door'),page('Stroke a dog'),page('Hug Mom'),cues=['how to stroke','how to hug'])

def run(f,n,x,y,dist,k=None,move='run',**pose):
    k=k or f.k(y)
    rate=dist/(K.height(n,k)*M.pose(move,1,1,n)['travel']*f.s.length)
    f.walk(n,x,x+dist+30,y,move,speed=rate,k=k,**pose)
def bank(f):
    f.on('ROSIE',(751,1080),view='back',cape=True,_vel=(2*f.u(),0))
    def rope(c,r):
        T.held(c,r)
        x,y=r['hands']['r']
        for j in (-1,0,1):
            pts=[(x+j*6+33*cos(i*pi/14),y+54+54*sin(i*pi/14)) for i in range(29)]
            stroke(c,pts,'734328',10);stroke(c,pts,'ffb736',6)
        grasp(c,'BEN',r,'r')
    run(f,'BEN',284,1050,188,move='walk',outside=True,after=rope,reach={'r':(.21,-.43)})
def rescue(f):
    run(f,'BEN',220,1000,232,move='walk',outside=True,after=T.held)
    def landing(c):
        poly(c,[(718,995),(1900,1029),(1990,1130),(788,1108)],'d4eaf4',4)
        for j in range(7):
            stroke(c,[(864+j*157,1010),(904+j*157,1111)],'accbdc',5)
    f.put(50,landing)
    f.put(1080,lambda c:T.pull_plough(c,767,1080,f.t,-1,f.k(1080),f.u(.05,.91)))
    def wake(c):
        u=f.u(.05,.91)
        for i in range(18):
            halo(c,1190+i*48-230*u,1150-120*u-87*sin(i)*sin(pi*u),83,62,'ddffff',.9*sin(pi*u))
    f.put(1090,wake)
def hill(f):
    k=f.k(978);t=476*f.p/(K.height('ROSIE',k)*M.pose('walk',1,1,'ROSIE')['travel'])
    x=516+K.height('ROSIE',k)*M.pose('walk',t,1,'ROSIE')['travel']
    y=A.rail_y(x)
    f.put(y,lambda c:T.push_train(c,x,y,t,k=k))
    run(f,'BEN',182,y+60,476,k=k*.88,outside=True,after=T.held)
def driver(f,c):
    grad(c,0,0,1920,1080,'9ae3ef','fffff4')
    box(c,180,-60,1570,1260,'da4638',56,15)
    box(c,385,60,1140,902,'30506a',33,18)
    P.person(c,P.TOWN[4],997,1430,f.t,-1,3,emo='smile',mouth=.72*sin(pi*f.p)**2)
    box(c,201,855,1516,350,'dd4836',17,13)
    rect(c,222,937,1470,54,'ffc531')
    c.save();c.translate(968,214+163*f.u(.58,.89));c.rotate(-.23*f.u(.58,.89))
    box(c,-263,-162,510,185,'3d485e',80,9);box(c,-367,-43,588,57,'21243c',22,6)
    oval(c,-35,-88,38,32,'ffc355',4);c.restore()
line(G,'c03_n4',S('wk_street:day+river',V(624,853,1060),bank),
     S('wk_street:day+river',V(891,866,1690),rescue,live=dict(truck=False),pan=(220,-66,1.02)),
     S('wk_street:day+hill',V(765,722,1500),hill,pan=(476,-64,1.03),live=dict(train_x=None)),
     ins(driver,mem=True),cues=['she pulls','she pushes','because'])
def race(f):
    fans=f.s.shot.action.endswith('a3')
    if fans:
        for i,x in enumerate((553,833,1155,1444,1740)):
            f.on(P.TOWN[i],(x,980+i%2*35),emo='happy',look=(2*f.u()-1,0),
                 after=lambda c,r:T.held(c,r,'camera'))
    run(f,'BEN',370,1065,1360,k=f.k(1065)*.91,outside=True,after=T.held)
    run(f,'ROSIE',739,1130,1110 if fans else 1230,cape=True,emo='happy')
line(G,'c03_n5',BEHIND(parallax='branch'),S('wk_street:day+school',V(565,1090,746),race,pan=(1300,0,1.02)),
     S(PIZ,V(624,845,1190),race,pan=(1200,0,1.02)),cues=['she never',"you're getting"])
def entry(f):
    run(f,'BEN',142,1050,402,after=T.held,emo='happy')
    run(f,'ROSIE',415,1110,402,cape=True,emo='happy')
def glide(c,f,x,y,k,u):
    b,r=T.slide(c,x,y,f.t,k=k,u=u)
    f.rigs(b,r)
    hx,hy=b['hands']['l']
    c.save();c.translate(hx,hy);c.rotate(1.05*smooth(u))
    T.lunchbox(c,0,b['h']*.151,b['h']*.22)
    c.restore();grasp(c,'BEN',b,'l')
def dive(f):
    f.put(1110,lambda c:glide(c,f,680+492*f.p,1110,f.k(1110),f.u(.28,.91)))
def slide():
    g=SLIDE(pan=(668,0,1.03))
    g.view=V(1257,969,1210)
    g.paint=lambda f:f.put(1110,lambda c:glide(c,f,1172+668*f.u(),1110,f.k(1110),1))
    return g
def powder(f):
    def draw(c):
        u=f.u(0,.79)
        glide(c,f,1180+305*u,976+206*u,.55+.47*u,1)
        for i in range(22):
            a=i*2.4
            halo(c,1390+u*451*cos(a),1146-341*sin(pi*u)*abs(sin(a)),111,94,'ffffff',sin(pi*u)*.82)
    f.put(1200,draw)
def count(f):
    for n,x in [('BEN',840),('ROSIE',1230)]:
        f.on(n,(x,1100),d=-1 if n=='ROSIE' else 1,lean=.15*sin(pi*f.p),emo='happy',cape=n=='ROSIE',
             after=T.held if n=='BEN' else None)
line(G,'c03_n6',S(ICE,V(1160,695,2280),entry,live=dict(doors=1)),
     S(ICE,V(731,889,1210),dive,pan=(492,74,1.03),air=True),
     slide(),S('wk_rinkout:dusk+back',V(1270,878,1560),powder,live=dict(opening=1),air=True),
     cues=['you run','and you slide','right out'])
line(G,'c03_r1',S(ICE,V(1040,821,1180),count,push=1.09))
def queue(f):
    for i in range(6):
        d=1 if i>=3 else -1
        run(f,P.TOWN[i],(1450 if d>0 else 837)+d*175*(i%3),1000+i%3*45,184,move='walk',emo='happy')
    run(f,'BEN',575,1190,458,after=T.held,outside=True)
    run(f,'ROSIE',935,1225,459,emo='happy',cape=True)
def pizza(f,c):
    wood(c);box(c,448,35,1024,1017,'e4bc86',25,10)
    for r,col in [(443,'ec9a37'),(403,'c9532f'),(386,'ffe578')]:oval(c,960,539,r,r,col,5)
    for j in (-1,1):
        oval(c,960+j*207,354,108,108,'433639',6)
        oval(c,960+j*89,516,39,53,'473338',5)
        oval(c,951+j*89,492,13,14,'fffcef',0)
    stroke(c,[(895,600),(960,636),(1025,600)],'a14234',18)
    for j in range(3):
        for i in range(j+2):oval(c,960+(i-(j+1)/2)*105,708+75*j,56,53,'cf4034',5)
    h=981*(1-f.u(0,.46))
    if h>1:box(c,448,35,1024,h,'ebc890',15,8)
def ask(f):
    def phone(c,r):
        x,y=r['hands']['l']
        box(c,x-72,y-52,88,50,'2d3141',9,4)
        box(c,x-64,y-45,30,30,'586a84',6,2)
        oval(c,x-51,y-32,9,9,'171827',2)
        grasp(c,P.TOWN[4],r,'l')
    f.on('BEN',(868,1100),outside=True,emo='smile',
         reach={'r':(.156+.074*f.u(.16,.68),-.446-.112*f.u(.16,.68))},after=T.held)
    f.on(P.TOWN[4],(1220,1100),d=-1,after=phone,
         reach={'l':(-.21-.07*f.u(),-.54)},emo='happy')
    f.on('ROSIE',(1550,1100),d=-1,cape=True,emo='happy')
def photo(f):
    f.on(P.TOWN[4],(1140,1100),emo='happy')
    f.on('ROSIE',(1490,1100),d=-1,cape=True,emo='happy')
    def lens(c):
        x=835;y=543+550*(1-f.u(0,.4))
        c.save();c.translate(x,y)
        c.rectangle(-1200,-1600,3400,2900);c.rectangle(0,0,965,571)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.set_source_rgba(.04,.09,.17,.67);c.fill()
        c.set_source_rgb(.09,.1,.16);c.set_line_width(48);c.rectangle(0,0,965,571);c.stroke()
        oval(c,913,286,32,32,'ffffff',4)
        arm(c,-323,710,-36,360,'317edf',118);palm(c,-36,360,4)
        rect(c,0,0,965,571,'ffffff',.89*sin(pi*f.u(.71,.85)))
        c.restore()
    f.put(1700,lens)
line(G,'c03_n7',S(PIZ,V(1220,809,1870),queue,parallax='shoulder'),ins(pizza),
     S(PIZ,V(1204,840,1180),ask),S(PIZ,V(1318,819,1290),photo),cues=["there's","a man","he means"])
def stairs(f):
    a=f.s.shot.action[-1]
    f.on('BEN','step10',emo='sad',look=(.8,-.7))
    u=0 if a=='1' else f.u(.4,.86) if a=='2' else 1
    def brass(c,r):
        if u>0:
            x,y=r['hands']['l']
            box(c,x-75,y-16,90,28,'e0b04a',4,2);label(c,'BEN',x-30,y+5,19,'493024')
            grasp(c,'GRANDMA',r,'l')
    glance=f.u(.45,.8) if a=='3' else 0
    f.on('GRANDMA','frame',d=-1,emo='sad',look=(-.44-.54*glance,-.4+u*(1.3-.76*glance)),
         face_yaw=-.38-.45*glance,
         reach={'l':(-.345+.18*u,-.873+.30*u)},after=brass,arms_front=True)
    f.live(plate=None if u>0 else 'BEN',lamp=.68)
NIGHT='wk_stairs:night'
line(G,'c03_n8',S(NIGHT,V(1210,600,1280),stairs,pan=(620,-230,1.1)),
     S(NIGHT,V(1810,410,934),stairs,pan=(90,-38,1.15)),
     S(NIGHT,V(2020,414,631),stairs,push=1.08),cues=["it's grandma","she's trying"])
