from si_kit import *
from shots_c04 import page,lamp_bg
G=globals()
BR='si_home:night+ben'
def read(f,pg='cover'):
    f.sit('BEN','bed',d=1,over=dict(emo='sad',look=(.2,.9),reach={'l':(-.1,-.5),'r':(.13,-.5)}),after=lambda c,r:(T.notebook(c,(r['hands']['l'][0]+r['hands']['r'][0])/2,r['hands']['l'][1]-14,130,pg),halo(c,820,760,420,380,'ffd98a',.22)))
def cover(f,c):
    lamp_bg(c);u=f.u(.25,.9)
    T.notebook(c,960,560,900,'first' if u>.02 else 'cover')
    if 0<u<1:
        w=900*(1-u)*.96;poly(c,[(520,20),(520+w,20-60*sin(pi*u)),(520+w,1110+60*sin(pi*u)),(520,1110)],'ef76a1',9)
line(G,'c06_n1',S(BR,V(860,770,900),read,pan=(-20,0,1.07)),ins(cover),cues=['this time'])
line(G,'c06_n2',ins(page('first',(1.25,1.4),(760,740)),pan=(0,0,1)),ins(page('first',(1.75,1.75),(760,560)),pan=(0,0,1)),ins(page('first',(2.1,1.3),(190,430)),pan=(0,0,1)),cues=['a whole','and one'])
def words(f,c):
    grad(c,0,0,1920,1080,'fff4d2','f4dfae');lamp=0
    from random import Random
    g=Random(4)
    for tx,y,s in (('MY BROTHER',330,205),('CAN DO IT',690,235)):
        for k in range(5):label(c,tx,960+g.uniform(-6,6),y+g.uniform(-6,6),s,'2f63b8')
    u=f.u(.15,.4)-f.u(.7,.95)
    if u>.01:
        X,Y_=1500+300*(1-u),700+500*(1-u);arm(c,X+420,Y_+620,X+70,Y_+60,'ef7fb0',250);from la_hands import ball;ball(c,X,Y_-60,190,'f1c7a3',7)
    halo(c,960,300,1200,800,'ffcf7a',.18)
line(G,'c06_n3',ins(words),S(BR,V(800,700,520),lambda f:f.sit('BEN','bed',d=1,over=dict(emo='surprise' if f.p<.5 else 'sad',look=(.5*sin(f.t*3)*.6,.7),reach={'l':(-.1,-.42),'r':(.13,-.42)})),'close',pan=(0,0,1.08)),cues=['my brother'])
KD='si_home:dusk+kitchen'
def jar(c,x,y,w):
    box(c,x-w*.4,y-w*.5,w*.8,w,'c23b4c',12,4);box(c,x-w*.34,y-w*.05,w*.68,w*.34,'fff7da',4,2);label(c,'JAM',x,y+w*.12,w*.24,'c23b4c');box(c,x-w*.44,y-w*.66,w*.88,w*.2,'f3c558',6,3)
def jam(f):
    j=5*sin(f.t*34)*(f.p<.8)
    f.sit('LBEN','table_l',d=1,over=dict(emo='focused' if f.p<.8 else 'sad',face_roll=.05*sin(f.t*30),reach={'l':(-.03,-.5),'r':(.14,-.52)}),after=lambda c,r:jar(c,r['hands']['r'][0]-12+j,r['hands']['r'][1]+34,76))
    f.sit('ROSIE4','table_r',d=-1,over=dict(emo='smile',look=(-.9,0) if (f.t%1.4)<.6 else (-.2,.9),reach={'l':(-.16,-.36+.02*sin(f.t*12)),'r':(.1,-.35)}))
def raised(f,c):
    blur(c,'e7a467','ffe0a6');y=600-150*f.u(0,.5)
    c.save();c.translate(1090,y);c.rotate(-.04);box(c,-430,-420,860,900,'fffdf2',8,6)
    c.scale(2.2,2.2)
    T.stick(c,0,40,3.4,'296ac8',arms=False);stroke(c,[(0,10),(-60,-75)],'296ac8',9);stroke(c,[(0,10),(60,-75)],'296ac8',9)
    for i in range(5):T.stick(c,-110+i*55,-110,1,('a62c42','357351','7c467b')[i%3],i%2)
    c.restore()
    jar(c,300,830,330)
    for d in (-1,1):(__import__('la_hands').ball(c,1090+d*430,y+320,72,'f1c7a3',6))
line(G,'c06_n4',S(KD,V(1640,820,880),jam,mem=True,pan=(0,0,1.05)),ins(raised,mem=True),cues=['and she'])
def fold(f,c):
    lamp_bg(c);T.notebook(c,960,560,900,'last',.2)
    u=f.u(.2,.9) if f.id=='c06_n6' else 0
    y=520+560*u
    if u<.97:poly(c,[(545,y),(1395,y-14),(1395,1100),(545,1100)],'f0dfb8',6);stroke(c,[(545,y),(1395,y-14)],'cdb98c',10)
    if u>=.3:
        c.save();c.rectangle(500,300,950,y-300);c.clip();T.notebook(c,960,560,900,'last',1);c.restore()
        if u<.97:poly(c,[(545,y),(1395,y-14),(1395,1100),(545,1100)],'f0dfb8',6)
    arm(c,2100,1180,1540,min(980,y+130),'2879dc',200);from la_hands import ball;ball(c,1430,min(930,y+80),104,'f2c9a4',6)
def riffle(f,c):
    page('sunday',(1,1),(560,560))(f,c)
    v=f.u(.3,1);X=1370-820*v
    poly(c,[(X,80),(1370,96),(1370,1040),(X,1060),(X-60*sin(pi*v),560)],'f3e3bd',6)
line(G,'c06_n5',ins(riffle),ins(fold),cues=['it says'])
line(G,'c06_n6',ins(fold,pan=(0,0,1.02)))
HA='si_home:sunrise+hall';RO='si_home:sunrise+rosie'
def bolt(f):f.walk('BEN',250,1320,1180,'run',emo='shock')
def empty(f,c=None):
    f.on('BEN',(560,1120),'surprised',1,emo='shock',look=(.9,0))
def clock(f):
    f.on('BEN',(620,1120),'idle',1,emo='shock' if f.p>.35 else 'surprise',look=(.4,-.6))
def hook(f,c):
    grad(c,0,0,1920,1080,'f6b9a2','ffe6c2')
    for i in range(12):rect(c,i*170,0,80,1080,'fff0dc',.4)
    box(c,560,300,800,90,'b56743',18,7);oval(c,960,345,40,40,'ffd36b',6);stroke(c,[(960,350),(960,440),(1010,470),(1040,420)],'51394a',18)
    r=.25*sin(f.t*4)*(1-f.p);c.save();c.translate(960,440);c.rotate(r)
    stroke(c,[(0,20),(-60,300),(0,420),(60,300),(0,20)],'e9d2b0',9,.8);c.restore()
    label(c,'no whistle',960,900,80,'b3595e')
def day(f,c):
    grad(c,0,0,1920,1080,'ffb58a','ffe3b0');box(c,430,250,1060,560,'ef76a1',90,10);box(c,510,330,900,400,'43304a',40,8)
    label(c,'SUNDAY',960,460,150,'ffd98a');label(c,'5:58' if f.p<.6 else '5:59',960,630,150,'ff9a6a');wood_=0
    halo(c,1500,200,900,700,'fff0c0',.4)
line(G,'c06_n7',S(HA,V(820,880,1500),bolt,pan=(260,0,1.05)),S(RO,V(1000,860,1500),empty,pan=(80,0,1.06)),ins(hook),ins(day),cues=['the bed','the whistle','outside'])
line(G,'c06_n8',S('si_gladys:sunrise+mouth','wide',lambda f:None,'wide',pan=(0,-40,1.15),live=dict(burn=lambda f:f.u(.1,.7),eruption=lambda f:.35*f.u(.3,1))))

WAIVE={'SHOES_ON_FRONT':{'c06_n1_01','c06_n3_02'}}  # feet outside the picture
