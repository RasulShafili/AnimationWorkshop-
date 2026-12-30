"""Weakest. All actor anchors are feet unless specified. Normalized actions."""
import cairo, random
from contextlib import contextmanager
from math import pi,sin,cos,hypot,atan2
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect,tree_round
from la_hands import ball,grasp
from we_people import person,TOWN,FIFTY,BAND,hug

ink='432e37'
gold='ffbd31'
cream='fff4d7'
red='dc3836'
@contextmanager
def local(c,x,y,k=1,d=1,angle=0):
    c.save()
    try:
        c.translate(x,y);c.scale(k*d,k);c.rotate(angle);yield
    finally:c.restore()
def clamp(q):return max(0,min(q,1))
def smooth(q):
    q=clamp(q);return q*q*(3-2*q)
def arms(d,a,b):return dict(zip(M.lead(d),[(a[0]*d,a[1]),(b[0]*d,b[1])]))
def grips(c,r):
    for lab in 'lr':grasp(c,r['who'],r,lab)
def rod(c,pts,w,col='ffce54'):
    line(c,pts,ink,w+4);line(c,pts,col,w)
def door(c,x,y,k=1,fall=0,d=1,home=False):
    a=pi*.5*clamp(fall)**2
    with local(c,x,y,k):
        if a:line(c,[(-125*d,0),(125*d,0),(125*d+486*d*sin(a),-540*(cos(a)+.102*sin(a)))],ink,14*sin(a))
        c.transform(cairo.Matrix(1,0,-d*.90*sin(a),cos(a)+.102*sin(a),0,0))
        box(c,-125,-540,250,540,'ad5232' if home else '176767',7,6)
        box(c,-103,-511,206,270,'77c7c7',12,5)
        poly(c,[(-98,-503),(-8,-503),(-98,-331)],cream,0,.49,False)
        box(c,-103,-196,206,166,'883826' if home else '105657',7,4)
        box(c,-108,-487,216,95,cream,9,5)
        label(c,'PULL',0,-416,67,ink)
        box(c,-90*d-14,-307,28,130,ink,10,3)
        box(c,-90*d-8,-302,16,116,gold,7,1)

def push(c,x,y,t=0,d=1,k=1,fall=0,home=False,scarf=False,draw=True,**pose):
    if draw:door(c,x,y,k,fall,d,home)
    u=smooth(fall*3);q=sin(8*t)
    p=dict(lean=d*(.19+.035*q-.30*u),motion_yaw=1.33*d,face_yaw=.74*d,
           reach=arms(d,(.353-.176*u,-.645+.198*u),(.305-.207*u,-.538+.156*u)),
           emo='surprise' if u else 'focused',scarf=scarf,ankles=arms(d,(.096,-.0385),(-.108,-.0385)))
    return person(c,'BEN',x-d*232*k,y+10*k,t,d,k,**{**p,**pose})

def truck(c,x,y,k=1,d=1):
    r=OB.truck(c,x,y,K.PPM*k,view='side',d=d,driver=False)
    if d<0:
        # The library mirrors its entire sign. Restore the original English art.
        with local(c,x,y,k):
            c.rectangle(-230,-764,1092,348);c.clip()
            OB.truck(c,626,0,K.PPM,view='side',d=1,driver=False)
    return r
def hook(c,x,y,k=1,d=1):
    with local(c,x,y,k,d):
        for j in (-1,1):
            rod(c,[(j*24,-1950),(j*24,-1090)],9,'6e635e')
            rod(c,[(0,-967),(j*241,-851),(j*241,-680)],14,'746059')
        box(c,-56,-1132,112,104,gold,20,7)
        for i in (-36,0,36):line(c,[(i-13,-1062),(i+13,-1096)],ink,15)
        rod(c,[(0,-1029),(0,-1002),(-24,-981),(-19,-955),(6,-948),(28,-961),(31,-981)],19,'d95424')
def truck_hello(c,x,y,t=0,d=1,k=1,reveal=0,tree=True,**pose):
    """x,y Ben's feet. Reveal shifts the foreground canopy off the hoist."""
    H=K.height('BEN',k)
    r=hello(c,x,y,t,d,k,**pose)
    hx,hy=r['hands'][M.lead(d)[0]]
    X=x+d*(.248*H+1.73*K.PPM*k);Y=hy-.036*H
    hook(c,X,Y,k,d)
    if tree:
        with local(c,X,Y,k,d):
            tree_round(c,1420*smooth(reveal),365,6.31,21,('c94c28','ef8625','ffb635'))
    truck(c,X,Y,k,d)
    r['truck']=(X,Y)
    return r

def screwdriver(c,x,y,k=1,d=1,angle=-.48):
    with local(c,x,y,k,d,angle):
        rod(c,[(23,0),(111,0)],8,'c4d5d2')
        poly(c,[(104,-5),(121,-7),(121,7),(104,5)],'869c9d',2)
        box(c,-41,-15,81,30,red,11,4)
        line(c,[(-31,-7),(28,-7)],'ffa059',4)
        box(c,28,-17,12,34,gold,5,3)
def omar(c,x,y,t=0,d=1,k=1,angle=-.74,**pose):
    p=dict(tool=False,reach=arms(d,(.241,-.543),(-.132,-.365)),motion_yaw=.72*d)
    r=person(c,'OMAR',x,y,t,d,k,**{**p,**pose})
    lab=M.lead(d)[0];M.redraw_arm(c,'OMAR',r,lab);screwdriver(c,*r['hands'][lab],k,d,angle);grasp(c,'OMAR',r,lab)
    return r

def balloon(c,x,y,k=1,shrink=0,t=0,d=1,peek=False):
    """Tie point at x,y. The envelope collapses down to the knot."""
    u=clamp(shrink)
    with local(c,x,y,k,d,.026*sin(1.6*t)+u*.13*sin(13*t)):
        c.scale(1-.56*u,.055+.945*(1-u))
        for j in (-1,1):
            line(c,[(0,0),(195*j,-280)],'9d532f',8)
            with local(c,0,0,1,j):
                oval(c,123,-257,117,174,'205bb0',8)
                oval(c,152,-130,122,66,'fff9e9',8)
                oval(c,294,-504,171,139,'267de4',9)
                oval(c,442,-565,96,146,'358fff',9)
                ball(c,415,-710,80,'BEN',7)
                oval(c,277,-561,81,29,'bcecff',0,.46,False)
                oval(c,465,-628,21,45,'e8fcff',0,.52,False)
        oval(c,0,-480,278,249,'266cdb',9)
        for j in (-1,1):oval(c,105*j,-530,141,86,'3789ef',5)
        for i in range(2):
            for j in (-1,1):oval(c,j*58,-415+i*83,63,51,'337fea',4)
        # Paint only a printed head on the envelope. No second actor in the scene.
        spec=K.spec('BEN')
        p=dict(_s=spec,_who='BEN',_t=0,_back=False,emo='smile' if peek else 'laugh',
               mouth=.94,motion_yaw=.48 if peek else .06,look=(.84,.9) if peek else (0,.4))
        with local(c,11 if peek else 0,-861,189):
            K._draw_hair(c,p,'back')
            K._skin_ball(c,K.C(spec['skin']),spec['male'])
            K._anime_face(c,p,0)
            K._draw_hair(c,p,'front')
        rod(c,[(-167,-670),(-85,-639),(55,-632),(164,-669)],54,'ff7829')
        oval(c,-77,-952,70,27,'ffefd4',0,.34,False)
        poly(c,[(-34,14),(0,-80),(34,14)],'1e5cc4',5)

def rope(c,points,w=14,steel=False):
    if len(points)<2:return
    line(c,points,'3e3033',w*1.36);line(c,points,'767a82' if steel else 'ba712e',w)
    for (x,y),(a,b) in zip(points,points[1:]):
        n=max(1,round(hypot(a-x,b-y)/w))
        for i in range(n):
            with local(c,x+(a-x)*(i+.5)/n,y+(b-y)*(i+.5)/n,w/16,angle=atan2(b-y,a-x)):
                line(c,[(-4,5),(4,-5)],'dbe7ec' if steel else 'ffdc83',3)
def pull(c,who,x,y,t=0,d=1,k=1,step=0,rope_y=None,draw=True,steel=False,**pose):
    """Step is cumulative. Input feet mark is the start, one beat travels 52*k px."""
    H=K.height(who,k)
    n=int(step);a=step-n;u=smooth(a)
    Y=y-230*k if rope_y is None else rope_y
    h=(Y-y)/H
    x-=d*(n+u)*52*k
    p=M.pose('pull',t,d,who)
    strain=sin(pi*u) if step else .42+.32*sin(t*5)
    p.update(upright=True,root_y=max(.038,.563+h)+.018*strain,lean=-d*(.112+.067*strain),
             motion_yaw=d*1.18,reach=arms(d,(.213,h),(.079,h)),ankles={},
             scarf=who=='BEN',look=(d*.95,.2))
    for j,l in enumerate(M.lead(d)):
        moving=(j+n)%2==0
        dx=(.049+((.5-u) if moving else (u-.5))*52*k/H)
        p['ankles'][l]=(d*dx,-.0385-(.068*sin(pi*u) if moving else 0))
    r=person(c,who,x,y,t,d,k,**{**p,**pose})
    if draw:
        rope(c,[(x-d*104*k,Y),(x+d*380*k,Y)],14*k,steel);grips(c,r)
    return r
def row(c,names,x,y,t=0,d=1,k=1,step=0,rope_y=None,end=None,spacing=203,steel=False,sync=True,**pose):
    Y=y-230*k if rope_y is None else rope_y
    rigs=[]
    for i,n in reversed(list(enumerate(names))):
        r=pull(c,n,x-i*d*spacing*k,y,t if sync else t+.39*i,d,k,step if sync else max(0,step-.16*(i%5)),Y,False,**{'fx':{'sweat'} if i%3==0 else set(),'face_yaw':d*(.62+.07*(i%5)),**pose})
        rigs.insert(0,r)
    if rigs:
        rope(c,[(rigs[-1]['x']-d*k*103,Y),(x+d*370*k if end is None else end,Y)],14*k,steel)
        for r in rigs:grips(c,r)
    return rigs
def tug(c,x,y,t=0,d=1,k=1,count=5,team=('BEN',),step=0,**pose):
    """Rope midpoint x. Both ends share the same y."""
    a=row(c,team,x-d*315*k,y,t,d,k,step,end=x,**pose)
    b=row(c,FIFTY[:count],x+d*315*k,y,t,-d,k,step,end=x,blink=1,**pose)
    poly(c,[(x-12*k,y-238*k),(x+12*k,y-238*k),(x+22*k,y-154*k),(x,y-172*k),(x-11*k,y-151*k)],red,3*k)
    return a,b

def falling(c,x,y,u,k=1,d=1,count=50):
    """x river centre, y waterline. Ten columns, five staggered rows. Paint water over lower edge."""
    rigs=[]
    for i in range(count):
        j=i%10;z=i//10;s=k*(.72+.07*z)
        X=x+d*k*((j-4.5)*259+121*(z%2)-60+14*sin(i*12))
        Y=y+k*((z-4)*144+8*cos(i*9))
        q=clamp(1.56*u-.03*j-.042*z-.088*(.5+.5*cos(i*41)))
        splash=smooth((q-.7)/.30)
        xx=X+d*(1-q)*186*s
        yy=Y+s*(-320+797*q*q-154*sin(pi*q)-(155+23*cos(i*7))*smooth((q-.84)/.16))
        rot=d*(.27+.45*q+.32*sin(i*11))*(1-splash)
        c.save();c.rectangle(xx-510*s,Y-1350*s,1020*s,1350*s);c.clip()
        reach={l:(side*(.317+.028*cos(i*8+side)), -.763+.065*sin(i*5+side+q*5)+.145*splash)
               for l,side in zip('lr',(-1,1))}
        r=person(c,FIFTY[i],xx,yy,q,-d,s,emo=('laugh','surprise','smile','happy')[i%4] if q>.9 else 'surprise',
                 motion_yaw=-d*.16,_rot=rot,_mq_air=True,look=(.7*sin(i),.23),face_roll=.13*cos(i),
                 ankles=arms(d,(.118,-.05),(-.119,-.1-.044*sin(i))),reach=reach,mouth=.85)
        rigs.append(r);c.restore()
        if yy>=Y:
            with local(c,xx,Y,s):
                oval(c,0,0,88+44*splash,11,'9bdcd9',2,.87)
                line(c,[(-96,0),(-32,3),(27,1),(85,-2)],'eafffc',6)
                if splash<1:
                    for b in range(9):
                        oval(c,(b-4)*(16+31*splash),-sin(pi*splash)*(94+65*sin(b*12+i)),9,16,'edffff',1,.92)
    return rigs

def triangle(c,x,y,k=1,d=1):
    """Cord grip x,y. Open lower corner leaves the metal free to ring."""
    with local(c,x,y,k,d):
        line(c,[(-7,0),(0,37),(7,0)],ink,3)
        path=[(28,126),(-48,126),(0,36),(48,126)]
        rod(c,path,8,'b6c8d7');line(c,[(u,v-2) for u,v in path],'fcffff',3)
def beater(c,x,y,tx,ty,k=1):
    with local(c,x,y,k,angle=atan2(ty-y,tx-x)):
        rod(c,[(-24,0),(85,0)],5,'c1c9d0');line(c,[(13,-1),(83,-1)],cream,2)
def ring(c,x,y,k=1,u=0):
    if 0<u<1:
        for j in (0,1):
            c.arc(x,y,(35+u*(340+31*j))*k,0,2*pi)
            c.set_source_rgba(1,1,.69 if j else 1,(1-u)*.9);c.set_line_width(k*(4+j));c.stroke()
def ting(c,x,y,t=0,d=1,k=1,beat=0,seated=False,scarf=False,mic=False,ring_u=None,**pose):
    """beat=0 impact, 0..1 release and prepare next stroke."""
    H=K.height('BEN',k)
    z=M.pose('sit',t,d,'BEN')['root_y'] if seated else 0
    if seated:M.bench(c,x-d*.05*H,y,H,.32,M.seat_top('BEN'))
    p=dict(motion_yaw=d*(1.08 if seated else .34),face_yaw=d*.34,look=(.36*d,.78),scarf=scarf,
           reach=arms(d,(.182,-.651+z),(-.079,-.492+z)))
    r=person(c,'BEN',x,y,t,d,k,'sit' if seated else 'idle',**{**p,**pose})
    if seated:r['seat']=(x-(.16+.05*d)*H,x+(.16-.05*d)*H,y-H*M.seat_top('BEN'))
    l,b=M.lead(d);X,Y=r['hands'][l];bx,by=r['hands'][b]
    triangle(c,X,Y,k,d)
    tx,ty=X-37*k*d,Y+104*k
    beater(c,bx,by,tx,ty-105*k*abs(sin(pi*beat))**.72,k)
    grips(c,r);ring(c,tx,ty,k,beat if ring_u is None else ring_u)
    if mic:microphone(c,x+d*211*k,y,k,-d,stand=True,height=(y-ty)/k+18)
    return r

def leaves(c,x,y,k=1,front=False,burst=0):
    rng=random.Random(51+int(front))
    with local(c,x,y,k):
        oval(c,0,-45 if front else -84,350,68 if front else 126,'a43523',2)
        for i in range(190 if front else 300):
            a=rng.uniform(-1,1);h=(1-a*a)**.55
            b=rng.uniform(-1,1)
            X=a*359;Y=-34+h*b*55 if front else -68+h*(b*143-39)
            if i<36 and burst and abs(X)>100:
                X*=.55+burst;Y-=sin(pi*burst)*rng.uniform(115,385)
            with local(c,X,Y,rng.uniform(.58,1.17),angle=rng.uniform(-1.3,1.3)):
                col=rng.choice(('f48826','fbb932','d54a21','ae351e','ed6425','ffa332'))
                poly(c,[(-21,0),(-14,-8),(-7,-6),(-8,-15),(3,-10),(22,0),(2,12),(-11,12),(-6,6),(-15,8)],col,1)
                line(c,[(-24,0),(9,0)],'7d3725',2,.57)
def pip(c,x,y,t=0,d=1,k=1,mode='stand',u=0,**pose):
    p=dict(emo='smile')
    if mode in ('spread','jump'):
        a=1 if mode=='jump' else smooth(u)
        p.update(motion_yaw=.14*d,reach=arms(d,(.137+.248*a,-.37-.32*a),(-.137-.248*a,-.37-.32*a)))
    if mode=='jump':
        p.update(_mq_air=True,_vel=(d*.93,2*u-1),emo='laugh',ankles=arms(d,(.15,-.1),(-.179,-.16)))
    if mode=='sit':
        leaves(c,x,y,k)
        p.update(emo='laugh',mouth=.82,motion_yaw=d*.17,reach=arms(d,(.21,-.34),(-.229,-.361)),_cape=False)
        with local(c,x,y-163*k,k,d):
            poly(c,[(-94,17),(-37,-41),(25,12),(61,-19),(97,27),(38,57),(-105,52)],red,3)
            line(c,[(-69,19),(16,39),(67,24)],cream,6)
        r=person(c,'PIP',x,y-99*k,t,d,k,'sit_floor',**{**p,**pose})
        leaves(c,x,y,k,True,u)
        return r
    return person(c,'PIP',x,y,t,d,k,**{**p,**pose})

def catch(c,x,y,k=1,t=0,d=1):
    """Pip's view looking down at Ben's narrow outstretched sleeves. Origin between palms."""
    with local(c,x,y,k,d):
        for j in (-1,1):
            dx=5*sin(t*33+j)
            path=[(j*132,525),(j*(191+dx),252),(j*(153+dx),0)]
            rod(c,path,54,'2164be');line(c,path,'3287ed',42)
            line(c,[(j*(157+dx),32),(j*(155+dx),15)],'19498e',53)
            ball(c,j*(153+dx),0,30)
def through(c,x,y,t=0,d=1,k=1,u=0):
    """Feet of Ben. One continuous fall from the roof edge into the leaves."""
    leaves(c,x+135*d*k,y,k)
    q=smooth((u-.67)/.33)
    r=person(c,'BEN',x,y,t,d,k,scarf=True,emo='shock',look=(d*.8,2*u-1),
             motion_yaw=d*1.18,lean=.12*d,reach=arms(d,(.335-.057*q,-.608+.12*q),(.259-.072*q,-.57+.143*q)))
    X=x+d*k*(134+28*u);Y=y+k*(-745+779*u*u)
    tuck=smooth((u-.49)/.26)
    child=pip(c,X,Y,t,d,k,'jump',u,reach=arms(d,(.385,-.69),(-.385+.232*tuck,-.69+.34*tuck)))
    M.redraw_arm(c,'BEN',r,M.lead(d)[1])
    leaves(c,x+135*d*k,y,k,True,smooth((u-.76)/.24))
    return r,child
def lamp(c,x,y,k=1,fall=0,d=1):
    with local(c,x,y,k,d,clamp(fall)**2*1.49):
        rod(c,[(0,-15),(0,-671)],22,'295358')
        line(c,[(-5,-44),(-5,-630)],'73918a',4)
        box(c,-31,-118,62,110,'234746',9,4)
        box(c,-48,-24,96,24,'264549',7,4)
        for z in (-604,-109,-76):box(c,-28,z,56,17,gold,6,3)
        poly(c,[(-36,-667),(-68,-805),(68,-805),(36,-667)],'fff1a1',7)
        for j in (-1,1):rod(c,[(j*17,-669),(j*35,-805)],7,'385457')
        poly(c,[(-90,-803),(0,-876),(90,-803)],'255154',7)
        box(c,-53,-685,106,27,'29464a',8,4);oval(c,0,-876,13,13,gold,4)
def ladder(c,x,y,k=1):
    return OB.ladder(c,x,y,K.PPM*k,view='side')
def on_ladder(c,x,y,t=0,d=1,k=1,rung=4,dinner=False,**pose):
    g=ladder(c,x,y,k)
    X,Y=g['rung%d'%rung]
    with local(c,X,Y,k):
        box(c,-83,0,166,16,'88522b',5,4)
        line(c,[(-76,3),(76,3)],'f5b53b',5)
    if dinner:
        with local(c,X,Y,k,d):
            rod(c,[(-42,-211),(-155,-149)],12,'857073')
            box(c,-226,-160,195,14,'df9135',5,4)
            poly(c,[(-203,-224),(-108,-224),(-120,-163),(-191,-163)],cream,4)
            oval(c,-155,-224,48,12,'df752e',3)
            for j in range(6):oval(c,-189+13*j,-224+(j%2)*6,9,6,gold,1)
            oval(c,-155,-191,15,15,red,2);oval(c,-155,-191,8,8,gold,1)
        u=.5-.5*cos(4*t)
        pose.setdefault('motion_yaw',d*.21)
        pose.setdefault('reach',arms(d,(.245,-.54),(-.21+.112*u,-.551-.128*u)))
    r=omar(c,X,Y,t,d,k,no_shadow=True,**pose)
    if dinner:
        lab=M.lead(d)[1]
        hx,hy=r['hands'][lab]
        with local(c,hx,hy,k,d,3.02+2.81*u):
            rod(c,[(-22,0),(68,0)],6,'cad2cd')
            oval(c,68,0,17,9,'eac584',3)
        grasp(c,'OMAR',r,lab)
    return r
def carry_ladder(c,x,y,t=0,d=1,k=1,move='walk',solo=False,travel=False,**pose):
    rigs=[]
    lead='OMAR' if solo else 'BEN'
    gait=M.pose(move,t,d,lead)
    if travel:x+=K.height(lead,k)*(gait.get('travel',0)-M.pose(move,0,d,lead).get('travel',0))
    for i,n in enumerate(('OMAR',) if solo else ('BEN','OMAR')):
        X=x if solo else x+(i-.5)*d*416*k;H=K.height(n,k)
        p=dict(reach=arms(d,(.183,-211*k/H),(-.088,-211*k/H)),arms_front=True,motion_yaw=.72*d,scarf=n=='BEN')
        if n!=lead and 'ankles' in gait:
            p.update(ankles={a:(u*K.height(lead,k)/H,v) for a,(u,v) in gait['ankles'].items()},
                     stance=gait.get('stance',()),root_y=gait.get('root_y',0))
        rigs.append(person(c,n,X,y,t,d,k,move,**{**p,**pose}))
    with local(c,x,y-211*k,k):
        for j in range(-4,5):rod(c,[(j*77,0),(j*77+18,100)],13,'f4b047')
        for z in (0,100):
            rod(c,[(-363,z),(363,z)],21,'db7827')
            line(c,[(-356,z-5),(356,z-5)],'ffe084',4)
    for r in rigs:grips(c,r)
    return rigs
def rake(c,x,y,k=1,d=1,angle=.16):
    with local(c,x,y,k,d,angle):
        rod(c,[(0,-186),(0,180)],10,'cc8946')
        for i in range(-5,6):
            line(c,[(0,124),(i*13,178),(i*13,195)],'445455',5)
        line(c,[(-61,168),(61,168)],'483735',7)
def lund(c,x,y,t=0,d=1,k=1,**pose):
    p=dict(reach=arms(d,(.306,-.604),(.232,-.394)),motion_yaw=.89*d)
    r=person(c,'LUND',x,y,t,d,k,**{**p,**pose})
    a,b=[r['hands'][l] for l in M.lead(d)]
    rake(c,(a[0]+b[0])/2,(a[1]+b[1])/2,k,d,atan2(d*(a[0]-b[0]),b[1]-a[1]))
    grips(c,r);return r
def bicycle(c,x,y,t=0,d=1,k=1,who=TOWN[0],**pose):
    h=K.height(who,k)
    p=dict(emo='shame',motion_yaw=.91*d,reach=arms(d,(.245,-1.02*K.PPM*k/h),(.245-.58*K.PPM*k/h,-.91*K.PPM*k/h)))
    r=person(c,who,x,y,t,d,k,**{**p,**pose})
    a,b=[r['hands'][l] for l in M.lead(d)]
    m=K.PPM*k
    OB.bike(c,a[0]-.35*d*m,y,m,d=d)
    grips(c,r);return r
def half_cat(c,x,y,t=0,d=1,k=1,lift=1,**pose):
    """Only the cat's front half comes off the ground. Hind paws stay planted."""
    u=smooth(lift)
    p=dict(root_y=.219-.04*u,lean=.638*d,emo='focused',motion_yaw=1.12*d,
           reach=arms(d,(.332,-.128-.093*u),(.237,-.132-.093*u)))
    r=person(c,'BEN',x,y,t,d,k,**{**p,**pose})
    a,b=[r['hands'][l] for l in M.lead(d)]
    with local(c,(a[0]+b[0])/2,y,k,d):
        z=(a[1]-y)/k
        rod(c,[(116,-31),(151,-47),(168,-91+8*sin(6*t)),(155,-106)],13,'e2812c')
        oval(c,104,-29,40,28,'ed9134',3)
        oval(c,88,-10,23,10,'fff0c8',2)
        rod(c,[(6,z-15),(55,z*.59-16),(96,-33)],50,'f39936')
        for i in (0,1):
            line(c,[(i*29,z-10),(i*29-12,z+29)],'e48a36',17)
            oval(c,i*29-12,z+29,12,9,cream,2)
        for j in (-1,1):
            poly(c,[(-26+j*34,z-47),(-26+j*33,z-88),(-26,z-62)],'f09338',3)
        oval(c,-26,z-43,43,34,'f5a041',3)
        for j in (-1,1):
            oval(c,-26+16*j,z-44,4,7,ink,1)
            oval(c,-26+8*j,z-29,10,9,cream,0)
            for i in (0,1):line(c,[(-26+21*j,z-31+i*5),(-26+51*j,z-35+i*11)],ink,2)
        oval(c,-26,z-36,5,3,ink,0)
    grips(c,r);return r

def hello(c,x,y,t=0,d=1,k=1,tyre=None,**pose):
    """Actor only. tyre=(X,Y) lowest point under a wheel in the live layer."""
    H=K.height('BEN',k)
    a=(.218+.009*sin(6*t),-.985) if tyre is None else ((tyre[0]-x)*d/H,(tyre[1]-y)/H+.034)
    bend=clamp((a[1]+.985)/.056)
    p=dict(root_y=.042*bend,elbows={M.lead(d)[0]:(.179*d,-.827+.037*bend)},shrug=-.039*d,motion_yaw=.2*d,face_yaw=.36*d,look=(d*.81,-.88),emo='smile',reach=arms(d,a,(-.14,-.36)))
    r=person(c,'BEN',x,y,t,d,k,**{**p,**pose})
    grasp(c,'BEN',r,M.lead(d)[0])
    return r
def chair(c,x,y,k=1,d=1):
    with local(c,x,y,k,d):
        for i in (-1,1):
            rod(c,[(52*i,-92),(63*i,-7)],13,'933e28')
        rod(c,[(53,-88),(63,-220)],14,'b9532d')
        box(c,45,-224,40,71,'d07738',8,4)
        line(c,[(56,-212),(53,-170)],'ffd278',5)
        box(c,-69,-109,138,24,'be6333',7,4)
        line(c,[(-60,-103),(59,-103)],'ffc06b',5)
def lift_chair(c,x,y,t=0,d=1,k=1,lift=0,**pose):
    u=smooth(lift);h=K.height('BEN',k)
    z=(-98-87*u+2*u*sin(t*31))*k/h
    p=dict(root_y=.17-.113*u,lean=(.40-.19*u)*d,emo='focused',fx={'sweat'},scarf=True,
           motion_yaw=1.12*d,reach=arms(d,(.351,z),(.197,z)))
    r=person(c,'BEN',x,y,t,d,k,**{**p,**pose})
    chair(c,x+d*.274*h,y+z*h+98*k,k,d);grips(c,r)
    return r
def drag(c,x,y,t=0,d=1,k=1,end=None,**pose):
    """Ben's hips at x. Caller tracks travel. y is paving."""
    H=K.height('BEN',k)
    oval(c,x+50*d*k,y,218*k,18*k,ink,0,.18,False)
    p=dict(_rot=1.48*d,motion_yaw=1.21*d,face_roll=-1.38*d,face_yaw=.58*d,scarf=True,
           emo='scared',mouth=.72,ankles=arms(d,(.04,-.04),(-.092-.029*sin(14*t),-.057)),
           reach=arms(d,(.155,-.941),(.148,-.865)),no_shadow=True)
    r=person(c,'BEN',x,y+.238*H,t,d,k,**{**p,**pose})
    pts=sorted(r['hands'].values(),key=lambda a:d*a[0])
    rope(c,[*pts,(x+680*k*d if end is None else end,pts[1][1])],13*k,True)
    grips(c,r);return r
def wrestle(c,x,y,t=0,d=1,k=1,yawn=0,sweat=0,table=True,**pose):
    """Centre of table at floor. Champion waiting, Ben yawning. Both seated."""
    rigs=[]
    for n,f,dx in [('BEN',d,142),('CHAMPION',-d,160)]:
        X=x-f*(dx if table else 250)*k;H=K.height(n,k)
        if table:M.bench(c,X-.049*f*H,y,H,.32,M.seat_top(n))
        if n=='BEN':
            p=dict(emo='neutral',yawn=yawn,face_yaw=.56*f,blink=.44+.56*yawn,mouth=yawn,face_roll=-f*.27*yawn,
                   lean=-.066*f*yawn,reach=arms(f,(.189,-.391),(.087+.033*yawn,-.246-.332*yawn)))
            p.update(pose)
        else:
            p=dict(emo='scared' if sweat else 'confident',lean=.13*f+.007*sin(2.3*t),face_roll=.012*sin(1.7*t),fx={'sweat'} if sweat else set(),
                   mouth=.39*sweat,motion_yaw=1.31*f,face_yaw=.72*f,
                   reach=arms(f,(.243,-.31),(.148,-.467)),elbows={M.lead(f)[1]:(.052*f,-.344)})
        if not table:
            if n=='CHAMPION':
                p.update(reach=arms(f,(.235,-.467),(.231,-.59)),elbows={M.lead(f)[1]:(.153*f,-.454)})
            else:p['reach'][M.lead(f)[0]]=(.263*f,-.52)
        r=person(c,n,X,y,t,f,k,'sit',**p);rigs.append(r)
        r['seat']=(X-(.16+.049*f)*H,X+(.16-.049*f)*H,y-H*M.seat_top(n)) if table else (X-90*k,X+90*k,y-(75 if n=='BEN' else 95)*k)
    if table:
        with local(c,x,y,k):
            for j in (-1,1):rod(c,[(98*j,-135),(106*j,-8)],22,'84452b')
            box(c,-134,-156,268,29,'994627',7,5)
            box(c,-144,-166,288,20,'df8b46',7,4)
            line(c,[(-134,-161),(133,-161)],'ffd38a',4)
    for r,f in zip(rigs,(d,-d)):
        for lab in M.lead(f):
            if r['hands'][lab][1]<y-148*k:M.redraw_arm(c,r['who'],r,lab)
    return rigs

def microphone(c,x,y,k=1,d=1,stand=False,height=290):
    if stand:
        with local(c,x,y,k,d):
            oval(c,0,0,48,10,ink,3)
            rod(c,[(0,0),(0,-height),(47,-height-18)],8,'63626b')
        x+=47*d*k;y-=(height+18)*k
    return OB.mic(c,x,y,K.PPM*k*1.28,d=d,rot=d*1.14)
def drum(c,x,y,k=1):
    with local(c,x,y,k):
        box(c,-79,-8,158,87,red,9,4)
        for i in range(-3,4):line(c,[(22*i-10,3),(22*i+9,70)],cream,4)
        oval(c,0,76,79,13,gold,4);oval(c,0,0,81,19,gold,4);oval(c,0,0,74,13,cream,2)
def trumpet(c,x,y,k=1,d=1):
    with local(c,x,y,k,d):
        rod(c,[(2,0),(123,0),(135,16),(126,34),(46,34),(36,19),(45,9),(147,9)],9)
        for j in range(3):
            box(c,63+j*18,-10,12,55,'ec9e1a',4,3)
            line(c,[(63+j*18,-12),(75+j*18,-12)],ink,5)
        poly(c,[(129,1),(158,-6),(191,-37),(191,52),(158,24),(129,17)],gold,4)
        oval(c,191,7,13,46,'c76b1d',4);oval(c,192,7,8,35,'874020',2)
        line(c,[(145,7),(177,-8)],cream,5)
def tuba(c,x,y,k=1,d=1):
    with local(c,x,y,k,d):
        rod(c,[(130,-54),(130,108),(115,129),(83,141),(40,132),(26,113),(26,64),(52,49),(89,55),(89,99),(68,106),(58,93),(58,3),(3,0)],22)
        for i in range(3):rod(c,[(52+17*i,26),(52+17*i,85)],11)
        poly(c,[(114,51),(109,-23),(65,-86),(197,-86),(151,-23),(145,51)],gold,5)
        oval(c,131,-86,70,22,'bb5915',5)
        oval(c,131,-82,48,14,'803715',2)
        line(c,[(119,-51),(125,21)],cream,7)
def band(c,who,x,y,t=0,d=1,k=1,beat=0,seated=False,**pose):
    H=K.height(who,k);move='sit' if seated else 'idle'
    z=M.pose(move,t,d,who).get('root_y',0)
    if seated:M.bench(c,x-.046*d*H,y,H,.34,M.seat_top(who))
    q=sin(2*pi*beat);p=dict(motion_yaw=.85*d,face_yaw=.68*d,emo='focused')
    if who=='TEACHER':p.update(reach=arms(d,(.265,z-.59+.096*q),(-.073,z-.509)))
    elif who=='DRUM':p.update(reach=arms(d,(.245,z-.575-.042*q),(-.087,z-.561+.043*q)))
    else:
        p.update(face_roll=.034*d*q,puff=.55+.28*q,motion_yaw=1.18*d,face_yaw=.94*d)
        h=A.probe(who,x,y,{**M.pose(move,t,d,who),**p,**pose},t,k)['head']
        X=h[0]+.74*d*h[2];Y=h[1]+.47*h[2]
        p.update(reach=arms(d,(.302,z-.635),(.177,z-.572)))
        if who!='TUBA':
            p.update(reach=arms(d,(((X-x)*d+72*k)/H,(Y-y+4*k)/H),(((X-x)*d+44*k)/H,(Y-y+34*k)/H)))
    r=person(c,who,x,y,t,d,k,move,**{**p,**pose})
    a,b=[r['hands'][lab] for lab in M.lead(d)]
    if seated:r['seat']=(x-(.17+.046*d)*H,x+(.17-.046*d)*H,y-H*M.seat_top(who))
    if who=='DRUM':
        X=x+.086*d*H;Y=y+(z-.47)*H
        for (sx,sy),j in zip((a[0] for a in r['arms']),(-1,1)):
            line(c,[(sx,sy),(X+48*j*k,Y)],'542a49',10*k)
            line(c,[(sx,sy),(X+48*j*k,Y)],gold,4*k)
        drum(c,X,Y,k)
        for j,(xx,yy) in enumerate((a,b)):
            v=(1 if j else -1)*d
            rod(c,[(xx-v*18*k,yy-9*k),(X-v*23*k,Y-45*k*max(0,-q if j else q))],6,'ffe7a8')
    elif who=='TEACHER':
        rod(c,[(a[0]-d*17*k,a[1]+9*k),(a[0]+96*d*k,a[1]+(-60+65*q)*k)],5,cream)
    else:(tuba if who=='TUBA' else trumpet)(c,X,Y,k,d)
    grips(c,r);return r

def handoff(c,x,y,t=0,d=1,k=1,u=0):
    """c05_n6, midpoint on ground. Omar at -d gives Ben the screwdriver."""
    q=smooth((u-.46)/.54);a=smooth(u/.46)
    X=x+d*k*(27*q-35*(1-a));Y=y+k*(-231+52*q)
    rigs=[]
    for n,f,b in [('OMAR',d,-36*q),('BEN',-d,48*(1-a))]:
        px=x-121*k*f;H=K.height(n,k)
        hand=X+d*k*((-19 if n=='OMAR' else 19)+b)
        level=Y+k*(28*q if n=='OMAR' else 66*(1-a))
        reach=arms(f,((hand-px)*f/H,(level-y)/H),(-.112,-.367))
        r=person(c,n,px,y,t,f,k,reach=reach,scarf=n=='BEN',tool=False,lean=f*.087,
                 motion_yaw=1.03*f,arms_front=True,emo='sad',look=(f*.47,.8))
        rigs.append(r)
    screwdriver(c,X,Y,k,d,-.06)
    for r,f in zip(rigs,(d,-d)):grasp(c,r['who'],r,M.lead(f)[0])
    return rigs

def nose(c,x,y,t=0,d=1,k=1,u=0,**pose):
    """c04_n2. Hands part, the loose end drops, Ben rubs his nose."""
    q=smooth(u);H=K.height('BEN',k)
    h=-230*k/H
    p=dict(motion_yaw=d*(1.18-.46*q),lean=-.112*d*(1-q),root_y=.038*(1-q),
           emo='surprise',scarf=True,arms_front=True,blink=q*.8,
           reach=arms(d,(.213-.09*q,h+(-.797-h)*q+.009*sin(24*t)*q),(.079-.215*q,h+.185*q)))
    r=person(c,'BEN',x,y,t,d,k,**{**p,**pose})
    with local(c,x,y,k,d):
        rope(c,[(-66+335*q,-230+222*u*u),(104+234*q,-230+191*u*u),(424,-230+76*q)],14)
    if u<.075:grips(c,r)
    return r

def fray(c,x,y,k=1,u=0):
    """c07_n15 close view. The last twisted strand remains continuous."""
    with local(c,x,y,k):
        rope(c,[(-700,0),(-84,0)],48)
        rope(c,[(84,0),(700,0)],48)
        rope(c,[(-89,0),(-32,7),(19,-3),(87,0)],14)
        for j in (-1,1):
            for i in range(6):
                v=smooth((u-i*.11)*3.5)
                s=1 if i%2 else -1
                rod(c,[(j*88,s*(6+2*i)),(j*51,s*(9+14*v)),(j*26*v,s*(8+i*2+(20+i*6)*v))],
                    5,('cf762a','ffd479','bd6029')[i%3])

def schoolbag(c,x,y,t=0,d=1,k=1,**pose):
    p=dict(motion_yaw=.41*d,reach=arms(d,(.24,-.492),(-.14,-.347)),emo='focused')
    r=person(c,'BEN',x,y,t,d,k,**{**p,**pose})
    lab=M.lead(d)[0]
    OB.backpack(c,*r['hands'][lab],K.PPM*k,at='grip',col='bc3e41')
    grasp(c,'BEN',r,lab)
    return r

def cable_grip(c,x,y,k=1,u=1,d=1,tail=False):
    """c07_n5 insert. Origin at cable between palms. Cuffs exit left."""
    with local(c,x,y,k,d):
        rope(c,[(-1000 if tail else -367,0),(1170,0)],62,True)
        if not tail:                                          # tail: the cable goes on to the people behind
            box(c,-392,-52,105,104,'a7a8a0',14,8)
            for i in range(3):box(c,-376+i*29,-51,12,102,'595257',3,2)
        for j in (-1,1):
            a=j*138-183*(1-smooth(u));b=j*256*(1-smooth(u))
            p=[(-1160,j*512),(a-293,b+j*145),(a,b)]
            rod(c,p,133,'2677db');line(c,p,'4497ff',78)
            line(c,[(a-105,b+j*52),(a-65,b+j*32)],'184490',151)
            ball(c,a,b,82)
