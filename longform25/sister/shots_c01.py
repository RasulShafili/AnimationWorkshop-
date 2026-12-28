from si_kit import *
G=globals()
UP='si_steps:sunrise+side'
def st(f,first):return first+f.t/STEP
def pair(first,**kw):return lambda f:f.climb(st(f,first),**kw)

line(G,'c01_n1',
 S(UP,V(700,800,1050),lambda f:f.climb(st(f,1.2),ben=dict(emo='focused'),girl=dict(emo='happy',face_yaw=.3)),track=follow(1.2)),
 S(UP,V(1100,620,760),lambda f:f.climb(st(f,7.6),girl=dict(emo='smile',look=(.7,-.3))),'close',track=follow(7.6,up=330,lead=20)),
 S(UP,'poster',lambda f:f.climb(st(f,11)),'wide',pan=(110,-40,1.16)),
 cues=['on your back','up three'])
line(G,'c01_r1',S(UP,V(1500,600,560),lambda f:f.climb(st(f,6),girl=dict(emo='sad',face_yaw=.34,face_roll=.16)),'close',track=follow(6,up=400,lead=-10)))
def grow(first,age):return lambda f:f.climb(st(f,first),age)
line(G,'c01_n2',
 S('si_steps:day+side',V(900,800,900),grow(4,7),mem=True,track=follow(4,up=170)),
 S(UP,V(900,800,1000),grow(4+1.2/STEP,17),track=follow(4+1.2/STEP)),cues=['tired'])

Y=1195
def van_far(f):
    u=f.p;x=560+470*u*u;y=1010+110*u;k=.3+.42*u
    f.put(y,lambda c:T.van(c,x,y,k,-1,roll=-f.t*9))
    f.carry(1960,Y,17,-1,ben=dict(emo='surprise'),girl=dict(emo='neutral'))
def cab(f,c):
    c.translate(18*sin(f.t*31),9*sin(f.t*47))
    grad(c,-60,-60,2040,900,'5ec0e6','bfe9ee')
    z=1+.9*f.p
    c.save();c.translate(960,520);c.scale(z,z)
    for i in range(7):
        x=-900+300*i;box(c,x,-230-40*(i%3),210,470,('f49bb0','f7b7a8','ee8296')[i%3],8,4)
        for j in range(4):box(c,x+30+(j%2)*90,-170+(j//2)*130,58,80,'fff1c4',5,3)
    poly(c,[(-150,240),(150,240),(700,900),(-700,900)],'e8c9b4',4)
    stroke(c,[(0,250),(0,800)],'fff6df',16,.8);c.restore()
    for x in (-60,1810):box(c,x,-80,170,1260,'d97b30',20,6)
    box(c,-60,-90,2040,150,'d97b30',20,6);box(c,-60,800,2040,400,'8a4a35',30,7)
    box(c,1180,850,420,130,'5b3b3c',18,5)
    for i in range(3):oval(c,1270+i*120,915,38,38,'ffe3a0',4)
    c.save();c.translate(640,870);c.rotate(3.4*sin(f.t*5.2))
    oval(c,0,0,275,275,'3b3038',0);oval(c,0,0,222,222,'8a4a35',0)
    for a in (0,2.1,4.2):c.save();c.rotate(a);box(c,-26,0,52,240,'3b3038',14,0);c.restore()
    oval(c,0,0,72,72,'ffca4e',6);c.restore()
    box(c,1330,640,300,170,'fff7e0',16,5);label(c,'NO DRIVER',1480,725,40,'b3362f')
def van_near(f):
    x=1500;k=f.k(Y);front=250+640*f.p
    f.put(Y+3,lambda c:T.van(c,front,Y,k,-1,roll=-f.t*11))
    f.carry(x,Y,17,-1,ben=dict(emo='shock'),girl=dict(emo='neutral',face_yaw=-.2,look=(-1,0)))
line(G,'c01_n3',
 S('si_town:day','wide',van_far,'wide',pan=(60,30,1.12)),
 ins(cab,pan=(0,0,1.08)),
 S('si_town:day',V(1180,960,1560),van_near,pan=(120,0,1.1)),cues=['bread van','straight'])

SX=1420
def stop(a,b,e=1):
    def go(f):
        def paint(c):
            rb,rr=T.stop_van(c,SX,Y,a+(b-a)*min(1,f.p*e),-1,f.k(Y));f.rigs(rb,rr)
        f.put(Y,paint)
    return go
line(G,'c01_n4',
 S('si_town:day',V(1230,1000,1250),stop(.05,.56),pan=(-40,0,1.1)),
 S('si_town:day',V(1290,960,800),stop(.56,.86,1.6),'close'),
 S('si_town:day',V(1000,960,1660),stop(.86,1,2),pan=(60,0,1.05)),
 S('si_town:day',V(1475,1050,400),stop(1,1),'close',pan=(12,-30,1.06)),
 cues=['the van','the other','lunch box'])
def after_van(f,**kw):
    f.put(Y-2,lambda c:T.van(c,SX-1.05*182,Y,f.k(Y),-1,1))
    f.carry(SX+40,Y,17,-1,**kw)
line(G,'c01_b1',S('si_town:day',V(1450,890,720),lambda f:after_van(f,ben=dict(emo='surprise',face_yaw=.25,reach={'r':(-.34,-.62)}),girl=dict(emo='neutral',face_yaw=-.3,blink=.5<f.t<.7))
 ,'close',pan=(0,0,1.05)))
def stare(f):
    f.put(1010,lambda c:None)
    f.on('BAKER',(300,1012),'idle',1,z=1000,emo='shock',reach={'r':(.25,-.62)})
    f.town([(150,1175),(330,1200),(520,1165),(690,1205),(2160,1180),(2290,1215)],['surprised','idle','hands_on_head','idle'],lambda i:1 if i<4 else -1,2,emo=lambda i:('shock','surprise')[i%2])
    f.put(1230,lambda c:T.van(c,1180,1230,.62,-1,1))
    f.carry(1430,1235,17,-1,ben=dict(emo='surprise',face_yaw=-.1),girl=dict(emo='neutral'))
def notice(f):
    f.on('BEN',(1230 if f.g.size=='close' else 1370,Y+20),'look_in_hand',-1)
    def book(c,r):
        x,y=r['hands']['l'];T.notebook(c,x,y-34*f.u(0,.4),96)
    f.on('ROSIE',(1620,Y+30),'idle',-1,emo='smile',look=(-.2,.9),reach={'l':(-.13,-.5),'r':(.1,-.42)},after=book)
def tick(entry='van',a=0,b=1,bg=('e98fae','f6c9b4'),w=820):
    def go(f,c):
        blur(c,*bg);T.tick(c,900,700,w,a+(b-a)*ramp(f.p,.12,.72),entry)
    return go
line(G,'c01_n5',
 S('si_town:day','wide',stare,'wide',pan=(-10,20,1.08)),
 S('si_town:day',V(1640,985,560),notice,'close'),
 S('si_town:day',V(1520,1010,900),notice),
 ins(tick(),pan=(30,20,1.1)),cues=['only rosie','she takes','and she'])
def shield(f):
    f.on('BEN',(1380,Y+10),'look_around',-1,emo='surprise')
    def book(c,r):
        x,y=r['hands']['r'];T.notebook(c,x+4,y-44,132,'times')
    f.on('ROSIE',(1640,Y+30),'idle',1,emo='smile',face_yaw=-.35,look=(-.9,0),reach={'l':(.02,-.62),'r':(.2,-.6)},after=book)
def twelve(f,c):
    blur(c,'f4a7bd','ffe0b8');box(c,420,150,1080,800,'fff7da',26,8);box(c,420,150,1080,150,'ef76a1',26,8)
    label(c,'DAYS LEFT',960,228,84,'fff7da')
    n=sum(f.p>.1+.02*i for i in range(12))
    for i in range(12):
        x=560+(i%6)*160;y=450+(i//6)*210
        box(c,x-62,y-70,124,140,'ffd36b' if i<n else 'f0e4c4',14,5);label(c,str(12-i),x,y+4,70,'51394a')
    c.save();c.translate(960,860);palm(c,330,-10,5.2,.2);c.restore()
def snap(f):
    f.on('BEN',(1385,Y+10),'idle',1,emo='surprise',lean=.12)
    def book(c,r):
        x,y=r['hands']['l'];T.notebook(c,x+16,y+34,136)
    f.on('ROSIE',(1640,Y+30),'idle',-1,emo='smile' if f.p<.55 else 'happy',reach={'l':(-.1,-.44),'r':(.08,-.4)},after=book)
line(G,'c01_n6',
 S('si_town:day',V(1530,985,900),shield,pan=(20,0,1.06)),
 ins(twelve),S('si_town:day',V(1560,940,640),snap,'close'),cues=["you've got",'and she'])

WAIVE={'HANDS_LOW':{'c01_n1_01','c01_n1_02','c01_n1_03','c01_r1_01','c01_n2_01','c01_n2_02','c01_n3_01','c01_n3_03','c01_n5_01'}}  # piggyback: Ben holds her legs, seen from the side
