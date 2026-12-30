"""After the rain. Everybody holds the rope, and everybody falls in."""
from we_kit import *
G=globals()
DOCK='we_square:day+dock'
WET='we_square:day+wet'
BR='we_bridge:day'
def keep(f,n,r):f.s.rigs[n]=r;return r
def none(f):pass

# ---- thirty people climb out
def out(f):
    # down the steps to the left, one after another
    for i,n in enumerate((3,8,12,17,20,26,31)):
        w='TOWN%d'%n;t=.62*f.t
        x=1390-185*i-abs(M.pose('walk',t,-1,w)['travel']-M.pose('walk',0,-1,w)['travel'])*K.height(w,.95)
        q=min(4,max(0,(1110-x)/92));y=900+48*q if x>742 else 1130
        f.put(y,lambda c,w=w,x=x,y=y,t=t:keep(f,w,P.person(c,w,x,y,t,-1,.95,'walk',emo='happy',look=(-.6,.1),_mq_air=x>700)))
    f.town([(120,1215),(300,1240),(500,1215),(690,1245)],seed=11,move=['cheer','clap','cheer'],emo='happy',d=1,look=(.6,-.4))
    f.on('TEACHER',(1270,900),d=1,k=.95,emo='happy',look=(.6,.1),reach={'l':(-.14,-.40),'r':(.26,-.60)})
def pip(f,x,**kw):
    f.on('PIP',(x,900),k=.95,**kw)
def last(f):
    u=f.u(.05,.35);w=f.u(.45,.60);v=f.u(.66,.80)
    look=(-.9+1.5*w-1.5*v,.0+.75*w-.5*v)
    f.on('BEN',(1010+0,948),d=1,k=.95,emo='smile',look=(.8,.35),_mq_air=True,arms_front=True,reach={'l':(-.14,-.36),'r':(.15,-.36)})
    if u<1:pip(f,1380-150*u,move='walk',d=-1,emo='neutral',look=look)
    else:pip(f,1230,d=-1,emo='surprise' if w>.2 and v<.6 else 'neutral',look=look,face_yaw=-.35+.8*w-.8*v)
def edge(f):
    pip(f,1395,d=1,emo='surprise',look=(.5,.8),face_yaw=.4,lean=.07*f.u(.2,.6),reach={'l':(-.20,-.40),'r':(.24,-.42)})
def stairs(f):
    s=min(4.99,1.45*f.t);i=int(s);a=smooth(min(1,(s-i)*1.5))
    X=lambda j:1110-92*j if j>=0 else 1200
    x=X(i-1)+(X(i)-X(i-1))*a;y=(900+48*(i-1) if i>0 else 900);y1=900+48*i;yy=y+(y1-y)*a*a
    f.on('PIP',(x,yy),d=-1,k=.95,emo='focused',look=(-.4,.7),_mq_air=True,no_shadow=True,root_y=.03*sin(pi*a),arms_front=True,
         ankles={'l':(-.05,-.04-.05*sin(pi*a)),'r':(.05,-.04)})
line(G,'c08_n1',S(DOCK,V(1560,720,1650),out,live=dict(height=0,doors=1,cable=False,riders=lambda f:dict(show=True,crowd=False,rosie=False,pip=dict(size=.985,emo='neutral',look=(-.6,.1)))),pan=(-240,40,1.12),transition='in'),
     S(DOCK,V(1150,700,900),last,live=dict(height=0,doors=1,cable=False,riders=lambda f:False),push=1.12),
     S(DOCK,V(1480,790,900),edge,live=dict(height=0,doors=1,cable=False,riders=lambda f:False),tilt=70,push=1.06),
     S(DOCK,V(980,870,900),stairs,live=dict(height=0,doors=1,cable=False,riders=lambda f:False),pan=(-150,60,1.05)),cues=["pip's",'he looks','and he takes'])

# ---- ting
def hugs(f):
    u=f.u(.62,.70)*(1-f.u(.72,.90))
    def draw(c):
        r=P.hug(c,1200,1100,f.t,1,1.15,a='ROSIE',b='BEN') if False else P.hug(c,1200,1100,f.t,1,1.15)
        if isinstance(r,(list,tuple)):
            for q in r:
                if isinstance(q,dict) and 'who' in q:keep(f,q['who'],q)
        if u>0:T.ring(c,1290,850,1.6,1-u)
    f.put(1100,draw)
    f.on('OMAR',(1490,1060),d=-1,emo='happy',look=(-.6,.2),arms_front=True,reach={'l':(-.14,-.40),'r':(.14,-.42)})
    f.on('PIP',(930,1070),d=1,move='cheer',emo='happy',look=(.6,-.2))
    f.town([(650,1020),(1760,1030),(1900,1000)],seed=3,move=['clap','cheer','clap'],emo='happy',d=lambda i:1 if i<1 else -1)
line(G,'c08_n2',S(WET,V(1200,800,1250),hugs,push=1.55,shake=lambda:0) if False else S(WET,V(1200,800,1250),hugs,push=1.28))

# ---- the crane comes home, the balloon goes
def crane(c,x,y,k=1,d=-1,t=0):
    c.save();c.translate(x,y);c.scale(k*-d,k)
    stroke(c,[(-120,-250),(-520,-720)],'2f2b45',50);stroke(c,[(-120,-250),(-520,-720)],'ffc23e',34)
    for i in range(1,7):stroke(c,[(-120-57*i,-250-67*i-14),(-120-57*i+18,-250-67*i+16)],'d98a22',7)
    stroke(c,[(-520,-720),(-520,-520+14*sin(3*t))],'2f2b45',7);T.hook(c,-520,-500+14*sin(3*t),.8)
    box(c,-250,-260,430,190,'ffc23e',24,9);box(c,-20,-330,190,200,'ffc23e',22,9);box(c,5,-305,140,110,'8edbe8',12,6)
    label(c,'WELCOME BACK',-105,-140,40,'7c3b20') if False else None
    box(c,-270,-82,470,40,'2f2b45',10,0)
    for X in (-190,-40,110):
        oval(c,X,-36,42,42,'50546a',8);c.save();c.translate(X,-36);c.rotate(-t*3.2);stroke(c,[(-26,0),(26,0)],'c9cede',7);stroke(c,[(0,-26),(0,26)],'c9cede',7);c.restore()
    c.restore()
def back(f):
    x=2560-820*f.u(.0,.85)
    f.put(1130,lambda c:crane(c,x,1130,.86,-1,f.t*(1-f.u(.7,.88))))
    f.town([(700,1080),(880,1110),(1080,1075)],seed=6,move=['cheer','clap','cheer'],emo='happy',d=1,look=(.7,0))
    f.on('MAYOR',(1240,1115),d=1,move='cheer',emo='happy',look=(.7,.05))
def days(f):
    """three days: the light goes down and up twice"""
    n=.5-.5*cos(2*pi*2.5*f.p) if f.p<.8 else 0
    def night(c):rect(c,-100,-100,2700,1600,'1a2466',.52*n)
    f.put(3000,night)
    f.town([(300,1100),(520,1130),(760,1105)],seed=9,emo='surprise',move='idle',d=1,look=(.5,-.6))
def flat(f):
    f.put(1000,lambda c:T.balloon(c,900,1010,.62,.72+.28*f.u(0,.75),f.t,peek=True))
    f.on('OMAR',(1330,1080),d=-1,emo='laugh',look=(-.6,.3),arms_front=True,reach={'l':(-.13,-.52),'r':(.13,-.50)})
    f.on('BEN',(1550,1100),d=-1,emo='laugh',look=(-.6,.3),lean=-.05*abs(sin(6*f.t)),arms_front=True,reach={'l':(-.14,-.50),'r':(.12,-.48)})
line(G,'c08_n3',S(WET,V(1450,790,1650),back,live=dict(balloon=True,shrink=0),pan=(90,30,1.12)),
     BALLOON(shrink=lambda f:.06+.86*f.p+.02*sin(23*f.t),tod='day',paint=days,push=1.10,shake=.18),S(WET,V(1180,850,1150),flat,push=1.12,live=dict(balloon=False)),cues=['the balloon','and it makes'])

# ---- next year
def ready(f):
    f.town([(180,940),(330,930)],seed=4,move='cheer',emo='happy',d=1)
WE=['BEN','OMAR','MAYOR','TOWN4','TEACHER']
def front(f):
    def draw(c):
        names=['BEN','OMAR','MAYOR','DRUM','TOWN4']
        for n,r in zip(names,T.row(c,names,1330,1010,f.t,1,1.15,0,end=2100,rope_y=745,sync=False,emo='focused',spacing=190)):f.s.rigs[n]=r
    f.put(1010,draw)
def splash(f):
    names=['BEN','OMAR','MAYOR','DRUM','TOWN4','TEACHER','TOWN9','TOWN12']
    def draw(c):
        c.save();c.rectangle(-100,-200,2700,1275);c.clip()
        for i,n in enumerate(names):
            q=min(1,max(0,f.p*1.65-.07*i));x=95+206*(7-i)+60*q;y=1010-230*sin(pi*min(1,q*1.05))*(q<.95)+q*q*330
            keep(f,n,P.person(c,n,x,y,f.t,1,.92,'cheer',emo='laugh' if q>.6 else 'surprise',mouth=.7,_mq_air=True,no_shadow=True,scarf=n=='BEN',_rot=.45*q*(1 if i%2 else -1)*(1-smooth((q-.75)/.25)),
                 ankles=T.arms(1,(.13,-.10),(-.12,-.05))))
        c.restore()
        for i in range(len(names)):
            q=min(1,max(0,(f.p*1.65-.07*i-.80)/.45))
            if 0<q<1:
                X=155+206*(7-i)
                oval(c,X,1075,120+90*q,16,'d9f4f2',0,.8*(1-q))
                for b in range(9):oval(c,X+(b-4)*(20+34*q),1075-sin(pi*q)*(120+60*sin(b*3+i)),11,18,'edffff',1,.95)
    f.put(1075,draw)
def laughs(f):
    W=1150
    def draw(c):
        c.save();c.rectangle(-100,-200,2700,W+200);c.clip()
        for n,x,d,k in (('MAYOR',860,1,1.25),('OMAR',1180,1,1.3),('BEN',1500,-1,1.35)):
            keep(f,n,P.person(c,n,x,W+300*k+12*sin(3*f.t+x),f.t,d,k,'cheer',emo='laugh',mouth=.5+.35*abs(sin(7*f.t+x)),_mq_air=True,no_shadow=True,scarf=n=='BEN',lean=.05*sin(5*f.t+x)))
        c.restore()
        rect(c,-100,W,2700,400,'3e9aa3',.94)
        for i in range(9):
            y=W+18+i*22;stroke(c,[(300+(i*217)%700+20*sin(2*f.t+i),y),(460+(i*217)%700+20*sin(2*f.t+i),y)],'9be0dd',8,.8)
        for x in (860,1180,1500):oval(c,x,W,190+10*sin(4*f.t),20,'c4f0ec',0,.75)
        for x in (1105,1235,1180):
            q=(f.t*.9+x*.013)%1;oval(c,x,820+300*q,7,11,'c4f0ec',2,1-q)
    f.put(1400,draw)
line(G,'c08_n4',ROPE(tod='day',pan=(0,-10,1.06)) if False else S(BR,V(1200,690,2300),lambda f:(front(f),),push=1.14) if False else ROPE(tod='day',push=1.10),
     S(BR,V(1080,690,1000),front,push=1.14,shake=.18),S(BR,V(1080,800,1650),splash,pan=(120,60,1.08),shake=.3),S(BR,V(1190,1010,1150),laughs,push=1.12),cues=['this time','and you lose',"it's the best"])

# ---- both ends of the ladder
def carry(f):
    def draw(c):
        for r in T.carry_ladder(c,560,1090,f.t*.72,1,1,'walk',travel=True,emo='happy'):keep(f,r['who'],r)
    f.put(1090,draw)
def pace(u,T_):
    x=560+(M.pose('walk',u*.72,1,'BEN')['travel']-M.pose('walk',0,1,'BEN')['travel'])*K.height('BEN',1)
    return x+70,800
line(G,'c08_n5',S('we_street:day+wet',V(630,800,1250),carry,track=pace))

# ---- the new sign
SG='we_street:day+wet_weak'
def cheers(f):f.town([(420,1080),(650,1110),(1750,1110),(1960,1080)],seed=5,move=['clap','cheer'],emo='happy',d=lambda i:1 if i<2 else -1,look=(.4,-.7))
def cloth(f,still=False):
    u=0 if still else f.u(.10,.50)
    def draw(c):
        if u>=1:return
        y=1000*u*u;c.save();c.translate(1200,328+y);c.rotate(.3*u)
        poly(c,[(-610,-225),(-300,-240),(0,-225),(300,-240),(610,-225),(590,190+30*sin(5*f.t)),(300,160),(0,200),(-300,160),(-590,190)],'c94b42',9)
        for x in (-330,-90,150,380):stroke(c,[(x,-130),(x+20,150)],'9e3530',8)
        c.restore()
    f.put(3000,draw)
line(G,'c08_n6',S(SG,V(1200,640,2000),lambda f:(cheers(f),cloth(f,True)),pan=(0,-150,1.15)),S(SG,V(1200,330,1350),cloth,push=1.10),S(SG,V(1200,330,1100),none,pan=(0,75,1.28)),cues=['home of','and under'])

# ---- the same door
line(G,'c08_n7',DOOR(tod='day',push=1.04),S('we_square:day',V(1330,890,640),lambda f:shoes(f),pan=(-30,0,1.06)),cues=['you push'])
def shoes(f):
    f.put(974,lambda c:keep(f,'BEN',T.push(c,1478,950,f.t,1,.93,0,False,True,draw=False,emo='focused',fx={'sweat'})))
def her(f,**kw):
    q=dict(d=1,emo='neutral',look=(.7,.05),face_yaw=.45);q.update(kw)
    f.on('ROSIE',(1010,1010),**q)
line(G,'c08_r1',S('we_square:day',V(1060,745,680),lambda f:her(f,emo='neutral',brow=.4),push=1.05))
def glance(f):
    f.put(974,lambda c:keep(f,'BEN',T.push(c,1478,950,f.t,1,.93,0,False,True,draw=False,**dict(f.face('BEN','BEN'),emo='smile',look=(-.8,.1),face_yaw=-.15))))
line(G,'c08_b1',S('we_square:day',V(1250,650,760),glance,push=1.12))
def together(f):
    u=f.u(.10,.45);w=f.u(.55,1)
    f.on('ROSIE',(1330,985),d=1,emo='smile',look=(.6,.1),arms_front=True,reach={'l':(-.13,-.40),'r':(.22-.12*u,-.50)})
    f.on('BEN',(1130,1000),d=1,emo='smile',look=(.6,.1),scarf=True,arms_front=True,reach={'l':(-.14,-.36),'r':(.15,-.38)})
line(G,'c08_n8',S('we_square:day',V(1300,690,1250),together,live=dict(door=lambda f:f.u(.10,.45)),push=1.22))

# Looked at both: Pip has turned round between the two pictures; the people come down the steps (their feet follow the steps).
# n1_01: the camera leaves the cabin with Pip still inside, he passes the picture edge.
WAIVE={'HEAD_EDGE':{'c08_n1_01'},'CUT_JUMP':{'c08_n1_04','c08_n4_04'},'WALK_IN_PLACE':{'c08_n1_01'},'FEET_OFF_FLOOR':{'c08_n1_01'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'HEAD_EDGE': ['c08_n1_03'], 'FACE_COVER': ['c08_n4_03'], 'CUT_SIZE': ['c08_n4_03'], 'TAIL_BEHIND': ['c08_b1_01'], 'EXTRA_TWICE': ['c08_n1_01'], 'CUT_GONE': ['c08_n8_01']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
