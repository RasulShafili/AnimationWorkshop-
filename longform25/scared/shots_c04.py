"""The door that opens. What politeness cost."""
from sc_kit import *

G=globals()
D='sc_door:night'
ST='sc_street:night'
CA='sc_canteen'
def empty(f):pass

def bedhead(c,r):
    x,y,h=r['head']
    for d,a,b in [(-1,.57,.96),(-1,.28,1.16),(1,.65,.91)]:
        poly(c,[(x+d*h*(a-.25),y-.66*h),(x+d*h*a,y-h*b),
                (x+d*h*(a+.4),y-h*(b+.07)),(x+d*h*(a+.15),y-h*(b-.12)),
                (x+d*h*(a+.11),y-.56*h)],'261d27',0)
nightwear=dict(night=True,shoes='ffc883')

def sleeping(f):
    q=0
    if f.s.shot.action=='c04_n2_a2':
        q=f.u(.02,.34)-.64*f.u(.37,.76)
    elif f.id=='c04_j1':
        q=.26*(1-f.u(0,.39))
    f.on('BEN',(1280,1095),'asleep',z=1093,emo='smile',reach={'r':(.18+.15*q,-.41-.2*q)})
def door(f):
    sleeping(f)
    def spill(c):
        x,y,h=f.s.rigs['BEN']['head']
        q=f.u(0,.145)
        halo(c,x+h*.94,y,3*h,2.6*h,'ffd380',.58*q)
        halo(c,x+h*.84,y,.65*h,h,'fff5be',.42*q)
    f.put(1094,spill)
    # The porch panel swings towards the right jamb. Reveal her only
    # through the actual gap, including the handle-side hand.
    def through(c):
        c.save()
        c.rectangle(1379,540,314*(1-cos(.49*pi*f.u(0,.145))),614)
        c.clip()
    def call(c):
        from filmkit import core
        import ifnlib as I
        ln=f.s.shot.line
        n=core._aligned_visible(ln,f.T)[0]
        if f.T<ln['t0'] or not n:return
        for words in phrases(f.id,ln['text']):
            if n<=len(words):break
            n-=len(words)
        x,y,r=f.s.rigs['JUNO']['head']
        tip=c.user_to_device(x-.68*r,y-.8*r)
        TOP.append(lambda ctx:I.bubble(ctx,' '.join(words),n,1060,155,tip,6,*core._bubble_size()))
    f.put(2900,call)
    f.put(1095,through)
    f.put(1097,lambda c:c.restore())
    f.on('JUNO','inside',**nightwear,z=1096,d=-1,emo='surprise',look=(-.8,.8*f.u()),lean=-.09-.04*f.u(),reach={'l':(-.23,-.56)})
def glow(c,r):
    x,y=r['torch']
    halo(c,x,y,60,62,'fff6b5',.79)
    poly(c,[(x,y-5),(x+510,1058),(x+457,1118),(x,y+5)],'ffed9c',0,.19,False)
    halo(c,x+475,1090,156,37,'fff4b4',.53)
def brothers(f):
    sleeping(f)
    def loop(c,r):
        glow(c,r)
        x,y=r['hands']['l']
        T.string(c,x,y,474,1080,6,26)
        stroke(c,[(x+20*sin(i*pi/12),y+23-23*cos(i*pi/12)) for i in range(25)],'e03a3a',5)
    f.on('MILO',(450,1095),after=loop,emo='sad',look=(.9,-.35),string=False,
         la=(-.28,-.38-1.26*f.u(.47,.8)),reach={'r':(.205,-.49)})
    f.on('JUNO',(1610,1180),**nightwear,after=bedhead,d=-1,view='back',lean=-.16*f.u(.02,.45))
    f.put(1096,lambda c:T.string(c,474,1080,1255,1084,6,25))
opened=dict(number=12,light=1,open=1,drift=-290)
line(G,'c04_n1',S(ST,V(1200,746,2240),empty,live=dict(scroll=600,mail_eyes=True,eyes=True,front=False),transition='in'),
     S(D,'handle',empty,live=dict(number=12,handle=lambda f:f.u(),light=1)),cues=['but'])
line(G,'c04_j1',S(D,V(1390,755,901),door,dlg=False,live={**opened,'open':lambda f:f.u(0,.145)},push=1.08,tilt=12))
def tired(f):
    f.on('MILO',(450,1095),after=glow,emo='sad',look=(.85,-.52),face_roll=.09)
line(G,'c04_n2',S(D,V(1290,751,480),sleeping,live=opened),
     S(D,V(1330,774,557),sleeping,live=opened,pan=(10,0,1)),
     S(D,V(982,897,1560),brothers,live=opened,pan=(-35,0,.92),tilt=34),cues=['you lift','and behind'])
line(G,'c04_m1',S(D,V(515,850,482),tired,live=opened))
def slipper(f,c):
    q=f.u(.12,.72)
    grad(c,0,0,1920,1080,'302944','a67a75')
    for i in range(17):rect(c,115*i,0,6,920,'584259')
    box(c,731,-60,460,461,'c89b80',18,9)
    box(c,755,-30,412,407,'42385c',10,6)
    oval(c,1040,113,61,61,'fff0c4',0)
    rect(c,947,0,20,380,'cd9777')
    box(c,-45,220,237,772,'8c504b',52,12)
    box(c,-100,662,1320,370,'cc8973',57,14)
    box(c,-48,551,1250,262,'fff0d4',72,11)
    box(c,56,374,434,237,'ffebcb',70,9)
    c.save()
    c.rectangle(0,0,950,669);c.clip()
    dad=P.person(c,'DAD',405+86*q,1100,f.t,1,2.18,emo='surprise',blink=1-f.u(.25,.48),lean=-.24+.18*q,reach={'r':(.27,-.56)})
    c.restore()
    girl=P.person(c,'JUNO',1510+87*q,1104,f.t,-1,2.36,**nightwear,lean=-.19+.26*q,emo='scared',look=(-.9,.56),reach={'l':(-.31,-.46-.07*q)})
    x,y=girl['hands']['l']
    arm(c,688,663,x-41,y+31,'844353',132)
    box(c,x-91,y-146,156,249,'edaa59',65,10)
    box(c,x-85,y-140,138,101,'ffdb91',46,6)
    box(c,x-96,y+28,163,37,'fff0d2',14,4)
    M.redraw_arm(c,'JUNO',girl,'l')
    box(c,-110,548,940+65*q,365,'699b89',94,12)
    for j in range(3):stroke(c,[(623+j*35+65*q,560),(650+j*35+65*q,897)],'aedac2',13)
    halo(c,99,371,550,650,'ffc170',.27)
def street(f):
    f.on('BEN',(717,1130),'asleep')
    f.on('MILO',(575,1145),emo='sad',torch=False,string=False,
         reach={'r':(.296,-.54),'l':(-.15,-.39)},after=held('torch','l',on=0,rot=1.01))
    f.put(1148,lambda c:T.string(c,598,1135,691,1120,5,17))
    def support(c,r):
        x,y=r['hands']['l']
        ppm=r['h']/1.66
        T.cushion(c,x,y-.166*ppm,ppm)
        M.redraw_arm(c,'JUNO',r,'l')
    f.on('JUNO',(1080,1130),**nightwear,d=-1,emo='shame',arms_front=True,
         elbows={'l':(-.035,-.39)},reach={'l':(-.163,-.44)},after=support)
    f.on('DAD',(1350,1125),d=1,face_yaw=-.65,look=(-.8,0),emo='surprise',reach={'r':(.21,-.54)},after=held('lamp'))
def listening(f):
    f.on('JUNO','inside',**nightwear,d=-1,emo='sad',look=(-.85,.47-.43*f.u()),
         lean=-.09+.11*f.u(),reach={'l':(-.23,-.56)},after=bedhead)
line(G,'c04_n3',S(D,V(1530,766,506),listening,live=opened,pan=(0,-25,.91)),ins(slipper),
     S(ST,V(970,909,1200),street,live=dict(front=False,lights={12:1}),pan=(45,0,.96)),cues=['so juno','they stand'])
def witnesses(f):
    planters(f)
    def settling(c):
        for x in (646,748,1019):
            T.puff(c,x,943,99,.53+.47*f.u(0,.46))
    f.put(983,settling)
    for who,x,y in [('JUNO',462,1210),('MILO',629,1190),('DAD',1305,1240)]:
        prop={'JUNO':held('cushion','l'),'DAD':held('lamp'),'MILO':held('torch',on=0,rot=1.19)}[who]
        f.on(who,(x,y),view='back',**(nightwear if who=='JUNO' else {}),torch=False,string=False,lean=.05,after=(lambda c,r,p=prop:(bedhead(c,r),p(c,r))) if who=="JUNO" else prop)
def planters(f):
    for d in (-1,1):
        def pot(c,d=d):
            q=f.u(.04 if d<0 else .21,.78 if d<0 else .96) if f.s.shot.action.endswith('a2') else (0 if f.s.shot.action.endswith('a1') else 1)
            x=850+d*(160+139*q)
            y=765+192*q*q
            c.save();c.translate(x,y);c.rotate(d*q*1.07)
            for i in (-1,0,1):
                stroke(c,[(0,-26),(i*18,-58+8*i*i)],'567443',5)
                oval(c,i*18,-58+8*i*i,11,10,'ea5674',2)
                oval(c,i*18,-58+8*i*i,4,4,'ffd875',0)
            poly(c,[(-24,-35),(24,-35),(15,0),(-15,0)],'ce613e',3)
            box(c,-28,-42,56,12,'ff975b',3,2)
            c.restore()
            for i in range(-6,7):
                a=850+d*299+i*6
                stroke(c,[(a,973),(a+i*2,947+8*sin(i)+12*q)],'77974a',6)
        f.put(978,pot)
def watching(f,c):
    grad(c,0,0,1920,1080,'b88989','ffe4be')
    for x in range(0,2100,260):box(c,x,193,233,690,'f9d4ae',20,6)
    for who,x,k in [('JUNO',417,4.15),('DAD',1493,4.28),('MILO',959,3.64)]:
        h=K.height(who,k)
        P.person(c,who,x,410+.82*h+(370 if who=='MILO' else 0),f.t,1,k,torch=False,string=False,
                 face_yaw=0,motion_yaw=0,emo='sad',mouth=0,look=(0,.56*f.u()),**(nightwear if who=='JUNO' else {}))
def fall(view,a,b,paint=planters,**kw):
    return S('sc_street:sunrise',V(*view),paint,live=dict(front=False,lights=0,eyes=False,sink=lambda f:a+(b-a)*f.u()),**kw)
line(G,'c04_n4',fall((850,672,1280),0,0,push=1.06),
     fall((850,699,934),0,.16,shake=.63,tilt=95),
     ins(watching,push=1.025),
     fall((850,731,1170),.16,.51,shake=.53,parallax="branch",tilt=60,pan=(0,0,.93)),
     fall((850,795,938),.51,1,shake=.34),
     fall((850,920,1250),1,1,witnesses,still=True),
     cues=['it makes','like a','and slowly','the roof','then nothing'])

ROW=[*B.SCHOOL[:5],'DRIVER',*B.SCHOOL[5:7],'BARBER','TEACHER',*B.SCHOOL[7:15]]
def cafe(view,paint,**kw):
    wall=paint is empty or kw.get('whip')
    return S(CA,V(*view),paint,live=dict(mood='flat' if wall else 'none',row=ROW,gone=(14,15,16,17)),**kw)
def lunch(f):
    q=f.u(.02,.82) if f.id=='c04_n5' and f.s.shot.action.endswith('a2') else 1
    saving=f.id=='c04_n5' and f.s.shot.action.endswith('a2')
    pose=dict(emo='smile' if saving else 'sad',look=(.75,-.44),lean=.05*f.u(),
              reach={'r':(.095+.234*q,-.281) if saving else (.17,-.56+.05*f.u())})
    if f.id!='c04_b1':pose['mouth']=0
    f.sit('BEN','far3',over=pose)
    def serve(c):
        if saving:
            rig=f.s.rigs['BEN']
            x,y=rig['hands']['r']
            T.fries(c,x+53,y+7,393)
            M.redraw_arm(c,'BEN',rig,'r')
        else:
            T.fries(c,1598,759,393)
    f.put(1002,serve)
def arrival(f):
    lunch(f)
    def salt(c,r):
        held('phone','l')(c,r)
        x,y,h=r['head']
        for j in range(23):
            a=3.74+.077*j
            d=h*(.81+.14*sin(8*j))
            oval(c,x+d*cos(a),y+d*sin(a),1.9,1.3,'fffaea',0,.68)
    q=f.u(.1,.91) if f.id=='c04_n6' else 0
    options=dict(d=-1,listen=True,emo='sad',look=(-.6,.5+.4*q),
                 reach={'l':(-.18,-.48-.09*q)},after=salt)
    if f.id=='c04_n5':
        f.walk('JUNO',1812,1630,811,speed=.66,**options)
    else:
        f.on('JUNO',(1630,811),**options)
def reserve(f,c):
    grad(c,0,0,1920,1080,'dcad8e','f8e6d7')
    for x in range(-100,2100,312):stroke(c,[(x,0),(x+200,1080)],'d39b7d',6)
    box(c,-60,-88,2040,326,'fff2d3',20,9)
    for y in (389,662,1012):stroke(c,[(0,y),(1920,y)],'d39b7d',6)
    for x in (238,1645):box(c,x,214,85,410,'92523c',14,7)
    box(c,-60,210,2040,66,'bf8053',13,7)
    q=f.u(.21,.8)
    with T.at(c,904-166*q,470+91*q,1):
        oval(c,112,342,513,113,'713e34',0,.24)
        for x,y in [(-246,318),(246,318),(-122,421),(441,421)]:
            oval(c,x,y,55,14,'663532',0,.5)
            box(c,x-22,-235 if y==318 else 131,44,553 if y==318 else 290,'874232',10,7)
        box(c,-297,-275,594,215,'a63e36',37,9)
        box(c,-285,-265,570,174,'da6651',30,6)
        stroke(c,[(-238,-240),(232,-240)],'ffab76',10)
        poly(c,[(-289,38),(280,38),(491,160),(491,212),(-163,212),(-289,88)],'903f34',8)
        poly(c,[(-289,38),(280,38),(491,160),(-163,160)],'e57956',8)
        stroke(c,[(-147,181),(467,181)],'ce5342',16)
        arm(c,-1100,166,-220,-238,'2879dc',155)
        palm(c,-220,-238,5.3,skin='BEN')
line(G,'c04_n5',ins(reserve),cafe((1520,687,804),lunch,pan=(56,5,1)),cafe((1540,628,750),arrival,tilt=-34),cues=['you save her','she comes'])
line(G,'c04_b1',cafe((1343,579,447),arrival))
def slide(f,c):
    grad(c,0,0,1920,1080,'fffae6','edcda6')
    box(c,-22,-62,2020,161,'bd7755',12,6)
    T.fries(c,1350,54,2600)
    x=1780-850*f.u(.04,.58)
    box(c,x-424,328,855,487,'65373a',80,6)
    box(c,x-427,290,854,488,'282230',78,10)
    box(c,x-374,322,748,416,'436061',44,4)
    oval(c,x,530,111,111,'fffbda',6)
    poly(c,[(x-32,461),(x+67,530),(x-32,599)],'315044',2)
    h=x+407-408*f.u(.65,.86)+255*f.u(.9,1)
    arm(c,2110,154,h,511,'809349',166)
    palm(c,h,511,5.8,skin='JUNO')
line(G,'c04_n6',cafe((1670,547,371),arrival,push=1.06),ins(slide,push=1.08),cues=['then'])
def reaction(f):
    up=f.u(.03,.34) if f.id=='c04_n8' else 0
    step=2 if f.id=='c04_n8' else int(f.p>.36)+int(f.p>.71)
    f.sit('BEN','far3',over=dict(emo=('smile','sad','surprise')[step],look=(.35-up,.95-1.35*up),mouth=.12*step,lean=.04-.08*f.u(),face_roll=-.08*up+.12*(1-f.u())))
    f.put(923,lambda c:halo(c,1440,708,144,166,'89ffca',.34))
    if f.id=='c04_n7':f.put(967,lambda c:halo(c,1420,582,263,221,'6ad9ef',.32*f.u()))
def movie(f,c):
    grad(c,0,0,1920,1080,'fffae6','edcda6')
    box(c,-22,-62,2020,161,'bd7755',12,6)
    T.fries(c,1350,54,2600)
    q=f.u(.02,.94)
    with T.at(c,930+55*q,533+18*q,.505+.666*q):
        c.translate(-960,-540)
        T.ins_phone_video(c,.025*f.p,f.t,table=True)
    if f.p<.27:
        h=1185+1100*f.u(0,.27)
        arm(c,2110,154,h,511,'809349',166)
        palm(c,h,511,5.8,skin='JUNO')

def memory(f):
    # Cut to the same eyes on every impact. All three contacts share the video clock.
    # The three cuts to the seated rig are intentional POPs.
    # Preserve the contact frame before cutting to the blink.
    p=f.p
    first=p-f.word('knocks')/f.s.length
    marks=(.0,first,first+.22,first+.44,1.)
    values=(.025,.3,.6,.9,1.)
    i=sum(p>=a for a in marks[1:4])
    u=values[i]+(values[i+1]-values[i])*(p-marks[i])/(marks[i+1]-marks[i])
    dist=abs(p-marks[i]-.065)
    if i and dist<.045:
        f.sit('BEN','far3',over=dict(emo='surprise',look=(.29,.9),blink=1-ramp(dist,.003,.034)))
        f.put(966,lambda c:halo(c,1440,708,144,166,'89ffca',.34))
    else:
        def film(c):
            c.save();c.identity_matrix()
            grad(c,0,0,1920,1080,'fffae6','edcda6')
            T.ins_phone_video(c,u,f.t,table=True)
            c.restore()
        f.put(3000,film)
line(G,'c04_n7',ins(movie),cafe((1421,594,345),reaction,push=1.09),cafe((1421,590,357),memory),cues=['you think','and then'])
line(G,'c04_n8',cafe((1421,615,419),reaction,whip=V(981,568,832)),
     cafe((349,555,580),empty,pan=(415,0,.96)),cafe((720,593,1420),empty,pan=(-4,0,.87)),cues=['and now','the whole'])
def driver(f):
    from filmkit.lib import A as acting
    seat=acting.on_seat(SL,f.s.stage,'driver','DRIVER',1)
    x,y=M.seated_at('sit','DRIVER',*seat['seat'],1,seat['scale'])
    shake=5*sin(37*f.p)
    (a,b),(u,v)=B.wheel_hands()
    pose=M.pose('sit',f.t,1,'DRIVER')
    pose.update(lean=.12)
    p=acting.touch(pose,'DRIVER',x,y,seat['scale'],r=(a,b+shake),l=(u,v+shake))
    f.sit('DRIVER','driver','sit',1,over=dict(emo='scared',lean=.12,fx={'sweat'},reach=p['reach']))
def net(f):
    from filmkit.lib import A as acting
    x,y=f.s.xy('keeper')
    q=f.u(.02,.75)
    p=acting.touch(M.pose('idle',f.t,1,'GOALKEEPER'),'GOALKEEPER',x,y,f.k(y),r=B.net_hand(f.s.stage,q))
    f.on('GOALKEEPER','keeper',emo='scared',reach=p['reach'])
    f.on('BEN','ben',d=-1,emo='happy')
    f.live(lift=q,roll=f.u())
def run(f):
    f.walk('DENTIST',1200,2400,978,'run',emo='scared',after=held('megaphone'))
def alone(f):f.sit('BEN','far3',over=dict(emo='sad',mouth=0,look=(0,.9)))

# Three fast reverse angles inside one beat. Separate timeline entries would
# borrow three seconds of Mom's kitchen scene under the minimum cut length.
flashes=[
    REPLAY(S('sc_bus+driver','medium',driver),V(1107,630,962),paint=driver),
    REPLAY(S('sc_pitch+behind','wide',net),V(1040,793,1600),paint=net),
    REPLAY(S('sc_street','wide',run,live=dict(front=False,eyes=False)),V(1460,798,1120),paint=run)]
def replay(f,c):
    from filmkit import core
    from filmkit.lib import Scene
    from dataclasses import replace
    k=min(2,int(3*f.p))
    g=flashes[k]
    p=3*f.p-k
    x,y,z=g.view
    c.save()
    c.translate(960,540)
    z*=1+.06*smooth(p)
    c.scale(z,z)
    c.translate(-x,-y)
    c.set_source_surface(core.background(g.stage,'medium',g.view[2]));c.paint()
    shot=replace(f.s.shot,stage=g.stage,camera=g.view)
    scene=Scene(c,shot,p*f.s.length/3,f.T,{})
    view=F(scene,g)
    view.p=p
    g.paint(view)
    view.live()
    scene.flush()
    c.restore()
line(G,'c04_n9',ins(replay,mem=True,still=True),
     S('sc_canteen+high',V(1460,627,1780),alone,live=dict(mood='none',plate='far4'),pan=(0,-30,1.12),transition='out'),
     cues=['they were'])

# The wall uses B.sprite. QA records the one-time drawing of each blink
# on its own surface as a person at sprite coordinates. The pupils stay put.
# The three replay angles are internal cuts on three separate floors.
# The green CCTV time sits in the screen corner above a lamp, not on the lamp.
WAIVE={
    'POP':{'c04_n8_a1','c04_n8_a2','c04_n8_a3','c04_n9_a1','c04_n7_a3'},
    'FEET_OFF_FLOOR':{'c04_n8_a1','c04_n8_a2','c04_n8_a3','c04_n9_a1'},
    'TEXT_OUT':{'c04_n7_a1','c04_n7_a3'},
}
# His head crosses the edge for two frames during the whip to the wall.
WAIVE['HEAD_EDGE']={'c04_n8_a1'}
# The replay's container is an insert. Its default living-room lamp is
# absent from the dentist's actual street plate.
WAIVE['ON_PROP']={'c04_n9_a1'}
# f9887 and f9995: red bun and striped tee vs moustache, cap and buttoned uniform.
WAIVE['LOOKALIKE']={'c04_n8_a2','c04_n8_a3'}
