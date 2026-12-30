"""At first it is wonderful: an oven, a dog, a piano, and stories at six."""
from ld_kit import *
G=globals()
PROM='ld_prom:day';PROMG='ld_prom:day+gold';LANE='ld_lane:day';BEACH='ld_beach:day';LIBG='ld_lib:day+gold'
def ring(c,x,y,r,t=0,hole='e9d6a8'):
    oval(c,x,y,r,r*.92,'d99a1e',4);oval(c,x,y,r*.88,r*.80,'ffd24a',0);oval(c,x,y,r*.62,r*.55,hole,3)
    poly(c,[(x-r*.34,y-r*.95),(x,y-r*1.5),(x+r*.34,y-r*.95),(x,y-r*.70)],'bff3f6',4)
    T.star(c,x+r*.5,y-r*1.4,r*(.55+.25*sin(7*t)),1,t,'fffdf6')
def baker(f):
    OVER(f,'BAKER',1230,1190,lambda c,x,y,m:T.oven(c,x,y,m,f.t),emo='smile',look=(.2,.7))
    f.put(1200,lambda c:ring(c,1400,1200,17,f.t))
    f.on('TOWN9',(1700,1190),d=-1,emo='surprise',look=(-.7,-.3))
def found(f,c):
    grad(c,0,0,1920,1080,'f6e7c0','ecd7a4')                  # the same pale paving as in the wide view
    for y in(190,860):stroke(c,[(0,y),(1920,y+14)],'d6ba80',12,.8)
    for x in(330,1500):stroke(c,[(x,0),(x+90,1080)],'d6ba80',12,.8)
    u=f.u(.10,.5);y=700-150*u
    c.save();c.translate(960,y);ring(c,0,0,150,f.t);c.restore()
    x=1230-170*u;arm(c,1900,1250,x+150,y+80,'fff8ec',170);palm(c,x+90,y+36,7,skin='BAKER')
line(G,'c03_n1',S(PROM,V(1300,700,1700),baker,push=1.22,transition='in'),IN(PROM,V(1370,1160,500),baker,1.3),ins(found,push=1.25),cues=['the baker','and finds'])

K_=lambda f,y:f.k(y)*K.PPM
def pia(f):
    f.on('PIA',(1080,1180),d=1,emo='smile',look=(.8,-.4))
    f.put(1181,lambda c:T.dog(c,1370,1184,K_(f,1184),-1,f.t))
def dragged(f):
    x,t=GX(f,'PIA',420,1190,'run',speed=.65)
    f.put(1181,lambda c:T.dog(c,x+420,1186,K_(f,1186),1,f.t*1.5,walk=True))
    def l(c):
        h=f.s.rigs['PIA']['hands']['r'];leash(c,h,(x+620,1186-1.02*K_(f,1186)),20)
    f.on('PIA',(x,1190),'run',d=1,emo='scared',look=(.9,-.1),reach={'r':(.27,-.60),'l':(.20,-.56)},arms_front=True,t=t)
    f.put(1191,l)
def today(f):OVER(f,'PIA',900,1190,lambda c,xx,y,m:T.dog(c,xx,y,m*.92,1,f.t),walk='walk',emo='happy',look=(.6,-.1))
line(G,'c03_n2',S(PROM,V(1220,900,1050),pia,push=1.16),S(PROM,V(1150,860,1450),dragged,track=ride('PIA',420,1190,860,'run',.65,250)),
     S(PROM,V(980,790,1350),today,track=ride('PIA',900,1190,790,'walk',1,80),pan=(0,0,1.08)),cues=['every morning','today'])

def pianowalk(f):
    x,_=GX(f,'BLOOM',700,1190)
    OVER(f,'BLOOM',700,1190,T.piano,walk='walk',emo='smile',look=(.6,0))
    f.put(1250,lambda c:T.cat(c,x-330,1240,K_(f,1240),1,f.t,walk=True))
def seaside(f):
    f.put(1130,lambda c:T.piano(c,1180,1130,K_(f,1130)))
    f.put(1131,lambda c:A.gull(c,1210,1130-1.25*K_(f,1130),.9,-1,f.t))
    f.on('BLOOM',(1530,1150),view='back',d=-1)
    f.put(1190,lambda c:T.cat(c,1700,1185,K_(f,1185),-1,f.t))
line(G,'c03_n3',S('ld_prom:day',V(850,800,1500),pianowalk,track=ride('BLOOM',700,1190,800,'walk',1,150)),
     S(BEACH,V(1330,820,1050),seaside,pan=(-60,-120,.72)),cues=["because it's"])

# ---- six o'clock
def come(f,who=('BEN','BLOOM')):
    f.on('ROSIE',(1130,1010),d=1,emo='smile',look=(.7,.1),z=1020)
    SHAKE(f,who,1590,1110,t0=.1,emos=('happy','happy'))
    f.town([(1860,1105),(2040,1120),(2220,1108)],seed=6,d=-1,emo='happy',look=(-.7,0),move=['idle','talk'])
def plus(f,c):
    blur(c,'ff9f7a','ffe7a0');T.bigshake(c,f.t,'f2c9a4','c98a62','2879dc','fff8ec',num='+1 TON')
def tell(i,who):
    def go(f):
        f.on('BEN',(1330,1110),d=1,emo='smile',look=(.8,-.2))
        f.on(who,(1720,1110),'talk',d=-1,emo='happy',look=(-.7,0),mouth=.3*abs(sin(9*f.t)))
        u=smooth(f.t/.35)
        def b(c):
            c.save();c.translate(1500,500);c.scale(max(.01,u),max(.01,u));bubble_pic(c,0,0,165,STORY[i],-1);c.restore()
        f.put(2000,b)
    return go
SIX=dict(minute=1080,out=lambda f:40-30*f.p)
line(G,'c03_n4',S(LIBG,V(1240,380,620),lambda f:None,pan=(240,320,.62),live=SIX),S(LIBG,V(1560,790,1220),come,push=1.08,live=SIX),
     ins(plus,shake=.35),IN(LIBG,V(1530,730,1120),tell(4,'BLOOM'),1.2,live=SIX),IN(LIBG,V(1530,730,1120),tell(2,'BAKER'),1.2,live=SIX),
     cues=['at six','they shake','and the ton','and every'])
def thanks(f):
    f.on('BEN',(1130,1180),d=1,emo='smile',look=(.7,0))
    f.on('TOWN6',(1500,1185),'wave',d=-1,emo='smile',look=(-.6,0))
def did(f):
    f.town([(760,1185),(1030,1195),(1770,1195),(2040,1185)],who=["TOWN1","TOWN5","TOWN34","TOWN12"],d=lambda i:1 if i<2 else -1,move="cheer",emo="happy")
    u=ramp(f.word("I"),-.14,.34)
    def show(c,r):
        x,y=r["hands"][M.lead(1)[0]][:2]
        ring(c,x+8,y-12,17,f.t,"c98a62")
    f.on("BAKER",(1400,1185),emo="happy" if u>.55 else "smile",look=(.55,-.12),arms_front=True,after=show,
         reach=T.arms(1,(.20+.075*sin(pi*u)+.06*u,-.51-.40*u),(-.15,-.44)))
line(G,'c03_n5',IN(LANE,V(1310,880,1000),thanks,1.2,mem=True,live=dict(sign=False,door=1)),S(PROMG,V(1400,840,1640),did,pan=(38,-48,2.55)),cues=['now they'])

BED='bedroom:night'
def bed(f):
    f.sit('BEN','bed','sleep',emo='smile') if False else f.s.seat('BEN','sleep','bed',over=dict(emo='smile'))
    def b(c):
        for i in range(6):
            q=smooth((f.t-.25*i)/.5)
            if q>0:
                x=560+255*i;y=430+60*(i%2)+9*sin(1.4*f.t+i)
                c.save();c.translate(x,y);c.scale(q,q);bubble_pic(c,0,0,118,STORY[i],1,tail=i==0);c.restore()
    f.put(2500,b)
line(G,'c03_n6',S(BED,V(1100,700,1900),bed,push=1.14))
def hole(f):pass
def awake(f):f.s.seat('BEN','sleep','bed',over=dict(emo='smile'))
line(G,'c03_n7',S('ld_lib:night',V(560,470,760),hole,pan=(-235,-140,2.2),live=dict(out=0,minute=1320)),IN(BED,V(690,900,900),awake,1.15,transition='out'),cues=["you really"])
# Looked at: another morning (new place), he is asleep, and one visitor after the other tells a story.
WAIVE={'CUT_JUMP':{'c03_n2_03'},'FROZEN':{'c03_n6_01','c03_n7_02'},'CUT_GONE':{'c03_n4_05'}}
