"""One lamp. Remember the hand that stopped."""
from ek_kit import *
from filmkit import core
import la_hands as hands

home='ek_home:night'
bed='ek_bedroom:night'
old='ek_bridge+gold'
match='ek_bridge+morning'
def cut(tag,*shots,cues=()):
    line(globals(),'c05_'+tag,*shots,cues=cues)

def lift(f):
    u=f.u(.26,.85)
    f.live(lift=u)
    def arm(c):
        T._arm(c,315,1045,788+48*u,856-291*u,23,'2879dc')
    f.put(800,arm)

def floor(f):
    f.live(blanket=False)
    def sleep(c):
        T.pillow(c,1298,1155,375)
        with C.at(c,879,1117,1,pi/2):
            P.person(c,'BEN',0,0,f.t,1,1.55,'idle',no_shadow=True,emo='sad',blink=int(f.id=='c05_n1'))
        T.blanket(c,1020,1124,465)
    f.put(1210,sleep)

cut('n1',S(bed,V(980,717,1140),lift,tilt=11),
    S(bed,'ruby',lambda f:f.live(lift=1),push=1.08),
    S(bed,V(1150,933,1375),floor,tilt=31),cues=['and there\'s','you take'])

def steps(f):
    # Alternate treads. Each planted shoe has a fixed mark on the staircase.
    phase=3*f.u(.02,.97)
    step=min(2,int(phase))
    q=phase-step
    x,y=416+81*phase,782+87*phase
    h=K.height('BEN',1.17)
    ankles={}
    for i,j in enumerate('lr'):
        swing=i==step%2
        start=max(0,step-1)
        tread=mix(start,step+1,smooth(q)) if swing else step
        dx=81*(tread-phase)+(i-.5)*28
        dy=87*(tread-phase)-13-(sin(pi*q)*23 if swing else 0)
        ankles[j]=(dx/h,dy/h)
    # The floor under the low shoe moves down only as that foot lands.
    # Keep the hips smooth while the support moves from tread to tread.
    delta=max(v for _,v in ankles.values())+13/h
    ankles={j:(u,v-delta) for j,(u,v) in ankles.items()}
    f.on('BEN',(x,y+h*delta),'walk',k=1.17,t=.5*phase,ankles=ankles,lace='clover',other_lace='open',
         travel=81*phase/h,stance=('rl'[step%2],),root_y=.016-.65*delta,
         look=(.65,.44),emo='sad')
def table(f):
    f.sit('MUM','mum',over=dict(emo='sad',look=(-.58,.39)))
    f.on('BEN',(673,1050),view='three',look=(.71,-.22),emo='sad')

cut('n2',S(bed,V(1282,1111,569),floor),S(home,V(507,587,1120),steps,pan=(113,226,1)),
    S(home,V(1112,676,1310),table,push=1.09),cues=['you go',"mum's"])
cut('b1',S(home,V(746,729,610),table))

def rise(f):
    f.on('MUM',(1160,1040),d=-1,root_y=.11*(1-f.u(.04,.42)),look=(.82,-.53),emo='sad')
def cabinet(f):
    u=f.u(.02,.64)
    f.live(cupboard=u)
    def pull(c,r):
        # A cord on the high left door, from the animated brass knob to her fist.
        x,y=r['hands']['r']
        a,b=1661+222*cos(2.12*u),460-26.64*sin(u*pi*.7)
        stroke(c,[(a,b),(x,y)],'5f332a',8)
        stroke(c,[(a,b),(x,y)],'ffc868',4)
        hands.grasp(c,'MUM',r,'r')
    f.on('MUM',(1528,1024),view='three',ra=(2.19-.34*u,.17),look=(.63,-.69),after=pull)
def small(f):
    f.on('BEN',(1350,1100),z=1130,view='three',look=(.56,-.77),emo='sad')
    f.live(cupboard=1)
def cradle(c,r):
    a,b=[r['hands'][j] for j in 'lr']
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    T.helmet(c,x,y-21,342,tiny=True)
    for j in 'lr':hands.grasp(c,'MUM',r,j)

def truth(f):
    f.live(cupboard=1,helmet=False)
    a=f.u(0,.73) if f.id=='c05_n3' and f.g.size=='medium' else 1
    mum=dict(emo='smile' if f.id=='c05_m1' else 'sad',look=(-.62,.28),view='three')
    if f.id in ('c05_m1','c05_m2','c05_m3'):
        mum['mouth']=core.speaking(f.s.shot,f.T)
        TOP.append(lambda c:None)
    f.on('MUM',(1680,1050),z=1130,d=-1,after=cradle,arms_front=True,
         reach={'l':(-.198,-.59+.085*a),'r':(.071,-.59+.085*a)},**mum)
    f.on('BEN',(1304,1090),z=1140,view='three',look=(.72,-.44),emo='sad')

def kitchen(x,y,w,**kw):return S(home,V(x,y,w),truth,**kw)
cut('n3',S(home,V(1220,582,890),rise,tilt=-64),S(home,V(1801,481,1197),cabinet,tilt=-38),
    S(home,V(1405,732,571),small),kitchen(1492,697,970),kitchen(1648,852,282,size='close',push=1.1),
    cues=['opens',"you're",'and she','and on'])
cut('n4',ins(lambda f,c:T.ins_two_knots(c,f.p,f.t)))
cut('m1',kitchen(1641,626,452,dlg=False),kitchen(1490,688,837,dlg=False),cues=['until'])

# Only the pre-birth memory uses this silhouette.
expecting=K.add('EK5_EXPECTING','MUM')
K.CAST[expecting]['body']=dict(K.CAST['MUM']['body'],belly=1.19)
def farewell(f):
    f.on(expecting,(400,969),view='three',emo='smile',look=(.86,.18))
    f.on('RUFUS_YOUNG',(732,999),d=-1,view='three',emo='smile',look=(-.69,-.17),
         la=(-.54-1.59*(1 if f.g.size=="close" else f.u(.33,.83)),-.22+.32*sin(f.p*4*pi)))
def tagged(f,c):
    # Preserve the shoulder hit and coat wipe, with the chin above both lapels.
    u=.34*f.u(0,.2)+.66*f.u(.48,.85)
    with T.at(c,960,540,1+.065*u):
        c.translate(-960,-540)
        T.ins_tagged.__wrapped__(c,u,f.t)
        poly(c,[(862,492),(960,548),(1058,492),(1098,1470),(822,1470)],'fff3d6',8)
        box(c,795,-255,330,521,'e4a378',82,8)
        oval(c,960,-258,485,459,'f3c39e',12)
        stroke(c,[(916,82),(962,95),(1002,84)],'663937',12)

def divided(f):
    f.on(expecting,(893,1100),view='three',look=(.74,.04),emo='sad')
    f.on('RUFUS_YOUNG',(1455,1100),d=-1,top='b3262e',helmet=False,view='three',emo='sad',look=(-.75,-.12))

cut('n5',S('ek_home:day+door',V(925,706,1770),farewell,mem=True,pan=(-55,0,1)),
    S('ek_home:day+door',V(581,669,812),farewell,size="close",mem=True),
    ins(tagged,mem=True),
    S(old,V(1180,866,1111),divided,mem=True,still=True),cues=['he said','and then','and nobody'])

def labour(f):
    def sack(c,r):
        x,y=r['hands']['l']
        oval(c,x+29,y+62,74,82,'b88758',5)
        poly(c,[(x-35,y-50),(x+30,y-48),(x+12,y+4),(x-10,y+5)],'bf935d',4)
        hands.grasp(c,'RUFUS_YOUNG',r,'l')
    f.walk('RUFUS_YOUNG',1322,380,1090,d=-1,top='b3262e',helmet=False,emo='focused',after=sack)
def row(f):
    def oar(c):
        r=f.s.rigs['RUFUS_YOUNG']
        a,b=sorted(r['hands'].values())
        dx,dy=a[0]-b[0],a[1]-b[1]
        end=(a[0]+7*dx,a[1]+7*dy)
        blade=(a[0]+5*dx,a[1]+5*dy)
        stroke(c,[blade,end],'59302a',61)
        stroke(c,[blade,end],'bf713b',53)
        stroke(c,[b,end],'59302a',21)
        stroke(c,[b,end],'ce8653',13)
        for j in 'lr':hands.grasp(c,'RUFUS_YOUNG',r,j)
    f.on('RUFUS_YOUNG',(1100,994),'row',k=1.5,z=990,top='b3262e',helmet=False)
    f.put(1122,oar)
    f.live(blanket=False,crown=False,bob=0)
def guard(f):
    f.on('RUFUS',(1355,1100),d=-1,crown=False,look=(-.76,.13),view='three')

cut('m2',kitchen(1633,639,468,dlg=False),S('ek_redtown:day',V(1060,817,1188),labour,pan=(-229,0,.98),mem=True,dlg=False),
    S('ek_boat:day',V(1042,832,1510),row,mem=True,dlg=False),
    S('ek_bridge+rain',V(1275,711,736),guard,mem=True,dlg=False),cues=['so he','up','it took'])

def atline(f):
    def iron(c,r):
        x,y,h=r['head']
        y-=.94*h*(1-f.u(.04,.67))
        with P.at(c,x,y,h):P.crown(c,False)
        release=f.u(.67,.99)
        for side in (-1,1):
            ex=x+side*h*(1.72+.81*release)
            ey=y-h*(1.37+release)
            for col,w in [('442532',.52),('8a1e32',.47)]:
                stroke(c,[(ex+side*h*.34,ey-2*h),(ex,ey)],col,w*h)
            T._arm(c,ex,ey,x+side*h*(.83+release*1.4),
                   y-h*(.95+release*1.5),.22*h,'8a1e32')
    rising=f.g.size=='close'
    f.on('RUFUS',(1306,1100),d=-1,view='three',look=(-.67,.56),crown=not rising,after=iron if rising else None)
cut('n6',S(old,V(1300,573,591),atline,size='close',mem=True,tilt=68),
    S(old,V(1200,1050,451),atline,mem=True),S(old,V(1010,815,1392),atline,mem=True,pan=(-135,0,.84)),
    cues=['line','so now'])
cut('b2',kitchen(1358,740,429))
cut('m3',kitchen(1630,642,478,dlg=False),kitchen(1470,691,931,dlg=False),cues=['and then'])

def choice(f):
    low=getattr(f.g,'eye_low',False)
    if not low and f.g.view[2]<2:
        for i,(x,y) in enumerate([(728,702),(853,736),(1553,708),(1673,725)]):
            d=1 if i<2 else -1
            f.on((P.WHITE if i<2 else P.RED)[14 if i==2 else i+8],(x,y),d=d,view='three',emo='shock',look=(.63*d,.22))
    reach=f.id=='c05_n8'
    a=(f.u(.05,.77) if f.g.size=='medium' else 1) if reach else 0
    f.on('BEN',(1065,1100),view='three',helmet=1,lace='open',emo='sad',look=(.46,.42))
    f.on('RUFUS',(1540 if low else 1350,1100),d=-1,view='three',look=(-.68,.59),emo='sad',
         teary=reach,reach={'l':(-.17-.244*a,-.323-.12*a)},arms_front=True)

def replay(x,y,w,**kw):
    return S(match,V(x,y,w),choice,live=dict(crowd=False,mood='frozen'),**kw)
def low(x,y,w,crowd=False,**kw):      # lead 2 Jan: from a child's eye height, sky and towns instead of planks
    g=S('ek_bridge_low+match',V(x,y,w),choice,live=dict(crowd=crowd,mood='frozen',light='morning',mist=.4),**kw)
    g.eye_low=True
    return g
cut('n7',low(1520,300,740),replay(1195,811,1239),low(1060,600,600),
    replay(1065,1068,246),cues=["there's somebody",'his helmet\'s','and his'])
cut('n8',low(1290,440,1330,'red'),replay(1135,862,385,size='close',still=True),
    low(1510,300,720,size='close',push=1.1),cues=["and you'd","he's wanted"])
def plates(f):
    f.live(fade=f.u(.02,.42),cupboard=1,helmet=False)
def shoe():
    g=SHOE(stage='ek_bridge_low+match',y=1112,BIG=dict(head_x=.111,face_roll=.47),live=dict(mood='frozen',crowd=False),SMALL=dict(helmet=.06,lace=False),tie=(.1,.73))
    paint=g.paint
    # Preserve the kit framing and lace. Bring the hip closer to shorten the reach.
    def tie(f):
        place=f.on
        def kneel(who,at,*args,**pose):
            if who=='RUFUS':
                at=(at[0]-.07*K.height(who,pose['k']),at[1])
                drop=1-f.u(0,.15)
                pose['reach']={j:(x+.07+.06*drop,y-.14*drop) for j,(x,y) in pose['reach'].items()}
            place(who,at,*args,**pose)
        f.on=kneel
        paint(f)
        f.on=place
    g.paint=tie
    return g
cut('n9',S(home,'plates',plates),shoe(),cues=['so he'])
def cake(f):
    f.live(cupboard=1,helmet=False)
    def shelf(c):
        halo(c,1830,585,252,214,'ffbf65',.37)
        for x in (1670,1986):
            poly(c,[(x,669),(x+47,669),(x,753)],'743f31',4)
        poly(c,[(1650,613),(2023,613),(2067,670),(1606,670)],'d69454',4)
        box(c,1606,668,461,25,'914b32',5,3)
        stroke(c,[(1611,670),(2061,670)],'ffc67d',4)
        oval(c,1822,647,106,17,'462637',0,.64)
        T.cake(c,1822,613,380)
    f.put(17,shelf)
    f.on('BEN',(1370,1100),z=1140,view='three',emo='sad',look=(.71,-.36))
cut('n10',S(home,V(1570,679,865),cake,still=True))

# Overhead sleeper turned 90 degrees. Arms lie along his sides under the
# quilt and the second crop intentionally shows his face and the quilt edge.
WAIVE={
    # Mum and young Rufus both wear White Town cream. Her plait, skirt and
    # pregnancy silhouette distinguish her from the boy in the white helmet.
    'LOOKALIKE':{'c05_n5_a1','c05_n5_a2'},
    'ARM_DIR':{'c05_n1_a3','c05_n2_a1'},
    'ELBOW':{'c05_n1_a3','c05_n2_a1'},
    'EDGE_CUT':{'c05_n2_a1'},
    'FEET_OFF_FLOOR':{'c05_n2_a2'}, # supported on treads above the kitchen floor
}
