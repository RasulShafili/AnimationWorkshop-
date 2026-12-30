"""The window seat. The lunch changes hands without a word."""
from bg_kit import *
G=globals()
SUN='bg_cafe+sun'
def cafe(v,paint,mood='eat',**kw):
    table='round' if paint.__name__ in ('offering','still','bite') else True
    return S(SUN,v,paint,live=dict(mood=mood,target=(1755,790),tables=table,fill=('ben_seat','greta_seat')),**kw)
def seat(f,emo='neutral',after=None,**pose):
    f.sit('BEN','round_l','table',eat=False,after=after,over=dict(emo=emo,**pose))
def thanks(i):
    def show(f):
        q=sin(pi*f.u(.08,.88))
        f.on('BEN',(1510,1190),emo=('happy','smile','neutral')[i],lean=.22*q if not i else 0,
             look=(.8,-.6) if i<2 else (-.6,.8),face_yaw=.42 if i<2 else -.45,
             mouth=.43*q if i<2 else 0,reach={'r':(.22+.04*sin(4*pi*f.p),-.74),'l':(-.14,-.38)} if i==1 else {'r':(.145,-.39),'l':(-.14,-.39)})
        f.on('GRETA',(1840,1190),d=-1,look=(-.7,.63),emo='sad' if i==2 else 'neutral')
    return S(SUN,V(1670,800,910),show,live=dict(tables=False),transition='in' if not i else False)
line(G,'c04_n1',*map(thanks,range(3)),cues=['you said it','by day'])
def window(f):
    q=f.u(.38,.67) if f.s.shot.action.endswith('2') else 0
    seat(f,'smile',look=(-.7+1.5*q,.45-1.25*q),face_yaw=-.32+.8*q)
    f.on('GRETA',(2050,1080),d=-1,look=(-.8,.62-.28*q))
    def sweet(c,r):
        x,y=r['hands']['r']
        oval(c,x,y-3,33,7,'fff7dd',2)
        poly(c,[(x-23,y-7),(x-15,y-38),(x+15,y-38),(x+23,y-7)],'f5b842',2)
        oval(c,x,y-38,16,5,'a84627',2)
        T.grasp(c,'KID37',r,'r')
    f.on('KID37',(1488,1110),emo='scared',look=(.85,-.37),reach={'r':(.14+.215*f.u(.55,.94)*q,-.55),'l':(-.16,-.38)},after=sweet)
line(G,'c04_n2',cafe('round',window,push=1.08,parallax='seats'),cafe(V(1770,756,1000),window,pan=(-26,0,.97)),cues=["you don't"])
def tray(f):
    x=1460+465*f.p
    k=f.k(1190)
    for w,dx in [('KID37',0),('BEN',-312)]:
        t=TFOR(w,x-1460,K.height(w,k))
        if dx:f.on(w,(x+dx,1190),'walk',t=t,emo='happy')
        else:f.put(1190,lambda c:T.hold(c,'KID37','tray',x,1190,TFOR('KID37',x-1460,K.height('KID37',k)),1,k,'walk',props=dict(food='lunch')))
def shoe(f):
    f.on('BEN',(1630,1160),d=-1,look=(-.6,.8),ankles={'l':(-.137,-.109),'r':(.083,-.039)})
    f.put(1159,lambda c:box(c,1514,1124,98,36,'a25838',6,3))
    def tie(c,r):
        for x,y in r['hands'].values():stroke(c,[(x,y),(1560,1108)],'fffbec',4)
    f.on('KID35',(1441,1160),'kneel',lean=.53,look=(.4,.95),reach={'r':(.268,-.16+.025*sin(6*pi*f.p)),'l':(.222,-.174)},after=tie)
def laugh(f):
    seat(f,'surprise',look=(-.92,0),mouth=.53*f.u(.57,.88),face_yaw=-.5,lean=.04*f.u(.45,.92))
openroom=dict(tables=False)
line(G,'c04_n3',S(SUN,V(1310,868,963),tray,pan=(465,0,1),live=openroom),
     S(SUN,V(1518,919,1148),shoe,live=openroom),cafe(V(1390,767,1180),laugh,'laugh',pan=(126,0,1)),cues=['somebody ties','people'])
def cap(c,r):
    x,y,h=r['head'];T.hat(c,x,y-.42*h,5.26*h,2)
def compliment(f):
    f.on('BEN',(1310,1190),emo='happy',look=(.8,-.35),mouth=.3*sin(pi*f.p),
         reach={'r':(.27,-.53-.19*f.u(.2,.63)),'l':(-.14,-.38)})
    f.on('KID35',(1620,1190),d=-1,after=cap,emo='scared',look=(-.95,.12))
def gift(f):
    f.on('BEN',(1310,1190),emo='happy',after=cap)
    def cold(c,r):
        x,y,h=r['head']
        oval(c,x-.83*h,y+.26*h,.13*h,.157*h,'df7661',1)
        for i in range(2):stroke(c,[(x-h*(1+.18*i),y+.12*h),(x-h*(1.04+.18*i),y+.26*h),(x-h*(1+.18*i),y+.39*h)],'fffbed',3)
    f.walk('KID35',1620,1920,1190,emo='sad',look=(.72,.6),after=cold)
line(G,'c04_n4',S(SUN,V(1460,788,822),compliment,live=openroom),S(SUN,V(1460,780,920),gift,live=openroom,pan=(177,0,1)),cues=['and he'])
def hats(f):
    # A softer value behind the puffs keeps the crowd readable without merging the faces.
    f.put(1020,lambda c:rect(c,0,0,2400,1350,'ffedbd',.27))
    def pile(c):
        r=T.ben_hats(c,1690,1170,f.t,-1,f.k(1170),reach=T.arms(-1,(.068+.066*sin(5*pi*f.p),-.555),(-.164,-.545)) if f.id=='c04_n5' else T.arms(-1,(.164,-.545),(-.164,-.545)),look=(-.76,-.32),**f.face('BEN','BEN'))
        if f.id=='c04_n5':
            a,b=r['hands']['l']
            oval(c,a,b+6,23,10,'f9eacf',2)
            T.grasp(c,'BEN',r,'l')
        f.s.rigs['BEN']=r
    f.put(1171,pile)
    # Finish speaking to Ben before looking back at the frightened pupil.
    glance=f.u(.80,.99) if f.id=='c04_z2' else 0
    def aside(c,r):
        if f.id not in ('c04_z1','c04_z2'):return
        from filmkit import core
        import ifnlib as I
        f.s.rigs.pop('ZADIE')
        ln=f.s.shot.line
        n=core._aligned_visible(ln,f.T)[0]
        if not n or glance:return
        x,y,h=r['head']
        x,y=c.user_to_device(x,y)
        h=abs(c.user_to_device_distance(h,0)[0])
        close=f.id=='c04_z2'
        tip=(x+(1.01 if close else .95)*h,y+(.32 if close else -.36)*h)
        bx,by=(tip[0]+279,195) if close else (837,193)
        TOP.append(lambda c:I.bubble(c,ln['text'],n,bx,by,tip,6,*core._bubble_size()))
    f.on('ZADIE',(1160,1170),'arms_crossed',after=aside,emo='sad',look=(.9-1.7*glance,.35),face_yaw=.36-.83*glance,face_roll=-.09*glance)
    f.on('KID35',(947,1060),emo='scared',look=(.97,.15))
    f.on('GRETA',(2010,1170),'sit',d=-1,face_yaw=-.35,look=(-.89,.2),reach={'l':(-.145,-.293),'r':(.08,-.29)},arms_front=True)
    f.put(1169,lambda c:T.chair(c,2010,1170,f.k(1170),-1))
def hatshot(v,**kw):return S(SUN,V(*v),hats,live=openroom,**kw)
line(G,'c04_z1',hatshot((1520,812,1340)))
line(G,'c04_b1',hatshot((1590,790,610)))
line(G,'c04_z2',hatshot((1190,700,697),pan=(-60,0,1)))
def hands(f,c):
    wood(c)
    T.shaking(c,960,550,f.t,k=1830/K.PPM)
line(G,'c04_n5',hatshot((1740,804,966),pan=(186,0,1.04),tilt=95),ins(hands,locked=True),cues=['under'])
def other(f):
    f.sit('GRETA','round_r','table',eat=False,over=dict(look=(-.85,.32)))
def witness(f):
    k=f.k(1190)
    f.put(1188,lambda c:T.chair(c,935,1190,k,-1))
    f.put(1190,lambda c:T.hold(c,'ZADIE','tray',935,1190,f.t,-1,k,
              props=dict(food='lunch'),emo='sad',look=(.9,.25),face_yaw=.42,
              reach={'l':(-.127,-.41),'r':(.127,-.41)},elbows={'l':(-.168,-.356),'r':(.168,-.356)}))
def approach(f):
    witness(f)
    q=f.u(.02,.94);x=295+1270*q;y=1220-80*ramp(x,1110,1500);k=f.k(y)
    seat(f,'smile',look=(.9,-.28));other(f)
    t=TFOR('OTIS',x-295,K.height('OTIS',k))
    f.put(1245,lambda c:T.hold(c,'OTIS','lunchbox',x,y,t,1,k,'walk' if q<1 else 'idle',emo='scared',look=(.43,.81)))
def offering(f):
    putting=f.s.shot.action.endswith('2')
    q=f.u(.56,.95) if putting else 1
    def give(c):
        x=1565
        k=f.k(1140);h=K.height('OTIS',k)
        # The box slides onto the near lip of the oval, then stays there.
        cx=1585+91*q+3*(1-q)*sin(12*pi*f.p);cy=886+19*q
        a=(cx-x)/h;z=(cy-1140)/h
        r=P.person(c,'OTIS',x,1140,f.t,1,k,emo='sad',look=(.43,.87),
                   face_yaw=.26,arms_front=True,lean=.039*q,reach={'l':(a-.10,z),'r':(a+.10,z)},
                   **f.face('OTIS','OTIS'))
        T.lunchbox(c,cx,cy,293)
        for lab in 'lr':T.grasp(c,'OTIS',r,lab)
        f.s.rigs['OTIS']=r
    f.put(1140,give)
    gaze=f.u(.03,.34) if f.id=='c04_o1' else 0
    seat(f,'surprise' if q==1 else 'neutral',face_yaw=.39-.83*gaze,look=(.7-1.4*gaze,.8-.65*gaze))
    other(f)
line(G,'c04_n6',S(SUN,V(586,941,1150),approach,pan=(989,0,1.03),live=dict(tables='round')),
     cafe(V(1650,837,690),offering,'look'),cafe(V(1688,827,655),offering,'look'),cues=['his name',"you didn't"])
line(G,'c04_o1',cafe(V(1649,767,646),offering,'look'))
def boxmeal(c):
    T.lunchbox(c,1676,905,293)
def still(f):
    witness(f)
    seat(f,'surprise',look=(-.7,.72),face_yaw=-.3,lean=.043*f.u(.2,.85));other(f)
    f.put(1130,boxmeal)
def flee(f):
    still(f)
    x=1565-1380*f.p;y=1140+80*f.u(.02,.26);k=f.k(y)
    f.on('OTIS',(x,y),'run',-1,z=1245,k=k,t=TFOR('OTIS',1565-x,K.height('OTIS',k),-1,'run'),emo='scared')
line(G,'c04_n7',S(SUN,V(1450,936,990),flee,live=dict(tables='round',mood='freeze',target=1755),pan=(-1140,64,1.088)),
     cafe(V(1170,745,1760),still,'freeze',pan=(-351,0,.99),push=1.09,parallax='seats'),
     cafe(V(1510,783,961),still,'freeze',pan=(116,0,1.02),push=1.09),cues=['four','and this'])
def bite(f):
    # Brock's left-hand reach and sandwich offset from c02_n1, slowing down after contact.
    chewing=f.s.shot.action.endswith('3')
    q=f.u(.46,.73)-.56*f.u(.85,.996) if chewing else 0
    # Start inside the same elbow bend used at the mouth.
    ex,wx=(-.15+.06*q,-.09+.11*q) if chewing else (-.113,-.12)
    def food(c,x,y,h):T.sandwich(c,x-29,y-11,h*.82,bite=True)
    f.sit('BEN','round_l','table',d=-1,eat=False,after=held(food,'l'),
          over=dict(emo='sad',look=(-.55,.55-.68*q),motion_yaw=-.15,face_yaw=-.31,lean=-.035*f.u(.14,.65),arms_front=True,
                    mouth=.3*abs(sin(16*pi*(1-f.p)**2))*q,
                    elbows={'l':(ex,-.407-.012*q)},reach={'l':(wx,-.485-.09*q),'r':(.125,-.42)}))
    other(f)
    f.put(1130,boxmeal)
def cheese(f,c):
    wood(c);oval(c,960,540,831,468,'fff4d2',16)
    T.sandwich(c,987,559,5910,bite=True,rot=-.12)
line(G,'c04_n8',cafe(V(1710,823,623),bite,'freeze'),ins(cheese),cafe(V(1720,793,501),bite,'freeze'),cues=["it's cheese",'worst'])
def leave(f):
    walking=f.s.shot.action.endswith('2')
    q=f.u(.06,.89) if walking else 0
    x=935-786*q;k=f.k(1190)
    f.put(1188,lambda c:T.chair(c,935,1190,k,-1))
    lift=1 if walking else f.u(.03,.35)
    z=-.41-.13*lift
    f.put(1190,lambda c:T.hold(c,'ZADIE','tray',x,1190,TFOR('ZADIE',935-x,K.height('ZADIE',k),-1),-1,k,
          'walk' if q else 'idle',props=dict(food='lunch'),emo='sad',mouth=0 if walking else .32*sin(pi*f.u(.39,.92)),
          reach={'l':(-.127,z),'r':(.127,z)},elbows={'l':(-.168,z+.054),'r':(.168,z+.054)},
          face_yaw=-.54 if walking else .42,look=(-.74 if walking else .86,.39)))
farewell=dict(tables='round',mood='freeze',target=1755)
line(G,'c04_n9',S(SUN,V(922,789,805),leave,live=farewell),
     S(SUN,V(846,888,1250),leave,live=farewell,pan=(-177,0,1),transition='out'),cues=['she just'])

# Discrete school days and separate favours in the montage.
NEW_TIME={'c04_n1_02','c04_n1_03','c04_n2_01','c04_n3_01','c04_n3_02','c04_n3_03',
          'c04_n4_01','c04_z1_01','c04_n6_01'}
# The bank surface is drawn in its own 1512x392 coordinate system on cache misses.
# Those records are not kids appearing in the room. Bank chairs are painted into
# that same surface, outside the seat recorder. Verified against all three rows.
_banks={'c04_n1_01','c04_n1_02','c04_n1_03','c04_n2_01','c04_n2_02',
        'c04_n3_01','c04_n3_02','c04_n3_03','c04_n4_01','c04_n4_02',
        'c04_z1_01','c04_b1_01','c04_z2_01','c04_n5_01','c04_n6_01'}
WAIVE={'POP':_banks,'SEAT_MISSING':_banks,
       # KID6/10 are on the untransformed back-row surface. Neither is under the speech.
       'BUBBLE_OVER_HEAD':{'c04_z1_01','c04_z2_01'}}
# Camera crossing Ben and Zadie during the approach, retreat and exact c01_n3
# pan. Observers enter or leave through the edge, Otis stays in clear view throughout.
WAIVE['HEAD_EDGE']={'c04_n6_01','c04_n7_01','c04_n7_02','c04_n7_03'}
