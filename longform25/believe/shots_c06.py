"""Sunday. A banner, a band, a cake, and a bell that says nothing."""
from be_kit import *
G=globals()
SQ='be_square:day+party';SP='be_square:day';HI='be_hill:day';NB=dict(thecake=False)
AWAY=lambda i:1 if i<4 else -1
def ring(f,emo='happy',move=('cheer','clap','wave'),seed=0,y=1090,**kw):
    f.town([(200+140*i,y+26*(i%2)) for i in range(4)]+[(1620+160*i,y+26*(i%2)) for i in range(5)],move,seed=seed,d=AWAY,emo=emo,**{**dict(look=lambda i:(.6 if i<4 else -.6,0)),**kw})
def town(f):
    ring(f);f.town([(x,1290) for x in(160,420,680,930,1480,1730,1990,2240)],['idle','talk'],seed=5,d=lambda i:1 if i<4 else -1,emo='smile');f.on('BEN',(1200,1150),'wave',d=1,emo='smile')
def band(f):
    y=1120;m=f.k(y)*K.PPM
    def dr(c,r):
        X,Y=r['x'] if 'x' in r else 820,y-.53*m;box(c,X-.36*m,Y-.20*m,.72*m,.42*m,'fffdf6',8,6);box(c,X-.38*m,Y-.24*m,.76*m,.08*m,'d8553d',5,5);box(c,X-.38*m,Y+.18*m,.76*m,.08*m,'d8553d',5,5)
        for q in('l','r'):h=r['hands'][q];stroke(c,[(h[0],h[1]),(X+(.12 if q=='r' else -.12)*m,Y-.24*m)],'c98f5c',9);T.grasp(c,'DRUM',r,q)
    b=.05*abs(sin(9*f.t));b2=.05*abs(sin(9*f.t+1.57))
    f.on('DRUM',(820,y),d=1,emo='happy',look=(.2,.3),reach={'l':(-.20,-.50-b),'r':(.20,-.50-b2)},arms_front=True,after=lambda c,r:dr(c,dict(r,x=820)))
    def tr(who,d):
        def go(c,r):
            h=r['hands'][M.lead(d)[0]];hx,hy=r['head'][:2];hr=r['head'][2];x0=hx+d*.72*hr;y0=hy+.52*hr
            stroke(c,[(x0,y0),(x0+d*.42*m,y0-.02*m)],'33283e',22);stroke(c,[(x0,y0),(x0+d*.42*m,y0-.02*m)],'f3c23f',14);poly(c,[(x0+d*.38*m,y0-.05*m),(x0+d*.56*m,y0-.16*m),(x0+d*.56*m,y0+.12*m),(x0+d*.38*m,y0+.02*m)],'f3c23f',5)
            T.grasp(c,who,r,M.lead(d)[0]) if False else None
        return go
    for i,who in enumerate(('TRUMPET1','TRUMPET2')):
        x=1200+330*i;f.on(who,(x,y+8*i),d=1,emo='smile',look=(.5,-.1),blink=.1,lean=.03*sin(4.5*f.t+i),reach=T.arms(1,(.23,-.71),(.17,-.69)),arms_front=True,after=tr(who,1))
    for i in range(4):
        q=(f.t*.5+i/4)%1;f.put(1300,lambda c,q=q,i=i:T.note(c,760+330*i+30*sin(5*q+i),760-230*q,17,1-q,('ffc94a','e7598b','4fa08f')[i%3]))
def cake(f):
    m=f.k(1060)*K.PPM;f.on('BEN',(1450,1100),d=1,emo='surprise' if f.p<.6 else 'smile',look=(.8,.1));f.on('BAKER',(2080,1100),'proud',d=-1,emo='happy',look=(-.7,.1))
line(G,'c06_n1',S(SQ,V(1200,840,2200),town,push=1.35,transition='in'),S(SQ,V(1140,900,1400),band,pan=(50,0,1.12),live=NB),IN(SQ,V(1740,850,1080),cake,1.2),cues=["there's a band","and there's a cake"])
def grab(f,x=905,y=1040,emo='angry',s=0,**kw):
    f.on('BEN',(x,y),'pull',d=1,emo=emo,look=(.7,.2),reach=T.arms(1,(.24,-.26+s),(.21,-.24+s)),arms_front=True,**kw)
def want(f):
    ring(f,'smile',['idle','talk']);f.on('BEN',(860,1090),d=1,emo='surprise',look=(.7,-.2));f.on('HANK',(610,1200),'point',d=1,emo='happy',look=(.7,-.1))
def breath(f):
    f.town([(560+230*i,1120+20*(i%2)) for i in range(6)],seed=0,d=-1,emo='surprise',blush=.8,look=(-.6,0),mouth=0)
def believe(f):
    f.put(1003,lambda c:T.rays(c,860,860,190,1500,22,f.t*.5,'fff0b0',.40));ring(f,'happy',['clap','cheer']);f.on('BEN',(860,1080),d=1,emo='sad',look=(.3,.3))
line(G,'c06_n2',S(SQ,V(1050,830,1700),want,push=1.22,live=NB),IN(SP,V(1150,920,1250),breath,1.25,live=dict(frame=False,thecake=False)),S(SQ,V(1080,820,1900),believe,push=1.25,live=NB),cues=["four hundred","and they all"])
def pull(f):
    ring(f,'smile',['idle'],look=lambda i:(.6 if i<4 else -.6,0));grab(f,s=.004*sin(33*f.t));f.put(1062,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t))
def red(f):
    who='RB%d'%round(12*f.u(0,.25)+12*f.u(.45,.75))            # the skin itself goes red, then purple
    f.on(who,(905,1040),'pull',d=1,name='BEN',emo='angry',look=(.7,.2),reach=T.arms(1,(.24,-.26+.004*sin(40*f.t)),(.21,-.24+.004*sin(40*f.t))),arms_front=True)
    f.put(1062,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t,4))
def noding(f):
    f.on('BEN',(770,1080),'pant',d=1,emo='sad',look=(.6,.3),z=1081);f.put(1009,lambda c:A.bird(c,1200,1008-2.72*215,1.0,-1,f.t))
line(G,'c06_n3',S(SQ,V(1000,850,1300),pull,push=1.2,live=NB),IN(SQ,V(1000,810,700),red,1.25,shake=.2,live=NB),S(SQ,V(1120,720,1200),noding,push=1.18,live=NB),cues=["you go red","the bell"])
def first(f):
    f.on('TOWN3',(1300,1130),'laugh',d=-1,emo='laugh',look=(-.6,0));f.on('TOWN1',(1080,1110),d=1,emo='surprise',look=(.7,.2));f.on('TOWN5',(1540,1115),d=-1,emo='surprise',look=(-.7,.2))
def more(f):ring(f,'laugh',['laugh','laugh_at']);f.on('BEN',(1200,1160),d=1,emo='sad',look=(.2,.6))
def trick(f):
    f.on('HANK',(1200,1140),'shrug',d=-1,emo='bored' if False else 'neutral',look=(-.6,.1));f.town([(860,1100),(1540,1100)],['nod'],seed=0,d=lambda i:1-2*i,emo='smile')
def smallvan(f):
    m=f.k(1140)*K.PPM;q=.5+.1*sin(5*f.t)
    f.on('BAKER',(1200,1140),'talk',d=-1,emo='smile',look=(-.6,.2),reach={'l':(-.20,-.62),'r':(-.06,-.52)},arms_front=True)
    def pic(c):bubble_pic(c,760,620,170,lambda c,r:T.van(c,0,0,.30*r),d=-1)
    f.put(1200,pic)
line(G,'c06_n4',IN(SP,V(1300,860,900),first,1.3,live=dict(frame=False,thecake=False)),S(SQ,V(1200,850,1900),more,push=1.25,live=NB),IN(SP,V(1200,820,1080),trick,1.12,live=dict(frame=False,thecake=False)),IN(SP,V(1040,800,1050),smallvan,1.2,live=dict(frame=False,thecake=False)),cues=["then somebody else","big hank","the baker"])
def turn(f):
    for i in range(9):
        x=(270+165*i) if i<4 else (1560+165*(i-4));f.walk(P.TOWN[(i*11)%40],x,x+(-1 if i<4 else 1)*3000,1090+26*(i%2),'walk',d=-1 if i<4 else 1,name='T%d'%i,emo='neutral',t0=.18*(i%5))
    f.on('BEN',(1200,1160),d=1,emo='sad',look=(-.3+.6*f.p,.1))
def rub(f):
    for i,(who,x) in enumerate((('TOWN0',640),('TOWN2',960),('TOWN22',1280))):f.on(who,(x,1050+10*i),view='back',d=1,reach={'r':(.17+.05*sin(8*f.t+i),-.86+.03*cos(8*f.t+i)),'l':(-.13,-.36)})
def eat(f):
    m=f.k(1060)*K.PPM;u=f.p
    def go(c):
        A.cake(c,1760,1060,m)
        for k_ in range(int(u*4.9)):q=(1760+(-.40+.22*k_)*m,1060-1.12*m);oval(c,q[0],q[1]+.12*m,.17*m,.26*m,'f0d2a0',0) if False else None
    f.put(1060,go)
    for i,(who,x,d) in enumerate((('TOWN0',1440,1),('TOWN22',2010,-1),('HANK',2200,-1))):
        def pl(c,r,i=i,d=d,who=who):
            q=M.lead(d)[0];h=r['hands'][q];poly(c,[(h[0]-34,h[1]-12),(h[0]+34,h[1]-12),(h[0]+28,h[1]-52),(h[0]-28,h[1]-52)],'ffd9e0',5);box(c,h[0]-36,h[1]-62,72,14,'fffdf6',5,4);T.grasp(c,who,r,q)
        b=.10*abs(sin(3.2*f.t+i));f.on(who,(x,1110),d=d,emo='happy',look=(.3*d,.3),reach=T.arms(d,(.17,-.56-b),(-.12,-.36)),arms_front=True,after=pl)
line(G,'c06_n5',S(SQ,V(1200,850,2000),turn,push=1.28,live=NB),S('be_garage:day',V(850,560,1500),rub,push=1.22,live=dict(n=lambda f:int(410*(1-f.u(.05,.95))))),IN(SQ,V(1740,850,1300),eat,1.15,live=NB),cues=["they rub","they eat"])
def behind(f):
    m=f.k(1070)*K.PPM
    f.on('OMAR',(1250,1062),d=-1,emo='sad',look=(-.7,.1),z=1062);f.put(1070,lambda c:T.icevan(c,1660,1070,m,-1));f.on('BEN',(620,1220),view='back' if False else 'front',d=-1,emo='sad',look=(-.5,.6))
    f.town([(300,1110),(420,1090)],['laugh'],seed=0,d=1,emo='laugh')
def alone_(f):
    f.on('BEN',(1200,1180),'shame' if f.p<.55 else 'idle',d=-1,emo='sad',look=(-.3,.6))
    m=f.k(1040)*K.PPM;f.put(1040,lambda c:T.icevan(c,1900,1040,m,-1));f.on('OMAR',(1500,1030),d=-1,emo='sad',look=(-.7,.2),z=1030)
line(G,'c06_n7',S(SP,V(1050,850,1600),behind,pan=(190,20,1.45),live=dict(frame=False,thecake=False)),S(SP,V(1330,860,1300),alone_,push=1.14,live=dict(frame=False,thecake=False)),cues=["but you don't"])
def worst(f):f.on('BEN',(1200,1170),'shame',d=1,emo='sad',look=(.1,.7))
def quake(f):
    w=8*sin(37*f.t);ring(f,'scared',['nervous','surprised'],look=lambda i:(.2,-.7));f.on('BEN',(1200,1160),d=1,emo='surprise',look=(.4,-.8));f.put(1250,lambda c:[oval(c,(i*271)%2400,1330-((f.t*260+i*53)%260),13+i%9,10+i%7,'f0c08a',0,.6) for i in range(22)])
line(G,'c06_n6',S(SP,V(1200,860,1200),worst,push=1.5,live=dict(thecake=False)),S(SP,V(1300,700,2000),quake,shake=1.0,push=1.12,live=dict(thecake=False,ang=lambda f:.10*sin(13*f.t))),cues=["and then the ground"])
def told(f):
    def s(c,r):
        a,b=r['hands']['l'],r['hands']['r'];stroke(c,[(a[0]+(b[0]-a[0])*i/12,a[1]+(b[1]-a[1])*i/12+6*sin(pi*i/12)) for i in range(13)],'fffdf6',6);T.grasp(c,'COLE',r,'l');T.grasp(c,'COLE',r,'r')
    f.on('COLE',(1200,1180),'cheer',d=1,emo='angry',look=(.4,-.1),after=s);f.town([(700,1090),(900,1070),(1550,1080),(1740,1100)],['surprised'],seed=0,d=lambda i:1 if i<2 else -1,emo='scared',look=lambda i:(.5 if i<2 else -.5,-.5))
line(G,'c06_c1',IN(SP,V(1200,840,950),told,1.4,shake=.35,live=dict(frame=False,thecake=False),transition='out'))
# The camera glides from Ben past the van to Omar, so Ben leaves the picture.
# The drummer's elbows stand out beside the drum on purpose.
# n3: the same Ben in 24 skin steps, one figure hands over to the next at the same place.
WAIVE={'POP':{'c06_n3_02'},'ELBOW':{'c06_n1_02'},'HEAD_EDGE':{'c06_n7_01'},'CUT_JUMP':{'c06_n7_02'},'CUT_GONE':{'c06_n6_01'}}
