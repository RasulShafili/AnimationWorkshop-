from si_kit import *
G=globals()
Y=1195
D='si_town:day';H='si_harbour:day';UP='si_steps:day+side';OLD='si_steps:dusk+side'
def marks(f):
    def go(c):
        for j in (0,1):
            stroke(c,[(1150+26*j,470),(1105+36*j,560),(1010+50*j,700),(900+70*j,860),(820+95*j,1010),(900+105*j,1140)],'6b4a4c',9,.6)
        T.van(c,1010,1185,.7,-1,1)
    f.put(1185,go)
    f.on('OMAR',(1330,1230),'idle',-1,emo='surprise',look=(-.5,-.9),face_roll=-.1)
    f.carry(1620,1220,17,-1,girl=dict(emo='neutral'),ben=dict(emo='surprise'))
def banner(f):
    def go(c):
        x=1200;w=1250*f.u(0,.5)
        stroke(c,[(120,860),(2280,860)],'7a4b35',7)
        box(c,x-w/2,862,w,150,'c43b4c',10,5)
        if f.p>.35:label(c,'100 YEARS OF NOTHING',x,940,84,'ffe7a6')
    f.put(1000,go)
line(G,'c02_n1',
 S(D,(1200,675,.86),marks,'wide',pan=(20,-230,1.75)),
 S('si_gladys:day','wide',banner,'wide',pan=(0,-30,1.1)),
 S('si_gladys:day','socks',lambda f:None,pan=(700,0,1.02)),cues=["that's the",'the whole'])
def plate(f,c):
    blur(c,'f2b56a','ffe2a8');c.save();c.translate(1480,980);c.scale(3.4,3.4);T.van(c,-260,0,1,1,1);c.restore()
    x=640+190*sin(f.t*4.5);arm(c,-140,1180,x-120,860,'3b8f4a',210);__import__('la_hands').ball(c,x,760,150,DARK,7)
def check_arm(f):
    f.on('BEN',(1330,Y+10),'idle',-1,emo='surprise',face_yaw=-.4,look=(-.6,.4),reach={'l':(-.26,-.62)})
    def tape(c,r):
        a=r['hands']['r'];b=f.s.rigs['BEN']['hands']['l'] if 'BEN' in f.s.rigs else a
        x,y=1330-62,Y-215
        stroke(c,[a,(x-6,y+6),(x+44,y-14)],'5c3b23',15);stroke(c,[a,(x-6,y+6),(x+44,y-14)],'ffd23f',11)
    f.on('OMAR',(1110,Y+22),'idle',1,emo='focused',look=(.7,-.1),reach={'r':(.24,-.52),'l':(-.05,-.4)},after=tape)
def again(f):
    f.put(Y-3,lambda c:T.van(c,1260,Y,f.k(Y),-1,1))
    f.on('BEN',(1700,Y+5),'idle',-1,emo='neutral',look=(-.8,0))
    f.on('OMAR',(1430,Y+22),'idle',-1,emo='shock',lean=-.16,look=(-.8,.1),reach={'l':(-.17,-.5),'r':(.13,-.47)},after=lambda c,r:T.thing(c,'clipboard',*r['hands']['l'],92,f.t))
line(G,'c02_n2',ins(plate),S(D,V(1210,1010,760),check_arm,'close'),S(D,V(1330,1010,1180),again,pan=(-50,0,1.08)),cues=['he checks your','he checks the'])
HY=1200
def show_boat(f):
    f.put(1130,lambda c:T.boat(c,1560,1150,.86,1,f.t))
    f.on('OMAR',(980,HY),'idle',1,emo='happy',reach={'r':(.42,-.62),'l':(-.14,-.45)},after=lambda c,r:T.thing(c,'clipboard',*r['hands']['l'],92,f.t))
    f.on('BEN',(690,HY),'idle',1,emo='surprise',look=(.9,0))
line(G,'c02_o1',S(H,V(1060,980,1300),show_boat,pan=(40,0,1.04)))
def hoist(a,b,emo='focused'):
    def go(f):
        u=a+(b-a)*f.u(.05,.9)
        f.put(HY,lambda c:f.s.rigs.__setitem__('BEN',T.lift_boat(c,1200,HY,u,f.k(HY),1)))
        if f.g.size=='wide':f.on('OMAR',(520,HY+30),'idle',1,emo='shock',look=(.7,-.7))
    return go
line(G,'c02_n3',
 S(H,V(1230,900,1500),hoist(0,1),pan=(0,-60,1.0)),
 S(H,V(1170,470,800),hoist(1,1),'close',pan=(40,0,1.04)),
 S(H,(1200,700,.86),hoist(1,1),'wide',pan=(0,-30,1.12)),cues=['his uncle','he doesn’t' if 0 else "he doesn't"])
def hands(f):
    f.put(1130,lambda c:T.boat(c,1700,1150,.86,1,f.t))
    f.on('BEN',(1130,HY),'look_in_hand',1,emo='surprise')
line(G,'c02_n4',
 S(H,V(1230,900,1450),hoist(1,0),pan=(0,70,1.05)),
 S(H,V(1140,860,860),hands,'close',pan=(0,-20,1.06)),
 S('si_steps:sunrise+side',V(1100,620,620),lambda f:f.climb(9+f.t/STEP,girl=dict(emo='smile',look=(.9,.1))),'close',track=follow(9,up=360,lead=10)),
 cues=['when do','oh'])
def first_ask(f):
    f.on('LBEN',(1010,1075),'crouch' if f.p>.55 else 'idle',1,emo='smile',k=f.k(1075))
    f.on('ROSIE4',(1290,1080),'idle',-1,emo='happy',reach={'l':(-.27,-.74+.03*sin(f.t*7)),'r':(.02,-.78)})
AT={}
def older(age,first):return lambda f:f.climb(first+f.t/STEP,age)
def strip(ages,first):
    def go(f):f.climb(first+f.t/STEP,ages[min(len(ages)-1,int(f.p*len(ages)))])
    return go
line(G,'c02_n5',
 S('si_steps:dusk',V(1150,960,760),first_ask,mem=True),
 S(OLD,V(900,800,860),older(7,2),mem=True,track=follow(2,up=165,lead=30)),
 S(OLD,V(900,800,940),strip([7,10],8),mem=True,track=follow(8,up=195)),
 S('si_steps:day+side',V(900,800,1080),strip([13,17],13),track=follow(13,up=225)),
 cues=['the next day','and every','a tiny'])
KIT='si_home:dusk+kitchen'
def dinner(f,catches=False):
    f.sit('BEN','table_l',d=1,over=dict(emo='smile' if catches else 'neutral',face_yaw=-.5 if not catches else .1,look=(-.5,.6) if not catches else (0,.8)))
    f.sit('ROSIE','table_r',d=-1,over=dict(emo='smile',look=(-1,0),reach={'l':(-.2,-.5-.12*abs(sin(f.t*4)))}))
    def peas(c):
        for i in range(3 if catches else 2):
            u=(f.t*1.25+i*.4)%1
            x0,y0,x1,y1=1712,820,1592,705
            if u<.8:v=u/.8;pea_dot(c,x0+(x1-x0)*v,y0+(y1-y0)*v-120*v*(1-v),8,(34,14))
            elif not catches:pea_dot(c,x1-40*(u-.8)*5,y1-30*(u-.8)*5+60*(u-.8)**2*25,8)
    f.put(1400,peas)
def floor_peas(f,c):
    wood(c,'e0a35e','f3cf8e')
    for r,col in ((300,'f7f1e4'),(210,'fffdf5')):oval(c,560,560,r,r*.86,col,6)
    label(c,'NO PEAS',560,560,70,'8aa94e')
    n=int(16*f.u(0,.8))
    for i in range(n):x=900+i*62;pea_dot(c,x,610+90*sin(i*.8)-14*abs(sin(f.t*9+i)),25)
def slow(f):
    f.put(1100,lambda c:(T.thing(c,'cake',1660,880,170,f.t),label(c,'12',1660,1000,60,'c43b4c')))
    def go(c):r,_=T.pea(c,1230,1230,.1+.86*f.p,-1,f.k(1230)*.86,'catch',f.t);f.s.rigs['BEN']=r
    f.put(1230,go)
line(G,'c02_n6',
 S(KIT,V(1640,800,900),dinner,pan=(-20,0,1.06)),ins(floor_peas),
 S(KIT,V(1190,900,1000),slow,'close',pan=(20,0,1.1)),
 S(KIT,V(1640,790,640),lambda f:dinner(f,True),'close'),cues=['you always','nobody','since'])
GD='si_garden:day'
def lava_game(f):
    f.on('LBEN',(560,855),'idle',1,emo='happy',reach={'r':(.3,-.8+.05*sin(f.t*8))})
    f.on('ROSIE4',(1800,855),'cheer',-1,emo='happy')
def game(a,b):
    def go(f):
        f.jump(a+(b-a)*f.p,640,1680,855,7,miss=True,rise=-285)
        f.on('ROSIE4',(1845,855),'idle',-1,emo='focused',look=(-1,.1))
    return go
def foot(f,c):
    blur(c,'8fc56a','cfe59a');box(c,-60,560,1240,470,'f5c469',60,8)
    for i in range(3):oval(c,180+i*380,790,20,20,'c98a3c',3)
    box(c,1500,300,600,900,'e98a94',10,8);label(c,'HOUSE',1700,430,64,'fff2cf')
    x=560+60*min(1,f.p*4);box(c,x-250,480,360,120,'fff9f2',50,8);box(c,x-260,565,390,46,'5f9ae6',20,6);stroke(c,[(x-170,60),(x-150,520)],'51394a',130);stroke(c,[(x-170,60),(x-150,520)],'5b566a',116)
    if f.p>.25:
        stroke(c,[(700,680),(1490,680)],'c43b4c',12)
        for a in (700,1490):stroke(c,[(a,640),(a,720)],'c43b4c',12)
        label(c,'1 FOOT',1095,630,74,'c43b4c')
line(G,'c02_n7',
 S(GD,'wide',lava_game,'wide',mem=True,pan=(0,0,1.08)),
 S(GD,V(1200,800,1900),game(0,.62),mem=True,air=True,pan=(60,0,1.05)),
 S(GD,V(1420,900,1300),game(.55,1),mem=True,air=True,pan=(40,30,1.05)),
 ins(foot,mem=True),cues=['the floor','you jump','you always'])
def again2(f):
    f.on('LBEN',(1520,1140),'shame',1,emo='sad',look=(.6,-.7))
    f.on('ROSIE4',(1800,855),'idle',-1,k=f.k(855)*1.15,reach={'l':(-.4,-.34),'r':(.1,-.4)},emo='angry')
line(G,'c02_r1',S(GD,V(1690,880,900),again2,mem=True))
def big_whistle(f):
    def w(c,r):
        (a,b),(p,q)=r['hands']['l'],r['hands']['r'];P.whistle(c,(a+p)/2,(b+q)/2,140)
    f.on('ROSIE4',(1800,855),'idle',-1,k=f.k(855)*1.15,cord=False,emo='smile',face_yaw=-.1,reach={'l':(-.17,-.44),'r':(.13,-.44)},after=w)
line(G,'c02_n8',S(GD,V(1800,770,470),big_whistle,'close',mem=True,pan=(0,0,1.1)))

WAIVE={'HANDS_LOW':{'c02_n1_01','c02_n4_03','c02_n5_02','c02_n5_03','c02_n5_04'},'POP':{'c02_n5_03','c02_n5_04'},'HEAD_EDGE':{'c02_n1_01'},'TEXT_OUT':{'c02_n7_04'}}  # piggyback; the two grow up inside the shot; tilt up to Gladys
