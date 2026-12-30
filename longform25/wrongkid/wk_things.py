"""Wrongkid. World coordinates, normalized action progress. See CAST.md."""
from math import sin,cos,pi,atan2,hypot
from wk_people import person,K,M,A,OB,light,sheet
from la_core import box,line,oval,poly,label,rect,grad
from la_hands import ball,grasp
ink='353043'
paper='fff8dc'
red='df3041'
gold='ffc643'
teal='12878b'
def at(c,x,y,s=1,d=1):
    c.save();c.translate(x,y);c.scale(d*s,s)
def smooth(u):
    u=max(0,min(1,u))
    return u*u*(3-2*u)
def homework(c,x,y,w=208):
    at(c,x,y,w/200)
    poly(c,[(-100,0),(57,-32),(100,3),(-64,35)],'fffdf4',2)
    for j in range(6):
        line(c,[(-80+j*5,3+j*5),(55+j*5,-25+j*5)],'aacae2',1)
    c.rotate(-.2);label(c,'ROSIE    6 × 7 = 42',-5,12,10,ink)
    c.restore()
def anvil(c,x,y,w=220,paper=True,d=1):
    import wk_placesB as B
    if paper:B.paper(c,x,y,w*1.3)
    at(c,x,y,1,d);B.anvil(c,0,0,w);c.restore()
def cape(c,x,y,w=320):
    at(c,x,y,w/320)
    poly(c,[(-160,0),(-84,-421),(84,-421),(160,0)],red,5)
    for j in (-1,1):
        line(c,[(j*76,-410),(j*140,-9)],'ac1736',12)
        oval(c,74*j,-411,16,16,gold,3)
    for h in (-56,-29):line(c,[(-140,h),(140,h)],paper,10)
    for y0 in (-97,-84,-19):
        for a in range(-120,125,12):line(c,[(a-4,y0),(a,y0+7),(a+4,y0)],'fd7270',2)
    label(c,'BEN',0,-219,83,'ffffff');c.restore()
def sandwich(c,x,y,w=60,kind='cheese'):
    import wk_placesB as B
    B.sandwich(c,x,y-.16*w,w/150,kind=kind)
def sandwich_arm(c,x,y,w=150,d=1,flour=False):
    import wk_placesB as B
    at(c,x,y,w/250,-d)
    c.translate(-1200,0)
    B.edge_arm(c,0,'7a5134' if flour else '44604f',B.SKIN['dad' if flour else 'walter'],flour=flour,cuff='fff3d5')
    c.restore()
def lunchbox(c,x,y,w=100,state='shut'):
    at(c,x,y,w/100)
    if state=='flat':c.scale(1.25,.14)
    opened=state=='open'
    if opened:
        box(c,-48,-86,96,55,teal,9,3);box(c,-41,-79,82,42,'b7eece',6,2)
        box(c,-50,-47,100,45,teal,7,3);sandwich(c,0,-30,75)
    else:
        line(c,[(-17,-51),(-17,-69),(17,-69),(17,-51)],ink,9)
        line(c,[(-17,-51),(-17,-69),(17,-69),(17,-51)],gold,4)
    box(c,-49,-31,98,31,'ec7340',6,3)
    box(c,-50,-37 if opened else -55,100,9 if opened else 25,gold,5,3)
    if not opened:line(c,[(-41,-49),(38,-49)],'fff2a5',3)
    box(c,-9,-36,18,17,teal,3,2);line(c,[(-35,-7),(36,-7)],'ff9c63',3);c.restore()
def bag(c,x,y,w=112):
    at(c,x,y,w/110)
    for a in [-34,-10,15,35]:
        oval(c,a,-73,13,14,'b57439',3)
        line(c,[(a,-71),(a-8,-96+a%13),(a+16,-94+a%13)],ink,13)
        line(c,[(a,-71),(a-8,-96+a%13),(a+16,-94+a%13)],gold,8)
    box(c,-53,-75,106,75,'af6044',10,3)
    line(c,[(-39,-70),(-21,-117),(18,-117),(39,-70)],ink,9)
    line(c,[(-39,-70),(-21,-117),(18,-117),(39,-70)],'e99d55',5)
    box(c,-42,-55,84,39,paper,4,2);label(c,'HANDLES',0,-36,15,ink);c.restore()
def egg(c,x,y,w=24,u=0):
    at(c,x,y,w/50)
    z=smooth(u)
    if z:
        oval(c,0,-3,9+55*z,4+10*z,'fffcec',1)
        oval(c,0,-8,5+19*z,4+11*z,'ffb421',1)
    for j in [-1,1]:
        at(c,j*z*34,-4,1,j);c.rotate(z*1.18)
        pts=[(25*cos(a*pi/24),-29+32*sin(a*pi/24)) for a in range(-12,13)]
        poly(c,pts+[(-4,-12),(5,-25),(-5,-34),(4,-43)],'ffeac9',2 if u else 0)
        c.restore()
    if not u:oval(c,0,-33,25,32,'fff2d8',2)
    c.restore()
def steve(c,x,y,w=36):
    import wk_placesB as B
    B.egg(c,x,y,w/100)
    at(c,x,y,w/100)
    for i in range(-24,25,8):
        line(c,[(i-3,-129),(i,-121),(i+3,-129)],'fa9873',2)
    c.restore()
def notebook(c,x,y,w=340,page='eggs',u=1):
    at(c,x,y,w/340)
    box(c,-170,-214,340,428,teal,19,5);box(c,-155,-204,312,405,paper,9,3)
    for j in range(-125,186,32):line(c,[(-136,j),(143,j)],'b6d3dc',2)
    for j in range(-174,187,38):box(c,-178,j,39,10,'85949e',4,2)
    title={'eggs':'EGG PRACTICE','list':'LUNCH DUTY','excuses':'EXCUSES'}.get(page,page.upper())
    label(c,title,5,-163,29,ink)
    if page=='eggs':
        label(c,'DAY 1',0,-105,22,ink)
        for i in range(12):egg(c,-100+(i%6)*42,-63+i//6*39,18,smooth(12*u-i))
        label(c,'DAY 9',-46,48,24,ink);steve(c,57,98,52);label(c,'STEVE',57,112,17,ink)
    elif page=='list':
        for i,n in enumerate(['BEN    /    ROSIE','DAD    /    MOM','WALTER    /    GRAN','OMAR    /']):
            label(c,n,0,-79+64*i,22,ink)
        egg(c,84,119,20)
    elif page=='excuses':
        for i,n in enumerate(['It was like that','when we got here.','Old hinges.','Very strong wind.']):label(c,n,3,-75+48*i,23,ink)
    else:
        stick(c,-47,10,2.15,buns=True)
        if 'door' in page.lower():
            box(c,11,-94,94,182,'579772',3,4)
            box(c,22,-84,71,65,'a8d4de',4,3)
            oval(c,27,3,7,7,gold,2)
        elif 'dog' in page.lower():
            oval(c,68,47,49,26,'c68755',3);oval(c,34,20,32,30,'edb370',3)
            oval(c,55,26,10,23,'985c38',2);oval(c,8,24,7,5,ink,0)
            oval(c,27,13,4,5,ink,0)
            line(c,[(113,46),(129,23)],ink,5)
            for a in (47,95):line(c,[(a,65),(a,82)],ink,7)
        else:
            stick(c,39,-5,2.85)
            oval(c,39,-112,15,15,ink,0)
            line(c,[(39,-43),(39,19)],gold,14)
    if page not in ('list','excuses'):label(c,'SLOWLY',0,158,37,red)
    c.restore()
def stick(c,x,y,s,col=ink,buns=False,arms=True):
    at(c,x,y,s)
    oval(c,0,-25,11,11,paper,3)
    if buns:
        for j in [-1,1]:oval(c,j*10,-34,5,5,col,0)
    for j in [-1,1]:
        oval(c,j*4,-26,1.5,2,col,0)
        if arms:line(c,[(0,-9),(13*j,-18)],col,3)
    line(c,[(0,-14),(0,6)],col,3)
    line(c,[(-10,21),(0,6),(11,21)],col,3)
    c.restore()

def machine(c,x,y,w=240):
    import wk_placesB as B
    B.drinks_machine(c,x,y,w/300)
def car(c,x,y,w=1040,d=1):
    import wk_placesB as B
    at(c,x,y,1,d);B.red_car(c,0,0,w/1100);c.restore()
def train(c,x,y,w=815,d=1,slope=0):
    import wk_placesA as A
    at(c,x,y,w/815,d);c.rotate(.13419+slope);c.translate(-x*d,-A.rail_y(x*d))
    A.train(c,x*d);c.restore()
def plough(c,x,y,w=886,d=1):
    import wk_placesA as A
    at(c,x,y,w/886,d);A.plough(c,-58,0);c.restore()
def bus_stop(c,u=1):
    import wk_placesA as A
    A.stop(c,smooth(u))
def beam(c,x,y,w=2400,h=114):
    box(c,x-w/2,y-h,w,h,'506682',3,5)
    for a in [y-h,y-17]:box(c,x-w/2,a,w,17,'8cacbf',3,4)
    for j in range(int(w/135)):
        a=x-w/2+55+j*135
        box(c,a,y-h+17,17,h-34,'354862',1,2)
        for b in [y-h+27,y-27]:oval(c,a+8,b,4,4,'c4dfef',0)
def flat_hand(c,x,y,w=440,u=1,d=1):
    at(c,x,y,w/440,d)
    line(c,[(-530,0),(-36,0)],ink,89);line(c,[(-530,0),(-36,0)],'2879dc',79)
    z=smooth(u)
    c.save();c.scale(1+z,.99-.86*z);ball(c,0,0,51,light);c.restore()
    for j in [-1,1]:
        h=j*(98-48*z)
        line(c,[(530,h*1.7),(0,h)],ink,78);line(c,[(530,h*1.7),(0,h)],'ee7fb0',69)
        ball(c,0,h,44,'ROSIE')
    c.restore()
def microphone(c,x,y,w=60,d=1):
    return OB.mic(c,x,y,w/.21,d=d,rot=.55*d)
def camera(c,x,y,w=68,d=1,flash=0):
    return OB.camera(c,x,y,w/.18,d=d,flash=flash)
def pencil(c,x,y,w=65,d=1):
    at(c,x,y,w/65,d);c.rotate(-.85)
    box(c,-23,-4,56,8,gold,1,1);rect(c,25,-4,8,8,'ef8287')
    poly(c,[(-23,-4),(-34,0),(-23,4)],paper,1);c.restore()
def knitting(c,x,y,w=112):
    at(c,x,y,w/112)
    box(c,-44,-42,88,84,red,8,2)
    for j in range(6):
        for i in range(7):
            a=-39+i*12;b=-36+j*13
            line(c,[(a,b),(a+5,b+7),(a+10,b)],'fe7375',2)
    for j in [-1,1]:
        line(c,[(-46*j,-6),(57*j,-79)],ink,4)
        oval(c,57*j,-79,6,6,gold,2)
    c.restore()
def held(c,r,item='lunch',hand=None,d=1,**opts):
    """Attach to a rig after drawing it. Use the near hand by default."""
    hand=hand or ('l' if d>0 else 'r')
    x,y=r['hands'][hand];H=r['h']
    if item=='lunch':lunchbox(c,x,y+.165*H,.24*H)
    elif item=='bag':bag(c,x,y+.256*H,.24*H)
    elif item=='mic':microphone(c,x,y,.175*H,d)
    elif item=='camera':camera(c,x,y,.16*H,d,**opts)
    elif item=='sandwich':sandwich(c,x+d*.052*H,y,.148*H)
    elif item=='pencil':pencil(c,x,y,.16*H,d)
    elif item=='steve':steve(c,x,y-.013*H,.089*H)
    elif item=='egg':egg(c,x,y-.012*H,.067*H,**opts)
    else:raise ValueError(item)
    grasp(c,r['who'],r,hand)
    return r
def carry(c,who,x,y,t=0,d=1,k=1,move='idle',item='lunch',**pose):
    near,far=('l','r') if d>0 else ('r','l')
    if item in ('knitting','cake','open','book'):
        reach={'l':(-.104,-.497),'r':(.104,-.497)}
    elif item=='camera':
        reach={'l':(-.084,-.564),'r':(.084,-.564)}
    elif item=='both':reach={'l':(-.191,-.368),'r':(.191,-.368)}
    else:
        reach=dict(M.pose(move,t,d,who).get('reach',{}))
        reach[near]=(.21*d,-.59) if item!='lunch' else (.20*d,-.399)
    r=person(c,who,x,y,t,d,k,move,**dict(dict(reach=reach,arms_front=True),**pose))
    if item=='camera':
        H=r['h']
        OB.camera(c,x-.084*H,y-.564*H,1.2*H,at='left')
        for a in 'lr':grasp(c,who,r,a)
        return r
    if item in ('knitting','cake','open','book'):
        H=r['h'];Y=y-H*.497
        if item=='knitting':knitting(c,x,Y,H*.27)
        elif item=='cake':
            import wk_placesB as B
            B.cake(c,x,Y,H*.32,t)
        elif item=='book':notebook(c,x,Y,H*.23,'eggs')
        else:lunchbox(c,x,Y+.03*H,H*.26,'open')
        for a in reach:grasp(c,who,r,a)
        return r
    if item=='both':
        held(c,r,'bag',far,d);item='lunch'
    return held(c,r,item,near,d)
def behind(c,x,y,t=0,d=1,k=.7,**pose):
    return carry(c,'BEN',x,y,t,d,k,'run','lunch',**dict(dict(outside=True),**pose))
def door(c,x,y,t=0,d=1,k=1,move='walk',**pose):
    import wk_placesB as B
    H=K.height('ROSIE',k)
    lab='l' if d>0 else 'r'
    c.save();c.push_group()
    r=person(c,'ROSIE',x,y,t,d,k,move,**dict(dict(motion_yaw=d*.68,arms_front=True,
        reach={lab:(-.28*d,-.58)}),**pose))
    fig=c.pop_group()
    hx,hy=r['hands'][lab]
    at(c,hx,hy,k,d)
    B.front_door(c,-.88*196,-.53*439,196,439)
    c.restore()
    c.set_source(fig);c.paint();c.restore()
    return r

def _foreground(c,r,front):
    if not front:return
    front(c)
    # Restore just the occluded section above the tabletop, before painting the load.
    import wk_placesB as B
    if front is B.table:
        c.save();c.rectangle(B.TABLE[0],B.TABLE[2]-66,B.TABLE[1]-B.TABLE[0],125);c.clip()
    for lab in 'lr':M.redraw_arm(c,r['who'],r,lab)
    if front is B.table:c.restore()

def pull_anvil(c,x,y,t=0,d=1,k=1,u=1,table=None,draw=True,front=None,**pose):
    H=K.height('BEN',k);Y=y-H*.46 if table is None else table
    p=dict(motion_yaw=0,face_yaw=.12*d,look=(0,.62),emo='focused',root_y=-.018*smooth(u)+.004*sin(t*37)*u,
        reach={a:(j*.123,(Y-y)/H-.018) for a,j in zip('lr',(-1,1))})
    r=person(c,'BEN',x,y,t,d,k,**dict(p,**pose))
    _foreground(c,r,front)
    if draw:
        at(c,x,Y);c.scale(1.3,.38);homework(c,0,0,H*.493);c.restore()
        anvil(c,x,Y,.51*H,False)
        for a in 'lr':grasp(c,'BEN',r,a)
    return r

def lift_anvil(c,x,y,t=0,d=1,k=1,u=1,table=None,front=None,**pose):
    H=K.height('ROSIE',k);Y=y-H*.48 if table is None else table
    z=smooth(u);a,b=('r','l') if d>0 else ('l','r')
    X=x+.305*H*d;Z=Y-.227*H*z
    q=smooth((u-.25)/.56)
    catch=smooth(u/.25)
    p=dict(motion_yaw=0,look=(d*.68,.32),arms_front=True,
        reach={a:(.305*d,(Z-y)/H+.015),b:(d*(-.185+.275*catch*(1-q)),(Y-y)/H-.125*smooth(2*u-1))})
    r=person(c,'ROSIE',x,y,t,d,k,**dict(p,**pose))

    _foreground(c,r,front)
    hx,hy=r['hands'][b]
    at(c,X*(1-catch)+(hx+.215*d*H)*catch,hy)
    c.scale(1.3-.3*q,.38+.62*q)
    homework(c,0,0,H*.544)
    c.restore()
    anvil(c,X,Z,.563*H,False,-d)
    for hand in 'lr':grasp(c,'ROSIE',r,hand)
    return r

def birthday(c,t=0,u=1,lift=False,**pose):
    # At z=1131 after normal kitchen live(on=None, homework=False).
    import wk_placesB as B
    from wk_people import SL
    x,table=B.TOP
    y=1100;k=SL.ppm('wk_kitchen',y)/K.PPM
    if lift:
        return lift_anvil(c,x+.305*K.height('ROSIE',k),y,t,-1,k,u,table,B.table,**pose)
    return pull_anvil(c,x,y,t,1,k,u,table,front=B.table,**pose)

def snowball(c,x,y,t=0,d=1,k=1,u=0,**pose):
    H=K.height('ROSIE',k);a='l' if d>0 else 'r'
    z=smooth(u/.45);X=d*(-.202+.492*z);Y=-.866+.127*z-.073*sin(pi*z)
    r=person(c,'ROSIE',x,y,t,d,k,**dict(dict(motion_yaw=.81*d,lean=d*(.19*z-.085),
        reach={a:(X,Y)},look=(d*.9,-.35),arms_front=True),**pose))
    v=max(0,u-.45)
    hx,hy=r['hands'][a]
    X=hx+H*d*(-.031+.072*z+v*5.5);Y=hy+H*(-.045-2*v+1.35*v*v)
    oval(c,X,Y,H*.046,H*.046,'ffffff',H*.005)
    oval(c,X-H*.009,Y+H*.018,H*.025,H*.012,'d2e6f9',0)
    return r

def beam_contact(y,k=1,rise=0,throw=0):
    return y+K.height('ROSIE',k)*(.16575*(1-smooth(rise))-1.055-.028*smooth(throw*3))
def support(c,x,y,t=0,d=1,k=1,rise=0,throw=0,draw=True,w=2400,**pose):
    H=K.height('ROSIE',k);z=1-smooth(rise)
    Y=beam_contact(y,k,rise,throw)
    p=M.pose('kneel',t,d,'ROSIE')
    p.update(root_y=.16575*z,lean=0,look=(d*.11,-.7),motion_yaw=.55*d*z,face_yaw=.1*d,
             arms_front=True,cape=True,emo='focused')
    p['ankles']={a:(b*z+(1-z)*j*.116,-.0385-.0115*z) for (a,(b,_)),j in zip(p['ankles'].items(),(-1,1))}
    p['knees']={a:(j*.084+d*.065*sin(pi*z),-.205+.17*z) for a,j in zip('lr',(-1,1))}
    p['foot_roll']={a:v*z for a,v in p['foot_roll'].items()}
    p['reach']={a:(j*(.216+.067*smooth(throw)),(Y-y)/H+.028+.108*smooth((throw-.42)*2)) for a,j in zip('lr',(-1,1))}
    r=person(c,'ROSIE',x,y,t,d,k,**dict(p,**pose))
    if draw:beam(c,x,Y-H*.64*smooth((throw-.33)*1.5),w,H*.245)
    return r
def overhead(c,x,y,t=0,d=1,k=1,item='machine',who='ROSIE',drop=0,**pose):
    H=K.height(who,k);z=smooth(drop*3)
    p=dict(motion_yaw=0,look=(.2*d,-.6),emo='focused',arms_front=True,cape=who=='ROSIE',
           reach={a:(j*.207+z*d*.115,-1.029+.52*smooth(drop*1.5)) for a,j in zip('lr',(-1,1))})
    r=person(c,who,x,y,t,d,k,**dict(p,**pose))
    X=x+d*H*.68*smooth(drop*3.3);Y=y-H*1.057*(1-max(0,(drop-.3)/.7)**2)
    if item=='machine':machine(c,X,Y,H*.61)
    elif item=='train':train(c,X-H*.99*d,Y+H*.259,H*2.08,d)
    elif item=='plough':plough(c,X+.238*H*d,Y+.206*H,H*2.28,d)
    else:raise ValueError(item)
    return r

def push_train(c,x,y,t=0,d=1,k=1,move='walk',draw=True,**pose):
    H=K.height('ROSIE',k)
    p=dict(motion_yaw=1.26*d,lean=.253*d,arms_front=True,cape=True,emo='focused',
           reach={'l':(.324*d,-.52),'r':(.324*d,-.655)})
    if draw:train(c,x+.409*d*H,y-.055*H,H*2.09,d,-.13419)
    return person(c,'ROSIE',x,y,t,d,k,move,**dict(p,**pose))

def pull_plough(c,x,y,t=0,d=1,k=1,u=1,**pose):
    H=K.height('ROSIE',k);z=smooth(u)
    X=x-d*H*(2.15-.55*z);Y=y+H*.78*(1-z)
    plough(c,X,Y,H*2.27,d)
    p=dict(motion_yaw=-1.1*d,lean=d*.136,cape=True,look=(-d*.75,.36),emo='focused',arms_front=True,
           reach={'l':(-.178*d,-.482),'r':(-.24*d,-.461)})
    r=person(c,'ROSIE',x,y,t,-d,k,**dict(p,**pose))
    for col,width in [(ink,.028),(gold,.014)]:
        line(c,[(X+.76*d*H,Y-.229*H),*sorted(r['hands'].values(),key=lambda q:d*q[0])],col,H*width)
    for a in 'lr':grasp(c,'ROSIE',r,a)
    return r

def try_lift(c,x,y,t=0,d=1,k=1,item='car',**pose):
    H=K.height('ROSIE',k)
    if item=='car':car(c,x+1.555*d*H,y,2.7*H,d)
    elif item=='machine':machine(c,x+.547*d*H,y,.61*H)
    else:raise ValueError(item)
    p=dict(cape=True,_vel=(d*1.1,.3),lean=.405*d,motion_yaw=1.24*d,arms_front=True,look=(d*.5,.48),emo='focused',
           reach={'l':(.238*d,-.18),'r':(.302*d,-.186)})
    if item=='machine':
        p=A.touch(dict(M.pose('kneel',t,d,'ROSIE'),**p),'ROSIE',x,y,k,
                  l=(x+.245*d*H,y-.196*H),r=(x+.245*d*H,y-.26*H))
    return person(c,'ROSIE',x,y,t,d,k,'kneel',**dict(p,**pose))

def slide(c,x,y,t=0,d=1,k=1,u=1,rescue=False,**pose):
    """x is the midpoint of hips at the current frame. Drive x with the shot."""
    z=smooth(u);H=K.height('BEN',k)
    crush=smooth((u-.76)/.24)
    if rescue:
        at(c,x+d*H*(.235+.325*(1-z)),y)
        if crush:
            # The flattened lid recedes under Ben in the farther lane.
            a=.166*H;depth=crush*.24*H
            poly(c,[(-a,0),(a,0),(.4*a,-depth),(-1.95*a,-depth)],gold,.006*H)
            line(c,[(-a,-.018*H),(-1.88*a,-depth)],'eb7638',.014*H)
        c.scale(1+.28*crush,1-.78*crush)
        lunchbox(c,0,0,H*.27)
        c.restore()
    if z>.3:
        for j in (-1,1):
            oval(c,x+H*(.065+j*.204)*d,y-(j<0)*.212*H*z,.5*H,.025*H,'314675',0,.16*z,False)
    rigs=[]
    for i,who in enumerate(('BEN','ROSIE')):
        h=K.height(who,k)
        a=M.pose('run',t,d,who)
        p=dict(motion_yaw=1.29*d,face_yaw=.86*d,face_roll=-d*1.25*z,lean=.14*d*(1-z),look=(.8*d,-.3),
               _rot=d*1.39*z,_mq_air=True,no_shadow=True,cape=bool(i),_vel=(d*3,1.6),_cape_floor=y,
               emo='focused' if rescue else 'happy',arms_front=True,
               reach={'l':(.168*d,-.936),'r':(.156*d,-.955)},
               ankles={'l':(-.036*d,-.04),'r':(-.16*d,-.11)},foot_roll={'l':d,'r':d})
        for lab in 'lr':
            for name in ['reach','ankles']:
                start=a['ankles'][lab] if name=='ankles' else (.18*d,-.61)
                p[name][lab]=tuple(b*z+v*(1-z) for b,v in zip(p[name][lab],start))
        X=x+d*(i-.5)*H*(.74-.35*z)
        Y=y+h*((K.CAST[who]['body']['leg_len_ratio']-.072)*z-.147*sin(pi*z))-(1-i)*.212*H*z
        if rescue:Y-=H*(.171-.151*crush)*z
        rigs.append(person(c,who,X,Y,t,d,k,**dict(p,**pose)))
    return tuple(rigs)

def beside(c,x,y,t=0,d=1,k=1,rise=1,**pose):
    # Ben is taller than the clearance under the beam.
    z=.137+.161*(1-smooth(rise))
    p=dict(root_y=z,lean=d*.22,motion_yaw=d*.79,look=(d*.8,-.12),
           reach={'l':(-.105,-.32+z),'r':(.18,-.39+z)},emo='focused')
    return person(c,'BEN',x,y,t,d,k,**dict(p,**pose))

def egg_test(c,x,y,w=180,u=0,d=1):
    """Insert, y on table. Both round hands follow the shell until it cracks."""
    z=smooth(u/.45);v=smooth((u-.45)/.55)
    at(c,x,y,w/100,d)
    egg(c,0,0,48,v)
    for j in (-1,1):
        a=j*(68-25*z+35*v)
        line(c,[(j*191,-118),(a,-36)],ink,48)
        line(c,[(j*191,-118),(a,-36)],'ee7fb0',42)
        ball(c,a,-36,22,'ROSIE')
    c.restore()

def reunion(c,x,y,t=0,d=1,k=1,u=0,**pose):
    """c08_n3. Midpoint between the siblings. The train is separate."""
    h=K.height('GRANDMA',k)
    z=smooth(u)
    g=person(c,'GRANDMA',x-.39*h*d,y,t,d,k,**dict(dict(emo='smile' if z>.45 else 'sad',
          look=(d*.8,-.24),motion_yaw=d*.72,reach={'r' if d>0 else 'l':(d*(.132+.165*z),-.35-.156*z)}),**pose))
    w=carry(c,'WALTER',x+.39*h*d,y,t,-d,k,item='sandwich',emo='smile',look=(-.7*d,.21),motion_yaw=-.93*d)
    return g,w

def details():
    import wk_placesA as street
    def paint(c,item,w,h):
        name,d,u=item
        if name=='birthday':
            c.translate(w/2-1200,h-1119)
            if d<0:person(c,'BEN',927,1060,u,1,1.12,emo='shock')
            birthday(c,u,u,d<0)
        elif name=='roof':
            c.translate(w/2-1200,h-1124)
            street.roof(c,1,u,contact=beam_contact(1100,1,u))
            support(c,1200,1100,u,d,rise=u,draw=False)
            beside(c,1200-222*d,1100,u,d,rise=u)
        elif name=='slide':
            grad(c,0,0,w,h,'6092ae','e7fbff')
            line(c,[(0,449),(w,449)],'78acc4',3)
            slide(c,w/2-55*d,449,.3,d,.985,u,True)
        elif name=='reunion':reunion(c,w/2,456,u,d,.92,u)
        elif name=='egg':egg_test(c,w/2,331,185,u,d)
        elif name=='flat':flat_hand(c,w/2,250,554,u,d)
        elif name=='arm':sandwich_arm(c,0 if d>0 else w,285,414,d,True)
        else:notebook(c,w/2,h/2,344,name)
    for n in ('roof','slide','reunion','birthday'):
        sheet([(n,d,u) for d in (1,-1) for u in ((0,1) if n=='birthday' else (.66,1))],n+'_detail',paint,2,790,650 if n=='birthday' else 502)
    sheet([(n,d,u) for n in ('egg','flat','arm') for d,u in ((1,.35),(-1,1))],'hands',paint,2,760,460)
    sheet([(n,1,0) for n in ('Open a door','Stroke a dog','Hug Mom')],'pages',paint,3,460,520)

def review(names=None):
    import wk_people as P
    items=dict(lunch='BEN',both='BEN',open='BEN',mic='HOST',camera='BEN',sandwich='WALTER',
               steve='OMAR',egg='ROSIE',pencil='OMAR',knitting='GRANDMA',cake='DAD',book='OMAR')
    def paint(c,item,w,h):
        name,u,d=item
        x=w/2;y=h-26;t=.16+.47*u;k=.91
        if name in items:carry(c,items[name],x,y,t,d,k,item=name)
        elif name in P.PEOPLE:person(c,name,x,y,t,d,k,view='back' if name=='ROSIE' and d<0 else 'front',cape=name=='ROSIE')
        elif name in ('support','throw'):support(c,x,y,t,d,k,u if name=='support' else 1,u if name=='throw' else 0)
        elif name in ('slide','dive'):slide(c,x-35*d,y,t,d,.51,u,name=='dive')
        elif name in ('car','retry'):try_lift(c,x-72*d,y,t,d,.81,'car' if name=='car' else 'machine')
        elif name in ('machine','train','plough'):overhead(c,x-58*d,y,t,d,.5,name,'GRANDMA' if name=='train' else 'ROSIE',u if name=='machine' else 0)
        elif name=='pull_plough':pull_plough(c,x+d*139,y-89,t,d,.38,u)
        elif name=='push_train':push_train(c,x-d*124,y,t,d,.68)
        elif name=='door':door(c,x+95*d,y,t,d,.86)
        elif name=='behind':behind(c,x,y,t,d,k)
        elif name=='lift_anvil':lift_anvil(c,x-68*d,y,t,d,k,u)
        else:globals()[name](c,x,y,t,d,k,u)
        label(c,name,w/2,h-11,15,ink)
    groups=dict(main=P.PEOPLE[:9],hold=list(items)[:6],hold2=list(items)[6:],lift=['pull_anvil','lift_anvil','door','snowball'],
        roof=['support','throw','machine'],heavy=['car','retry','plough','train','push_train','pull_plough'],ice=['behind','slide','dive'])
    if not names or 'people' in names:
        sheet(P.HOCKEY+P.TOWN,'people',lambda c,n,w,h:person(c,n,w/2,h-15,.1,1,.54),6,240,295)
    for title,group in groups.items():
        if names and title not in names:continue
        for d in (1,-1):
            if title in ('main','hold','hold2'):
                sheet([(n,1,d) for n in group],title+str(d),paint,3,390,505)
            else:
                sheet([(n,u,d) for n in group for u in ((.26,.86) if title=='heavy' else (0,.38,.72,1))],title+str(d),paint,4,396,492)
    if names and 'props' not in names:return
    def props(c,n,w,h):
        if n in ('eggs','list','excuses'):notebook(c,w/2,h/2,260,n)
        elif n in ('shut','open','flat'):lunchbox(c,w/2,292,260,n)
        elif n=='flat_hand':flat_hand(c,w/2,h/2,328)
        elif n=='arm':sandwich_arm(c,0,244,244,1,True)
        elif n=='bus':
            c.scale(.148,.148);bus_stop(c)
        elif n=='cape':cape(c,w/2,350,232)
        elif n=='egg':egg(c,w/2,240,111,.8)
        elif n=='steve':steve(c,w/2,324,135)
        elif n=='car':car(c,w/2,252,350)
        elif n=='machine':machine(c,w/2,341,162)
        else:globals()[n](c,w/2,273,236)
    sheet(['eggs','list','excuses','flat_hand','open','shut','flat','arm','cape','egg','steve','anvil','bag','car','machine','bus'],'props',props,4,380,365)


def check(samples=9):
    """Exercise isolated rigs even before filmkit has a timeline."""
    import motionqa as mq, cairo, math
    from wk_people import PEOPLE
    issues={};count=0
    def verify(name,r):
        nonlocal count
        count+=1
        H=r['h'];f=sin(r['yaw'])
        errors=mq.elbow_backward(r['arms'],f,H,down=mq.torso_down(r))
        if abs(f)>.25:
            why=mq._elbow_issue(r['arms'],f,r['head'][1],H)
            if why:errors.append(why)
        for a,b,w,_ in r['arms']:
            if not math.dist(a,w)<.58*H:errors.append('reach')
        if errors:issues.setdefault(name,(d,u,errors))
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,1,1))
    for d in (-1,1):
        u=0
        for who in PEOPLE:verify(who,person(c,who,0,0,d=d))
        for item,n in dict(lunch='BEN',both='BEN',open='BEN',mic='HOST',camera='BEN',sandwich='WALTER',
                           steve='OMAR',egg='ROSIE',pencil='OMAR',knitting='GRANDMA',cake='DAD',book='OMAR').items():
            verify(item,carry(c,n,0,0,d=d,item=item))
        for j in range(samples):
            u=j/(samples-1);a=c,0,0,u,d,1
            verify('birthday',birthday(c,u,u,d<0))
            for fn in (pull_anvil,lift_anvil,pull_plough,snowball):verify(fn.__name__,fn(*a,u))
            for fn in (door,behind,push_train,try_lift):verify(fn.__name__,fn(*a))
            verify('retry',try_lift(*a,'machine'))
            verify('drop',overhead(*a,drop=u))
            verify('throw',support(*a,1,u))
            r=support(*a,u)
            verify('support',r)
            verify('beside',beside(*a,u))
            for hx,hy in r['hands'].values():
                if abs(hy-beam_contact(0,1,u)-.028*r['h'])>.006*r['h']:issues.setdefault('beam',(u,d,hy))
            for r in slide(*a,u,True):verify('slide'+r['who'],r)
            for r in reunion(*a,u):verify(r['who'],r)
    print(count,'rigs',issues)
    assert not issues

if __name__=='__main__':
    check();review();details()
