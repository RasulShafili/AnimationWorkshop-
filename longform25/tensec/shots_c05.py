"""Saturday. The reverse angle and props recur on the second Saturday."""
from ts_kit import *
G=globals()
SHOW='ts_stage:night+show'
DARKROOM='ts_stage:night+dark'
FULL='ts_stage:night+full'
FAIR='ts_fair:night'
reserve=('front','r0c4','r0c5','r0c2','r3c4','r4c2','r3c3','r2c5')
def nine(mid=False):
    def draw(f,c):
        wood(c,'48263e','af5356')
        for x in (300,1620):
            for y in range(80,1100,230):
                halo(c,x,y,175,175,'ffcd62',.7)
                oval(c,x,y,34,34,'fff2ae')
        A.clock(c,960,540,421,720-1+f.u(.2,.85) if mid else 540)
        for j in range(4):
            a=j*pi/6
            oval(c,960-382*cos(a),540-382*sin(a),12,12,'fffabb',0)
    return ins(draw)
def ticket(clean=False):
    def draw(f,c):
        wood(c)
        box(c,147,66,1626,948,'652d48',160)
        box(c,189,93,1542,858,'bf4653',130)
        T.ticket(c,960,540-16*sin(pi*f.p),3.8,not clean)
        if not clean:label(c,'TOMORROW',1389,684,25,'943945')
    return ins(draw)
def held(c,r,k=.42,crossed=True,who='BEN'):
    # the ticket stands at chest height in the round right hand
    import la_hands
    x,y=r['hands']['r'][:2]
    T.ticket(c,x+.04*r['h'],y-.082*r['h'],k,crossed)
    la_hands.grasp(c,who,r,'r')
def props(c,lower=0):
    for x in (1410,1500):stroke(c,[(x,782),(x,964)],'512e39',17)
    box(c,1380,766,150,25,'ec9952')
    T.jar(c,1455,721,.46)
    stroke(c,[(1003,958),(1003,718+lower),(1070,698+lower)],'43334e',10)
    oval(c,1082,694+lower,25,19,'42354c')
    oval(c,1003,957,57,9,'42354c')
def rosie(f):
    joke=f.id.endswith(('r1','n5')) and f.id!='c05_n5'
    stop=f.id=='c05_n5'
    a=f.u(.32,.78)
    p=dict(arms_front=True,bow=True,look=(.62-.76*a,.42),face_yaw=.32-.54*a if not joke else .26,emo='smile')
    if joke:
        u=f.u(.42,.8)
        p.update(motion_yaw=.04,elbows={'l':(-.19,-.39),'r':(.19,-.39)},lean=.16*sin(pi*a),reach={'l':(-.06-.22*u,-.57+.05*u),'r':(.07+.22*u,-.52-.04*u)},emo='happy' if u>.4 else 'smile')
    if stop:p.update(emo='sad' if f.word('stops')>=0 else 'smile',look=(-.25,.26+.65*a),lean=.1*a,mouth=0)
    f.put(960,lambda c:props(c,95*f.u(.72,.98) if stop else 0))
    f.on('ROSIE','center',d=1 if joke else -1,**p)
def reverse(gold=False,**kw):
    return S('ts_stage:dusk+gold' if gold else SHOW,V(1280,700,705),rosie,**kw)
def door(gold=False):
    def view(f):
        rosie(f)
        def outside(c):
            box(c,1580,285,340,571,'5b3547',12)
            grad(c,1600,305,300,529,'282347','de7865')
            for j in range(11):
                x=1605+j*28;y=561+37*sin(j*.34)
                stroke(c,[(x,y),(x+12,y+4)],'392b48',3)
                oval(c,x,y,8,10,'fff39f')
            for x in (1642,1828):stroke(c,[(x,812),(x,617)],'493340',9)
            stroke(c,[(1621,618),(1850,618)],'ffc570',9)
            for x in (1710,1760):stroke(c,[(x,618),(x+25*sin(f.p*pi*2),761)],'352535',5)
            box(c,1698+25*sin(f.p*pi*2),756,74,12,'bf4158')
        f.put(25,outside)
    return S('ts_stage:dusk+gold' if gold else SHOW,V(1550,814,1340),view,pan=(-170,0,1.02),parallax='seats')
def guests(f,clap=False,fly=False):
    # A second pair of moving sleeves brackets his absolutely still hands.
    b=.032+.101*sin(5.5*f.p*pi+.44)**2
    left=dict(arms_front=True,emo="happy" if clap else "smile",look=(.4,-.28),mouth=.12,lean=.04*sin(pi*f.p))
    if clap:left["reach"]={"l":(-b,-.416),"r":(b,-.416)}
    if f.id=="c05_n3":
        left["elbows"]={"l":(-.18,-.305),"r":(.18,-.305)}
    f.sit(P.TOWN[12],"r0c2",over=left)
    if f.id.startswith('c08'):
        for i,s in enumerate(reserve[4:]+('r1c2',)):
            f.sit(P.TOWN[(13,14,15,18,3)[i]],s,over=dict(emo='happy' if clap else 'smile',mouth=0))
    for j,who in enumerate(('IDA','BELL')):
        a=.034+.094*sin(1.87*pi*f.t+j)**2
        p=dict(lean=.045*sin(pi*f.p+j) if f.id=='c08_n5' else 0,cap=not fly,arms_front=True,emo='happy' if clap else 'smile',mouth=.23,look=(-.3,-.15))
        if clap:p['reach']={'l':(-a,-.43),'r':(a,-.43)}
        if j==1 and f.id=='c08_n8':
            lift=sin(pi*f.u(.1,.88))
            p.update(emo='shock',look=(.44,-.92),reach={'r':(.22+.055*lift,-.49-.31*lift),'l':(-.15,-.43)},elbows={'r':(.278,-.41-.19*lift)})
        if j==0 and f.s.shot.action=='c05_n2_a2':
            p.update(reach={'l':(-a,-.91),'r':(a,-.91)},elbows={'l':(-.265,-.742),'r':(.265,-.742)})
        def hat(c,r):
            if f.id=='c05_n2' and f.s.shot.action.endswith('a3'):
                x,y=r['head'][:2]
                for i in range(4):
                    u=(f.p*4+i*.29)%1
                    oval(c,x+(-1)**i*(67+61*u),y-65+130*u*u-62*u,5,9,'a8e8ff',1,1-u)
        f.sit(who,'r0c'+str(4+j),d=-1,over=p,after=hat if j else None)
def house(f):
    guests(f,f.p>.45 or not f.s.shot.action.endswith('a1'))
    def pouch(c,r):
        x,y=r['hands']['l'];h=r['h']
        box(c,x-.045*h,y-.046*h,.18*h,.092*h,'246dc7',9,2)
    f.sit('BEN','front',over=dict(emo='smile',mouth=0,arms_front=True,reach={'l':(-.045,-.3),'r':(.045,-.3)}),after=pouch)
def seat(final=False,clap=False,empty=False,quiet=False,**kw):
    def paint(f):
        if not empty:guests(f,(not final and not quiet) or clap,final and clap)
        a=.029+.115*sin(pi*f.p*4)**2
        p=dict(emo='smile',look=(0,-.22),mouth=f.face('BEN','BEN').get('mouth',0),motion_yaw=.1,arms_front=True,
               reach={'l':(-a,-.423),'r':(a,-.423)} if clap else {'l':(-.04,-.3),'r':(.04,-.3)})
        if f.id=='c05_n4':p.update(emo='happy',mouth=.13+.07*sin(44*f.p),lean=.025*sin(pi*f.p))
        if f.id=='c05_n5':p.update(lean=.075*sin(pi*f.p),emo='sad' if f.p>.71 else 'smile')
        if empty:p.update(emo='sad',look=(.2,.8),lean=.1*f.u())
        shows=empty or f.id=='c05_n1'
        if shows:p['reach']={'l':(-.06,-.3),'r':(.1,-.45)}
        if clap:p.update(emo='smile' if f.id=='c08_b1' else 'happy',face_yaw=.22*sin(2*pi*f.p) if f.id=='c08_b1' else 0)
        if f.id=='c08_b1':
            from filmkit import core
            import ifnlib as I
            p['mouth']=core.speaking(f.s.shot,f.T)
            # above his head, in front of the back rows
            if f.word('no')>=0:
                def reply(c):
                    x,y,r=f.s.rigs['BEN']['head']
                    I.bubble(c,'No.',1,x-.2*r,y-1.95*r,(x-.1*r,y-1.12*r),5*f.u(0,.13),size=34)
                f.put(1400,reply)
        if f.id=='c08_n5':
            drop=f.u(.24,.72)
            w=.117-.077*f.u(.52,.8)
            p.update(reach={side:(d*w,-.42+.12*drop) for side,d in zip('lr',(-1,1))},look=(0,.83-1.05*f.u(.5,.91)))
        def pocket(c,r):
            x,y=r['hands']['l'];X,Y=r['hands']['r'];h=r['h']
            if f.id=='c08_n5':
                edge=y+(.076-.12*drop)*h
                center=(x+X)/2
                box(c,center-.087*h,edge,.174*h,.093*h,'246dc7',9,2)
                if drop<1:
                    c.save();c.rectangle(center-.15*h,edge-.23*h,.30*h,.23*h);c.clip()
                    T.ticket(c,center,y,.34,False)
                    c.restore()
                return
            if not clap and not shows:box(c,(x+X)/2-.078*h,(y+Y)/2-.044*h,.156*h,.09*h,'246dc7',9,2)
            if shows:held(c,r,.42,empty)
        f.sit('BEN','front',over=p,after=pocket)
    return SEAT(final=final,empty=empty,paint=paint,live=dict(reserve=reserve+(('r1c2',) if final else ()),crowd=0 if empty else 37 if final else 27,applause=int(not empty and not final and not kw.get('transition') and not quiet)),**kw)
line(G,'c05_n1',S(SHOW,'wide',rosie,tilt=80,transition='in'),seat(quiet=True),POCKETS(),cues=["you're","with your"])
line(G,'c05_r1',reverse())
line(G,'c05_n2',S(FULL,'wide',house,live=dict(reserve=reserve,crowd=27,applause=lambda f:f.u(.6,.8))),
     S(FULL,V(1410,825,1240),house,live=dict(reserve=reserve,crowd=27,applause=1)),
     S(FULL,V(1617,776,494),house,live=dict(reserve=reserve,crowd=27,applause=1)),cues=['even iron','even mr'])
line(G,'c05_n3',reverse(),seat(),cues=["she's looking"])
line(G,'c05_n4',nine(),door(),seat(),cues=['somebody','you smile'])
line(G,'c05_n5',seat(),reverse(push=1.18),cues=['you can see'])
def talk(f):
    a=f.u(.18,.54)
    turn=f.id=='c05_n6' and f.word('screams')>0
    f.put(950,props)
    def chair(c):
        box(c,811,789,210,153,'873644',24)
        for x in (838,991):box(c,x,932,18,89,'432c40')
        box(c,805,924,222,23,'c6485f')
        box(c,1148,873,256,142,'843949',10)
        box(c,1138,870,276,22,'eeaa63')
    f.put(955,chair)
    def pair(c):
        ben=dict(f.face('BEN','BEN'),arms_front=True,emo='shock' if turn else 'sad',
                 lean=.18*sin(a*pi),look=(.74,-.2),face_yaw=.48,
                 reach={'l':(-.045,-.302),'r':(.045,-.302)})
        rb=M.draw(c,'sofa','BEN',seat=(916,924),over=ben,t=f.t)
        x,y=rb['hands']['l']
        box(c,x-15,y-19,69,39,'266cca',8,2)
        sis=dict(f.face('ROSIE','ROSIE'),bow=True,lean=-.08*sin(pi*f.p),no_shadow=True,
                 emo='shock' if turn else 'sad',face_yaw=.55 if turn else -.5,
                 look=(.6 if turn else -.6,.13))
        rr=M.draw(c,'sofa','ROSIE',seat=(1270,870),d=-1,over=sis,t=f.t)
        f.rigs(rb,rr)
    f.put(1015,pair)
for lid,v in [('r2',V(1110,792,1060)),('b1',V(1025,728,842)),('r3',V(1152,707,808))]:
    line(G,'c05_'+lid,S(DARKROOM,v,talk,live=dict(bulbs=.38)))
def run(f):
    f.walk('BEN',1880,760,1130,'run',k=1,emo='shock')
    for x,y,w in [(1220,1290,P.TOWN[1]),(868,1050,P.TOWN[2])]:f.walk(w,x,2290,y,'run',emo='scared')
line(G,'c05_n6',S(DARKROOM,V(1100,796,1230),talk,live=dict(bulbs=.38)),S(FAIR,V(1350,863,1480),run,track=chase(1880,863,d=-1,k=1,end=760,lead=-166),live=dict(table=False,swing=.47)),cues=['over by'])
def spider(c,x,y,k):
    c.save();c.translate(x,y);c.scale(k,k)
    for d in (-1,1):
        for j in range(4):stroke(c,[(0,0),(d*42,j*14-33),(d*59,j*18-19)],'241832',6)
    oval(c,0,0,32,28,'35243b')
    for d in (-1,1):oval(c,d*11,-4,6,8,'fff3ce')
    c.restore()
def rubber(f):
    def bug(c):
        y=730+67*sin(5*pi*f.p)*(1-f.p)
        stroke(c,[(485,452),(485,y)],'f8dfa1',3)
        spider(c,485,y,.88)
    f.put(88,bug)
def yelp(f):
    def wide(c,r):                      # the house mouth is too small for a real scream
        x,y,R=r['head'][:3];X,Y=x-.33*R,y+.56*R;q=.9+.1*sin(30*f.p)
        oval(c,X,Y,.19*R,.27*R*q,'5b1f2b',4)
        oval(c,X,Y+.13*R*q,.12*R,.09*R,'d9606e',0)
    f.on('BEN',(760,1130),k=1,d=-1,emo='scared',mouth=0,look=(-.74,0),after=wide)
    f.put(1200,lambda c:(stroke(c,[(622,440),(622,806+28*sin(4*pi*f.p))],'f7d7ad',3),spider(c,622,806+28*sin(4*pi*f.p),.72)))
line(G,'c05_n7',S(FAIR,V(488,700,619),rubber),S(FAIR,V(719,805,547),yelp,push='fast',shake=.4),cues=['you scream'])
def hold(f):
    f.on('BEN',(900,988),k=1,emo='sad',look=(.59,.67),reach={'r':(.24,-.54)},after=lambda c,r:held(c,r,.49))
line(G,'c05_n8',S(DARKROOM,'wide',lambda f:(f.put(950,props),f.walk('BEN',520,941,994)),parallax='seats'),ticket(),S(DARKROOM,V(963,695,748),hold,push=1.21),cues=["there's a ticket","she's crossed"])
line(G,'c05_n9',nine(True),seat(empty=True,transition='out'),cues=["you've still"])
