"""Sixth Saturday. Refusal, collapse and the first links in the rescue."""
from ek_kit import *
from la_core import box, oval, poly, line as stroke
from math import atan
from copy import copy

ns=globals()
deck='ek_bridge'
low='ek_bridge_low'
side='ek_bridge_side'
last='ek_bridge_last'
end='ek_bridge_redend'
mill='ek_mill'
Y='BEN'
R='RUFUS'
G='ADVISER'

def cut7(id,*shots,cues=()):
    line(ns,'c07_'+id,*shots,cues=cues)

def view(stage,x,y,w,paint=lambda f:None,**kw):
    return S(stage,V(x,y,w),paint,**kw)

def move(g,fn):
    g.follow=lambda t,d:fn(smooth(clamp(t/d)))
    return g

def boy(f,sitting=False):
    f.on(Y,(1200,1110),'sit' if sitting else 'idle',helmet=False if sitting else 0,
         k=1,view='three',emo='focused' if sitting else 'sad',lace='clover',look=(.78,-.18))
    if sitting:f.put(1112,lambda c:T.helmet(c,1068,1066,262,rot=-.25,strap=False))

def banks(f):
    f.on(Y,(1200,656),'sit' if f.id!='c07_n1' else 'idle',k=.096,helmet=0 if f.id=='c07_n1' else False,z=601)
    if f.id=='c07_n1':f.on(R,(2150,662),d=-1,k=.099,z=601)

def lane(f,d,stage=low):
    # Keep the deck and both rails on the correct half of the bridge.
    v=copy(A.VIEW[stage])
    v.X0=19*d
    scene=copy(f.s)
    def layer(z,paint):
        if z==4:f.put(z,lambda c:A.deck(c,v,'storm'))
        elif z==6:f.put(z,lambda c:A.rail_paint(c,v,'storm'))
        else:f.put(z,paint)
    scene.put=layer
    A.live(scene,flags=False)
    f._live=True

def machines(f):
    lane(f,-1,deck)
    # Two offset files. Their front wheels turn through travel / drum radius.
    u=f.u(.16,.98) if f.id=='c07_n4' else 0
    for j in range(8):
        row=j//4
        x=226+485*(j%4)+row*178+245*u
        m=103+row*18
        f.put(694+row*265,lambda c,x=x,m=m,row=row,j=j:
              A.steamroller(c,x,694+row*265,m,f.T,1,245*u/m,seed=j))

def king_end(f):
    f.on(R,(1478,1000),d=-1,k=.96,emo='sad',look=(-.83,.28),view='three')

cut7('n1',
    move(view(side,1100,636,2130,banks,live=dict(crowd=True,rollers=.45)),lambda u:(1065+250*u,650-49*u)),
    view(deck,1200,934,996,boy,tilt=32),
    view(deck,1130,656,2240,machines,pan=(43,0,1)),
    view(deck,1701,667,749,machines,pan=(65,0,1)),
    view(end,1240,712,1330,king_end,live=dict(crowd='red'),parallax='shoulder'),
    view(end,1510,954,642,king_end,tilt=34),
    cues=["you're","behind","and they're","and at","he's got"])

def step(f):
    u=f.u(.03,.38)*(1-f.u(.67,.99))
    f.on(Y,(1200,1110),k=1,helmet=0,lace='clover',view='three',
         ankles={'l':(-.087,-.04),'r':(.106+.087*u,-.04-.109*u)},foot_roll={'r':-.28*u})

def shouts(f):
    lane(f,-1)
    for i,(x,y) in enumerate([(750,975),(984,923),(1245,964),(1490,934),(1660,1002),(883,1140),(1151,1170),(1442,1140)]):
        v=.5+.5*cos(8*f.T+i*.5)
        f.on(P.WHITE[i],(x,y),'shout',k=.78 if i<5 else 1,helmet=i%3==0,
             ra=(1.8+.76*v,.76) if i%3 else (.56,.35),la=(-.6,-.34) if i%3 else (-1.97-.5*v,-.63),view='three',mouth=.35+.62*v,look=(.82,.16))
cut7('n2',view(low,1243,1052,393,step,push=1.09),
     view(low,1150,812,1030,shouts,live=dict(crowd='white',mood='shout'),pan=(98,0,1.01)),
     view(low,1314,822,652,shouts,shake=.44),cues=['and the whole','go on'])

def uncover(f):
    a=f.u(.04,.37)
    b=f.u(.28,.87)
    x=1200-133*f.u(.24,.73)
    y=798-51*a+319*b*b
    release=f.u(.51,.83)
    wrist_x=max(-92,x-1247+124*b)+39*release
    wrist_y=min(-121,y+26-1110)
    def lid(c,r):
        T.helmet(c,x,y,276,rot=-.25*b,strap=b<.85)
        P.LH.grasp(c,Y,r,'l')
    f.on(Y,(1200,1110),k=1,motion_yaw=.18,face_yaw=.32,emo='focused',look=(.78,-.18),lace='clover',
         reach={'l':(wrist_x/322,wrist_y/322),'r':(.17,-.37)},
         elbows={'l':(-.193-.059*sin(pi*b),-.79+.292*b),'r':(.178,-.505)},after=lid)

def sit(f):
    u=f.u(.03,.71)
    f.on(Y,(1200,1110),'sit',k=1,view='three',emo='focused',lace='clover',look=(.78,-.18),
         root_y=.324*u,lean=-.085*u,ankles={'l':(-.081+.354*u,-.045),'r':(.092+.202*u,-.04)},
         foot_roll={j:-1.1*u for j in 'lr'},reach={'l':(-.129,-.355+.321*u),'r':(.21,-.37+.20*u)})
    f.put(1112,lambda c:T.helmet(c,1068,1066,262,rot=-.25,strap=False))
cut7('n3',view(deck,1159,872,703,uncover),
     view(deck,1192,944,780,sit,tilt=48),cues=['and you'])
cut7('b1',view(deck,1244,943,486,lambda f:boy(f,True),still=True))

def order(f):
    u=f.u(.52,.71)
    f.on('BERTRAM',**A.KING,ra=(.35+1.33*u,.19),look=(.81-.55*sin(pi*f.p),-.22),view='three')
cut7('t1',view('ek_bridge_whiteend',967,465,501,order,live=dict(crowd='white'),pan=(12,0,1)))

def breaking(f):
    # Only the roller lane goes first. Keep a narrow strip of near boards
    # across the failed spans until the last runner clears the centre.
    v=A.VIEW[side]
    scene=copy(f.s)
    def layer(z,paint):
        if z==602:
            def rail(c):
                c.save()
                gap=45+225*f.u(.08,.38)
                c.rectangle(0,0,1200-gap,1350)
                c.rectangle(1200+gap,0,1200-gap,1350)
                c.clip();paint(c);c.restore()
            f.put(z,rail)
        else:f.put(z,paint)
    scene.put=layer
    A.live(scene,rollers=.86,broken=.045+.67*f.p,flags=False)
    f._live=True
    def path(c):
        for j in range(-65,65):
            a=j*.5
            pts=[v(X,A.dh(v,X),Y) for X,Y in ((a,7),(a+.5,7),(a+.5,0),(a,0))]
            poly(c,pts,'bca892' if j<0 else 'a86350',.65)
            stroke(c,pts[2:],'654139',3)
    f.put(601,path)
    for d,team in ((-1,P.WHITE),(1,P.RED)):
        for j in range(4):
            n=team[j+6]
            t=j*.18+(f.p-1)*1.08
            travel=M.pose('run_scared',t,d,n)['travel']-M.pose('run_scared',.18*j,d,n)['travel']
            X=d*(7+j*2.28)+travel*K.height(n)/K.PPM
            Y=6-j*1.6
            f.on(n,v(X,A.dh(v,X),Y),'run_scared',d,t=t,k=v.p(Y)/K.PPM,z=605+j,helmet=j%2==0)
    f.on('BEN',(1200,656),'sit',k=.096,helmet=False,z=610)

cut7('n4',view(deck,1331,778,1320,machines,shake=.46,pan=(151,18,1)),
     S('ek_under','crack',lambda f:None,live=dict(crack=lambda f:f.u(0,.44),broken=lambda f:.24*f.u(.4,1),dust=lambda f:sin(pi*f.p)),shake=.43),
     move(view(side,906,719,853,breaking),
          lambda u:(568+1034*u,719-35*u)),cues=['the first','and then'])

def flee(f):
    # Stagger the near and far files, in opposite directions.
    for d,team in ((-1,P.WHITE),(1,P.RED)):
        for j in range(4):
            k=.52+.065*j
            n=team[j+6]
            t=f.p*1.27+j*.18
            xx=(M.pose('run_scared',t,d,n)['travel']-M.pose('run_scared',j*.18,d,n)['travel'])*K.height(n,k)
            f.on(n,(1200+d*(206+j*168)+xx,905+j*59),'run_scared',d,k=k,t=t,helmet=j%2==0)
    boy(f,True)

def race(f,d):
    lane(f,d)
    team=P.WHITE if d<0 else P.RED
    for j in range(5):
        n=team[10+j]
        t=.29*j+f.p*1.43
        k=.67+.083*j
        x=1200+d*(-493+[-162,51,302,-72,170][j])+(M.pose('run',t,d,n)['travel']-M.pose('run',.29*j,d,n)['travel'])*K.height(n,k)
        f.on(n,(x,938+j*62),'run',d,k=k,t=t,helmet=j%2==1,emo='shock')
def chase7(d):
    return move(view(low,1200,910,1250,lambda f:race(f,d)),lambda u:(1200+d*(-369+759*u),950))

def vendor(f,tip=False):
    for i,(x,y) in enumerate([(1080,860),(1330,980),(1118,1090)]):
        receive={}
        if tip and i==2:
            v=f.u(.48,.87)
            receive=dict(reach={'l':(-.13-.17*v,-.37-.38*v),'r':(.15,-.42)},
                         arms_front=True,motion_yaw=-.22)
        f.on(P.RED[19+i],(x,y),d=-1,k=.79+.1*i,helmet=i==1,emo='shock' if not tip else 'happy',look=(-.8,.1),**receive)
    if not tip:
        f.walk('HOTDOG',236,854,1050,move='run',stop='idle',k=1,food=True,emo='shock')
    else:
        u=f.u(.06,.46)
        def serve(c,r):
            x,y=r['hands']['l']
            with P.at(c,x+63-109*u,y-18,1,-.35*u):
                box(c,-65,-18,142,43,'fff8e7',10,3)
                stroke(c,[(-62,9),(75,9)],'a83629',5)
            P.LH.grasp(c,'HOTDOG',r,'l')
        f.on('HOTDOG',(854,1050),k=1,food=True,cap=False,emo='happy',motion_yaw=0,face_yaw=.45,
             reach={'l':(-.174-.099*u,-.935-.036*u),'r':(.19+.156*f.u(.4,.8),-.46-.114*u)},
             elbows={'l':(-.244,-.789),'r':(.21,-.415)},after=serve)
def stranded(f):
    # Same two files as the side view. The drivers have scrambled out onto
    # the boiler tops. The water clips the drums as they settle into the mud.
    banks(f)
    v=A.VIEW[side]
    for j in range(8):
        depth=(22,6)[j%2]
        X=-15.5-(3-j//2)*5.6+1.4*(j%2)
        x,y=v(X,-.1,depth)
        m=v.p(depth)
        sink=.29+(.28+.041*(j%3))*f.u(0,.83)
        def wreck(c,x=x,y=y,m=m,j=j,sink=sink):
            A.steamroller(c,x,y,m,f.T,1,5.16,sink,driver=False,smoke=.5,seed=j)
            P.person(c,P.WHITE[20+j],x+.16*m,y+(sink*1.7-2.13)*m,f.T,1,m/K.PPM,
                     'idle',helmet=True,emo='angry',la=(-.55,-.49),ra=(1.62+.31*sin(f.T*5+j),.69))
            A.wade(c,x,y+.08*m,m,'storm',f.T)
        f.put(597+j%2,wreck)

cut7('n5',view(deck,1200,910,1800,flee,pan=(0,0,.84)),
     chase7(-1),chase7(1),
     view(end,766,820,1450,vendor,pan=(189,0,1)),
     view(end,976,781,836,lambda f:vendor(f,True)),
     move(view(side,865,722,1240,stranded,live=dict(crowd=True,broken=lambda f:.715+.285*f.u()),pan=(0,0,.74)),lambda u:(678+440*u,713+18*u)),
     cues=['the white ones','and the red','the man','and he','and then'])

def alone(f):
    f.on(Y,(1200,727),'sit',k=.44,lean=-.085+.022*sin(f.T*3),emo='shock' if f.id=='c07_n7' else 'sad',mouth=.52*(1-f.u(.27,.55)) if f.id=='c07_n7' else .05,face_roll=.12*sin(pi*f.p) if f.id=='c07_n7' else 0,lace='clover',look=(.63,.66),view='three')
    if f.s.shot.action=='c07_n6_a2':f.live(crowd=True,rollers=1,mood='worried')
cut7('n6',view(last,1200,725,565,alone,pan=(0,19,.75)),
     view(last,1200,720,1310,alone,pan=(0,0,.69)),
     view(last,1206,674,312,alone,still=True),cues=["it's on","and you're"])
cut7('n7',view(mill,853,679,1660,pan=(121,31,1)),
     move(view(mill,683,810,910,live=dict(item='helmet',size=76,go=lambda f:.13+.61*f.p)),lambda u:(423+560*u,786+61*u)),
     view(mill,1217,1014,689,live=dict(item='helmet',size=76,go=lambda f:.74+.26*f.p),tilt=86),
     view(last,1215,655,233,alone,push=1.09),cues=['your helmet','it doesn\'t','helmet any'])

# Work closer to the right bank. Keep the live river, and project the same
# plank meshes at a new horizontal origin so the camera can follow the boots.
ppm=A.VIEW[last].p(1.1)
scale=ppm/K.PPM
tip=692
shift=1200+6.1*ppm-tip
def floor(x,b=0):
    return A.tongue_y('r',x+shift,b)

class Planks:
    def p(self,y):return A.VIEW[last].p(y)
    def __call__(self,x,h,y):
        u,v=A.VIEW[last](x,h,y)
        return u-shift,v

def boards(f,b=0,hole=None,crowd=True):
    f.live(tongues='',post=False,crowd=crowd,mood='worried',flags=False)
    def bank(c):
        y=610 if f.id in ('c07_n9','c07_g1','c07_k1','c07_n8') else 715
        c.save();c.rectangle(0,0,2400,y+1);c.clip()
        A.sky(c,'storm',y,5,[],None)
        for j in range(25):
            x=j*101
            oval(c,x,y,175,43+14*sin(j*2),'777152',0)
        for j in range(36):
            x=j*69
            if not 745<x<895:
                A.house(c,x,y-10,45+6*cos(j),52+16*sin(j*5),'white' if x<805 else 'red',A.LIGHT['storm'],j)
        A.mill_far(c,779,y,11,'storm',f.T)
        rect(c,0,y-138,2400,139,'cebfa8',.26)
        c.restore()
        for j in range(32):
            oval(c,j*75+8*sin(j+f.T),y+6+j%4*5,33,1.5,'ebd3af',0,.5)
    f.put(710,bank)
    f.put(760,lambda c:A.tongue(c,Planks(),'r','storm',b,f.T,hole))

def test_plank(f):
    phase=int(f.s.shot.action[-1])
    step=f.u(.12,.93) if phase==2 else float(phase>2)
    drop=f.u(.18,.55) if phase==3 else float(phase>3)
    pull=f.u(.05,.76) if phase==4 else 0
    depth=drop*(1-pull)
    x=1010-35*step+46*pull
    y=floor(x)
    h=K.height('RED3',scale)
    boards(f,.3*depth,8.23 if drop>.32 else None)
    def foot(c):
        c.save()
        c.rectangle(0,0,2400,847);c.clip()
        P.person(c,'RED3',x,y,f.T,-1,scale,'idle',view='three',helmet=False,emo='shock' if drop else 'focused',
                 look=(-.59,.79),root_y=.166*depth,lean=-.14*depth,_rot=-.023*depth,
                 ankles={'l':(-.09-.12*step+.12*pull,-.036-.106*sin(pi*step)+.22*depth),'r':((1026-x)/h,-.038)},
                 reach={'l':(-.19-.11*depth,-.4-.12*depth),'r':(.21,-.46+.13*depth)})
        c.restore()
    f.put(852,foot)
    for j,n in enumerate(('RED8','RED9')):
        xx=1059+67*j
        yy=floor(xx)+(-24 if not j else 11)
        u=clamp(.25*step+.75*drop)
        f.on(n,(xx,yy),d=-1,k=scale,z=845+j*15,helmet=j==0,view='three',emo='shock',
             lean=-.28*u+.28*pull,look=(-.8,.4),
             reach={'l':((x+20-xx)/K.height(n,scale),-.51+.16*depth) if not j else
                    (-.21-u*.30+.205*pull,-.39+.062*depth),'r':(.15,-.45)})
    def far_grip(c):
        from la_hands import grasp
        grasp(c,'RED8',f.s.rigs['RED8'],'l')
    f.put(855,far_grip)
    if drop>.32:
        def splinter(c):
            # A split board in front of the trapped shin, not a missing leg.
            c.translate(0,-15)
            poly(c,[(878,842),(924,834),(941,837),(959,826),(985,824),(1011,843),(1008,855),(919,871)],'684235',2)
            poly(c,[(878,842),(924,834),(941,837),(959,826),(985,824),(1011,843),(918,860)],'a9674d',2)
            stroke(c,[(918,860),(930,842),(925,846),(936,835)],'503031',2)
        f.put(854,splinter)
    if phase==3:f.put(911,lambda c:A.splash(c,926,849,45,f.u(.34,.77)))
cut7('n8',view(last,925,760,967,test_plank,pan=(77,-18,1)),
     view(last,1022,716,592,test_plank,tilt=20),
     view(last,969,788,410,test_plank,shake=.48),
     view(last,1092,718,610,test_plank,pan=(61,0,1)),cues=['a big','and his','they'])

def fallen_coat(f,v=1):
    def cloth(c):
        with P.at(c,1100+42*v,floor(1193)-140+131*v,1,.09*v):
            oval(c,14,9,78*v+1,12,'462933',0,.27*v)
            poly(c,[(-29-41*v,3),(-17,-10),(4,-8),(17,-18),(36,-9),(65+20*v,7),
                    (49,91-80*v),(7,105-98*v),(-30,58-45*v)],'a42232',2)
            stroke(c,[(-21,-3),(2,4),(18,-7)],'522f31',13)
            stroke(c,[(23,-4),(39,4),(64,5)],'d05646',3)
    f.put(774,cloth)

def change(f):
    boards(f,crowd=False)
    take=f.id=='c07_n9' and f.s.shot.action.endswith('a1')
    u=f.u(.28,.7) if take else 1
    grip=f.u(.1,.58) if f.id=='c07_n9' and not take else float(not take)
    x=1070
    y=floor(x)
    # Let the back hem trail the shoulder, then settle on the wood.
    if u>.08:fallen_coat(f,f.u(.44,.94) if take else 1)
    f.on(R,(x,y),d=-1,k=scale,view='three',coat=u<.47,emo='focused',look=(-.92,.24),
         reach={'l':(-.205,-.38-.17*sin(pi*u)),'r':(.20+.1*sin(pi*u),-.49)})
    f.on(G,(1193,floor(1193)),d=-1,k=scale,motion_yaw=-.19,face_yaw=-.54,emo='shock',props=False,look=(-.87,-.25),
         lean=-.16*grip-.018*sin(5*f.T),elbows={'l':(-.158-.119*grip,-.427),'r':(.191,-.494)},reach={'l':(-.19-.19*grip,-.445+.005*grip),'r':(.235,-.59)},arms_front=True,
         after=lambda c,r:T.scroll(c,*r['hands']['r'],103,rot=.25))
cut7('n9',view(last,1128,661,598,change,tilt=17),
     view(last,1137,654,427,change,pan=(-19,0,1)),cues=['and the old'])
cut7('g1',view(last,1110,625,416,change,pan=(0,0,.98)))
cut7('k1',view(last,992,624,267,change,pan=(0,0,1)))

BUBBLE_AT['c07_g1']=(1452,136,60)
MOVES['c07_k1_a1'].bubble_groups=[4]
MOVES['c07_t1_a1'].bubble_groups=[3,3,3]

# Side view. Plant knees before taking weight on the forearms. Each pair
# of hands ends at the two anklebones of the preceding actor.
def prone(f,n,x,b=0,u=1,crown=False,crawl=0,grip=None,z=861):
    h=K.height(n,scale)
    y=floor(x,b)
    leg=K.CAST[n]['body']['leg_len_ratio']
    slope=(floor(x-.38*h,b)-floor(x+.33*h,b))/(.71*h)
    lower=smooth(clamp(u*1.5))
    out=smooth(clamp((u-.28)/.72))
    hip=(leg-.16)*lower+.051*out
    lean=-.39*lower-.99*out
    feet={'l':(-.08+.435*out,-.038-.019*out),
          'r':(.09+.247*out,-.038-.017*out)}
    knees={'l':(-.11-.026*lower+.306*out,-.2+.137*lower),
           'r':(.095+.075*out,-.19+.14*lower)}
    p=dict(_rot=-atan(slope)*out,arms_front=True,motion_yaw=-.6-.62*out,face_yaw=-.7,face_roll=1.15*out,upright=True,lean=lean,
           root_y=hip,ankles=feet,knees=knees,head_x=.052*out,foot_roll={'l':-.35*out,'r':-.35*out},
           reach={'l':(-.18-.408*u-crawl,-.38+.302*u),
                  'r':(.18-.698*u+crawl,-.4+.356*u)},
           coat=False,crown=crown,look=(-.9,-.12),emo='focused',no_shadow=True,helmet=False,props=False)
    if grip:
        for j,(tx,ty) in grip.items():
            a,v=p['reach'][j]
            angle=atan(slope)
            dx,dy=(tx-x)/h,(ty-y)/h+.109
            p['reach'][j]=(a*(1-out)+out*(dx*cos(angle)-dy*sin(angle)),
                           v*(1-out)+out*(dy*cos(angle)+dx*sin(angle)-.109))
    P.fit_arms(n,p,-1,'flat')
    def paper(c,r):
        if n==G:T.scroll(c,*r['hands']['r'],85,rot=1.42)
    p['head_x']+=.012*sin(3*f.T+x)
    f.on(n,(x,y),'idle',-1,k=scale,z=z,after=paper,**p)
    a=p['_rot']
    return {j:(x+h*(dx*cos(a)-(dy+.109)*sin(a)),y+h*(dx*sin(a)+(dy+.109)*cos(a)-.109)) for j,(dx,dy) in feet.items()}

def lower(f):
    boards(f)
    fallen_coat(f)
    u=f.u(.02,.91) if f.s.shot.action.endswith('a1') else 1
    prone(f,R,1070,u=u,crown=True)
    f.on(G,(1240,floor(1240)),z=831,d=-1,k=scale,emo='sad',look=(-.6,.8),view='three',
         motion_yaw=-.19,face_yaw=-.54,props=False,elbows={'l':(-.158,-.427),'r':(.191,-.494)},reach={'l':(-.19,-.445),'r':(.235,-.59)},arms_front=True,after=lambda c,r:T.scroll(c,*r['hands']['r'],103,rot=.25))
    f.on('RUBY',(1360,floor(1360)),z=832,d=-1,k=scale,emo='shock',look=(-.82,.52))

def tumble(f):
    boards(f,crowd=False)
    part=int(f.s.shot.action[-1])
    prone(f,R,1070)
    u=f.u(.21,.95) if part==3 else 1
    v=f.u() if part==4 else float(part>4)
    w=f.u(.04,.64) if part==5 else 0
    x=978-70*(1-(1-u)**2)-219*v-52*w
    y=floor(x)-21-76*(1-u*u)-11*sin(pi*u)-9*abs(sin(pi*2*u))+100*w*w
    if w<.71:f.put(909,lambda c:T.crown(c,x,y,141,rot=-.37-3*u-7*v-2*w))
    if w>.45:f.put(920,lambda c:A.splash(c,649,857,102,f.u(.42,.98)))

cut7('n10',view(last,1110,686,706,lower,tilt=21),
     view(last,1160,729,1003,lower,pan=(-63,5,.95)),
     view(last,968,761,383,tumble),
     move(view(last,882,801,304,tumble),lambda u:(899-196*u,788+24*u)),
     view(last,659,854,406,tumble,tilt=31),
     S('ek_redtown:storm+rows1','rows',lambda f:None,live=dict(rows=1),still=True),
     cues=['flat','his crown','it rolls','and it','and that\'s'])

lead_x=828
def crawl(f):
    part=int(f.s.shot.action[-1])
    u=f.u(.39,1) if part==1 else 1
    v=f.u() if part==2 else float(part>2)
    b=f.u(.29,.91) if part==2 else float(part>2)
    boards(f,b,crowd=False)
    x=1070-98*u-144*v
    prone(f,R,x,b,crawl=.045*sin(4*pi*(u+v)))
cut7('n11',move(view(last,945,760,368,crawl),lambda u:(963-92*u,757+13*u)),
     move(view(last,913,791,583,crawl,shake=.66),lambda u:(925-145*u,784+38*u)),
     view(last,953,791,317,crawl,pan=(12,0,.99)),cues=['he gets','he needs'])

links=(R,'RUBY','BAKER','TEACHER',G,*P.RED)
def chain(f):
    part=int(f.s.shot.action[-1])
    boards(f,1,crowd=False)
    x=lead_x
    grip=prone(f,R,x,1)
    for j,n in enumerate(links[1:5]):
        if j and part<3:break
        x=sum(a for a,_ in grip.values())/2+K.height(n,scale)*(.49 if n=='TEACHER' else .531)
        u=f.u(.13,.84) if part==1 else 1
        grip=prone(f,n,x,1,u=u,grip=grip,z=865+j)

def overhead(f):
    m=104-28*f.u(.08,.76)
    start=403
    f.live(ppm=m,y=720,gap=(-300,start),half=m*1.29)
    def row(c):
        x=start
        for j,n in enumerate(links):
            h=K.height(n)/K.PPM*m
            A.top_person(c,n,x+.56*h,720,m,-1,f.T,1 if j<5 else j)
            if not j:
                box(c,x+.34*h,720-.133*h,.42*h,.266*h,'593439',.09*h,1)
                stroke(c,[(x+.63*h,720-.127*h),(x+.63*h,720+.127*h)],'fff6dc',.037*h)
            x+=1.054*h
    f.put(900,row)

cut7('n12',view(last,1018,749,494,chain,tilt=39),
     view(last,951,807,309,chain,pan=(-16,0,1)),
     move(view(last,1238,755,620,chain),lambda u:(1112+207*u,767-52*u)),
     move(view('ek_bridge_above',1190,720,1090,overhead,pan=(0,0,.83)),lambda u:(873+893*u,720)),
     cues=["it's ruby","behind her","and then"])


# Floor polygons exclude the boiler tops under the stranded drivers. Bertram stands on the dais,
# the boy on post_frame(), and the rescue is on the sloped tongue_y mesh.
WAIVE={
    'FEET_OFF_FLOOR':{'c07_n5_a6','c07_t1_a1','c07_n6_','c07_n7_a4','c07_n10_a1','c07_n10_a2','c07_n12_a3'},
    # A prone rig pivots at the hip. Its boots are uphill of that point.
    'FLOATING':{'c07_n10_a1','c07_n10_a2','c07_n10_a3','c07_n10_a4',
                'c07_n11_','c07_n12_a1','c07_n12_a2','c07_n12_a3'},
    # Boots intentionally trail during the two forearm-driven belly crawls.
    'SLIDE_NO_STEPS':{'c07_n11_a1','c07_n11_a2'},
    # Camera follows the crown away from Rufus, then passes successive faces along the boot line.
    'HEAD_EDGE':{'c07_n10_a4','c07_n12_a3'},
    # Open on the posts, cross the boy, finish on the falling red spans.
    'EMPTY_EDGE':{'c07_n4_a3'},
}

# The red-end walk mesh stops inside the edge. The rear heel is deliberately
# flush with the board lip as confirmed by the following close-up, n1_06.
WAIVE['FEET_OFF_FLOOR'].add('c07_n1_05')
