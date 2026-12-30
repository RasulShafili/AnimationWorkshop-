"""July. A queue at the bathroom, and a library in the garage."""
from ld_kit import *
G=globals()
def carry(thing,ask=None,y=1180,x=1200,walk=False,emo='happy',**kw):
    def go(f):
        if walk:OVER(f,'BEN',x-220,y,thing,walk='walk',emo=emo,speed=.8)
        else:OVER(f,'BEN',x,y,thing,emo=emo,**kw)
        if ask:
            f.on(ask,(x+520,y+10),d=-1,emo='happy',look=(-.7,-.4),move='talk')
    return go
def cow(f):
    OVER(f,'BEN',1230,1190,lambda c,x,y,m:T.cow(c,x+.04*m,y+.58*m,m,1,f.t,1),high=True,emo='neutral',look=(.6,.1))
    f.walk('TOWN7',1500,2700,1190,emo='happy',look=(.6,0))
def sofa_request(f):
    # he shifts his weight a little under the sofa, so the long push-in is no still picture
    carry(lambda c,x,y,m:T.sofa(c,x,y+.20*m,m),"TOWN6",1200,high=True,reach={"l":(-.21,-1.07),"r":(.21,-1.07)},lean=.022*sin(2.1*f.t))(f)
def sofa_lead(f):
    f.t=0  # match opening pose across the nine-frame lead-in
    sofa_request(f)
lane_live=dict(sign=False,door=1)
line(G,"c02_n1",S("ld_lane:day",V(1200,760,790),sofa_request,push=1.15,transition="in",live=lane_live),
     S("ld_lane:day",V(1330,800,1822),sofa_lead,live=lane_live),
     IN("ld_lane:day",V(1330,800,1300),sofa_request,1.3,live=lane_live),
     IN('ld_beach:day',V(1330,770,1450),cow,1.3),cues=['can you lift my','can you lift my sofa','can you hold'])

HALL='upstairs_hall:day'
def queue(f):
    f.put(60,lambda c:(box(c,706,612,94,44,'fff6dd',8,4),label(c,'BATH',753,643,30,'26384a')))
    f.town([(1180,1176),(1400,1180),(1620,1176),(1840,1184),(2060,1178),(2280,1184)],seed=2,d=-1,move=['idle','talk','idle'],emo='smile',look=(-.7,.0))
def face(f):
    queue(f)
    f.on('BEN',(760,1176),d=1,emo='surprise',look=(.8,0),outfit='pyjama',reach={'r':(.15,-.66),'l':(-.13,-.36)},arms_front=True,
         after=lambda c,r:brush(c,*r['hands']['r'][:2],r['h']))
def brush(c,x,y,h):
    stroke(c,[(x,y),(x-.115*h,y-.10*h)],'33283e',.026*h);stroke(c,[(x,y),(x-.115*h,y-.10*h)],'ff7657',.016*h)
    box(c,x-.145*h,y-.135*h,.05*h,.028*h,'fffdf6',4,2)
line(G,'c02_n2',S(HALL,V(1500,840,1500),queue,pan=(-420,0,1.0)),IN(HALL,V(900,840,960),face,1.3),cues=['a queue'])

# ---- the library opens
LANE='ld_lane:day';LIB_='ld_lib:day'
def opening(f):
    f.on('ROSIE',(1070,1060),d=1,emo='proud' if False else 'smile',look=(.3,.1),reach={'l':(-.27,-.50),'r':(.27,-.50)} if f.p>.45 else {'l':(-.13,-.36),'r':(.13,-.36)})
    f.on('BEN',(1390,1060),d=-1,emo='surprise',look=(-.7,0))
def stamp(f,c):
    wood(c,'c98f5c','e8bd84')
    hit=f.t>.62;dy=-330*(1-smooth(f.t/.55)) if f.t<.62 else -150*smooth((f.t-.95)/.5)
    T.card(c,960,560,2.2,2,'',stamp=1 if hit else 0)
    y=560+dy-20
    if f.t<1.2 or dy<-10:
        c.save();c.translate(930,y-40);c.scale(5.2,5.2);box(c,-46,-14,92,26,'26384a',6,3);box(c,-13,-64,26,52,'c98f5c',6,4);oval(c,0,-72,27,21,'d8435a',4);c.restore()
        arm(c,1500,-300,980,y-470,'ee7fb0',150);palm(c,935,y-430,6.2,skin='ROSIE')
def strict(f):f.on('ROSIE',(1130,1010),d=1,emo='neutral',look=(.0,.05),motion_yaw=0,face_yaw=0,brow=-.4,z=1020)
line(G,'c02_n3',S(LANE,V(1090,800,1250),opening,push=1.20,live=dict(door=lambda f:1-f.u(.08,.55),out=0)),
     S(LIB_,V(520,520,900),lambda f:None,push=1.30,live=dict(out=0,minute=540)),
     ins(stamp,shake=.38),
     IN(LIB_,V(1130,760,640),strict,1.5,live=dict(out=0,minute=540)),cues=['a hundred tons','one shelf','and one very'])

def guests(f,**kw):
    f.town([(1720,1110),(1930,1120),(2140,1112)],seed=4,d=-1,emo='smile',look=(-.7,.05))
    f.on('BEN',(860,1120),d=1,emo='smile',look=(.6,0))
def rules(f):
    f.on('ROSIE',(1130,1010),d=1,z=1020,look=(.7,.05),reach={'r':(.17,-.70) if f.p<.5 else (.24,-.60),'l':(-.13,-.40)},arms_front=True)
    guests(f)
line(G,'c02_r1',IN(LIB_,V(1300,760,1200),rules,1.35,live=dict(out=0,minute=545)))

def shifty(f):
    a=f.p
    f.on('ROSIE',(1130,1010),d=1,z=1020,emo='nervous' if False else 'smile',look=(-.8,-.3) if a<.5 else (.8,-.4),motion_yaw=-.3 if a<.5 else .3,mouth=.25*abs(sin(16*f.t)) if a>.45 else 0,sweat=1)
    if a>.45:f.put(1021,lambda c:T.sweat(c,f.s.rigs['ROSIE'],f.t))
line(G,'c02_n4',S(LIB_,V(480,470,760),lambda f:None,pan=(-155,-140,2.3),live=dict(out=0,minute=550)),
     IN(LIB_,V(1130,760,620),shifty,1.4,live=dict(out=0,minute=550)),cues=['rosie says'])

def first(f):
    u=f.u(.35,.6)
    f.on('ROSIE',(1130,1010),d=1,z=1020,emo='smile',look=(.8,.2),reach={'r':(.25,-.50),'l':(-.13,-.40)},arms_front=True)
    f.on('OMAR',(1590,1100),d=-1,emo='smile',look=(-.7,.2),arms_front=True,reach=T.arms(-1,(.13+.10*(1-u),-.44-.10*u),(-.13,-.36)),after=held('card','l',n=2,name='OMAR') if f.p>.12 else None)
def look(f,c):
    blur(c,'8fd07c','fff3c4')
    c.save();c.translate(960,500);c.rotate(.03*sin(2*f.t));T.card(c,0,0,2.3,2,'OMAR');c.restore()
    for s in(-1,1):arm(c,960+s*800,1250,960+s*560,800,'3f9a55',160);palm(c,960+s*540,760,6.4,skin='OMAR')
def back(f):
    u=f.u(.1,.45)
    f.on('ROSIE',(1130,1010),d=1,z=1020,emo='surprise',look=(.8,.2))
    f.on('OMAR',(1590,1100),d=-1,emo='proud' if False else 'smile',look=(-.7,.2),arms_front=True,reach=T.arms(-1,(.13+.14*u,-.52+.02*u),(-.13,-.36)),after=held('card','l',n=2,name='OMAR'))
line(G,'c02_n5',S(LIB_,V(1380,770,1300),first,pan=(80,0,1.12),live=dict(out=0,minute=555)),ins(look,push=1.15),
     IN(LIB_,V(1400,760,1000),back,1.25,live=dict(out=0,minute=555)),cues=['he looks','he gives'])
def own(f):
    f.on('OMAR',(1590,1100),d=-1,emo='smile',look=(-.6,-.1),reach={'l':(-.14,-.36),'r':(.10,-.50)} if f.p<.55 else {'l':(-.26,-.66),'r':(.26,-.66)})
line(G,'c02_o1',IN(LIB_,V(1560,740,760),own,1.30,live=dict(out=0,minute=555)))

BEACH='ld_beach:day'
def two(f):
    f.put(1190,lambda c:T.push_up(c,'OMAR',1240,1190,f.k(1190),f.t,rate=.62))
    f.put(1100,lambda c:A.gull(c,1650,1110,1.1,-1,f.t))
def flop(f):
    b=max(.5-.5*cos(2*pi*.62*f.t),smooth((f.t-1.7)/.35)) if f.t<2.05 else 1
    f.put(1190,lambda c:T.push_up(c,'OMAR',1240,1190,f.k(1190),f.t,bend=b,emo='angry' if f.t<1.7 else 'sad'))
    f.put(1100,lambda c:A.gull(c,1650,1110,1.1,-1,f.t))
    def num(c):
        n=1 if f.t<.4 else 2
        label(c,str(n),1240,925,150,'26384a');label(c,str(n),1233,917,150,'ffc94a')
    f.put(3000,num)
line(G,'c02_n6',S(BEACH,V(1300,900,1500),two,push=1.28),S(BEACH,V(1300,1010,900),flop,push=1.12,transition='out'),cues=['he can'])
# Looked at: he shows his muscles (elbows up on purpose); she speaks to the whole room, the queue stands behind her.
WAIVE={'ELBOW':{'c02_o1_01'},'CUT_GONE':{'c02_n2_02'},'EYELINE':{'c02_r1_01'}}
