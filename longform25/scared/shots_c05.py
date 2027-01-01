"""Four quiet nights. Everyone finds a way to look away."""
from sc_kit import *

G=globals()
KT='sc_kitchen:dusk'
H='sc_hall:dusk'
BED='sc_bedroom:night'
GAP=BED+'+gap'
BARR=BED+'+barricaded'
def cut(lid,*shots,cues=()):line(G,'c05_'+lid,*shots,cues=cues)
def empty(f):pass
def close_dialogue(f,who):
    # Keep the same side of the cheek through changes in phrase width.
    from filmkit import core
    import ifnlib as I
    def pin(c):
        speaker=f.s.rigs.pop(who)
        f.s.rigs[who+'_speech']=speaker
        line=f.s.shot.line
        n=core._aligned_visible(line,f.T)[0]
        if f.T<line['t0'] or not n:return
        for words in phrases(f.id,line['text']):
            if n<=len(words):break
            n-=len(words)
        x,y,r=speaker['head']
        tip=c.user_to_device(x-.91*r,y+.52*r)
        TOP.append(lambda canvas:I.bubble(canvas,' '.join(words),n,562,245,tip,6,*core._bubble_size()))
    f.put(2900,pin)

def evening(f):
    def rays(c):
        oval(c,1126,482,35,35,'fff4bc',0)
        halo(c,1126,482,260,194,'ffbb59',.78)
        poly(c,[(1101,449),(1165,504),(394,791),(218,661)],'ffd579',0,.14,False)
    f.put(815,rays)
    f.put(1120,lambda c:halo(c,1055,502,250,228,'ffbb5b',.36))
def sink(f):
    evening(f)
    son(f)

    q=f.u(.52,.85)
    f.on('MOM',(923,896),d=1,motion_yaw=.18,face_yaw=.89-1.8*f.u(.21,.44),emo='cry',lean=.05+.05*q,elbows={'r':(.155,-.48)},reach={'r':(.31,-.63-.035*q),'l':(-.14,-.47)})
def son(f):
    if f.id=='c05_b1':evening(f)
    q=f.u(.29,.83) if f.id=='c05_n2' else 0
    f.on('BEN','door',emo='smile' if .2<q<.6 else 'sad',look=(.8-q,.13+.8*q),
         face_roll=.32*q,lean=.12*q,blink=q,reach={'r':(.18-.04*q,-.55-.11*q)})
def tears(f):
    evening(f)
    close_dialogue(f,'MOM')
    f.on('MOM',(923,896),'cry',-1,look=(-.9,.3),reach={'l':(-.16,-.62)})
cut('n1',S(KT,V(727,569,1120),sink,live=dict(water=lambda f:f.word('off')<0),transition='in',pan=(0,14,.95)))
cut('b1',S(KT,V(463,535,481),son))
cut('o1',S(KT,V(849,545,479),tears,pan=(0,0,.93)))
cut('n2',S(KT,V(421,547,589),son))
def wipe(c,r):
    x,y=r['hands']['l']
    x-=5
    poly(c,[(x-10,y-6),(x+46,y-6),(x+47,y+47),(x+21,y+36),(x-4,y+46)],'f7f2eb',2)
    import la_hands
    for hand in 'lr':la_hands.grasp(c,'MAYOR',r,hand)
def official(f):
    if f.id=='c05_y1':close_dialogue(f,'MAYOR')
    if f.s.shot.action in ('c05_n3_a3','c05_n3_a4'):
        q=f.u(.22,.93) if f.s.shot.action.endswith('a3') else 1
        press=0 if q<1 or f.s.shot.action.endswith('a3') else f.u(.08,.76)
        def fold(c,r):
            import la_hands
            x,y=r['hands']['l'][:2]
            h=r['h']
            w=.145*h
            box(c,x-5,y-12,w+5,31,'fff9ea',2,2)
            a=x+w
            b=a+w*cos(pi*q)
            poly(c,[(a,y-12),(b,y-12-6*sin(pi*q)),(b,y+19-6*sin(pi*q)),(a,y+19)],
                 'fff9ea' if q<.5 else 'eee3cc',2)
            for hand in 'lr':la_hands.grasp(c,'MAYOR',r,hand)
        f.on('MAYOR','stage',d=-1,emo='happy',motion_yaw=0,arms_front=True,elbows={'r':(.157,-.57),'l':(-.19,-.48)},look=(-.7,.3),
             reach={'l':(-.145,-.652),'r':(.049*cos(pi*q)-.025+.04*press,-.652-.027*sin(pi*q))},after=fold)
        return
    u=.032*sin(5*pi*f.p)
    f.on('MAYOR','stage',d=-1,emo='happy' if f.id=='c05_n3' else 'smile',look=(-.7,.43),
         reach={'l':(-.09,-.56),'r':(.063+u,-.56+u)},after=wipe)
def audience(f):
    official(f)
    if f.g.view[2]>1920/540 or f.s.shot.action=='c05_n3_a2':return
    seat=C.A.on_seat(SL,H,'r3L1','MOM',1)
    f.put(1241,lambda c:M.draw(c,'sit','MOM',t=f.t,**seat,over=dict(emo='cry',look=(.4,.9),motion_yaw=.27,face_yaw=.32,reach={'r':(.17,-.60)})))
def enter(f):
    audience(f)
    # Reverse across the aisle, the back of his head in the near plane.
    def near(c):
        P.person(c,'BEN',238+123*f.u(0,.26),2300,f.t,1,4.02,view='back',lean=.06)
    f.put(1560,near)
# C.audience cycles its 40 people over 44 chairs. Keep unique faces in
# the reverse views. Two similar to Mom and two too short for these seats
# are left out. Keep a lane open in front of the door.
RESERVED={'r3L0','r3L1','r0L2','r0L3','r0L4','r0L5','r1L2','r1L3'}
GUESTS=[P.TOWN[(11*i+4)%40] for i in range(40) if (11*i+4)%40 not in (1,10,17,37)]
def rows(f,o):
    cast=iter(GUESTS)
    for i,(key,(x,y,h)) in enumerate(C.chairs['sc_hall'].items()):
        who=next(cast) if key not in RESERVED else None
        def row(c,i=i,key=key,x=x,y=y,h=h,who=who):
            m=C.ppm(y)
            l,t,r,b=c.clip_extents()
            if not (l-.82*m<x<r+.82*m and t<y+.11*m and b>y-1.82*m):return
            d=1 if x<1200 else -1
            C.chair(c,x,y,h,d)
            if who is None:return
            wave=f.s.shot.action=='c05_n3_a2'
            away=f.u(.10+.54*(x-400)/2000,.35+.54*(x-400)/2000) if wave else clamp(o['lean']*2.2-x/2100)
            down=clamp(o['shoes']*1.85-.79*(i%7)/6)
            seat=C.A.on_seat(SL,H,key,who,d)
            height=K.height(who,seat['scale'])
            lift=y-seat['seat'][1]-M.seat_top(who)*height
            if lift>=.09*height:
                box(c,x+d*.2*height-.116*height,y-lift,.232*height,lift,'744335',5,3)
            outfit={'TOWN19':{'top':'825383'},'TOWN28':{'top':'7c9773'}}.get(who)
            turned=f.id=='c05_b2'
            M.draw(c,'sit',who,x,y,f.t+.19*i,**seat,outfit=outfit,wear=None,
                   over=dict(lean=(-.12+.52*away) if wave else d*(.06-.29*away+.24*down),
                   face_yaw=-.83 if wave else (.75*d if turned else d*.54),face_roll=.22*away if wave else d*down*.31,
                   look=(-.9,.1) if wave else (.53*d*(1-down),-.2+down*1.2),emo='shame' if down>.42 else 'surprise' if away>.32 else 'neutral'))
        f.put(y,row)

def hall(v,fn=audience,lean=1,shoes=0,door=1,**kw):
    def stage(f):
        # C draws every chair even behind the mayor's close-up. Cull the wings.
        f._live=True
        if v[2]>=540:
            val=lambda a:a(f) if callable(a) else a
            options=dict(door=val(door),lean=val(lean),shoes=val(shoes))
            def plate(c):
                C.backdrop(c,'hall',True)
                C.hall(c,True,'',f.t,options)
            f.put(12,plate)
            rows(f,options)
            if f.id in ('c05_n3','c05_b2'): lectern(f)
        fn(f)
    return S(H,V(*v),stage,**kw)
def podium(f):
    official(f)
    lectern(f)
    f.put(1470,lambda c:backs(c,644,1170,325,f.p))
def lectern(f):
    def dais(c):
        box(c,1113,621,174,133,'743728',7,3)
        box(c,1125,634,150,109,'9d5131',4,2)
        box(c,1104,612,192,17,'d18b54',4,2)
        oval(c,1200,666,23,23,'e1ac62',2)
        stroke(c,[(1121,613),(1121,568),(1142,550)],'352733',5)
        poly(c,[(1136,550),(1148,542),(1165,558),(1136,568)],'ba7841',2)
        halo(c,1150,567,60,64,'ffdf78',.54)
    f.put(730,dais)
def backs(c,y,mid,w,p):
    # Stagger the crowns across three receding rows at the foot of frame.
    for j in range(3):
        h=w*(.036+.023*j)
        for i in range(-14,15):
            x=mid+(i+.5*(j%2))*1.87*h
            a=y+(j*.068+.018*sin(7*i+j)+.004*sin(6*p+i))*w
            if abs(x-mid)>w*.62:continue
            col=('3a2932','674039','ac6443','372638','875646','c39165')[(i*5+j*3)%6]
            oval(c,x,a,h,1.17*h,col,1.7)
            if (i+j)%4==0:oval(c,x-.4*h,a-h,.46*h,.39*h,col,1.3)
            stroke(c,[(x-.56*h,a-.73*h),(x-.28*h,a-.9*h)],'ffdba3',h*.1,.27)
cut('n3',hall((1130,752,2090),lean=0,door=0,pan=(-260,0,1)),
    hall((1200,814,2220),enter,lean=lambda f:f.u(.2,.89),door=1,pan=(90,24,.96)),
    hall((1180,576,399),podium,push=1.08),hall((1170,578,301),podium,push=1.04),cues=['when you','only','he\'s got'])
cut('y1',hall((1159,571,298),podium,pan=(0,8,.93)))
cut('n4',hall((1848,839,928),shoes=lambda f:f.u(),pan=(-131,29,.98)),
    hall((649,933,886),shoes=.68,pan=(14,-26,1.13)),hall((1645,916,970),shoes=lambda f:.65+.35*f.u(),pan=(240,60,.92)),cues=['your mom','and everybody'])
def promise(f):
    official(f)
    f.on('BEN',(1320,945),emo='sad',d=-1,look=(-.56,.73),face_roll=.11)
cut('b2',hall((1200,741,1140),promise,shoes=1,pan=(0,0,1.02)))

def shove(f):
    # The two pieces of furniture are separate foreground plates. Bring the
    # entire piece along with the hand, keeping his shoes on the floor.
    from filmkit.lib import plates
    fronts,near=plates(f.s.stage)
    bed=f.s.stage.endswith('+movingbed')
    q=f.u(.13,.83)
    c=f.s.c
    y=934 if bed else 830
    x=1105 if bed else 1360
    def move_piece(c):
        for depth,item in fronts:
            if not item:continue
            surface,X,Y=item
            c.set_source_surface(surface,X+(dx if depth==y else 0),Y);c.paint()
        if near:
            c.set_source_surface(*near);c.paint()
    c.push_group()
    contact=.15+.115*q
    level=-.37 if bed else -.56
    PUSH(f,'BEN',x,y,view='side',lean=.13+.27*q,root_y=.10 if bed else .035,look=(1,.21),
         reach={'r':(contact,level),'l':(contact-.01,level+.072)})
    f.s.q.flush()
    boy=c.pop_group()
    rig=f.s.rigs['BEN']
    # Brace shoulder against the post, palms on the near face of the wood.
    dx=rig['hands']['r'][0]+.023*rig['h']-(1263 if bed else 1496)
    move_piece(c)
    c.set_source(boy);c.paint()
    f._live=True
def nail(f,c):
    wood(c)
    for y in (115,478,841):
        box(c,-60,y,2060,324,'ba7951',24,14)
        for j in range(3):stroke(c,[(0,y+54+j*87),(1520,y+78+j*85)],'93523c',11)
        for x in (260,1690):oval(c,x,y+162,47,47,'a5a6ab',10)
    q=f.u(.13,.44)-.72*f.u(.49,.96)
    x=1300-433*q
    stroke(c,[(875,642),(875,490+95*f.u(.34,.44))],'3c3642',39)
    oval(c,875,490+95*f.u(.34,.44),52,21,'ded9ca',8)
    with T.at(c,x,270+206*q,1,-.58*(1-q)):
        box(c,-47,3,94,913,'efa752',27,12)
        box(c,-151,-102,308,194,'555365',32,12)
        box(c,-115,73,222,42,'aaa9b4',9,8)
        arm(c,970,866,0,436,'2879dc',205)
        palm(c,0,436,7.5,skin='BEN')
def peek(f):
    f.live(peek=(.76+.24*f.u(0,.62),lambda c,x,y,k:P.person(c,'MILO',x,y,f.t,-1,k,emo='sad')))
cut('n5',S(BED+'+wardrobe',V(1503,615,984),shove,pan=(75,0,.98)),
    S(BED+'+movingbed',V(1305,694,1081),shove,tilt=12),ins(nail),
    S(GAP,V(1650,630,499),peek,push=1.08),cues=['you put','you nail','and then'])
def argument(f):
    q=f.u(.45,.82)
    f.on('BEN',(1450,1024),emo='angry',look=(.75,.61),lean=.12*q,reach={'r':(.18+.045*q,-.38-.055*q)})
    f.on('MILO',(1810,1024),d=-1,emo='shame',look=(0,1),face_roll=-.28,
         string=False,torch=False,reach={'l':(-.19,-.53),'r':(.14,-.38)},after=held('torch','r',rot=1.2,on=0))
    def thread(c):
        left,right=f.s.rigs['BEN'],f.s.rigs['MILO']
        T.string(c,*left['hands']['r'],*right['hands']['l'],6,36-27*q)
        import la_hands
        la_hands.grasp(c,'BEN',left,'r')
        la_hands.grasp(c,'MILO',right,'l')
    f.put(1025,thread)
def little(f):
    f.on('MILO',(1736,1024),d=-1,emo='shame',look=(.05,1),face_roll=-.29,
         string=False,torch=False,reach={'l':(-.19,-.53),'r':(.14,-.38)},after=held('torch','r',rot=1.2,on=0))
    def shoulder(c):
        r=f.s.rigs['MILO']
        x,y=r['hands']['l']
        if f.id=='c05_m1':T.string(c,1360,791,x,y,6,28)
        P.person(c,'BEN',1422,1210,f.t,1,2.01,view='back',lean=.09)
    f.put(1190,shoulder)
def shame(f):
    f.on('BEN',(1450,1024),emo='angry' if f.id!='c05_b4' and f.p>.6 else 'cry',
         look=(.85,.4),lean=.08,reach={'r':(.19+.1*f.u(),-.59)})
def snip(f,c):
    contact=f.p-f.word('cut')/f.s.length
    # Let the ends recoil on “cut” and settle during the quiet tail.
    release=min(1,max(0,(f.p-contact)/max(.01,(1-contact)*.64)))
    phase=f.p if f.p<=contact else contact+(1-contact)*(1-(1-release)**2)
    T.ins_scissors(c,phase,f.t,snip=contact,hands=True)
cut('b3',S(GAP,V(1498,582,462),argument,whip=V(1626,690,890),pan=(0,0,.9)))
cut('m1',S(GAP,V(1675,731,458),little,still=True))
cut('n6',S(GAP,V(1496,607,580),shame),ins(snip,still=True),cues=['you take'])
cut('b4',S(GAP,V(1529,585,488),shame,push=1.06))
def near_jamb(c):
    box(c,-87,-600,208,2500,'2b253d',12,6)
    box(c,95,-600,35,2500,'704354',9,6)

def corridor(c):
    # Reverse from the barricade into the passage. Reuse the exact bedroom
    # visible behind Milo in the crack, including his night lamp.
    grad(c,0,0,2400,934,'303454','756379')
    box(c,0,788,2400,150,'473e55',0,3)
    for x in range(0,2400,113):
        box(c,x,802,102,120,'594961',6,3)
    box(c,0,920,2400,17,'332e44',0,3)
    grad(c,0,934,2400,416,'56455a','33283e')
    for y in (965,1016,1092,1195):
        stroke(c,[(0,y),(2400,y)],'3f354e',4)
    box(c,1050,1002,1502,86,'754355',17,3)
    for y in (1012,1077):stroke(c,[(1055,y),(2400,y)],'c47f63',5)
    cam=B.cam_of(GAP)
    with cam.on():
        B.P.frame_pic(c,1.38,1.52,4.12,.79,.52,'landscape')
        B.P.frame_pic(c,2.33,1.65,4.12,.55,.42,'landscape',3)
        B.P.plant_floor(c,.71,4.14,1.12,4,'a57166')
    x,y=cam.pt(B.DOOR,0,B.BWALL)
    k=1.37
    w=k*.47*cam.pz(B.BWALL)
    h=k*2.1*cam.pz(B.BWALL)
    box(c,2130-w-21,932-h-25,2*w+42,h+24,'a87a71',6,6)
    with T.at(c,2130,934,k):
        c.translate(-x,-y)
        B.milo_in(c,cam,'night')
    poly(c,[(2130-w,934),(2130+w,934),(2400,1190),(1420,1190)],'ffc769',0,.19,False)
    halo(c,2160,791,311,290,'ffb94d',.27)

def leave(f):
    f.put(982,corridor)
    light=1-f.u(.79,.86)
    def shade(c):
        c.set_source_rgba(.045,.036,.11,.38+.16*(1-light));c.paint()
    f.put(983,shade)
    def tools(c,r):
        held('torch','r',on=light,rot=.79)(c,r)
        held('half_string','l',d=-1)(c,r)
        x,y=r['hands']['r']
        halo(c,x+38,y+33,71,65,'fff4a3',.7*light)
        halo(c,x+138,936,109,21,'ffdf85',.65*light)
    f.walk('MILO',1350,2140,934,z=1005,speed=TFOR('MILO',790,K.height('MILO',f.k(934)))/(.94*f.s.length),
           torch=False,string=False,emo='sad',look=(.3,.91),after=tools,reach={'r':(.18,-.45)})
cut('n7',ins(lambda f,c:T.ins_string_finger(c,f.p,f.t)),S(GAP,V(1400,786,1040),leave,pan=(586,-28,.88)),cues=['and he goes'])
def lamps(f):
    def draw(c):
        y=342 if f.id=='c05_n10' else 467-125*f.u()
        pts=[(x,y+62*sin(pi*x/2400)) for x in range(0,2401,100)]
        stroke(c,pts,'37283a',7)
        for x,Y in pts[1::2]:A.lantern(c,x,Y,.78,True)
    if f.id!='c05_n10':f.put(1160,draw)
    if f.id=='c05_n10':
        for i,(x,y) in enumerate([(520,1070),(855,1150),(1140,1040),(1490,1130)]):
            f.walk(GUESTS[8+i],x,x+570,y,emo='happy',look=(.8,-.3),speed=.91+.06*i)
        def boards(c):
            for y in (370,1190):
                box(c,100,y,2300,223,'543338',10,5)
                stroke(c,[(380,y+145),(2080,y+135)],'81504a',11)
                for x in (650,1710):oval(c,x,y+112,21,21,'bcaaa0',5)
        f.put(1520,boards)
        return
    CROWD(f,[(810,1100),(1120,1150),(1450,1070),(1710,1153)],'HAPPY',(1190,370))
def awake(f):
    def lie(c):
        b=B.bed_pose(BARR)
        b['seat']=(b['seat'][0],b['seat'][1]+41)
        x,y=M.seated_at('lie','BEN',*b['seat'],1,b['scale'])
        oval(c,x,y-19,216,31,'3a2132',0,.45)
        with P.open_collar(True):
            M.draw(c,'lie','BEN',t=f.t,**b,over=dict(pj=True),outfit=dict(costume='plain',top='9cc3ef'),
                   wear=dict(pants='9cc3ef',shoes='f8d0aa'))
        # Drape over knees and toes in front of the mattress.
        a=700+3*sin(4*f.t)
        poly(c,[(1360,a),(1440,a-7),(1540,720),(1615,728),(1634,787),(1660,866),(1360,866)],'a06a45',3)
        for i in range(4):
            X=1370+i*67
            poly(c,[(X,a+8+i*7),(X+48,a+8+i*7),(X+72,861),(X+20,861)],('9c4941','c4a681')[i%2],2)
        poly(c,[(1341,a),(1374,a-5),(1395,865),(1357,869)],'e5c9b2',3)
    f.put(967,lie)
cut('n8',ins(lambda f,c:T.ins_calendar(c,f.p,f.t,day=int(f.word('second')>=0))),
    ins(lambda f,c:T.ins_calendar(c,f.p,f.t,day=2+int(f.p>.68))),
    S('sc_street:night',V(1210,726,1610),lamps,live=dict(scroll=1750,curtains=lambda f:1-f.u(),lights=1,front=False),tilt=-46),
    S(BARR,V(1383,747,921),awake,live=dict(party=1),push=1.08),cues=['and by','people','you can'])
def invite(c,x,y,h):
    box(c,x-.11*h,y-.07*h,.22*h,.14*h,'fff4d9',4,3)
    stroke(c,[(x-.1*h,y-.06*h),(x,y+.02*h),(x+.1*h,y-.06*h)],'a73751',3)
    oval(c,x,y+.02*h,.022*h,.022*h,'c83349',1)
def mail(f):
    f.walk(P.TOWN[9],711,2110,1040,speed=.98,emo='scared',look=(.75,-.52),reach={'r':(.18,-.54)},after=held(invite))
    f.put(965,lambda c:[invite(c,x,790,354) for x in (850,1930)])
cut('n9',ins(lambda f,c:T.ins_poster(c,f.p,f.t)),
    S('sc_street',V(1090,757,1360),mail,live=dict(scroll=1080,front=False),pan=(341,0,.99)),
    S('sc_street',V(1390,746,789),empty,live=dict(scroll=1080,front=False),push=1.09),cues=['until','well'])
def outside(f):
    def gap(c):
        c.save();c.rectangle(410,168,1660,1100);c.clip()
        grad(c,410,168,1660,1100,'1b1d32','543346')
        r=P.person(c,'BEN',804,5110,f.t,1,11.65,night=True,emo='sad',look=(.65-.9*f.u(),.41))

        for i,col in enumerate(('ff9054','f8648a','ffe898')):
            x=380+2170*f.u()-365*i
            halo(c,x,813,314,243,col,.63)
            halo(c,x,836,75,93,'ffedc9',.33)
        for y in (-129,159,447,925,1213):
            box(c,310,y,1890,275,'714340',12,12)
            for x in (533,1885):oval(c,x,y+126,30,30,'cdc1af',7)
            stroke(c,[(700,y+78),(1670,y+99)],'9e5b45',10)
        c.restore()
        for x in (335,2040):box(c,x,0,89,1350,'ffcb8a',6,8)
        halo(c,1940,458,860,760,'ffb45b',.29)
    f.put(2100,gap)
cut('n10',S('sc_street:night',V(1160,851,1670),lamps,pan=(206,0,1),live=dict(lights=1,scroll=1700,front=False)),S('sc_street:night',V(988,821,649),outside,live=dict(lights=1,front=False,scroll=1700),still=True,transition='out'),cues=['you stopped'])

# Near reverse holds a cropped head and shoulder on the left through the cut.
WAIVE={'CUT_GONE':{'c05_n3_a2'},'HEAD_EDGE':{'c05_n3_a2'}}
# Milo enters the right edge in the whip. Reverse deliberately crops the
# older boy's near shoulder. The last insert frames just one eye between boards.
WAIVE['HEAD_EDGE'].update({'c05_b3_a1','c05_m1_a1','c05_n10_a2'})
WAIVE['EDGE_CUT']={'c05_m1_a1','c05_n10_a2'}
WAIVE['EDGE_CUT'].add('c05_n3_a2')  # Foreground shoulder fills the left edge.
