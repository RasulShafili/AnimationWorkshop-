"""Red Marble: things and actions with things. m = pixels per metre, k = scale of people (m / K.PPM)."""
from math import sin,cos,pi,atan2
from filmkit.lib import K,M,A,OB,FX,SL
import be_people as P
import be_places as W
import la_hands as LH
from la_core import box,rect,line,poly,halo,oval,grad,label
from la_hands import grasp
import importlib,sys
sys.path.append('/home/rasul/Desktop/Animations/longform25/assetlib') if '/home/rasul/Desktop/Animations/longform25/assetlib' not in sys.path else None
sys.path.append('/home/rasul/Desktop/Animations/longform25') if '/home/rasul/Desktop/Animations/longform25' not in sys.path else None
CAT,DOG=[importlib.import_module('assetlib.animals.'+n) for n in('cat','dog')]
SOFA=importlib.import_module('assetlib.home.sofa')
ink,cream,gold,coral,teal,white=W.ink,W.cream,W.gold,W.coral,W.teal,W.white
dot=W.dot
def clamp(q):return max(0,min(q,1))
def smooth(q):q=clamp(q);return q*q*(3-2*q)
def ppm(k):return K.PPM*k
def arms(d,a,b):return dict(zip(M.lead(d),[(a[0]*d,a[1]),(b[0]*d,b[1])]))
class at:
    def __init__(s,c,x,y,k=1,rot=0,d=1):s.c,s.a=c,(x,y,k,rot,d)
    def __enter__(s):
        x,y,k,rot,d=s.a;s.c.save();s.c.translate(x,y);s.c.rotate(rot);s.c.scale(k*d,k);return s.c
    def __exit__(s,*a):s.c.restore()
# ---------------------------------------------------------------- bus
BUS_FRONT=(452,-48)
def bus_point(x,y,m,tilt,p=BUS_FRONT):
    a,b=p[0]*m/100,p[1]*m/100
    return x+a*cos(-tilt)-b*sin(-tilt),y+a*sin(-tilt)+b*cos(-tilt)
def bus(c,x,y,m,tilt=0,riders=(),t=0,emo='surprise',roll=0,sign='BEACH'):
    """x, y = ground point of the rear wheel; front at the right; tilt lifts the front."""
    q=m/100
    W.halo(c,x+180*q,y+4,330*q,20*q,'26384a',.35)
    c.save();c.translate(x,y);c.rotate(-tilt)
    k=m/K.PPM
    # inside
    c.save();c.scale(q,q);box(c,-105,-232,545,196,'6a5a62',30,0);c.restore()
    for i,(who,xx) in enumerate(riders):
        c.save();c.rectangle((-92)*q,-216*q,512*q,100*q);c.clip()
        P.person(c,who,xx*q,-26*q+(8*q if K.CAST[who].get('age')=='kid' else 0),t+i*.4,1 if i%2 else -1,k,emo=emo,look=(.7,.5),face_yaw=.4);c.restore()
    c.scale(q,q)
    c.push_group()
    box(c,-115,-250,565,214,'ff7657',34,6)
    c.save();c.set_operator(0);box(c,-115,-250,565,214,'000000',0,0,0);c.restore()
    g=c.pop_group()
    # shell with window holes
    import cairo
    c.save();c.new_path()
    c.rectangle(-140,-280,620,270)
    wins=[(-90,118),(42,118),(174,118),(306,104)]
    for wx,ww in wins:
        c.new_sub_path();c.move_to(wx,-206);c.line_to(wx,-124);c.line_to(wx+ww,-124);c.line_to(wx+ww,-206);c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip()
    box(c,-115,-250,565,214,'ff7657',34,6)
    rect(c,-112,-118,559,30,cream);c.restore()
    line(c,[(-112,-118),(447,-118)],ink,4);line(c,[(-112,-88),(447,-88)],ink,4)
    for wx,ww in wins:
        c.new_path();c.rectangle(wx,-206,ww,82);W.K.I and c.set_source_rgba(.75,.95,1,.22);c.fill_preserve();c.set_source_rgb(.15,.22,.29);c.set_line_width(6);c.stroke()
        line(c,[(wx+16,-136),(wx+46,-196)],white,7,.5)
    box(c,120,-292,170,40,cream,10,5);label(c,sign,205,-262,32,ink)
    box(c,414,-86,36,28,'fff0a8',8,4);box(c,430,-58,36,18,'cfd8de',7,4)
    box(c,-120,-58,30,18,'cfd8de',7,4)
    for wx in(0,345):
        oval(c,wx,-34,52,50,'8c3f34',5);oval(c,wx,-34,40,40,'2b3440',5);oval(c,wx,-34,21,21,'cfd8de',4)
        for i in range(5):a=roll+i*2*pi/5;dot(c,wx+13*cos(a),-34+13*sin(a),3,ink)
    c.restore()
def hold_bus(c,x,y,k,t=0,tilt=.2,who='BLOOM',riders=(),wob=.006,d=-1,**pose):
    """she stands in front of the bus and holds the bumper with one hand; returns (rig, bumper)"""
    m=ppm(k);a=tilt+wob*sin(2.2*t)
    # rear wheel so that the bumper is above her leading hand
    H=K.height(who,k);hx,hy=x+d*.20*H,y-.93*H
    rx=hx-(BUS_FRONT[0]*cos(a)+BUS_FRONT[1]*sin(a))*m/100
    bus(c,rx,y-6,m,a,riders,t)
    bx,by=bus_point(rx,y-6,m,a)
    p=dict(reach=arms(d,((bx-x)/H*d,(by+.02*m-y)/H),(-.13,-.36)),emo='smile',motion_yaw=.45*d);p.update(pose)
    r=P.person(c,who,x,y,t,d,k,**p);return r,(bx,by),a
def tilt_for(x,y,k,who='BLOOM',d=-1):
    """tilt that puts the bumper at the height of her raised hand"""
    m=ppm(k);H=K.height(who,k);need=.93*H-.02*m
    lo,hi=0,.6
    for _ in range(30):
        a=(lo+hi)/2;h=(BUS_FRONT[0]*__import__('math').sin(a)-BUS_FRONT[1]*cos(a))*m/100
        lo,hi=(a,hi) if h<need else (lo,a)
    return a
# ---------------------------------------------------------------- animals
def cat(c,x,y,m,d=1,t=0,walk=False):CAT.draw(c,x,y,m*1.25,d,dict(pose='walking',phase=t*1.3) if walk else dict(pose='sitting'))
def dog(c,x,y,m,d=1,t=0,walk=False,sit=False,wag=None):
    s=dict(pose='walking',phase=t*1.5) if walk else dict(pose='sitting' if sit else 'standing',wag=.6*sin(9*t) if wag is None else wag)
    DOG.draw(c,x,y,m*1.75,d,s)
def cow(c,x,y,m,d=1,t=0,legs=0):
    """2.2 m long, calm"""
    with at(c,x,y,m/100,0,d):
        for xx,far in((-72,1),(58,1),(-50,0),(78,0)):
            a=legs*.35*sin(4*t+xx);c.save();c.translate(xx,-70);c.rotate(a);box(c,-10,-8,20,76,'d9d2cc' if far else white,7,4);box(c,-12,58,24,14,'4a4048',4,4);c.restore()
        line(c,[(-98,-128),(-116,-96),(-112+6*sin(3*t),-58)],'e8e0d8',8);oval(c,-111+6*sin(3*t),-52,9,14,'4a4048',3)
        box(c,-100,-146,200,86,white,36,5)
        for a,b,p,q in((-56,-122,30,20),(10,-90,34,22),(56,-126,22,16),(-20,-140,16,8)):oval(c,a,b,p,q,'4a4048',0)
        oval(c,-20,-60,24,14,'ffb3b8',4)
        poly(c,[(74,-140),(112,-176),(136,-150),(110,-108),(84,-96)],white,5)
        for s in(-1,1):oval(c,122+s*30,-184,18,9,white,4)
        for s in(-1,1):line(c,[(122+s*13,-200),(122+s*18,-216)],'e8c98a',8)
        box(c,98,-206,50,62,white,20,5);oval(c,108,-190,14,18,'4a4048',0)
        oval(c,126,-146,31,20,'ffb3b8',4);dot(c,116,-147,4,'8a4a52');dot(c,137,-147,4,'8a4a52')
        for xx in(112,136):oval(c,xx,-180,5,7,ink,0);dot(c,xx+1.5,-182,2,white)
# ---------------------------------------------------------------- heavy things that people lift (origin: middle of the bottom)
def piano(c,x,y,m,t=0):OB.piano(c,x,y,m)
def sofa(c,x,y,m,d=1):
    with at(c,x,y,m/100):
        for a in(-78,78):box(c,a-7,-12,14,14,'7a4a34',3,4)
        box(c,-92,-84,184,60,'2fa7a0',24,5)
        for a in(-41,41):box(c,a-41,-46,82,26,'5cc9bf',10,4)
        for a in(-1,1):box(c,a*92-16,-60,32,50,'25908a',14,5)
        for a in(-48,52):box(c,a-18,-66,36,30,gold,8,4)
def boat(c,x,y,m,d=1,name='PENNY'):
    with at(c,x,y,m/100,0,d):
        poly(c,[(-190,-78),(-150,-6),(120,-6),(196,-92),(150,-74),(-150,-66)],coral,6)
        line(c,[(-190,-78),(-150,-66),(150,-74),(196,-92)],white,13);line(c,[(-150,-36),(150,-40)],'c9493a',5);label(c,name,-60,-28,30,white)
def oven(c,x,y,m,t=0,glow=1):
    with at(c,x,y,m/100):
        box(c,-34,-196,30,66,'39404c',4,5);box(c,-88,-140,176,132,'4b5563',14,6)
        for d in(-66,66):box(c,d-12,-12,24,12,'2b3038',4,4)
        box(c,-62,-116,124,62,'2b3038',10,5);grad(c,-54,-108,108,46,'ffb43c','ff6a3a')
        if glow:halo(c,0,-84,90,60,'ffb43c',.35+.1*sin(8*t))
        for i in range(4):line(c,[(-40+27*i,-108),(-40+27*i,-62)],'2b3038',5)
        box(c,-62,-44,124,24,'6b7686',6,4)
        for i in range(4):dot(c,-42+28*i,-32,6,gold)
def flour(c,x,y,m,n=6):
    """a ton of sacks"""
    with at(c,x,y,m/100):
        for i,(a,b) in enumerate(((-58,0),(0,0),(58,0),(-29,-46),(29,-46),(0,-92))[:n]):
            box(c,a-36,b-50,72,50,'f3e6c8',16,4);label(c,'FLOUR',a,b-18,14,'b5654a')
def overhead(c,who,x,y,k,thing,t=0,d=1,walk=False,bob=0,gap=.0,**pose):
    """the thing lies on both raised round hands, clear of the hair. thing(c,x,y,m), y = its underside.
    walk = name of the gait (x is given by the caller)"""
    H=K.height(who,k);m=ppm(k)
    a=M.pose('cheer',.4,d,who);p=dict(reach=a['reach']);
    for q in('elbows','elbow'):
        if q in a:p[q]=a[q]
    p.update(motion_yaw=.25*d,face_yaw=.3*d,emo='smile');p.update(pose)
    r=P.person(c,who,x,y,t,d,k,walk or 'cheer',**p) if walk else P.person(c,who,x,y,.4,d,k,'cheer',**{q:v for q,v in p.items() if q not in('reach','elbows')})
    h=r['hands'];x1,y1,hr=r['head'][:3]
    top=min(h['l'][1],h['r'][1])-.03*H
    yy=min(top,y1-hr*(1.08+gap)) if walk or True else top
    thing(c,(h['l'][0]+h['r'][0])/2,top+bob,m)
    for q in('l','r'):grasp(c,who,r,q)
    return r
# ---------------------------------------------------------------- small things
def card(c,x,y,k=1,n=2,name='',rot=0,stamp=0,back='BACK BY SIX',col=None):
    with at(c,x,y,k,rot):
        box(c,-250,-160,500,320,cream,24,8);rect(c,-246,-128,492,60,col or W.CARD[(n*7)%6])
        label(c,'THE STRENGTH LIBRARY',0,-84,35,white)
        label(c,'CARD',-150,-14,34,'8a97a5');label(c,str(n),-150,72,96,ink)
        label(c,'1 TON',90,14,68,coral)
        line(c,[(-20,84),(210,84)],'b9c4cc',4)
        if name:label(c,name,95,74,40,teal)
        label(c,back,95,128,31,ink)
        if stamp:
            c.save();c.translate(-20,20);c.rotate(-.18);c.push_group();box(c,-190,-52,380,104,cream,16,11);c.pop_group()
            for a in(0,1):
                c.new_path();c.rectangle(-190+a*12,-56+a*12,380-a*24,112-a*24);c.set_source_rgba(.85,.26,.35,.9);c.set_line_width(9-4*a);c.stroke()
            label(c,'RETURNED',0,26,68,'d8435a');c.restore()
def star(c,x,y,r,a=1,rot=0,col='ffd94f'):FX.star4(c,x,y,r,col=col,a=a,k=.32,rot=rot)
def pop(c,x,y,m,u,n=9):
    """little gold stars where two hands meet, u = seconds since"""
    if u<0 or u>.9:return
    q=u/.9
    for i in range(n):
        a=i*2*pi/n+.3;r=(.12+.42*(1-(1-q)**2))*m
        star(c,x+r*cos(a),y+r*.8*sin(a),(.075-.05*q)*m,1-q**3,a)
def shake(c,who,x,y,t,k,d=1,on=1,wear=None,names=None,emos=('smile','smile'),pumps=True,spark=True,**pose):
    """who[0] at the left looks right, who[1] looks left; the hands meet at x from .4 s on. on 0..1 = arms out."""
    m=ppm(k);q=smooth(t/.4)*on
    HH=[K.height(w,k) for w in who];Y=y-.485*min(HH)-(.0 if HH[0]==HH[1] else .03*max(HH))
    Y+=(.018*m*sin(2*pi*1.9*(t-.4)) if pumps and .4<t<1.7 else 0);out={}
    for i,w in enumerate(who):
        s=1 if i==0 else -1;H=HH[i];xx=x-s*.262*H
        a=((x-s*.030*H-xx)/H*s,(Y-y)/H);rest=(.13,-.36)
        go=[rest[j]+(a[j]-rest[j])*q for j in(0,1)]
        p=dict(reach=arms(s,go,(-.13,-.36)),motion_yaw=.5*s,face_yaw=.55*s,look=(.8*s,.05+.5*(HH[1-i]<H*.9)-.3*(HH[1-i]>H*1.12)),emo=emos[i],arms_front=True)
        p.update(pose)
        out[w]=P.person(c,w,xx,y,t+.3*i,s,k,**p)
    if q>.97:
        grasp(c,who[0],out[who[0]],'r')
        if spark:pop(c,x,Y,m,t-.42)
    return out
def bigshake(c,t,a,b,cola,colb,amp=1,u0=.35,num=None):
    """close-up on a 1920 x 1080 sheet: two sleeves, two round hands; the ton jumps over"""
    q=smooth(t/u0);w=sin(2*pi*1.9*max(0,t-u0))*18*(t-u0<1.5)*amp
    X,Y=960,560+w
    for s,skin,col in((-1,a,cola),(1,b,colb)):
        x=X+s*(62+520*(1-q));xx=x+s*820;yy=Y+250
        line(c,[(x+s*70,Y+12),(xx,yy)],ink,206);line(c,[(x+s*70,Y+12),(xx,yy)],col,190)
        line(c,[(x+s*58,Y-84),(x+s*112,Y+100)],ink,40);line(c,[(x+s*58,Y-84),(x+s*112,Y+100)],W.N.shell and white,26)
        oval(c,x,Y,112,108,skin,9);oval(c,x-24,Y-38,34,22,white,0,.35)
    if t>u0:
        v=t-u0
        if v<.9:
            for i in range(12):
                an=i*pi/6+.2;r=160+430*(1-(1-v/.9)**2);star(c,X+r*cos(an),Y+r*.7*sin(an),52*(1-v),1,an)
        if num:
            z=smooth(v/.25);c.save();c.translate(X,Y-300-20*v);c.scale(z,z);label(c,num,0,50,140,ink);label(c,num,-6,42,140,gold);c.restore()
def push_up(c,who,x,y,k,t,rate=.55,bend=None,d=1,emo='angry',**pose):
    """push-up: straight body on the toes and the round hands. bend 0 = arms straight, 1 = nose near the floor. x = middle"""
    from math import tan
    u=.5-.5*cos(2*pi*rate*t) if bend is None else bend
    H=K.height(who,k);S_=.655
    ang=(.50-.33*u)
    W.halo(c,x,y+4,.45*H,.03*H,'26384a',.4)
    c.save();c.translate(x-d*.42*H,y-.055*H);c.scale(d,1);c.rotate(pi/2-ang)
    hx,hy=S_*cos(ang)*sin(ang)-.02,-S_*cos(ang)*cos(ang)
    p=dict(emo=emo,motion_yaw=1.05,face_yaw=.75,look=(.5,-.6),no_shadow=True,arms_front=False,reach={'l':(hx,hy-.012),'r':(hx+.012,hy+.012)});p.update(pose)
    r=P.person(c,who,0,0,0,1,k,**p)
    c.restore();return u
def gull(c,*a,**k):W.gull(c,*a,**k)
def puff(c,x,y,m,t):
    """breath of somebody tired"""
    for i in range(3):
        q=(t*.8+i/3)%1;oval(c,x+.35*m*q,y-.12*m*q,.05*m*(1+q),.04*m*(1+q),white,2,.8*(1-q))
def sweat(c,r,t,n=3):
    x,y,h=r['head'][:3]
    for i in range(n):
        q=(t*1.1+i/n)%1;s=-1 if i%2 else 1
        oval(c,x+s*(.95+.35*q)*h,y-(.5-.3*i*.4)*h+.8*h*q*q,.07*h,.10*h,'9fe3fb',2,1-q)

def bank(c,x,y,m):
    with at(c,x,y,m/100):
        box(c,-150,-26,300,26,'e9dfc8',4,5);box(c,-130,-170,260,146,'fff6dd',4,5)
        for i in range(5):box(c,-118+i*50,-166,28,140,'ffffff',5,4)
        poly(c,[(-156,-170),(0,-250),(156,-170)],'f2c14e',6);label(c,'BANK',0,-184,44,ink)
def hammer(c,x,y,m,rot=0):
    with at(c,x,y,m/100,rot):box(c,-5,-62,10,66,'c98f5c',4,3);box(c,-26,-84,52,28,'7a8593',5,4)
def sock(c,x,y,k=1,t=0):
    with at(c,x,y,k,.05*sin(1.8*t)):
        poly(c,[(-46,0),(46,0),(48,190),(130,250),(120,300),(30,300),(-44,230)],'f4f1e6',8)
        for j in range(2):line(c,[(-46,26+30*j),(46,26+30*j)],coral,15)
        poly(c,[(88,232),(130,250),(120,300),(78,300)],teal,5)
        for i in range(4):
            q=(t*.8+i/4)%1;oval(c,-20+45*i,306+260*q*q,8,13,'5cc3ea',2,1-q)
def biscuit(c,x,y,r):
    oval(c,x,y,r,r,'d9a058',max(3,.05*r));[dot(c,x+a*r,y+b*r,.13*r,'8e5a2c') for a,b in((-.5,-.3),(.4,-.4),(0,.1),(-.3,.5),(.6,.3))]
def note(c,x,y,r,a=1,col=gold):
    line(c,[(x,y),(x,y-2.6*r),(x+1.1*r,y-2.1*r)],col,.36*r,a);oval(c,x-.55*r,y,.75*r,.55*r,col,0,a)
def prone(c,who,x,y,k,t=0,d=1,hands=None,emo='scared',shake_=0,sleeve='3f9a55',**pose):
    """lies flat on the front, x = feet, head at x + .85 H. hands = (far, near) picture points the two arms go to"""
    H=K.height(who,k);sh=(x+d*.60*H,y-.075*H);w=shake_*.005*H*sin(38*t)
    hands=hands or ((x+d*1.13*H,y-.10*H),(x+d*1.09*H,y-.005*H))
    skin=K.CAST[who]['skin'];edge='2b4a35'
    def arm_(q,s0,w_):
        qx,qy=q[0],q[1]+w_;ux,uy=qx-s0[0],qy-s0[1];n=(ux*ux+uy*uy)**.5
        a=[s0,(qx-ux/n*.03*H,qy-uy/n*.03*H)]
        line(c,a,edge,.092*H);line(c,a,sleeve,.080*H);oval(c,qx,qy,.043*H,.043*H,skin,max(3,.006*H))
    arm_(hands[0],(sh[0],sh[1]-.03*H),w)
    def loc(q,oy):                                           # the drawn arm of the figure lies under the long sleeve
        ux,uy=q[0]-sh[0],q[1]-(sh[1]+oy*H);n=(ux*ux+uy*uy)**.5
        X,Y=sh[0]+ux/n*.27*H,sh[1]+oy*H+uy/n*.27*H
        return ((Y-(y-.075*H))/H,-(X-x)*d/H)
    rg={'l':loc(hands[1],.045),'r':loc(hands[1],.045)}
    c.save();c.translate(x,y-.075*H);c.scale(d,1);c.rotate(pi/2)
    p=dict(emo=emo,motion_yaw=1.0,face_yaw=.8,look=(.6,-.7),no_shadow=True,arms_front=False,reach=rg);p.update(pose)
    r=P.person(c,who,0,0,0,1,k,**p);c.restore()
    arm_(hands[1],(sh[0],sh[1]+.045*H),-w)
    def out(q):return (x+d*(-q[1]),y-.075*H+q[0])
    r=dict(r,hands=dict(l=hands[0],r=hands[1]),H=H);h=r['head'];r['head']=(*out(h[:2]),*h[2:])
    return r
def sleeper(c,who,x,y,k,t=0):
    """lies on his back in the air, y = the hands under him, head at the left"""
    H=K.height(who,k)
    c.save();c.translate(x+.5*H,y-.10*H);c.rotate(-pi/2+.02*sin(2*t))
    P.person(c,who,0,0,0,1,k,emo='sleepy' if False else 'smile',blink=1,no_shadow=True,motion_yaw=.2,face_yaw=.1,reach={'l':(-.13,-.36),'r':(.13,-.36)});c.restore()
    for i in range(3):
        q=(t*.45+i/3)%1;label(c,'z',x-.30*H-50*q,y-.32*H-120*q,34+34*q,'fff6dd')
def tick_card(c,x,y,k,n,name):card(c,x,y,k,n,name)

# ================================================================ Red Marble
def wheel(c,x,y,r,roll=0,hub='f3cf72'):
    oval(c,x,y,r,r,'33283e',5);oval(c,x,y,r*.55,r*.55,hub,4)
    for i in range(5):a=roll+i*2*pi/5;dot(c,x+r*.34*cos(a),y+r*.34*sin(a),r*.08,ink)
def truck(c,x,y,m,d=1,roll=0,sag=0,crate=True,sign='VIC'):
    """Vic's truck, 4.6 m long, x = middle, y = ground (or the hands under the wheels)"""
    with at(c,x,y,m/100,0,d):
        c.save();c.translate(0,sag)
        box(c,-228,-150,250,104,'d8953a',10,7);box(c,-236,-160,266,18,'a8691f',6,5)
        for i in range(4):line(c,[(-222,-124+22*i),(16,-124+22*i)],'a8691f',4,.6)
        if crate:
            for bx,w,h,col in((-206,92,62,'b8895a'),(-104,84,46,'c99a66')):box(c,bx,-160-h,w,h,col,5,5);line(c,[(bx+8,-160-h+8),(bx+w-8,-168)],'7a5634',5)
        poly(c,[(26,-52),(26,-214),(44,-230),(128,-230),(162,-146),(226,-134),(232,-52)],'e8663f',7)
        poly(c,[(48,-208),(120,-208),(146,-148),(48,-148)],'bfe9ec',5);line(c,[(66,-160),(92,-200)],white,7,.7)
        line(c,[(40,-140),(150,-140)],'b8432a',4);box(c,56,-130,26,8,ink,3,0);oval(c,222,-112,13,17,'fff0a8',4)
        box(c,-236,-60,474,20,'5a4a50',7,5);box(c,218,-66,28,24,'c3ccd6',5,4)
        c.restore()
        c.save();c.scale(d,1);label(c,sign,(-100)*d,-84,54,white);c.restore()
        for wx in(-150,150):wheel(c,wx,-38,38,roll*d)
def van(c,x,y,m,d=1,sink=0,roll=0,rot=0):
    """the baker's van, 3.6 m; sink = metres the wheels are in the sand"""
    with at(c,x,y+sink*m,m/100,rot,d):
        poly(c,[(-180,-44),(-180,-216),(-164,-232),(84,-232),(150,-142),(184,-126),(186,-44)],'f7dfb4',7)
        rect(c,-176,-108,358,20,'d8553d');poly(c,[(62,-212),(82,-212),(130,-144),(62,-144)],'bfe9ec',5)
        c.save();c.scale(d,1);label(c,'BREAD',-62*d,-138,58,'d8553d');c.restore()
        oval(c,178,-92,10,14,'fff0a8',4);box(c,-184,-54,372,16,'5a4a50',6,4)
        for wx in(-112,112):wheel(c,wx,-36,36,roll)
def car(c,x,y,m,d=1):
    with at(c,x,y,m/100,0,d):
        poly(c,[(-196,-46),(-196,-96),(-130,-108),(-88,-152),(52,-152),(104,-106),(188,-92),(196,-46)],'8fb04e',7)
        poly(c,[(-108,-108),(-78,-140),(-22,-140),(-22,-108)],'bfe9ec',4);poly(c,[(-8,-108),(-8,-140),(44,-140),(80,-108)],'bfe9ec',4)
        oval(c,186,-76,9,11,'fff0a8',4);box(c,-200,-56,400,14,'5a4a50',6,4)
        for wx in(-118,116):wheel(c,wx,-32,32)
def jar(c,x,y,k=1,open_=0,n=5,rot=0):
    """pickle jar, y = its foot; about 150 px high at k = 1"""
    with at(c,x,y,k,rot):
        box(c,-52,-128,104,128,'d6efdc',22,6)
        for i in range(n):oval(c,-28+(i%3)*28,-32-34*(i//3)-5*(i%2),13,24,('6f9a3c','82ad48')[i%2],4)
        box(c,-42,-86,84,34,cream,5,4);label(c,'PICKLES',0,-62,19,'5a7a2c')
        line(c,[(-40,-112),(-40,-20)],white,6,.7)
        if open_>=2:return
        c.save();c.translate(0,-128-46*open_);c.rotate(.5*open_);box(c,-48,-24,96,26,'d8553d',7,5);[line(c,[(-34+17*i,-20),(-34+17*i,-3)],'a83a2a',3) for i in range(5)];c.restore()
def lemonade(c,x,y,k=1,full=.8):
    """y = foot; 150 px high at k = 1"""
    with at(c,x,y,k):
        poly(c,[(-40,-140),(-30,0),(30,0),(40,-140)],'eefaf8',6);q=140*full
        poly(c,[(-30-10*q/140+3,-q),(-27,-4),(27,-4),(30+10*q/140-3,-q)],'ffe169',0)
        oval(c,22,-138,24,24,'fff3a0',5);oval(c,22,-138,15,15,'ffd94f',0);line(c,[(-12,-30),(-30,-186)],'d8553d',9)
def icecream(c,x,y,k=1,n=1):
    """y = the round hand; n scoops"""
    with at(c,x,y,k*1.0):
        poly(c,[(-22,-52),(22,-52),(0,16)],'e0a050',4);line(c,[(-12,-46),(6,-6)],'b8763a',3);line(c,[(12,-46),(-6,-6)],'b8763a',3)
        for i in range(n):oval(c,0,-68-34*i,25,24,('ffc2d6','fff3da','a8e0c0','c9a0ea','ffd27a')[i%5],4)
def suitcase(c,x,y,m):
    """hangs from the handle: x, y = handle... foot is y, .62 m high"""
    with at(c,x,y,m/100):
        box(c,-40,-62-14,80,22,'00000000' if False else '7a4a34',9,5);box(c,-26,-70,52,12,'c98a5c',4,0)
        box(c,-62,-60,124,60,'b8613a',10,6);[box(c,q-7,-60,14,60,'f3cf72',2,4) for q in(-34,34)]
def barrel(c,x,y,m,lid=False):
    with at(c,x,y,m/100):
        poly(c,[(-44,-108),(-56,-54),(-44,0),(44,0),(56,-54),(44,-108)],'b8763a',6)
        for q in(-22,0,22):line(c,[(q,-104),(q*1.25,-54),(q,-4)],'7a4a26',4)
        for yy,w in((-84,50),(-24,50)):line(c,[(-w,yy),(w,yy)],'6d6470',9)
def goat(c,x,y,m,d=1,t=0,walk=False,lie=False):
    """white goat, about 1 m at the head"""
    with at(c,x,y+(26*m/100 if lie else 0),m/100,0,d):
        if not lie:
            for i,q in enumerate((-30,-20,20,30)):
                a=.42*sin(7*t+i*2.1) if walk else 0;line(c,[(q,-38),(q+30*sin(a),-2-6*max(0,sin(7*t+i*2.1))*walk)],ink,13);line(c,[(q,-38),(q+30*sin(a),-4-6*max(0,sin(7*t+i*2.1))*walk)],'f0e8dc',8)
        oval(c,0,-54,44,25,'fbf5ea',5);oval(c,-14,-60,12,9,'d9b48a',0);oval(c,12,-48,9,7,'d9b48a',0)
        poly(c,[(-42,-62),(-58,-78+4*sin(6*t)),(-46,-54)],'fbf5ea',4)
        poly(c,[(26,-66),(40,-92),(60,-88),(44,-46)],'fbf5ea',5);oval(c,56,-94,20,14,'fbf5ea',5);oval(c,70,-91,7,8,'f2c4b4',3)
        for q in(46,54):line(c,[(q,-104),(q-10,-124),(q-20,-128)],'8a7a70',6)
        poly(c,[(42,-98),(26,-96),(40,-88)],'e8d8c8',3);oval(c,58,-98,3.4,4.6,ink,0);poly(c,[(60,-80),(66,-64),(70,-81)],'fbf5ea',3)
        j=2.2*sin(9*t);line(c,[(64,-85+j*.4),(74,-86+j*.4)],ink,2.6)
def spoon(c,x,y,k=1,rot=0):
    with at(c,x,y,k,rot):box(c,-150,-9,210,18,'b9c3ce',8,5);oval(c,92,0,48,30,'c9d2dc',5);oval(c,90,-3,32,17,'e6ecf1',0)
def bigcactus(c,x,y,m):W.cactus(c,x,y,m/100*1.05)
def well(c,x,y,m):
    with at(c,x,y,m/100):
        for q in(-66,66):box(c,q-7,-214,14,150,'8a5636',3,5)
        poly(c,[(-104,-204),(0,-262),(104,-204)],'c94f3a',6);box(c,-84,-74,168,74,'b8a89a',12,6)
        for i in range(8):box(c,-80+(i%4)*41,-70+34*(i//4),38,30,('c9bbad','a99a8c')[(i+i//4)%2],7,3)
def crane(c,x,y,m):pass
def crown_veil(c,r):
    x,y,h=r['head'][:3];poly(c,[(x-h*.9,y-h*.5),(x,y-h*1.25),(x+h*.9,y-h*.5),(x+h*1.35,y+h*1.6),(x+h*.95,y+h*1.5),(x+h*.99,y-h*.10),(x+h*.55,y-h*.66),(x-h*.55,y-h*.66),(x-h*.99,y-h*.10),(x-h*.95,y+h*1.5),(x-h*1.35,y+h*1.6)],'fffdf6',4,.8)
def armtable(c,x,y,m):
    with at(c,x,y,m/100):
        box(c,-70,-82,140,14,'c98f5c',5,6)
        for q in(-56,56):box(c,q-7,-70,14,70,'8a5636',3,5)
def fence(c,x0,x1,y,m):
    for i in range(int((x1-x0)/(.55*m))+1):box(c,x0+i*.55*m-.05*m,y-1.0*m,.10*m,1.0*m,'c98f5c',4,4)
    for q in(.38,.78):box(c,x0-.1*m,y-q*m,x1-x0+.2*m,.10*m,'b0763f',3,4)
def icevan(c,x,y,m,d=1):
    with at(c,x,y,m/100,0,d):
        poly(c,[(-170,-40),(-170,-226),(96,-226),(150,-138),(176,-124),(176,-40)],'ffe0ea',7);box(c,-140,-190,170,82,'5a3a4a',6,5)
        for i in range(7):poly(c,[(-150+27*i,-196),(-123+27*i,-196),(-123+27*i,-168),(-136+27*i,-160),(-150+27*i,-168)],('e7598b','fffdf6')[i%2],4)
        poly(c,[(72,-206),(90,-206),(134,-140),(72,-140)],'bfe9ec',5);box(c,-174,-52,352,16,'5a4a50',6,4)
        c.save();c.translate(-55,-226);icecream(c,0,-20,1.5,2);c.restore()
        for wx in(-108,108):wheel(c,wx,-34,34)
def umbrella(c,x,y,h,col):
    line(c,[(x,y),(x,y-.42*h)],'5a4a44',.018*h);c.save();c.new_path();c.arc(x,y-.40*h,.30*h,pi,2*pi);c.close_path();r_,g_,b_=[int(col[i:i+2],16)/255 for i in(0,2,4)];c.set_source_rgb(r_,g_,b_);c.fill_preserve();c.set_source_rgb(.2,.16,.24);c.set_line_width(max(3,.007*h));c.stroke();c.restore()
    for i in range(3):oval(c,x-.20*h+.20*h*i,y-.40*h,.10*h,.035*h,col,0)
def crater(c,x,y,m,n=8):
    for i in range(n):a=pi*i/(n-1);poly(c,[(x+1.0*m*cos(a)-.12*m,y),(x+1.25*m*cos(a),y-.25*m*sin(a)-.10*m),(x+1.0*m*cos(a)+.12*m,y)],'d9a870',4)
def rays(c,x,y,r0,r1,n=14,t=0,col='fff0b0',a=.6):
    for i in range(n):
        q=2*pi*i/n+.12*t;poly(c,[(x+r0*cos(q-.05),y+r0*sin(q-.05)),(x+r1*cos(q),y+r1*sin(q)),(x+r0*cos(q+.05),y+r0*sin(q+.05))],col,0,a,False)
