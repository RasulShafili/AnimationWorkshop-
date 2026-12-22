"""Rank Zero. Cairo world px, local seconds t, s=px/metre. See out/fx/FX_REPORT.md."""
from contextlib import contextmanager
from dataclasses import dataclass
from math import sin, cos, pi, tau, hypot, sqrt
from pathlib import Path
import sys
import cairo

_island = str(Path(__file__).resolve().parents[1]/'island')
if _island not in sys.path:
    sys.path.append(_island)
from is_sets import box, oval, line, poly, halo, label as _label, hexmix, INK
from is_cast import speed_lines

W='fffbea'
G='ffcb45'
R='ed4143'
P='ff609d'
A='80faff'

def label(c,text,x,y,size,col=INK):
    _label(c,text,x,y+.35*size,size,col)

def unit(v):
    return max(0,min(1,v))

@contextmanager
def at(c,x=0,y=0,s=100,a=0):
    c.save()
    try:
        c.translate(x,y)
        c.rotate(a)
        c.scale(s/100,s/100)
        yield
    finally:
        c.restore()

def dot(c,x,y,r,col=W,alpha=1,h=1):
    oval(c,x,y,r,r*h,col,0,alpha,False)

def star(c,x,y,r,col=W):
    poly(c,[(x+sin(i*pi/4)*r*(.23 if i%2 else .72),
             y+cos(i*pi/4)*r*(.23 if i%2 else 1)) for i in range(8)],col,0,1,False)

@dataclass(frozen=True)
class Field:
    x: float
    y: float
    px_per_m: float
    pitch: float=.24
    horizon: float=None
    vx: float=None

    @classmethod
    def camera(cls,x,y,cam):
        return cls(x,y,(y-cam.yv)/cam.eye,(y-cam.yv)/cam.foc,cam.yv,cam.vx)

    def centre(self,z):
        if self.vx is None or self.horizon is None:return self.x
        return self.x+(self.x-self.vx)*(z-self.y)/(self.y-self.horizon)

    def ground(self,z):
        """Horizontal limits at floor scanline z; perspective scale follows set horizon."""
        k=1 if self.horizon is None else (z-self.horizon)/(self.y-self.horizon)
        q=(3*self.px_per_m*k)**2-((z-self.y)/self.pitch)**2
        return sqrt(q) if q>0 and k>0 else 0

    def entry(self,start,end):
        """First fraction on the segment in the vertical 3 m disc, or None."""
        x,y=start[0]-self.x,start[1]-self.y
        dx,dy=end[0]-start[0],end[1]-start[1]
        a=dx*dx+dy*dy
        b=x*dx+y*dy
        q=x*x+y*y-(3*self.px_per_m)**2
        if q<=0:return 0.
        if not a or b>=0 or b*b<a*q:return None
        p=(-b-sqrt(b*b-a*q))/a
        return p if p<=1 else None

    def ring(self,c,t,bite=0):
        r=3*self.px_per_m
        f=0 if self.horizon is None else r*self.pitch/(self.y-self.horizon)
        if abs(f)>=1:
            raise ValueError('field reaches camera; reduce pitch')
        def pt(a):
            k=r/(1-f*sin(a))
            z=self.y+k*self.pitch*sin(a)
            return self.centre(z)+k*cos(a),z
        with at(c):
            for w,col,alpha in [( .045,A,.065),(.014,G,.16),(.005,W,.32)]:
                line(c,[pt(i*tau/180) for i in range(181)],col,max(.7,w*r),alpha*(1+2*bite))
            for i in range(18):
                a=i*tau/18+t*.41
                star(c,*pt(a),r*(.003+.018*bite)*(.7+.3*sin(9*t+i)))
                line(c,[pt(a+j*.01) for j in range(9)],A,.006*r,.35+.6*bite)

@contextmanager
def outside(c,field=None,ground_y=None):
    """Exclude 3 m in vertical action plane, or extrude a floor scanline for wall/ground."""
    with at(c):
        if field:
            x,y=field.x,field.y
            if ground_y is not None:x=field.centre(ground_y)
            r=3*field.px_per_m if ground_y is None else field.ground(ground_y)
            if r:
                l,b,h,d=c.clip_extents()
                c.rectangle(l,b,h-l,d-b)
                c.new_sub_path()
                if ground_y is None:
                    c.arc(x,y,r,0,tau)
                else:
                    c.rectangle(x-r,b,2*r,d-b)
                c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
                c.clip()
                c.set_fill_rule(cairo.FILL_RULE_WINDING)
        yield

def smoke(c,x,y,t,s=100,u=None,steam=False):
    with at(c,x,y,s):
        for i in range(18):
            p=(i/18+t*.71)%1 if u is None else unit(u)*(.65+.35*sin(i*7)**2)
            r=(2+7*p)*(1 if u is None else sin(pi*u)**.5)
            dx=9*p*p+sin(i*4+4*p)*r
            dy=-48*p+cos(i*7)*r
            dot(c,dx,dy,r,'e6f8ff' if steam else '8d8090',.46*(1-p))
            dot(c,dx-r*.22,dy-r*.4,r*.68,W,.25*(1-p))

def flame(c,x,y,t,s=100,heat=0,lean=0):
    """One metre tongue. Scale s to desired height."""
    with at(c,x,y,s):
        halo(c,0,-34,68,88,'ff6016',.62)
        for k,col in [(1,hexmix('ff621b','d91536',heat)),(.72,hexmix('ffbd28','ff5722',heat)),(.41,'fff6a1')]:
            pts=[]
            for side in (-1,1):
                for j in (range(31) if side<0 else range(30,-1,-1)):
                    p=j/30
                    dx=lean*p*p+12*p*sin(8*p-9*t)+5*sin(16*p-12*t)*p
                    w=31*sqrt(p)*(1-p)**1.4*(1+.22*sin(17*p-10*t+side))
                    pts.append((k*(dx+side*w),-k*p*(93+7*sin(11*t))))
            poly(c,pts,col,0,1,False)
        for i in range(6):
            p=(t*.87+i/6)%1
            star(c,16*sin(i*5+p*4)+lean*p,-20-93*p,3*(1-p),G)

def ground_fire(c,x,y,width,t,s,field=None):
    with outside(c,field,y):
        r=field.ground(y) if field else 0
        n=max(1,int(width/(.155*s)))
        for i in range(n+1):
            X=x+width*i/n
            d=X-field.centre(y) if field else 0
            k=unit((abs(d)-r)/(.29*s)) if r else 1
            if k:
                flame(c,X,y,t+i*.71,s*k*(.54+.39*sin(i*13)**2),lean=(1-k)*(-75 if d>0 else 75))
        if r:
            for X in (field.centre(y)-r,field.centre(y)+r):
                if x<=X<=x+width:
                    smoke(c,X,y,t,s*.57)
                    star(c,X,y-2,s*.04,G)

def fireball(c,start,end,t,s,u,heat=0,result='throw',field=None):
    """First 35% charge at hand. Failed attempts use u as puff/spark age."""
    x,y=start
    if result=='puff':
        smoke(c,x,y,t,s,u)
        return
    if result=='spark':
        star(c,x+s*.12*u,y+s*(.3*u*u-.26*u),s*.049*sin(pi*u),G)
        return
    p=unit((u-.35)/.65)
    X,Y=x+(end[0]-x)*p,y+(end[1]-y)*p
    contact=field.entry(start,end) if field else None
    if contact is not None and p>=contact:return
    k=unit(u/.35)*s*(.14+.24*heat)
    if not k:return
    with outside(c,field):
        if p:
            from math import atan2
            with at(c,X,Y,k,atan2(end[1]-y,end[0]-x)-pi/2):
                for j in range(5):
                    flame(c,(j-2)*31,30,t+j,122+176*unit(p*6)*sin(j+2)**2,heat)
        for j in range(12,0,-1):
            q=min(p,j*.012)
            dot(c,X-(end[0]-x)*q,Y-(end[1]-y)*q,k*(1-j/13),'ff4c18',.61)
        flame(c,X,Y+k*.6,t,k*2.25,heat)
        halo(c,X,Y,k*3,k*3,'ff7332',.6)
        for f,col in [(1,hexmix('ff9617','ed1933',heat)),(.74,G),(.52,W)]:
            dot(c,X,Y,k*f,col)
        star(c,X-k*.36,Y-k*.41,k*.4)

def lit(c,draw,strength=.45):
    """Draw callback taking c, tint only its alpha."""
    with at(c):
        c.push_group()
        draw(c)
        c.set_operator(cairo.OPERATOR_ATOP)
        c.set_source_rgba(1,.39,.04,strength)
        c.paint()
        c.pop_group_to_source()
        c.set_operator(cairo.OPERATOR_OVER)
        c.paint()

def tornado(c,x,y,t,s,layer='back',growth=1,wind=0,collapse=0,rewind=0,field=None,embers=1.):  # embers = size of the flying drops (rzC1)
    front=layer=='front'
    k=growth*(1+wind)
    if not k:return
    with outside(c,field),at(c,x,y,s*k):
        if collapse:
            for j in range(7):
                for i in range(52):
                    a=tau*i/52+t*2
                    if (sin(a)>0)!=front:continue
                    r=430+42*j+collapse*620
                    dot(c,r*cos(a),-240-j*490-670*collapse+sin(a)*r*.19+38*sin(9*a),
                        61+110*collapse,'bdabba',.48*(1-collapse))
        if max(collapse,rewind)>=1:return
        c.translate(0,-4000*rewind**2)
        c.scale((1-collapse)**.8,1-rewind)
        def radius(p):return 385+615*p**3+65*cos(8*p-3*t)
        c.rectangle(-2800,-4800,5600,4800)
        c.clip()
        # A luminous core behind the actors, with irregular, tapering sheets on the rim.
        alpha=1-collapse
        if not front:
            for i in range(17):
                p=i/16
                halo(c,0,-4000*p,radius(p)*1.94,607,'ff510a',.44*alpha)
            for side in [-1,1]:
                for j in range(10):
                    p=.88+.008*j
                    flame(c,side*radius(p)*(.45+.063*j),-3340,t+j*.47,(630+185*sin(j))*alpha,.76,side*25)
        for j in range(7):
            phase=t*3.8+j*tau/7
            for w,col,op in [(227,'dc2522',.85),(156,'ff6710',.94),(85,'ffb414',1),(28,'fff690',.96)]:
                left,right=[],[]
                def paint():
                    if len(left)>1:
                        poly(c,left+right[::-1],col,0,op*alpha,False)
                    left.clear()
                    right.clear()
                for i in range(241):
                    p=i/240
                    a=phase-p*11
                    sn=sin(a)
                    r=radius(p)
                    edge=abs(cos(a))-.46-.08*sin(p*21+t)
                    if (sn>0)!=front or (front and edge<0):
                        paint()
                        continue
                    f=p*57-t*10+j
                    X=r*cos(a)+33*sin(p*17-t*4)+16*sin(f)
                    Y=-4000*p+sn*r*.13+32*cos(f*.7)
                    taper=unit(edge*5) if front else 1
                    width=w*taper*(.88+.19*sin(f*2)+.12*sin(f*4.3))
                    left.append((X-width*.58,Y+width))
                    right.append((X+width*.57,Y-width*(1+.9*max(0,cos(f*3))**5)))
                paint()
        if not front:
            for i in range(12):
                halo(c,0,-175-i*330,340+210*(i/12)**3,561,"6b142c",.46*alpha)
        for i in range(310):
            p=(i*.618+t*.29)%1
            a=i*8+t*4
            if (sin(a)>0)!=front:continue
            X=radius(p)*(1.12+.45*sin(i)**2)*cos(a)
            if front and abs(X)<240:continue
            dot(c,X,-4000*p,embers*(10+13*sin(i)**2)*(1-p**5),G,1-collapse,2.6)

def water(c,start,end,t,s):
    x,y=start
    X,Y=end
    for j in range(5):
        pts=[]
        for i in range(51):
            p=i/50
            pts.append((x+(X-x)*p,y+(Y-y)*p+s*p*(-6*(1-p)+.077*sin(18*p-8*t+j))))
        line(c,pts,'52cfff' if j<4 else W,s*(.06 if j<4 else .019),.85)
    for j in range(23):
        p=(j*.61+t*1.4)%1
        dot(c,X+s*p*cos(j)*.69,Y+s*(1.54*p*p-.42*p),s*.035,A,1-p,1.8)
    smoke(c,X,Y,t,s*4,steam=True)

def gust(c,x,y,t,s,u=1,field=None):
    with outside(c,field),at(c,x,y,s):
        for j in range(6):
            pts=[]
            for i in range(61):
                p=i/60
                a=unit((p-.73)/.27)*tau
                r=17*(1-a/8)
                pts.append((u*((195+35*sin(j*8))*min(p,.73)+r*sin(a)),
                            (j-2.5)*19*p+5*sin(10*p-7*t+j)*p+r*(cos(a)-1)))
            line(c,pts,W,2.4,.79)

def window(c,x,y,s,u):
    with at(c,x,y,s):
        box(c,-70,-90,140,180,'b07960',4)
        for j in range(2):
            def edge(i,p):return -64+i*64+u*(19+i*6)*sin(pi*p),-84+p*168
            poly(c,[edge(j,i/40) for i in range(41)]+[edge(j+1,i/40) for i in range(40,-1,-1)],'99dffa',3)
            for k in [0,12]:
                line(c,[(x+14+k,y) for x,y in [edge(j,i/40) for i in range(5,16)]],W,5,.7)

def sneeze(c,x,y,t,s,u,tiny=False,field=None):
    if tiny:
        with at(c,x,y,s):
            for i in range(5):
                dot(c,17*u,7*u*(i-2)/2+6*u*u,.85,A,1-u)
    elif u:gust(c,x,y,t,s*1.45,u,field)

def ice(c,x,floor,t,s,u,field=None):
    if not u:return
    with outside(c,field,floor),at(c,x,floor,s*u):
        for d in [-1,1]:
            for i in range(34):
                X=d*i*14
                h=(228+63*sin(i*13)**2)*(1-i/35)**.6
                poly(c,[(X,0),(X-19,-h*.59),(X+16,-h),(X+25,-h*.57),(X+19,0)],'62cadd',1,.9)
                poly(c,[(X,-1),(X+16,-h),(X+24,-h*.57)],'b5f5ff',0,.95,False)
                line(c,[(X-18,-h*.59),(X+16,-h)],W,3)
                if i%4==0:star(c,X+15,-h*.81,6+3*sin(5*t+i))

def berries(c,x,y,t,s,field=None):
    with outside(c,field),at(c,x,y,s):
        for i in range(22):
            p=(i*.618+t*.81)%1
            X,Y=49*p*cos(i*9),-p*(49+26*sin(i))
            halo(c,X,Y,14,14,P,.5*(1-p))
            star(c,X,Y,7*sin(pi*p),P if i%3 else W)

def trail(c,points,t,s,field=None):
    with outside(c,field):
        for i,(a,b) in enumerate(zip(points,points[1:])):
            hit=field.entry(a,b) if field else None
            if hit==0:break
            if hit is not None:
                b=tuple(v+hit*(z-v) for v,z in zip(a,b))
            k=(i+1)/len(points)
            for w,col in [(.31,P),(.14,'ffafd0'),(.043,W)]:
                line(c,[a,b],col,s*w*k,k*.8)
            if i%3==0:star(c,a[0],a[1]+s*.16*sin(i+t*6),s*.044*k)

            if hit is not None:break

def ear(c,x,y,t,s,field=None):
    with outside(c,field):
        halo(c,x,y,.16*s,.16*s,G,.91)
        dot(c,x,y,.039*s,G)
        star(c,x,y,s*(.04+.02*sin(7*t)))

def wheels(c,w,travel):
    for x in [-w,w]:
        with at(c,x,-5,100,travel/5):
            dot(c,0,0,5,INK)
            dot(c,0,0,3,'a3acbf')
            line(c,[(-2,0),(2,0)],W,1)

def kit(c,x,y,s,stage=0,travel=0,opened=False):
    with at(c,x,y,s):
        if stage>=2:
            wheels(c,28 if stage==3 else 14,travel)
            box(c,-34 if stage==3 else -21,-12,68 if stage==3 else 42,4,'86889b',1,1)
            c.translate(0,-10)
        if stage==3:c.scale(1.72,2.88)
        box(c,-8,-55,16,9,INK,4,1)
        box(c,-17,-50,34,50,'9e2342',9,1.7)
        box(c,-17,-49,32,45,'ec4646',8,1)
        line(c,[(-13,-33),(-13,-41),(-9,-45),(8,-45)],'ff9571',1.6)
        if opened:
            oval(c,-1,-39,14,8,INK,1)
            contents(c,x=0,y=-36,s=62)
        else:
            box(c,-4,-43,8,17,W,1,0)
            box(c,-9,-38,18,7,W,1,0)
        box(c,-16,-23,31,21,'bc2434',5,1)
        line(c,[(-13,-19),(12,-19)],G,1.4)
        with at(c,0,-11):
            if stage==3:c.scale(1,.69)
            label(c,'EMERGENCY',-.5,-2,3.5,W)
            label(c,'KIT',0,4,6,W)
        if stage:
            for j in range(8):
                line(c,[(16,-j*7-4),(26,-j*7-4)],'bacadb',2.2)
            for X in [16,26]:
                box(c,X-1.5,-57,3,56,'e8e5d2',1,.9)
            for Y in [-36,-14]:box(c,13,Y,16,4,'563751',1,.7)

def contents(c,x,y,s):
    with at(c,x,y,s):
        box(c,-6,-23,12,23,R,4,1)
        box(c,-3,-26,6,4,INK,1,.7)
        line(c,[(-5,-26),(6,-29)],INK,1.6)
        line(c,[(-1,-25),(-8,-23),(-10,-15)],INK,1.8)
        box(c,-5,-15,10,8,W,1,.5)
        label(c,'FIRE',0,-11,3)
        oval(c,14,-4,7,4,G,.8)
        oval(c,11,-9,4,4,G,.8)
        dot(c,10,-10,.8,INK)
        oval(c,7,-8,2.3,1,'ff7a29',.5)
        oval(c,16,-4,3.6,2,'ffad24',.4)
        for j in [-1,1]:
            with at(c,-18,-6,100,j*.66):
                box(c,-2,-7,4,14,'f7be91',2,.6)
                box(c,-1.6,-2,3.2,4,W,.4,.3)
                for Y in [-4,4]:dot(c,0,Y,.45,INK)

def castle(c,x,y,s,u,squash=0,layer='all'):
    if not u:return
    with at(c,x,y,s):
        c.scale(.09+.91*unit(2*u),.04+.96*unit((u-.31)/.69))
        cols=[R,'ff912c',G,'68d37e','4bcde4','ac75da']
        if layer!='front':
            for i,col in enumerate(cols):
                box(c,-348+116*i,-225,118,193,col,28,4)
                line(c,[(-327+116*i,-178),(-327+116*i,-102)],W,8,.35)
            for X in [-345,345]:
                box(c,X-55,-304,110,273,'ff5678',34,5)
                for j in range(3):box(c,X-55+39*j,-340,34,67,G,15,4)
                box(c,X-63,-290,126,39,'9759cb',17,4)
                line(c,[(X-33,-232),(X-33,-102)],W,11,.46)
            box(c,-323,-140,646,122,'624096',42,4)
        if layer!='back':
            for i in range(15):
                X=(i-7)*52
                h=97-51*squash*(1-(X/390)**2)**3
                box(c,X-28,-h,56,h,cols[i%6],22,3)
                line(c,[(X-11,-h+13),(X+6,-h+13)],W,6,.62)

def tape(c,x,y,s,length=3):
    with at(c,x,y,s):
        w=100*length
        box(c,0,-3,w,3,G,.3,.45)
        for i in range(0,int(w)+1,2):
            line(c,[(i,-3),(i,-1 if i%10==0 else -2)],INK,.38)
        box(c,-10,-10,11,10,'ff8025',3,1)
        dot(c,-5,-5,3,INK)
        box(c,w-1,-5,1,5,'bebec6',0,.4)

def vending(c,x,y,s,u=0):
    with at(c,x,y,s):
        box(c,-47,-187,94,187,'932842',6,3)
        box(c,-46,-186,89,181,'dd4344',6,1)
        label(c,'COCOA',-2,-169,14,W)
        box(c,-39,-154,62,99,'392a40',3,2)
        for j in range(4):
            for i in range(4):
                X,Y=-36+i*14,-149+j*23
                box(c,X,Y,11,17,[P,G,'62cfbe'][i%3],1,1)
                box(c,X,Y+3,11,9,'814238',1,.5)
                star(c,X+5,Y+7,4)
            line(c,[(-37,Y+19),(21,Y+19)],W,1)
        box(c,26,-129,14,39,INK,2,1)
        for i in range(9):dot(c,29+4*(i%3),-109+5*(i//3),1,W)
        box(c,28,-124,10,6,A,1,0)
        box(c,-33,-43,58,27,INK,4,1)
        if u:
            for j in range(6):
                X=-25+j*8
                p=unit(u*3-.14*j)
                line(c,[(X,-27),(X+sin(j)*4,-27+27*p)],'713623',7)
                line(c,[(X-2,-27),(X-2+sin(j)*4,-27+26*p)],'c47942',1)
            if u>1/3:
                for j in range(6):
                    dot(c,-20+j*9,3*sin(j*5),(.5+u)*(u-1/3)*(34+j*4),'713623',1,.18)
                line(c,[(-14,-2),(4,1),(29,0)],'db8953',1.6)

def capes(c,x,y,s,n=5):
    with at(c,x,y,s):
        for i in range(n):
            X=3*sin(7*i)
            box(c,X-24,-6*i-7,48,7,[R,'884496',G,'48bca8'][i%4],3,1)
            line(c,[(X-17,-6*i-4),(X+19,-6*i-4)],INK,.8,.55)

def cart(c,x,y,s,travel=0):
    with at(c,x,y,s):
        wheels(c,39,travel)
        capes(c,0,-66,136)
        poly(c,[(-51,-73),(51,-73),(44,-9),(-44,-9)],'95c8cb',2)
        for i in range(8):
            box(c,-39+i*10,-59,5,37,'527281',2,1)
        line(c,[(-64,-81),(-52,-81),(-48,-71),(52,-71)],INK,7)
        line(c,[(-64,-81),(-52,-81),(-48,-71),(52,-71)],W,3)

def cape(c,start,end,t,s,u):
    x,y=start
    with at(c,x+(end[0]-x)*u,y+(end[1]-y)*u-2*s*u*(1-u),s,.4*sin(u*tau)):
        def edge(i,d):
            p=i/40
            return -96*p,9*p*sin(10*p-13*t)+d*(8+24*p)
        poly(c,[edge(i,-1) for i in range(41)]+[edge(i,1) for i in range(40,-1,-1)],R,2)
        for d in [-.7,.3]:line(c,[edge(i,d) for i in range(41)],'ab2841',3)
        oval(c,0,0,6,7,G,1)

def scanner(c,x,y,t,s,u,beep=0,d=1):
    with at(c,x,y,s):
        oval(c,0,0,10,10,W,1)
        for i in range(9):
            a=(i-4)*.31
            line(c,[(7*sin(a),3-7*cos(a)),(9*sin(a),3-9*cos(a))],R if i>=7 else INK,.7)
        a=(u-.5)*2.48
        line(c,[(0,3),(8*sin(a),3-8*cos(a))],R,1)
        dot(c,0,3,1,INK)
        label(c,'NULL',0,6,2.8,R if u>.94 else INK)
        if beep:
            for j in range(3):
                p=(t*3+j/3)%1
                line(c,[(d*(12+15*p)*cos(i*.06),(12+15*p)*sin(i*.06)) for i in range(-10,11)],G,1,beep*(1-p))

def pin(c,x,y,s):
    with at(c,x,y,s):
        oval(c,0,0,1.45,1.45,R,.25)
        dot(c,-.45,-.56,.39,W)

def screen(c,x,y,w,h,draw):
    with at(c):
        c.rectangle(x,y,w,h)
        c.clip()
        draw(c,x,y,w,h)

def photo(c,x,y,s,draw,a=0):
    with at(c,x,y,s,a):
        box(c,-11,0,22,19,W,.1,.34)
        screen(c,-10,1,20,15,draw)
        pin(c,0,1,83)

def phone(c,x,y,s,draw=None,a=0):
    with at(c,x,y,s,a):
        box(c,-4,-8,8,16,'38314b',1,.5)
        if draw:
            screen(c,-3.5,-7,7,14,draw)
        else:
            for Y in [-6,-4]:
                oval(c,-2.3,Y,.84,.84,'181a29',.25)
                dot(c,-2.5,Y-.2,.26,A)
            dot(c,-.52,-5,.48,W)

def band(c,x,y,t,s,cut=False):
    with at(c,x,y,s):
        box(c,-8,-3,16,6,'af2037',1,.55)
        if cut:
            poly(c,[(7,-3),(13,-5),(14,0),(8,3)],R,.5)
            for X in [9,11,13]:dot(c,X,-1,.5,INK)
        box(c,-4,-4,8,8,R,1,.5)
        dot(c,0,0,2,INK)
        if not cut:
            k=.5+.5*cos(12*t)
            halo(c,0,0,11,11,R,k)
            dot(c,0,0,1.7,'ff9079',k)

def arm_cast(c,x,y,s):
    with at(c,x,y,s):
        poly(c,[(-13,0),(-14,-10),(-10,-13),(-5,-12),(9,-12),(13,-9),(12,-1),(8,0)],'ffefd8',.65)
        for i in range(-10,10,4):
            line(c,[(i,-11),(i+2,-1)],'dacabb',.43)
        oval(c,11,-6,2.6,5.4,W,.5)
        oval(c,11.5,-6,1.46,3.53,'b69482',.3)
        glyphs=[[(3,0),(0,0),(0,2),(3,2),(3,4),(0,4)],
                [(0,0),(3,0),(3,4),(0,4),(0,0)],
                [(0,4),(0,0),(3,0),(3,2),(0,2),(3,4)],
                [(0,0),(1.5,2),(3,0),(1.5,2),(1.5,4)]]
        for j,i in enumerate([0,1,2,2,3]):
            for n in range(4):
                line(c,[(-11+j*4+X+.13*sin(n*8+m),-8+Y+.16*cos(j+n+m)) for m,(X,Y) in enumerate(glyphs[i])],'17853e',.53,.78)

def shoebox(c,x,y,s,opened=True,kept=False):
    with at(c,x,y,s):
        box(c,-19,-19,38,19,'c9784d',1,.6)
        if opened:
            box(c,-19,-36,38,18,'efbe84',1,.6)
            box(c,-17,-34,34,14,'f8dba9',1,.4)
            box(c,-18,-18,36,13,'945340',.5,.4)
            arm_cast(c,-5,-6,86)
            if kept:
                with at(c,12,-12,55,-1.42):band(c,0,0,0,100,True)
        else:box(c,-20,-20,40,16,'f6b370',1,.7)
        box(c,-19,-6,38,6,'c87e54',.4,.42)

def note(c,x,y,s,u):
    with at(c,x,y+12*(1-u)*-s/100,s):
        c.rectangle(-12,12*(1-u),24,12*u)
        c.clip()
        box(c,-11,0,22,12,'ffafcd',.4,.3)
        label(c,"I'M NOT SCARED.",0,4.8,1.85)
        label(c,'- J',6,9,2.5)

def tv(c,x,y,s,draw):
    with at(c,x,y,s):
        box(c,-84,-48,168,96,INK,3,1)
        screen(c,-80,-45,160,90,draw)
        box(c,-78,-42,61,10,R,1,0)
        label(c,'HERO DAY LIVE',-47,-37,6.5,W)

def row(c,x,y,s,name,old,new,u):
    with at(c,x,y,s):
        box(c,-84,-12,168,24,'25243a',2,1)
        label(c,name,-42,0,11,W)
        if u!=.5:
            with at(c,40,0):
                c.scale(1,abs(1-2*u))
                value=str(old if u<.5 else new)
                box(c,-40,-10,80,20,'a8203e' if value=='HAZARD' else '444662',1,.5)
                label(c,value,0,0,11,G if value!='HAZARD' else W)
                line(c,[(-39,0),(39,0)],INK,.4,.55)

def sign(c,x,y,s,locker=False):
    with at(c,x,y,s):
        w=12 if locker else 46
        box(c,-w,-9,w*2,18,G,2,1)
        for X in (-w+2,w-2):dot(c,X,0,.7,INK)
        if locker:label(c,'KIT',0,0,7)
        else:
            oval(c,-33,0,7,7,R,1)
            dot(c,-35,-2,1.7,W)
            label(c,'SAFETY SWITCH',8,0,6.5)
