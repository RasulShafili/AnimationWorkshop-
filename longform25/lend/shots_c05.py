"""A story grows. Saturday, six o'clock, nobody comes."""
from ld_kit import *
G=globals()
PROM='ld_prom:day';LIBD='ld_lib:day';LIBG='ld_lib:day+gold';LIBK='ld_lib:day+dusk';LANE='ld_lane:day'
def bed(f,c):
    grad(c,0,0,1920,800,'cfe6da','eef4e2')
    for x in range(0,1920,120):rect(c,x,0,5,800,'b7d2c4')
    rect(c,0,790,1920,290,'b98458');[stroke(c,[(0,850+60*i),(1920,850+60*i)],'946343',5) for i in range(4)]
    box(c,1330,150,330,330,'fffdf6',10,8);grad(c,1348,168,294,294,'8fd6e0','dff7f0');stroke(c,[(1495,160),(1495,470)],'fffdf6',14)
    box(c,300,420,60,500,'946343',12,8);box(c,1240,560,60,360,'946343',12,8)
    box(c,350,640,900,190,'fffdf6',30,8);box(c,520,620,740,220,'2fa7a0',34,8)
    for i in range(3):stroke(c,[(560,670+50*i),(1220,670+50*i)],'5cc9bf',9)
    box(c,370,560,220,110,'fff6dd',36,7)
    box(c,1420,640,240,280,'a4623c',10,7);oval(c,1540,610,60,60,'fff6dd',7);stroke(c,[(1540,610),(1540,575)],'26384a',6);stroke(c,[(1540,610),(1566,622)],'26384a',6)
    stroke(c,[(420,300),(420,250)],'946343',10);box(c,395,235,50,20,'946343',5,4)
def boat(f):
    y=738+6*sin(1.6*f.t)
    def g(c):
        T.boat(c,1740,y,122,1,'FINN');stroke(c,[(1512,y-92),(1440,790)],'fff6dd',7)
        for j in range(3):stroke(c,[(1540+x*20,728+13*j+4*sin(x*.8+2*f.t+j)) for x in range(21)],('8fe3e2','1b9aa8','1591a4')[j],(6,16,18)[j])
    f.put(60,g)
    f.on('BEN',(1180,1100),view='back',d=1);f.on('OMAR',(1010,1110),view='back',d=1)
def tools(f,c):
    grad(c,0,0,1920,1080,'e0b987','c98f5c')
    for x in range(60,1920,90):
        for y in range(60,1080,90):oval(c,x,y,7,7,'8a5636',0,.5)
    def saw(c):box(c,-160,-40,80,80,'d8435a',14,7);poly(c,[(-80,-34),(200,-14),(200,14),(-80,34)],'cfd8de',7)
    def span(c):stroke(c,[(0,-130),(0,130)],'8d98a6',34);oval(c,0,-150,44,44,'8d98a6',7);oval(c,0,-160,18,24,'d2a06c',0);oval(c,0,150,40,40,'8d98a6',7)
    for x,y,g in((420,360,saw),(1520,540,span)):c.save();c.translate(x,y);g(c);c.restore()
    c.save();c.translate(960,820);c.scale(6.2,6.2);c.set_dash([5,4]);c.set_source_rgba(1,.99,.95,1);c.set_line_width(2.6)
    c.rectangle(-26,-84,52,28);c.stroke();c.rectangle(-5,-56,10,60);c.stroke();c.set_dash([]);c.restore()
    box(c,790,900,340,96,'fff6dd',12,6);label(c,'BIG HAMMER',960,964,46,'26384a')
line(G,'c05_n1',ins(bed,push=1.22,transition='in'),IN(PROM,V(1420,840,1200),boat,1.25),ins(tools,push=1.35),cues=["his boat's",'but his'])

def gossip(f):
    for i,(w,x,d) in enumerate((('TOWN6',1180,1),('TOWN5',1390,-1),('BAKER',1640,1),('TOWN14',1850,-1))):
        talk=i in(0,2)
        f.on(w,(x,1190),'whisper' if talk else 'idle',d=d,emo='surprise' if not talk else 'neutral',look=(.7*d,0),lean=.03*d+.018*sin(2.6*f.t+i),root_y=.006*sin(3.1*f.t+2*i))
def poster(f,c):
    blur(c,'ffb37a','fff0c8');A.poster(c,960,560,2.9,True)
    if f.t<.5:pass
def fairy(f):
    OVER(f,'FINN',760,1190,lambda c,xx,y,m:T.bank(c,xx,y,m*.95),walk='run',speed=.7,emo='happy',look=(.6,0))
line(G,'c05_n2',S(PROM,V(1500,830,1200),gossip,pan=(-120,0,1.14)),ins(poster,push=1.2),
     S(PROM,V(900,680,2000),fairy,mem=True,track=ride('FINN',760,1190,680,'run',.7,140)),cues=['by breakfast','by lunch'])
def nobank(f):
    f.on('BEN',(1430,1190),d=1,emo='neutral',look=(0,0),motion_yaw=0);f.on('OMAR',(1640,1190),d=-1,emo='neutral',look=(-.7,0))
line(G,'c05_n3',IN(PROM,V(1535,860,900),nobank,1.25))
def late(f):
    f.on('BEN',(1430,1190),d=1,emo='sad',look=(.6,.1));f.on('OMAR',(1660,1190),d=-1,emo='smile' if False else 'neutral',look=(-.7,0),shrug=.02)
def angry(f):
    f.on('BEN',(1430,1190),d=1,emo='angry',look=(.8,0),reach={'r':(.24,-.52),'l':(-.16,-.40)},arms_front=True);f.on('OMAR',(1660,1190),d=-1,emo='surprise',look=(-.7,0))
line(G,'c05_o1',IN(PROM,V(1560,820,900),late,1.22));line(G,'c05_b1',IN(PROM,V(1540,790,960),angry,1.16))
def clue(f):
    """a yellow coat between the posts, far away"""
    def go(c):
        x,y=1210,700
        box(c,x-20,y-52,40,56,'f2b134',12,3);oval(c,x,y-68,17,17,'e3a882',3);oval(c,x,y-62,15,10,'ece6dc',0);box(c,x-20,y-90,40,13,'c8553d',5,3)
        oval(c,x,y+4,40,8,'fffdf6',0,.8)
    f.put(60,go)
line(G,'c05_n4',S('ld_beach:day',V(700,560,1700),clue,pan=(360,40,1.35),live=dict(broken=True)))

# ---- Saturday
def fair(f):
    f.town([(760,1180),(1040,1195),(1330,1185),(1620,1195),(1900,1185),(2180,1195)],seed=8,d=lambda i:1 if i%2 else -1,move=['dance','clap','talk'],emo='happy')
def lift(f):
    s=.5+.5*sin(5*f.t)
    f.on('ROSIE',(1010,1010),d=1,emo='sad',look=(.8,.2),z=1020)
    f.on('BEN',(1310,1012),d=-1,z=1021,emo='angry',blush=1,look=(-.1,.9),motion_yaw=0,face_yaw=0,lean=.02*sin(18*f.t),reach={'l':(-.09,-.44),'r':(.09,-.44)},arms_front=True)
    f.put(1090,lambda c:(palm(c,1290,850,1.15,skin='BEN'),palm(c,1330,850,1.15,skin='BEN')))
    f.put(1092,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t,4))
line(G,'c05_n5',S('ld_prom:day+gold_dance',V(1350,760,1700),fair,push=1.22),
     S(LIBD,V(700,540,1100),lambda f:None,pan=(-180,-20,1.35),live=dict(out=lambda f:int(20+79*min(1,1.4*f.p)),minute=900)),
     IN(LIBD,V(1240,790,720),lift,1.35,live=dict(out=99,minute=930,lamp=False)),cues=['every single',"you can't"])
def ready(f,**kw):
    q=dict(emo='smile',look=(.8,.1),reach={'r':(.20,-.52),'l':(-.13,-.40)},arms_front=True,after=held('stamp','r'));q.update(kw)
    f.on('ROSIE',(1130,1010),d=1,z=1020,**q)
NS=dict(out=99,stamp=False)
line(G,'c05_n6',S(LIBG,V(1240,370,560),lambda f:None,pan=(-20,50,1.12),live=dict(minute=1080,**NS)),
     IN(LIBG,V(1160,760,700),ready,1.3,live=dict(minute=1081,**NS)),
     S(LIBG,V(1330,750,1000),lambda f:ready(f,emo='neutral'),pan=(170,-20,.62),live=dict(minute=1090,**NS)),cues=['rosie sits','nobody'])
def past(f,speed=.75,x0=1290):
    fast=speed>1
    def go(c):
        k=f.k(1190);x,t=GX(f,'BAKER',x0,1190,speed=speed)
        r=P.person(c,'BAKER',x,1190,t,1,k,'walk',emo='scared' if fast else 'neutral',look=(-.7,0) if not fast or f.p>.6 else (.8,0),reach={'l':(.16,-.44),'r':(.27,-.42)},arms_front=True)
        f.s.rigs['BAKER']=r
        x_=(r['hands']['l'][0]+r['hands']['r'][0])/2+20;T.flour(c,x_+24,r['hands']['r'][1]+8,k*K.PPM*.55)
        for a in 'lr':T.grasp(c,'BAKER',r,a)
    f.put(1190,go)
    if not fast:f.on('BEN',(1000,1010),d=1,emo='sad',look=(.8,.1),z=1011)
line(G,'c05_n7',S(LIBG,V(1240,360,520),lambda f:None,push=1.2,live=dict(minute=1140,**NS)),
     S('ld_lane:day+gold',V(1330,840,1350),past,pan=(170,0,1.05),live=dict(out=99)),
     S('ld_prom:day+gold',V(1360,840,1150),lambda f:past(f,1.6,700),track=ride('BAKER',700,1190,840,'walk',1.6,110)),
     cues=['you see','he walks'])
def keepers(f):
    OVER(f,'TOWN5',760,1200,lambda c,x,y,m:T.boat(c,x,y,m*.8,1,''),walk='walk',emo='neutral',look=(.8,0),speed=.45)
    OVER(f,'TOWN6',1330,1230,lambda c,x,y,m:T.sofa(c,x,y+.18*m,m*.9),high=True,walk='walk',emo='neutral',look=(.8,.1),speed=.45)
line(G,'c05_n8',S('ld_prom:day+dusk',V(1330,760,1800),keepers,push=1.10,live=dict(posters=[(1010,690,.62,True)])))
def sad(f):f.on('ROSIE',(1130,1010),d=1,z=1020,emo='sad',look=(.2,.8))
line(G,'c05_r1',IN(LIBK,V(1150,760,680),sad,1.25,live=dict(out=99,minute=1200)))
def drawer(f,c):
    u=f.u(.12,.5);v=f.u(.55,.80)
    grad(c,0,0,1920,1080,'7a4a5c','a4623c')
    box(c,300,300,1320,560,'8a4a34',26,10);o=230*(1-v)
    box(c,380,430,1160,300,'3a2230',18,8)
    c.save();c.translate(960,840-560*(1-u));c.scale(3,3);box(c,-46,-14,92,26,'26384a',6,3);box(c,-13,-64,26,52,'c98f5c',6,4);oval(c,0,-72,27,21,'d8435a',4);c.restore()
    if u<1 or f.p<.6:
        y=840-560*(1-u)-215;arm(c,1500,-260,985,y-60,'ee7fb0',130);palm(c,960,y-20,5,skin='ROSIE')
    box(c,340,560+0*o+250-250*v,1240,330,'b9764a',18,9);oval(c,960,725+250-250*v,34,34,'ffc94a',6)
def door(f):
    a=.5+.5*sin(4*f.t)
    f.on('BEN',(1070,1020),d=1,view='back',z=1020,reach={'l':(-.16,-.95+.03*a),'r':(.16,-.95+.03*a)} if False else {'l':(-.19,-.93),'r':(.19,-.93)},lean=.015*sin(15*f.t))
    f.on('ROSIE',(1450,1060),d=-1,emo='sad',look=(-.7,.1))
line(G,'c05_n9',IN(LIBK.replace('day+dusk','night'),V(1160,750,900),lambda f:sad(f),1.2,live=dict(out=99,minute=1290)),
     ins(drawer),IN('ld_lane:night',V(1190,810,950),door,1.35,live=dict(out=99,door=lambda f:.17+.012*abs(sin(7*f.t))),transition='out'),cues=['then she',"and you can't"])
WAIVE={}
