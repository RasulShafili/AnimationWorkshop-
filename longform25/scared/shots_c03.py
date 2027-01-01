"""The empty chair. Juno on screen right throughout lunch and the market."""
from sc_kit import *
from filmkit.lib import A as acting

G=globals()
CA='sc_canteen'
ST='sc_street'
FI='sc_fish'
Y,J='BEN','JUNO'
ink='392d40'

def lunch(f):
    beat=f.id[4:]
    second=f.g is arrival
    warn=f.g is warnings
    lone=f.g is alone
    p=f.p
    a=f.u(.24,.74)
    joy=beat=='n5'
    stole=beat in ('j1','n5') or f.g is comet
    b=dict(emo='surprise' if stole or second or beat=='n2' else 'neutral',
           mouth=.15 if stole else 0,face_yaw=.41,look=(.8,0))
    if lone or second:
        h=(1-a if second else sin(pi*p)**2)
        b.update(look=(.16+.7*a if second else .1,.75*(1-a) if second else .7),
                 reach={'r':(.14,-.34-.19*h),'l':(-.14,-.32)},mouth=.28*h)
    if joy:
        a=f.u(.02,.62) if f.g.locked else 0
        b.update(emo='surprise' if a<.25 else 'smile' if a<.72 else 'laughcry',
                 face_roll=.06*(1-a),mouth=.09+.31*a,look=(.5,.42-.48*a))
    if f.g is comet:b.update(look=(.35+.62*a,.61-.68*a),mouth=.13+.24*a)
    f.sit(Y,'far3',over=b,after=held('fry','r',1.8,rot=-.42) if lone and p<.52 else None)
    if lone:
        # The last few pupils huddle by the far wall. Leave his entire row free.
        for i,x in enumerate((882,944,1006)):
            f.on(P.KIDS[6+i],(x,740+12*(i%2)),k=.475+.024*(i%2),
                 emo='scared',look=(.88,.22),face_yaw=.56,lean=-.11,
                 mouth=.13,face_roll=.08*(i%3-1),
                 reach={'r':(.17,-.46-.08*(i%2)),'l':(-.14,-.38-.068*(i%3))})
    if warn:
        # The scrape arrests the lunch queue mid-gesture.
        freeze=0 if lone else f.u(.08,.23) if second else 1
        for i,x in enumerate((744,854,987,1120,1290,1804,1912,2020,2128,2236,2344)):
            if warn and i in (2,3,4):continue
            d=1 if x<1590 else -1
            who=P.KIDS[19+i] if 2<=i<=4 else P.KIDS[i+3]
            f.on(who,(x,739+13*(i%2)),'idle',d,t=.23*i+(1-freeze)*f.t,
                emo='scared' if freeze>.45 else 'smile',mouth=.18+.46*freeze,
                face_yaw=d*(.15+.47*freeze),look=(.84*d,.13),lean=-d*.08*freeze,
                reach={'l':(-.21,-.36-.04*(i%2)),'r':(.21,-.36-.04*(1-i%2))})
    if second:
        def scrape(c):
            q=f.u(.04,.29)
            x=1609+24*sin(pi*q)
            oval(c,x,739,85,17,ink,0,.2)
            box(c,x-56,676,112,77,'bb6156',6,3)
            box(c,x-26,689,52,7,'814645',3)
            for d in (-1,1):
                for i in range(3):
                    stroke(c,[(x+d*63,698+i*14),(x+d*(85+11*i),681+i*26)],ink,4,sin(pi*q))
        f.put(792,scrape)
    if not lone:
        bob=sin(12*pi*p)
        j=dict(emo='smile',face_yaw=-.32,look=(-.65,.24),mouth=0,
               face_roll=.09*bob if beat=='n2' else -.06)
        hook=None
        if beat=='n2':
            j.update(blink=int(warn and p<.64),lean=.04*bob,look=(-.34,.22+.55*f.u(.67,.91)))
        if stole:
            lift=f.u(0,.24) if beat=='j1' else 1-f.u(0,.45) if joy and not f.g.locked else 0
            j.update(reach={'l':(-.18,-.47+.10*(1-a) if f.g is comet else -.47),'r':(.16,-.34-.31*lift)},arms_front=True)
            hook=held('fry','l',2.3,rot=-.6)
        if beat=='j1':
            j.pop('mouth')
            j.update(emo='surprise' if p<.38 else 'confident',face_yaw=-.12,look=(-.68,0))
        f.sit(J,'far4',over=j,after=hook,**(dict(t=f.u(.27,.86),move='sit_down') if second else {}))
    if warn:
        def sign(c,x,y,h):
            box(c,x-51,y-54,102,56,'ffefc1',5,3)
            label(c,'STOP!',x,y-15,29,'b82739')
        for i,(x,y) in enumerate([(987,759),(1120,774),(1290,758)]):
            panic=f.u(.04+.16*i,.42+.16*i)
            wave=sin((5+3*i)*pi*p)
            y=739+13*(i%2)
            f.on(P.KIDS[21+i],(x,y),'idle',emo='scared',fx={'sweat'},
                 face_yaw=.21,motion_yaw=.06,face_roll=.12*panic*wave,look=(.9,0),mouth=.22+.72*panic,
                 after=held(sign) if i==1 else None,
                 reach={'l':(-.21-.08*panic,-.44-.32*panic+.08*panic*wave),
                        'r':(.23+.05*panic,-.52-(.46 if i==1 else .32)*panic-.06*panic*wave)})
    f.live(plate='far3',fries_left=13 if stole else 14,crowd=False)

alone=S(CA,V(1153,683,762),lunch,transition='in',pan=(28,0,1))
arrival=S(CA,V(1516,625,985),lunch,push=1.19)
warnings=S(CA,V(1310,582,894),lunch,pan=(-7,12,1.035))
comet=S(CA,V(1496,637,458),lunch,pan=(-26,-15,1.07))
line(G,'c03_n1',alone,arrival,cues=['somebody'])
line(G,'c03_n2',S(CA,V(1663,611,337),lunch,pan=(-24,-6,1.1)),warnings,cues=['three'])
line(G,'c03_n3',ins(lambda f,c:T.ins_fry(c,f.u(.25,1),f.t,canteen=True)),comet,cues=['of your'])

def spill(f):
    p=f.u(.22,.67)
    def tray(c):
        c.save()
        hit=f.u(.67,.97)
        c.translate(885+42*p,957+187*p*p)
        c.rotate(-.17*sin(pi*p)-.06*sin(pi*hit))
        box(c,-140,-8,280,19,'779c91',8,4)
        oval(c,-24-49*p-124*hit,-16+19*hit,74,13,'fff8ec',3)
        c.save()
        c.translate(98+49*hit,-9+20*hit-36*sin(pi*p)-23*sin(pi*hit))
        c.rotate(1.57*(.48*p+.52*hit))
        box(c,-34,-74,42,74,'d35746',7,3)
        box(c,-37,-77,48,10,'fff5d8',4,2)
        c.restore()
        for i in range(7):
            c.save()
            c.translate(-57+9*i-50*p-(65+31*i)*hit,
                        -35-((30+13*i)*sin(pi*p)+(70+15*(i%3))*sin(pi*hit))+hit*(30+7*(i%4)))
            c.rotate(.4*i+(i-3)*(p+hit))
            box(c,-19,-5,38,10,'ffca49',3,2)
            c.restore()
        c.restore()
    f.on(P.KIDS[15],(885,1160),emo='shock',arms_front=True,
         reach={'l':(-.30-.03*p,-.437-.12*p),'r':(.30+.03*p,-.437-.12*p)})
    f.put(1170,tray)
    f.live(crowd=False,plate='far3',fries_left=13)
    f.sit(Y,'far3',over=dict(emo='surprise',mouth=.1))
def escape(f,c):
    # Exterior reverse. The masonry hides his legs until he clears the sill.
    a=f.u(.02,.34); b=f.u(.33,.6); r=f.u(.58,.88)
    grad(c,0,0,1920,1080,'f3b588','e38d72')
    for i in range(11):
        for j in range(9):box(c,249*j-110*(i%2),102*i,241,96,'f9c8a1',6)
    box(c,210,34,794,735,'ffefe0',12,8)
    # A deep reveal, pendant lights inside, casement swung out to the right.
    box(c,244,68,726,632,'624756',6,6)
    grad(c,279,104,654,580,'31344b','8c6465')
    poly(c,[(244,68),(280,104),(280,684),(244,684)],'a47a68',3)
    for x in (384,799):
        stroke(c,[(x,104),(x,214)],ink,6)
        halo(c,x,236,94,93,'ffdb87',.35)
        oval(c,x,237,23,20,'ffeab3')
        poly(c,[(x-52,233),(x-22,202),(x+22,202),(x+52,233)],'bc6651',4)
    for x in (305,790):
        box(c,x,529,119,93,'a0564f',10,4)
    box(c,279,599,655,35,'d69f76',5,4)
    box(c,201,683,815,52,'fff3de',6,6)
    poly(c,[(970,68),(1213,-12),(1213,798),(970,684)],'fff0cb',7)
    for y in (0,325):
        poly(c,[(991,100+y*.89),(1183,49+y*1.08),(1183,385+y*1.08),(991,366+y*.89)],'88c3c3',5)
    stroke(c,[(1141,116),(1026,309)],'cde9db',19)
    box(c,1172,366,16,95,'76504a',5,4)
    grad(c,1510,0,410,930,'7ecbd5','fff5c2')
    poly(c,[(1280,0),(1566,0),(1566,806),(1280,921)],'bc735e',4)
    for y in range(67,850,99):
        stroke(c,[(1280,y),(1566,y*.87)],'aa5d51',5)
    for x in (1632,1860):
        box(c,x,365,48,561,'855544',9,4)
        for j in range(7):
            oval(c,x+105*sin(j*4),254+129*cos(j*4),132,154,'568962' if j<4 else '84b357',3)
    poly(c,[(1510,830),(1920,785),(1920,931),(1280,931)],'719755',0)
    grad(c,0,921,1920,175,'97c759','56975d')
    for i in range(65):oval(c,i*37%1920,942+i*43%129,14,4,'d7e982',0)
    # The teacher tucks his knees as he lands. Support the rotating silhouette
    # on the lawn even as the lowest point changes from shoes to shoulder.
    for n in range(8):
        x=1540+69*n
        h=148+36*sin(n*4)
        oval(c,x,915-h*.41,94,h*.68,'497b58',3)
        oval(c,x+7,918-h*.56,75,h*.47,'77a558',0)
        oval(c,x+15,913-h*.8,12,12,'ffdb86',2)
    x=574+161*a+510*r
    y=830-148*a+282*b*b-96*sin(pi*a)
    oval(c,x,964,175,24,ink,0,.11+.15*b)
    layer=cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA,None)
    body=cairo.Context(layer)
    body.translate(x,y-177)
    body.rotate(.37*sin(pi*a)+2*pi*r)
    tuck=sin(pi*r)**2
    pose=M.pose('fall_back',f.u(.44,.72),1,'TEACHER')
    ankles={side:(dx-.11*tuck,dy-.16*tuck) for side,(dx,dy) in pose['ankles'].items()}
    if a<1:
        # First shoe clears the lip before the trailing leg comes up.
        ankles['r']=(.11+.13*sin(pi*a),-.04-.31*sin(pi*a))
    P.person(body,'TEACHER',0,177,f.u(.44,.72),1,1.05,'fall_back',
             emo='surprise' if r<1 else 'shame',no_shadow=True,ankles=ankles,
             reach={'l':(-.26,-.54),'r':(.25,-.58)} if b<.7 else {'l':(-.17,-.26+.19*r),'r':(.23,-.31+.16*r)})
    _,top,_,height=layer.ink_extents()
    c.save()
    if a<1:
        c.rectangle(0,0,1920,686)
        if a>.38:c.rectangle(x+24,686,255,190)
        c.clip()
    c.set_source_surface(layer,0,(y-top-height)*b)
    c.paint()
    c.restore()

line(G,'c03_n4',S(CA,V(820,862,1060),spill,shake=.67,tilt=70),
     ins(escape,pan=(60,0,.92),air=True),cues=['a teacher'])
line(G,'c03_j1',S(CA,V(1555,624,569),lunch,pan=(17,9,1.01)))
line(G,'c03_n5',S(CA,V(1496,643,561),lunch),S(CA,V(1392,601,299),lunch,still=True),cues=["it's"])

def friends(f):
    f.live(crowd=False)
    for who,d,seat in [(Y,1,'ben'),(J,-1,'juno')]:
        q=f.u(.06 if d==1 else .19,.59)
        f.sit(who,seat,d=d,over=dict(emo='laugh' if q>.3 else 'smile',
            face_yaw=.51*d,face_roll=-d*.26*q,lean=-.11*d*q,
            mouth=.24+q*(.45+.24*sin(19*f.p+d)),look=(d*.67,-.12),
            reach={'l':(-.17,-.38-.08*q),'r':(.18,-.4-.16*(1-q))}))

def maths(f,c):
    wood(c)
    box(c,236,42,1374,1040,'fffbea',25,5)
    for i in range(8):stroke(c,[(240,160+116*i),(1600,160+116*i)],'c0d2d5',4)
    stroke(c,[(410,46),(410,1080)],'ecadb0',5)
    X,H=1055,128
    for i,(eq,out) in enumerate([('6 × 7 =','48'),('8 × 3 =','21'),('2 + 2 =','5')]):
        y=273+250*i
        label(c,eq,777,y,133,'3c536e')
        label(c,out,1176,y,143,'3c536e')
        for j in range(2):
            t=.18+.24*i+.12*j
            a=f.u(t,t+.083)
            x=1055+231*a
            v=y-145+j*187+(1-2*j)*187*a
            if a:stroke(c,[(1055,y-145+j*187),(x,v)],'d43238',19)
            if a>0:X,H=x,v
            elif f.p>t-.037:
                k=f.u(t-.037,t)
                X+=k*(1055-X);H+=k*(y-145+j*187-H)
    X+=350*f.u(.89,1)
    stroke(c,[(X,H),(X+380,H-221)],'9e2738',46)
    T._arm(c,X+163,H-92,2150,H+170,106,'7f8f4a','ab7350')

def goal(f):
    f.on(J,(698,1005),'kick',t=f.u(.01,.55),emo='confident')
    f.on(Y,(1060,891),'wake',pj=False,d=-1,look=(-.7,.5))
    f.on('GOALKEEPER','keeper','fall_back',d=-1,t=f.u(.51,.98))
    for i in range(7):
        f.on(P.KIDS[18 if i==2 else 10+i],(535+i*106,590+i%2*14),'cheer' if i%2 else 'wave',t=f.t+.27*i)
    f.live(roll=f.u(.25,.71))

def hair(f):
    a=f.u(.42,.62)
    f.sit(Y,'chair',over=dict(crooked_fringe=True,emo='laugh' if a>.8 else 'shame',mouth=.12+.59*a,face_roll=-.24*a,lean=-.1*a,look=(.64,-.16),reach={'l':(-.17,-.42),'r':(.19,-.43-.24*a)}))
    f.on(J,(1674,1010),'laugh' if a else 'idle',d=-1,emo='laugh' if a else 'surprise',
         face_roll=-.16+.46*a,look=(-.81,.02),reach={'l':(-.33,-.65+.09*a),'r':(.17,-.41)})
    f.on('BARBER',(895,1026),emo='smile')
    f.live(hair=0)
line(G,'c03_n6',S('sc_class',V(1414,699,758),friends,pan=(0,22,1.02)),ins(maths),
     S('sc_pitch',V(1048,804,1510),goal,whip=V(1203,744,1520)),
     S('sc_barber',V(1304,669,1290),hair,push=1.09),cues=['juno','she beats','she says'])

def shore(f):
    for who,d,seat in [(Y,1,'ledgeL'),(J,-1,'ledgeR')]:
        q=f.u(.03,.27)-f.u(.45,.66)+.67*(f.u(.66,.78)-f.u(.82,1))
        v=sin(14*pi*f.p+d)
        ache=f.u(.38,.56) if d==1 else 0
        opts=dict(emo='laugh',face_roll=-d*(.38*q+.064*v),lean=d*(.09-.16*q),
                  mouth=.54+.28*v,look=(d*.65,-.2),face_yaw=d*.42,
                  reach={'l':(-.14,-.32-.26*ache),'r':(.17,-.32-.26*ache)},arms_front=True)
        place=acting.on_seat(SL,f.s.stage,seat,who,d)
        x,y=place['seat']
        place['seat']=acting._seat(x+87*d,949,place['seat'].floor)
        opts.update(no_shadow=True, motion_yaw=.05*d,
                    knees={s:(k*.069,-.19) for s,k in zip('lr',(-1,1))},
                    ankles={s:(k*.069+.021*sin(6*pi*f.p+d+2*k),-.043) for s,k in zip('lr',(-1,1))})
        f.s.q.at(acting.seat_y(who,place),f.s._keep(who,
            lambda who=who,place=place,opts=opts:M.draw(f.s.c,'sofa',who,t=f.t,over=opts,**place)))
line(G,'c03_n7',S('sc_lake+ledge',V(1165,847,828),shore,tilt=-24,push=1.12))

def shutters(f):
    a=f.u(.13,.47)
    f.on(J,(1230,1120),d=-1,face_yaw=-.62+1.38*a,look=(-.6+1.35*a,-.21),emo='focused' if a else 'smile')
    f.on(Y,(815,1104),d=1,emo='happy',face_yaw=.62)
    f.live(scroll=2650,curtains=f.u(.42,.71),eyes=True)
def memo(f):
    # Write on the same ball hand throughout the camera move.
    H=500
    a=f.u(.22,.7)
    pts=[(-5*cos(i*pi/20),-3-5*sin(i*pi/20)) for i in range(21)]
    pts+=[(5-i*.5,-3+i*.62) for i in range(1,11)]
    pts=pts[:1+int(30*a)]
    dx,dy=pts[-1]
    dot=f.u(.7,.77)
    dx*=1-dot
    dy+=(7-dy)*dot
    lift=f.u(.79,.99)
    rx,ry=dx+47+49*lift,dy-21-11*lift
    def ink_note(c,r):
        import la_hands
        x,y=r['hands']['l'][:2]
        u,v=r['hands']['r'][:2]
        if len(pts)>1:stroke(c,[(x+i,y+j) for i,j in pts],'282539',2.7)
        if dot==1:oval(c,x,y+7,1.7,1.7,'282539',0)
        tip=(x+dx+49*lift,y+dy-11*lift)
        end=(u+24,v-11)
        stroke(c,[tip,end],'332936',6)
        stroke(c,[(tip[0]+9,tip[1]-4),end],'d95739',5)
        la_hands.grasp(c,J,r,'r')
    f.live(scroll=2650,curtains=1,eyes=True)
    f.on(J,(1210,1120),k=H/K.height(J),look=(-.18,.85),face_roll=.12,
         emo='focused',arms_front=True,after=ink_note,motion_yaw=0,face_yaw=0,
         elbows={'l':(-.167,-.437),'r':(.167,-.45)},
         reach={'l':(-.06,-.544),'r':((rx-30)/H,-.544+ry/H)})
note_shot=S(ST,V(1200,736,600),memo,pan=(0,0,4.6))
note_shot.follow=lambda t,duration:(1198-10*smooth(t/duration),736+112*smooth(min(1,1.55*t/duration)))
line(G,'c03_n8',S(ST,V(1173,781,1070),shutters,pan=(38,0,.94)),
     note_shot,cues=["she's started"])

def market(f):
    pane(f,False)
    q=f.id[4:]
    a=f.u(.28,.68)
    if q in ('j2','b1','j3'):
        h=.44+.56*a if q=='j2' else 1
        hands=B.fish_hands(FI,h)
        H=K.height(P.TOWN[5],f.k(855))
        f.on(P.TOWN[5],'hide',d=-1,fish_apron=True,emo='scared',front=True,
             reach={side:((x-1502)/H,(y-855)/H) for side,(x,y) in zip('lr',hands)})
        f.live(bigfish=h,wave=13*f.u(.47,1) if q=='b1' else 0,crowd=())
    f.on(Y,(808,1166),'wave' if q=='b1' else 'idle',face_yaw=.61,emo='smile' if q!='j3' else 'neutral',
         look=(.68,-.17))
    f.on(J,(1195,1175),d=-1,listen=True,emo='focused',face_roll=-.13*sin(pi*a),
         look=(.8 if q=='j2' and a>.25 else -.8,-.08),face_yaw=.27+.45*a if q=='j2' else -.47)

line(G,'c03_j2',S(FI,V(1375,562,888),market,pan=(12,0,.94)))
line(G,'c03_b1',S(FI,V(1163,717,1255),market,pan=(64,0,1)))
line(G,'c03_j3',S(FI,V(1004,632,927),market,push=1.08))

def pane(f,family):
    close=f.g is uncertain
    def glass(c):
        c.save();c.translate(-7,-176)
        box(c,955,520,521,272,'633e37',8,5)
        c.save();c.rectangle(968,533,495,246);c.clip()
        grad(c,961,520,520,382,'8ccfd4','fff1c4')
        for i in range(5):
            x=965+i*100; y=645+13*(i%3)
            box(c,x,y,95,148,'e49774',4)
            poly(c,[(x-3,y),(x+48,y-36),(x+98,y)],'975751',2)
            for j in (16,57):box(c,x+j,y+15,24,37,'5a6977',2,2)
        rect(c,963,753,520,117,'fff4d9')
        a=1 if close else f.u(.23,.97)
        for n,x in ([('MOTHER',1199),('IVY',1074)] if family else []):
            P.person(c,n,x+475*a,828,TFOR(n,475*a,K.height(n,.69)),1,.69,'walk',spoon=False,emo='scared',face_yaw=-.69,
                     **(dict(daywear=True,outfit=dict(top='ea9243',sleeve='ea9243',costume='sweater'),pants='633e58') if n=='IVY' else {}),
                     reach={'l':(-.27,-.39)} if n=='MOTHER' else {'r':(.27,-.58)})
        rect(c,962,531,508,321,'afecfa',.15)
        c.restore()
        box(c,949,773,531,24,'b87751',4)
        c.restore()
    f.put(795,glass)

def doubt(f):
    close=f.g is uncertain
    pane(f,True)
    f.on(J,(1570,1270),d=-1,listen=True,emo='focused',face_yaw=-.94)
    f.on(Y,(808,1166),emo='sad' if close and f.p>.45 else 'surprise' if close else 'smile',
         mouth=.1*(1-f.u(.1,.6)) if close else .37*abs(sin(10*pi*f.p)),
         look=(.55,.58*f.u(.21,.84) if close else -.07),face_yaw=.42)

uncertain=S(FI,V(788,613,674),doubt,pan=(0,20,.98))
line(G,'c03_n9',S(FI,V(988,592,936),doubt,push=1.11),uncertain,cues=['you hear'])

def bolt(f,c):
    wood(c,'253350','48617b')
    rect(c,1255,0,47,1080,'111b32')
    rect(c,1269,0,10,1080,'ffda8e',1-f.u(.51,.8))
    for x in [280,1307]:
        box(c,x,260,822 if x==280 else 299,546,'233249',38,9)
        for v in [302,759]:
            for u in [x+44,x+(771 if x==280 else 247)]:
                oval(c,u,v,23,23,'849895',4)
                stroke(c,[(u-12,v+6),(u+12,v-6)],ink,7)
    a=f.u(.21,.48)
    box(c,341+352*a,430,832,159,'cd9762',26,9)
    rect(c,359+352*a,449,793,27,'ffe195')
    for x in [807,1339]:box(c,x,364,205,278,'889394',19,9)
    box(c,448+352*a,499,91,211,'ffd087',31,6)
    T._arm(c,478+352*a,682,-131,1237,128,'d59443',T.SK)

def feet(f):
    def bare(c):
        for d in (-1,1):
            a=f.u(.11+.1*d,.65+.16*d)
            x=1184+41*d
            oval(c,x,1041,59,12,'312540',0,a*.38)
            c.save();c.translate(x,1040-44*(1-a))
            box(c,-19,-163,38,152,'f8d0aa',10,3)
            box(c,-26,-184,52,158,'9cc3ef',6,3)
            P.rocket(c,0,-83,.59)
            oval(c,13,-12,34,13,'f8d0aa',3)
            if d==1:
                stroke(c,[(40,-13),(86,0),(210,6),(357,2)],'d93641',5)
                oval(c,36,-11,4,11,'e63845',1)
            c.restore()
    f.put(1500,bare)
line(G,'c03_n10',ins(lambda f,c:T.ins_bell(c,f.p,f.t)),ins(bolt,shake=.47),
     ins(lambda f,c:T.ins_string_tie(c,f.p,f.t)),ins(lambda f,c:T.ins_clock(c,f.p,f.t,'3:00')),
     S('sc_bedroom:night',V(1194,1009,435),feet,tilt=-25),
     cues=['rings','lock','string','three'])

def headphones(c,x):
    c.save();c.translate(x,708)
    halo(c,0,-4,58,69,'ffce70',.59)
    arc=[(31*cos(i*pi/24),-9-44*sin(i*pi/24)) for i in range(25)]
    stroke(c,arc,'392838',13);stroke(c,arc,'fe912e',7)
    for d in [-1,1]:
        oval(c,d*28,4,16,22,'352331',3)
        oval(c,d*31,4,12,18,'ff8121',2)
        oval(c,d*32,1,7,11,'ffb446',0)
    box(c,-54,26,108,8,'efcb9d',2,2)
    c.restore()

# Two registry intervals, one real stride clock. Keep both walkers framed
# by moving the street underneath them at their measured rate of travel.
orchard_plots=(12,8,-1,-2,*A.HOUSES[2:])
gait=WALKNIGHT(d=-1,speed=1,parallax=None)
def orchard(f):
    words=f.s.shot.line['words']
    span=next(t for t,_,w in words if w.lower()=='stop')-words[0][0]
    u=clamp((f.T-words[0][0])/span)
    # Ease the last step into the pause.
    if u>.9:
        v=10*(u-.9)
        u=.9+.1*(v+v*v-v**3)
    progress=TFOR(Y,2770*u,K.height(Y,f.k(1130)),-1)
    scroll=2770*(1-u)
    def backdrop(**_):
        f.live(scroll=scroll,long_walk=True,holes=(-1,-2),street_plots=orchard_plots,eyes=False,lights={12:1},front=False)
        def lake(c):
            x=1330-.19*scroll
            grad(c,0,200,2400,558,'182441','85668c')
            halo(c,x,607,293,269,'fff0c4',.56)
            oval(c,x,607,71,71,'fff6d7')
            for i in range(54):
                oval(c,i*173%2400,394+i*61%296,2,2,'fff7d5')
            for i in range(55):
                h=16+23*sin(i*8)**2
                box(c,45*i,755-h,47,h+5,'333652',1)
                rect(c,45*i+9,763-h,6,9,'ffda98',.75)
            grad(c,0,753,2400,217,'c888a3','594b72')
            halo(c,x,803,186,91,'ffda99',.55)
            for i in range(85):
                y=757+i*1.89
                a=x+(30+i)*sin(i*17)+13*sin(25*u+i)
                stroke(c,[(a,y),(a+23+i*.7,y)],'fff2bb',3+i%4,.72)
        f.put(9,lake)
        def rail(c):
            for i in range(7):
                x=918*i-1.36*scroll
                A.fence(c,x,x+397,1335,174)
        f.put(1510,rail)
        def street(c):
            headphones(c,689-scroll)
            x=1390-scroll
            box(c,x-148,500,296,74,'653942',15,6)
            label(c,'BAKERY',x,555,51,'ffe5a4')
            for a,h in [(850,1),(850+3.4*f.k(1130)*K.PPM,.70)]:
                c.save()
                c.translate(a,1130)
                c.scale(h,h)
                for i in range(4):
                    stroke(c,[(0,0),(178,49),(330,92)],'101329',58+i*9,.14)
                    oval(c,386,107,76+i*4,24+i*3,'101329',0,.15)
                c.restore()
        f.put(955,street)
    def actor(n,at,*args,**opts):
        f.on(n,(850 if n==Y else 850+3.4*f.k(1130)*K.PPM,1130),*args,**opts)
    gait.paint(SimpleNamespace(t=progress,id=f.id,on=actor,live=backdrop,put=f.put))
def walk():
    return S('sc_street:night',V(1280,858,1325),orchard,locked=True)
def window(f):
    f.put(956,lambda c:headphones(c,689))
    f.on(Y,(912,1170),'asleep',pj=True,d=-1,k=f.k(1130))
line(G,'c03_n11',walk(),walk(),S('sc_street:night',V(830,733,580),window,
     live=dict(eyes=False,lights={12:1},holes=(-1,-2),street_plots=orchard_plots),push=1.1,pan=(-27,0,1)),
     cues=['the baker\'s','at number'])
line(G,'c03_n12',KNOCK(12,inset=78,still=True,transition='out'))

# The two walkers stay fixed in the lens. Both step distances are inverted
# from exactly the displacement of the moving road in orchard().
WAIVE={'WALK_IN_PLACE':{'c03_n11_01','c03_n11_02'},
       # Through the glass the pair are on the outdoor pavement, not the stall floor.
       'FEET_OFF_FLOOR':{'c03_n9_01'}}
# Deliberate tilt down from Juno to the pen. Her head exits through the
# upper edge during the push and the question mark fills the final insert.
WAIVE['HEAD_EDGE']={'c03_n8_a2'}
