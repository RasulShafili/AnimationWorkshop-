from si_kit import *
G=globals()
HA='si_home:night+hall';BR='si_home:night+ben';RO='si_home:night+rosie'
HY=1180
def booky(page='levels',w=150,up=30,hand='l',**kw):
    def go(c,r):
        x,y=r['hands'][hand];T.notebook(c,x,y-up,w,page,**kw)
    return go
def lamp_bg(c):blur(c,'3b2f4a','a8694f','ffc772',8);halo(c,960,300,1100,800,'ffcf7a',.35)
def bagfall(f):
    u=f.u(.12,.42);x=1500;y=1165
    f.on('BEN',(860,HY),'idle' if f.p<.35 else 'surprised',1,emo='neutral' if f.p<.35 else 'surprise',look=(.8,.4))
    def go(c):
        c.save();c.translate(x,y);c.rotate(-1.45*u)
        box(c,-78,-190,156,190,'d9567f',34,6);box(c,-56,-96,112,82,'ef8fb0',18,5);stroke(c,[(-40,-186),(-30,-226),(30,-226),(40,-186)],'51394a',9);c.restore()
        if u>.9:
            T.notebook(c,x-300,y-6,92);v=clamp((f.p-.42)*3);P.whistle(c,x-200-230*v,y+8,58)
    f.put(y,go)
def pick(f,c):
    lamp_bg(c);box(c,-60,760,2060,400,'7d4a4f',0,0)
    for i in range(9):stroke(c,[(i*240,760),(i*240-120,1120)],'5d3640',5)
    u=f.u(.15,.6);y=850-330*u
    stroke(c,[(870,y+6),(640,y+170+80*u),(760,y+330)],'985525',22);stroke(c,[(870,y+6),(640,y+170+80*u),(760,y+330)],'ffdd47',14)
    P.whistle(c,930,y,330)
    stroke(c,[(1420,y+18),(1160,y)],'51394a',132);stroke(c,[(1420,y+18),(1160,y)],'f2c9a4',120);from la_hands import ball;ball(c,1120,y,104,'f2c9a4',6)
    arm(c,2060,y+210,1420,y+20,'2879dc',210)
def find_book(f):
    f.on('BEN',(1130,HY),'kneel',1,emo='surprise',look=(.5,.9),lean=.12)
    f.put(HY+20,lambda c:(T.notebook(c,1390,HY-26,150),halo(c,1390,HY-40,220,170,'ffd98a',.4)))
line(G,'c04_n1',
 S(HA,V(1200,900,1500),bagfall,pan=(40,20,1.06)),ins(pick),S(HA,V(1240,960,960),find_book,'close',pan=(30,10,1.07)),cues=['you pick','and there'])
def page(name,zoom=(1,1),y=(560,560),w=900,tint=None,**kw):
    """slow camera on one page of the notebook; two thumbs hold it"""
    def go(f,c):
        lamp_bg(c);z=zoom[0]+(zoom[1]-zoom[0])*f.u();Y=y[0]+(y[1]-y[0])*f.u()
        q={k:(v(f) if callable(v) else v) for k,v in kw.items()}
        c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540)
        T.notebook(c,960,Y,w,name,**q)
        c.restore()
        for d in (-1,1):
            X=960+d*(w*z*.5+60);arm(c,X+d*430,1180,X+d*150,1000,'2879dc',210)
            from la_hands import ball;ball(c,X+d*32,905,104,'f2c9a4',6)
    return go
line(G,'c04_n2',
 ins(page('levels',(1.12,1.12),(800,800))),ins(page('levels',(1.12,1.12),(740,380))),ins(page('index',(1.3,1.3),(900,250)),pan=(0,0,1)),
 cues=['level two','there are'])
def times(f,c):
    page('times',(1.05,1.12),(600,560))(f,c)
    for i in range(3):
        v=(f.t*.9+i/3)%1
        if f.p<.75:
            X=1300-700*v;poly(c,[(X,110),(X+230*(1-v),90),(X+230*(1-v),980),(X,1010)],'fff0c4',4)
def sunday_page(f,c):
    page('entry',(1.05,1.15),(620,560),entry='comic')(f,c)
    for i in range(30):x=(i*173)%1920;y=(i*311+f.t*900)%1150;stroke(c,[(x,y),(x-9,y+52)],'a9c9ee',4,.45)
line(G,'c04_n3',ins(times),ins(sunday_page),cues=['every rainy'])
ME='si_home:day+ben'
def comic(c,x,y,w,t=0):
    box(c,x-w/2,y-w*.36,w/2,w*.72,'ffcd60',5,4);box(c,x,y-w*.36,w/2,w*.72,'fff3cf',5,4)
    for i in range(4):
        X=x-w*.44+(i%2)*w*.22;box(c,X,y-w*.3+(i//2)*w*.32,w*.19,w*.27,('ef7f6a','7fc4d8','9ccc6a','f7b2c6')[i],3,2)
def ill(f):
    f.sit('ROSIE10','bed',d=-1,over=dict(emo='happy',mouth=.5+.4*sin(f.t*13),face_roll=.08*sin(f.t*5),reach={'l':(-.17,-.5),'r':(.06,-.5)}),after=lambda c,r:comic(c,(r['hands']['l'][0]+r['hands']['r'][0])/2,r['hands']['l'][1]-14,132))
    def bed(c):
        c.save();c.rectangle(0,0,2400,960);c.clip();c.translate(545,905);r=P.person(c,'BEN',60,132,f.t,1,.86*f.k(1000),'idle',no_shadow=True,emo='smile' if f.p>.4 else 'sad',look=(.8,-.1),reach={'l':(-.1,-.42),'r':(.12,-.42)},face_roll=-.1);c.restore()
        box(c,440,868,330,150,'7fc7b8',26,5);box(c,440,868,330,34,'fff7e6',16,4)
        x,y,R=r['head'];x+=545;y+=905
        T.stroke if 0 else None
        for d in (-1,1):oval(c,x+d*R*.5,y+R*.45,R*.2,R*.13,'ef7a6a',0,.5)
        box(c,x-R*.75,y-R*.62,R*1.5,R*.3,'cfeaf3',8,3)
    f.put(960,bed)
line(G,'c04_n4',
 S(ME,V(720,800,900),ill,mem=True,pan=(20,0,1.06)),ins(page('entry',(1,1.35),(560,520),entry='comic')),cues=['it says'])
def laugh(f):
    b=abs(sin(f.t*9))*10
    f.on('BEN',(1010,1185-b*.4),'laugh',1,emo='laughcry',k=f.k(1185)*.9,lean=.2)
    f.on('ROSIE10',(1330,1190-b*.3),'laugh',-1,emo='laughcry',lean=-.25)
line(G,'c04_n5',S('si_home:day+rosie',V(1170,880,1300),laugh,mem=True,pan=(0,0,1.06)),ins(page('entry',(1,1.35),(560,520),entry='laugh')),cues=['it says'])
def two(f,ben=None,girl=None,emo_b='sad',emo_r='sad',page_='levels',rx=1420):
    f.on('BEN',(960,HY),'idle',1,after=booky(page_,140,20,'r'),**{**dict(emo=emo_b,look=(.8,-.05),reach={'r':(.2,-.5),'l':(-.06,-.45)}),**(ben or {})})
    f.on('ROSIE',(rx,HY-20),'idle',-1,**{**dict(emo=emo_r,look=(-.7,.1)),**(girl or {})})
line(G,'c04_r1',S(HA,V(1300,890,1150),lambda f:two(f,ben=dict(look=(.8,-.05)),emo_b='surprise',emo_r='shock' if f.t<.4 else 'sad'),pan=(20,0,1.05)))
line(G,'c04_b1',S(HA,V(1003,800,745),lambda f:two(f,rx=1520),'close',pan=(0,0,1.07)))
def thread(f,c):
    lamp_bg(c);box(c,220,-60,560,560,'ef76a1',40,8);box(c,190,420,620,130,'ca507b',26,8)
    u=f.u(.1,.9);x,y=1130,760
    stroke(c,[(640,548),(720,640),(900,650+30*sin(f.t*3)),(x-60,y-50)],'ef76a1',9)
    arm(c,2060,y+200,x+330,y+60,'2879dc',190);from la_hands import ball;ball(c,x+90,y,150,'f1c7a3',7)
    for i in range(int(1+6*u)):stroke(c,[(x+30+i*20,y-138+3*abs(i-3)),(x+14+i*20,y+138-3*abs(i-3))],'ef76a1',11)
line(G,'c04_n6',S(HA,V(1190,900,1150),lambda f:two(f,ben=dict(lean=.05+.06*f.u(),emo='smile' if f.p<.5 else 'sad'),girl=dict(mouth=.35*max(0,sin((f.p-.55)*9)) if .55<f.p<.85 else 0,look=(-.6+.7*f.u(.6,.8),.5))),pan=(30,0,1.08)),ins(thread),cues=['she pulls'])
line(G,'c04_n7',ins(page('index',(1.25,1.4),(420,260)),pan=(0,0,1)),ins(page('sunday',(1,1.25),(640,520))),cues=["it only"])
line(G,'c04_b2',S(HA,V(1003,800,745),lambda f:two(f,page_='sunday',emo_b='surprise',rx=1520),'close'))
def away(f):
    two(f,girl=dict(face_yaw=.5*f.u(.1,.5)-.2,look=(.9*f.u(.1,.5)-.2,-.35),emo='scared'))
line(G,'c04_n8',S(HA,V(1420,850,720),away,'close',pan=(0,0,1.06)),
 S('si_gladys:night+breath','wide',lambda f:None,'wide',pan=(0,-90,1.25)),cues=['she looks'])

WAIVE={'ON_PROP':{'c04_n4_01'},'SHOES_ON_FRONT':{'c04_n4_01'}}  # Ben is ill in bed; Rosie, 10, dangles her feet
