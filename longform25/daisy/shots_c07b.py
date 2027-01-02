"""The second please. Crow and the rescuer approach from screen left."""
from dy_kit import *
from dy_kit import _chair
import la_hands as palms

def beat(id,*shots,cues=()):
    groups={'c5':(2,), 'c3':(3,5),'f1':(5,5,2,3,3,3),'b4':(2,2,4),'f2':(5,3),
            'b5':(4,),'r1':(2,5),'b6':(5,),'r2':(5,4),'p1':(5,),'c7':(2,4)}
    if id in groups:
        for shot in shots:shot.bubble_groups=groups[id]
    # lock_picture reserves an entire utterance per dialogue beat. For
    # multi-angle speech keep the full word clock on each local Scene.
    if len(shots)>1 and WHO['c07_'+id]!='N':
        from dataclasses import replace
        for shot in shots:
            if shot.dlg is False:continue
            shot.dlg=False
            def play(f,paint=shot.paint):
                f.s.shot=replace(f.s.shot,dialogue=True)
                paint(f)
                def talk(c):
                    matrix=c.get_matrix()
                    def show(c):
                        c.set_matrix(matrix)
                        TALKBOX(c,f.s.shot,f.T,f.s.rigs[WHO[f.id]],f.s.rigs)
                    TOP.append(show)
                f.put(4000,talk)
            shot.paint=play
    line(globals(),'c07_'+id,*shots,cues=cues)
yard='dy_front:day+motion'
after='dy_front:day+after'
road='dy_road:day+side'
base=dict(state='demolition',hit=1,arm=1,workers=False,clock=(4,1),sign=False,swing=.58)
clear=dict(base,reveal=1,arm=1,lean=1,swing=1)
def ext(view,paint=lambda f:None,live=base,**kw):
    return S(yard,view,paint,live=live,**kw)
def close(x,y,w,fn,**kw):
    return ext(V(x,y,w),fn,**kw)
def crowd(f,turn=False,old=False):
    def cap(c,r):
        x,y,h=r['head']
        q=1 if turn else f.u(.04,.83)
        if f.id=='c07_n19':
            x,y=r['hands']['r']
            x-=h*(.78-.75*ramp(q,0,.53))
        else:y-=h*.81
        oval(c,x,y,h*.98,h*.46,'854630',2)
        box(c,x-h,y,h*2.23,h*.16,'bf7042',4,1)
    for i in range(16):
        x=40+101*(i%8)+46*(i//8)+7*sin(i*5)
        y=1062+95*(i//8)+10*cos(i*4)
        if old: x,y=698+115*(i%8)+48*(i//8),1095+103*(i//8)
        q=f.u(.04+.023*i,.48+.023*i) if turn else 0
        cap_hand=i in (1,10,12) and f.id=='c07_n19'
        a=1 if turn else f.u(.04,.83)
        right=(.127+.188*ramp(a,0,.53),-.991+.38*ramp(a,.47,1)-.064*sin(pi*a)) if cap_hand else (.19,-.47-.09*(i%3))
        f.on((P.OLD if old else P.CITY)[i],(x,y),'laugh' if old else 'idle',1,
             after=cap if i in (1,10,12) and not old and f.id not in ('c07_n26',) else None,z=(1190 if old else 1140)+i,k=f.k(y)*(.90+.04*(i%3)),t=f.t+i*.31,motion_yaw=.05,face_yaw=.1+.56*q,look=(.32+.5*q,-.75*q),
             **({} if old else dict(emo=('sad','scared','focused')[i%3],shrug=.026*sin(f.p*pi+i),arms_front=True,
             reach={'l':(-.145-.11*sin(f.p*pi),-.45-.055*(i%4)),'r':right})))
def exit_car(f):
    def seat(c):
        x=1200-305*(1-f.u(0,.42))
        q=f.u(.51,.93)
        c.save()
        c.rectangle(x+3-192*q,683-210*q,257+231*q,107+210*q+411*ramp(q,0,.56))
        c.clip()
        P.person(c,'CROW',x+116-194*q,1086+65*q,f.t,1,(202+74*q)/K.PPM,
                 'idle',view='side',lean=.15+.16*sin(pi*q),emo='scared',
                 knees={'r':(.24-.10*q,-.36+.13*q),'l':(.12-.17*q,-.36+.15*q)},
                 ankles={'r':(.26-.09*q,-.19+.15*q),'l':(.16-.23*q,-.23+.12*q)},
                 reach={'l':(.19-.32*q,-.58),'r':(.24,-.57+.09*q)})
        c.restore()
    f.put(1300,seat)
def sprint(f):
    f.walk('CROW',1090,2070,1170,'run',speed=.30,emo='scared',view='side')
beat('n15',S(road,'side',exit_car,live=dict(car_x=lambda f:1200-305*(1-f.u(0,.42)),brake=True,door=lambda f:f.u(.44,.94)),shake=.32),
     S(road,V(650,822,1380),sprint,track=chase(1090,822,.30,k=SL.ppm(road,1170)/K.PPM,who='CROW',lead=88,end=2070),live=dict(door=1)),
     close(655,956,534,lambda f:f.walk('CROW',340,1660,1280,'run',speed=.51,view='three',emo='scared'),
           track=chase(340,1002,.51,k=SL.ppm(yard,1280)/K.PPM,who='CROW',lead=75,end=1660),parallax='branch'),
     cues=['and magnus',"he's never"])

def shout(f):
    f.on('CROW',(1050,1280),'shout',look=(.9,-.56),face_yaw=.45,reach={'r':(.32,-.67-.24*f.u(.38,.73)),'l':(-.19,-.52)},arms_front=True)
def boss(f):
    f.on('FOREMAN',(1440,1250),'idle',-1,emo='smile',look=(-.8,.85*sin(pi*f.p)),face_yaw=-.35,lean=-.055*sin(f.p*pi))
beat('c3',close(1120,978,475,shout,push=1.08))
beat('f1',close(1365,1020,502,boss),close(1342,1064,557,lambda f:(boss(f),f.on('CROW',(1120,1280),view='three',emo='sad'))),
     close(1370,1015,405,boss),cues=['the order\'s','it says'])
def crate(c):
    box(c,768,1155,168,108,'a56942',6,4)
    for y in (1160,1238):box(c,766,y,172,19,'ecb977',3,3)
    stroke(c,[(784,1236),(917,1181)],'dfab6d',18)
def confess(f):
    q=f.u(.31,.68)
    tuck=sin(pi*q)
    f.put(1258,crate)
    f.on('BEN',(718+129*q,1170-15*q-106*tuck),'idle',1,k=f.k(1255),z=1169 if q<.50 else 1270,blink=1-f.u(.16,.34),
         look=(.6,-.2),emo='scared',lean=.14*tuck,
         knees={'l':(-.065+.09*tuck,-.217-.095*tuck),'r':(.061+.13*tuck,-.217-.114*tuck)},
         ankles={'l':(-.081-.042*tuck,-.037-.12*tuck),'r':(.082+.04*tuck,-.037-.18*tuck)},
         reach={'r':(.22,-.59),'l':(-.14,-.44)})
beat('n16',close(1140,989,371,lambda f:f.on('CROW',(1090,1280),mouth=.42*sin(pi*f.p),look=(1-f.p*2,0))),
     close(373,968,713,crowd,pan=(130,0,.93)),
     close(775,995,810,confess,tilt=-44,air=True),cues=['he made','only you'])
beat('b4',close(923,944,419,lambda f:f.on('BEN',(847,1155),'point',k=f.k(1255),z=1280,lean=.078*sin(f.p*pi),emo='scared',look=(.81,.15)),push=1.07))
def faint(f):
    x=1160
    y=1250
    m=f.k(y)*K.PPM
    q=f.u(.32,.64)
    f.put(1249,lambda c:_chair(c,x+262*(1-f.u(.14,.53)),y,m,.32*m))
    f.on('HEADMASTER',(x,y),'sit' if q==1 else 'idle',emo='shock',motion_yaw=.06,props=False,**(dict(root_y=.176*q) if q<1 else {}),
         reach={'l':(-.29,-.61),'r':(.24,-.65)})
beat('n17',close(1200,1086,759,faint,shake=.62))
beat('f2',close(1360,1032,553,lambda f:f.on('FOREMAN',(1440,1250),'idle',-1,look=(-.7,-.48),motion_yaw=-.08,face_yaw=-.21,reach={'r':(.32,-.78-.1*sin(f.p*3*pi)),'l':(-.18,-.53)})))
def memory(f):
    crowd(f,old=True)
    f.on('CROW7',(991,1280),hand=1,emo='sad',view='three',lean=.056*sin(f.p*pi))
def city_behind(f):
    # The HAND camera is fixed. Set the horizon low on the reverse plate,
    # with the tower between his eyes and the crane and four banks of faces.
    def low(c):
        c.save();c.identity_matrix()
        c.save();c.translate(-24+12*f.u(),-4);c.scale(1,.88)
        B.scenery(c,'front','demolition',dict(base,swing=0,driver=False))
        B.fence(c,'demolition',base)
        c.restore()
        crowd_below(c,960,923,2100,41,f.t,2.62)
        c.restore()
    f.put(2100,low)
def hand(**kw):
    return HAND('CROW',yard,live=dict(base,swing=0),back=city_behind,x=1110,y=1280,
                wind=lambda f:.45+.17*sin(12*f.p),**kw)
beat('n18',ext(V(1700,775,1070),live=dict(base,swing=lambda f:.58*(1-f.u()))),
     close(323,970,595,crowd,pan=(215,0,.91)),
     close(938,1117,557,memory,mem=True),
     hand(up=(.03,.69)),cues=['magnus',"and he's seven",'and he puts'])
def birds(f,c):
    u=f.u(.39,1)
    for i in range(17):
        x=(80+i*32 if i<9 else 1600+(i-9)*40)-115*u
        y=1150+i%5*53-1320*u
        a=26*sin(f.p*53+i)
        stroke(c,[(x-31,y-a),(x,y),(x+31,y-a)],'272638',6)
BUBBLE_AT.update(c07_b5=(500,492,72),c07_b6=(480,496,72),c07_b7=(538,485,74),c07_b8=(538,485,74),
                 c07_r1=(1270,669,72),c07_r2=(1300,687,72),c07_r3=(1275,656,76),
                 c07_p1=(586,493,74),c07_c7=(1205,496,76),c07_b4=(1360,378,72),
                 c07_f2=(566,440,72),c07_c3=(1270,325,72))
BUBBLE_AT.update(c07_c4=(1400,538,74),c07_c5=(1510,553,89),c07_c6=(601,541,68),c07_d1=(1360,536,72))
beat('c4',hand(up=1,still=True))
beat('c5',hand(up=1,emo='scared',mouth=.88,front=birds,shake=.53,light=1.24))
beat('n19',close(428,966,854,crowd,still=True),close(452,986,904,lambda f:crowd(f,True),tilt=-135),cues=['they look'])
def dot(f):
    f.on(P.CITY[30],(763,1250),'idle',motion_yaw=.05,reach={'r':(.17,-.82),'l':(-.17,-.82)})
    f.on('DOT',(803,1062),'sit',k=f.k(1250),z=1270,reach={"r":(.33,-.97),"l":(-.17,-.49)},emo='shock',look=(.8,-.7))
def reveal(f):
    if f.p<=.63:dot(f)
    else:
        # Run the kit insert on the full screen after the fence.
        put=f.put
        def screen_layer(z,draw):
            def show(c):
                c.save();c.identity_matrix();c.translate(-240,-135);draw(c);c.restore()
            put(z,show)
        f.put=screen_layer
        HAND_REVEAL.paint(f)
        f.put=put
HAND_REVEAL=HAND('REMY',window=True,up=1)
beat('d1',close(865,1006,481,reveal))
@T._plate
def spider(c,u,t):
    grad(c,-180,-180,2400,1500,'fee3ad','98b2bc')
    c.save();c.rectangle(-180,-180,850,1500);c.clip();T._brick(c);c.restore()
    box(c,638,-180,32,1500,'944737',2)
    edge=785+760*(1-ramp(u,0,.49))
    oval(c,edge+1940,505,1940,1940,'393842',18)
    T.halo(c,edge+442,125,721,612,'cec6b6',.36)
    q=ramp(u,.21,.58)
    with T.at(c,675-326*q,568-148*q):
        for d in (-1,1):
            for i in range(4):
                y=i*30-33
                stroke(c,[(0,y),(d*76,y*1.8-35),(d*(98+13*sin(i+t*18)),2*y)],T.BLACK,10)
        oval(c,0,33,56,72,T.BLACK,3)
        oval(c,0,-25,48,43,T.BLACK,3)
        for d in (-1,1):
            oval(c,d*19,-32,17,19,T.PAPER,0)
            oval(c,d*19+7,-32,9,12,T.INK,0)
beat('n20',ext('stairs',live=dict(base,reveal=1,arm=1,swing=lambda f:f.u(0,.42)),shake=.42),
     ins(lambda f,c:spider(c,f.p,f.t)),
     ext('tower',live=dict(clear,lean=lambda f:f.u(.39,.97)),tilt=-40),
     ext('ball',live=clear,push=1.09),ext(V(1600,867,384),live=clear,tilt=-62),cues=["it's so",'but the stairs',"there's only","it's round"])
def turn(f):
    q=f.u(.19,.5)
    f.on('CROW',(1110,1280),lean=.054*sin(q*pi),face_yaw=.65-1.23*q,look=(1-2*q,-.75+.92*q),emo='focused')
def climb(f):
    # One clock for the rise, the planted leg and the two chain grips.
    x,y=B.ring(**dict(clear,load=1))
    q=f.u(.05,.86)
    def draw(c):
        u=sin(q*pi)
        bx=x+62-28*q
        by=y+132*(1-q)
        h=1.74*87
        def grip(v):
            return ((x-bx+(y-by+h*v)*(1770-x)/(y-100))/h,-v)
        stroke(c,[(x,y),(bx,by-.43*h)],'fbd482',3)
        r=P.person(c,'BEN',bx,by,f.t,-1,87/K.PPM,'idle',helmet=True,
                 arms_front=True,motion_yaw=-.16,face_yaw=-.46,lean=-.11*u,emo='focused',look=(-.35,-.85),
                 reach={'l':grip(.61+.29*(1-q)),'r':grip(.48+.40*(1-q))},
                 knees={'l':(-.11-.12*u,-.23-.21*u),'r':(.055,-.23)},
                 ankles={'l':(-.08-.13*u,-.036-.34*u),'r':(.05,-.036)})
        chain(c,x,y-3,x+100*(1770-x)/(y-100),y-100,7)
        for side in 'lr':palms.grasp(c,'BEN',r,side)
    f.put(1300,draw)
def driver(f):
    def draw(c):
        c.save();c.rectangle(1964,775,155,117);c.clip()
        P.person(c,'CRANE',2060,990,f.t,-1,92/K.PPM,'talk',view='three',
                 lean=-.19*f.u(.07,.73),look=(-.5,-.97),emo='scared')
        stroke(c,[(2008,893),(2019,875)],'34333f',5)
        oval(c,2019,875,6,6,'d45135',1)
        c.restore()
    f.put(1300,draw)
beat('n21',HAND('REMY',window=True,d=1,up=1),
     close(1125,1040,608,lambda f:(f.on('BEN',(1020,1250),helmet=True,emo='focused'),f.on('FOREMAN',(1240,1250),'point',-1)),live=clear),
     ins(lambda f,c:T.ins_harness(c,f.p,f.t)),
     ext(V(1600,880,581),climb,live=dict(clear,load=1),air=True,tilt=-43),ext('cab',driver,live=dict(clear,driver=False),push=1.08),
     close(1023,999,573,turn,live=clear),cues=['grown','helmet','climb','man','so mr'])
def signal(f):
    l=1-f.u(.43,.58) if f.word('both')<0 else f.u(0,.24)
    r=f.u(.43,.58) if f.word('both')<0 else 1
    f.on('CROW',(1100,1280),front=True,emo='focused',arms_front=True,
         reach={'l':(-.211,-.42-.625*l),'r':(.211,-.42-.625*r)})
beat('c6',close(980,977,631,signal,live=clear),close(980,982,682,signal,live=clear),cues=['both hands'])
marks=[(413+i%14*111+53*(i//14),1020+142*(i//14)) for i in range(28)]
def pupils(mode,u):
    def group(f):
        for i,(x,y) in enumerate(marks):
            p=class_pose(mode,f.u(u[0]+.02*(i%5),u[1]),1,f.t,i)
            if mode=='left':
                q=f.u(*u)
                lean=f.u(.09,.45) if f.s.shot.action.endswith('a4') else 0
                p.update(lean=-.115*lean,arms_front=True)
                p['reach']['l']=(-.14-.049*q-.175*lean,-.41-.753*q+.16*lean)
            if mode=='both':
                p['reach']['l']=(-.364+.174*f.u(*u),-1.003-.16*f.u(*u))
                p['reach']['r']=(.19,-.40-.763*f.u(*u))
                p.update(arms_front=True)
            f.on(P.KIDS[i],(x,y),'idle',z=1120+i,t=f.t+.36*i,**p)
    return group
def platform(f,c):
    with T.at(c,960,800-1500,1,-.05*sin(1.9*f.t)):
        c.translate(0,1500)
        box(c,-110,-149,220,32,'343545',7,4)
        stroke(c,[(-104,-145),(104,-145)],'afb6bb',4)
        for j in range(-2,3):oval(c,j*43,-132,5,5,'878d93',1)
beat('n22',close(732,1000,636,pupils('forward',(.15,.69)),live=clear),
     close(700,985,800,pupils('left',(.30,.56)),live=dict(clear,rider=True,load=1),pan=(520,0,1)),
     BALLRIDE(high=(0,1),wide=True,hands=1,front=platform,HERO=dict(ankles={'l':(-.064,-.036),'r':(.067,-.036)})),close(1200,791,1820,pupils('left',(-1,-.1)),live=dict(clear,rider=True,lift=1,swing=lambda f:.17+.83*f.u()),pan=(-24,0,.95),air=True),
     close(1150,975,840,pupils('both',(0,.34)),live=dict(clear,rider=True,lift=1),pan=(-60,-20,.94)),cues=['all along','and so','a bit to','both hands'])

# Reverse angle from the city. Remy left, the ball approaches from the right.
air='dy_air:day+motion'
def dusted(c,*args,**pose):
    c.push_group()
    r=P.person(c,'REMY',*args,**pose)
    layer=c.pop_group()
    c.set_source(layer);c.paint()
    c.set_source_rgba(.72,.70,.66,.32);c.mask(layer)
    x,y,h=r['head']
    for i in range(46):
        a=x+h*1.03*sin(i*17)
        b=y+h*(-1.7+3.6*((i*17)%47)/47)
        c.save();c.arc(a,b,h*(.014+.022*(i%4)),0,2*pi);c.clip()
        c.set_source_rgba(.91,.89,.82,.34);c.mask(layer);c.restore()
    return r

def window(width=930,cy=482,emo='sad',pencil=True,**opt):
    def boy(f):
        def draw(c):
            c.save()
            c.arc(640,540,185,0,pi)
            c.line_to(455,100);c.line_to(825,100);c.line_to(825,540);c.clip()
            r=dusted(c,615,970,f.t,1,300/K.PPM,'idle',tower=True,emo=emo,
                       motion_yaw=.05,face_yaw=.39,look=(.72,.07),arms_front=True,
                       elbows={'r':(.24,-.53),'l':(-.196,-.913)},reach={'r':(.18,-.68),'l':(-.207+.009*sin(38*f.p),-1.13)},**f.face('REMY','REMY'))
            if pencil:
                x,y=r['hands']['r']
                T.pencil(c,x+3,y-3,15,485,-.76,'remy',False)
                palms.grasp(c,'REMY',r,'r')
            f.s.rigs['REMY']=r
            c.restore()
        f.put(1300,draw)
    return S(air,V(748,cy+17,width),boy,live=dict(arm=0),**opt)
def blue(emo='sad',**opt):
    def boy(f):
        f.on('BEN',(1324,705),d=-1,k=300/K.PPM,helmet=True,emo=emo,face_yaw=-.53,look=(-.85,.28),
             arms_front=True,reach={'l':(-.129,-.62),'r':(-.14,-.515)})
    return S(air,V(1216,305,725),boy,live=dict(arm=0),**opt)
beat('n23',window(1190,521,pencil=True,push=1.08),window(759,495,pencil=True),window(879,462,tilt=-35,pencil=True),cues=["he's wearing",'and his arm'])
beat('b5',blue('scared'))
beat('r1',window(still=True))
beat('b6',blue())
beat('r2',window(805,488,still=True),blue(dlg=False,still=True),cues=['twice'])
# Let the bubble finish the word twice before the silent reverse angle.
CUTS[-1][2][0]=(None,.72)
@T._plate
def spare(c,u,t):
    T._brick(c)
    with T.at(c,970,598,1,.26*ramp(u,.1,.83)):
        T.pencil(c,0,0,15,8610,-.42,'remy',False)
        T._arm(c,0,0,228,T.GREEN,'7a4a30')
beat('n24',ins(lambda f,c:spare(c,f.p,f.t)),window(970,530,pencil=True),
     S('dy_tower_in+gone',V(781,823,1450),lambda f:None,live=dict(fall=lambda f:f.u(.16,.88)),shake=.45),
     blue('scared'),cues=['he was','behind him',"you've got"])
beat('b7',blue('laughcry'))
beat('r3',window(797,474,'laughcry',True))
beat('b8',blue('laughcry',push=1.08))

def rescue(c,x,y,f,hold):
    # Keep the grey veil on the window side of the embrace.
    c.push_group()
    _,remy=P.hug(c,x,y,f.t,-1,300/K.PPM,hold)
    pair=c.pop_group()
    c.set_source(pair);c.paint()
    wash=cairo.LinearGradient(x-55,y,x+35,y)
    wash.add_color_stop_rgba(0,.72,.70,.66,.32)
    wash.add_color_stop_rgba(1,.72,.70,.66,0)
    c.set_source(wash);c.mask(pair)
    a,b,h=remy['head']
    for i in range(25):
        c.save()
        c.arc(a+.79*h*sin(17*i),b+h*(-1.7+3.6*((17*i)%47)/47),h*(.014+.02*(i%4)),0,2*pi)
        c.clip();c.set_source_rgba(.91,.89,.82,.28);c.mask(pair);c.restore()

def safe(f):
    swing=.11-.07*f.u()
    x,y=B.ring(air=True,swing=swing)
    def pair(c):
        stroke(c,[(x,y),(x+81,y-237)],'fbd482',10)
        rescue(c,x,y,f,1)
    f.put(1410,pair)
    f.live(swing=swing,arm=0)

def leap(f):
    q=f.u(.19,.64)
    x=1230+355*f.u(.64,1)
    y=705-60*f.u(.64,1)
    def jump(c):
        k=300/K.PPM
        stroke(c,[(x,y),(x+80,y-230)],'fbd482',10)
        if q>=1:
            rescue(c,x,y,f,f.u(.64,.91))
        else:
            P.person(c,'BEN',x+80,y,f.t,-1,k,'idle',helmet=True,emo='scared',arms_front=True,
                     reach={'l':(-.16,-.57),'r':(-.36,-.635)})
            c.save()
            # The lower rim occludes his legs until both shoes clear it.
            c.arc(640,540,184,0,pi)
            c.line_to(0,540);c.line_to(0,-300);c.line_to(2400,-300)
            c.line_to(2400,540);c.close_path()
            if q<.355:c.clip()
            tuck=sin(pi*q)
            stow=f.u(0,.16)
            reach=ramp(q,0,.48)
            r=dusted(c,615+(x-80-615)*ramp(q,.19,1),970+(y-970)*q-173*tuck,f.t,1,k,'idle',
                     tower=True,emo='scared',lean=.19*tuck,arms_front=True,
                     knees={'l':(-.07+.13*tuck,-.23-.16*tuck),'r':(.07+.13*tuck,-.23-.16*tuck)},
                     ankles={'l':(-.08-.07*tuck,-.036-.29*tuck),'r':(.08-.06*tuck,-.036-.27*tuck)},
                     reach={'l':(-.207+.44*ramp(reach,.53,1),-1.13+.52*ramp(reach,0,.62)),
                            'r':(.18-.094*stow+.18*reach,-.68+.116*stow-.105*reach)})
            if stow<1:
                a,b=r['hands']['r']
                c.save()
                c.rectangle(a-55,b-55,110,96-45*stow);c.clip()
                T.pencil(c,a,b+38*stow,15,485,-.76-.8*stow,'remy',False)
                c.restore()
                palms.grasp(c,'REMY',r,'r')
            c.restore()
    f.put(1410,jump)
    f.live(ball=(x,y+225),arm=0)
beat('n25',S(air,V(979,491,1820),leap,whip=V(1280,467,1860),air=True),
     ext('poster',live=dict(clear,arm=0,swing=lambda f:.72*(1-f.u()),lift=1,rider='both',fold=lambda f:f.u(.09,.96),crowd=True),shake=.76),
     S(air,V(1810,423,1240),safe,air=True),
     cues=['and behind','like a deckchair'])

def string(c,r):
    m=r['h']/1.58
    x,y=r['collar']
    for j in range(9):
        def knot(i):return x+m*(.075+.016*i),y+m*(.02+.022*i)
        stroke(c,[knot(j),knot(j+1)],('df3232','fff4de')[j%2],.013*m)
    a,b=knot(9)
    T.pencil(c,a,b+.047*m,9,m*1.65,pi/2,'hers')
def bring(f,y,emo):
    lift=.038*f.u(.24,.68) if f.s.shot.action=='c07_n26_a3' else (.038 if f.id=='c07_p1' else 0)
    f.on('PLUM',(1200,y),'bowl',-1,emo=emo,look=(-.75,-.56),after=string,
         reach={'l':(-.071,-.613-lift),'r':(.071,-.613-lift)})
def aisle(f):
    q=f.u(.06,.75) if f.s.shot.action.endswith('a2') else 0
    for i in range(6):
        d=(-1,1)[i%2]
        y=1258+13*(i//2)
        x=1200+d*(63+150*(i//2)+172*q)
        h=K.height(P.CITY[(20,21,22,24,25,27)[i]],f.k(y))
        f.on(P.CITY[(20,21,22,24,25,27)[i]],(x,y),'walk' if 0<q<1 else 'idle',d,
             t=TFOR(P.CITY[(20,21,22,24,25,27)[i]],172*q,h,d),emo='sad',look=(-d,.25))
    step=ramp(q,.12,1)
    y=1120+120*step
    f.on('PLUM',(1200+98*(1-step),y),'walk' if 0<step<1 else 'idle',-1,
         t=TFOR('PLUM',98*step,K.height('PLUM',f.k(y)),-1),after=lambda c,r:(P.prop(c,r,'bowl','r',-1,f.t),string(c,r)),
         emo='sad',look=(-.75,-.56),motion_yaw=0,arms_front=True,
         reach={'l':(-.071,-.613),'r':(.071,-.613)})
def soup(f):
    bring(f,1240,'smile')
def quiet(v,fn,**opts):
    return S(after,v,fn,live=dict(sign=False,dust=lambda f:.7*(1-f.u()) if f.id=='c07_n26' and f.s.shot.action.endswith('a1') else .06),**opts)
beat('n26',quiet(V(1200,1020,1550),aisle),quiet(V(1200,1110,1140),aisle),
     quiet(V(1200,1067,305),soup,tilt=5,pan=(0,0,.94)),cues=['people step',"she's got"])
beat('p1',quiet(V(1142,1056,356),soup,still=True))
def open_case(f,c):
    grad(c,-180,-180,2400,1500,'533e45','231d29')
    q=f.u(.43,.66)
    c.translate(q*10*sin(84*f.p),q*6*cos(84*f.p))
    T._arm(c,532,866,171,'201f2d','eac1a4',-1)
    lid=f.u(.02,.51)
    T.case(c,960,657,5400,inside='stub',open=lid)
    T._arm(c,1500,480-227*lid,132,'201f2d','eac1a4',1.4)
def young(f):
    def join(c):
        T.pencil(c,1129,923,3,460)
        T.pencil(c,1156.6,923,9,460,0,'hers')
    f.put(1400,join)
    for x,d,w in [(1050,1,'CROW7'),(1250,-1,'PLUM7')]:
        f.on(w,(x,1170),'idle',d,emo='smile',look=(d*.76,.26),view='three',
             reach={'r' if d>0 else 'l':(.219*d,-.58),'l' if d>0 else 'r':(-.143*d,-.44)})
def fit(f,c):
    # Same wood, jagged seam and sleeves as T.ins_fit in c06. Keep the
    # gold facet and cut dark lettering into the two halves for phone scale.
    q=1-f.u(.03,.53)
    grad(c,-180,-180,2400,1500,'c37b4a','251928')
    halo(c,1000,466,1150,710,'ffd374',.46)
    T._arm(c,320-144*q,742,215,T.BLACK,'eac1a4',-1)
    T._arm(c,1537+104*q,742,215,'f4ddbe','a8714a')
    c.save();c.translate(0,526);c.scale(1,1.42)
    for x,cm,side,txt,offset,width in [(420-144*q,3,'his','PLEASE',41,222),
                                       (1140+104*q,9,'hers','RETURN TO ROOM NINE',-51,831)]:
        T.pencil(c,x,0,cm,12000,0,side,False)
        T._txt(c,txt,x+offset,20,56,width,'54280e')
    c.restore()
    T._knot(c,1543+104*q,468,f.t)
beat('n27',ins(open_case),ins(fit,pan=(0,0,.97)),
     S('dy_room9_old_row',V(1150,896,648),young,mem=True),cues=['and she','room nine'])
def thanks(f):
    q=f.u(.57,.76)
    def spoon(c,r):
        x,y=r['hands']['r']
        stroke(c,[(x-4,y+10),(x+26,y-26)],'453943',6)
        stroke(c,[(x-4,y+10),(x+26,y-26)],'dfded7',3)
        oval(c,x+27,y-27,7,9,'eee6de',2)
        palms.grasp(c,'CROW',r,'r')
    # The closing wipe crosses his cheek once the sentence has finished.
    if f.p>.84:
        f.put(4100,lambda c:f.s.rigs.pop('CROW',None))
    def offered(c):
        T._arm(c,1162,1128,17,'f5deb8','a8714a',1)
        T.soup(c,1134,1119,237,t=f.t)
    f.put(1279,offered)
    f.on('CROW',(1020,1280),'idle',emo='cry' if f.p<.43 else 'smile',soft=True,look=(.76,.55),face_yaw=.21,
         reach={'l':(-.15,-.4),'r':(.265-.092*q,-.515-.18*q)},after=spoon)
beat('c7',quiet(V(1081,1027,451),thanks,still=True,transition='out'))


# Dot to Remy is a deliberate match cut within the short spoken line.
# The window insert takes over as soon as Dot has said "hand".
WAIVE={
    'POP':{'c07_d1_a1'},
    # Driver inside his cab. In the collapse wide the boys stand on the
    # suspended ring and the set's three children sit on adult shoulders.
    'FEET_OFF_FLOOR':{'c07_n18_a1','c07_n21_a5','c07_n22_a2','c07_n25_a2'},

}
# Crow rides the braking car on its raised seat, then steps out before the run.
WAIVE['FLOATING']={'c07_n15_a1'}
WAIVE['SLIDE_NO_STEPS']={'c07_n15_a1'}
# Both riders stay planted on the swinging ring during the tower collapse.
WAIVE['SLIDE_NO_STEPS'].add('c07_n25_a2')

# lead 2 Jan: one frame in the jump out of the window, looked at
WAIVE.setdefault('ELBOW',set()).add('c07_n25_a1')
