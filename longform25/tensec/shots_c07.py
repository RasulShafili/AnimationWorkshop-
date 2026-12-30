"""The long minute. Street coordinates in the side elevation. All clocks use VO time."""
from ts_kit import *
import json
from pathlib import Path
from math import hypot, sqrt
from ifnlib import eye_geom

G=globals()
ST='ts_street:night+'
TW='ts_tower:night+'
WH='ts_wheel:night+'
lines7={l['id'][4:]:l for l in json.loads(Path(__file__).with_name('out').joinpath('global.json').read_text())['lines'] if l['ch']=='c07'}
def at(l,w=None,i=0):
    r=lines7[l]
    if not w:return r['t0']
    return [a for a,b,s in r['words'] if s.lower().strip('.,!?…')==w][i]

def cut(l,cues,*shots):
    line(G,'c07_'+l,*shots,cues=cues.split('/') if cues else [])

# x, dx/dt at landmarks. The gate starts almost still. Ease into both stops.
path=[
 (at('n1'),108,4),(at('n4'),329,10),(at('n5','lamp'),410,14),
 (at('n5','bakery'),614,15),(at('n7'),888,18),
 (at('n7','six'),1060,48),(at('n7','tower'),1155,90),
 (at('n7','stops'),1820,0),(at('n9'),1820,0),(at('n9','strikes'),1848,15),
 (at('n10','catch'),1880,0),(at('n10','five'),1450,-34),
 (at('n10','gently'),1380,0)]
def pos(t):
    for (a,x,v),(b,y,w) in zip(path,path[1:]):
        if t<=b:
            u=clamp((t-a)/(b-a))
            return x+(y-x)*smooth(u)+(b-a)*u*(1-u)*(v*(1-u)-w*u)
    return path[-1][1]
def angle(t):return (pos(t)-1380)*hypot(1,.078)/449
def minute(t):return -1+ramp(t,at('n9','strikes'),at('n9','midnight'))
def riders(t):
    return dict(rosie=0,crowd=True,t=t,panic=True,swing=.13*sin(4*t),doors={
        j:ramp(t,at('n11','people')+j*.04,at('n11','another')) for j in range(1,20)})
def world(f):
    t=f.T
    f.live(roll=pos(t),rot=angle(t),riders=riders(t),minute=minute(t),
           fall=ramp(t,at('n5','lamp'),at('n5','post')),sign=ramp(t,at('n5','bakery'),at('n5','sign')))
def wide(x,y,w,fn=world,**opt):return S(ST+'side',V(x,y,w),fn,'wide',**opt)
def empty(f):pass
def cabin(f):
    a=angle(f.T)
    # Ride with a hinge. The counter-rotation is in the cabin rig.
    j=10
    b=a+j*pi/10
    r=2420
    f.live(x=1200-.867*r*sin(b),y=610+.867*r*cos(b),r=r,rot=a,stand=False,riders=riders(f.T))
def mass(f,c):
    a=angle(f.T)
    A.sky(c,'night',1300)
    A.wheel(c,1160,480,3660,a)
    c.save();c.translate(1160,480);c.rotate(a+2.75)
    box(c,-310,-103,620,205,A.ink,28,8)
    label(c,'100 T',0,66,182,A.cream)
    c.restore()
    T.watch(c,440,1180-610*f.u(.13,.86),'10.00',2.15)
def tiles(f):
    """The plan, painted on the hill in its own perspective (road edges meet at y 488). u across, y down the plate."""
    ten1,stop,ten2,push=(ramp(f.word(w,n),-.08,.22) for w,n in (('ten',1),('stop',0),('ten',2),('push',0)))
    def at_(u,y):return 1200+u*1.195*(y-488),y
    def quad(c,u0,u1,y0,y1,col,a):
        poly(c,[at_(u0,y0),at_(u1,y0),at_(u1,y1),at_(u0,y1)],col,0,a)
    def words(c,text,u0,u1,y0,y1,col,a):
        if a<=0:return
        c.save();c.select_font_face('Nunito',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(200)
        e=c.text_extents(text);c.new_path();c.move_to(0,0);c.set_tolerance(.4);c.text_path(text)
        path=list(c.copy_path_flat());c.new_path()
        def q(X,Y):
            u=u0+(u1-u0)*(X-e.x_bearing)/e.width;v=(Y-e.y_bearing)/e.height
            return at_(u,488+1/(1/(y0-488)+(1/(y1-488)-1/(y0-488))*v))
        for kind,pt in path:
            if kind==cairo.PATH_MOVE_TO:c.move_to(*q(*pt))
            elif kind==cairo.PATH_LINE_TO:c.line_to(*q(*pt))
            else:c.close_path()
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for w,al in ((34,.10),(20,.18),(9,.34)):
            c.set_source_rgba(*K.C(col),al*a);c.set_line_width(w);c.stroke_preserve()
        c.set_source_rgba(*K.C('fffbe0'),a);c.fill();c.restore()
    def paint(c):
        for y0,y1,col,a in ((872,1085,'ff8a3c',ten1),(676,836,'2fc4b5',ten2)):
            quad(c,-.80,.80,y0,y1,'2b2c4c',.92*a);quad(c,-.80,.80,y0,y1,col,.42*a)
            for u in (-.80,.80):stroke(c,[at_(u,y0),at_(u,y1)],'fff0b0',5,a)
        words(c,'10',-.70,-.32,898,1060,'ffb84a',ten1);words(c,'STOP',-.20,.70,898,1060,'ffb84a',stop)
        words(c,'10',-.70,-.32,694,818,'7ff7e4',ten2);words(c,'PUSH',-.20,.70,694,818,'7ff7e4',push)
        if push>0:                                         # back uphill, towards us, beside the first part
            for d in (-1,1):
                y=720+285*push
                pts=[at_(d*.86,700),at_(d*.94,700),at_(d*.94,y-70),at_(d*1.0,y-70),at_(d*.90,y),at_(d*.80,y-70),at_(d*.86,y-70)]
                poly(c,pts,'7ff7e4',4,push)
    f.put(50,paint)

def effort(t,k=1,d=1,pain=False,a=1,yaw=.56,roll=0,lean=None,emo=None):
    """The one strain face. Pose keys for P.brace / P.rescue: clenched teeth, brows down, near eye half shut, red cheeks, sweat.
    k 0..1 = how hard (tremble), a = alpha over the calm face, pain = gentler, with raised inner brows."""
    yaw*=d
    skin=K.C(K.spec('BEN')['skin'])
    look=emo or ('sad' if pain else 'angry')
    def paint(c):
        th=K._theta(dict(face_yaw=yaw));g=th/.93
        eyes=eye_geom(dict(face_yaw=yaw,emo=look))[1]
        kx,ky=K.eye_k(True)
        def cheeks():                                      # hot cheeks, never over the eyes
            c.save();c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            for _,ex,ey,rx,ry,_ in eyes:
                c.rectangle(-2,-2,4,4);c.new_sub_path();c.save();c.translate(ex,ey);c.scale(rx*kx*1.08,ry*ky*1.08);c.arc(0,0,1,0,2*pi);c.restore();c.clip()
            c.set_fill_rule(cairo.FILL_RULE_WINDING)
            c.arc(0,0,.985,0,2*pi);c.clip()
            for q in (-1,1):
                x,y,z=K._sph(q*.72,-.40,.97,th)
                if z>.1:halo(c,x,y,.34*max(.45,z),.24,'ee3d3d',.34+.30*k)
            c.restore()
        if a<1:cheeks()
        if a>0:
            c.push_group()
            c.save();c.arc(0,0,.985,0,2*pi);c.clip()
            c.save()                                       # skin over the calm mouth
            c.translate(sin(g*1.11)*.85,.47);c.rotate(-.12*g);c.scale(1-.32*abs(g),1)
            K.I.ell(c,0,.03,.27,.17);c.set_source_rgb(*K.I.mix(skin,K.C('ee5a4c'),.10));c.fill()
            c.restore();cheeks();c.save()
            c.translate(sin(g*1.11)*.85,.47);c.rotate(-.12*g);c.scale(1-.32*abs(g),1)
            w,h=(.185,.075) if pain else (.225,.105)       # teeth, corners pulled down
            def lips():
                c.new_path();c.move_to(-w,.04+h*.7)
                c.curve_to(-w*1.06,-h*.75,-w*.5,-h,0,-h*.86)
                c.curve_to(w*.5,-h,w*1.06,-h*.75,w,.04+h*.7)
                c.curve_to(w*.6,h*1.08,-w*.6,h*1.08,-w,.04+h*.7);c.close_path()
            lips();c.set_source_rgb(*K.C('fffdf6'));c.fill()
            c.save();lips();c.clip()
            stroke(c,[(-w,.03),(w,.03)],'5b3b48',.021)
            for j in (-2,-1,0,1,2):stroke(c,[(j*w*.37,-h*1.1),(j*w*.37,h*1.2)],'8d7480',.012)
            c.restore()
            lips();c.set_source_rgb(*K.C('2b2030'));c.set_line_width(.032);c.stroke()
            for q in (-1,1):stroke(c,[(q*(w+.035),-h*.5),(q*(w+.062),h*.15),(q*(w+.04),h*.8)],'8d4d45',.02)
            c.restore()
            near=max(eyes,key=lambda e:e[3])
            q,ex,ey,rx,ry,_=near
            rx*=kx*1.12;ry*=ky*1.10
            shut=.30+.10*k+.05*sin(9*t)                    # heavy lid from above, pushed-up cheek from below
            c.save();K.I.ell(c,ex,ey,rx,ry);c.clip()
            lid=K.I.mix(skin,K.C('9a4f5a'),.10)
            y0=ey-ry+2*ry*(shut+.18);y1=ey+ry-2*ry*.17
            c.rectangle(ex-2*rx,ey-2*ry,4*rx,y0-ey+2*ry);c.set_source_rgb(*lid);c.fill()
            c.rectangle(ex-2*rx,y1,4*rx,2*ry);c.fill()
            stroke(c,[(ex-2*rx,y0),(ex+2*rx,y0)],'2b2030',.06)
            stroke(c,[(ex-2*rx,y1),(ex+2*rx,y1)],'2b2030',.032)
            c.restore()
            for j in (0,1):                                # squeezed corner
                x=ex+q*rx*1.0;stroke(c,[(x,ey+.03+j*.05),(x+q*.085,ey-.01+j*.10)],'6d3b3a',.02)
            if not pain:
                x=sin(g*.93)*.95                           # furrow between the brows
                for j in (-1,1):stroke(c,[(x+j*.035,-.47),(x+j*.022,-.35)],'8d4d45',.022)
            c.restore()
            c.pop_group_to_source();c.paint_with_alpha(clamp(a))
        def drop(x,y,r,al=1):
            c.new_path();c.move_to(x,y-1.9*r);c.curve_to(x+.5*r,y-.8*r,x+r,y-.3*r,x+r,y+.1*r)
            c.arc(x,y+.1*r,r,0,pi);c.curve_to(x-r,y-.3*r,x-.5*r,y-.8*r,x,y-1.9*r);c.close_path()
            c.set_source_rgba(.66,.88,1,al);c.fill_preserve()
            c.set_source_rgba(.20,.42,.66,al);c.set_line_width(.018);c.stroke()
        for j,(lam,x0,ln) in enumerate(((.92,.42,.75),(.10,.72,.20),(1.25,.20,.60))):   # sweat: temple, forehead, behind the cheek
            u=(t*(.55+.08*j)+j*.37)%1
            x,y,z=K._sph(-d*lam,x0-ln*u,1.,th)
            if z>.12:drop(x,y,.052+.008*j,min(1,6*u,4*(1-u))*.95)
        for j in range(3):                                 # and flies off behind the head
            u=(t*1.25+j/3)%1
            drop(-d*(1.04+.62*u+.05*j),-.52+.20*j-.36*u+.85*u*u,.062-.02*u,min(1,8*u,3*(1-u)))
    shake=(.0025+.0085*k)*(.6 if pain else 1)
    out=dict(emo=look,face_yaw=yaw,mouth=0,blink=0,head_overlay=paint,face_roll=roll+1.6*shake*sin(47*t+1),
             look=(.55*d,.15) if pain else (.6*d,-.1))
    if lean is not None:out['lean']=lean+shake*sin(41*t)
    return out

cut('n1','twenty/forty',
    wide(665,588,1320,pan=(132,-38,1.03)),
    S(WH+'low',V(1200,698,2160),lambda f:f.live(r=676,x=1200,y=765,stand=False,rot=angle(f.T),riders=riders(f.T)),tilt=-85),
    S(WH+'top',V(1200,675,880),cabin,pan=(45,0,1.08)))
cut('n2','and',wide(895,610,1750,pan=(608,70,1.04)),S(ST+'down',V(1200,621,1520),empty,tilt=-130,push=1.5))

R=3750
H=K.height('BEN',1)
def gait(who,dx,k=1,move='run',d=1):
    return dx/((M.pose(move,1,d,who)['travel']-M.pose(move,0,d,who)['travel'])*K.height(who,k))
def dist(t):return pos(t)*R/449*hypot(1,.078)
def road(f,shore=False,s=None):
    # Tracking plate. Stripe phase and the rotating rim use identical travel. A given s locks the camera to the street.
    if s is None:s=dist(f.T)
    def paint(c):
        if not shore:
            for j in range(-1,4):
                x=j*940-s%940
                A.shop(c,x,927,942,'night',(j+int(s//940))%5)
            x=1190+((1380 if f.id=='c07_n10' else 1155)-pos(f.T))*5
            if -850<x<3250:
                A.masonry(c,x-680,1360,'night')
                for j in range(5):box(c,x-810-37*j,762+54*j,1620+74*j,55,'db9d80',6,4)
        grad(c,0,930,2400,430,'575378','272548')
        for j in range(-1,13):
            x=j*220-s%220
            stroke(c,[(x,930),(x+39,1350)],A.ink,4,.45)
            rect(c,x+52,1180,105,12,A.gold)
        for y in (938,1025,1125,1275):stroke(c,[(0,y),(2400,y)],'92869b',4)
    f.put(18,paint)
def run(f):
    t=f.T
    road(f)
    dx=dist(t)
    wait=t>=at('n4')
    x=1450 if f.id=='c07_b1' else 1330
    if f.id=='c07_n5':
        bx=710-(dx-dist(at('n5',"everybody's")))
        f.on(P.TOWN[1],(bx,980),k=.86,emo='surprise',mouth=.94,ra=(2.1,.35))
    f.put(40,lambda c:A.wheel(c,-560,1095-R,R,angle(t),riders=riders(t)))
    q={}
    if f.id=='c07_b1':
        q.update(reach={'l':(-.18,-.53),'r':(.226,-.33)},arms_front=True)
    if wait:
        a=.09+.058*cos(pi*f.p*2)
        q.update(reach={'l':(.19,-.5-a*.54),'r':(.22+a,-.5+a*.54)},arms_front=True)
    f.on('BEN',(x,1120),'run',motion_yaw=-.56 if f.id=='c07_b1' else 1.17,t=gait('BEN',dx),k=1,look=(-.75,0) if f.id=='c07_b1' else (.55,-.3),face_yaw=-.58 if f.id=='c07_b1' else .72,emo='focused',**q)
    step=gait('OMAR',dx)
    b=M.pose('run',step,1,'OMAR')['ankles']
    b=clamp(.5+1.7*(b['r'][0]-b['l'][0]))-.5                # fists stay below the chest, as in eyes()
    f.on('OMAR',(987,1090),'run',t=step,k=1,emo='surprise',look=(.89,-.12),arms_front=True,
         reach={'l':(.20+.15*b,-.445-.05*b),'r':(.24-.15*b,-.445+.05*b)})
def race(x,y,w,**kw):return S(ST+'run',V(x,y,w),run,flat=True,**kw)
def eyes(f):
    now=f.id=='c07_o2'
    u=f.u(.23,.49) if now else f.u(.16,.7)
    road(f)
    step=gait('OMAR',dist(f.T))
    a=M.pose('run',step,1,'OMAR')['ankles']
    a=clamp(.5+1.7*(a['r'][0]-a['l'][0]))-.5                # arms swing against the legs, fists below the chest
    f.on('OMAR',(1020,1095),'run',k=1,t=step,emo='surprise' if u>.46 else 'focused',
         face_yaw=.28+.48*u,look=(.57,.93-1.38*u),mouth=.18+.66*u,arms_front=True,
         reach={'l':(.20+.15*a,-.445-.05*a),'r':(.24-.15*a,-.445+.05*a)})
cut('o1','you',ins(mass,dlg=False),race(1460,752,1620,parallax='lamp',pan=(-55,0,.88)))
cut('b1','',race(1217,704,1160,pan=(10,0,1.01)))
cut('n3','then',WATCH('23:59',stop='10.00'),S(ST+'run',V(1100,754,726),eyes,push='fast',flat=True))
cut('n4','if you clap/if you wait/so',WATCH('23:59',stop=lambda f:'10.00' if f.p<.55 else '00.00'),
    race(1465,840,707),S(ST+'down',V(1200,850,1420),tiles,tilt=-35,push=1.03),
    race(1110,847,1680,pan=(103,-36,1.09)))
def crash(f):
    lamp=f.p
    a=f.u(.19,.68)
    first=f.s.shot.action.endswith('a1')
    # The detached sign stays in front of the passing wheel.
    f.put(30,lambda c:A.lamp(c,334,926,1.16,1-a if first else 0,a if first else 1))
    def hit(c):
        x=(334 if first else 1160)+dist(f.T)-dist(at('n5','lamp' if first else 'bakery'))
        A.wheel(c,x-R,430,R,angle(f.T),riders=riders(f.T))
        if not first:
            c.save()
            c.translate(1160+225*a,270+516*a)
            c.rotate(.18*a+1.35*sin(pi*a))
            box(c,-242,-58,484,116,A.berry,19,9)
            label(c,'BAKERY',-42,23,55,A.cream)
            oval(c,146,1,62,34,A.gold,5)
            for j in (-1,0,1):stroke(c,[(133+j*26,-12),(149+j*26,13)],A.cream,6)
            c.restore()
        for i in range(24):
            u=clamp((lamp-.34-.008*i)*2.6)
            X=334+510*u*(.65+.4*sin(i));Y=607+300*u*u-192*u*cos(i)
            if first:stroke(c,[(X,Y),(X-30,Y-22*u)],A.gold,6,sin(pi*u))
    f.put(52,hit)
cut('n5','it eats the/everybody\'s',
    S(ST+'bakery',V(544,550,1070),crash,flat=True,tilt=256,shake=.46),
    S(ST+'bakery',V(1260,371,1200),crash,flat=True,tilt=339,shake=.48),
    race(987,827,1530,whip=V(1350,847,935)))
def girl(f):
    plea=f.id=='c07_r1'
    sad=f.s.shot.action.endswith('a3')
    u=f.u()
    f.live(stand=False,cabins=0,r=4300,x=1200,y=4610,rot=angle(f.T))
    def glass(c):
        box(c,390,140,1620,1180,A.berry,164,20)
        box(c,460,199,1480,970,'548097',140,12)
        for x in (580,1610):poly(c,[(x,252),(x+149,252),(x-69,834),(x-137,834)],'d9fffc',0,.22)
    f.put(42,glass)
    f.on('ROSIE',(1080,1250),k=2.45,d=-1,motion_yaw=-.19,face_yaw=-.28,emo='scared' if plea else 'sad' if sad and u>.4 else 'surprise',mouth=f.face('ROSIE','ROSIE').get('mouth',0) if sad or plea else .36,look=(-.44,.84),lean=-.17*u,
         reach={'l':(-.225,-.557),'r':(.225,-.557)} if plea else {'l':(-.21,-.42),'r':(.21,-.42)})
    f.put(1400,lambda c:box(c,426,984,1548,254,A.berry,54,10))
def window(f):
    run(f)
    f.put(1400,lambda c:(rect(c,0,0,2400,1350,'89e9f8',.12),stroke(c,[(910,500),(657,1180)],'ecffff',44,.36)))
cut('n6',"you're right/and you're",S(WH+'top',V(1200,588,1760),girl,tilt=91),
    S(ST+'run',V(1260,881,1180),window,flat=True,push=1.25),S(WH+'top',V(1080,539,1260),girl))
cut('r1','',S(WH+'top',V(865,600,1750),girl,shake=.38))
cut('o2','',S(ST+'run',V(1095,822,691),eyes,flat=True,whip=V(1125,759,564)))

def number(t):
    second=t>=at('n10')
    l='n10' if second else 'n7'
    marks=[(at(l,w),n) for w,n in (('ten',10),('eight',8),('five',5),('two',2),('one',1))] if second else [
        (at(l,w,-1),n) for w,n in (('ten',10),('eight',8),('six',6),('three',3),('two',2),('one',1))]
    if second and t<=at(l,'catch'):return 10
    for (a,n),(b,m) in zip(marks,marks[1:]):
        if t<b:return n-int(clamp((t-a)/(b-a))*(n-m))
    return int(t<at('n8') or second)

def bicycle(c,x,y):
    for d in (-1,1):
        A.ring(c,x+d*136,y-74,71,A.ink,13)
        A.ring(c,x+d*136,y-74,62,A.cream,5)
    for pts in [[(-136,-74),(-62,-171),(0,-74),(-136,-74)],[(0,-74),(104,-179),(-62,-171)],[(136,-74),(98,-224),(138,-239)],[(-62,-171),(-78,-207),(-116,-207)]]:
        stroke(c,[(x+a,y+b) for a,b in pts],A.gold,11)

def contact(f):
    t=f.T
    x=pos(t)
    l=f.id[4:]
    i=int(f.s.shot.action[-1])
    uphill=l=='n10' and i>=4
    leap=l=='n7' and i==2
    lost=l=='n10' and i==1
    peel=l=='n10' and i==7
    shore=l in ('n8','n9') or l=='n7' and i>=5 or l=='n10' and i<=3
    # The minimum registry duration is longer than "You clap". Bridge the
    # two shot boundaries with one continuous insert, anchored on the wave.
    if l=='n10' and at(l,'go')+.48*(at(l,'clap')-at(l,'go'))<=t<at(l,'ten'):
        def hands(c):
            c.save()
            c.translate(1340,852)
            c.scale(.49,.49)
            c.translate(-960,-540)
            blur(c,'31646e','dda462')
            hit=at(l,'clap')
            start=at(l,'go')+.48*(hit-at(l,'go'))
            phase=.37*clamp((t-start)/(hit-start))+.63*clamp((t-hit)/(at(l,'ten')-hit))
            T.clap(c,960,540,phase,2.6,True)
            c.restore()
        f.put(1000,hands)
        return
    # The street stands still in n9, so the wheel visibly drives him back.
    s0=dist(at('n9'))
    road(f,shore,s0 if l=='n9' else None)
    dx=dist(t)
    base=1330+(dx-s0 if l=='n9' else 0)
    gap=(1-f.u(.13,.75))*317 if leap else 0
    let=f.u(.07,.46) if lost else f.u(.12,.71) if peel else 1-ramp(t,at(l,'ten'),at(l,'catch')) if l=='n10' and i<=3 else 0
    bx=base
    by=1095-188*sin(pi*f.u(.13,.75)) if leap else 1095
    # The upper palm is farther right on the circular tyre.
    def edge(h):return sqrt(2*R*h-h*h)
    cx=base-.351*H-edge(.53*H)
    def paint(c):
        if uphill and i>=6:
            bicycle(c,1830+(1380-x)*5,986)
        if l!='n7' or i>2:
            for y in (1087,1100):
                stroke(c,[(0,y),(2400 if uphill else base+40,y)],'312239',9)
        A.wheel(c,cx,1095-R,R,angle(t),.32,1,riders(t))
        if l=='n7' and i==5:
            for j in range(35):
                u=(j*.137+f.p*2)%1
                oval(c,1800-468*u+113*sin(j),1055-(330+147*sin(j*8))*sin(pi*u),7,12,'b8efff',0,sin(pi*u))
        if not lost and l!='n9':
            low=l=='n7' and i==3
            c.push_group()
            T.count(c,1117 if low else 673+237*f.u(.22,.7) if leap else 1059,1220 if low else 953-75*f.u(.22,.7) if leap else 826,number(t),1.02 if low else .87,-.13)
            c.pop_group_to_source();c.paint_with_alpha(1-f.u(.22,.69) if l=='n8' else 1)
        reach={}
        for side,h in [('r',.496),('l',.564)]:
            reach[side]=((cx+edge(h*H)-46-base)/H+.29*let,-h+.13*let)
        if leap and gap>0:
            r=P.person(c,'BEN',bx-gap,by,f.p,-1,1,'run',emo='focused',reach=reach)
        else:
            walk=uphill and x>1380
            b=gait('BEN',dx-dist(at('n10','catch')),1,'walk',-1) if walk else t
            tilt=-.34+.18*let
            if l=='n9':                                    # no strength left: he only gets pushed
                pose=effort(t,1,-1,a=0,lean=tilt+.10*f.u(),emo='scared');pose['mouth']=.75
            elif l=='n8':                                  # last strain, then Zero sinks in
                gone=ramp(f.p,.10,.20)
                pose=effort(t,1,-1,a=1-gone,lean=tilt,emo='scared' if gone>0 else None)
            elif lost and let<.5:                          # still pushed, as in n9
                pose=effort(t,1,-1,a=0,lean=tilt+.10*(1-let),emo='scared')
            else:
                force=0 if lost else clamp((.62-let)/.24)
                pose=effort(t,1-number(t)/10,-1,a=force,lean=tilt) if force>0 else effort(t,0,-1,a=0,lean=tilt,emo='focused')
            r=P.brace(c,bx,by,b,-1,1,slide=2 if l=='n7' and 3<=i<=5 else (dx-s0)/H+.03 if l=='n9' else 0,
                       uphill=walk,reach=reach,**pose)
        f.s.rigs['BEN']=r
    f.put(1000,paint)
def hold(x,y,w,**opts):return S(ST+'shore',V(x,y,w),contact,flat=True,**opts)
def longview(f):
    world(f)
    x=pos(f.T)
    y=A.slope(x)+54
    f.on('BEN',(x+154,y),d=-1,k=.12,emo='focused',reach={'r':(-.42,-.47),'l':(-.37,-.54)})
    f.put(1220,lambda c:T.count(c,x+79,y-57,number(f.T),.71,-.11))
cut('n7','ten/eight/six/three/two/one',CLAP(),
    hold(1174,844,1520,shake=.74,air=True,pan=(136,0,1.08)),
    hold(1220,1100,720,pan=(70,-20,1)),
    hold(1280,841,1000,parallax='lamp'),
    hold(1400,846,1130,pan=(52,-42,1.03)),
    wide(1630,631,1518,longview,shake=.46),
    hold(1198,795,611))
cut('n8',"can't",hold(1180,843,1540,tilt=-220),JAM(mem=True))
cut('n9','and',hold(1420,868,1180,pan=(0,0,1.0)),S(TW+'low',V(1200,697,1210),empty,tilt=-247,live=dict(minute=lambda f:minute(f.T))))
cut('n10','you clap/ten/eight/five/very/two',
    hold(1340,852,846,pan=(0,0,.96)),hold(1340,852,846),
    hold(1220,823,1120,push='fast',shake=.14),
    hold(1250,915,1530,pan=(-107,10,1)),
    wide(1370,608,1640,longview,tilt=188),
    hold(1460,847,1480),hold(1228,819,738))

def exits(f):
    world(f)
    u=clamp((f.T-at('n11','people'))/(at('n11',"rosie's")-at('n11','people')))
    def landings(c):
        # The lower doors open onto the broad steps. Higher cabins have
        # access to the tower gallery. Clear the windows from bottom up.
        x=pos(f.T)
        y=A.slope(x)+54-449
        opts=riders(f.T)
        for j in range(1,20):
            a=j*pi/10
            b=y-449*.867*cos(a)
            X=x+449*.867*sin(a)
            clear=ramp(u,.063*abs(j-10),.24+.079*abs(j-10))
            if clear:
                c.save()
                c.translate(X,b+.027*449)
                c.scale(.449,.449)
                c.push_group()
                A.cabin(c,j,0,1,dict(opts,crowd=False),0)
                c.pop_group_to_source()
                c.paint_with_alpha(clear)
                c.restore()
        for j in range(3):
            box(c,x-177-j*17,961+9*j,354+34*j,10,'eeb58f',2,1)
    f.put(45,landings)
    for j in range(5):
        walk=clamp(u*1.78-.19*j)
        x=1380-212*walk+46*(j-2)
        y=990+10*(j%2)
        f.on(P.TOWN[j],(x,y),'walk' if 0<walk<1 else 'idle',d=-1,k=.115,t=gait(P.TOWN[j],-212*walk,.115,'walk',-1))
def top(f):
    f.live(door=f.u(.05,.58),riders=False,rosie=False)
    # The rider is behind the sill. Only the loose shoe crosses in front.
    def sock(c,r):
        x,y=r['ankles']['l']
        box(c,x-25,y-16,48,30,'fff4de',10,2)
        rect(c,x-18,y-13,34,5,'de5672')
    # Keep the threshold in front until the door clears.
    def opening(c):
        u=f.u(.05,.58)
        c.save()
        c.rectangle(1720,660,480,224+214*u)
        c.clip()
        r=P.person(c,'ROSIE',1960,1095,f.T,-1,.96,emo='scared',look=(-.54,.88))
        sock(c,r)
        c.restore()
    f.put(40,opening)
    def loose(c):
        u=f.u(.46,1)
        if u<=0:return
        shoe(c,1917-206*u,1076+357*u*u,.51+.27*u,3*u)
    f.put(1200,loose)
def shoe(c,x,y,k,a):
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k)
    box(c,-50,-46,77,59,'fbf9de',12,5)
    box(c,-54,-21,127,42,'fff6e2',15,5)
    rect(c,-49,6,118,10,'de5672')
    for x in (3,17,31):stroke(c,[(x,-20),(x-5,-6)],A.ink,3)
    c.restore()
def fall(f):
    u=f.u(.05,.87)
    f.put(80,lambda c:shoe(c,1430-160*u,257+996*u*u-(55*sin(pi*f.u(.87,1))),.22+1.27*u,4*pi*u))
cut('n11',"rosie's/then/one of",wide(1330,889,844,exits,pan=(-38,16,1.15)),
    wide(1320,742,1570,exits,tilt=-514,push=1.76),
    S(TW+'ledge',V(1894,809,1080),top,tilt=99),
    S(TW+'low',V(1360,355,1170),fall,tilt=711))
def stairs(who):
    def climb(f):
        z=2+12*f.u()
        j=int(z)
        x,y=A.stair(z)
        k=.685 if who=='IDA' else .78
        h=K.height(who,k)
        legs={}
        for foot in 'lr':
            planted=foot=='lr'[j%2]
            u=z-j
            a,b=A.stair(j if planted else j-1+2*smooth(u))
            if not planted:b-=58*sin(pi*u)
            legs[foot]=((a-x)/h,(b-y)/h-.038)
        f.on(who,(x,y),'run',k=k,t=z*.28,ankles=legs,look=(.66,-.42))
    return S(TW+'stairs',V(618,878,1380),climb,pan=(1488,-692,.94),air=True,live=dict(first=186))
def rescue(f):
    l=f.id[4:]
    i=int(f.s.shot.action[-1])
    pull=l=='n16' and i==5
    ida=l=='n16' and i>=4
    u=f.u(.04,.91) if pull else 0
    f.live(door=1,riders=False,rosie=False)
    def grip(c):
        q=dict(reach={'r':(.44,-.51),'l':(.035,-.356)},emo='scared' if l=='n13' else 'sad' if l=='b2' else 'focused',**f.face('BEN','BEN'))
        r=dict(emo='sad' if l=='r2' else 'scared',**f.face('ROSIE','ROSIE'))
        if l=='r2':r['look']=(-.55,.47-1.15*f.u(.15,.65))
        if l=='b2':
            q.update(lean=.57-.23*f.u(),look=(.8,-.6),face_yaw=.61)
        if l=='n12' and i==2:
            a=f.u()
            rb=P.person(c,'BEN',1195,1095,f.T,1,1.13,lean=.23+.53*a,reach={'r':(.25+.15*a,-.47),'l':(.04,-.359)},emo='focused')
            rr=P.person(c,'ROSIE',1830-264*a,1095,gait('ROSIE',-264*a,1.13,'walk',-1),-1,1.13,'walk',lean=-.23,reach={'l':(-.28,-.51)},emo='scared')
            ax,ay=rr['ankles']['l']
            box(c,ax-32,ay-17,63,34,'fff4de',11,3)
            rect(c,ax-22,ay-12,44,5,'de5672')
            f.rigs(rb,rr)
            return
        if l=='n12' and i==3:
            a=1-f.u(.04,.32)
            q.update(reach={'r':(.416-.162*a,-.445+.086*a),'l':(.035,-.356)})
        if l=='n15' or l=='n16' and i==3:                 # it hurts, and he holds
            q.update(effort(f.T,.45 if l=='n15' else .9,1,pain=True,yaw=.40,roll=-.42))
        rb,rr,ri=P.rescue(c,1195-153*u,1095,f.T,1,1.13,u,ida,ben=q,rosie=r)
        f.rigs(rb,rr)
    f.put(1320,grip)
def ledge(x,y,w,**kw):return S(TW+'ledge',V(x,y,w),rescue,**kw)
def grip(**kw):return ledge(1432,853,381,**kw)
def hurt(**kw):return ledge(1430,832,570,**kw)
cut('n12','you lean/and you/her foot',stairs('BEN'),ledge(1120,788,1550,pan=(198,0,1.07)),
    ledge(1424,822,600,push='fast'),ledge(1548,1064,538,pan=(25,43,1.06)))
cut('n13','',ledge(1412,760,786))
cut('r2','',ledge(1492,705,983))
cut('b2','',ledge(1480,720,942))
def street(f):
    eleven=f.id=='c07_o3'
    many=f.id=='c07_n16'
    u=f.u(.09,.65)
    f.put(54,lambda c:A.wheel(c,1765,1196-1900,1900,angle(at('n11','people'))))   # the wheel is still wedged against the tower
    f.on('OMAR',(936,1262),k=.93,emo='scared' if eleven else 'surprise' if many else 'focused',look=(.54,-.98),
         face_yaw=.35,mouth=.52+.47*(u if eleven else abs(sin(5*f.T))),
         reach={'r':(.31,-.50-.17*u)},cord=False,
         after=lambda c,r:T.dial(c,*r['hands']['r'],.51,watch(f),False))
    for j,x in enumerate((195,417,653,1450,1690,1930,2190)):
        f.on(P.TOWN[j+7],(x,1224+23*sin(j*7)),d=1 if j<3 else -1,k=.89+.034*sin(j*7),
             look=(.27,-.92),emo='surprise',mouth=.57+.34*sin(8*f.T+j),ra=(1.53+.14*j,.26))
    if many:
        def ascent(c):
            c.save()
            for j in range(3):
                c.rectangle(1146,687+164*j,108,105)
            c.clip()
            P.person(c,'IDA',1162+77*f.u(),1041-257*f.u(),gait('IDA',77*f.u(),.214),1,.214,'run',look=(.35,-.74))
            c.restore()
        f.put(53,ascent)
def watch(f):
    marks=[(at('n14'),3),(at('n14','eight'),8),(at('n14','nine'),9),
           (at('n14','ten'),10),(at('o3'),11),(at('n16','twelve'),12),(at('n16','twenty'),20)]
    for (a,n),(b,m) in zip(marks,marks[1:]):
        if f.T<b:return f'{n+(m-n)*clamp((f.T-a)/(b-a)):05.2f}'
    return '20.00'
cut('n14','eight',S(TW+'low',V(1040,1026,1060),street),WATCH(watch))
cut('n15','',hurt())
cut('o3','',S(TW+'low',V(1010,985,800),street,push='fast'))
cut('n16','twenty/your/and at/and pulls',S(TW+'low',V(1195,751,2130),street,tilt=16,pan=(0,0,.92),air=True),
    stairs('IDA'),hurt(shake=.46),ledge(1340,767,1010,pan=(-56,0,.67)),
    ledge(1230,841,1430,pan=(-120,0,.91)))

# Contact inserts deliberately frame only a cuff and part of each torso.
hand_details={'c07_n12_03','c07_n15_01','c07_n16_03'}
WAIVE={
    # Intentional cut away from Ben to the hand insert, then back on Ten.
    'POP':{'c07_n10_01','c07_n10_02'},
    # The test compares a rotated baseline to an axis-aligned panel. Both
    # flagged angles checked full size, all letters inside the red rectangle.
    'TEXT_OUT':{'c07_n5_02'},
    'HEAD_EDGE':hand_details,
    'EDGE_CUT':{'c07_n12_03','c07_n15_01','c07_n16_03'},
    # Tracking lenses hold Ben still. Paving moves at Ben's gait speed.
    'WALK_IN_PLACE':{'c07_n10_04','c07_n5_03'},
    # Cabin floor high above Main St, then the cabin sill. On the lip it is
    # the inside sock, not the hip projection, which rests on stone.
    'FEET_OFF_FLOOR':{'c07_n11_02','c07_n11_03','c07_n12_02','c07_n16_04','c07_n16_05'},
    # The baker is stationary relative to the tracking street. Ida hauls the
    # pair bodily back from the edge, no walking during this short skid.
    # n9: the rolling wheel pushes Ben backwards, his planted shoes skid.
    'SLIDE_NO_STEPS':{'c07_n9_01','c07_n5_03','c07_n16_05'},
}
