"""Sunday night in gold. Monday with an egg. The pencil sits in the hood from c01_n8 on."""
from dy_kit import *
from filmkit import core
from la_core import line as inkline

SCARF=dict(scarf='ff7926')
ROOM='dy_room9+morning'
BACK='dy_room9_back+morning'
SIDE='dy_room9_close+morning'
HILL='dy_hill:night'
HALL='dy_hall:night'
DARK_ROOM='dy_empty:night'
STREET='dy_street+motion'
LUNCH='dy_canteen'
GROUPS=dict(c1=(3,4,5,5),b1=(4,),p2=(5,),p1=(5,),r1=(5,),b2=(2,))
def cut(n,*beats,cues=()):
    if n in GROUPS:
        for g in beats:g.bubble_groups=GROUPS[n]
    line(globals(),'c02_'+n,*beats,cues=[w.lower() for w in cues])
def blank(f):pass
def spoken(f,who='CROW'):
    """One line over several angles: the kit bubble, words by the line clock."""
    def grab(c):
        m=c.get_matrix()
        def draw(c):
            c.set_matrix(m);TALKBOX(c,f.s.shot,f.T,f.s.rigs[who],f.s.rigs)
        TOP.append(draw)
    f.put(3100,grab)
def talking(f):return .34*core.speaking(f.s.shot,f.T)

# ---- small drawings
def homework(c,x,y,w,rot=0.,lines=True):
    with T.at(c,x,y,w/1700,rot):
        box(c,-850,-605,1700,1210,'fff4d6',16,14)
        for i in range(7):rect(c,-837,-392+132*i,1673,7,'c8cabb')
        rect(c,-700,-600,7,1200,'efaba0')
        if lines and w<140:
            inkline(c,[(-620,-420),(250,-420)],'3d3348',26);inkline(c,[(-620,-170),(700,-170)],'3d3348',26);T._txt(c,'A.',-450,190,330,380)
        elif lines:
            T._txt(c,'Name: ____________',-180,-420,105,980)
            T._txt(c,'1. What is the capital of Australia?',46,-160,104,1230)
            T._txt(c,'A.',-450,150,260,330)
def corner(c,r):
    """the sheet looks out of the pocket of the hoodie"""
    h=r['h'];x,y=r['x'],r['floor']-.455*h
    with T.at(c,x+.035*h*r.get('d',1),y,h/1000,.22*r.get('d',1)):
        poly(c,[(-34,-42),(36,-42),(36,20),(-34,20)],'fff4d6',3)
        for j in (-26,-10):inkline(c,[(-24,j),(26,j)],'b9b7ab',3)
def pencil_in(hand,angle=-.5,m=1.):
    def go(c,r):
        x,y=r['hands'][hand][:2]
        k=r['h']/K.CAST[r['who']]['body']['height']
        T.pencil(c,x,y-.03*k,9,k*1.7*m,angle,letters=False)
        import la_hands;la_hands.grasp(c,r['who'],r,hand)
    return go
def both(*fns):
    def go(c,r):
        for fn in fns:fn(c,r)
    return go

# ---- n1: why, the hill, the dare, the wall
def guilty(f):
    # Same view across the wipe as the drop into the hood.
    c=f.s.c
    m=c.get_matrix()
    c.set_matrix(cairo.Matrix(-m.xx,m.yx,-m.xy,m.yy,1920-m.x0,m.y0))
    sh=f.s.shot
    c.set_source_surface(core.background(sh.stage,sh.size,sh.camera[2]))
    c.paint()
    A.class_sit(f,'focused',rows=[3],skip=['BEN','REMY'],pencil_ear=False)
    f.sit('REMY','remy','sit',-1,over=dict(emo='focused',look=(-.5,.7)),wear=SCARF)
    u=f.u(.30,.55)
    f.sit('BEN','ben','sit',-1,over=dict(emo='sad' if u<.5 else 'smile',look=(-.75+1.25*u,.1+.1*u),face_yaw=-.55+.75*u,
        shrug=.06*sin(pi*f.u(.5,.98)),arms_front=True,
        reach={'l':(-.30,-.43),'r':(-.13,-.42)}))
    tip(f,-1)
def hillside(f):
    pass
def dare(f):
    q=f.t
    push=.5+.5*sin(5.2*q)
    f.on('KID18',(520,1150),'push',1,emo='happy',mouth=.35,reach={'r':(.37+.03*push,-.61),'l':(.34+.03*push,-.53)},arms_front=True,look=(1,0))
    f.on('KID12',(808+12*push,1150),'idle',1,z=1149,emo='scared',lean=-.07-.05*push,face_yaw=.42*sin(7*q),look=(.4,0),mouth=.25,
         reach={'l':(-.20,-.50),'r':(.22,-.52)},arms_front=True)
    f.on('BEN',(1130,1105),'idle',1,emo='surprise',face_yaw=.5*sin(6.2*q+1),look=(.5*sin(6.2*q+1),0),shrug=.03,
         reach={'l':(-.235,-.52),'r':(.235,-.52)},arms_front=True)
    f.on('REMY',(1500,1150),'point',-1,emo='smile',mouth=.4+.2*sin(9*q),look=(-1,0))
    f.on('LENA',(1800,1130),'idle',-1,emo='sad',face_yaw=-.35+.4*sin(5.5*q),look=(-.6,-.1),
         reach={'l':(-.12,-.56),'r':(.13,-.53)},arms_front=True)
CAP=546
def snag(f):
    """He sits on the wall. The tree holds his hood, and then it lets him know who is stronger."""
    k=f.k(1032);H=K.height('BEN',k)
    tug=f.u(.08,.5);snap=f.u(.60,.90)
    x=392;base=CAP+M.SOFA_SEAT('BEN')*H+6
    hook=(226,262)
    def go(c):
        c.save()
        if snap>.3:c.rectangle(-200,-900,900,CAP+900);c.clip()
        if snap:
            c.translate(x,CAP);c.rotate(-1.05*snap);c.translate(-x-70*snap,-CAP+ -90*sin(pi*snap)+470*snap**2)
        pull=.018*sin(21*f.t)*(1-snap)
        r=P.person(c,'BEN',x,base,f.t,1,k,'sofa',emo='scared' if snap else 'angry',mouth=.5*snap+.12,no_shadow=True,
            look=(-.9,-.55) if not snap else (.2,-.7),face_yaw=-.42,lean=.10*tug+pull,arms_front=True,
            reach={'l':(-.205+pull,-.70),'r':(.235,-.50-.28*snap)},
            knees={'l':(-.085,-.24),'r':(.095,-.24)},ankles={'l':(-.085+.02*sin(8*f.t),-.045),'r':(.10+.02*sin(8*f.t+2),-.045)})
        m=c.get_matrix();c.restore()
        r['head']=(*c.device_to_user(*m.transform_point(*r['head'][:2])),r['head'][2])
        f.s.rigs['BEN']=r
        # the hood, pulled out long
        a=m.transform_point(x-.10*H,base-.735*H) if False else m.transform_point(*(r['hands']['l'][:2]))
        ax,ay=c.device_to_user(*a)
        if snap<.25:
            poly(c,[(ax+52,ay+6),(ax+14,ay-38),(hook[0]+5,hook[1]-7),(hook[0]-9,hook[1]+14)],'1f5fb6',5)
            poly(c,[(ax+30,ay-4),(ax+14,ay-24),(hook[0]+8,hook[1]-2),(hook[0]+1,hook[1]+8)],'3f8bee',0)
    f.put(1031 if snap>.3 else 1034,go)
    def branch(c):
        b=-16*snap*cos(14*f.p)
        for pts,w in (([(-60,206),(90,230),(hook[0],hook[1]+b)],26),([(hook[0]-60,hook[1]-16+b),(hook[0]+12,hook[1]-50+b)],15)):
            inkline(c,pts,'120f1e',w+9);inkline(c,pts,'3a2c3f',w)
        for i in range(7):oval(c,-20+28*i,206+10*sin(i*3)-10,34,20,('1c2c4a','263b5c')[i%2],3)
    f.put(1030,branch)
cut('n1',
    S(SIDE,V(890,760,800),guilty,transition='in',push=1.10),
    S(HILL,V(1490,265,1180),hillside,tilt=345,pan=(-260,0,.66),parallax='branch'),
    S('dy_hill:day',V(1180,700,1660),dare,pan=(50,0,1.04),live=dict(angle=.0)),
    S(HILL,V(440,388,1080),snag,shake=.72,parallax=None),
    cues=['well','all year','and on sunday'])

# ---- n2: gold, glass, and the one thing that nobody would miss
def clocks(f):
    f.live(torch=(430+560*f.u(),285+40*sin(3*f.t)))
    f.walk('BEN',225,2000,1530,'sneak',speed=.42,z=1400,emo='surprise',mouth=.25,look=(.6,-.8),face_yaw=.45)
def tiptoe(f):
    H=K.height('BEN',f.k(1140))
    x=430+(M.pose('sneak',f.t*1.05,1,'BEN')['travel']-M.pose('sneak',0,1,'BEN')['travel'])*H
    f.live(reflection=x+265,torch=False)
    f.walk('BEN',430,1400,1140,'sneak',speed=1.05,emo='surprise',look=(.1,.25),after=corner)
def honest(f):
    """A gold clock in his hands for one second. Then the hands are empty and up."""
    put=f.u(.34,.58);x=1265
    def after(c,r):
        corner(c,r)
        if put<1:
            a,b=r['hands']['l'],r['hands']['r']
            px=(a[0]+b[0])/2*(1-put)+1010*put;py=(a[1]+b[1])/2*(1-put)+793*put
            goldclock(c,px,py,62)
            import la_hands
            for h in 'lr':la_hands.grasp(c,'BEN',r,h)
    up=f.u(.60,.78)
    near=(-.10-.13*put*(1-up)-.13*up,-.55-.03*up)
    f.on('BEN',(x,1130),'idle',-1,arms_front=True,emo='scared' if up>.2 else 'smile',mouth=.3*up,motion_yaw=-.35*(1-up),
         look=(-.5*(1-up),.5*(1-up)-.1),face_yaw=-.35*(1-up),reach={'l':near,'r':(.10-.25*put*(1-up)+.13*up,-.55-.03*up)},after=after)
    def small(c):
        box(c,905,815,210,26,'8a4d32',5);box(c,990,838,40,330,'6b3a30',5);oval(c,1010,1172,90,17,'57303a',5)
        if put>=1:goldclock(c,1010,793,62)
    f.put(1100,small)
def goldclock(c,x,y,s):
    with T.at(c,x,y,s/100):
        poly(c,[(-88,35),(-70,-40),(0,-112),(70,-40),(88,35)],'d89a35',8)
        oval(c,0,-18,54,54,'fff0c4',6)
        inkline(c,[(0,-18),(0,-52)],'3a2636',8);inkline(c,[(0,-18),(24,-6)],'3a2636',8)
        oval(c,0,-118,13,13,'ffd678',5)
def takes(f):
    """Lid up, the round hand down, the pencil out."""
    lid=f.u(.05,.30);down=f.u(.22,.50);up=f.u(.56,.92)
    f.live(inside='his' if up<=0 else None,open=lid)
    def go(c):
        x=1262-48*down+40*up;y=520+74*down-78*up
        inkline(c,[(1560,300-40*up),(x,y)],'14335f',43);inkline(c,[(1560,300-40*up),(x,y)],'2879dc',37)
        if up>0:T.pencil(c,x-13,y+3,9,430,-.35*up,letters=False)
        oval(c,x,y,20,20,'f6cda4',2.6);oval(c,x-6,y-7,5,4,'fff0dd',0)
    f.put(1300,go)
def shrug(f):
    u=f.u(.50,.85)
    f.on('BEN',(985,1120),'idle',1,emo='smile' if u>.2 else 'surprise',look=(.5*(1-u),.3-.2*u),face_yaw=.3*(1-u),
         shrug=.045*sin(pi*f.u(.55,1)),arms_front=True,reach={'r':(.215+.02*u,-.60-.02*u),'l':(-.18-.08*u,-.42-.10*u)},
         after=both(corner,pencil_in('r',-.9,1.3)))
def lamp_look(f):
    f.on('BEN',(1000,1120),'idle',1,emo='surprise',look=(.45,-1),face_yaw=.25,face_roll=-.12,mouth=.16,arms_front=True,
         reach={'r':(.19,-.50),'l':(-.16,-.43)},after=both(corner,pencil_in('r',-.9)))
def alone(f):
    u=f.u(.35,.8)
    f.on('BEN',(1000,1120),'idle',1,emo='sad',look=(.7-1.4*u,-.1),face_yaw=.35-.7*u,arms_front=True,
         reach={'r':(.19,-.50),'l':(-.16,-.43)},after=both(corner,pencil_in('r',-.9)))
cut('n2',
    S(HALL,V(520,420,900),clocks,pan=(260,0,1.0)),
    S(HALL,V(800,655,1300),tiptoe,pan=(210,0,1.03),parallax=None),
    S(HALL,V(1160,590,1000),honest,still=True,live=dict(torch=False)),
    S(DARK_ROOM,V(1205,565,232),takes,pan=(4,-10,1.0)),
    S(DARK_ROOM,V(1100,610,1180),shrug,push=1.10,live=dict(inside=None,open=1)),
    S(DARK_ROOM,V(1090,600,1000),lamp_look,tilt=-215,live=dict(inside=None,open=1)),
    cues=['and a piano','but','so','it was','with its'])
cut('n3',S(DARK_ROOM,V(1180,640,1560),alone,pan=(20,20,.66),live=dict(inside=None,open=1)))

# ---- n4: he comes in
def frozen(f):
    f.on('BEN',(1135,1190),'idle',1,z=1200,emo='scared',mouth=.26,look=(.95,-.5),face_yaw=.55,lean=-.05*f.u(),arms_front=True,
         reach={'r':(.17,-.56),'l':(-.15,-.45)},after=both(corner,pencil_in('r',-.9)))
def hidden(f):
    f.on('BEN','hide','think',-1,emo='scared',look=(-.9+1.5*f.u(.1,.95),-.25),mouth=.12)
    f.walk('CROW',1190,3000,1150,speed=1.0,z=1160,view='side',emo='neutral',look=(1,0),t0=0)
def flee(f):
    sp=.72;X0=330;k=f.k(1135);H=K.height('BEN',k)
    f.walk('BEN',X0,4000,1135,'run_scared',speed=sp,emo='scared',mouth=.4,look=(.9,-.1),
           after=pencil_in('r',-.4))
    v=M.pose('run_scared',f.t*sp,1,'BEN')['travel']-M.pose('run_scared',0,1,'BEN')['travel']
    w=f.p*f.s.length-.34
    def sheet_(c):
        if w<=0:homework(c,X0+v*H-.05*H,1135-.45*H,62,.2);return
        x0=X0+(M.pose('run_scared',.34*sp,1,'BEN')['travel']-M.pose('run_scared',0,1,'BEN')['travel'])*H-.05*H
        homework(c,x0+560*w-150*w*w,1135-.45*H-240*sin(min(1,w/.9)*pi*.6)+20*w,62+66*min(1,w/.4),.3-2.1*w+.35*sin(7*w))
    f.put(1134 if w<=0 else 1140,sheet_)
def shoes(f):
    f.on('CROW',(1215,1120),'idle',-1,front=True,look=(-.1,.95),emo='neutral')
    u=f.u(0,.36)
    def fall(c):
        x=940+140*u+70*sin(3*pi*u)*(1-u);y=800+365*u
        with T.at(c,0,0,1):
            c.translate(x,y);c.scale(1,1-.55*u);homework(c,0,0,190,.5*cos(3*pi*u)*(1-u)-.10)
    f.put(1160,fall)
SHOES=S(HILL,V(1110,1100,780),shoes,pan=(40,0,.84),live=dict(angle=.75))
SHOES.follow=lambda u,d:(1110+70*ramp(u/d,.36,.86),1100-690*ramp(u/d,.36,.86))
cut('n4',
    S(HALL,V(1400,490,1380),frozen,pan=(40,-20,1.06),live=dict(torch=False,shadow=lambda f:f.u(0,.9))),
    S(HALL,V(1690,640,1600),hidden,pan=(-60,0,1.05),live=dict(torch=False,curtain=.06)),
    S(HILL,V(700,690,1380),flee,track=chase(330,690,speed=.72,move='run_scared',lead=240,k=(1135-430)/1.5/K.PPM),live=dict(angle=.75),shake=.06),
    SHOES,
    cues=['you hid','and then','and you dropped'])

# ---- c1: question one
def backs(f):A.class_sit(f,'focused',rows=[1,2],pencil_ear=False)
def paperhold(f,y=-.63,spread=.115,**kw):
    def after(c,r):
        a,b=r['hands']['l'],r['hands']['r']
        w=abs(b[0]-a[0])+.03*r['h']
        homework(c,(a[0]+b[0])/2,(a[1]+b[1])/2+.02*r['h'],w,0)
        import la_hands
        for h in 'lr':la_hands.grasp(c,'CROW',r,h)
    pose=dict(front=True,arms_front=True,reach={'l':(-spread,y),'r':(spread,y)},after=after,mouth=talking(f))
    pose.update(kw)
    f.on('CROW',(620,753),'idle',1,**pose)
def found(f):
    backs(f)
    u=f.u(.05,.30)
    paperhold(f,y=-.50-.17*u,look=(0,.9-.8*f.u(.3,.45)))
    spoken(f)
def deadpan(f):
    paperhold(f,y=-.655,look=(-.75+1.5*f.u(.45,.85),.05))
    spoken(f)
def question(f,c):
    T.ins_homework(c,f.p,f.t)
    for x,d in ((96,1),(1840,-1)):T._arm(c,x,735,112,T.BLACK,'eac1a4',-d,1.1)
    k=f.u(.08,.55)
    inkline(c,[(330,596),(330+1180*k,588-16*k)],'c43d37',11,.8)
cut('c1',
    S(BACK,V(800,490,700),found,push=1.12,dlg=False),
    S('living_room',(1200,675,1),lambda f:f.put(3000,lambda c:sheet(f,c,question)),'close',(0,0,1.04),flat=True,dlg=False),
    S(BACK,V(680,398,330),deadpan,dlg=False,still=True,live=dict(desks=False)),
    cues=["what's",'and somebody'])

# ---- n5: no name on it
def roar(f):
    def mood(i):
        j=sin(f.t*(9+i%4)+i)
        if i==12:return dict(emo='sad',look=(-.3,-.1),mouth=.1)
        return dict(emo=('laugh','happy','laughcry')[i%3],mouth=.62+.2*j,blink=.9,face_roll=.11*j,lean=.10*sin(f.t*5+i*1.7),shrug=.02*j,
                    **(dict(arms_front=True,reach={'r':(.10,-.53+.03*j),'l':(-.20,-.44)}) if i%4==1 else {}))
    A.class_sit(f,mood,pencil_ear=False)
def loudest(f):
    def mood(i):
        j=sin(f.t*10+i);return dict(emo='laugh',mouth=.6+.2*j,blink=.9,face_roll=.1*j)
    A.class_sit(f,mood,rows=[3],skip=['BEN'],pencil_ear=False)
    hit=abs(sin(f.t*7.5))
    f.sit('BEN','ben','sit',-1,over=dict(emo='laugh',mouth=.85+.1*sin(20*f.t),blink=.96,face_roll=.12*sin(6*f.t),lean=-.06-.05*hit,
        arms_front=True,reach={'l':(-.285,-.425-.20*hit),'r':(-.06,-.47)}))
def noname(f,c):
    c.save();c.translate(960,540);c.scale(1.72,1.72);c.translate(-760,-318)
    T.ins_homework(c,f.p,f.t);c.restore()
    u=f.u(.18,.80)
    T._arm(c,690+700*u,660+14*sin(9*f.p),118,T.BLACK,'eac1a4',.5,1)
TEACH=[('dy_room9_back','CITY3',(1290,830),(930,835),V(1120,560,690)),('dy_corridor','CITY14',(1110,1085),(760,1090),V(940,800,790)),
       (LUNCH,'CITY29',(1560,1090),(1190,1095),V(1390,790,800)),('dy_front','HEADMASTER',(1210,1225),(760,1235),V(1000,945,900))]
def told(n):
    stage,who,a,b,v=TEACH[n]
    def go(f):
        w=sin(13*f.t)
        def note(c,r):
            x,y=r['hands']['l' if n%2 else 'r'][:2]
        f.on(who,a,'idle',-1,props=False,emo='angry',mouth=.35+.25*sin(17*f.t),look=(-.8,.25),face_yaw=-.4,arms_front=True,
             reach={'l':(-.20+.035*w,-.80),'r':(.15,-.53)},after=sheet_in('r'))
        f.on('BEN',b,'idle',1,emo=('smile','sad','sad','shame')[n],look=(.6,-.35+.25*n),face_yaw=.34,shrug=.02+.012*n,lean=-.015*n,arms_front=True,
             reach={'l':(-.18,-.42),'r':(.18,-.42)})
    return S(stage,v,go,mem=True,pan=(0,0,1.05),live=dict(teacher_desk=False,desks=False,board='') if not n else {})
def chorus(f):
    """One after the other they bend over you."""
    def mountains(c):
        for x,y in ((840,247),(998,416)):
            rect(c,x,y,112,151,'ffefc3')
            oval(c,x+34,y+39,20,20,'ffad30',0)
            poly(c,[(x+6,y+111),(x+68,y+28),(x+105,y+111)],'687f93',0)
            poly(c,[(x+45,y+59),(x+68,y+28),(x+85,y+66),(x+65,y+55)],'fff6df',0)
            rect(c,x+6,y+111,100,28,'71b7bd')
            oval(c,x+56,y+5,6,6,'b5372d',0)
    f.put(1,mountains)
    n=[f.word(w) for w in ('every','told','off')]
    f.on('BEN',(1130,1120),'idle',1,z=1200,emo='shame' if n[1]>0 else 'sad',look=(.1,.6),k=f.k(1120)*(1-.10*f.u(.1,.9)),shrug=.05*f.u(.1,.9),arms_front=True,
         reach={'l':(-.17,-.43),'r':(.17,-.43)})
    for i,(who,x,d) in enumerate((('CITY3',740,1),('CITY14',1560,-1),('CITY29',1830,-1))):
        q=ramp(n[i],-.30,.06);w=sin(13*f.t+i)
        h='r' if d>0 else 'l'
        f.on(who,(x-d*(1-q)*950,1100-12*(i==2)),'idle',d,z=1100-9*(i==2),emo='angry',mouth=.35+.25*sin(17*f.t+2*i),look=(.9*d,.3),face_yaw=.4*d,lean=.07*d*q,arms_front=True,
             reach={h:(d*(.235+.03*w),-.72),('l' if h=='r' else 'r'):(-.16*d,-.45)})
def sheet_in(hand):
    def go(c,r):
        x,y=r['hands'][hand][:2];h=r['h']
        homework(c,x+.02*h,y-.06*h,.20*h,.08)
        import la_hands;la_hands.grasp(c,r['who'],r,hand)
    return go
def saved(f):
    def mood(i):
        j=sin(f.t*9+i);return dict(emo='laugh',mouth=.5+.2*j,blink=.9,face_roll=.08*j)
    A.class_sit(f,mood,rows=[3],skip=['BEN'],pencil_ear=False)
    u=f.u(.10,.32);s=f.u(.45,.9)
    f.sit('BEN','ben','sit',-1,over=dict(emo='laugh' if u<.5 else 'scared' if s<.55 else 'nervous' if False else ('scared' if s<.6 else 'smile'),
        mouth=.7*(1-u)+.10,look=(-.6*(1-s),-.2+.3*s),face_yaw=-.5+.45*s,lean=.05*s,head_y=0,shrug=.06*s,arms_front=True,
        reach={'l':(-.30,-.43),'r':(-.13,-.42)}))
cut('n5',
    S(ROOM,V(1200,760,2050),roar,pan=(150,0,1.10),shake=.35),
    S(SIDE,V(880,765,720),loudest,push=1.10),
    ins(noname),
    told(0),
    S('dy_corridor',V(1210,620,1400),chorus,mem=True,push=1.07),
    S(SIDE,V(860,770,760),saved,pan=(-22,0,1.09)),
    cues=['you laugh',"there's",'you always','and every','and now'])

# ---- n6: his cranes, his letter
def raven(c,x,y,k,flap=0):
    with T.at(c,x,y,k,.16):
        ink='15121f'
        for d in (-1,1):
            c.save();c.scale(1,d);c.rotate(flap)
            poly(c,[(22,-23),(10,-90),(-30,-190),(-78,-240),(-70,-205),(-112,-222),(-92,-180),(-130,-180),(-96,-130),(-120,-110),(-78,-80),(-60,-20)],ink,0);c.restore()
        oval(c,0,0,105,40,ink,0);oval(c,108,0,42,34,ink,0);poly(c,[(138,-15),(192,0),(138,15)],ink,0)
        poly(c,[(-80,-22),(-190,-56),(-176,-22),(-205,0),(-176,22),(-190,56),(-80,22)],ink,0)
def doomed(f):
    """A good street. Then the shadow of a bird as big as a house."""
    f.on('CITY25',(1010,1120),'wave',1,emo='happy' if f.p<.5 else 'sad',look=(.3,-.9*f.u(.4,.7)))
    f.on('CITY8',(1400,1140),'idle',-1,emo='smile' if f.p<.5 else 'sad',look=(-.3,-.9*f.u(.4,.7)),reach={'l':(-.17,-.55),'r':(.15,-.42)},arms_front=True)
    f.on('KID5',(1640,1165),'cheer' if f.p<.45 else 'idle',-1,emo='happy' if f.p<.45 else 'scared',look=(-.2,-.8))
    def shade(c):
        c.push_group();raven(c,520+1650*f.u(.0,.95),850,1.9,.10*sin(7*f.t));c.pop_group_to_source();c.paint_with_alpha(.46)
    f.put(1100,shade)
def leaving(f):
    for who,x,y,sp in (('CITY4',1290,1150,.55),('CITY2',1010,1160,.55)):
        f.walk(who,x,4000,y,'sad_walk',speed=sp*1.5,emo='sad',look=(.5,.5),arms_front=True,reach={'r':(.27,-.47),'l':(-.15,-.42)} if who=='CITY4' else {'r':(.17,-.40),'l':(-.15,-.42)},after=(carry_case if who=='CITY2' else carry_lamp))
    f.walk('KID9',720,4000,1185,'sad_walk',speed=.85,emo='sad',look=(.4,.6),after=teddy)
def carry_case(c,r):
    x,y=r['hands']['r'][:2];T.suitcase(c,x,y,r['h']/1.66);import la_hands;la_hands.grasp(c,r['who'],r,'r')
def carry_lamp(c,r):
    x,y=r['hands']['r'][:2];h=r['h']
    box(c,x-.008*h,y-.42*h,.016*h,.62*h,'b98542',3,3);box(c,x-.07*h,y+.19*h,.14*h,.025*h,'664639',4,3)
    poly(c,[(x-.055*h,y-.56*h),(x+.055*h,y-.56*h),(x+.095*h,y-.41*h),(x-.095*h,y-.41*h)],'ffe19c',4)
    import la_hands;la_hands.grasp(c,r['who'],r,'r')
def teddy(c,r):
    x,y=r['hands']['r'][:2];h=r['h']/1000
    with T.at(c,x,y,h):
        for a,b,s in ((-26,30,20),(26,30,20),(0,50,48),(-30,-34,17),(30,-34,17),(0,-8,42)):oval(c,a,b,s,s,'b9773f',5)
        for a in (-13,13):oval(c,a,-12,5,5,'2b1d22',0)
    import la_hands;la_hands.grasp(c,r['who'],r,'r')
def emptied(f):
    u=f.p
    f.live(gone=1 if u<.45 else 3,letter=False,state='day',cranes=True)
    def puffs(c):
        for at,xs in ((-.05,(1200,)),(.45,(395,2005))):
            q=(u-at)/.55
            if 0<q<1:
                for x in xs:
                    for i in range(5):T.puff(c,x-260+130*i,880-60*(i%2),q,330,'e9d3b4',1)
    f.put(1200,puffs)
    def left(c):
        box(c,905,1236,110,22,'664639',8);rect(c,953,980,14,258,'b98542');poly(c,[(896,985),(1024,985),(1066,870),(854,870)][::-1],'ffe19c',5)
    f.put(1240,left)
cut('n6',
    S('dy_city+motion',V(900,470,1480),blank,pan=(560,0,1.03),live=dict(pan=lambda f:150-300*f.p)),
    S('dy_city+motion','bird',blank,pan=(0,0,1.12)),
    S(STREET,V(1330,890,1180),doomed,pan=(40,0,1.05),live=dict(letter=False,state='day')),
    ins(lambda f,c:T.ins_letter(c,f.p,f.t),pan=(0,0,.90)),
    S(STREET,V(1110,880,1230),leaving,pan=(190,0,1.02),live=dict(letter=False,state='day',cranes=True)),
    S(STREET,V(1200,760,2050),emptied,pan=(-40,10,1.12),shake=.48),
    cues=["they're",'wants your','letter','he never',"he's never"])

# ---- n8: the stories
def whisper(f):
    row=[('CITY1',690),('CITY28',985),('CITY13',1290),('CITY17',1590)]
    for i,(who,x) in enumerate(row):
        told_=f.u(.02+.22*i,.20+.22*i)
        next_=f.u(.02+.22*(i-1),.20+.22*(i-1)) if i else 1
        talk=told_*(1-f.u(.24+.22*i,.34+.22*i))
        f.on(who,(x,1330+8*(i%2)),'idle',1,emo='focused' if talk>.1 else ('shock' if next_>.5 and i else 'focused'),mouth=.3*talk+(.22 if next_>.5 and i else 0),
             look=(.8 if talk>.1 else -.7*(1-next_)+.2,-.1-.5*(next_ if i and talk<.1 else 0)),face_yaw=.5*talk-.25*(1-talk)*(i>0),
             lean=.10*talk,arms_front=True,reach={'r':(.15,-.40-.14*talk),'l':(-.17,-.42)})
        if i<3 and told_>.05:
            R=(58,80,104)[i]*min(1,told_*1.3)
            f.put(1300+i,lambda c,x=x,R=R,i=i:bubble_pic(c,x+135+12*i,(745,722,700)[i],R,lambda c,r,i=i:tale(c,r,i),d=1))
def tale(c,r,i):
    """the same man, every time a little more terrible"""
    s=r/100
    with T.at(c,0,26*s,s):
        ink='2a2433'
        if i==2:
            for d in (-1,1):poly(c,[(14*d,-52),(52*d,-88),(96*d,-92),(84*d,-76),(92*d,-66),(76*d,-56),(82*d,-44),(62*d,-38),(64*d,-26),(18*d,-16)],'2f2a3a',2)
        poly(c,[(-19,-52),(19,-52),(33,34),(-33,34)],ink,2)
        oval(c,0,-70,17,20,'e8c5a8',2)
        poly(c,[(-17,-74),(-14,-92),(0,-96),(14,-92),(17,-74),(0,-84)],'8f8d98',2)
        for d in (-1,1):
            oval(c,7*d,-69,4,4.5,'e0342d' if i else 'ffffff',1);inkline(c,[(13*d,-79),(3*d,-74)],ink,3)
        inkline(c,[(-7,-58),(7,-58)],ink,2.4)
def legend(f,c):
    """The story as they tell it: a man as tall as the town."""
    grad(c,0,0,1920,1080,'3a1f3f','e0693f')
    halo(c,960,520,1050,620,'ffb35c',.62)
    for i in range(9):oval(c,(i*263+30*f.p*(1+i%3))%2200-140,110+47*(i%3),230,38,'5a2b4b',0,.5)
    k=1750/K.height('CROW');y=1960-80*f.u(0,.85)
    c.save();c.rectangle(0,0,1920,1080);c.clip();c.push_group()
    r=P.person(c,'CROW',960,y,f.t,1,k,'idle',front=True,no_shadow=True,look=(0,.55),wind=.5,
               arms_front=True,reach={'l':(-.235,-.60),'r':(.235,-.60)})
    c.pop_group_to_source();c.paint()
    c.save();c.push_group();P.person(c,'CROW',960,y,f.t,1,k,'idle',front=True,no_shadow=True,look=(0,.55),wind=.5,arms_front=True,reach={'l':(-.235,-.60),'r':(.235,-.60)})
    m=c.pop_group();c.set_source_rgba(.16,.07,.17,.42);c.mask(m);c.restore();c.restore()
    f.s.rigs['CROW']=r
    # a crane in each hand, like two toys
    for h in 'lr':
        x,yy=r['hands'][h][:2];d=-1 if h=='l' else 1
        for w,col in ((15,'120d1a'),):
            inkline(c,[(x,yy+250),(x,yy-250)],col,w);inkline(c,[(x-90*d,yy-215),(x+300*d,yy-250)],col,w-3)
            inkline(c,[(x-90*d,yy-215),(x,yy-300),(x+300*d,yy-250)],col,5);inkline(c,[(x+285*d,yy-249),(x+285*d,yy-150)],col,4)
        oval(c,x,yy,62,62,'b98b78',7)
    for j,(base,col,hh) in enumerate(((985,'4a2740',150),(1060,'2a1730',190))):
        x=-60
        i=0
        while x<2000:
            w=118+37*((i*7+j*3)%4);h=hh*(.55+.16*((i*5+j)%4))
            rect(c,x,base-h,w,h+200,col);poly(c,[(x-12,base-h),(x+w/2,base-h-62),(x+w+12,base-h)],col,0)
            if (i+j)%2==0:rect(c,x+w*.3,base-h+32,20,28,'ffc25a')
            x+=w+6;i+=1
def bankhall(c,t):
    grad(c,0,0,1920,1080,'e9c99a','fbe9c6')
    for i in range(4):
        x=150+i*540
        grad(c,x-215,70,220,560,'9dc3cc','fdf3d4');box(c,x-215,70,220,560,'00000000' if False else 'd9b988',6,0,.0)
        for a in (0,70,145,215):rect(c,x-218+a,70,7,560,'9a7048')
        rect(c,x-215,330,220,8,'9a7048')
    for i in range(5):
        x=-20+i*480
        grad(c,x,0,104,790,'fff6df','cfae82',True);rect(c,x+14,0,10,790,'ffffff',.5)
        box(c,x-20,0,144,56,'e8c48a',6,5);box(c,x-20,745,144,60,'d9ae74',6,5)
    for i in range(3):
        x=390+i*560;inkline(c,[(x,0),(x,120)],'7a5533',6);oval(c,x,150,58,44,'ffe9a8',5);halo(c,x,160,210,170,'ffdf8e',.5)
    grad(c,0,790,1920,290,'c99b6b','8d5c48')
    for i in range(-8,9):inkline(c,[(960+i*150,790),(960+i*330,1080)],'7c4d3d',4,.4)
    box(c,0,620,1920,175,'8c4f3a',6,6);box(c,-10,596,1940,34,'d99a58',6,6)
    for i in range(7):box(c,40+i*280,655,220,112,'a9654a',6,4)
def cushion(c,x,y,s,what,t):
    with T.at(c,x,y,s):
        box(c,-185,-20,370,72,'a82b42',30,6);inkline(c,[(-178,20),(178,20)],'dda24b',6)
        for d in (-1,1):oval(c,182*d,40,13,18,'dda24b',4)
        if what=='pen':
            c.save();c.translate(0,-36);c.rotate(-.05)
            box(c,-118,-15,190,30,'241f2e',13,4);rect(c,-38,-15,10,30,'dda24b');poly(c,[(72,-14),(118,0),(72,14)],'dda24b',4);c.restore()
def crowback(f,c,x=420):
    """his back, big in front of us"""
    r=P.person(c,'CROW',x,1490,f.t,1,1290/K.height('CROW'),'idle',view='back',no_shadow=True,**f._cb)
    f.s.rigs['CROW']=r
def staff(f,c,who,x,y,h,d=-1,move='idle',**kw):
    c.save();r=P.person(c,who,x,y,f.t,d,h/K.height(who),move,**{**dict(no_shadow=True),**kw});c.restore()
    f.s.rigs[who]=r;return r
def penplease(f,c):
    bankhall(c,f.t)
    staff(f,c,'CITY9',1690,1000,640,emo='scared',look=(-1,-.2),reach={'l':(-.1,-.55),'r':(.13,-.52)},arms_front=True)
    u=f.u(.10,.55);x=1180-70*u
    r=staff(f,c,'CITY33',x,1060,800,emo='nervous' if False else 'scared',mouth=.18,look=(-.6,-.75),face_yaw=-.35,lean=-.06*u,arms_front=True,
            reach={'l':(-.20,-.60),'r':(-.02,-.60)})
    a,b=r['hands']['l'],r['hands']['r'];cushion(c,(a[0]+b[0])/2-8,a[1]-30,.86,'pen',f.t)
    for h in 'lr':
        import la_hands;la_hands.grasp(c,'CITY33',r,h)
    f._cb=dict(reach={'r':(.20+.06*f.u(.5,.9),-.50-.10*f.u(.5,.9)),'l':(-.14,-.42)})
    crowback(f,c)
def thebank(f,c):
    bankhall(c,f.t)
    u=f.u(0,.42);bounce=sin(pi*f.u(.36,.58))
    for i,(who,x) in enumerate((('CITY9',1800),('CITY28',1630),('CITY33',835))):
        staff(f,c,who,x,1010+18*(i%2),690,d=-1,emo='scared' if i!=2 else 'smile',look=(-.8,.5),face_yaw=-.3,lean=-.20*f.u(.25,.6),arms_front=True,
              reach={'l':(-.14,-.43),'r':(.14,-.43)})
    X=1210;Y=985+(1-u)*-900
    oval(c,X,1012,330*(.5+.5*u),26,'3a2230',0,.4)
    with T.at(c,X,Y,1.28*(1),0):
        c.scale(1+.05*bounce,1-.06*bounce)
        box(c,-215,-26,430,40,'e6c48f',6,7)
        box(c,-190,-255,380,232,'c58956',8,7)
        for i in range(5):box(c,-176+80*i,-228,34,200,'fff4d6',6,5)
        poly(c,[(-226,-252),(0,-372),(226,-252)],'fff1c0',8)
        box(c,-112,-322,224,62,'ffe9b4',8,4);T._txt(c,'BANK',0,-272,56,170)
        rect(c,-20,-262,40,262,'d2303a')
        box(c,-226,-142,452,38,'d2303a',4,5)
        for d in (-1,1):
            oval(c,62*d,-418,62,38,'c12436',7);poly(c,[(14*d,-402),(118*d,-352),(128*d,-380),(30*d,-420)],'a81d2e',5)
        oval(c,0,-412,28,28,'e0454d',6)
    if f.p>.38:
        q=(f.p-.38)/.5
        if q<1:
            for d in (-1,1):T.puff(c,X+300*d,1000,q,210,'f3dcb4',1)
    f._cb=dict(reach={'r':(.15,-.42),'l':(-.14,-.42)},head_x=0)
    crowback(f,c)
cut('n8',
    S(STREET,V(1120,925,1210),whisper,pan=(50,0,1.0),live=dict(letter=False,state='day')),
    ins(legend,pan=(0,-10,1.0),push=1.05),
    ins(penplease,push=1.07),
    ins(thebank,shake=.40),
    cues=['they only','he once','and they gave'])

# ---- n9: the plan and the egg
def lunchbell(f):
    for i in range(5):
        f.walk('KID'+str((4,13,20,7,12)[i]),330-330*i,4000,1330+14*(i%3),'run',speed=1.25+.1*(i%2),emo='happy',mouth=.4,z=1330+i)
    sly=f.u(.45,.75)
    f.sit('BEN','ben','sit',-1,over=dict(emo='smile',look=(-.9+1.7*sly,-.1),face_yaw=-.5+.7*sly,mouth=0,arms_front=True,reach={'l':(-.30,-.43),'r':(-.13,-.42)}))
    tip(f,-1)
def planning(f):
    A.class_sit(f,'focused',rows=[3],skip=['BEN','REMY','r3c3','r3c4','r3c5','r3c6'],pencil_ear=False)
    f.sit('BEN','ben','sit',-1,over=dict(emo='smile',look=(-.9,-.2),face_yaw=-.5,lean=-.05*f.u(),arms_front=True,
          reach={'l':(-.25,-.43),'r':(.20,-.55)}))
def plan(f,c):
    """Squared paper, his own pen. Two steps, three ticks."""
    rect(c,-60,-60,2060,1220,'fdf8e6')
    for i in range(42):rect(c,i*48-20,-60,2,1220,'bcd8e4');rect(c,-60,i*48-40,2060,2,'bcd8e4')
    ink='2b4fa8'
    def w(pts,a,b,k=9):
        q=f.u(a,b)
        if q<=0:return
        n=max(2,int(q*len(pts)+1.01));inkline(c,pts[:n],ink,k)
    def ring(x,y,r,a,b,k=9,s=1.):w([(x+r*cos(j*pi/9),y+s*r*sin(j*pi/9)) for j in range(19)],a,b,k)
    label(c,'1',160,300,130,ink);label(c,'2',1040,300,130,ink)
    step=18*abs(sin(7*f.t))*(f.u(.3,.34)-f.u(.50,.54))
    # he goes and eats
    c.save();c.translate(70*f.u(.28,.5),-step)
    ring(430,300,62,.0,.10,s=1.25);w([(430,378),(430,640),(360,850)],.06,.16);w([(430,640),(505,850)],.10,.16)
    w([(430,400),(330,640),(530,640),(430,400)],.08,.18);w([(430,470),(560,430)],.12,.2)
    w([(560,500),(560,330)],.15,.22,7)
    for x in (540,580):w([(x,330),(x,385),(560,400)],.16,.22,6)
    w([(405,290),(412,300)],.1,.14,10);w([(445,290),(452,300)],.1,.14,10);w([(408,335),(452,335)],.1,.14,7);c.restore()
    ring(760,800,95,.18,.28,s=.32);w([(700,790),(730,740),(790,740),(820,790)],.2,.28,7)
    # and you put it back
    ring(1230,520,78,.42,.52);w([(1230,600),(1230,760),(1180,870)],.46,.56);w([(1230,760),(1285,870)],.5,.56)
    w([(1230,650),(1390,690)],.52,.6);w([(1195,545),(1230,572),(1265,545)],.52,.58,7)
    for x in (1206,1254):w([(x,505),(x,516)],.5,.55,11)
    w([(1440,870),(1440,740),(1740,740),(1740,870),(1440,870)],.55,.68);w([(1400,870),(1780,870)],.6,.68,13)
    q=f.u(.62,.80)
    if q>0:T.pencil(c,1405+185*q,690+115*q-90*sin(pi*q),9,2100,-.25*(1-q),letters=False)
    w([(1560,380),(1620,450),(1770,250)],.82,.94,26)
def eggtap(f):
    """out of the pocket, one tap on the edge of the desk"""
    out=f.u(.05,.36);tap=sin(pi*f.u(.52,.68))
    def after(c,r):
        x,y=r['hands']['l'][:2];h=r['h']
        if out>.25:T.egg(c,x-.012*h,y-.03*h,h/2.06*1.9,cracked=f.p>.60)
        import la_hands;la_hands.grasp(c,'CROW',r,'l')
    f.on('CROW',(1420,765),'idle',-1,z=800,front=True,look=(-.4,.75),arms_front=True,
         reach={'l':(-.10-.16*out,-.44-.17*out+.262*tap),'r':(.135,-.42)},after=after)
def eats(f):
    lift=f.u(.17,.43)
    lower=f.u(.52,.79)
    def after(c,r):
        x,y=r['hands']['l'][:2];h=r['h']
        # Lip contact first. Only the retreating egg shows the cut surface.
        with T.at(c,x+.008*h,y-.036*h,h/1000):
            c.save()
            if lower>0:
                c.rectangle(-40,-9,80,60);c.clip()
            T.egg(c,0,0,900,cracked=True)
            c.restore()
            if lower>0:
                oval(c,0,-9,20,9,'fff9df',1)
                oval(c,0,-9,13,6,'ffb82d',0)
        import la_hands;la_hands.grasp(c,'CROW',r,'l')
    chew=.18*abs(sin(5*pi*lower))*lower
    f.on('CROW',(1420,765),'idle',-1,z=800,front=True,look=(-.55,.5),blink=0,
         mouth=.68*f.u(.23,.4)*(1-f.u(.46,.53))+chew,arms_front=True,
         reach={'l':(-.26+.252*lift-.14*lower,-.61-.16*lift+.19*lower),'r':(.135,-.42)},after=after)
    f.on('BEN',(1945,770),'idle',-1,z=801,lean=.05-.13*f.u(.12,.4),emo='sad',look=(-.95,0),face_yaw=-.5,mouth=.1,arms_front=True,reach={'l':(-.14,-.53),'r':(.12,-.50)})
def noblink(f):
    f.on('CROW',(1420,765),'idle',-1,front=True,look=(-.05,.1),blink=0,mouth=.10*abs(sin(8*f.t)),arms_front=True,
         reach={'r':(.135,-.56),'l':(-.135,-.42)})
cut('n9',
    S(SIDE,V(860,760,980),lunchbell,pan=(0,-10,1.16),live=dict(rows=[3])),
    ins(plan,pan=(0,0,.90)),
    S(BACK,V(1320,492,650),eggtap,pan=(0,8,1.0),push=1.02,live=dict(rows=[2],board='',clock=(12,31))),
    S(BACK,V(1570,510,1000),eats,pan=(-2,-8,1.04),live=dict(rows=[2,3],board='',door=.9,clock=(12,31))),
    S(BACK,V(1420,400,215),noblink,push=1.10,live=dict(board='',desks=False,clock=(12,31))),
    cues=["he'll",'but he','and he eats',"he doesn't"])

# ---- n10: soup
def stirring(f,**kw):
    a=f.t*3.2
    f.on('PLUM',(1125,950),'idle',-1,z=960,props=False,emo='smile',look=(-.7,.35),face_yaw=-.4,arms_front=True,
         reach={'l':(-.37+.05*cos(a),-.60+.018*sin(a)),'r':(.18,-.42)},after=held('ladle','l',1.25),**kw)
def kitchen(f):
    stirring(f)
def string(f):
    f.on('PLUM',(1125,950),'idle',-1,z=960,emo='smile',look=(-.5,.3),face_yaw=-.3)
def week(f,c):
    T.ins_menu_week(c,f.p,f.t)
    a=.07*sin(3.1*f.t)
    c.save();c.translate(1838,-20);c.rotate(a)
    inkline(c,[(0,0),(0,500)],'fff6e6',11)
    for i in range(17):inkline(c,[(-5,i*30),(5,i*30+13)],'d8433a',8)
    T.pencil(c,0,610,9,2500,pi/2,half='hers',letters=False);c.restore()
cut('n10',
    S(LUNCH,V(1270,501,1570),kitchen,pan=(35,0,.96),live=dict(letters=False,fill=1,near=.16,focus=.65)),
    S(LUNCH,V(1490,565,1260),string,pan=(10,8,1.0),live=dict(near=.45,fill=1,focus=.75,turn=0,swing=lambda f:.16*sin(2.3*f.t),letters=False)),
    ins(week,pan=(0,0,.91)),cues=["there's half",'it\'s soup'])

def counter(f,plum={},ben=None):
    f.on('PLUM',(1080,950),**{**dict(move='idle',d=1,z=960,emo='smile',look=(.8,.0),face_yaw=.35),**plum})
    if ben is not None:f.on('BEN',(1545,1085),**{**dict(move='idle',d=-1,arms_front=True,look=(-.8,.15),face_yaw=-.35,after=tray),**ben})
def tray(c,r):
    a,b=r['hands']['l'],r['hands']['r'];h=r['h']
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    box(c,x-.16*h,y-.02*h,.32*h,.03*h,'c8743c',6,4);T.soup(c,x,y-.045*h,h/1.74*.95)
    import la_hands
    for q in 'lr':la_hands.grasp(c,'BEN',r,q)
TRAY={'l':(-.135,-.515),'r':(.135,-.515)}
cut('p1',S(LUNCH,V(1400,490,1260),lambda f:counter(f,dict(mouth=f.face('PLUM','PLUM').get('mouth',0),look=(.8,-.1),lean=.05*f.u()),dict(reach=TRAY,emo='neutral')),push=1.06,live=dict(letters=False)))
BUBBLE_AT['c02_b1']=(350,113,58)
cut('b1',S(LUNCH,V(1645,470,862),lambda f:counter(f,{},dict(reach=TRAY,emo='sad',shrug=.03*f.u(.3,.6))),live=dict(letters=False)))
def rollaside(f):
    u=f.u(.35,.75)
    def roll(c):
        T.roll(c,1260,650,330)
    def after(c,r):
        x,y=r['hands']['r'][:2]
        T.roll(c,x,y-.03*r['h'],r['h']/1.58*1.25)
        import la_hands;la_hands.grasp(c,'PLUM',r,'r')
    f.on('PLUM',(1080,950),'idle',1,z=960,props=False,emo='sad' if u<.6 else 'smile',mouth=f.face('PLUM','PLUM').get('mouth',0),
         face_yaw=.34*sin(7.5*f.t)*(1-u)+.2*u,look=(.3+.3*u,.2+.5*u),arms_front=True,
         reach={'r':(.20+.08*u,-.60+.10*u),'l':(-.17,-.42)},after=after)
    f.on('BEN',(1545,1085),'idle',-1,arms_front=True,look=(-.8,.2),face_yaw=-.4,emo='neutral',reach=TRAY,after=tray)
cut('p2',S(LUNCH,V(1400,480,1260),rollaside,push=1.07,live=dict(letters=False)))

# ---- n11: he borrows things
def bowls(f):
    f.on('PLUM',(1205,950),'idle',-1,z=960,emo='smile',look=(-.5,.3),face_yaw=-.3)
    def go(c):
        for x in (920,1450):T.soup(c,x,905,420,t=f.t+x)
    f.put(1280,go)
HOODED=dict(x=.0)
def tip(f,d=1):
    """the end of the pencil looks out of the hood"""
    def go(c):
        r=f.s.rigs['BEN'];hx,hy,R=r['head']
        c.save();c.rectangle(hx-3*R,hy-3*R,6*R,3.86*R);c.arc(hx,hy,1.05*R,0,2*pi)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip()
        T.pencil(c,hx-d*1.12*R,hy+.62*R,9,R*6.4,pi/2-d*.20,letters=False);c.restore()
    f.put(1155.5 if d<0 else 1180.5,go)
def eater(f,**kw):
    f.sit('BEN','ben','sofa',1,over={**dict(arms_front=True,emo='smile',look=(.8,.1),face_yaw=.3,reach={'l':(-.17,-.36),'r':(.17,-.36)}),**kw})
def serving_edge(c):
    # Looking past the near end of the serving rail and its resting ladle.
    oval(c,-80,1020,394,113,"904633",7)
    oval(c,-80,1000,385,94,"e69544",5)
    T.ladle(c,81,537,2150,rot=-.31)
    oval(c,-80,1100,399,101,"bc7344",8)

def arrives(f):
    u=f.u(.05,.42)
    eater(f,look=(.9,-.1));bowls(f)
    f.sit('REMY','remy','sofa',-1,wear=SCARF,over=dict(emo='smile',mouth=.32*f.u(.3,.5),look=(-.8,.1),face_yaw=-.3,lean=.16*(1-u),shrug=.05*sin(pi*f.u(.3,.5)),
          face_roll=.05*sin(5*f.t)*u,arms_front=True,reach={'l':(-.17-.10*sin(pi*f.u(.45,.9)),-.36-.10*sin(pi*f.u(.45,.9))),'r':(.17,-.36)}))
def borrows(f):
    """ruler up at 'ruler', the scarf at 'scarf'"""
    a=f.word('ruler');b=f.word('scarf')
    ru=ramp(a,-.45,-.05);sc=ramp(b,-.35,.05)
    eater(f,emo='neutral' if b<0 else 'surprise',look=(.9,.1-.2*sc),mouth=.15*sc);bowls(f)
    def after(c,r):
        x,y=r['hands']['l'][:2];h=r['h']
        with T.at(c,x,y,h/1000,-.5+.3*ru):
            box(c,-22,-330,44,390,'ffd75e',4,5)
            for j in range(13):inkline(c,[(-20,-315+28*j),(-20+(20 if j%2==0 else 11),-315+28*j)],'5d4327',4)
        import la_hands;la_hands.grasp(c,'REMY',r,'l')
    f.sit('REMY','remy','sofa',-1,wear=SCARF,after=after if ru>.02 else None,over=dict(emo='smile',mouth=.25,look=(-.8+.3*ru,-.1*ru+.5*sc),face_yaw=-.3,arms_front=True,
          reach={'l':(-.225,-.36-.29*ru),'r':(.19-.04*sc,-.36-.20*sc)}))
def feet(f,c):
    """Under the table: two boys, two pairs, one swap."""
    grad(c,0,0,1920,1080,'c9ab80','e3cfa8')
    for i in range(-6,7):inkline(c,[(960+150*i,0),(960+330*i,1080)],'a98a64',4,.5)
    for y in (150,420,760):inkline(c,[(0,y),(1920,y)],'a98a64',4,.5)
    # The seat rails run behind the shins. The heavy apron and posts
    # in front belong to the shared lunch table.
    for cx in (520,1400):
        oval(c,cx,779,382,65,'694837',0,.25)
        for side in (-1,1):
            x=cx+side*270
            box(c,x-22,177,44,628,'694239',8,6)
            box(c,x-14,194,10,583,'ad7046',4,0)
            box(c,x-25,766,50,39,'393343',6,4)
        box(c,cx-282,534,564,44,'995a38',5,6)
        box(c,cx-340,140,680,103,'8e4d35',11,8)
        box(c,cx-348,128,696,56,'dc955a',11,7)
    wob=.5+.5*sin(5*pi*f.p)
    for who,x0,cols in (('BEN',520,('f4f4ee','d8433a')),('REMY',1400,('d8433a','f4f4ee'))):
        for j,col in enumerate(cols):
            x=x0+(-170 if j==0 else 170);lift=(26*wob*f.u(.3,.45) if (who=='REMY' and j==1) else 0)
            oval(c,x+26,905,205,34,'5b4336',0,.35)
            inkline(c,[(x,-60),(x,690-lift)],'211d2b',168);inkline(c,[(x,-60),(x,690-lift)],'44404f',148);inkline(c,[(x-38,-60),(x-38,690-lift)],'5a5566',20,.6)
            d=-1 if who=='REMY' else 1
            with T.at(c,x,870-lift,1.,-.06*lift/26*d,d):
                poly(c,[(-88,-150),(70,-150),(92,-84),(196,-52),(224,6),(210,30),(-92,30),(-104,-20)],col,9)
                box(c,-104,14,326,34,'fffdf4' if col!='f4f4ee' else 'c9c9c4',14,7)
                for q in range(3):inkline(c,[(52+26*q,-118+20*q),(92+26*q,-136+24*q)],'fffdf4' if col!='f4f4ee' else '8f8f98',10)
                oval(c,-20,-60,30,30,'fffdf4' if col!='f4f4ee' else 'd6d6d2',5)
    for x in (98,1822):
        oval(c,x,980,110,27,'533839',0,.4)
        box(c,x-54,34,108,945,'6f4237',12,8)
        box(c,x-48,66,24,878,'ac6342',4,0)
        box(c,x-57,925,114,54,'433541',9,6)
    box(c,-40,-44,2000,166,'874d37',6,8)
    box(c,-40,-40,2000,110,'c98450',6,7)
    for x in (98,1822):
        oval(c,x,95,12,12,'dda476',3)
def steam_front(c):
    """his soup, big in front of the lens"""
    for x,y,m in ((395,1120,2700),(1705,1165,2300)):T.soup(c,x,y,m,t=STEAM[0])
STEAM=[0.]
def borrows_near(f):
    STEAM[0]=f.t;borrows(f)
def notices(f):
    # Match the final reverse, but rack attention from his smile to the hood.
    u=f.u(.13,.66)
    hood_angle(f,dict(emo='smile' if u<.5 else 'focused',mouth=.19*(1-u),
                     look=(-.94,.05+.89*u),face_yaw=-.46,face_roll=-.11*u,lean=-.06*u))
WIDE=V(1290,720,1540)
cut('n11',
    S(LUNCH,WIDE,arrives,parallax=serving_edge,pan=(0,0,1.06),live=dict(letters=False)),
    S(LUNCH,V(1328,665,1450),borrows_near,pan=(33,-40,.98),parallax=steam_front,live=dict(letters=False)),
    ins(feet),
    S(LUNCH,V(1465,644,1110),notices,pan=(-12,25,.98),live=dict(letters=False)),
    cues=['and he borrows','and one',"he's looking"])
def asks(f):
    f.sit('REMY','remy','sofa',-1,wear=SCARF,over=dict(emo='smile',look=(-.95,.05),face_yaw=-.35,lean=-.03*f.u(),arms_front=True,
          reach={'l':(-.22,-.50-.04*f.u(.3,.6)),'r':(.16,-.45)}))
    eater(f);bowls(f);tip(f)
def toofast(f):
    eater(f,emo='scared',look=(.9,.0),face_yaw=.35,shrug=.05*f.u(0,.2),reach={'l':(-.235,-.56),'r':(.235,-.56)},mouth=f.face('BEN','BEN').get('mouth',0));bowls(f);tip(f)
    f.sit('REMY','remy','sofa',-1,wear=SCARF,over=dict(emo='smile',look=(-.95,.05),face_yaw=-.35,arms_front=True,reach={'l':(-.17,-.36),'r':(.17,-.36)}))
def toolong(f):
    hood_angle(f,dict(emo='smile' if f.p<.43 else 'sad',look=(-.95,.06),face_yaw=-.35,
                      shrug=.006*sin(2*pi*f.p),mouth=0))

def hood_angle(f,expression):
    f.on('PLUM',(1100,950),'idle',-1,z=960,emo='smile',look=(-.4,.75),face_yaw=-.5)
    f.put(1280,lambda c:T.soup(c,1450,905,420,t=f.t))
    f.sit('REMY','remy','sofa',-1,wear=SCARF,over=dict(**expression,arms_front=True,
          reach={'l':(-.17,-.36),'r':(.17,-.36)}))
    def you(c):
        k=930/K.height('BEN')
        r=P.person(c,'BEN',1092,1340,f.t,1,k,'idle',view='back',no_shadow=True,shrug=.004*sin(2*f.t))
        x,y,R=r['head']
        c.save();c.rectangle(x-2*R,y-2*R,4*R,3.18*R);c.clip()
        T.pencil(c,x+.62*R,y+.95*R,9,R*8.8,pi/2-.45,letters=False);c.restore()
        f.s.rigs['BEN']=r
    f.put(1400,you)
cut('r1',S(LUNCH,V(1638,581,772),asks,bubble_at=(1205,270,66),pan=(15,0,1.015),live=dict(letters=False)))
cut('b2',S(LUNCH,V(1352,648,1390),toofast,live=dict(letters=False,near=.72,focus=.5,turn=0,swing=lambda f:.05*sin(2.1*f.t))))
cut('n12',S(LUNCH,V(1460,635,1090),toolong,still=True,transition='out',live=dict(letters=False)))

# Neighbours in a close-up are cut on purpose (Remy beside you). Walkers leave the picture, the fall goes behind the wall, the tilt arrives at the face.
beside={'c02_n1_a1','c02_n5_a2','c02_n5_a6','c02_n11_a4','c02_r1_a1','c02_n12_a1','c02_b2_a1'}
moving={'c02_n1_a4','c02_n2_a1','c02_n4_a2','c02_n4_a3','c02_n4_a4','c02_n9_a1','c02_n10_a1','c02_n6_a5','c02_n5_a5'}
WAIVE={
    'HEAD_EDGE':beside|moving,'EDGE_CUT':beside|moving,
    'DOUBLE_DRAW':{'c02_n2_a2'},'EXTRA_TWICE':{'c02_n2_a2'},'WALK_IN_PLACE':{'c02_n2_a2'},   # his reflection in the glass piano
    'SEAT_TORSO':{'c02_n1_a4'},'SEAT_MISSING':{'c02_n1_a4'},                                  # sits on the wall, then the tree pulls him over
    'FACE_COVER':{'c02_n4_a2','c02_n9_a1'},                                                   # people pass between us and the boy
    'CUT_JUMP':{'c02_n4_a2','c02_n8_a3'},                                                     # he ran to the curtain between the shots; drawing, then bank
    'CUT_GONE':{'c02_n11_a1','c02_n8_a3','c02_n8_a4','c02_n8_a2'},                            # from the counter to the table; separate drawn pictures
    'CUT_SIDE':{'c02_n11_a1'},                                                                # from the counter to the table, Plum stays behind it
    'SLIDE_NO_STEPS':{'c02_n5_a5'},                                                           # memory: the teachers swing in from the edge, feet out of frame
}
