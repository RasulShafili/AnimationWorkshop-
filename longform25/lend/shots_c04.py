"""August. Mr. Finn asks for ten, and does not come back."""
from ld_kit import *
G=globals()
LIBD='ld_lib:day';LIBG='ld_lib:day+gold';LANE='ld_lane:day';PROM='ld_prom:day'
def take(f):
    f.on('ROSIE',(1130,1010),d=1,emo='smile',look=(.7,.1),z=1020)
    SHAKE(f,('BEN','TOWN7'),1600,1115,t0=.0)
    for i,(w,x) in enumerate((('TOWN2',1860),('TOWN12',2040),('TOWN9',2230))):f.on(w,(x,1108+8*i),d=-1,emo='happy',look=(-.7,0))
def box_(c,x,y,h):
    s=h/900
    c.save();c.translate(x,y);c.scale(s,s);box(c,-95,6,190,132,'ff7657',20,8);line_=stroke;line_(c,[(-95,52),(95,52)],'26384a',6);line_(c,[(-36,8),(-36,-14),(36,-14),(36,8)],'26384a',13);oval(c,0,58,13,13,'ffc94a',4);c.restore()
THINGS['lunch']=box_
def walkhome(f):
    f.walk('OMAR',1050,3000,1190,'march' if False else 'walk',emo='happy',look=(.6,-.1),after=held('lunch','r'),reach={'r':(.17,-.36)})
    f.walk('BEN',760,2700,1185,'tired_walk',emo='sad',look=(.5,.6),speed=1.0)
line(G,'c04_n1',S(LIBD,V(1500,700,1700),take,push=1.20,transition='in',live=dict(out=lambda f:70+27*f.p,minute=600)),
     S(PROM,V(1050,820,1600),walkhome,track=lambda u,T_:(1050+165*u,840)),
     S(PROM,V(1400,880,850),walkhome,track=lambda u,T_:(1400+165*u,880)) if False else IN(LANE,V(1330,760,800),lambda f:f.on('OMAR',(1330,1190),d=1,emo='happy',look=(.3,-.1),after=held('lunch','r'),reach={'r':(.20,-.64+.03*sin(5*f.t)),'l':(-.25,-.44)},arms_front=True),1.3),cues=['at lunch','he loves'])

# ---- Mr. Finn
def enter(f):
    f.on('ROSIE',(1130,1010),d=1,emo='neutral',look=(.8,.1),z=1020)
    f.on('BEN',(1430,1120),d=1,**tired(f,emo='neutral',look=(.8,0)))
    f.walk('FINN',2230,1790,1110,emo='sad',look=(-.6,.4))
def pierwork(f):
    f.on('FINN',(1500,1130),'hammer' if 'hammer' in M.MOVES else 'idle',d=1,emo='neutral',look=(.5,.5))
    f.put(1131,lambda c:post_(c))
    def post_(c):A.post(c,1650,820,1135,46,'day')
    f.put(1129,post_)
def alone(f):
    f.on('FINN',(1540,1010) if False else (1540,1150),view='back',d=1)
line(G,'c04_n2',S(LIBD,V(1500,720,1500),enter,push=1.16,live=dict(out=84,minute=690)),
     S('ld_beach:day',V(1600,900,1000),alone,pan=(-150,-190,.72)),
     IN(LIBD,V(1790,720,760),lambda f:f.on('FINN',(1790,1110),d=-1,emo='sad',look=(-.5,.6)),1.3,live=dict(out=84,minute=690)),
     cues=["he's seventy",'he has never'])
def ten(f):f.on('FINN',(1790,1110),d=-1,emo='sad',look=(-.7,.1),reach={'l':(-.14,-.44),'r':(.13,-.36)},arms_front=True)
line(G,'c04_f1',IN(LIBD,V(1770,700,700),ten,1.35,live=dict(out=84,minute=690)))
def ask(f):
    f.on('BEN',(1430,1120),d=1,emo='surprise' if f.p<.5 else 'neutral',look=(.8,-.05))
    f.on('FINN',(1790,1110),d=-1,emo='nervous' if False else 'sad',look=(-.7,.1))
    f.on('ROSIE',(1130,1010),d=1,emo='surprise',look=(.8,.1),z=1020)
def eyes(f):f.on('FINN',(1790,1110),d=1 if f.p<.5 else -1,emo='sad',look=(.9,-.1) if f.p<.5 else (-.6,-.7))
line(G,'c04_n3',IN(LIBD,V(1480,740,1150),ask,1.25,live=dict(out=84,minute=691)),
     S(LIBD,V(1800,700,800),eyes,push=1.10,live=dict(out=84,minute=691)),
     S(LIBD,V(1240,370,640),lambda f:None,push=1.35,live=dict(out=84,minute=691)),cues=['he looks at the door','he looks at the clock'])
def small(f):
    f.on('FINN',(1790,1110),d=-1,emo='smile',look=(-.6,.2),reach={'l':(-.20,-.50),'r':(.13,-.36)},arms_front=True)
    f.on('BEN',(1430,1120),d=1,emo='neutral',look=(.8,-.05))
line(G,'c04_f2',IN(LIBD,V(1640,730,900),small,1.3,live=dict(out=84,minute=692)))
def wet(f,c):
    blur(c,'7fd3dc','ffe9b0');T.bigshake(c,f.t,'f2c9a4','e3a882','2879dc','f2b134',num='10 TONS')
    for i in range(8):
        q=(f.t*.9+i/8)%1;oval(c,1010+90*sin(i*2.4),640+330*q*q,10,15,'5cc3ea',3,1-q)
def off(f):
    f.walk('FINN',1180,4600,1190,'run',emo='scared',look=(.8,0),speed=.8)
    f.on('BEN',(1010,1090),d=1,emo='surprise',look=(.8,0))
def dash(f):
    f.walk('FINN',420,4600,1130,'run',emo='scared',look=(.8,-.1),speed=.8)
line(G,'c04_n4',ins(wet,shake=.3),S(LANE,V(1230,840,1350),off,pan=(60,0,1.10),live=dict(out=94)),
     S('ld_beach:day',V(700,790,1300),dash,track=lambda u,T_:(700+430*u,790)),cues=['and off',"he's running"])

# ---- six
def six(f):
    f.on('ROSIE',(1130,1010),d=1,emo='smile',look=(.4,.6),z=1020)
    f.on('BEN',(1560,1120),d=1,emo='happy',look=(.6,0))
    f.town([(1820,1108),(1990,1122),(2160,1108),(2310,1120)],seed=3,d=lambda i:-1 if i%2 else 1,move=['talk','laugh','talk'],emo='happy')
def bookopen(f):return max(.002,1-f.u(.12,.34)+f.u(.62,.84))
def book(f):
    q=1-bookopen(f);h=sin(pi*q)
    f.on('ROSIE',(1130,1010),d=1,emo='smile' if f.p<.55 else 'surprise',look=(0,.8),z=1020,reach={'l':(-.15+.27*q,-.50-.06*h),'r':(.15,-.50)},arms_front=True)
line(G,'c04_n5',S(LIBG,V(1240,370,560),lambda f:None,pan=(330,380,.42),live=dict(out=10,minute=1080)),
     IN(LIBG,V(1650,760,1300),six,1.2,live=dict(out=10,minute=1081)),
     IN(LIBG,V(1130,760,620),book,1.35,live=dict(out=10,minute=1082,book=bookopen)),cues=["everybody's back",'rosie closes'])
def ten_(f):
    f.on('ROSIE',(1130,1010),d=1,emo='sad',look=(.8,0),z=1020)
    f.on('BEN',(1560,1120),d=-1,emo='surprise',look=(-.8,-.1))
line(G,'c04_r1',IN(LIBG,V(1330,750,1000),ten_,1.35,live=dict(out=10,minute=1083),transition='out'))
WAIVE={'TAIL_BEHIND':{'c04_f1_01','c04_r1_01'}}      # looked at: the bubble stands above the head, the tail is short
