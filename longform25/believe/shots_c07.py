"""The Marble rolls. And for the first time, Omar does not believe in him."""
from be_kit import *
G=globals()
HI='be_hill:day';RD='be_road:day';SP='be_square:day';NC=dict(thecake=False)
RUN=dict(walk='run')
def runners(f,xs,y=930,seed=0,emo='scared'):f.town([(x,y+46*(i%3)) for i,x in enumerate(xs)],'run',seed=seed,d=1,emo=emo,walk='run')
def crackneck(f):
    t=f.t
    def go(c):
        for pts in([(1560,706),(1600,718),(1618,700),(1650,716),(1690,700)],[(1600,676),(1630,694),(1662,680),(1700,690)]):
            n=max(2,int(len(pts)*min(1,t/.8)+.5));stroke(c,pts[:n],'33283e',9)
        for i in range(9):
            q=(t*1.3+i/9)%1;oval(c,1560+i*22,730+70*q*q,6+i%4,5+i%3,'a84c34',0,1-q)
    f.put(773,go)
def coin(f):pass
def go_(f):f.put(774,lambda c:A.dust(c,1300-520*f.t,800,240,f.t,10))
line(G,'c07_n1',S(HI,V(1630,690,620),crackneck,shake=.7,push=1.25,transition='in'),S(HI,V(1500,480,1700),coin,pan=(-80,0,1.10),live=dict(lean=lambda f:-.55*f.u(.05,.95))),
     S(HI,V(1250,620,1900),go_,shake=.7,pan=(-260,0,1.08),live=dict(lean=-1,off=lambda f:-120-560*f.t)),cues=["the marble leans","and it rolls"])
def tower(c,x=1560,y=864):
    for d in(-1,1):stroke(c,[(x+d*50,y-330),(x+d*86,y)],'7a4a34',18)
    stroke(c,[(x-78,y-70),(x+58,y-250)],'7a4a34',10);box(c,x-90,y-520,180,200,'b8895a',10,7);[stroke(c,[(x-88,y-470+60*i),(x+88,y-470+60*i)],'6d6470',8) for i in range(3)];poly(c,[(x-106,y-516),(x,y-610),(x+106,y-516)],'8a4a34',7)
def tow(f):
    SMASH(f,1560,200,620,tower,cols=('b8895a','7a4a34','6d6470'))
    th=(1560-RR*.8-200)/620;t=f.t-th
    if t>0:f.put(869,lambda c:[oval(c,1560+(i*61-420)*t*1.5+300*t,560+(i%5)*40-300*t+900*t*t,16+i%9,20+i%9,'7fd0ea',4,max(0,1-t*.7)) for i in range(16)])
def cine(c):
    A.house(c,1400,390,480,470,'c97a5c',250,'CINEMA','3f6f6a')
def cin(f):SMASH(f,1640,150,700,cine,cols=('c97a5c','3f6f6a','fff3da','8a5636'),n=34)
def endroad(f):
    f.town([(1500+150*i,960+60*(i%2)) for i in range(6)],['nervous','surprised','hands_on_head'],seed=0,d=-1,emo='scared',look=(-.7,-.3));f.on('BEN',(1330,1000),d=-1,emo='surprise',look=(-.7,-.3))
line(G,'c07_n2',S(RD,V(1250,620,2000),tow,shake=.6,push=1.12,live=rock_live(200,620)),S(RD,V(1280,620,2000),cin,shake=.8,push=1.12,live=rock_live(150,700)),S(RD,V(1200,660,2200),endroad,shake=.5,push=1.15,live=rock_live(-250,130)),cues=["it rolls over the old","there's one road"])
def allrun(f):
    f.on('BEN',(1230,1040),d=-1,emo='angry',look=(-.7,-.2));runners(f,[780,920,1420,1580,1740],950)
def should(f):f.on('BEN',(1230,1040),'fist_pump' if f.p>.55 else 'idle',d=-1,emo='angry',look=(-.7,-.25))
line(G,'c07_n3',S(RD,V(1230,820,1700),allrun,shake=.4,push=1.2,live=rock_live(-300,60)),S(RD,V(1130,800,900),should,shake=.35,push=1.25,live=rock_live(-60,60)),cues=["there are four"])
def tryb(f):
    f.on('BEN',(905,1040),'pull',d=1,emo='angry',look=(.7,.2),reach=T.arms(1,(.24,-.26+.004*sin(36*f.t)),(.21,-.24)),arms_front=True);f.put(1062,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t))
def still(f):f.on('BEN',(860,1070),'surprised' if f.p>.4 else 'idle',d=1,emo='surprise',look=(.8,-.1))
line(G,'c07_n4',S(SP,V(1010,840,1300),tryb,shake=.35,push=1.2,live=NC),IN(SP,V(960,820,820),still,1.22,shake=.3,live=NC),cues=["because there's still"])
def wrong(f):
    runners(f,[300,520,760,1000],930);f.walk('OMAR',2050,300,1010,'run',emo='angry',look=(-.8,0))
def closer(f):f.walk('OMAR',2000,-1500,1120,'run',emo='angry',look=(-.8,0),speed=.62);runners(f,[700,1000,1300],960,5)
def toyou(f):f.on('BEN',(860,1120),d=1,emo='surprise',look=(.8,0));f.walk('OMAR',1700,1290,1120,'run',emo='scared',look=(-.8,0),stop='pant')
line(G,'c07_n5',S(RD,V(1250,820,1900),wrong,shake=.3,push=1.12),S(RD,V(1800,860,1200),closer,shake=.3,track=chase(2000,860,.62,-1,'run',-60,A.ppm(1120)/K.PPM,'OMAR')),S(RD,V(1020,840,1100),toyou,shake=.35,push=1.12),cues=["everybody's running","to you"])
def talk2(f,eb,eo,mb='idle',mo='idle',lb=(.7,-.05),lo=(-.7,.05)):
    f.on('BEN',(1020,1130),mb,d=1,emo=eb,look=lb);f.on('OMAR',(1350,1130),mo,d=-1,emo=eo,look=lo)
RL=rock_live(-380,40)
line(G,'c07_b1',IN(RD,V(1180,850,900),lambda f:talk2(f,'scared','surprise','shout'),1.3,shake=.3))
line(G,'c07_o1',IN(RD,V(1230,840,760),lambda f:talk2(f,'surprise','smile',lo=(.5,-.5)),1.25,shake=.25))
def liar(f):
    f.on('OMAR',(1210,1130),d=-1,emo='smile',look=(.5+.2*sin(3*f.t),-.5));f.put(1131,lambda c:T.sweat(c,f.s.rigs['OMAR'],f.t,4))
def bak(c):A.house(c,1430,360,470,500,'f7dfb4',270,'BAKERY','d8553d')
def bakery(f):
    SMASH(f,1660,250,700,bak,cols=('f7dfb4','d8553d','8a5636'),n=30);t=f.t-(1660-RR*.8-250)/700
    if t>0:f.put(870,lambda c:[bun(c,1560+(i*83)%300+(200+60*i)*t,560-(420+30*(i%4))*t+1000*t*t,i) for i in range(12)])
def bun(c,x,y,i):oval(c,x,min(y,880),30,21,('e0a050','c9803a','f0c070')[i%3],5)
line(G,'c07_n6',IN(RD,V(1200,820,560),liar,1.35,shake=.2),S(RD,V(1300,640,1950),bakery,shake=.9,push=1.12,live=rock_live(250,700)),cues=["the rock takes"])
def lookup(f):
    f.on('OMAR',(1230,1130),d=-1,emo='surprise' if f.p<.5 else 'scared',look=(-.7,-.6));f.put(1400,lambda c:rect(c,0,0,2400,1350,'33283e',.30*f.p))
def huge(f):pass
def smallb(f):f.on('BEN',(1140,872),d=-1,emo='scared',look=(-.7,-.6))
def grabs(f):
    u=smooth(f.t/.35);hold2(f,u)
def hold2(f,u=1,eb='surprise',eo='scared',lo=(-.75,-.15)):
    """Omar holds Ben's near arm with both round hands"""
    f.on('BEN',(1040,1130),d=1,emo=eb,look=(.7,-.05),reach=T.arms(1,(.20,-.50),(-.13,-.36)))
    H=K.height('OMAR',f.k(1130));HB=K.height('BEN',f.k(1130));x=1288-18*u;hx=1040+.17*HB;hy=1130-.50*HB
    a=((hx+14-x)/H,(hy-1130)/H);rest=(-.17,-.55);q=[rest[j]+(a[j]-rest[j])*u for j in(0,1)]
    f.on('OMAR',(x,1130),d=-1,emo=eo,look=lo,reach={'l':(q[0],q[1]+.02),'r':(q[0]+.05,q[1]-.03)},arms_front=True,z=1131)
line(G,'c07_n7',IN(RD,V(1210,820,560),lookup,1.35,shake=.2),S(RD,V(640,520,1000),huge,shake=.6,pan=(0,-80,.80),live=rock_live(500,60)),S(RD,V(900,560,1450),smallb,shake=.5,push=1.12,live=rock_live(420,70)),S(RD,V(1160,835,900),grabs,shake=.35,push=1.08),cues=["he sees how big","and he sees how","and he grabs"])
line(G,'c07_o2',IN(RD,V(1200,800,900),lambda f:hold2(f,1,'surprise','sad'),1.06,shake=.3))
def eyes(f):
    hold2(f,1,'surprise','sad',(-.6,.1))
    def tear(c):
        r=f.s.rigs['OMAR'];x,y,h=r['head'][:3];q=(f.t*.55)%1;oval(c,x+.06*h,y+.36*h+.45*h*q,.07*h,.10*h,'9fe3fb',2,1-.6*q)
    f.put(1132,tear)
line(G,'c07_n8',S(RD,V(980,640,1700),eyes,shake=.45,push=1.12,live=rock_live(210,60)),IN(RD,V(1180,820,700),eyes,1.2,shake=.15),cues=["for the first"])
def wrong2(f):
    f.on('BEN',(1140,1130),d=1 if f.t<.45 else -1,emo='smile' if f.t>.3 else 'surprise',look=(.4 if f.t<.45 else -.7,-.15))
line(G,'c07_n9',IN(RD,V(1130,820,520),wrong2,1.3,shake=.15))
ST_=1180-RR-60
def turnr(f):f.on('BEN',(1240,872),d=-1,emo='angry',look=(-.7,-.35));f.on('OMAR',(1470,890),d=-1,emo='scared',look=(-.7,-.5))
def handsup(f):
    u=smooth(f.t/.45);f.on('BEN',(1240,872),'push' if u>.5 else 'idle',d=-1,emo='angry',look=(-.7,-.3),reach=T.arms(-1,(.16+.24*u,-.57-.06*u),(.12+.26*u,-.51-.02*u)),arms_front=True);f.on('OMAR',(1470,890),d=-1,emo='scared',look=(-.7,-.5))
STOP=760
def rx(f):return min(STOP,STOP-900*(.55-f.t)) if f.t<.55 else STOP-6*exp_(f.t-.55)
def exp_(t):return 2.718**(-5*t)*sin(30*t)
def stops(f):
    BRACE(f,rock=STOP,emo='angry');f.on('OMAR',(1420,890),'cower',d=-1,emo='scared',look=(-.7,-.3))
    f.put(880,lambda c:(SHOCK(c,STOP+40,880,240,f.t-.55),bang(c,STOP+330,740,120,f.t-.55,14)))
def ballish(f):
    x=BRACE(f,rock=STOP,emo='smile');f.on('OMAR',(1420,890),'surprised',d=-1,emo='shock',look=(-.7,-.4))
SR=dict(rock=STOP,roll=STOP/RR,dusty=0)
line(G,'c07_n10',IN(RD,V(1200,760,700),turnr,1.2,shake=.5,live=rock_live(150,120)),S(RD,V(1140,700,900),handsup,shake=.7,push=1.12,live=rock_live(100,230)),S(RD,V(980,600,1500),stops,shake=.8,push=1.1,live=dict(rock=rx,roll=lambda f:rx(f)/RR)),S(RD,V(1000,560,1700),ballish,pan=(60,90,1.45),live=SR),cues=["you put up","and five hundred","like a"])
def quiet(f):
    BRACE(f,rock=STOP,emo='angry');f.on('OMAR',(1420,890),'surprised',d=-1,emo='shock',look=(-.7,-.4));f.town([(1720+130*i,900+40*(i%2)) for i in range(5)],['cower','hide_eyes'],seed=0,d=-1,emo='scared')
def peek(f):
    f.town([(1450,1060),(1660,1080),(1870,1060)],['hide_eyes'] if f.p<.35 else ['surprised'],seed=0,d=-1,emo='surprise',look=(-.7,-.3))
def whisper(f):
    f.on('TOWN0',(1500,1080),'whisper',d=1,emo='happy',look=(.7,0));f.on('TOWN22',(1760,1090),'surprised',d=-1,emo='happy',look=(-.7,-.2))
def heavy(f):
    s=70*f.u(.1,1);BRACE(f,rock=STOP+s,emo='scared');f.put(880,lambda c:(T.sweat(c,f.s.rigs['BEN'],f.t,4),A.dust(c,STOP+s+440,884,70,f.t,6)))
line(G,'c07_n11',S(RD,V(1300,620,2100),quiet,push=1.2,live=SR),IN(RD,V(1660,850,1000),peek,1.25),IN(RD,V(1630,860,800),whisper,1.25),S(RD,V(1080,680,1150),heavy,shake=.6,push=1.15,live=dict(rock=lambda f:STOP+70*f.u(.1,1),roll=lambda f:(STOP+70*f.u(.1,1))/RR,dusty=0)),cues=["then behind","somebody whispers","and the rock"])
def paper(f):
    f.on('ROSIE',(1500,1120),'shout',d=1,emo='angry',look=(.8,0));f.town([(1880,1090),(2080,1110)],['surprised'],seed=0,d=-1,emo='surprise',look=(-.7,0))
line(G,'c07_r1',IN(RD,V(1620,860,950),paper,1.35,shake=.15))
def proud(f):f.on('ROSIE',(1500,1120),'arms_crossed',d=1,emo='smile',look=(.6,-.1))
def lookrock(f):
    BRACE(f,rock=STOP+70,emo='scared');f.town([(1500+130*i,900+44*(i%2)) for i in range(6)],['think','idle'],seed=0,d=-1,emo='neutral',look=(-.7,-.4))
def probably(f):
    f.town([(1330,1080),(1560,1100),(1800,1080)],['shrug','nod'],seed=0,d=lambda i:(1,-1,-1)[i],emo='neutral',look=lambda i:((.6,-.6,-.6)[i],0))
line(G,'c07_n12',IN(RD,V(1500,850,760),proud,1.2),S(RD,V(1250,620,1900),lookrock,push=1.15,live=dict(rock=STOP+70,roll=(STOP+70)/RR,dusty=0)),IN(RD,V(1560,870,1050),probably,1.25),cues=["everybody looks","and everybody"])
def thanks(f):BRACE(f,rock=STOP+70,emo='happy',look=(.3,-.1));f.put(880,lambda c:T.sweat(c,f.s.rigs['BEN'],f.t,2))
def stepx(f):return STOP+70-46*f.t-30*max(0,f.t-.8)**2
def steps(f):
    x=stepx(f);H=K.height('BEN',f.k(872));off=(RR*RR-(RR-.57*H-6)**2)**.5;X=x+off+.40*H
    f.on('BEN',(X,872),'walk',d=-1,t=TFOR('BEN',STOP+70-x,H,-1),emo='smile',look=(-.6,-.3),reach=T.arms(-1,(.40,-.63),(.38,-.53)),arms_front=True);f.on('OMAR',(X+240,900),'walk',d=-1,t=TFOR('OMAR',STOP+70-x,K.height('OMAR',f.k(900)),-1),emo='happy',look=(-.7,-.2))
def tenx(f):return 1500-270*f.t
def ten(f):
    x=tenx(f);H=K.height('BEN',f.k(872));off=(RR*RR-(RR-.57*H-6)**2)**.5;X=x+off+.40*H;kk=f.k(872);tt=0
    q=270*f.t/H
    lo,hi=0,20
    g=lambda t:abs(M.pose('run',t,-1,'BEN')['travel']-M.pose('run',0,-1,'BEN')['travel'])
    for _ in range(22):
        mid=(lo+hi)/2
        if g(mid)<q:lo=mid
        else:hi=mid
    f.on('BEN',(X,872),'run',d=-1,t=lo,emo='angry',look=(-.6,-.2),reach=T.arms(-1,(.40,-.63),(.38,-.53)),arms_front=True)
def edge(f):
    u=f.p;w=max(0,(u-.42)/.58);kk=f.k(474+350)*.62;H=K.height('BEN',kk)
    x=735+75*smooth(u/.42)+560*w;y=146+170*w*w                 # pushed over the ledge; still in the air at the cut
    f.put(700,lambda c:(A.ball(c,x,y,330,-2+.35*smooth(u/.42)+1.7*w,'day'),))
    f.put(701,lambda c:(poly(c,[(-20,470),(700,480),(760,520),(735,640),(790,760),(700,900),(-20,900)],'cf6a44',7),stroke(c,[(-20,560),(740,570)],'a84c34',7,.6),stroke(c,[(-20,700),(760,710)],'a84c34',7,.6)))
    off=(330*330-(330-.57*H-6)**2)**.5;bx=735+75*smooth(min(u,.42)/.42)-off-.40*H
    if u<.46:f.on('BEN',(bx,474),'walk',d=1,lean=.20,emo='angry',look=(.7,-.1),reach=T.arms(1,(.40,-.63),(.38,-.53)),arms_front=True,k=kk,z=702,t=TFOR('BEN',bx-(735-off-.40*H),H))
    else:f.on('BEN',(bx,474),'pant',d=1,emo='happy',look=(.7,.2),k=kk,z=702)
line(G,'c07_n13',IN(RD,V(1230,690,560),thanks,1.25,live=dict(rock=STOP+70,roll=(STOP+70)/RR,dusty=0)),S(RD,V(1050,620,1700),steps,pan=(-80,0,1.10),live=dict(rock=stepx,roll=lambda f:stepx(f)/RR)),S(RD,V(1250,600,1900),ten,shake=.4,pan=(-260,0,1.08),live=dict(rock=tenx,roll=lambda f:tenx(f)/RR)),S('be_lake:day',V(1050,560,1900),edge,shake=.4,pan=(140,60,1.05),live=dict(rock=False)),cues=["you push it","ten steps","round the corner"])
def lands(f):
    t=f.t-.12;m=230;q=f.t/.657;y=444-(240*(1-.45*q-.55*q*q) if q<1 else FALL(t,444-520,444,3600,.10))
    f.put(840,lambda c:(A.ball(c,1620,y,420,1.9,'day'),[poly(c,[(1320+i*120,866),(1360+i*120,826+8*(i%2)),(1420+i*120,866)],'d9a870',5) for i in range(5)] if t>.5 else None,SHOCK(c,1620,866,330,t-.53)))
def notpaper(f):f.on('BEN',(1030,880),'pant',d=1,emo='smile',look=(.8,-.2));f.on('OMAR',(810,890),'surprised',d=1,emo='shock',look=(.7,-.3))
def windows(f):
    def go(c):
        for i,(hx,w) in enumerate(((1490,310),(1840,320),(2190,300))):
            top=850-(460,520,480)[i]
            for j,q in enumerate((.10,.72)):
                X,Y=hx+w*q+28,top+58+36;t=f.t-.10-.10*(2*i+j)
                if t>0:
                    box(c,X-28,Y-36,56,72,'4a3a44',6,5)
                    for k_ in range(9):
                        a=k_*.7+i;px=X+cos(a)*150*t;py=Y+sin(a)*110*t+700*t*t
                        if py<870+12*(k_%3):poly(c,[(px-13,py),(px+4,py-17),(px+12,py+9)],'cdf3f6',3)
                        else:poly(c,[(px-13,876+10*(k_%3)),(px+4,868+10*(k_%3)),(px+12,880+10*(k_%3))],'cdf3f6',3)
    f.put(860,go);f.town([(1420,1010),(1720,1030),(2050,1010)],['surprised','hands_on_head'],seed=0,d=1,view='front',emo='shock',look=(.4,-.6))
line(G,'c07_n14',S('be_lake:day',V(1500,600,1700),lands,shake=1.0,push=1.08,live=dict(rock=False)),S('be_lake:day',V(1200,620,1400),notpaper,pan=(50,0,1.15)),S(RD,V(1800,720,1200),windows,shake=.5,push=1.15,transition='out'),cues=["it isn't","every window"])
# He stands on the high ledge at the end of the road (own floor). The run is shown in three places; the crowd is seen from new sides after each cut.
WAIVE={'FEET_OFF_FLOOR':{'c07_n13_04'},'CUT_JUMP':{'c07_n5_02','c07_n5_03'},'CUT_SIDE':{'c07_n3_01'},
 'CUT_GONE':{'c07_n11_02','c07_n11_03','c07_n12_03','c07_n13_03','c07_n6_01','c07_n7_04','c07_n9_01'}}
