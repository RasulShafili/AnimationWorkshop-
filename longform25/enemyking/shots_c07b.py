"""Two lines, one loose loop. Plate x increases towards Red Town throughout."""
from ek_kit import *
from la_core import oval,poly,rect,line as stroke
from math import sin,cos,pi

LAST='ek_bridge_last'
LOW=LAST
BANK='ek_bank'
red=['RUFUS','RUBY','BAKER','TEACHER','ADVISER']+P.RED[:5]+['HOTDOG']
white=['MUM','BO']+P.WHITE[:4]
def cut7(id,*shots,cues=()):
    if id in ('b2','k4'):shots[0].bubble_groups=(4,) if id=='b2' else (2,4)
    line(globals(),'c07_'+id,*shots,cues=cues)

def horizon(f,y):
    def shore(c):
        c.save()
        c.rectangle(0,0,2400,y+4);c.clip()
        A.sky(c,'storm',y,4,[],None)
        for i in range(25):
            x=i*102
            h=53+25*cos(i*4)
            oval(c,x,y,198,h,'726851',0)
        for i in range(35):
            x=i*71
            if abs(x-1110)>106:
                A.house(c,x,y-12,47+7*sin(i),57+18*cos(i*5),'white' if x<1100 else 'red',A.LIGHT['storm'],i)
        A.mill_far(c,1070,y,13,'storm',f.T)
        rect(c,0,y-155,2400,163,'c3b5a4',.2)
        c.restore()
        for i in range(26):
            oval(c,90*i+18*sin(i+f.T),y+8+i%4*8,66,2,'f3d6a0',0,.38)
    f.put(701,shore)

def decking(f,right=False):
    horizon(f,808 if right else 838)
    f.live(post=False,tongues='',boards=7)
    def planks(c):
        for i in range(-2,17):
            x=i*159
            if right and x<630:continue
            a=942+5*sin(i*5)
            poly(c,[(x+16,a),(x+173,a),(x+157,1360),(x-8,1360)],
                 ('965744','ac664b','a3624c')[i%3] if right else ('c9af97','d3c2b3','d8c6a3')[i%3],5)
            for j in range(6):
                u=x+24+22*j
                stroke(c,[(u,a+13),(u-13,1130),(u-20,1350)],'603637',2,.35)
            for j in (38,126):oval(c,x+j,a+31,7,4,'624039',1)
    f.put(777,planks)

def immerse(f,depth,y,x):
    def mask(c):
        c.save();c.rectangle(0,0,2400,y);c.clip()
    def ripple(c):
        c.restore()
        for i in range(5):
            oval(c,x+115*sin(i*3+f.T*2),y+4+i*8,61+12*cos(i+f.T),3,'b8ded4',0,.62)
    f.put(depth-.1,mask);f.put(depth+.1,ripple)

def row(f,names,x,y,k,d,opts=None,skip=False):
    """Walk from the grip to the boots, compensating for the next player's height."""
    for i,n in enumerate(names):
        h=K.height(n,k)
        hip=x-d*.563*h
        a,b=M.lead(d)
        pose=dict(crown=False,coat=False,props=False,arms_front=True,head_x=(-.088+.009*sin(f.T*3+i))*d,
                  reach={a:(d*.563,-.084),b:(d*.533,-.042)},
                  helmet=n in ('BO','WHITE1','RED3'),look=(.8*d,-.1+.11*sin(i+f.T*2)),
                  emo=['focused','sad','shock'][i%3])
        pose.update((opts or {}).get(n,{}))
        if not skip or -350<hip<2750:
            f.on(n,(hip,y),'flat',d,k=k,t=f.T,z=1200+i,**pose)
        x=hip-d*.345*h
    return x

def waist(c,x,y,h):
    T.string_line(c,[(x+.02*h,y-.1*h),(x,y),(x-.019*h,y+.093*h)],0,.011*h)
    T.knot(c,x,y,h*.08)

def cord(f,fromhand=False,release=0,fly=1,arc=0):
    def draw(c):
        r=f.s.rigs['RUFUS']; h=r['h']
        x,y=r['hip'][:2];x-=.06*h
        u,v=r['hands']['l']
        if fromhand:a,b=f.s.rigs['BEN']['hands']['r']
        else:a,b=-100,y
        a,b=mix(u,a,fly),mix(v,b,fly)-arc
        if release:
            b+=release*h*.42
            v=mix(v,y+(b-y)*(x-u)/(x-a),release)
        pts=[(x,y),(u,v),(a,b)]
        T.string_line(c,pts,[.14,.38,.72,.87],.012*h)
        waist(c,x,y,h)
        if fromhand and fly==1:T.knot(c,a+.052*h,b,h*.08)
    f.put(1350,draw)

def post(mode):
    def paint(f):
        lean=0 if mode==0 else f.u(.43,1) if mode==1 else 1
        fall=f.u(.27,.89) if mode==4 else 0
        x,y,_=A.post_frame(lean,fall)
        if fall>.42:immerse(f,990,922,x)
        f.live(lean=lean,fall=fall,bend_r=.55)
        k=.73
        ext=f.u(.04,.54) if mode==0 else 1
        if mode==0:horizon(f,678)
        row(f,red[:2],1880-132*ext,A.tongue_y('r',2100,.55),k,-1,
            {'RUFUS':dict(string=mode<2,reach={'l':(-.4-.185*ext,-.081-.015*ext),'r':(-.46,-.06)})})
        f.on('BEN',(x-96*fall,y-15-12*fall),'sit',1,k=k,z=990,helmet=False,
             no_shadow=True,lean=-.25*lean,emo='shock' if mode==4 else 'sad',
             reach={'r':(.32,-.32),'l':(-.19,-.11)},look=(.8,.24))
        if mode>=2:
            u=f.u(.11,.82) if mode==2 else 1
            cord(f,True,fly=u,arc=193*sin(pi*u))
    return paint

def king(f):
    decking(f,True)
    back=f.id in ('c07_k4','c07_n21') and f.s.shot.action[-1]=='1'
    release=f.u(.12,.72) if f.id=='c07_n21' and f.s.shot.action.endswith('3') else float(f.id=='c07_n22')
    opts=dict(look=(.92 if back else -.9,-.12),face_yaw=.62 if back else -.55,
              face_roll=1.51 if back else 1.13,string=False,emo='angry' if back else 'sad',
              reach={'l':(-.557-.028*release,-.082-.060*release),'r':(-.46,-.04-.052*release)})
    row(f,red[:3],810,1110,1.34,-1,{'RUFUS':opts})
    cord(f,release=release)
def Kshot(x=972,y=873,w=799,**kw):
    return S(LOW,V(x,y,w),king,**kw)

cut7('n13',S(LAST,V(1827,744,479),post(0),pan=(-35,0,1)),
     S(LAST,V(1555,765,1310),post(1),pan=(-10,0,.91)),cues=['there are'])
def unwind(f,c):
    u=f.u(0,.96)
    T.ins_unwind(c,u,f.T)
    with T.at(c,960,540,1+.065*u):
        c.translate(-960,-540)
        # Follow a point on the same free strand as the kit.
        a=.25+.13*u
        x=1375+(993-1550*T.ease(u)-1375)*a+159*sin(a*11+u*18)*sin(pi*a)
        y=896-423*a-449*sin(pi*a)+145*sin(a*14-u*22)*sin(pi*a)
        T._arm(c,-200,850,x,y,117,'542d32')
cut7('n14',ins(unwind),
     ins(lambda f,c:T.ins_unwind(c,1,f.T),pan=(55,18,1.05)),
     S(LAST,V(1615,681,1160),post(2),pan=(-20,0,.94)),cues=['eleven','and he throws'])
BUBBLE_AT['c07_k2']=(373,157,55)
cut7('k2',Kshot(925,884,910))
cut7('b2',S(LAST,V(1315,655,458),post(3)))
cut7('k3',Kshot(970,866,766))
def loop_detail(f,c,q,load):
    T._river(c,f.T,-300)
    a=540-118*load
    b=535+53*load+(13*sin(38*pi*f.p)*(1-q) if f.id=="c07_n15" else 0)
    x=a+412-119*load
    T._arm(c,-380,385,a,b,195+14*load,T.BLUE)
    T.string_line(c,[(x+(2200-x)*j/36,b+(1-load)*138*sin(pi*j/36)) for j in range(37)], [.44,.75],28)
    radius=267-69*load
    loop=[(x,b)]+[(a+radius*cos(j*pi/24),b+radius*sin(j*pi/24)) for j in range(-7,-38,-1)]+[(x,b)]
    T._cord(c,loop,34)
    # One working end. The standing part continues out to the right.
    tip=(x+243*cos(q*6*pi),b+183-111*sin(q*6*pi))
    if q<1:
        v=T.ease((q-.83)*6)
        T._arm(c,-360,1440,tip[0]-780*v,tip[1]+810*v,141,T.BLUE)
    T._cord(c,[(x,b),(mix(tip[0],x+106,q**5),mix(tip[1],b+91,q**5))],25)
    for i,angle in enumerate((-1.15,1.15,0)):
        amt=T.ease(q*3-i)
        if amt:
            with T.at(c,x,b,4.2,angle):
                T._cord(c,[(amt*13*sin(j*pi/16),amt*23*(cos(j*pi/16)-1)) for j in range(33)],7)
    oval(c,x,b,35,27,'e1ba90',4)
    stroke(c,[(x-12,b+9),(x+15,b-11)],'fff9e9',16)

cut7('n15',ins(lambda f,c:loop_detail(f,c,.39*f.u(.2,.9),0)),
     ins(lambda f,c:loop_detail(f,c,.39+.29*f.u(0,.24)+.32*f.u(.37,.89),0),pan=(-48,0,1.06)),cues=['under'])
def tight(f,c):
    if f.id=='c07_n16':load=f.u(0,.51)
    elif f.s.shot.action.endswith('3'):
        load=.45-.3*f.u(.05,.32)+.85*f.u(.36,.57)
    else:load=1-.55*f.u(.1,.86)
    loop_detail(f,c,1,load)
def pool(f):
    q=f.u()
    x=1340-292*q;y=1090+26*sin(q*2*pi)
    f.live(post=False,tongues='')
    immerse(f,y,922,x)
    f.on('BEN',(x,y),'stretch',1,k=1.19,wet=True,no_shadow=True,emo='shock',look=(-.7,.18))
    def spray(c):
        u,v=f.s.rigs['BEN']['hands']['r']
        T.string_line(c,[(u,v),(2200,780)],7,6)
        T.knot(c,u+26,v,42)
        A.splash(c,x,922,119,q)
    f.put(1400,spray)
cut7('n16',S(LAST,V(1480,811,1490),post(4),shake=.76),
     S(LAST,V(1200,805,933),pool,tilt=52),ins(tight),cues=['the water\'s','and the knot'])

def clasp(f):
    back=f.id=='c07_m2'
    pull=f.u(.28,.55) if f.id=='c07_n20' else f.u(.44,.61) if f.id=='c07_n19' and f.s.shot.action.endswith('4') else 0
    k=1.2;y=965
    f.live(post=False,tongues='')
    horizon(f,723)
    def boards(c):
        for x in range(-60,1090,150):
            poly(c,[(x,838),(x+148,838),(x+154,990),(x,990)],'997452',4)
            for i in range(4):stroke(c,[(x+21+i*33,864),(x+22+i*33,982)],'755135',3)
            oval(c,x+33,958,6,4,'493843',0)
    f.put(800,boards)
    if f.id!='c07_n20':row(f,white[:3],1185,y,k,1,{'MUM':dict(face_yaw=-.65 if back else .62,
        look=(-.85 if back else .9,-.22),face_roll=-1.55 if back else -1.03,emo='angry' if back else 'sad')})
    immerse(f,1154,987,1336)
    f.on('BEN',(1336+7*pull,1154),'stretch',1,k=k,no_shadow=True,wet=True,
         emo='shock' if f.id=='c07_n20' else 'focused',lean=.03*pull,mouth=.15+pull*.7,look=((-1+2*f.u(.32,.63)) if f.id=='c07_n20' else .82,-.17),
         reach={'l':(-.398-.018*pull,-.615),'r':(.39+.028*pull,-.615)})
    def front(c):
        u,v=f.s.rigs['BEN']['hands']['r']
        T.string_line(c,[(u,v),(2450,v-30)],7,6)
        T.knot(c,u+30,v,45)
        T.string_line(c,[(u+30,v)]+[(u+19*cos(i*pi/12),v+19*sin(i*pi/12)) for i in range(25)]+[(u+30,v)],0,4)
        for i in range(6):oval(c,1310+92*sin(i*4+f.T),993+12*i,66,3,'a5d6cd',0,.6)
    f.put(1390,front)
def grip(x,w,y=854,**kw):return S(LAST,V(x,y,w),clasp,**kw)
cut7('m1',grip(1185,776,pan=(0,0,.99)))
def whites(f):
    decking(f);row(f,white,2220,1090,1,1)
def end(f):
    decking(f)
    u=f.u() if f.s.shot.action.endswith('1') else 1
    row(f,white[-3:],2110,1140,1,1)
    if f.id=='c07_n17':
        f.on('BERTRAM',(730,1140),k=1.22)
    elif f.id=='c07_n18' and f.s.shot.action[-1] in '12':
        drop=f.s.shot.action.endswith('2')
        f.on('BERTRAM',(730,1140),'creak',1,k=1.22,down=u,buttons=4-int(u*4),crown=not drop)
        def bits(c):
            x,y,r=f.s.rigs['BERTRAM']['head']
            if drop:
                q=f.u(.12,.77)
                T.crown_white(c,x-406*q,y-r+q*q*(1100-y+r),320,rot=-q*2)
            else:
                for i in range(4):
                    q=(u-(i+1)*.2)*3
                    if 0<q<1:oval(c,738+472*q,909+q*182-116*sin(pi*q),11,11,'ffdc69',3)
        f.put(1290,bits)
    else:row(f,['BERTRAM'],1040,1140,1.22,1,{'BERTRAM':dict(emo='shock',face_roll=-1.08,buttons=0)})
cut7('n17',grip(1100,1200,pan=(-12,0,.96)),grip(1250,770,pan=(-140,0,.99)),
     S(LOW,V(1700,985,1310),whites,pan=(-797,0,.95)),
     S(LOW,V(1070,803,1510),end,pan=(-220,0,1)),cues=['flat','bo\'s','and right'])
cut7('m2',grip(878,760,pan=(0,0,.97)))
cut7('n18',S(LOW,V(818,768,1430),end,tilt=120,shake=.68),
     S(LOW,V(691,885,1320),end,pan=(-83,0,1)),
     S(LOW,V(865,961,788),end,pan=(256,29,1)),
     RACK(LAST,V(1092,854,1230),lambda f,c:oval(c,44,1050,300,176,'4d3536',9),clasp,
          focus=lambda f:1-f.u(.16,.51),blur=8,push=1.05,pan=(-12,0,.99)),cues=['and his crown','and then','and for'])
cut7('t2',S(LOW,V(813,917,812),end))
def support(c,front):
    if front:
        T._cord(c,[(92+17*cos(j*pi/16),17*sin(j*pi/16)) for j in range(33)],5)
        T.knot(c,117,0,43)
        return
    for d,start in ((-1,135),(1,289)):
        for j in range(19):
            x=d*(start+68*j)
            y=-121+7*sin(3*j)
            poly(c,[(x,y),(x+67*d,y),(x+67*d,134),(x,132)],'ba997b' if d<0 else 'a85d43',3)
            for offset in (14,48):
                stroke(c,[(x+d*offset,y+6),(x+d*(offset+4),120)],'713830',2,.36)
                oval(c,x+d*offset,109,4,4,'543534',0)
        rect(c,-1580 if d<0 else start,-24,1445,89,'422937',.22)

def recoil(f):
    q=f.u(.35,.62)-.16*f.u(.65,.95)
    horizon(f,788)
    f.live(post=False,tongues='')
    def ends(c):
        for d,x in ((-1,1010),(1,1605)):
            for i in range(10):
                a=x+d*i*119
                poly(c,[(a,915),(a+d*118,912),(a+d*118,1027),(a,1022)],'c8b393' if d<0 else '9f5c45',4)
                oval(c,a+d*28,998,6,5,'674335',0)
    f.put(750,ends)
    row(f,white[:3],1100-32*q,993,1,1)
    row(f,red[:2],1540+77*q,993,1,-1)
    immerse(f,1123,1010,1200)
    f.on('BEN',(1200,1123),'stretch',k=1,wet=True,no_shadow=True,emo='shock',
         reach={'l':(-.33-.097*q,-.55),'r':(.33+.097*q,-.55)},
         elbows={'l':(-.25,-.43-.125*q),'r':(.25,-.43-.125*q)})
    cord(f,True)

def shoulder(f):
    clasp(f)
    def near(c):
        x,y=f.s.rigs['BEN']['hands']['r']
        T._arm(c,2020,1180,1730,y-95,57,'542d32')
        oval(c,1964,987,186,253,'4d3032',9)
    f.put(1490,near)
cut7('n19',ins(lambda f,c:T.ins_above(c,.45+.07*f.u(),f.T,support),pan=(-62,0,.96)),
     ins(lambda f,c:T.ins_above(c,.52+.18*f.u(.02,.93),f.T,support)),grip(1270,828,pan=(-28,0,1)),
     S(LAST,V(1300,935,1920),recoil,shake=.59),cues=['and a white','the only','and then'])
cut7('n20',grip(1346,355,817,pan=(0,0,.95)))
cut7('k4',Kshot(1255,901,1180))
cut7('n21',Kshot(1240,928,1195),Kshot(1005,899,790,pan=(0,0,.97)),Kshot(1013,916,787,pan=(0,0,.97)),cues=['he\'s giving','he opens'])
cut7('n22',ins(tight),S(LAST,V(1578,854,712),shoulder,pan=(-18,0,1.03)),ins(tight,pan=(-90,0,1.03)),Kshot(1030,918,790),cues=['every','and now','and the other'])

def river(f):
    # Re-grade only the baked water, retaining the bank's debris and reflections.
    def tint(c):
        c.save()
        c.move_to(0,615);c.line_to(2400,615)
        for x in range(2400,-1,-16):
            c.line_to(x,866+24*sin(x/179)+16*sin(x/83)+6*sin(x/21))
        c.close_path();c.clip()
        B.grad(c,0,615,2400,312,'628887','325d69')
        for j in range(84):
            x=1200+1150*sin(j*11)+29*sin(f.T+j)
            y=626+(j*43)%259
            oval(c,x,y,24+j%9*6,2,'e3efe5',0,.35)
        for x,y in [(185,701),(386,733),(1860,773),(2120,792)]:
            poly(c,[(x-24,y),(x-40,y-135),(x-12,y-101),(x,y-130),(x+19,y)],'67453a',4)
            oval(c,x,y,70,5,'d0dccc',0,.6)
        c.restore()
    f.put(610,tint)

# A single belt of boots. Pass each face over the lip on its spoken word.
def skid(f):
    river(f)
    k=.86; shore=1180;y=990
    pos=[0]
    for n in red:pos.append(pos[-1]+.908*K.height(n,k))
    faces=[p+.27*K.height(n,k) for p,n in zip(pos,red)]
    def when(w):return f.T-f.word(w,1 if w=='town' else 0)
    ticks=[when(w) for w in ('king','ruby','baker','teacher','town','one','after','other','like','washing','line')]
    # Spread the rapid 'one after the other' evenly from town to washing.
    for i in range(5,9):ticks[i]=mix(ticks[4],ticks[9],(i-4)/5)
    keys=[(when('pulls'),-965),(when('you'),-522),*zip(ticks,faces),(f.s.shot.line['t1'],pos[-1]+525)]
    travel=keys[0][1]
    for (a,x),(b,z) in zip(keys,keys[1:]):
        q=clamp((f.T-a)/(b-a))
        travel+=(z-x)*(q if x!=-965 else q*q*(2-q))
    root=shore-travel
    def lip(c):
        edge=[(1120+q*.97+19*sin(q/37)+9*cos(q/11),845+q) for q in range(0,520,8)]
        poly(c,edge+[(2400,1360),(2400,845)],'325d69',0)
        stroke(c,edge,'dbd3b8',7,.83)
        for j in range(24):
            x=1280+20*j+355*(1+sin(1.9*j+f.T))
            oval(c,x,890+j*15,45+j*3,3,'b8ded4',0,.55)
    f.put(780,lip)
    if root>107:
        row(f,white[:4],root-670,y,k,1,skip=True)
        lift=ramp(travel,-801,-390)
        # His elbows straighten as Mum hauls his chest clear of the water.
        f.on('BEN',(root-549,y+140-128*lift),'stretch',1,k=k,wet=True,emo='shock',no_shadow=True,
             reach={'l':(-.412,-.59+.42*lift),'r':(.41,-.59+.42*lift)},face_roll=.22*sin(pi*lift),
             root_y=.18*lift,ankles={'l':(.34*lift,-.035),'r':(.29*lift,-.035-.058*lift)},
             knees={'l':(.135*lift,-.17+.095*lift),'r':(.165*lift,-.16+.072*lift)})
        immerse(f,y+140-128*lift,y,root-549)
        def rope(c):
            r=f.s.rigs['BEN'];x,v=r['hands']['r']
            r=f.s.rigs['RUFUS']
            a,b=r['hip'][:2]
            T.string_line(c,[(x,v),(a-.06*r['h'],b)],6,5)
            T.knot(c,x+22,v,31)
        f.put(1320,rope)
    elif root>-400:
        def trailing(c):
            r=f.s.rigs.get('RUFUS')
            if r:
                a,b=r['hip'][:2]
                T.string_line(c,[(-120,y-25),(a-.06*r['h'],b)],3,5)
        f.put(1320,trailing)
    row(f,red,root,y,k,-1,{n:dict(wet=True,muddy=root+x<shore,
        string=False,face_roll=1.18+.23*sin(i*3+travel/115),emo=['shock','sad','focused'][i%3],
        mouth=.86*ramp(shore+140-root-x,0,140)) for i,(n,x) in enumerate(zip(red,faces))},True)
    def plop(c):
        if -360<root<2560:
            r=f.s.rigs.get('RUFUS')
            if r:
                a,b=r['hip'][:2]
                waist(c,a-.06*r['h'],b,r['h'])
        for t in ticks+[when('you')]:
            phase=(f.T-t)/(ticks[3]-ticks[2])
            if 0<phase<1:
                T.mud(c,shore,y,phase,261)
                A.splash(c,shore+70,y,80,phase)
        x=root+pos[-1]
        if x<2400:
            q=ramp(shore+289-x,0,513)
            height=94*sin(pi*q)
            T.cart(c,x+206,y-height,216,rot=.24*sin(q*pi*2),t=f.T,roll=-travel/53)
            T.string_line(c,[(x,y-19),(x+206,y-height-131)],1,5)
            if q>0:
                T.sausage(c,x+190-280*q,y-height-240-128*sin(pi*q)+196*q,250,rot=q*4*pi)
    f.put(1340,plop)
def slide(x,y,w,**kw):return S(BANK,V(x,y,w),skid,**kw)
cut7('n23',slide(1280,885,1410,pan=(-219,0,.93)),
     slide(1230,905,951,pan=(-117,0,1)),
     slide(1340,874,1580,pan=(-225,0,.98)),
     slide(1480,756,1700,pan=(-239,0,1),shake=.81),cues=['and then a king','and then ruby','one after'])

dirty=dict(crown=False,coat=False,string=False,wet=True,muddy=True,helmet=False,props=False)
def heaps(f):
    river(f)
    for j in range(2):
        for i,n in enumerate((P.WHITE[6+j*3:9+j*3]+P.RED[6+j*3:9+j*3])):
            if f.s.shot.action.endswith('2') and i==0:continue
            if f.s.shot.action.endswith('3') and i==5:continue
            f.on(n,(166+i*405+37*sin(i+j),939+j*96+14*cos(i*3+j)),'flat',1 if i<3 else -1,
                 k=.66+.055*j,**dirty,face_roll=(-1 if i<3 else 1)*(1.06+.23*sin(i+j)),emo='sad' if i%2 else 'shock')
    for i,n in enumerate(['BO','MUM','BEN','RUFUS','RUBY']):
        if f.s.shot.action.endswith('2') and i==0:continue
        if f.s.shot.action.endswith('3') and i==4:continue
        f.on(n,([317,688,1210,1745,2153][i],1210+23*cos(i)),'flat',1 if i<2 else -1,k=1.04,**dirty,
             one_boot=n=='RUFUS',sock_side='r',face_roll=(-1 if i<2 else 1)*(1.09+.2*sin(i)),emo='sad')
    def slack(c):
        r=f.s.rigs['RUFUS']
        x,y=r['hip'][:2]
        x-=.06*r['h']
        waist(c,x,y,r['h'])
        pts=[(x,y),(x-42,1240)]
        pts.extend((x-110-j*4+78*cos(j*pi/12),1250+22*sin(j*pi/12)) for j in range(73))
        T.string_line(c,pts,7,5)
        T.knot(c,*pts[-1],43)
    f.put(1370,slack)
def shore(x,y,w,paint=heaps,**kw):return S(BANK,V(x,y,w),paint,**kw)
cut7('n24',shore(1200,776,2220,still=True),shore(1470,1000,1330,still=True),
     shore(1004,1052,1460,still=True),cues=['in the mud','and nobody'])

def bystanders(f):
    for i,(n,x) in enumerate([('BO',197),('WHITE8',469),('RED11',1864),('RUBY',2180)]):
        if f.id=='c07_n25' and f.s.shot.action[-1] in '24':continue
        d=1 if i<2 else -1
        f.on(n,(x,945+65*(i%2)),'flat',d,k=.69,face_roll=-1.05*d,**dirty)

def family(f):
    river(f)
    up=f.id=='c07_n25' and f.s.shot.action.endswith('1')
    final=f.id=='c07_m3'
    down=f.id=='c07_n26'
    bystanders(f)
    f.on('BEN',(1152,976),'idle',1,k=.94,**dirty,look=(.65,-.74),emo='happy' if final else 'sad')
    step=f.u(.4,.78) if down else float(final)
    dip=f.u(.69,1) if down else 0
    stride={}
    if down:
        distance=126/K.height('MUM',1.31)
        gait=M.pose('walk',1,1,'MUM')['travel']-M.pose('walk',0,1,'MUM')['travel']
        # Short step from rest, then bring the trailing foot under the knee.
        feet={}
        for side,offset,progress in (('r',.09,f.u(.34,.57)),('l',-.09,f.u(.57,.8))):
            feet[side]=(offset+distance*(progress-step),-.04-.065*sin(pi*progress))
        stride=dict(t=distance*step/gait,ankles=feet,root_y=.15*dip,lean=.43*dip,
                    la=-.1-.24*sin(pi*step),ra=.1+.19*sin(pi*step))
    f.on('MUM',(797+126*step,1120),'tie' if final else 'walk' if down else 'idle',1,k=1.31,**dirty,
         **stride,
         look=(.78,-.55+.95*f.u(.11,.5)) if down else (.71,-.61),emo='sad',face_roll=-1.27 if final else .05,head_x=-.13 if final else 0)
    f.on('RUFUS',(1450,1120),'stand_muddy' if up else 'laughcry' if final else 'trying',-1,
         t=1.2*f.u(.03,.78) if up else f.T,k=1.31,**dict(dirty,muddy=False),one_boot=True,sock_side='r',lace_side='l',
         after=cheek,
         lace='clover' if final else 'open',look=(-.81,.61 if final else .24),
         mouth=.74 if final else .04+.24*sin(pi*f.p)**4)
def cheek(c,r):
    x,y,h=r['head']
    for u,v,a in ((.47,.2,.095),(.58,.11,.05),(.42,.08,.04),(-.33,-.51,.072)):
        oval(c,x+u*h,y+v*h,a*h,.76*a*h,'825037',0,.81)

def fam(x,y,w,**kw):return shore(x,y,w,family,**kw)
cut7('n25',fam(1200,799,1570,tilt=-120),fam(1480,1040,607),
     fam(1170,665,1370),fam(1465,539,544,push=1.03),cues=['and he\'s lost','and he\'s standing','to think'])
def boot(detail=False):
    g=SHOE('MUM','RUFUS',BANK,big_d=1,tie=lambda f:.59+.41*f.u(0,.78) if detail else .59*f.u(.26,1),
          BIG=dict(**dirty,head_x=-.145),SMALL=dict(**dirty,one_boot=True,sock_side='r',lace_side='l',lace=False,other_lace=False))
    base=g.paint
    def paint(f):
        river(f)
        f.on('BEN',(1152,976),'idle',1,k=.94,**dirty,look=(.65,-.74),emo='sad')
        bystanders(f)
        base(f)
    g.paint=paint
    if detail:g.view=V(1200,1048,422)
    return g
cut7('n26',fam(1150,701,1570,tilt=56),
     boot(),boot(True),
     cues=['and she gets','and she ties'])
last_words=fam(1145,697,1404)
last_words.bubble_fade=lambda p:1-ramp(p,.67,.78)
cut7('m3',last_words)

# The shared walk mesh does not include close planks drawn in decking() or clasp().
# On the isolated moving square his seat follows A.post_frame, then the current
# takes him up to his chest. The river is never a walkable floor.
WAIVE={
    # Final punchline holds on the cart after its vendor slides out to the left.
    'EMPTY_EDGE':{'c07_n23_04'},
    'FEET_OFF_FLOOR':{'c07_k2_01','c07_k3_01','c07_k4_01','c07_n21_','c07_n22_04',
                      'c07_n17_03','c07_n17_04','c07_n18_','c07_t2_01','c07_m2_01','c07_n13_02','c07_n14_03','c07_b2_01','c07_n16_01','c07_n16_02',
                      'c07_m1_01','c07_n17_01','c07_n17_02','c07_n18_04','c07_n19_03',
                      'c07_n19_04','c07_n20_01','c07_n22_02'},
    # Belly slide is the action. Nobody is meant to walk in these four angles.
    # The post drops him, then the current drags him sideways.
    'SLIDE_NO_STEPS':{'c07_n16_01','c07_n16_02','c07_n23_'},
    # The moving chain runs off both sides of frame as the camera passes each face.
    'HEAD_EDGE':{'c07_n17_03','c07_n23_'},
    # Cuts through the next link's legs, keeping both faces and the grip in frame.
    'EDGE_CUT':{'c07_n18_04','c07_n13_01','c07_n17_03','c07_n18_03','c07_m1_01','c07_n17_01','c07_k2_01','c07_k3_01','c07_k4_01','c07_m2_01','c07_n21_01','c07_n23_','c07_n24_02','c07_n24_03'},
    # Mum and Rufus call BACK over the shoulder. QA reads the torso, the tail follows face_yaw.
    'EYELINE':{'c07_m2_01','c07_k4_01'},
    'TAIL_BEHIND':{'c07_m2_01','c07_k4_01'},
    # Each side wears its team uniform. Visually distinct faces, ages and hair,
    # including the puffs, glasses, chef hat and beard that QA does not compare.
    'LOOKALIKE':{'c07_n17_03','c07_n17_04','c07_n23_','c07_n24_','c07_n25_','c07_n26_','c07_m3_01'},
    # Reverse track changes plate origin from the river grip to Bo's end of the deck.
    'CUT_GONE':{'c07_n17_03'},
}

# Both rows lie on their bellies. They slide to the lip and recoil without walking.
WAIVE['SLIDE_NO_STEPS'].update({'c07_n13_01','c07_n19_04'})
# The camera cuts across Ruby's trailing boots, Mum's torso or Bo's legs.
# The complete hands and the heads at the point of contact stay inside.
WAIVE['EDGE_CUT'].update({'c07_n13_02','c07_n14_03','c07_n16_01',
                          'c07_n19_03','c07_n19_04','c07_n22_02'})
# Extra at the far left of the pull wears the White uniform, behind Bo and Mum.
WAIVE['LOOKALIKE'].add('c07_n19_04')
