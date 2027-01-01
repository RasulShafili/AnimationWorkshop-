"""Whitepan on rock. The same ordinary rooms, with room for one more."""
from sc_kit import *

G=globals()
Y='BEN'
door='sc_door:night'
road='sc_newtown:night'
def empty(f): pass

def survey(f):
    # Two households unloading. The closer view keeps the same neighbours.
    start=f.s.shot.line["t0"]-f.T+f.t
    for i,(x,d) in enumerate([(206,1),(2160,-1)]):
        def wagon(c,x=x,d=d):
            c.save();c.translate(x,1022);c.scale(d,1)
            halo(c,0,0,170,19,'603634',.38)
            for j in (-1,1):
                oval(c,j*88,-37,37,37,'443442',4)
                oval(c,j*88,-37,19,19,'ffbd58',3)
                box(c,82*j-55,-231,110,125,'d99856',5,4)
                rect(c,82*j-12,-229,24,115,'ffe4a1')

            box(c,-149,-140,298,83,'c6533f',11,5)
            box(c,-154,-146,308,22,'ec8951',6,4)
            c.restore()
        f.put(1022,wagon)
        def grip(c,r,x=x,d=d):
            side='l' if d==1 else 'r'
            a,b=r['hands'][side]
            stroke(c,[(x+115*d,947),(a-33*d,b),(a,b)],'593944',12)
            M.redraw_arm(c,r['who'],r,side)
        f.on(P.TOWN[(9,14)[i]],(x+d*303,1027),d=-d,emo='smile',look=(-d*.7,.38),after=grip,
             reach={('l' if d==1 else 'r'):(-.23*d,-.45)})
        f.walk(P.TOWN[(10,25)[i]],706 if not i else 1715,878 if not i else 1594,1051,
               speed=.23,t0=start,emo='smile',reach={('l' if i else 'r'):(.21*d,-.52)},
               after=held(chair,'l' if i else 'r'))
        f.walk(P.KIDS[(15,7)[i]],
               594 if not i else 1810,890 if not i else 1555,1195,
               speed=.55,t0=start,emo='smile' if i else 'happy',look=(-.73,.35),face_roll=.12*sin(5*f.p+i))
    def hat(c,r):
        x,y,R=r['head'];y-=.45*R
        oval(c,x,y-.68*R,1.17*R,.78*R,'f9b425',4)
        box(c,x-.13*R,y-1.5*R,.26*R,.77*R,'ffda58',6,3)
        box(c,x-1.22*R,y-.74*R,2.6*R,.22*R,'ffce40',8,4)
    a=0 if f.g.size=="wide" else f.u(.19,.40)-f.u(.40,.49)+f.u(.63,.78)-f.u(.78,.87)
    f.on('JUNO',(1230,1140),listen=True,look=(.45,.9),emo='happy' if f.p>.81 else 'focused',
         lean=.09*a,foot_roll={'l':0,'r':0},ankles={'l':(-.06,-M.SOLE),'r':(.12,-M.SOLE-.21*a)},
         reach={'r':(.23,-.46-.12*a)},after=hat)
    for j in range(2 if f.g.size!="wide" else 0):
        q=f.u((.49,.87)[j],(.62,1)[j])
        f.put(1150,lambda c,q=q:oval(c,1288,1136,123*q,16*q,'fff5cb',0,.65*(1-q)))

line(G,'c08_n1',
     S('sc_newtown','wide',survey,'wide',transition='in',pan=(45,0,1),parallax='lamp'),
     S('sc_newtown',V(1250,895,1130),survey,tilt=19,pan=(0,0,.92)),
     S('sc_hill+lake',V(1050,500,2020),empty,push=1.11),cues=["it's on","and where"])

def market(f):
    meet=f.g.size=='pair'
    q=1-.45*f.u(.29,.65) if meet else f.u(.12,.78)
    lift=.466+.074*q+.025*sin(pi*q)
    def counter(c,r):
        h=r['h'];x,y=r['head'][:2]
        box(c,x-.115*h,y+.18*h,.23*h,.29*h,'faf0d5',8,3)
        stroke(c,[(x-.1*h,y+.24*h),(x+.1*h,y+.24*h)],'b4503c',6)
        a,b=r['hands']['l'];u,v=r['hands']['r']
        B.fish(c,(a+u)/2,(b+v)/2-.054*h,.48*h,'ed9870',rot=.07*q,d=-1)
        P.LH.grasp(c,'MAYOR',r,'r')
        P.LH.grasp(c,'MAYOR',r,'l')
    f.on('MAYOR','seller',d=-1,emo='smile',face_roll=.09*sin(pi*q),face_yaw=-.72*q,look=(-.75*q,.45-.27*q),lean=-.115*q,
         reach={'l':(-.106-.09*q,-lift-.014*q),'r':(.106-.09*q,-lift)},after=counter)
    if meet:f.walk(Y,531,966,1170,speed=.82,emo='happy',look=(.83,-.17),face_yaw=.73)

line(G,'c08_n2',S('sc_fish',V(1470,590,890),market,pan=(-36,15,.93)),
     S('sc_fish',V(1130,665,1530),market,'pair',pan=(63,0,.93)),cues=['and when'])

def driver(f):
    q=f.u(.43,.61) if f.id=='c08_d1' else 0
    soften=f.id=='c08_d1' and f.p>.77
    f.sit('DRIVER','driver','sit',1,over=dict(emo='smile' if soften else 'angry',look=(.78,-.1),
          face_roll=-.09*q,face_yaw=.52 if f.id=='c08_d1' else .22+.30*f.u(.22,.63),
          reach={'l':(.229,-.486),'r':(.34,-.277-.34*q)}))
bus='sc_bus+driver'
line(G,'c08_n3',S(bus,V(1080,575,824),driver,live=dict(go=0)))
line(G,'c08_d1',S(bus,V(1110,553,759),driver,live=dict(go=0),push=1.06))

def rider(f):
    q=f.u(.15,.59)
    f.sit(Y,'r1b',over=dict(emo='surprise' if q<.22 else 'smile',face_yaw=.25,lean=.08*sin(pi*q),face_roll=-.13*q,reach={'r':(.21,-.53-.07*q)},mouth=0))
def paper(f):
    q=f.u(.22,.59)-f.u(.71,.94)
    f.sit(Y,'ben',over=dict(emo='happy' if q>.4 else 'smile',blink=q,lean=.17*q,look=(.6,.65),mouth=.42*q,
          reach={'r':(.26-.015*q,-.48-.015*q)}),after=held(lambda c,x,y,h:T.grade(c,x+42,y+12,391,rot=-.19)))
    f.on('TEACHER',(877,977),emo='smile',look=(.72,.12))
def save_ball(f,q):
    # Roll into the keeper's instep, then rebound onto the grass.
    def draw(c):
        a=min(1,q);b=max(0,q-1)
        x=767+780*a-183*b;y=988-164*a+57*b
        R=39-14*a+3*b
        halo(c,x,y,1.5*R,.43*R,'372c2b',.49)
        c.save();c.translate(x,y-R);c.rotate(q*11)
        oval(c,0,0,R,R,'fffdf1',2)
        for i in range(6):
            t=i*2*pi/5;d=.77*R if i<5 else 0
            poly(c,[(d*cos(t)+.24*R*cos(j*2*pi/5),d*sin(t)+.24*R*sin(j*2*pi/5)) for j in range(5)],'322939',0)
        c.restore()
    f.put(1010,draw)
    f.live(flutter=0,mood='normal')

def pitch(f):
    kick=f.u(.01,.17)-f.u(.18,.36)
    f.on(Y,(631,989),emo='laugh',mouth=.8,face_yaw=.66,look=(.87,.25),
         ankles={'l':(-.06,-M.SOLE),'r':(.065+.165*kick,-M.SOLE-.04*kick)})
    f.on('GOALKEEPER',(1600,824),d=-1,emo='happy',lean=-.12*f.u(.32,.56),
         reach={'l':(-.2,-.44),'r':(.21,-.46)})
    save_ball(f,f.u(.16,.58)+f.u(.58,1))
def dance(f):
    f.on('GOALKEEPER',(1600,824),'dance',-1,emo='happy')
    save_ball(f,2+.34*f.p)
def haircut(f):
    def curl(c,r):
        x,y,R=r['head']
        poly(c,[(x-R*.56,y-R*.95),(x-R*.7,y-R*1.69),(x-R*.23,y-R*1.25),
                (x+.14*R,y-1.82*R),(x+.41*R,y-R*.89)],'342431',3)
    f.sit(Y,'chair',over=dict(emo='surprise' if f.p<.62 else 'laugh',mouth=f.u(.62,.76),look=(.26,-.96)),after=curl)
    for i,(who,x,d) in enumerate([('BARBER',952,1),('JUNO',1450,-1),(P.KIDS[3],1675,-1)]):
        laugh=f.u(.23+.08*i,.43+.08*i)
        f.on(who,(x,1026),d=d,emo='laugh' if laugh>.25 else 'smile',look=(.85*d,-.34),
             mouth=laugh*(.8+.2*sin(33*f.p+i)),face_yaw=.46*d,
             lean=-d*.09*laugh,face_roll=-d*laugh*(.32+.07*sin(32*f.p+i)))

line(G,'c08_n4',
     S('sc_bus',V(1005,693,785),rider,live=dict(full=True,free=('r1b',),mood='normal')),
     S('sc_class',V(1080,663,1000),paper,pan=(68,48,1),live=dict(mood='normal')),
     S('sc_pitch',V(1140,746,1700),pitch,pan=(25,-27,.94)),
     S('sc_pitch',V(1520,655,1050),dance),
     S('sc_barber',V(1304,627,1200),haircut,pan=(0,0,.96)),
     cues=['you got','the goalkeeper','and he','the barber'])

def lunch(f):
    shift=f.u(.22,.49)
    pat=f.u(.59,.72)-f.u(.72,.83)+f.u(.83,.91)-f.u(.91,.99)
    f.live(table=[0,1,2,3,4,None,None,8,9,10,None,11],gone=(*range(13),19),mood='normal')
    for i in range(2):
        scoot=f.u(.2+.09*i,.47+.09*i)
        f.sit(P.KIDS[6+i],f'near{i+1}',wear=dict(view='back'),
              over=dict(lean=-.11+(.38-.1*i)*scoot,face_roll=.1*scoot))
    f.sit('JUNO','end_l','sit',-1,over=dict(emo='happy',look=(-.7,.4),lean=.11*shift-.2*pat,
          reach={'l':(-.18,-.19+.19*pat),'r':(.13,-.26)}))
    def carry(c,r):
        x,y=r['hands']['r'];h=r['h']
        down=f.u(.46,.61)
        y+=(1055-y-.44*h)*down
        gap=.12*h
        for a in (-gap,gap):
            stroke(c,[(x+a,y+.215*h),(x+a,y+.44*h)],'754a36',14)
        for a in (-gap,-gap*.43):
            stroke(c,[(x+a,y),(x+a,y+.215*h)],'754a36',12)
        box(c,x-gap-14,y-.023*h,.19*h,.1*h,'ffca46',7,4)
        box(c,x-.15*h,y+.19*h,.30*h,.062*h,'ffca46',7,4)
        M.redraw_arm(c,Y,r,'r')
        if 'JUNO' in f.s.rigs and down:
            M.redraw_arm(c,'JUNO',f.s.rigs['JUNO'],'l')
    f.walk(Y,369,580,1055,z=1100,speed=.65,emo='happy',face_yaw=.61,reach={'r':(.15,-.51+.07*f.u(.46,.61))},
           after=carry)
def chair(c,x,y,h):
    for a in (-.12,.12):
        stroke(c,[(x+h*a,y),(x+h*a,y+.44*h)],'754a36',14)
    box(c,x-.15*h,y-.023*h,.30*h,.1*h,'ffca46',7,4)
    box(c,x-.15*h,y+.19*h,.30*h,.062*h,'ffca46',7,4)
def raid(f,c):
    wood(c)
    halo(c,976,573,462,462,'492636',.42)
    for radius,col in [(448,'c5a89c'),(437,'fff6df'),(392,'cd5941'),(377,'ffe8c0')]:
        oval(c,960,540,radius,radius,col,3)
    # Five handfuls, then three individual fries. Each group follows one wrist.
    sleeves=('a8434e','43845b','e7ac45','765591','ad5537','61893d','ce5774','493353')
    for i,col in enumerate(sleeves):
        a=i*pi/4+.19
        pick=(.32,.62,.39,.45,.70,.51,.57,.76)[i]
        r=1-f.u(pick-.29,pick)+f.u(pick,pick+.23)
        x=960+(192+1130*r)*cos(a);y=540+(192+855*r)*sin(a)
        T._arm(c,x,y,960+1530*cos(a),557+1240*sin(a),68,col,('ffdcbd','af704c','df996a')[i%3])
        dx,dy=(x-960,y-540) if f.p>=pick else (192*cos(a),192*sin(a))
        count=(4,1,3,4,1,3,3,1)[i]
        for j in range(count):
            offset=(j-(count-1)/2)*25
            T.fry(c,960+dx-36*cos(a)-offset*sin(a),540+dy-36*sin(a)+offset*cos(a),
                  1820,a+pi/2+offset*.012+.68*sin(i*7+j*2.3))
line(G,'c08_n5',S('sc_canteen',V(947,802,1770),lunch,pan=(-103,0,1.19)),
     ins(raid),cues=['and all'])

def walk(f):
    y=1130;m=SL.ppm(road,y);k=f.k(y)
    home=f.id=='c08_n9'
    d=1 if home else -1
    t=(f.T-f.s.shot.line['t0'])*.57
    travel=(M.pose('walk',t,d,Y)['travel']-M.pose('walk',0,d,Y)['travel'])*K.height(Y,k)
    x=1200-1.55*m if home else 850
    scroll=(-850 if home else 1550)+travel
    f.live(scroll=scroll,front=False,eyes=False,lights=.91,curtains=0)
    def windows(c):
        for j,n in enumerate(A.NEW_HOUSES):
            if n==8:continue
            wx=850+540*j-scroll+161*(-1)**j
            if not 200<wx<2200:continue
            c.save()
            c.rectangle(wx-53,636,106,114);c.clip()
            halo(c,wx,713,59,82,'fff4bf',.77)
            who=P.TOWN[(7*j+4)%len(P.TOWN)]
            P.person(c,who,wx-7,696+.82*K.height(who,.49),f.t,1,.49,'idle',
                     emo='smile',look=(0,.52),reach={'r':(.21+.045*sin(4*pi*f.p+j),-.79)})
            for side in (-1,1):
                poly(c,[(wx+side*a,b) for a,b in [(54,636),(39,636),(50,699),(36,750),(54,750)]],'ea9472',0)
            c.restore()
    f.put(947,windows)
    f.on(Y,(x,y),'walk',d,t=t,asleep=True,pj=True,face_yaw=.82*d,motion_yaw=1.08*d,after=shawl if home else None)
    def beam(c,r):
        a,b=r['torch']
        halo(c,a,b,64,64,'fff9b7',.8)
        poly(c,[(a,b-5),(a+2.62*m*d,y-36),(a+2.44*m*d,y+18),(a,b+5)],'fff3ac',0,.25,False)
        oval(c,a+2.5*m*d,y,.5*m,.08*m,'fff6b7',0,.49)
    f.on('MILO',(x+(3.10 if home else 3.40)*m,y),'walk',d,t=TFOR('MILO',travel,K.height('MILO',k),d),
         emo='smile',face_yaw=.68*d,torch=True,after=beam,string=False)
    if home:
        def thread(c):
            def toe(name):
                a,b=f.s.rigs[name]['ankles']['l']
                return a+10*d,b+6
            T.string(c,*toe(Y),*toe('MILO'),w=7,sag=7,knot=True)
        f.put(1150,thread)

def porch(f):
    pose={}
    if f.id=='c08_n6':
        lift=f.u(.84,1)
        pose=dict(arms_front=True,reach={'l':(-.12,-.36),
                  'r':(.127+.117*lift+.036*sin(pi*lift),-.36-.26*lift)})
    f.on(Y,(1222,1095),'asleep',pj=True,face_yaw=.78,motion_yaw=.92,**pose)
def welcome(f):
    porch(f)
    def family(c):
        c.save()
        if f.id=='c08_n8':
            c.rectangle(1380,551,322*(1-cos(.49*pi*f.u(.57,.93))),555)
            c.clip()
        # Walk behind the sleeping boy, keeping both edges of the folded throw in hand.
        p=f.p if f.id=='c08_i1' else 0
        turn=f.u(.65,.89) if p else 0
        for who,x,end,start,finish in [('FATHER',1609,1402,.52,.94),('MOTHER',1454,1042,.13,.79)]:
            mom=who=='MOTHER'
            u=max(0,min(1,(p-start)/(finish-start)))
            k=f.k(1076)*.92+(f.k(1087)-f.k(1076)*.92)*(1-(1-u)**3)
            t=(x-end)*u/(-M.pose('walk',1,-1,who)['travel']*K.height(who,k))
            reach=({'l':(-.115,-.49+.11*turn),'r':(.115+.135*turn,-.49+.105*turn)}
                   if mom else {'l':(-.12-.105*u,-.37+.02*u),'r':(.125,-.37)})
            r=P.person(c,who,x+(end-x)*u,1076+11*u,t if 0<u<1 else f.t,
                       1 if mom and turn>.5 else -1,k,'walk' if 0<u<1 else 'idle',
                       emo='smile',look=(-.8+1.55*turn*mom,.25),reach=reach,
                       face_yaw=-.52+1.04*turn*mom,motion_yaw=-.4+.8*turn*mom)
            if mom:
                a,b=r['hands']['l'];h,j=r['hands']['r']
                c.save();c.translate((a+h)/2,(b+j)/2)
                c.scale((h-a)/576,.36)
                T.blanket(c,0,0,1000)
                c.restore()
                for side in 'lr':P.LH.grasp(c,who,r,side)
        P.person(c,'BABY',1648+7*p,1087+7*p,f.t,-1,f.k(1087),'idle',emo='happy')
        c.restore()
    f.put(1077,family)
    a=f.u(.13,.29)-f.u(.29,.48)+f.u(.52,.71)-f.u(.71,.91) if f.id=='c08_i1' else 0
    pose=dict(emo='happy',look=(-.75,-.6),spoon=False,
              reach={'l':(-.27,-.54-.18*a),'r':(.165,-.385-.021*a)})
    if f.id=='c08_n8':
        # The opening starts at the latch and grows towards the hinge.
        def reveal(c):
            c.save()
            c.rectangle(1380,580,314*(1-cos(.49*pi*f.u(.57,.93))),560)
            c.clip()
            P.person(c,'IVY',1494,1110,f.t,-1,f.k(1110),'idle',**pose)
            c.restore()
        f.put(1110,reveal)
    else:
        def shout(c,r):
            import ifnlib as I
            from filmkit import core
            ln=f.s.shot.line
            count=core._aligned_visible(ln,f.T)[0]
            x,y,R=r['head']
            tip=c.user_to_device(x-R*.99,y+.25*R)
            phrase,shown=('Mommy!',count) if count<2 else ("It's our turn!",count-1)
            if shown:TOP.append(lambda c:I.bubble(c,phrase,shown,698,172,tip,6,49,438))
        f.on('IVY',(1494,1110-47*a),d=-1,z=1111,after=shout,**pose)
    def arrive(c):
        opening=f.id=='c08_n8'
        q=.19*f.u(.76,1) if opening else .19+.81*f.u(0,.79)
        c.save()
        if opening:
            c.rectangle(1380,580,314*(1-cos(.49*pi*f.u(.57,.93))),560)
            c.clip()
        x=1572-235*q
        y=1118-14*q
        halo(c,x,y+6,86,14,'352636',.55)
        P.dog(c,x,y-96+4*sin(pi*8*q),.68)
        for side in (-1,1):
            step=side*sin(pi*8*q)
            oval(c,x+side*27+6*step,y-7*max(0,step),17,10,'f5d39b',2)
        c.restore()
    f.put(1120,arrive)
open7=dict(last=True,number=7,open=1,light=1)
line(G,'c08_n6',S(road,V(1280,858,1400),walk),
     S(road,V(850,1081,780),walk,tilt=-57),
     ins(lambda f,c:T.ins_clock(c,f.p,f.t,hour='3:07')),
     S(door,V(1320,854,1090),porch,live=dict(last=True)),cues=['your feet','and so','you stand'])
line(G,'c08_n7',KNOCK(7))
line(G,'c08_n8',S(door,V(1350,863,1120),welcome,push=1.07,live=dict(last=True,
     light=lambda f:f.u(.18,.36),open=lambda f:f.u(.57,.93))))
line(G,'c08_i1',S(door,V(1370,859,1080),welcome,live=open7,air=True,dlg=False))

def shawl(c,r,drop=0):
    x,y=r['collar'];h=r['h']
    c.save();c.translate(x,y+drop*h);c.scale(.51+drop*.67,1)
    T.blanket(c,0,.065*h,h*1.09)
    c.restore()

def cookie(f):
    eat=f.g.size=='close'
    q=f.u(.12,.54)-.62*f.u(.61,.79) if eat else 0
    unfold=1 if eat else f.u(0,.22)
    pull=1 if eat else f.u(.22,.59)
    retreat=1 if eat else f.u(.55,.95)
    for who,x,d in [('MOTHER',1042,1),('FATHER',1402,-1)]:
        extra={'l':(-.115,-.38)} if d==1 and not eat else {}
        f.on(who,(x,1087),d=d,emo='smile',look=(.75*d,.32),lean=.06*d*(1-retreat),
             reach={**extra,('r' if d==1 else 'l'):(d*((.25 if d==1 else .225)-.14*retreat),(-.385-.23*pull+.27*retreat)*(1 if d==1 else .91))})
    f.on('BABY',(1655,1094),d=-1,emo='happy')
    def wrap(c,r):
        drop=0 if eat else .235*(1-pull)
        if unfold<1:
            # Swing the folded throw from Mum's hands to Dad's waiting hand.
            left=f.s.rigs['MOTHER']['hands']['l']
            right=f.s.rigs['MOTHER']['hands']['r']
            x,y=r['collar'];h=r['h']
            c.save()
            c.translate((left[0]+right[0])*.5*(1-unfold)+x*unfold,
                        right[1]*(1-unfold)+(y+.30*h)*unfold)
            c.scale((right[0]-left[0])*(1-unfold)/576+.66745*h*.00109*unfold,
                    .36*(1-unfold)+h*.00109*unfold)
            T.blanket(c,0,0,1000)
            c.restore()
        else:
            shawl(c,r,drop)
        for who,side in [('MOTHER','r'),('FATHER','l')]:
            M.redraw_arm(c,who,f.s.rigs[who],side)
        if unfold<1:P.LH.grasp(c,'MOTHER',f.s.rigs['MOTHER'],'l')
        if eat:
            M.redraw_arm(c,Y,r,'r')
            held('cookie',m=1.52*(1-.42*f.u(.55,.73)))(c,r)
    f.on(Y,(1222,1095),'asleep',pj=True,face_yaw=.63,mouth=.17*abs(sin(37*f.p)) if eat and f.p>.55 else 0,reach={'r':(.17-.06*q,-.52-.19*q) if eat else (.14,-.36-.16*pull)},after=wrap)
    f.on('IVY',(1494,1110),d=-1,emo='happy',look=(-.7,-.68),spoon=False)
    def dog(c):
        x=1290 if eat else 1337-47*f.u(.09,.77)
        halo(c,x,1110,86,14,'352636',.55)
        c.save();c.translate(x,1104);c.rotate(-.19*f.u(.09,.77) if not eat else -.19)
        P.dog(c,0,-96,.68)
        c.restore()
        for side in (-1,1):oval(c,x+side*27,1104,17,10,'f5d39b',2)
    f.put(1120,dog)
def knot(f,c):
    # Milo leads on screen right, including the insert.
    T.ins_string_knot(c,f.p,f.t)
    q=f.u(.03,.36)-f.u(.43,.82)
    T._arm(c,1330-370*q,-142+665*q,1660,-260,89,'f0c330','ffdbb1')

line(G,'c08_n9',S(door,V(1328,857,1070),cookie,live=open7),
     S(door,V(1250,795,794),cookie,'close',live=open7),
     S(road,V(1200,908,1620),walk,parallax='lamp'),
     ins(knot),
     S(road,V(1200,908,1610),walk,pan=(0,-65,.73),parallax='lamp'),
     cues=['they give','and milo',"there's a knot",'and he takes'])

def threshold(f,c):
    # Keep the push continuous across the cut at “at three”.
    p=1 if f.s.shot.action.endswith('_a2') else f.p
    q=ramp(.35+.65*f.p if p==1 else .35*p)
    c.translate(960,540);c.scale(1+.08*q,1+.08*q);c.translate(-960,-540)
    grad(c,0,0,1920,1080,'101e32','33435a')
    for x in range(0,2000,92):
        rect(c,x,0,11,901,'90a6b2',.035)
    box(c,-20,858,1960,44,'262037',3,3)
    rect(c,0,901,1920,179,'201e31')
    # Peg rail, rain gear and the shoes kicked off beneath.
    box(c,96,466,471,47,'754844',8,4)
    for x,col in [(220,'984450'),(391,'497269')]:
        oval(c,x,490,13,14,'ffc076',3)
        stroke(c,[(x-13,536),(x,491),(x+13,536)],col,9)
        poly(c,[(x+a,521+b) for a,b in [(-18,0),(-80,45),(-94,227),(-56,238),(-47,127),(-61,302),(61,302),(47,127),(56,238),(94,227),(80,45),(18,0)]],col,4)
        stroke(c,[(x,46+521),(x,819)],'392e40',4)
        poly(c,[(x-45,529),(x,608),(x+45,529)],'392d40',3)
        for j in (0,1):
            a=x-38+63*j
            oval(c,a+11,939,51,9,'151527',0)
            box(c,a-32,878,58,54,col,12,4)
            oval(c,a-3,879,27,8,'281f32',3)
            box(c,a-32,904,95,32,col,15,4)
            box(c,a-33,926,98,12,'ceaa8b',5,3)
    stroke(c,[(520,592),(520,605),(535,613),(550,602),(550,930)],'d19c63',10)
    poly(c,[(510,646),(589,646),(550,918)],'c58839',4)
    box(c,518,714,63,15,'8b4733',3,2)
    # Wall light and a framed summer snapshot.
    halo(c,1520,307,337,323,'ffb35d',.53)
    box(c,1480,289,80,79,'673d36',10,4)
    oval(c,1520,310,42,29,'fff5cd',3)
    poly(c,[(1441,312),(1475,205),(1565,205),(1599,312)],'ffc16b',4)
    halo(c,1520,306,139,95,'ffdb83',.56)
    c.save();c.translate(-45,0)
    box(c,1651,250,154,183,'864f37',6,5)
    box(c,1663,262,130,159,'ffdeac',3,2)
    rect(c,1672,271,112,135,'d69880')
    oval(c,1742,306,21,21,'fff0ab',0)
    for a,b,col in [(1708,343,'475b48'),(1751,359,'9d4048')]:
        oval(c,a,b+34,29,405-b-34,col,0)
        oval(c,a,b,22,24,'482f38',0)
        oval(c,a,b+7,17,16,'f5bb82',0)
    c.restore()
    box(c,630,35,660,881,'14152a',11,6)
    box(c,650,55,620,847,'755043',5,5)
    # Same three word onsets as audio_cfg.beats, even across the cut.
    span=f.word('door')-f.word('three')
    p=0
    beats=[-f.word(w)/span for w in ('knocked','door','three')]
    dx=sum(7*sin(pi*ramp(p,a,a+.37)) for a in beats)
    c.save();c.translate(dx,0)
    box(c,682,87,556,816,'362335',5,5)
    box(c,690,94,540,799,'603c40',4,5)
    for x in (737,978):
        for y,h in ((141,371),(570,278)):
            box(c,x,y,205,h,'382736',6,5)
            box(c,x+11,y+13,183,h-24,'55333a',5,3)
    oval(c,1177,543,29,29,'cb8748',5)
    oval(c,1169,533,11,7,'ffe394',0)
    c.restore()
    box(c,1320,428,83,37,'905339',6,4)
    c.save();c.translate(1361,448);c.rotate(sum(.52*sin(2*pi*ramp(p,a,a+.94)) for a in beats))
    for j in (-1,1):
        c.save();c.rotate(.28*j)
        stroke(c,[(0,25),(0,110),(14,110)],'e8b461',11)
        oval(c,0,24,18,19,'ffca72',4)
        oval(c,0,24,10,11,'613d38',0)
        c.restore()
    c.restore()
    oval(c,1361,446,10,10,'ffc67b',2)
    poly(c,[(688,898),(1234,898),(1380,1080),(532,1080)],'ffc879',0,.32)
    rect(c,688,889,546,16,'ffe5a2')
    halo(c,960,906,403,66,'ffb65b',.52)
    for side in (-1,1):
        x=960+side*76
        poly(c,[(x-35,900),(x+35,900),(x+51+side*28,1080),(x-51+side*28,1080)],'231c32',0,.63)
        oval(c,x,901,44,11,'603d39',0)
        for j in range(5):
            oval(c,x+side*(j*17-32),898+j,11-j*.85,10-j,'f1aa77',2)
    for a in beats:
        u=ramp(p,a,a+.79)
        for i in range(26):
            halo(c,702+20*i+12*sin(i+7*u),88+155*u*u*(1+.5*cos(i)),11,9,'fff7df',.74*sin(pi*u))
line(G,'c08_n10',ins(threshold,still=True),ins(threshold,still=True),cues=['at three'])


# B.sprite builds a blink/pose surface once in local coordinates. Its raw rig
# has no world seat and appears for one frame. The composited pupils stay put.
_seated={'c08_n4_a1','c08_n4_a2','c08_n5_a1'}
_pitch={'c08_n4_a3','c08_n4_a4'}
# Interior neighbours are clipped at the sill and translated with the houses.
_windows={'c08_n6_a1','c08_n6_a2','c08_n9_a3','c08_n9_a5'}
WAIVE={
    'SLIDE_NO_STEPS':_windows,
    'POP':_seated|_pitch,
    'SEAT_MISSING':_seated,
    'FEET_OFF_FLOOR':_windows|{'c08_n4_a2'},  # pupils in the separate classroom surface
    'DEPTH_SCALE':_pitch,  # keeper vs fence sprite source resolution
    'CUT_GONE':{'c08_n4_a4'},  # KID5 fence sprite baked on the close angle
    'FACE_COVER':{'c08_n5_a1'},  # KID23 cache coordinates. Ben is in front, face clear.
    # Exact inverse of shared road scroll. Both gaits travel the same pixels.
    'WALK_IN_PLACE':{'c08_n6_a1','c08_n6_a2','c08_n9_a3','c08_n9_a5'},
}
