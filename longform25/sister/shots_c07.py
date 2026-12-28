from si_kit import *
from shots_c03 import cheeks,metro,under
from shots_c04 import lamp_bg
from shots_c02 import game
G=globals()
R_='si_town:red+lava';SF='si_town:red';TW='si_tower:red';HR='si_harbour:red';Y=1195;PY=855
def banks(f,l=640,r=1740):
    def go(c):
        for x0,x1 in ((-60,l),(r,2460)):
            if x0>=x1:continue
            box(c,x0,1112,x1-x0,300,'c7a09c',14,6);rect(c,x0+6,1116,x1-x0-12,20,'e9cdb7')
            for i in range(int((x1-x0)/170)+1):stroke(c,[(x0+i*170,1138),(x0+i*170-26,1350)],'8f6a72',4,.6)
            stroke(c,[(x0,1230),(x1,1230)],'8f6a72',4,.5)
            stroke(c,[(x0,1120),(x1,1120)],'ff9a3a',6,.8)
    f.put(1100,go)
def embers(f,n=16):
    def go(c):
        for i in range(n):
            u=(f.t*.22+i*.137)%1;oval(c,(i*397+90*sin(f.t+i))%2400,1300-1150*u,5+i%4,5+i%4,'ffc24a',0,.9*(1-u))
    f.put(2500,go)
def drum(c,x,y,w,hit=0):
    box(c,x-w/2,y-w*.3,w,w*.6,'c43b4c',10,5);oval(c,x,y-w*.3,w/2,w*.16,'fff2d8',5)
    for i in range(5):stroke(c,[(x-w*.42+i*w*.21,y-w*.2),(x-w*.32+i*w*.21,y+w*.24)],'ffd36b',4)
    if hit:
        for i in (-1,1):stroke(c,[(x+i*w*.2,y-w*.42-6*hit),(x+i*w*.28,y-w*.58-10*hit)],'fff7da',4,.8)
def band(f):
    j=4*sin(f.t*40)*(f.p>.1)
    for i,(n,x) in enumerate((('BAKER',760),('POLICEMAN',1700))):
        f.on(n,(x,Y+6*i),'idle',1 if x<1200 else -1,emo='angry' if f.p>.35 else 'happy',look=(.9 if x<1200 else -.9,.1),reach={'l':(-.1,-.56),'r':(.2,-.56)} if i==0 else {'l':(-.2,-.56),'r':(.1,-.54)},after=horn(1 if x<1200 else -1))
    f.on('MAYOR',(1230,Y+14),'idle',1,emo='surprise',look=(.1,.8),reach={'l':(-.3,-.86),'r':(.3,-.86)},after=lambda c,r:(drum(c,1230+j,1065,190,abs(sin(f.t*22))),[stroke(c,[r['hands'][h],(r['hands'][h][0]+(36 if h=='l' else -36),r['hands'][h][1]-58)],'f1c27a',10) for h in 'lr'])[0])
def horn(d):
    def go(c,r):
        x,y=r['hands']['r' if d>0 else 'l'];stroke(c,[(x-d*60,y-6),(x+d*70,y-16)],'8f5d1e',22);stroke(c,[(x-d*60,y-6),(x+d*70,y-16)],'ffd047',14)
        poly(c,[(x+d*64,y-30),(x+d*130,y-64),(x+d*130,y+30),(x+d*64,y-2)],'ffd047',5)
    return go
def flow(f):
    f.town([(1700,1180),(1880,1215),(2080,1190),(2250,1220)],['surprised','idle'],-1,5,emo=lambda i:('shock','scared','surprise')[i%3],look=(-1,0))
line(G,'c07_n1',S('si_gladys:day','wide',lambda f:None,'wide',pan=(0,-30,1.12),live=dict(eruption=lambda f:.12+.5*f.u(.2,1))),
 S('si_town:dusk+party',V(1230,900,1500),band,pan=(0,0,1.06)),
 S('si_town:red+party','wide',flow,'wide',pan=(-40,30,1.08),live=dict(level=0,front_x=lambda f:550+820*f.u(0,1))),cues=['the band','then the road'])
def stream(f):
    f.town([(-250+230*i,1170+22*(i%3)) for i in range(9)],d=1,seed=2,walk='run',emo=lambda i:('scared','shock','focused')[i%3])
    embers(f)
def halves(f):
    banks(f)
    f.town([(110,1200),(250,1235),(400,1205),(530,1240)],['surprised','nervous','idle'],1,3,emo=lambda i:('shock','scared')[i%2],look=(.9,.1))
    f.town([(1850,1205),(1990,1238),(2130,1205),(2270,1238)],['point','surprised','idle'],-1,9,emo=lambda i:('shock','scared')[i%2],look=(-.9,.1))
    embers(f)
def stranded(f):
    banks(f)
    f.on('BAKER',(330,1225),'idle',1,emo='scared',look=(.8,.1),reach={'l':(-.1,-.4),'r':(.24,-.42)})
    f.on('KID3',(455,1240),'nervous',-1,emo='sad',look=(-.4,-.9),reach={'l':(-.4,-.55),'r':(-.22,-.5)})
    embers(f)
line(G,'c07_n2',S(HR,(1200,700,.86),stream,'wide',pan=(60,0,1.06)),S(R_,(1200,720,.86),halves,'wide',pan=(0,20,1.06)),S(R_,V(420,960,900),stranded,'close',pan=(0,0,1.07)),cues=['but the lava','and half'])
def hear(f):
    banks(f)
    turned=f.p>.3
    f.on('BEN',(1990,1225),'idle',-1 if turned else 1,emo='surprise',look=(-.7,-.8) if turned else (.6,0),face_roll=-.05*turned)
    f.on('OMAR',(2210,1235),'idle',-1,emo='shock',look=(-.7,-.7))
    embers(f)
def bell_girl(f,**kw):
    k=f.k(PY)*1.0
    f.on('ROSIE',(1880,PY),'idle',-1,k=k,**{**dict(emo='focused',look=(-.9,.4),reach={'l':(-.2,-.62),'r':(.1,-.42)}),**kw})
    embers(f,10)
line(G,'c07_n3',S(R_,V(2020,960,1050),hear,'close',pan=(0,-20,1.05)),
 S(TW,V(1940,560,1150),lambda f:bell_girl(f,emo='shout',mouth=0),pan=(-20,60,1.12)),
 S(TW,(1200,680,.86),lambda f:bell_girl(f),'wide',pan=(-40,-20,1.08)),cues=["she's at",'she can see'])
def cup(emo='shout'):return dict(emo=emo,look=(-.8,.2),reach={'l':(-.22,-.7),'r':(-.02,-.7)})
line(G,'c07_r1',S(TW,V(1840,650,640),lambda f:bell_girl(f,**cup()),'close',pan=(-20,0,1.1)))
def plant(where,extra=0,red=1):
    def go(f,c):
        if red:grad(c,0,0,1920,1080,'5a1f2c','c9502b')
        else:blur(c,'8fc56a','cfe59a')
        rect(c,0,900,1920,200,'ff9a2a') if red else None
        for i in range(10):
            u=(f.t*.5+i*.13)%1;oval(c,(i*283)%1920,1050-900*u,9,9,'ffd05a',0,1-u)
        box(c,460,640,1600,520,'c98973' if red else 'f5c469',16,8);box(c,430,600,1660,70,'fff2d8',10,7)
        drop=(1-min(1,f.t*5))**2
        for x,dl in ((980,0),(1330 if extra else 700,.55)):
            if dl and f.p<dl:continue
            y=-300*(drop if not dl else (1-min(1,(f.p-dl)*7))**2)
            box(c,x-190,498+y,330,106,'fff9f2',44,8);box(c,x-198,576+y,356,32,'3f7fe0',14,5)
            stroke(c,[(x-110,20+y),(x-100,520+y)],'51394a',130);stroke(c,[(x-110,20+y),(x-100,520+y)],'5b566a',116)
        if extra:
            stroke(c,[(800,470),(800,720)],'c43b4c',12)
            for i in range(9):stroke(c,[(430+i*46,720),(452+i*46,720)],'c43b4c',9)
            if f.p>.35:label(c,'+1 FOOT',1130,790,120,'c43b4c')
    return go
line(G,'c07_n4',ins(plant('roof')))
RUN='si_town:red+lava'
KR=.86
def hop(x,end,y,y2,ru=200,a=.12,b=1):
    def go(f):
        f.jump(a+(b-a)*f.p,x,end,y,17,rise=y-y2,runup=ru,k=f.k(Y)*KR);embers(f)
    return go
def sofa_(c,x,y,w,col='7fae6a'):
    box(c,x-w/2,y-230,w,240,col,30,6);box(c,x-w/2-26,y-120,64,220,col,24,6);box(c,x+w/2-38,y-120,64,220,col,24,6)
    box(c,x-w/2+20,y-6,w-40,106,'a9cf8b',14,5);stroke(c,[(x,y-200),(x,y+90)],'5d8250',5)
def tumble(f):
    f.put(1000,lambda c:(sofa_(c,620,985,560),sofa_(c,1890,985,420,'d98a62'))[0])
    if f.p<.6:f.jump(.25+.75*f.p/.6,860,1560,985,7,miss=True,rise=-185,runup=240,z=1100)
    else:f.on('LBEN',(1540,1180),'shame',1,emo='sad',look=(.5,-.5))
    v=f.u(.45,.8);
    def cushion(c):
        c.save();c.translate(1330+90*v,1160-190*sin(pi*v));c.rotate(5*v);box(c,-70,-28,140,56,'f3c558',18,5);c.restore()
    f.put(1250,cushion)
def rise_(f):
    u=f.u(0,.6)
    f.on('BEN',(2070,600),'idle',-1,k=f.k(Y)*KR,z=1200,emo='focused',look=(-.7,.1),root_y=.17*(1-u),reach={'l':(-.4,-.6),'r':(.4,-.62)});embers(f)
line(G,'c07_n5',S(RUN,V(650,440,1500),hop(560,800,458,576),air=True,pan=(80,30,1.05)),
 S(RUN,V(1010,490,1400),hop(840,1170,576,676,40,.2),air=True,pan=(140,40,1.05)),
 S(RUN,V(1740,520,1250),hop(1650,2020,676,600,280),air=True,pan=(140,-20,1.05)),
 S('si_home:day+hall',V(1230,900,1650),tumble,mem=True,air=True,pan=(60,20,1.05)),
 S(RUN,V(2010,470,900),rise_,pan=(0,-30,1.06)),cues=['bus','statue',"you've",'it was'])
def rock(a,b,mayor):
    def go(f):
        banks(f,l=0,r=1200);embers(f)
        u=a+(b-a)*f.p
        if 1:
            f.on('MAYOR',(1690,1235),'crouch' if mayor and f.p>.2 else 'surprised',-1,emo='shock',look=(.2,-1),z=1210)
        def pea(c):
            r,_=T.pea(c,1960,1240,u,-1,f.k(1240),'rock',f.t);f.s.rigs['BEN']=r
        f.put(1240,pea)
    return go
def plip(f,c):
    grad(c,0,0,1920,1080,'6b2330','d8602b');rect(c,1000,560,1000,600,'ff8a19')
    for i in range(12):oval(c,1040+(i*211)%900,640+(i*97)%440,70,16,'ffd24a',0,.7)
    u=f.u(0,.4)
    if u<1:c.save();c.translate(1150+330*u,-120+760*u);c.rotate(5*u);T.thing(c,'rock',0,0,300);c.restore()
    else:
        v=f.u(.4,1)
        for i in range(11):
            a=pi*(i+.5)/11;R=430*v;oval(c,1480+R*cos(a),660-R*sin(a)*1.2+240*v*v,34*(1-v)+8,40*(1-v)+8,'ffb52a',4,1-.6*v)
    box(c,-60,650,960,520,'c7a09c',16,8);box(c,-60,630,980,60,'e9cdb7',10,6)
    oval(c,470,600,310,64,'fff7ea',7);oval(c,470,590,220,40,'f1e3cd',4)
    b=abs(sin(max(0,f.p-.4)*11))*150*(1-f.p) if f.p>.4 else 0
    oval(c,470,556-b,34,34,'89be2f',6);oval(c,459,546-b,9,9,'dff0a4',0)
line(G,'c07_n6',S(RUN,V(1900,860,1100),rock(.05,.5,0),'close',pan=(0,0,1.06)),S(RUN,V(1840,930,1150),rock(.45,1,1),pan=(0,30,1.06)),ins(plip),cues=['you duck',"it's just"])
TU='si_tunnel:red+smoke'
def enter(f):
    f.on('BEN',(700,1175),'idle',1,emo='focused',lean=.05*f.u(),mouth=.6 if f.p<.4 else 0,after=cheeks if f.p>.4 else None)
def through(f):
    f.carry(480,1175,17,1,'walk','PIANO',travel=True,speed=1.35,ben=dict(emo='focused'),after=lambda c,a,b:(cheeks(c,a),metro(c,f,b)))
def out(f):
    f.carry(1880,1175,17,1,'idle','PIANO',ben=dict(emo='happy',mouth=.5),girl=dict(emo='smile'),after=lambda c,a,b:metro(c,f,b))
line(G,'c07_n7',S(TU,'wide',enter,'wide',pan=(-60,30,1.12)),S(TU,V(1200,860,1500),through,track=chase(480,810,1.35,1,'walk',lead=250)),S(TU,V(1900,820,1250),out,'close',live=dict(smoke=.25)),cues=['you hold',"you're already"])
def cart(kind,x):#
    def go(f):
        def bags(c,rb,rr):
            if kind=='family':
                for h in 'lr':bag(c,rb['hands'][h][0],rb['hands'][h][1]+20,110,h=='l')
        f.load(x,1215,kind,1,bags,.7 if kind=='family' else .95);embers(f)
    return go
def tr(x0):return lambda u,T:(x0+560*u,800)
line(G,'c07_n8',S(SF,V(900,800,1700),cart('two',560),track=chase(560,800,.95,lead=60),live=dict(level=0)),S(SF,V(900,800,1800),cart('five',500),track=chase(500,800,.95,lead=60),live=dict(level=0)),S(SF,V(900,800,1700),cart('family',-220),track=chase(-220,800,.7,lead=60),live=dict(level=0)),cues=['five','a whole'])
def boats(f,full=1):
    f.put(1125,lambda c:T.boat(c,1640,1140,1.0,1,f.t))
    if full:
        for i,n in enumerate(P.TOWN[3:7]):f.on(n,(1480+110*i,1100),'idle',-1,z=1120,k=f.k(1170)*.9,emo=('scared','smile')[i%2],no_shadow=True)
def clipb(w=92):return lambda c,r:T.thing(c,'clipboard',*r['hands']['l'],w,0)
def count(f):
    boats(f)
    s=f.p<.6
    f.on('OMAR',(1130,1200),'idle',1,emo='focused' if s else 'shock',look=(-.2,.7) if s else (-.9,-.3),reach={'l':(-.13,-.46),'r':(.12+.02*sin(f.t*14)*s,-.47)},after=clipb());embers(f)
def eleven(f,c):
    blur(c,'7d3039','d8783f');c.save();c.translate(960,560);c.rotate(-.03)
    box(c,-560,-500,1120,1100,'9a6238',26,8);box(c,-510,-420,1020,1010,'fffdf2',8,5);box(c,-150,-540,300,110,'8a93a0',18,7)
    label(c,'CHILDREN',0,-310,96,'51394a')
    n=int(12*f.u(0,.5))
    for i in range(11):
        X=-400+(i%4)*265;Y_=-190+(i//4)*240
        box(c,X-60,Y_-20,96,96,'fffdf2',10,7)
        if i<n:label(c,'?',X-12,Y_+28,84,'c43b4c')
        c.save();c.translate(X+92,Y_+60);c.scale(1.3,1.3);T._palm(c);c.restore()
    c.restore()
line(G,'c07_n9',S(HR,V(1240,900,1300),count,pan=(20,0,1.05)),ins(eleven),cues=['and then'])
def yell(f):
    boats(f);f.on('OMAR',(1130,1200),'idle',-1,emo='shock',look=(-.8,-.4),lean=.06*sin(f.t*3),reach={'l':(-.38,-.72),'r':(.1,-.46)},after=lambda c,r:T.thing(c,'clipboard',*r['hands']['r'],92,f.t));embers(f)
line(G,'c07_o1',S(HR,V(1100,840,1080),yell,'close',pan=(0,0,1.07)))
def dark(f):
    def go(c):
        rect(c,-100,-100,2600,1550,'1a1024',.45+.12*(sin(f.t*13)>.6));halo(c,300,960,420,260,'ffb35a',.14)
        for i in range(9):
            u=(f.t*.12+i*.11)%1;oval(c,(i*311+f.t*60)%1500-100,400+520*((i*.37)%1),190,90,'3a2a3e',0,.4)
    f.put(1400,go)
    f.walk('BEN',1330,850,1215,'walk',speed=.75,emo='surprise',look=(-.9,.5),z=1500);embers(f)
def know(f):
    f.on('BEN',(700,1225),'kneel',-1,emo='smile' if f.p>.35 else 'surprise',look=(-.8,.2),reach={'l':(-.3,-.3)})
line(G,'c07_n10',S(SF,V(560,900,1250),dark,pan=(70,20,1.08),live=dict(level=0,cake=False)),ins(under),S(SF,V(610,1000,860),know,'close',live=dict(level=0,cake=False)),cues=['then something','you know'])
def eleven_out(f):
    for i,n in enumerate(P.KIDS):
        x=430+128*i;f.on(n,(x,1185+24*(i%2)),('cheer','laugh','idle','jump')[i%3],1,emo=('happy','smile','surprise')[i%3],name=n)
    f.on('BEN',(1950,1220),'proud',-1,emo='happy');embers(f)
def three(f,c):
    grad(c,0,0,1920,1080,'54202e','c5562f')
    for i in range(10):
        u=(f.t*.4+i*.13)%1;oval(c,(i*283)%1920,1080-1000*u,8,8,'ffd05a',0,1-u)
    arm(c,2060,1130,1330,840,'ef7fb0',210);T.thing(c,'watch',960,540,640,value='3:00' if f.p>.25 else '2:5'+str(min(9,6+int(f.p*16))))
    box(c,1130,690,270,130,'f1c7a3',60,7);box(c,1120,800,250,120,'f1c7a3',56,7)
line(G,'c07_n11',S(SF,(1200,800,.9),eleven_out,'wide',pan=(0,40,1.08),live=dict(level=0,cake=False)),ins(three),cues=['in three'])
line(G,'c07_r2',S(TW,V(1850,650,640),lambda f:bell_girl(f,emo='happy',look=(-.6,.4),reach={'l':(-.3,-1.0),'r':(.28,-.98)}),'close',pan=(0,0,1.08)))
def last_kid(f):
    boats(f,0)
    f.on('KID11',(1560,1100),'idle',-1,z=1120,k=f.k(1170),emo='sad' if f.p<.5 else 'smile',look=(-.8,-.6),no_shadow=True)
    for i in (0,4):f.on(P.KIDS[i],(1700+30*i,1100),'idle',-1,z=1118,k=f.k(1170),emo='smile',name=P.KIDS[i],no_shadow=True)
    f.on('BEN',(1290,1200),'idle',1,emo='smile',look=(.7,.5),reach={'r':(.42,-.7),'l':(.2,-.6)})
def listen(f):
    f.on('OMAR',(1450,1205),'idle',-1,emo='surprise',look=(-.7,0),reach={'l':(-.13,-.46),'r':(.1,-.42)},after=clipb())
    f.on('BEN',(1130,1200),'idle',1 if f.p<.55 else -1,emo='neutral' if f.p<.55 else 'scared',look=(.3,-.8) if f.p<.55 else (-.8,-.6),reach={'r':(.17,-.8)} if f.p<.55 else {});embers(f)
line(G,'c07_n12',S(HR,V(1430,900,1200),last_kid,pan=(0,0,1.05)),S(HR,V(1220,880,900),listen,'close'),S(TW,(1200,700,.86),lambda f:bell_girl(f,emo='scared',lean=.03*sin(f.t*2),reach={'l':(-.3,-.66+.05*sin(f.t*6)),'r':(.1,-.42)}),'wide',pan=(60,-40,1.2)),cues=['you wait','the bell'])
def speck(f):
    boats(f)
    for i in range(6):f.on(P.TOWN[i+9],(1790+105*i,1180+18*(i%2)),'idle',-1,emo='scared',name=f'S{i}')
    f.on('BEN',(700,1210),'idle',-1,emo='scared',look=(-.7,-.7));embers(f)
def hide(f):bell_girl(f,cord=False,emo='sad',look=(-.8,.3) if f.p<.6 else (.1,.9),reach={'l':(-.05,-.58),'r':(.07,-.57)})
def blank(f,c):
    lamp_bg(c);z=.84+.08*f.u()
    c.save();c.translate(960,540);c.scale(z,z);T.notebook(c,0,30,900,'cover');box(c,-400,-540,800,1130,'fff6da',18,6)
    for j in range(9):stroke(c,[(-360,-400+j*112),(360,-400+j*112)],'d9d3c0',3)
    label(c,'100',0,-400,120,'51394a')
    stroke(c,[(-50,330),(-50,150),(50,150),(50,330)],'7c467b',9);stroke(c,[(-74,150),(0,78),(74,150)],'357351',9)
    T.stick(c,0,138,.9,'c43b7c',True)
    stroke(c,[(-330,330),(-180,316),(-60,332),(60,320),(200,334),(330,318)],'ff6a32',10)
    label(c,'?',-230,250,110,'296ac8');c.restore()
line(G,'c07_n13',S(HR,(1200,720,.86),speck,'wide',pan=(-60,40,1.1)),S(TW,V(1880,680,700),hide,'close',pan=(0,0,1.08)),ins(blank),cues=['she never','who comes'])
def sprint(f):
    f.on('OMAR',(1990,1180),'surprised',-1,emo='shock',look=(-1,0),after=None)
    f.walk('BEN',2150,-900,1215,'run',emo='focused',speed=.62);embers(f)
line(G,'c07_n14',S(HR,V(1200,900,1500),sprint,track=chase(2150,880,.62,-1,lead=-120)))
def skid(f):
    bell_girl(f,emo='shock')
    if f.p<.35:f.walk('BEN',60,540,PY,'run',emo='focused',k=f.k(PY),z=900)
    else:f.on('BEN',(540,PY),'idle',1,k=f.k(PY),z=900,emo='shock',look=(.8,.2),lean=-.14*(1-f.u(.35,.8)),reach={'l':(-.4,-.66),'r':(.36,-.7)})
from shots_c02 import foot
line(G,'c07_n15',S(TW,(1200,690,.86),skid,'wide',pan=(0,0,1.05)),S('si_garden:day',V(1200,800,1900),game(0,.85),mem=True,air=True),ins(foot,mem=True),cues=['from the','you always'])
line(G,'c07_r3',S(TW,V(1850,650,700),lambda f:bell_girl(f,emo='scared',face_yaw=.3*sin(f.t*9),lean=-.12,reach={'l':(-.38,-.62+.05*sin(f.t*9)),'r':(.1,-.42)}),'close'))
def backoff(f):
    x=1500+260*f.p;f.on('BEN',(x,1215),'walk',-1,t=-f.t,emo='focused',look=(-1,0));embers(f)
def dash(f):f.walk('BEN',2250,-900,1215,'run',emo='focused',speed=1.25);embers(f)
def leap(f):
    bell_girl(f,emo='shock',at=None) if 0 else f.on('ROSIE',(2120,PY),'surprised',-1,k=f.k(PY),emo='shock',look=(-1,-.2))
    f.jump(.2+.8*min(1,f.p*1.15),640,1680,PY,17);embers(f)
line(G,'c07_n16',S(SF,'wide',backoff,'wide',pan=(0,0,1.05),live=dict(level=0,cake=False)),S(SF,V(1500,960,1100),dash,track=chase(2250,960,1.25,-1,lead=-100),live=dict(level=0,cake=False)),S(TW,(1200,650,.92),leap,'wide',air=True,pan=(120,0,1.12)),cues=['you take','and you jump'])
def offer(f,**kw):
    f.on('BEN',(1790,PY),'crouch',-1,k=f.k(PY),**{**dict(emo='smile',face_yaw=.7,look=(.8,-.4)),**kw.get('ben',{})})
    f.on('ROSIE',(2010,PY),'idle',-1,k=f.k(PY),**{**dict(emo='sad',look=(-.8,.3)),**kw.get('girl',{})});embers(f,8)
line(G,'c07_b1',S(TW,V(1890,660,900),offer))
line(G,'c07_r4',S(TW,V(1960,650,620),lambda f:offer(f,girl=dict(reach={'l':(-.28,-.55+.03*sin(f.t*2))})),'close',pan=(0,0,1.06)))
line(G,'c07_b2',S(TW,V(1830,690,560),lambda f:offer(f),'close',pan=(0,0,1.08)))
def hitch(f):
    f.carry(1880,PY,17,-1,'idle',k=f.k(PY),z=900,ben=dict(emo='smile',root_y=-.02*abs(sin(f.p*pi*2))),girl=dict(emo='smile'));embers(f,8)
def back(f):f.jump(.2+.8*min(1,f.p*1.12),1680,640,PY,17,'ROSIE');embers(f)
def done(f):f.carry(470,PY,17,-1,'idle',k=f.k(PY),z=900,ben=dict(emo='happy'),girl=dict(emo='laughcry'));embers(f)
line(G,'c07_n17',S(TW,V(1880,620,900),hitch,pan=(0,0,1.05)),S(TW,(1200,640,.92),back,'wide',air=True,pan=(-120,0,1.1)),ins(plant('edge',1)),S(TW,V(500,600,850),done,'close',pan=(0,-10,1.07)),cues=['and then','one foot','with your'])

WAIVE={'HANDS_LOW':{'c07_n7_02','c07_n7_03','c07_n17_01','c07_n17_02','c07_n17_04'},'SEAT_MISSING':{'c07_n8_03'},'FEET_OFF_FLOOR':{'c07_n9_01','c07_n13_01'},'ARM_DIR':{'c07_n5_05','c07_n15_01'},'TEXT_OUT':{'c07_n15_03'}}  # piggyback; the family sits on the carried sofa; people stand in the boat; arms out for balance
