"""The empty frame and Ben's new job."""
from wk_kit import *
G=globals()
HALL='wk_stairs:dusk'
KITCHEN='wk_kitchen:dusk+birthday'
SCHOOL='wk_street:day+school'

def yarn(f):
    loop=f.g.view[0]<400
    u=f.u(.14,.88)
    def needle(c,r):
        x,y=r['hands']['r']
        stroke(c,[(x,y),(x+18,y+39),(468,1020),(507,993)],T.red,5)
        T.knitting(c,x-31,y+7,105)
        for a in 'lr':grasp(c,'GRANDMA',r,a)
    f.on('GRANDMA',(278,1200),emo='smile' if not loop or u<.4 else 'sad',
         reach={'l':(.06,-.54),'r':(.21,-.54+.025*sin(14*f.p))},after=needle)
    def show(c,r):
        x,y=r['hands']['l']
        w=(544-x)*320/74
        T.cape(c,544,y+w*411/320,w)
        for a in 'lr':grasp(c,'BEN',r,a)
    spread=.094 if loop else .047+.047*u
    f.on('BEN',(544,1200),d=-1,emo='sad',look=(-.78,.47),motion_yaw=0,elbows={'l':(-.19,-.51),'r':(.19,-.51)},
         reach={'l':(-spread,-.62),'r':(spread,-.62)},after=show)

def name(f):
    tuck=f.u(.69,.98)
    def wool(c,r):
        x,y=r['hands']['l']
        w=196-12*tuck
        T.cape(c,544,y+w*411/320,w)
        for j in (-1,1):
            poly(c,[(544+j*(544-x-6),y+4),(544+j*(544-x-16*tuck),y+7),
                    (544+j*(544-x-18*tuck),y+7+38*tuck)],"ba213c",0)
        for a in 'lr':grasp(c,'BEN',r,a)
    f.on('BEN',(544,1200),emo='sad',look=(0,.92),motion_yaw=0,
         root_y=.05*tuck,lean=0,elbows={a:(j*.099,-.55+.04*tuck) for a,j in zip('lr',(-1,1))},
         reach={a:(j*(.051-.014*tuck),-.62-.025*tuck) for a,j in zip('lr',(-1,1))},after=wool)
line(G,'c02_n1',S(HALL,V(461,947,1110),yarn,transition='in'),
     S(HALL,V(388,867,714),yarn),S(HALL,V(544,1006,126),name,pan=(0,-110,.205)),cues=['grandma','it says'])

def climb(f):
    step=1+6*f.p
    n=int(step)
    u=step-n
    hub=step-.5
    x,y=665+90*hub,1160-40*hub
    h=K.height('BEN',f.k(y))
    plant,swing=('l','r') if n%2 else ('r','l')
    def foot(j,lift=0):
        return (j-hub)*90/h,(hub-j)*40/h-.0385-lift/h
    f.on('BEN',(x,y),'walk',t=step*.545,emo='sad',look=(.7,-.8),motion_yaw=1.14,
         ankles={plant:foot(n),swing:foot(n-1+2*smooth(u),59*sin(pi*u))},
         no_shadow=True,foot_roll={},root_y=.052-.022*sin(pi*u),stance=(plant,))
def frame(f):
    def glass(c):
        c.save()
        c.rectangle(1750,188,200,146)
        c.clip()
        c.push_group()
        P.person(c,'BEN',1850,627,f.t,-1,460/K.height('BEN'),emo='sad',motion_yaw=-.25,look=(0,.6))
        c.pop_group_to_source()
        c.paint_with_alpha(.29*f.u(.1,.75))
        c.restore()
    f.put(8,glass)
def shoulder(c):
    oval(c,31,1060,346,328,'215fc6',12)
    oval(c,-114,494,371,440,'432c27',12)
line(G,'c02_n2',S(HALL,V(735,865,1200),climb,'wide',pan=(527,-247,1.05)),
     S(HALL,'p_tractor',lambda f:None,live=dict(glow=lambda f:sin(pi*f.p))),
     S(HALL,'p_train',lambda f:None,parallax=shoulder),
     S(HALL,V(1850,277,540),frame,pan=(0,19,1.08)),cues=['mom','grandma','and at'])

def cake(f):
    bow=f.g.view[0]>1300
    u=f.u(.1,.74)
    f.on('MOM',(1000,1090),emo='sad',look=(1,.08),motion_yaw=.55)
    def server(c,r):
        x,y=r['hands']['l']
        stroke(c,[(x,y),(x-40,y-29)],'86432e',10)
        poly(c,[(x-42,y-24),(x-23,y-44),(x-95,y-65)],'cdd6dc',3)
        grasp(c,'DAD',r,'l')
    f.on('DAD',(1435,1090),d=-1,emo='smile' if bow else 'sad',lean=-.19*sin(pi*u) if bow else 0,
         motion_yaw=-.4,reach={'l':(-.19,-.5-.095*(1 if bow else u))},after=server)
    f.put(1141,lambda c:B.cake(c,1490,926,191,f.t,int(bow and u>.5)))
line(G,'c02_n3',S(KITCHEN,V(1215,748,915),cake,live=dict(homework=False)),
     S(KITCHEN,V(1435,746,704),cake,live=dict(homework=False)),cues=['so dad'])

def squeeze(stage):
    def scene(f):
        u=f.u(.14,.79)
        q=u if stage==0 else 1
        crush=u if stage==1 else float(stage==2)
        X=1138-78*(1-q)-31*(stage==2)
        Y=745+11*(stage==2)
        def reach(who,x,a,b):
            h=K.height(who,f.k(1100))
            return ((a-x)/h,(b-1100)/h)
        def cuff(c):
            c.push_group()
            r=P.person(c,"BEN",999,1100,f.t,1,f.k(1100),emo="shock" if crush>.43 else "sad",
                       look=(.78,.77),reach={"r":reach("BEN",999,X,Y)},arms_front=True)
            x,y=r["hands"]["r"]
            # Keep the round hand, turning it edge-on as the cuff collapses.
            c.save()
            c.set_operator(cairo.OPERATOR_CLEAR)
            c.arc(x,y,18,0,2*pi);c.fill()
            c.restore();c.pop_group_to_source();c.paint()
            box(c,x-34,y-15+4*crush,33,30-8*crush,"387ae4",3,2)
            c.save();c.translate(x+16*crush,y);c.scale(1+1.5*crush,1-.62*crush)   # a wide pancake of skin
            ball(c,0,0,18,"BEN");c.restore()
        f.put(1099,cuff)
        gap=36-10*crush
        f.on('ROSIE',(1283,1100),d=-1,emo='focused' if stage==1 else 'sad',look=(-.79,.72),
             reach={a:reach('ROSIE',1283,1138+48*(1-q)+87*(stage==2),745+j*gap+120*(stage==2)) for a,j in zip('lr',(-1,1))})
        f.put(1141,lambda c:B.cake(c,1490,926,191,f.t,1))
    return scene
line(G,'c02_n4',*[S(KITCHEN,v,squeeze(i),live=dict(homework=False)) for i,v in enumerate(
    [V(1150,771,861),V(1138,713,541),V(1077,748,715)])],cues=['she holds','now'])

def leave(f):
    def walk(c):
        for who,x in [('BEN',619),('ROSIE',435)]:
            k=f.k(1200)
            t=.56*f.p
            dx=M.pose('walk',t,1,who)['travel']*K.height(who,k)
            if who=='BEN':P.person(c,who,x+dx,1200,t,1,k,'walk',outside=True,emo='shock',look=(-1,.3))
            else:T.door(c,x+dx,1200,t,1,k)
    f.put(1250,walk)

def arrival(mode):
    def scene(f):
        u=f.u(.1,.85)
        pov=mode=='pov'
        handoff=mode=='box'
        if mode=='arrive':
            for who,x in [('GRANDMA',366),('DAD',536),('MOM',711)]:
                f.walk(who,x-212,x,1040,speed=.42,emo='shock')
        else:
            for who,x in [('GRANDMA',550),('DAD',740),('MOM',930)]:
                f.on(who,(x,1050),emo='sad',look=(.95-u if pov else .84,.14),motion_yaw=.7*(1-u) if pov else .63)
        if not pov:
            def lunch(c,r):
                T.held(c,r,'lunch','l')
            f.on('BEN',(1180 if not handoff else 1067,1100),outside=True,emo='shock' if not handoff else 'sad',
                 after=lunch if handoff else None,reach={'l':(-.16,-.52+.14*u)} if handoff else {})
        def leaf(c):
            if pov:
                P.person(c,'ROSIE',1210,1050,f.t,-1,f.k(1050),emo='sad',motion_yaw=-.7*(1-u))
                return
            k=f.k(1100)
            c.push_group()
            r=T.door(c,1510 if handoff else 1395,1100,f.t,1,k,'idle',emo='shock' if mode=='arrive' else 'sad',
                     motion_yaw=.53-1.11*u if mode=='arrive' else -.43,look=(-.9,.1))
            x,y=r['hands']['l']
            # Cut the glass out of the leaf so the single Ben behind it shows through.
            if not handoff:
                c.save()
                c.set_operator(cairo.OPERATOR_DEST_OUT)
                for dx in (-122,-71):rect(c,x+dx*k,y-185*k,44*k,111*k,"ffffff",.91)
                c.restore()
            c.pop_group_to_source()
            c.paint()
        f.put(1110,leaf)
    return scene

def window(c):
    for x in (-90,1790):box(c,x,-80,220,1240,'3f7a5c',6,8)
    for y in (-105,949):box(c,-80,y,2100,242,'4f8f6e',8,6)
    rect(c,940,100,39,890,'3f7a5c')
line(G,'c02_n5',S('wk_stairs:day',V(446,934,971),leave,live=dict(door='gone'),pan=(103,0,.84)),
     S(SCHOOL,V(974,837,1554),arrival('arrive')),cues=['she forgets'])
line(G,'c02_m1',S(SCHOOL,V(1075,798,1320),arrival('mom')))
def spares(f,c):
    blur(c,'d9efff','94bcd6')
    T.bag(c,586,1081,731)
    u=f.u(.30,.62)                          # the list slides in from below, whole
    if u>0:T.notebook(c,1320,544+1150*(1-u)**2,651,'excuses')
line(G,'c02_n6',S(SCHOOL,V(877,753,1140),arrival('pov'),parallax=window),
     S(SCHOOL,V(1080,843,1410),arrival('box')),ins(spares),cues=['so','a bag'])
def excuse(f):
    u=f.u(.38,.84)
    def read(c,r):
        T.held(c,r,'bag','l')
        x,y=r['hands']['r']
        T.notebook(c,x+41,y,100,'excuses')
        grasp(c,'BEN',r,'r')
        x,y=r['hands']['l']
        x-=59+56*u
        y+=19+(1087-y)*u**2
        stroke(c,[(x-22,y),(x,y),(x+6,y-15)],T.ink,14)
        stroke(c,[(x-22,y),(x,y),(x+6,y-15)],T.gold,8)
    f.on('BEN',(979,1100),outside=True,look=(.68,.81),reach={'l':(-.18,-.39),'r':(.23,-.52)},after=read)
    f.on(P.TOWN[4],(1410,1100),d=-1,emo='sad',look=(-.88,.18))
line(G,'c02_b1',S(SCHOOL,V(1181,846,1254),excuse))
# Looked at every one: the feet are placed on the steps by hand (climb), the cape's letters stand on slanting wool,
# she holds the door behind her on purpose, and n6_01 looks through the pane of that door.
WAIVE={'FEET_OFF_FLOOR':{'c02_n2_01'},'FOOT_SLIDE':{'c02_n2_01'},'HANDS_LOW':{'c02_n2_01'},'TEXT_OUT':{'c02_n1_02'},
 'ARM_DIR':{'c02_n5_02'},'CUT_JUMP':{'c02_n6_02'},'CUT_GONE':{'c02_n6_01','c02_n6_02'}}

# Looked at: the bubble hangs on the free side, away from the other face; the anvil on the homework is alone in its picture on purpose.
for _k,_v in {'TAIL_BEHIND':{'c02_b1_01'}}.items():WAIVE.setdefault(_k,set()).update(_v)

# c02_n1_03: the camera starts on the letters of the cape and pulls back to Ben's face on purpose; looked at large.
for _k,_v in {'HEAD_EDGE':{'c02_n1_03'},'TEXT_OUT':{'c02_n1_03'}}.items():WAIVE.setdefault(_k,set()).update(_v)
