"""Friday. The answer, the roll call and the reflection."""
from dy_kit import *
G=globals()
room='dy_room9+last'
back='dy_room9_back+last'
row='dy_room9_close+last'
tower='dy_tower_in'
front='dy_front+motion'
clock=dict(clock=(2,55),crane=.93)
board=dict(**clock,desks=False)
def cut(key,*shots,cues=()):
    groups={'b1':(3,4,3,2,3),'b2':(4,),'b3':(3,3,3,3,5),'c1':(4,5),'c2':(2,4)}
    if key in groups:
        for g in shots:g.bubble_groups=groups[key]
    if key in ('b1','b3'):
        # Filmkit locks each dialogue beat to the entire line. Use the same
        # aligned mouth and kit overlay across the two independent angles.
        for g in shots:
            g.dlg=False
            def speak(f,paint=g.paint):
                from dataclasses import replace
                f.s.shot=replace(f.s.shot,dialogue=True)
                paint(f)
                matrix=f.s.c.get_matrix()
                def bubble(c):
                    c.set_matrix(matrix)
                    TALKBOX(c,f.s.shot,f.T,f.s.rigs['BEN'],f.s.rigs)
                TOP.append(bubble)
            g.paint=speak
    line(G,'c07_'+key,*shots,cues=cues)
def empty(f):pass
def insert(fn,**kw):
    return ins(lambda f,c:fn(c,f.p,f.t),**kw)
def pupils(f):
    A.class_sit(f,lambda i:dict(emo='sad',lean=.083*f.u(.15,.73),look=(.7,.42)) if i==12 else 'mixed',skip=['REMY'],rows=[3,4,5])
def class_turn(f):
    A.class_sit(f,lambda i:dict(face_yaw=-.69,emo='scared'),skip=['BEN','REMY'],rows=[3,4,5])
def turn(f):
    A.class_sit(f,lambda i:dict(face_yaw=(-.55 if i%6==0 else .71)*f.u(.01*i,.4+.01*i),emo='focused',look=(-.8 if i%6==0 else .8,-.4)),skip=['BEN','REMY'])
def lesson(f):
    A.class_sit(f,lambda i:dict(emo='sad',lean=-.071*f.u(.2,.76)) if i==12 else 'mixed',skip=['REMY'])
cut('n1',S(row,V(1110,847,1180),pupils,transition='in',live=clock),
    S(row,V(710,362,1060),empty,pan=(350,-45,.96),live=dict(crane=lambda f:.22+.27*f.u()),parallax='lamp'),
    S(row,V(980,367,770),empty,pan=(385,0,1),live=dict(crane=lambda f:.49+.26*f.u())),
    cues=['and outside','with an'])
def silent(f):
    f.on('CROW',(1360,756),'stare',-1,look=(-.55+1.34*f.u(.72,1),.7-1.27*f.u(.68,1)) if f.s.shot.action.endswith('a2') else (.66-.92*f.u(0,.33),-.43+.86*f.u(0,.3)),
         mouth=.37*sin(pi*f.u(.12,.78)) if f.s.shot.action.endswith("a4") else 0)
cut('n2',S(room,'wide',lesson,live=clock),
    S(back,V(1300,492,712),silent,live=board,tilt=37),
    S(back,V(1760,270,480),silent,live=board),
    S(back,V(1360,420,411),silent,live=board),cues=['mr','and he looks',"he doesn't"])
cut('n3',HAND('BEN',row,x=850,y=1155,up=lambda f:.55*f.u(.09,.48)+.45*f.u(.55,.82),
              back=class_turn,emo='sad',live=clock))
def confess(f):
    if f.g.first:turn(f)
    else:class_turn(f)
    f.on('BEN',(1875,1005) if f.g.first else (850,1155),d=-1 if f.g.first else 1,z=1006 if f.g.first else 1400,emo='sad',hand=1-f.u(.05,.52) if f.g.first else 0,
         look=(-.45 if f.g.first else .55,.65*f.u(.4,.86)))
first=S(room,V(1770,602,885),confess,live=clock)
first.first=True
second=S(row,V(944,692,718),confess,live=clock)
second.first=False
cut('b1',first,second,cues=['i took'])
def aisle(f):
    f.walk('BEN',708,1090,797,emo='sad',look=(.5,.42))
    f.on('CROW',(1360,756),'stare',-1)
walk=S(back,V(945,570,1052),aisle,live=board)
walk.follow=lambda t,d:(945+187*smooth(t/d),570)
def stub(f,c):
    c.save()
    c.translate(960,540)
    c.scale(3.1,3.1)
    c.translate(-950,-630)
    T.ins_case_put(c,1,f.t)
    halo(c,834+220*f.u(),625,49,27,'fff5b2',.5*sin(pi*f.p))
    c.restore()
cut('n4',walk,ins(lambda f,c:T.ins_case_put(c,min(1,2.1*f.p),f.t)),
    ins(stub,push=1.08),cues=['and you put',"there's nothing"])
def pair(f):
    bend=.48*f.u(.08,.6) if f.id.endswith('c1') else 0 if f.id.endswith('b2') else .48
    f.on('BEN',(1090,797),d=1,emo='sad',look=(.77,-.68),z=797,
         reach={'r':(.14,-.49)} if f.id.endswith('b3') else {})
    f.on('CROW',(1360,756),'idle',-1,bend=bend,reach={'r':(.043,-.47),'l':(.033,-.5)},look=(-.67,.52),soft=f.id.endswith(('n6','b3')))
cut('b2',S(back,V(1224,462,708),pair,live=board))
def gasp(f):
    A.class_sit(f,lambda i:dict(emo='focused' if i==2 else 'sad',mouth=.74*sin(pi*f.u(.39,.72)) if i==2 else .15),skip=['BEN','REMY'])
def chairs(f):
    A.class_sit(f,'fear',skip=['BEN','REMY'],slide=f.u(.20,.38))
pull=S(room,V(1200,700,1630),chairs,live=clock)
pull.exact=(0,0,1)
pull.whip=V(1200,675,2400)
cut('n5',S(room,V(1360,796,714),gasp,live=clock),pull,cues=['all the chairs'])
cut('c1',S(back,V(1225,463,690),pair,live=board))
cut('n6',insert(T.ins_ear,mem=True),S(back,V(1232,453,590),pair,live=board),cues=['he only'])
BUBBLE_AT.update(c07_b3=(1332,827,67),c07_b2=(1100,816,69),
                 c07_c1=(733,203,68),c07_c2=(751,375,70))
cut('b3',S(back,V(1172,433,660),pair,live=board),S(back,V(1185,468,695),pair,live=board,pan=(-21,-6,1.01)),cues=["she's made"])
def young(f):
    f.on('CROW7',(1300,756),d=-1,emo='sad',black_coat=True,outfit=dict(sleeve='292730'),look=(-.63,-.24))
def wall(f):
    for j in range(2):
        for i in range(14):
            x=201+i*149+j*65
            n=i+j*14
            # Stagger the second row in the gaps. Some pupils flinch, others freeze.
            recoil=f.u(.04+.023*i,.52+.023*i)
            f.on(P.KIDS[n],(x+9*sin(n*7),771+j*128+10*cos(n*4)),'wall',
                 1 if x<1200 else -1,emo=('scared','shock','sad','surprise')[n%4],
                 look=((1200-x)/1200,-.35),face_roll=.11*sin(n*3.8)*recoil,
                 mouth=(.12+.3*(n%3))*recoil,shrug=.014*cos(n)*recoil,
                 reach={'l':(-.20,-.48-.12*(n%2)),'r':(.18,-.46-.09*(n%3))})
def old(f):
    for i,who in enumerate(P.OLD):
        x=317+i%10*187+(i//10)*83
        f.on(who,(x,814+i//10*134),'laugh',1 if x<1200 else -1,t=f.t+.17*i,look=((1200-x)/1200,-.2))
def lids(f):
    f.on('CROW',(1360,756),'stare',-1,blink=.14+.53*f.u(.13,.7),look=(-.63,0))
cut('n7',S(back,V(1331,438,333),pair,live=board),
    S(back,V(1300,597,386),young,mem=True,live=dict(**board,teacher_desk=False)),
    *CROSS(room,'dy_room9_old',V(1200,661,2370),wall,old,order='NO',live=dict(clock=(2,55),rows=[1])),
    S(back,V(1360,417,412),lids,live=board),cues=["he's seven",'but then','this room','like that'])
def collar(f):
    a=f.u(.09,.56)
    f.on('CROW',(1360,756),d=-1,motion_yaw=0,face_yaw=-.05,
         reach={'l':(-.148+.077*a,-.445-.293*a),'r':(.138,-.422)},
         elbows={'l':(-.168-.019*a,-.56)},arms_front=True,shrug=.012*a)
cut('c2',S(back,V(1275,416,498),collar,live=board))
def leave(f):
    def carry(c,r):
        x,y=r['hands']['r']
        m=r['h']/2.06
        # Support the foot from below. Keep the yellow stub clear of the cuff.
        cx,cy=x+.037*m,y-.116*m
        halo(c,cx,cy,.31*m,.22*m,'ffda68',.68)
        T.case(c,cx,cy,1.65*m,inside=lambda c,x,y,k:T.pencil(c,x,y-4,3,1.7*k,letters=False))
        import la_hands
        la_hands.grasp(c,'CROW',r,'r')
    # One stride into the hall. Ease the camera with his hips.
    progress=.76*f.p+.24*f.u()
    y=783-54*f.u(.55,1)
    k=f.k(y)
    step=252*progress/(K.height('CROW',k)*M.pose('walk',1,1,'CROW')['travel'])
    f.on('CROW',(1810+252*progress,y),'walk',d=1,k=k,t=step,
         bend=.58*f.u(.19,.69),arms_back=False,arms_front=True,
         reach={'r':(.177,-.506),'l':(-.092,-.416)},
         elbows={'r':(-.016,-.45),'l':(-.084,-.58)},after=carry)
exit_view=S(back,V(1930,494,603),leave,live=dict(**board,door=1,case=False))
exit_view.follow=lambda t,d:(1930+158*smooth(t/d),494)
cut('n8',exit_view,
    S(back,V(1080,432,1190),empty,live=board),cues=['and he goes'])
def site(crowd=True,**kw):
    return dict(state='demolition',crowd=crowd,clock=(4,0),**kw)
def foreman(f):
    def lock(c):
        stroke(c,[(1414,969),(1414,952),(1431,952),(1431,969)],'332831',7)
        box(c,1406,964,33,28,'f3b53a',4,3)
        oval(c,1422,977,3,6,'3a2633',0)
    f.put(1026,lock)
    f.on('FOREMAN',(1539,1220),d=-1,emo='sad',shrug=.055*sin(pi*f.u(.19,.92)),
         look=(-.69,-.35),face_roll=-.12*f.u(.25,.6))
def search(f):
    def torch(c,r):
        x,y=r['hand']
        a=.18-.38*f.u()
        c.save();c.translate(x,y);c.rotate(a)
        poly(c,[(-39,-11),(-431,-105),(-431,97),(-39,12)],'fff3b4',0,.22,False)
        box(c,-46,-9,42,18,'373844',3,2)
        box(c,-52,-14,13,28,'efc047',3,2)
        halo(c,-53,0,48,48,'fff8b7',.88)
        c.restore()
    f.on('CRANE',(1700,1020),d=-1,move='point',after=torch)
    def tick(c,r):
        x,y=r['hand']
        T.clipboard(c,x,y,r['h']/1.85,done=2+int(f.p>.43))
        import la_hands
        la_hands.grasp(c,'FOREMAN',r,M.lead(1)[0])
    f.on('FOREMAN',(1320,1050),d=1,look=(.5,.45),props=False,after=tick,reach={'r':(.215,-.526),'l':(-.164,-.39)})
cut('n9',S(front,V(1200,814,1810),empty,live=site(),pan=(0,0,.68),tilt=-141),
    S('dy_corridor',V(1450,681,986),search,live=dict(door=.82)),S(front,V(1470,1013,478),foreman,live=site(False)),
    insert(T.ins_key_hook),cues=['the workers','only the clock','and the'])
def borrow(f,c):
    if f.p>=.30:
        # Earlier that morning. Match the empty hook in the inspection insert.
        T.ins_key_hook(c,f.p,f.t,empty=True)
        with T.at(c,960-10*f.p,540,.963+.046*f.p):
            c.translate(-960,-540)
            reach=f.u(.32,.49)
            lift=f.u(.53,.65)
            take=f.u(.71,.97)
            x=959-444*take
            y=537-95*lift+1050*take
            T.key(c,x,y,3370,rot=.23*take)
            if not lift:
                stroke(c,[(959,414),(959,476),(1012,460),(1024,411)],T.INK,39)
                stroke(c,[(959,414),(959,476),(1012,460),(1024,411)],T.BRASS,23)
            T._arm(c,x-295*(1-reach),y+64+745*(1-reach),126,'2f9e5b','7a4a30',-.43)
        return
    T.ins_eleven(c,1,f.t)
    T.pram(c,461,154,1050)
    for w,col in ((108,'773823'),(96,'f57a2b')):
        stroke(c,[(1215,15),(1300,397),(1590,655),(1531,1056)],col,w)
    for i in range(6):stroke(c,[(1485+i*17,1034),(1481+i*17,1080)],'f7ad46',9)
cut('n10',ins(borrow,mem=True),S(front,V(1235,1042,306),lambda f:f.on('BEN',(1200,1230),emo='scared',d=1),still=True,live=site(False)),cues=['borrows'])
def lunch(f):
    p=f.u(.15,.78)
    def apple(c,r):
        x,y=r['hands']['r']
        oval(c,x+14,y+16,29,30,'c63535',3)
        stroke(c,[(x+16,y-14),(x+24,y-28)],'643724',5)
        oval(c,x+26,y-19,11,5,'59833e',1)
    f.on('GRANDMA',(1040,1100),look=(.43,.72),emo='smile',reach={'r':(.23-.08*p,-.68+.2*p)},after=apple,arms_front=True)
    def table(c):
        box(c,933,782,296,83,'dc5c36',17,4)
        box(c,948,767,266,28,'f6b254',9,3)
        for i in range(2):box(c,974,760-15*i,102,18,'ffd689',8,2)
    f.put(1500,table)
def key(c,r):
    x,y=r['hands']['r'][:2]
    T.key(c,x,y,r['h']*.85,rot=.19)
def climb(f):
    # Four 53 px risers and a landing. The supporting ankle stays planted.
    q=5*f.p
    x,y=2070-40*q,1177-53*min(q,4)
    k=f.k(984)
    h=K.height('REMY',k)
    feet={}
    for j,side in enumerate('lr'):
        a=min(4+j,2*int((q+1-j)/2)+j)
        b=max(0,a-2)
        p=ramp(q,a-1,a)
        fx=2070-40*mix(b,a,p)
        fy=1177-53*min(4,mix(b,a,p))-29*sin(pi*p)
        feet[side]=((fx-x)/h,(fy-y)/h-.0385)
    f.on('REMY',(x,y),d=-1,k=k,ankles=feet,travel=-40*q/h,stance=('lr'[int(q)%2],),
         lean=-.08,scarf=False,after=key,
         reach={'r':(-.24,-.59+.018*sin(pi*q))},arms_front=True)
def lost(f):
    q=f.u(.14,.58)
    def stack(c,r):
        if q>=1:return
        x,y=r['hands']['l']
        hx,hy,hr=r['head']
        a=f.u(.43,.58)
        # The same three knitted caps as the tower costume, from wrist to crown.
        with P.at(c,mix(x+11,hx,a),mix(y-7,hy-.844*hr,a),hr*.001,-.12*(1-q)):
            for i,col in enumerate(('9a3331','df962d','71644b')):
                with P.at(c,0,-271*i,1-i*.105,(-.08,.14,-.16)[i]):
                    oval(c,0,-82,880,393,col,31)
                    box(c,-949,-97,1898,243,col,96,29)
                    if i==2:oval(c,0,-505,168,161,'eee2cb',28)
    f.on('REMY',(752,974),'idle',-1,scarf=False,tower=q>=1,after=stack,arms_front=True,
         motion_yaw=0,face_yaw=-.56,elbows={'l':(-.26,-.51-.22*q+.2*f.u(.6,.87))},
         reach={'l':(-.29+.098*q,-.56-.42*q+.38*f.u(.59,.89))},look=(-.66,.3-.82*sin(pi*q)))
def knock(f):
    f.on('REMY',(954,969),d=1,tower=True,emo='scared',mouth=.18+.64*f.u(.42,.56),reach={'r':(.22+.053*sin(6*pi*f.p),-.64)})
cut('n11',S('dy_home+morning',V(1090,628,1050),lunch,live=dict(pot=False,dragons=0)),insert(T.ins_register_ill),
    S(tower,V(1853,873,1070),climb,live=dict(door=1,hats=True),tilt=-139),
    S(tower,V(573,652,1140),lost,live=dict(door=1,hats=False)),
    ins(lambda f,c:(wood(c),T.case(c,960,540,6500))),
    S(tower,'door',knock,live=dict(door=lambda f:1-f.u(.02,.42)),shake=.42),
    ins(lambda f,c:T.ins_nohandle(c,.5+.5*f.p,f.t)),cues=['the school','but this','to the lost','for that empty','and the door',"there's no"])
def swing(p):return smooth(clamp(p/.78))
strike=S(front,V(1840,843,804),empty,live=site(swing=lambda f:swing(f.p),hit=lambda f:f.u(.76,.99),impact=lambda f:f.u(.73,.8)),shake=.78)
strike.follow=lambda t,d:(B.ball_pos(swing=swing(t/d))[0]-92,827)
cut('n12',strike,S(tower,'stairs',empty,live=dict(stairs=lambda f:f.u(0,.71)),shake=.09,tilt=55),cues=['and the stairs'])
cut('n13',S('dy_road+motion','rear',empty,live=dict(state='rear',drive=lambda f:.85*f.u())),
    MIRROR('eyes',EYES=dict(look=lambda f:(-.7*f.u(.07,.5),-.48))),
    S('dy_road+motion','mirror',empty,live=dict(state='mirror',arm=1,clock=(4,0)),push=1.10),S('dy_road+motion','hand',empty,live=dict(state='mirror',arm=1,clock=(4,0))),
    cues=['he looks','and there',"somebody's"])
cut('n14',HAND('REMY',up=1,window=True,emo='scared'),S(front,'wide',empty,live=site(swing=1,hit=1,arm=1)),
    MIRROR('eyes',EYES=dict(child=True)),HAND('CROW7','dy_room9_old_row',up=1,emo='sad',mem=True),
    cues=['half the city', 'but he','that hand'])

# Macro replay crops the hair and chin on purpose. The ear and full pencil are in frame.
WAIVE={'HEAD_EDGE':{'c07_n6_a1'},'EDGE_CUT':{'c07_n6_a1'},
       # Tracking the wrecking ball clears the crowd so the impact fills the frame.
       'EMPTY_EDGE':{'c07_n12_a1'},
       # Different crew, matching safety vests. White versus yellow helmets and moustache.
       'LOOKALIKE':{'c07_n9_a2'},
       # The search montage skips crossing the landing from stairs to lost property.
       'CUT_JUMP':{'c07_n11_a4'}}
