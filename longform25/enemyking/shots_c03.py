"""Saturday two. One unmade tag buys five weeks of luxuries."""
from ek_kit import *
from ek_kit import _grasp

ns=globals()
Y,R,W='BEN','RUFUS','BERTRAM'
town='ek_whitetown'
street=town+'+street'
party=town+':dusk+party'
room='ek_bedroom:night'
white=P.WHITE
sun=dict(crowd=True,mood='frozen',light='gold')
calm=(0,0,.96)

def cut(id,*shots,cues=()):
    line(ns,'c03_'+id,*shots,cues=cues)

def child(f,x,y=1100,**kw):
    f.on(Y,(x,y),**dict(dict(helmet=0,lace='clover',look=(.74,-.63),face_yaw=.62),**kw))

def stride(f,who,x,y,d,p,span,k=None,**kw):
    # One support foot at a time. First and last half strides gather the feet.
    k=k or f.k(y)
    h=K.height(who,k)
    a,b=ramp(p,0,.54),ramp(p,.46,1)
    if span<0:a,b=b,a
    dx=(a+b)*span/2
    feet={l:((v*span-dx)/h+side*.052,-.0385-.075*sin(pi*v))
          for l,v,side in [('r',a,1),('l',b,-1)]}
    f.on(who,(x+dx,y),k=k,d=d,ankles=feet,motion_yaw=.84*d,
         travel=dx/h,stance=tuple(l for l,v in zip("rl",(a,b)) if v in (0,1)),root_y=.016*sin(pi*p),**kw)

def L(x,y,w,paint,crowd='red',**kw):
    """Lead 2 Jan: the same moment from a child's eye height, rail, river and towns behind, people 1.75 times as big."""
    g=S('ek_bridge_low+match',V(x,y,w),paint,live=dict(crowd=crowd,mood='frozen',light='gold'),**kw)
    g.eye_low=True
    return g
def far(f,x,wide):return wide if getattr(f.g,'eye_low',False) else x

def meet(f):
    child(f,1080,emo='worried')
    stride(f,R,1480,1100,-1,f.u(0,.67),-145,look=(-.7,.61),face_yaw=-.63,emo='focused')

def almost(f):
    a=f.u(.05,.49)
    child(f,1080,emo='worried',blink=sin(pi*f.u(.69,.85)))
    f.on(R,(far(f,1335,1560),1100),d=-1,face_yaw=-.56,look=(-.6,.72),emo='focused',
         reach={'l':(-.16-.152*a,-.34-.09*a)},arms_front=True)
def refuses(f):
    a=1-f.u(.23,.57)
    child(f,1080,emo='surprised')
    stride(f,R,1335,1100,-1,f.u(.43,.95),118,face_yaw=-.56,look=(-.66,.75),
           emo='sad',reach={'l':(-.16-.152*a,-.34-.09*a)},arms_front=True)

def laced(g,b,way):
    """The chapter lace on the SCREEN (the kit draws it in camera coordinates, a strip of the picture stays uncovered)."""
    base=g.paint;g.transition=False
    def paint(f):
        base(f);q=f.t/.55 if way=='in' else (f.t-f.s.length)/.55
        if abs(q)<1:TOP.append(lambda c:bridge(c,b,q))
    g.paint=paint
    return g

cut('n1',laced(S(BR,V(1250,820,1260),meet,live=sun,push=1.08),2,'in'),
    L(1285,420,1330,almost,tilt=30),
    S(BR,V(1225,753,906),refuses,live=sun,whip=V(1275,852,1160)),
    cues=['he could','he looks'])

def dance(f):
    stride(f,Y,1080,1100,1,f.u(.12,.75),121,helmet=0,lace='clover')
    f.on(R,(1453,1100),d=-1)
def again(f):
    child(f,1115,emo='surprised',look=(.7,-.7))
    stride(f,R,1470,1100,-1,f.u(.1,.62),135,emo='sad',face_yaw=-.5,look=(-.6,.62),mouth=.06)
def grin(f):
    child(f,1201,emo='happy' if f.p>.28 else 'surprised',mouth=.1+.65*f.u(.26,.72))
    if not getattr(f.g,'eye_low',False):f.on(R,(1588,1100),d=-1,look=(-.7,.7),emo='sad')
cut('n2',S(BR,V(1250,1083,692),dance,pan=(70,0,.97),live=sun),
    L(1330,445,1330,again,pan=(60,0,1.0),push=1.05),
    L(1225,600,720,grin,'white',push=1.07),
    BACKSTEP(x=1390,steps=4,gap=1.28,SMALL=dict(helmet=0,emo='happy',lace='clover',la=-.62,ra=.75),
             BIG=dict(emo='worried',la=-.68,ra=.69),live=sun,pan=calm),cues=['and he','and you','are chasing'])

end='ek_bridge_redend'
def edge(f):
    p=f.u(.02,.45)+f.u(.52,.96)
    for w,x,d in [(R,1260,-1),(Y,960,1)]:
        stride(f,w,x+105*int(p),1000,d,p%1,105,emo='worried' if d<0 else 'happy',
               **(dict(helmet=0,lace='clover') if d>0 else {}))
def drop(f):
    """The heel slips, he tips over backwards, arms like a mill, and sits up again in the shallow water."""
    a=f.u(.16,.36);b=ramp(f.p,.20,.36)**1.5
    rot=.82*sin(pi*ramp(f.p,.10,.50)**.9)
    x=1470+330*a;y=1000+236*b
    child(f,1170,1000,emo='surprised',mouth=.5*f.u(.2,.34))
    k=f.k(1000);h=K.height(R,k);q=(1-f.u(.42,.55))
    def king(c):
        c.save();c.translate(x,y);c.rotate(rot);c.translate(-x,-y)
        r=P.person(c,R,x,y,f.t,-1,k,'idle',no_shadow=f.p>.14,emo='surprised',mouth=.7*f.u(.12,.2)*q+.1,face_yaw=-.15,look=(-.6,.3),
            la=(-.25-f.u(.08,.16)*(1.0+.75*sin(21*f.t))*q,-.2),ra=(.25+f.u(.08,.16)*(1.0+.75*cos(21*f.t))*q,.2),
            ankles={'l':(-.06-.16*f.u(.08,.18)*(1-b),-.0385-.10*f.u(.08,.18)*(1-b)),'r':(.06,-.0385)},wet=b>.85)
        c.restore()
        X,Y,rad=r['head'];dx,dy=X-x,Y-y
        r['head']=(x+dx*cos(rot)-dy*sin(rot),y+dx*sin(rot)+dy*cos(rot),rad)
        f.s.rigs[R]=r
    f.put(1020,king)
    if b>.55:
        f.live(wade=(x,1130,247))
        def spray(c):
            for side in (-1,1):
                u=f.u(.33,.66+.05*side)
                A.splash(c,x+side*(76+66*u),1130,105,u,seed=7+side)
        f.put(1510,spray)
def fans(f,why=False):
    for i,(x,y) in enumerate([(740,990),(1000,948),(1460,976),(1640,960),(855,1130),(1550,1130)]):
        d=1 if not why or i%2==0 else -1
        f.on(white[[3,8,13,18,23,28][i]],(x,y),'idle' if why else 'clap',d,face_yaw=.65*d,
             emo='confused' if why else 'happy',helmet=False if i%3==1 else 0,
             face_roll=.17*d*f.u() if why else 0)
    def toss(c,r):
        a=f.u(.28,1)
        x,y=r['hands']['r']
        T.sausage(c,x+217*a,y-221*sin(pi*a)-174*a,320,rot=8*a)
    f.on('BO',(1180,1130),props=False,emo='confused' if why else 'happy',
         face_yaw=.65-1.3*f.u(.15,.79) if why else .41,
         ra=.42 if why else .4+2*f.u(.08,.31),after=None if why else toss)
cut('n3',S(end,V(1354,1005,600),edge,pan=(160,0,1),tilt=-365),
    S(end,V(1440,851,1330),drop,shake=.62,air=True,pan=(146,61,.96)),
    S(BR,V(1195,755,1180),fans,live=dict(crowd=True,mood='cheer',mood_red='worried'),tilt=-70),
    S(BR,V(1165,755,970),lambda f:fans(f,True),live=sun,pan=calm),
    cues=['until','the white',"and nobody"])

def boast(f,huge=False):
    child(f,1090,emo='happy',face_roll=-.19*f.u(),huge=huge and f.p>.28,
          mouth=.28+.68*f.u(.1,.32))
    if not huge:f.on('BO',(1450,1100),d=-1,props=False,emo='surprised',look=(-.8,.2))
def crumb(f):
    """The biscuit that fell in March, and the calendar on its nail on the throne."""
    f.live(biscuit=False)
    def go(c):
        halo(c,1430,1030,70,16,'5a3320',.45)
        T.biscuit(c,1430,1020,560,plain=True)
        with T.at(c,1552,868,1,.02):
            box(c,-52,0,104,106,'fff5dc',4,4);box(c,-52,0,104,32,'b3262e',4,4);label(c,'MARCH',0,24,22,'fff5dc')
            for i in range(31):label(c,str(i+1),-39+i%7*13,47+i//7*12,10,'51394a')
        stroke(c,[(1530,868),(1552,850),(1574,868)],'51394a',3);oval(c,1552,850,5,5,'d9d4cc',2)
    f.put(1031,go)
def boxboy(f):
    crumb(f)
    def crate(c):
        box(c,949,916,312,192,'99542d',6,6)
        for i in range(3):box(c,953,921+60*i,304,56,'cd8345',4,4)
        stroke(c,[(960,1095),(1246,930)],'643827',25)
        stroke(c,[(960,1095),(1246,930)],'e3a45f',17)
    f.put(1099,crate)
    child(f,1104,917,k=f.k(1100),z=1101,no_shadow=True,ra=1+1.02*f.u(.3,.6),la=-.54)
    f.on(W,'king',d=-1,look=(-.58,-.45))
def delighted(f):
    f.on(W,'king',d=-1,face_yaw=-.62+.45*f.u(0,.42)-.39*f.u(.48,.72),look=(-.4,-.55),
         emo='happy' if f.p>.52 else 'confused',ra=.24+.56*f.u(.56,.79))
cut('n4',L(1270,600,1100,boast,'white'),
    L(1110,600,700,lambda f:boast(f,True),'white',push=1.06),cues=["and you've"])
cut('b1',S(town,V(1350,665,1470),boxboy,air=True,pan=(-77,-34,.99)))
cut('t1',S(town,V(1640,501,1100),delighted,pan=calm))

# Keep the two sentences whole when the speaker looks around.
MOVES['c03_b1_a1'].bubble_groups=[4,6,5]
MOVES['c03_t1_a1'].bubble_groups=[3,2]
BUBBLE_AT['c03_b1']=(1120,342,48)
BUBBLE_AT['c03_t1']=(720,324,64)
def confetti(f):
    f.put(2400,lambda c:FX.confetti(c,220,45,f.T,size=1170,width=1910,k=.8))
def favourite(f):
    child(f,1180,emo='happy',face_yaw=.06,ra=1.17,la=-.79)
    for i in range(4):
        x=[724,940,1410,1680][i]
        f.on(white[i+9],(x,925+82*(i%2)),'clap',1 if i<2 else -1,helmet=False,emo='happy')
    confetti(f)
# The same lens, different witnesses on each Saturday.
def saturday(j):
    def game(f):
        for i in range(2):
            f.on((white if not i else P.RED)[[8,10,15][j]+i],(815+1030*i,916),
                 'clap' if not i else 'idle',1-2*i,emo='happy' if not i else 'worried')
        stride(f,Y,1085,1100,1,f.u(.06,.73),145,emo='happy',helmet=0,lace='clover')
        stride(f,R,1385,1100,-1,f.u(.32,.96),180,emo='sad',look=(-.65,.65))
    return S(BR,V(1320,816,1280),game,pan=(48,0,.97),live=dict(crowd=True,rows=5-j))
def orchard(f):
    """Two round trees, real apples, and a very proud man of yours who paints them white."""
    def tree(c,x,y,r,seed):
        poly(c,[(x-46,1110),(x-26,y+.4*r),(x+26,y+.4*r),(x+50,1110)],'835134',6)
        stroke(c,[(x,y+.6*r),(x-.4*r,y+.2*r)],'835134',26);stroke(c,[(x,y+.55*r),(x+.42*r,y+.1*r)],'835134',24)
        blobs=[(.62*cos(i*.9+seed),.5*sin(i*.9+seed),.5) for i in range(7)]+[(0,0,.66),(.1,-.42,.5)]
        for a,b,q in blobs:oval(c,x+a*r,y+b*r,q*r,q*r*.9,'5d7f35',7)
        for a,b,q in blobs:oval(c,x+a*r,y+b*r,q*r-3,q*r*.9-3,'7c9c41',0)
        for a,b,q in blobs:oval(c,x+(a-.06)*r,y+(b-.1)*r,q*r*.7,q*r*.56,'93b04c',0)
        for i in range(26):
            a=i*2.4;q=.92*(i/26)**.5*r;X,Y=x+q*cos(a),y+.8*q*sin(a);stroke(c,[(X,Y),(X+17,Y-9)],'5d7f35' if i%2 else 'b5cb63',7,.7)
    def apple(c,x,y,i):
        u=1 if i<4 else ramp(f.p,.1+.22*(i-4),.34+.22*(i-4))
        with T.at(c,x,y,1,.07*sin(3*f.t+i)):
            stroke(c,[(0,-20),(5,-44)],'573124',6);oval(c,19,-40,16,8,'41643a',3);oval(c,0,0,31,29,'c52d26',4)
            c.save();c.arc(0,0,28,0,2*pi);c.clip();rect(c,-34,-40,70,80*u,'fff7e4')
            for j in (-16,2,17):box(c,j,-44+80*u,7,13*u+1,'fff7e4',3,0)
            c.restore();oval(c,-11,-11,6,4,'ffffff',0,.6)
    def scene(c):
        tree(c,690,520,300,1);tree(c,1560,500,350,3)
        for i,(x,y) in enumerate([(560,470),(700,360),(800,540),(620,640),(1385,560),(1420,420),(1610,370),(1700,560),(1560,640)]):apple(c,x,y,i)
        for x in (1218,1352):stroke(c,[(x,1112),(x+38,560)],'6a4636',24);stroke(c,[(x,1112),(x+38,560)],'d9a05a',15)
        for i in range(7):y=1040-i*72;stroke(c,[(1222+i*5,y),(1354+i*5,y)],'6a4636',20);stroke(c,[(1222+i*5,y),(1354+i*5,y)],'d9a05a',12)
        for i in range(5):oval(c,520+i*67,1105+13*(i%2),25,23,'c52d26' if i%2 else 'fff7e4',4)
    f.put(1000,scene)
    def brush(c,r):
        x,y=r['hands']['r'][:2];stroke(c,[(x-8,y+22),(x+38,y-54)],'6a4636',15);stroke(c,[(x+38,y-54),(x+54,y-82)],'fff7e4',26)
        _grasp(c,white[17],r,'r')
    f.on(white[17],(1306,904),'idle',1,k=f.k(1100)*.95,z=1001,no_shadow=True,helmet=0,emo='happy',mouth=.25,face_yaw=.3,look=(.7,-.2),
         reach={'r':(.24,-.71+.05*sin(7*f.t)),'l':(-.16,-.44)},arms_front=True,after=brush)
    f.put(1115,lambda c:T.paint_pot(c,1130,1085,420))
    child(f,960,1118,helmet=False,emo='happy',look=(.7,-.7),face_yaw=.45,la=-.3,ra=2.2)
def bakery(f):
    def shop(c):
        box(c,530,250,1340,830,'834534',27,9)
        box(c,581,301,1238,741,'482839',16,6)
        box(c,622,262,1156,161,'ffdfa2',20,6)
        label(c,'BAKERY',1200,379,114,'79392c')
        for side in [784,1616]:
            for y in [626,852]:
                box(c,side-183,y,366,26,'c57b43',7)
                for j in (-1,1):
                    oval(c,side+85*j,y-55,83,52,'e59337',5)
                    for k in (-1,0,1):
                        x=side+85*j+k*37
                        stroke(c,[(x-12,y-74),(x+8,y-98)],'ffe19a',11)
    f.put(65,shop)
    f.on('BO',(1200,1040),k=1.47,emo='happy',helmet=False,props=False,
         reach={'l':(-.096,-.49),'r':(.096,-.49)},after=serve('BO'))
    f.put(1200,lambda c:(box(c,520,880,1360,230,'bc7349',15,6),box(c,500,858,1400,40,'e0a262',12,6),[box(c,590+i*260,930,190,140,'a9623d',10,4) for i in range(5)]))
def school(f,c):
    with T.at(c,960,572,.883):
        c.translate(-960,-540)
        T.ins_closed(c,f.u(.24,.93),f.t)
def serve(who):
    def tray(c,r):
        x,y=r['hands']['l'];u,v=r['hands']['r']
        T.cake(c,(x+u)/2,(y+v)/2-.041*r['h'],.71*r['h'])
        for hand in 'lr':_grasp(c,who,r,hand)
    return tray
cut('n5',S(street,V(1190,750,1530),favourite,push=1.07),
    *[saturday(i) for i in range(3)],
    S(street,V(1150,700,1440),orchard,pan=(90,-10,1.03)),
    S(street,V(1200,658,1550),bakery),ins(lambda f,c:school(f,c)),
    cues=['every saturday','in front','and every','you win','you win','you win'])

def parade(f):
    x=923+504*f.u()
    g=CARRY(street,x=x,y=1130+10*sin(8*pi*f.u()),people=[white[2],white[12]],HERO=dict(helmet=False,reach={"l":(-.265,-.72),"r":(.265,-.72)}))
    g.paint(f)
    confetti(f)
def gifts(f):
    child(f,885,helmet=False,emo='happy')
    for i,w in enumerate(white[11:13]):
        stride(f,w,1450+305*i,1110-131*i,-1,f.u(i*.2,.68+i*.22),-166,
               face_yaw=-.38,emo='happy',helmet=False,props=False,arms_front=True,
               reach={'l':(-.126,-.47),'r':(.078,-.47)},after=serve(w))
    confetti(f)
def unveil(f):
    f.live(unveil=f.u(.14,.68))
    for i,x in enumerate((307,1030,1310)):
        f.on(white[8+i],(x,986-i*30),'clap',1 if not i else -1,helmet=False,emo='happy')
    confetti(f)
def trips(f):
    """Three in a row: the foot catches the base of the statue, the rest goes over it, each on top of the last."""
    for i in range(3):
        w=white[[19,22,24][i]];k=1.22;h=K.height(w,k)
        q=(f.p-.2*i)/.5
        a=ramp(q,.30,.78)**1.4
        go=min(0,q-.34)*900
        x=572+go+(70-62*i)*a;y=1008+5*i
        land=.5*abs(sin(pi*ramp(q,.78,1)))*(1-ramp(q,.78,1))
        def fall(c,w=w,x=x,y=y,h=h,q=q,a=a,i=i,land=land):
            if a>.1:oval(c,x+.5*h*a,1030,.5*h*a,20,'492739',0,.16)
            with T.at(c,x,y-(.07*h+58*i)*a-26*land,1,1.56*a):
                f.s.rigs[w]=dict(P.person(c,w,0,0,min(q,.34)*900/(.68*h)*.92+1,1,1.22,'walk' if q<.34 else 'idle',helmet=False,no_shadow=True,
                    emo='surprised',mouth=.6*a,motion_yaw=.87,face_yaw=.71 if a<.4 else .1,
                    **(dict(ankles={'r':(.07,-.05),'l':(-.10,-.05-.06*a)},
                            reach={'l':(-.22,-.50-.24*a),'r':(.20,-.50-.24*a)}) if q>=.34 else {})))
                f.s.rigs.pop(w)
        f.put(985+4*i,fall)
        f.put(1030,lambda c,t=(q-.78)*f.s.length*.5,x=x,h=h:SHOCK(c,x+.6*h,1024,70,t,'e8c79a'))
    for i,x in enumerate((1330,1480)):
        f.on(white[14+i],(x,1030+46*i),'idle',-1,helmet=False,emo='surprised',mouth=.4*f.u(.2,.4),look=(-.7,.5))
    confetti(f)
carry=S(street,V(923,621,1380),parade,air=True,pan=calm,parallax='branch')
carry.follow=lambda u,dur:(923+504*smooth(u/dur),621)
cut('n6',carry,S(street,V(1204,803,1500),gifts,pan=(-107,40,1.01)),
    S(party,V(748,725,1430),unveil,push=1.08),
    S(party,V(900,825,1400),trips,pan=(80,10,1.0),air=True,shake=.45),
    cues=['people','they even','so everybody'])

def delivery(f):
    a=f.u(.01,.95)
    dx=-495*(1-a)
    dy=-103*(1-f.u(.79,1))
    def frame(c):
        with T.at(c,dx,dy):C.bed(c)
    f.put(1030,frame)
    for i,w in enumerate(white[11:13]):
        d=1-2*i
        x=658+1026*i+dx
        f.on(w,(x,1120),'walk',d,k=1.31,t=495*a/(K.height(w,1.31)*M.walk(1,d,w)["travel"]),helmet=False,emo='happy',
             reach={M.lead(d)[0]:(.206*d,(-244+dy)/K.height(w,1.31))},z=1040)
def hump(c,x0,x1,y,h,col='753e61',t=0):
    """the body under the quilt: one soft ridge above its top edge"""
    w=x1-x0;b=.06*h*sin(1.5*t)
    c.new_path();c.move_to(x0+6,y+34);c.curve_to(x0+.02*w,y-.9*h,x0+.2*w,y-h,x0+.33*w,y-.35*h)
    c.curve_to(x0+.45*w,y-.05*h,x0+.55*w,y-1.15*h-b,x0+.74*w,y-1.1*h-b);c.curve_to(x0+.92*w,y-h,x1-8,y-.5*h,x1-6,y+34);c.close_path()
    K.I.fill_line(c,K.C(col),5,K.C('40313c'));rect(c,x0+9,y+22,w-18,18,col)
def asleep(f):f.put(791,lambda c:hump(c,842,1272,579,54,'8d5a79',f.t))
def leap(f):
    a=f.u(.08,.93)
    tuck=sin(pi*a)
    child(f,520+555*a,1100-447*a-190*4*a*(1-a),helmet=False,emo='happy',
          k=1.5,face_yaw=.08,no_shadow=True,ra=.46+.94*tuck,la=-.39-.40*tuck,z=1080,
          ankles={'l':(-.06-.12*tuck,-.0385-.095*tuck),'r':(.055+.065*tuck,-.0385-.04*tuck)},
          lean=.13*tuck)
    d=ramp(f.p,.86,.95)
    if d>0:f.put(1079,lambda c:oval(c,1075,660,105*d,15*d,'4f2745',0,.8))
cut('n7',S(room,V(955,681,1960),delivery,live=dict(bed=False),pan=(237,0,.94)),
    S(room,V(898,661,1730),leap,tilt=-78,air=True),
    S(room,V(1210,708,1070),asleep,live=dict(sleep=Y),pan=(57,0,.99)),
    cues=['little stars',"it's the best"])
def alone(f):
    def outside(c):
        c.save()
        c.rectangle(968,371,303,233)
        c.clip()
        # Small silhouettes behind the two lit lanterns and the sash.
        for j,x in enumerate((994,1041,1086,1170,1218,1251)):
            y=547+15*sin(j*9)+6*sin(f.T*4+j)
            col='473448' if j%2 else '73444a'
            oval(c,x,y,19,21,col,0)
            box(c,x-17,y+17,35,71,col,9,0)
            d=1 if j%2 else -1
            stroke(c,[(x,y+29),(x+26*d,y+19),(x+33*d,y-9+10*sin(4*f.T+j))],col,9)
        FX.confetti(c,963,381,f.T,size=238,width=320,k=1.4)
        for x in (1022,1218):rect(c,x-5,370,10,245,'72463a')
        c.restore()
    f.put(2,outside)
    blink=.27+.73*sin(pi*f.u(.58,.66))
    big=f.s.shot.action.endswith('a2');k=f.k(1040)*1.16;x,y=M.seated_at('sofa','MUM',1160,838,-1,k)
    f.on('MUM',(x,y),'sofa',-1,k=k,z=1040,emo='sad',look=(.62 if big else -.24,.86),face_yaw=.2 if big else -.1,
         face_roll=.10 if big else -.12,mouth=0,blink=blink,lean=.012*sin(1.7*f.t))
from ek_kit import soften
def alone_big(f):
    """Her face, and the plate that nobody uses."""
    alone(f)
    f.put(1000,lambda c:soften(c,11))
cut('n8',S('ek_home:night+party',V(1160,612,1180),alone,live=dict(plates=3),pan=(0,24,.99)),
    S('ek_home:night+party',V(1262,628,720),alone_big,live=dict(plates=3),pan=(16,8,1.0),push=1.06),
    cues=["she's at home"])

def sees(f):
    child(f,1090,emo='focused',look=(.87,-.61+.73*f.u(.29,.81)))
    f.on(R,(1350,1100),d=-1,emo='sad',look=(-.72,.6))
def flaps(a):
    def flap(c,r):
        x,y=r['hip'];h=r['h']
        with T.at(c,x,y,h/1000):
            for d in (-1,1):
                with T.at(c,0,0,1,0,d):
                    v=126*a
                    poly(c,[(0,-355),(137,-311),(166,-108),(159+v*.52,178),(v-6,201),(v-6,-83)],'ab202e',4)
                    stroke(c,[(v,192),(v,-83),(0,-351)],'e34c3b',6)
    return flap
def opens(f):
    flap=flaps(f.u(.05,.51))
    child(f,1090,look=(.9,.11),emo='surprised')
    f.on(R,(1350,1100),d=-1,coat=False,top='a32430',after=flap,face_yaw=-.5)
def closeup(f):
    """You at the height of his belt. Your eyes go round with the string."""
    f.on(R,(1350,1100),d=-1,coat=False,top='a32430',after=flaps(1),face_yaw=-.5)
    a=2*pi*(f.p*2.2)
    child(f,1196,emo='surprised',mouth=.25,lean=.10+.02*sin(a),look=(.72+.22*cos(a),.05+.55*sin(a)),face_yaw=.55,face_roll=.05*sin(a),z=1102)
cut('n9',S(BR,V(1210,738,972),sees,live=sun,tilt=27,push=1.04),
    S(BR,V(1340,893,371),opens,live=sun,pan=(12,-9,.99)),
    S(BR,V(1268,838,560),closeup,live=sun,pan=(26,-8,1.0),push=1.12),laced(ins(lambda f,c:T.ins_string572(c,f.u(.12,.66),f.t),push=1.07),3,'out'),
    cues=['under','it goes','and every'])

# Reaction reverse, Saturday match cuts, then later events in the same square.
NEW_TIME={'c03_n4_01','c03_n5_03','c03_n5_04','c03_n6_02','c03_n6_04'}
WAIVE={
    # BACKSTEP plants alternate feet by phase in world space, without M.walk travel.
    'SLIDE_NO_STEPS':{'c03_n2_04'},
    # Parade to presentation is an ellipsis. The child has been set down by now.
    'CUT_JUMP':{'c03_n6_02'},
    # Bronze effigy is static by design. Mum holds while the camera creeps closer.
    'FROZEN':{'c03_n6_03','c03_n8_02'},
    # C.bed rotates the rig onto the pillow. Local arms are under the blanket.
    'FEET_OFF_FLOOR':{'c03_n7_03'},
    # Falls: arms like a mill (king), arms thrown over the head (the three at the statue), rig turned as a whole.
    'ELBOW':{'c03_n7_03','c03_n3_02','c03_n6_04'},
    'ARM_DIR':{'c03_n7_03','c03_n3_02'},
    # The tilt climbs from his heels to his face; at the belt only your face belongs in the picture.
    'HEAD_EDGE':{'c03_n3_01','c03_n9_03'},
}
