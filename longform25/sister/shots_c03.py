from si_kit import *
G=globals()
Y=1195
D='si_town:day';E_='si_town:dusk+party';FA='si_fair:day';H='si_harbour:dusk';N='si_town:night'
def wings(n,pull=0):
    def go(f):
        def bags(c,r):
            h=r['h']
            for lab,d in (('l',-1),('r',1)):
                x0,y0=r['x']+d*.13*h,r['y']-.62*h if 'y' in r else Y-.62*h
                hx,hy=r['hands'][lab]
                for i in range(n):
                    u=(i+.6)/n;bag(c,x0+(hx-x0)*u,y0+(hy-y0)*u+6*sin(f.t*6+i),.24*h,i+(d>0)*2)
        x=1130+(f.g.size=='wide')*70
        f.on('BEN',(x,Y+20),'idle',1,emo='happy',reach={'l':(-.44,-.62),'r':(.44,-.62)},after=safe(bags,x,Y+20))
        f.town([(x-420,Y-20),(x-600,Y+8),(x+430,Y-15),(x+610,Y+10)],['cheer','clap','offer','laugh'],lambda i:1 if i<2 else -1,3,emo='happy')
    return go
def safe(fn,x,y):
    def go(c,r):fn(c,dict(r,x=x,y=y))
    return go
line(G,'c03_n1',
 S(D,V(1130,990,1000),wings(2),pan=(0,0,1.05)),
 S(D,V(1130,960,1300),wings(4)),
 S(D,(1200,760,.92),wings(6),'wide',pan=(0,40,1.12)),cues=['you carry','for the'])
FY=1190
def strong(f):
    def bar(c):
        x,y=1960,FY-60;stroke(c,[(x-150,y+30),(x-60,y-34),(x+60,y-34),(x+150,y+30)],'51394a',16)
        for a in (-150,150):oval(c,x+a,y+34,48,58,'51394a',0);oval(c,x+a,y+34,20,24,'a59aa8',0)
    f.put(FY-5,bar)
    f.on('STRONG',(1500,FY),'idle',-1,emo='smile',look=(-.6,.4),reach={'l':(-.26,-.52),'r':(.12,-.42)},after=lambda c,r:(box(c,r['hands']['l'][0]-34,r['hands']['l'][1]-48,68,84,'fff7da',5,4),label(c,'?',*[a+b for a,b in zip(r['hands']['l'],(0,-4))],44,'c43b4c'))[0])
    f.on('BEN',(1130,FY+12),'idle',1,emo='surprise',look=(.6,-.6))
def sign(f,c):
    blur(c,'d34447','f3a07b')
    s=1+.05*sin(f.t*3)
    c.save();c.translate(960,560);c.scale(s,s);c.translate(-960,-560)
    for i in range(7):rect(c,-100,-40+i*180,2200,92,'fff3dc')
    pts=[(620+i*13,560+60*sin(i*.55)*(1-.35*(i%5)/5)) for i in range(int(52*f.u(.05,.7)))]
    label(c,'to the',800,380,70,'51394a')
    if len(pts)>1:stroke(c,pts,'2a2430',17)
    x,y=pts[-1] if pts else (620,560);c.restore()
    c.save();c.translate(x,y);c.rotate(.7);box(c,-24,-330,48,300,'3a6fc4',14,6);poly(c,[(-24,-34),(24,-34),(0,4)],'2a2430',4);c.restore()
    arm(c,x+560,y+40,x+250,y-130,'2879dc',190);palm(c,x+196,y-170,5.4,-1.1)
def hug(f):
    f.on('STRONG',(1300,FY),'idle',-1,emo='happy',lean=-.1,face_roll=-.08,z=FY-4,reach={'l':(-.27,-.36),'r':(.02,-.36)})
    f.on('BEN',(1130,FY+12),'idle',1,emo='smile',face_yaw=.9,motion_yaw=1.0,lean=.13,reach={'r':(.27,-.64),'l':(.2,-.56)})
    f.town([(300,FY),(480,FY+14),(1960,FY),(2130,FY+12)],['clap','laugh'],lambda i:1 if i<2 else -1,7,emo='happy')
line(G,'c03_n2',
 S(FA,V(1300,930,1500),strong,pan=(40,0,1.06)),ins(sign),S(FA,V(1260,860,1350),hug,pan=(0,0,1.08)),cues=['asks','then'])
def lob(kind,size,x0=620,xb=1560,arc=330):
    def go(f):
        u=clamp(f.p*1.5);caught=u>=1
        f.on('BEN',(xb,FY),'idle',-1,emo='happy' if caught else 'neutral',blink=1,reach={'l':(-.36,-.62) if kind!='melon2' else (-.12,-1.12),'r':(.12,-1.12) if kind=='melon2' else (.14,-.4)},after=lambda c,r:thing(c,r))
        def thing(c,r):
            hx,hy=r['hands']['l'];
            if kind=='melon2':hx=(hx+r['hands']['r'][0])/2
            x=x0+90+(hx-x0-90)*u;y=FY-300+(hy-size*.42-FY+300)*u-arc*4*u*(1-u)*.55
            if kind=='shoe':
                c.save();c.translate(x,y);c.rotate(0 if caught else f.t*9);box(c,-48,-22,96,40,'fff9f2',16,4);box(c,-52,8,104,16,'3f9a55',7,3);c.restore()
            else:
                c.save();c.translate(x,y);c.rotate(0 if caught else f.t*5);T.thing(c,'melon',0,0,size);c.restore()
        f.on('OMAR',(x0,FY+8),'throw' if u<.45 else 'idle',1,emo='focused' if u<.6 else 'surprise')
    return go
def cactus(f):
    f.on('BEN',(1480,FY),'idle',-1,emo='neutral',blink=1 if f.t<.6 else 0,look=(-1,0),reach={'l':(-.3,-.55),'r':(.3,-.55)},after=lambda c,r:[T.thing(c,'melon',r['hands'][h][0],r['hands'][h][1]-44,100) for h in 'lr'])
    f.on('OMAR',(1060,FY+8),'idle',1,reach={'r':(.24,-.62),'l':(-.13,-.42)},after=lambda c,r:T.thing(c,'cactus',r['hands']['r'][0],r['hands']['r'][1]-58,104))
line(G,'c03_n3',
 S(FA,V(1100,900,1500),lob('shoe',80),pan=(20,0,1.05)),
 S(FA,V(1130,880,1450),lob('melon',110),pan=(90,0,1.05)),
 S(FA,V(1200,830,1600),lob('melon2',250,arc=420),pan=(30,0,1.05)),
 S(FA,V(1530,800,980),lambda f:cactus2(f),'close'),cues=['a melon','a bigger','you catch'])
def cactus2(f):
    f.on('BEN',(1530,FY),'idle',-1,emo='smile',blink=1,face_roll=.05*sin(f.t*3),reach={'l':(-.12,-1.12),'r':(.12,-1.12)},after=lambda c,r:T.thing(c,'melon',1530,r['hands']['l'][1]-104,250))
line(G,'c03_o1',S(FA,V(1270,850,1080),cactus,pan=(0,0,1.03)))
def no(f):
    f.on('BEN',(1480,FY),'shake_head',-1,look=(-1,0),emo='neutral',reach={'l':(-.3,-.55),'r':(.3,-.55)},after=lambda c,r:[T.thing(c,'melon',r['hands'][h][0],r['hands'][h][1]-44,100) for h in 'lr'])
line(G,'c03_b1',S(FA,V(1480,830,820),no,'close'))
def decks(f):
    u=f.p*2;i=min(1,int(u));v=u-i
    a,b=((390,1200),(1200,2010))[i]
    f.jump(.3+.7*v,a,b,894,17,runup=60)
def sockline(f):
    f.jump(.3+.62*f.p,1200,2010,894,17,runup=60)
    def spray(c):
        for i in range(16):
            v=(f.t*1.3+i*.37)%1;x=1290+i*42;oval(c,x,1010-150*v*(1-v)*2.2-20*(i%3),9,9,'eafcff',0,.85)
    f.put(1250,spray)
line(G,'c03_n4',
 S(H,(1200,700,.86),decks,'wide',air=True,pan=(50,20,1.08)),
 S(H,V(1450,740,1350),sockline,air=True,pan=(260,0,1.04)),cues=["you don't"])
def party(f):
    f.town([(330,1190),(560,1222),(1540,1185),(1790,1215),(2020,1190)],['dance','cheer','clap','dance'],lambda i:1 if i%2 else -1,1,emo='happy')
    f.on('MAYOR',(1130,1210),'cheer',1,emo='happy')
def bake(f):
    def ice(c,r):
        x,y=1330,985;T.thing(c,'cake',x,y,300,f.t)
        hx,hy=r['hands']['r'];poly(c,[(hx-24,hy-66),(hx+34,hy-52),(hx+20,hy+44)],'fff7da',4)
    f.put(1130,lambda c:(box(c,930,1088,860,260,'b56743',12,6),box(c,910,1062,900,44,'f5bd77',10,5))[0])
    f.on('BAKER',(1080,1270),'idle',1,z=1100,emo='happy',look=(.8,.6),reach={'r':(.3,-.54+.03*sin(f.t*9)),'l':(-.13,-.45)},after=ice)
line(G,'c03_n5',
 S(E_,'wide',party,'wide',pan=(0,0,1.09)),
 S('si_gladys:dusk','wide',lambda f:sunday(f),'wide',pan=(0,-40,1.14)),
 S(E_,V(1230,980,900),bake,'close',pan=(20,0,1.06)),cues=['on sunday','the baker'])
def sunday(f):
    f.put(1000,lambda c:(stroke(c,[(120,850),(2280,850)],'7a4b35',7),box(c,560,852,1280,150,'c43b4c',10,5),label(c,'SUNDAY: GLADYS IS 100!',1200,930,80,'ffe7a6'))[0])
def no_cake(f):
    x=1010+240*f.p
    f.on('OMAR',(1560,1210),'idle',-1,emo='happy',reach={'l':(-.22,-.55)},after=lambda c,r:T.thing(c,'cake',r['hands']['l'][0],r['hands']['l'][1]-30,110,f.t))
    f.walk('ROSIE',820,1330,1225,emo='focused',look=(.2,.9))
    f.town([(420,1195),(2020,1200)],'dance',-1,6,emo='happy')
def kneel(f):
    f.on('ROSIE',(1200,1225),'kneel',1,lean=.03+.02*sin(f.t*3.5),emo='focused',look=(.3,.9),reach={'r':(.26,-.05),'l':(-.05,-.3)})
def print_(both):
    def go(f,c):
        grad(c,0,0,1920,1080,'8d6f7a','c79a86')
        for j in range(5):
            for i in range(9):box(c,-140+i*250+(j%2)*120,20+j*220,240,210,('b28a83','a87f7c','bd9488')[(i+j)%3],22,5)
        T.handprint(c,960,560,1250 if both else 1100,.1+.9*f.p,both=both)
        n=int((7 if both else 3)*f.u(.35,.95))
        for i in range(n):stroke(c,[(250+i*60,860),(262+i*60,960)],'fff7da',14)
    return go
line(G,'c03_n6',
 S(E_,V(1260,980,1300),no_cake,pan=(60,0,1.05)),
 S('si_town:dusk',V(1200,1060,760),kneel,'close',pan=(0,30,1.1)),
 ins(print_(False)),ins(print_(True),pan=(0,0,1.1)),cues=['every evening','last week','tonight'])
TU='si_tunnel:day'
def tun_start(f):
    f.on('ROSIE',(560,1170),'idle',1,emo='focused',reach={'r':(.4,-.62),'l':(-.12,-.42)})
    f.on('BEN',(1010,1175),'idle',1,emo='surprise',mouth=0,after=cheeks)
def cheeks(c,r):
    x,y,R=r['head']
    for d in (-1,1):oval(c,x+d*R*.5+R*.12,y+.42*R,R*.24,R*.2,'f0b592',3)
def breath(f,x0,rider=None,speed=1):
    if rider:f.carry(x0,1175,17,1,'walk',rider,travel=True,speed=1.35,ben=dict(emo='focused'),after=lambda c,a,b:(cheeks(c,a),metro(c,f,b)))
    else:f.walk('BEN',x0,3000,1175,'run',emo='focused',after=cheeks)
def metro(c,f,r):
    x,y,R=r['head'];T.thing(c,'metronome',x+R*2.5,y-R*.5,R*1.7,f.t)
    stroke(c,[(x+R*.9,y+R*1.5),(x+R*2.4,y+R*.35)],'51394a',R*.46);stroke(c,[(x+R*.9,y+R*1.5),(x+R*2.4,y+R*.35)],'c092ca',R*.38)
def teacher(f):
    f.on('PIANO',(1250,1175),'idle',-1,reach={'l':(-.22,-.6),'r':(.13,-.4)},after=lambda c,r:T.thing(c,'metronome',r['hands']['l'][0],r['hands']['l'][1]-40,92,f.t))
    f.on('BEN',(930,1180),'idle',1,emo='shock',look=(.6,-.4))
    f.on('ROSIE',(640,1185),'idle',1,emo='smile',reach={'r':(.36,-.6)})
line(G,'c03_n7',
 S(TU,V(860,930,1200),tun_start,pan=(60,0,1.05)),
 S(TU,V(1200,860,1600),lambda f:breath(f,120),track=lambda u,T:(min(1560,820+640*u),850)),
 S(TU,V(960,890,1120),teacher,'close'),
 S(TU,V(1000,880,1500),lambda f:breath(f,560,'PIANO'),pan=(360,0,1.08)),cues=['hold your','now do','the piano'])
def scatter(f):
    for i,n in enumerate(P.KIDS[:10]):
        d=1 if i%2 else -1
        f.walk(n,1200+d*(90+60*(i//2)),1200+d*3000,1180+14*(i%4),'run',d,1+.06*(i%3),name=n,emo='happy')
    f.on('BEN',(1200,1262),'facepalm',1,lean=.02*sin(f.t*4),emo='smile')
def under(f,c):
    grad(c,0,0,1920,1080,'2b2340','4c3550');box(c,-80,-60,2080,330,'b56743',10,8);box(c,-80,230,2080,50,'7d4430',6,6)
    for x in (60,1720):box(c,x,250,120,900,'8a4a35',8,6)
    rect(c,0,980,1920,120,'6a5260')
    a=f.word('children') if 0 else f.t
    z=.7+.3*f.u(0,.3)
    halo(c,960,760,560,430,'ffd98a',.4)
    P.person(c,'KID11',960,1180,f.t,1,3.1*z,'crouch' if 0 else 'idle',emo='scared' if f.p<.6 else 'happy',mouth=.8 if .55<f.p<.7 else 0,root_y=.28,reach={'l':(-.12,-.2),'r':(.14,-.2)})
    if f.p>.55:
        v=(f.p-.55)/.45
        for i in range(16):a=i*2.4;q=v**.5;oval(c,1010+(150+(i%5)*70)*q*cos(a),740+(90+(i%4)*50)*q*sin(a),(70+(i%3)*22)*q,(62+(i%3)*20)*q,'fff7da',0,.75*(1-v))
def found(f):
    for i,n in enumerate(P.KIDS):
        f.on(n,(560+118*i,1170+22*(i%2)),('cheer','laugh','idle')[i%3],1,emo='happy',name=n)
    f.on('BEN',(1900,1200),'proud',-1,emo='happy')
    f.on('ROSIE',(400,1230),'idle',1,emo='neutral',reach={'r':(.2,-.62)},after=lambda c,r:T.thing(c,'watch',r['hands']['r'][0],r['hands']['r'][1]-20,84,value='4:00'))
line(G,'c03_n8',
 S(N,V(1200,980,1500),scatter,pan=(0,0,1.05)),ins(under),
 S(N,(1130,850,.95),found,'wide',pan=(0,40,1.08)),cues=['with eleven','you find'])
def slow_(f):
    f.on('BEN',(1530,1200),'idle',-1,emo='happy' if f.t<.7 else 'sad',look=(-1,0))
    f.on('ROSIE',(1210,1230),'idle',-1,emo='neutral',face_yaw=.15,look=(0,.8),reach={'l':(-.1,-.52),'r':(.14,-.5)},after=lambda c,r:T.thing(c,'watch',r['hands']['r'][0],r['hands']['r'][1]-16,84,value='4:00'))
line(G,'c03_r1',S(N,V(1340,970,760),slow_,'close'))
line(G,'c03_n9',ins(lambda f,c:(blur(c,'3d3354','8a5a6c','ffc46a'),T.tick(c,900,700,820,-f.u(.1,.8),'hide'))[0]))

WAIVE={'HANDS_LOW':{'c03_n7_04'},'ARM_DIR':{'c03_n1_01','c03_n1_02','c03_n1_03','c03_o1_01','c03_b1_01'}}  # piggyback; arms spread like wings
