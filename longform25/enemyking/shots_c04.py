"""Fifth Saturday. The other shoe."""
from ek_kit import *

def cut(tag,*shots,cues=()):
    line(globals(),'c04_'+tag,*shots,cues=cues)

rain=dict(crowd=False,mood='worried',rain=.31)
boy=dict(helmet=0,lace='clover',other_lace='open')

def witnesses(f):
    for i,(x,y) in enumerate([(630,739),(786,700),(1570,713),(1706,746),(1840,703)]):
        d=1 if x<1200 else -1
        f.on((P.WHITE if d==1 else P.RED)[14 if i==2 else i+5],(x,y),d=d,helmet=False if i%2 else 0,
             look=(.74*d,.27),view='three',emo='sad' if i%2 else 'focused',t=f.T+i)

def children(f):
    low=getattr(f.g,'eye_low',False)
    if not low and f.g.view[2]<2.6:witnesses(f)
    id=f.id[4:]
    down=f.u(.35,.78) if id=='r4' else 0
    unsure=id=='n2'
    y=dict(emo='sad' if id not in ('n1','b1') else 'neutral',look=(.77,-.22+down),view='three')
    if unsure:
        y.update(mouth=(.42*sin(pi*f.u(.16,.53)) if f.g.size=='close' else .56*abs(sin(5*pi*f.u(.34,.88)))))
    if not getattr(f.g,'solo',False):f.on('BEN',(1050,1100),**boy,**y)
    r=dict(emo='sad',look=(-.77,.14+down*.68),view='three')
    if id=='n4':
        a=f.u(.04,.41)
        r.update(view='front',motion_yaw=.12,face_yaw=-.43,reach={'l':(-.14,-.337),'r':(.16+.215*a,-.36-.405*a)},
                 elbows={'l':(-.119,-.482),'r':(.135+.123*a,-.49-.165*a)},look=(-.55,.15))
    if id in ('r2','r3','r4'):
        from filmkit import core
        r['mouth']=core.speaking(f.s.shot,f.T)
        if f.g.view[1]<1000:
            TOP.append(lambda c:None)  # spin_world fills this slot for split dialogue
    if low and id=='n3':return
    f.on('RUBY',(1430 if low else 1350,1100),d=-1,**r)

def kids(x,y,w,**kw):
    return S(BR,V(x,y,w),children,live=rain if w>=760 else dict(rain=.31),**kw)

def me(**kw):return kids(1082,820,375,size='close',**kw)
def her(**kw):return kids(1318,788,375,size='close',**kw)
def both(**kw):return kids(1200,818,652,**kw)
# Lead 2 Jan: half of the talk from a child's eye height: rail, river, both towns and the rainy sky instead of bare planks.
def low(x,y,w,crowd,**kw):
    g=S('ek_bridge_low+match',V(x,y,w),children,live=dict(rain=.31,crowd=crowd,mood='worried',mist=.35),**kw)
    g.eye_low=True
    return g
def me_low(**kw):return low(1060,612,640,'white',size='close',**kw)
def her_low(**kw):
    g=low(1338,540,660,False,size='close',**kw)
    g.solo=True
    return g
def both_low(**kw):return low(1225,618,1080,'white',**kw)

cut('n1',kids(1200,808,1440,push=1.1),both_low(push=1.06),her(),kids(1350,897,205,push=1.08),
    cues=["she's got","she isn't","and there's"])
cut('b1',me_low())
cut('r1',her_low(pan=(0,0,1.02)))
cut('n2',me_low(),both(),cues=['something'])
cut('r2',her_low(dlg=False),both_low(dlg=False),cues=['it squeaks'])
cut('n3',S('ek_bedroom:night','bed',lambda f:None,live=dict(sleep='BEN'),pan=(64,0,1.04)),me_low(still=True),cues=['three'])

def crowded(f):
    for i,(x,y) in enumerate([(265,741),(433,852),(600,970),(825,1060),(1070,1110),(1330,1080)]):
        f.on(P.RED[i],(x,y),'sit',d=1 if i%2 else -1,k=.69 if i<3 else .87,
             helmet=False,blink=1,emo='sleep',lean=.18*(-1)**i,face_roll=.21*(-1)**i)
    f.live(table=False)

def give(f):
    offer=f.u(.03,.48)
    take=f.u(.58,.98)
    # Both palms meet on the ring before the king lets go.
    f.on('ADVISER',(792,1090),props=False,emo='sad',look=(.76,.2),
         reach={'r':((90+102*offer-61*take)/605,(-210-104*offer-18*take)/605)})
    f.on('TEACHER',(552,1080),helmet=False,emo='sad',look=(.78,.15))
    f.on('RUFUS',(1210,1090),d=-1,view='three',look=(-.6,.41),
         reach={'l':((-127-84*offer+94*take)/653,(-241-73*offer+88*take)/653)})
    def ring(c):
        who,hand=('RUFUS','l') if f.p<.53 else ('ADVISER','r')
        x,y=f.s.rigs[who]['hands'][hand][:2]
        T.key(c,x,y+30,550)
    f.put(1091,ring)

cut('n4',kids(1242,846,764),S('ek_redtown:night+rows2','rows',lambda f:None,live=dict(rows=2)),
    S('ek_home:night',V(842,824,1480),crowded,pan=(-157,0,1.025)),
    S('ek_redtown:night+rows2',V(911,640,1140),give),
    S('ek_boat:night+sleep','boat',lambda f:None,pan=(-42,0,1.02)),
    cues=['the red','they sleep','and the king','he sleeps'])
cut('r3',both(dlg=False),her_low(dlg=False),cues=['we ask'])
cut('b2',me_low())
cut('r4',both_low(dlg=False),kids(1050,1074,317,dlg=False),cues=['laces'])

def king(f):
    witnesses(f)
    f.on('BEN',(1050,1100),view='three',look=(.7,-.65),emo='sad',**boy)
    f.on('RUFUS',(1350,1100),d=-1,view='three',look=(-.6,.4+.31*f.u(.34,.76)))

def pillows(f):
    for i,x in enumerate(range(490,2111,270)):
        a=f.u(.08+i*.077,.47+i*.078)
        f.on(P.RED[9+2*i],(x,1075+24*(i%2)),'pillow',-1,helmet=False,emo='sad',
             lean=-.21*(1-a),look=(-.33,.66-.5*a),root_y=.14*(1-a),
             elbows={j:(sign*.172,-.365-.061*a) for j,sign in zip("lr",(-1,1))},
             reach={j:(sign*.164,-.32-.21*a) for j,sign in zip('lr',(-1,1))})

def retreat(f):
    a=f.u(.08,.91)
    f.on('BEN',(1050,1100),view='three',**boy)
    # The near boot is planted. Only the far boot leaves the planks.
    f.on('RUFUS',(1350+56*a,1100),d=-1,view='three',
         ankles={'l':(-.056-.108*a,-.0385),'r':(.056+.108*a,-.0385-.073*sin(pi*a))})

cut('n5',S(BR,V(1191,730,892),king,live=rain,tilt=18),
    S(BR,V(1330,1058,447),retreat,live=dict(rain=.31),pan=(38,0,1)),
    S('ek_redtown:night+rows1',V(850,814,1200),pillows,pan=(659,0,.9),live=dict(rows=1)),
    cues=['and he takes','and behind'])

def toss(f):
    witnesses(f)
    p=f.u(.31,.98)
    lift=f.u(.33,.72)
    grip=f.u(.01,.19)
    release=f.u(.3,.59)
    rim=741-62*f.u(.19,.31)

    for i,s in enumerate((-1,1)):
        hand='r' if s<0 else 'l'
        reach=(-s*.285,-.427-.335*lift)
        if i==0:
            reach=((83+22*grip+17*release)/397,
                   mix(mix(-217,rim+12-1100,grip),-306,release)/397)
        f.on(P.WHITE[i],(1100+s*162,1100),d=-s,helmet=0,look=(-s*.36,-.7),emo='happy',
             reach={hand:reach},arms_front=True)
    f.on('BEN',(1100,1090-334*p-42*sin(pi*p)),k=f.k(1090),z=1099,emo='sad',look=(.54,.2),no_shadow=True,
         ra=(.5+.52*p,-.3),la=(-.62-.12*p,.2),
         ankles={'l':(-.061-.09*p,-.038-.035*p),'r':(.061+.053*p,-.038-.012*p)})
    f.put(1240,lambda c:T.helmet(c,1100-245*p,rim-432*p-161*sin(pi*p),340,rot=-3*p,strap=False))

def leaving(f):
    witnesses(f)
    f.walk('RUBY',1240,2100,1100,emo='sad',view='three')

carry=CARRY(BR,people=P.WHITE[:2],x=1100,y=1100,HERO=dict(emo='sad',mouth=.01,reach={},lean=.01,look=(.75,.57)),live=rain)
def land(f,paint=carry.paint):
    witnesses(f)
    paint(f)
carry.paint=land
carry.view=V(1100,729,597)
carry.still=True
cut('n6',S(BR,V(1100,704,1350),toss,air=True,live=rain,tilt=-108),
    S(BR,V(1480,876,1050),leaving,pan=(280,0,.97),spin=pi,live=rain),carry,
    cues=['and for','somebody'])

# Pendant macro excludes Ruby's eyes intentionally. The sleepers are turned
# sideways under bedding, with their local origins at the foot of each bed.
WAIVE={
    'HEAD_EDGE':{'c04_n1_a4'},
    'FEET_OFF_FLOOR':{'c04_n3_a1','c04_n4_a5','c04_n4_a3'}, # stair treads above floor polygon
    'ELBOW':{'c04_n3_a1'},
    'ARM_DIR':{'c04_n3_a1','c04_n4_a5','c04_n4_a1'}, # Ruby points behind herself
    'BUBBLE_FLIP':{'c04_r2_a2'}, # pinned bubble, the head passes its centre during the push
    'FROZEN':{'c04_n6_a3'}, # intentional still reaction on shoulders
}

BUBBLE_AT['c04_r3_a1']=(560,150,52)
BUBBLE_AT['c04_r2_a2']=(1330,850,52)
