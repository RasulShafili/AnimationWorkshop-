"""Healer objects. All anchors in plate pixels. s=1 for the shared 252px/m world."""
from math import pi,sin,cos,hypot,atan2
from contextlib import contextmanager
from filmkit.lib import K,M,A,SL,FX,OB,X
from la_core import line,box,poly,oval,rect,label,halo,shadow,grad,dk
from he_people import plaster,light,draw,sheet
ink='392c37'
blue='2879dc'
white='fffdf2'
@contextmanager
def at(c,x,y,s=1,d=1,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(d*s,s)
    try: yield
    finally:c.restore()
def tube(c,pts,col,w,l=2):
    line(c,pts,ink,w+2*l);line(c,pts,col,w)
def glove(c,x,y,s=1,d=1,six=True,a=0):
    """Wrist anchor. Points up. Thumb on left at d=1."""
    with at(c,x,y,s,d,a):
        col='e9a42c'
        tips=[(-17,-42),(-8,-47),(1,-51),(10,-46),(19,-38)] if six else [(-14,-42),(-5,-49),(5,-51),(14,-42)]
        fingers=[((-10,-12),(-24,-26))]+[((u*.76,-19),(u,v)) for u,v in tips]
        for w,cc in [(9,ink),(6.8,col)]:
            for pts in fingers:line(c,pts,cc,w)
        box(c,-16,-28,32,31,col,9,1.3)
        for u,v in tips:line(c,[(u,v),(u*.76,-22)],col,6.5)
        for i in range(-10,12,5):
            for j in (-21,-15,-9):line(c,[(i-2,j),(i,j+2),(i+2,j)],'ffcf61',1.3)
        box(c,-17,-6,34,13,'c57a22',3,1.4)
        for i in range(-14,16,4):line(c,[(i,-4),(i,5)],'f1b440',2)
        line(c,[(-15,2),(15,2)],'ffe9b1',1.6)
def worn(c,r,which='lr',new=False):
    for lab in which:
        _,(ex,ey),(x,y),_=r['arms']['lr'.index(lab)]
        a=atan2(y-ey,x-ex)+pi/2;s=r['h']/550
        glove(c,x-12*s*sin(a),y+12*s*cos(a),s,1 if lab=='l' else -1,new or lab=='l',a)
def held(c,r,lab='r',six=True):
    x,y=r['hands'][lab];s=r['h']/480
    glove(c,x,y,s,1,six,pi-.22)
    oval(c,x,y,12*s,8*s,K.CAST[r['who']]['skin'],1)
def teeth(c,r,u):
    """Longest knitted finger pinched by the teeth. Hand withdraws with pose pull."""
    x,y,R=r['head'];h=r['h'];d=1 if r['yaw']>0 else -1
    x+=R*.85*sin(r['yaw']*1.11/.93);y+=.47*R
    wx,wy=r['hands']['l']
    a=atan2(wy-y,wx-x)-pi/2
    s=min(h/405,hypot(wy-y,wx-x)/40)
    glove(c,x-51*s*sin(a),y+51*s*cos(a),s,1,True,a)
    box(c,x-6*s,y-3*s,12*s,5*s,white,2*s,1)

def pulse(t):
    return max(0,min(1,t*4,(3-t)*2))*(.88+.12*sin(4*t-.8))

def reflected(c,t,*rigs):
    """Warm bounce for the people on either side of the touch."""
    if not 0<t<3:return
    for r in rigs:
        x,y=r['collar']
        h=r['h']
        halo(c,x,y-.065*h,.31*h,.27*h,'ffbf51',pulse(t)*.54)

def heal(c,t,x=0,y=0,s=1,a=0):
    """Seconds since contact. Child branches start as the parent reaches them."""
    k=pulse(t)
    if not k:return
    with at(c,x,y,s,1,a):
        reach=min(1,t/1.94)
        halo(c,0,15,36+reach*352,112,'ff8421',k*.88)
        halo(c,0,9,19+reach*234,77,'ffd754',k)
        def grow(curve,start,duration,width):
            u=min(1,(t-start)/duration)
            if u<=0:return
            pts=[curve(u*j/40) for j in range(41)]
            for size,col,strength in [(15,'ff991d',.12),(7,'ffce42',.35),(2.7,'ffe67d',.76),(1,'fffbd1',.97)]:
                line(c,pts,col,width*size,k*strength)
            X,Y=pts[-1]
            halo(c,X,Y,22,17,'fff68b',k*(1-u*.72))
        for side in (-1,1):
            def trunk(z):
                return side*312*z,48*(1-(1-z)**4)+14*sin(z*5.5)*side+6*sin(z*10)
            duration=1.85+side*.18
            grow(trunk,0,duration,1.65)
            for i,z in enumerate((.08,.21,.34,.49,.64,.76)):
                direction=(-1)**i
                X,Y=trunk(z)
                dy=(direction*(42+10*sin(i*7+side))+51-Y)*.83
                def branch(u):
                    return X+side*(78+19*sin(i))*u,Y+dy*u*u*(2-u)+8*sin(u*pi)*direction
                start=z*duration
                grow(branch,start,.72,1.02)
                for j in (0,1):
                    f=.37+.28*j
                    U,V=branch(f)
                    grow(lambda u:(U+side*(38*u+8*u*u),V+direction*(15*u-32*u*u)+j*10*u),start+.72*f,.42,.65)
        halo(c,0,4,71,55,'fff9bc',k)
        for i in range(37):
            X=sin(76*i)*270
            age=t-abs(X)/170
            if age<0:continue
            Y=39+sin(i*23)*45-age*13
            X+=5*sin(age*1.7+i)
            alpha=k*(.52+.46*sin(i+3*t))*min(1,age*3)
            halo(c,X,Y,8,8,'fff195',alpha)
            oval(c,X,Y,1.25,1.25,white,0,alpha)

def finger(c,x,y,s=1,d=1,skin=light,sleeve=blue,band=True):
    with at(c,x,y,s,d):
        tube(c,[(-425,-283),(-198,-147)],sleeve,115,4)
        tube(c,[(-175,-132),(-136,-106),(-92,-90)],skin,94,4)
        for i in range(3):
            tube(c,[(-156+29*i,-94),(-145+29*i,-47),(-132+29*i,-42)],skin,28,3)
        tube(c,[(-106,-106),(-53,-69),(-11,-11)],skin,35,3)
        line(c,[(-152,-108),(-105,-100)],skin,52)
        tube(c,[(-167,-101),(-123,-66),(-90,-70)],skin,31,3)
        line(c,[(-163,-118),(-157,-95)],skin,37)
        with at(c,-20,-22,1,1,.95):box(c,-9,-12,22,13,'ffe2c8',6,1)
        if band:plaster(c,-61,-75,44,-.79)
        with at(c,-213,-154,1,1,.54):box(c,-20,-65,40,130,sleeve,10,4)
def touch(c,t,who='TEO',x=1200,y=675,s=3,d=1,lift=0):
    with at(c,x,y,s,d):
        if who=="PIKE":
            old="edbd9b"                                      # Pike grips from above; Ben's glove points left, a strip of wrist stays bare
            tube(c,[(461,76),(-70,76)],light,92,4)
            box(c,190,12,353,128,blue,20,4)
            box(c,160,9,56,134,blue,14,4)
            glove(c,-92,76,4.1,1,True,-pi/2)
            tube(c,[(-250,-420),(-86,-150)],"926043",150,4)
            with at(c,-86,-150,1,1,-.55):box(c,-86,-22,172,44,"7d4f36",12,4)
            tube(c,[(-70,-122),(4,-34)],old,96,4)
            tube(c,[(20,-40-lift),(78,8-lift),(84,58-lift)],old,46,4)
            tube(c,[(-50,-26-lift),(66,-26-lift)],old,74,3)
            for i in range(4):
                X=-54+i*36
                tube(c,[(X+4,-22-lift),(X,58-lift),(X+4,112-lift)],old,37,3)
                line(c,[(X-9,30-lift),(X+10,33-lift)],"c99473",2.5)
            line(c,[(-54,-22-lift),(66,-22-lift)],old,40)
            for i in range(3):line(c,[(-46+i*30,-52-lift),(-28+i*30,-40-lift)],"c99473",3)
            c.rectangle(-60,26,220,100);c.clip();heal(c,t,30,60,.5);return
        if who=="SHIN":
            tube(c,[(-490,96),(490,96)],"b67a57",218,5)
            box(c,-490,-41,251,277,"45404c",23,4)
            halo(c,31,97,137,81,"574976",.65*max(0,1-t/2))
            with at(c,0,0):
                c.rectangle(-236,-11,710,211);c.clip();heal(c,t,0,3)
            finger(c,0,-lift);halo(c,0,0,86,65,"fff2a2",pulse(t)*.77);return
        skin=K.CAST.get(who,{}).get('skin','bf8961')
        tube(c,[(-480,77),(480,77)],skin,167,5)
        with at(c,0,0):
            c.rectangle(-480,-5,960,164);c.clip()
            halo(c,20,120,170,53,'6f6782',.53*max(0,1-t/2))
            heal(c,t,0,3)
        if who=='TEO':
            K.tiny_cast(c,142,77,355,112,False)
        if who=="IVY":
            box(c,210,-27,285,205,"ffe174",22,5)
            box(c,214,-29,43,209,"f6b453",11,3)
            for X,Y in [(302,31),(364,110),(420,26),(288,142)]:oval(c,X,Y,10,10,white,0)
        finger(c,0,-lift)
        if 0<t<3:halo(c,0,0,68,45,'fff6a3',min(1,t*4,(3-t)*2)*.82)
def torn(c):
    """Dark trousers left and right of the bare knee, torn edges with loose threads. Same units as nothing()."""
    for d in (-1,1):
        edge=[(d*(168+18*(i%2)+6*(i%3)),-70+i*36) for i in range(12)]
        c.save()
        c.move_to(*edge[0])
        for q in edge[1:]:c.line_to(*q)
        c.line_to(d*700,420);c.line_to(d*700,-90);c.close_path();c.clip()
        tube(c,[(-395,259),(-29,98),(397,260)],'413e52',242,5)
        c.restore()
        for i in range(1,11,2):
            x,y=edge[i]
            if 0<y<240:line(c,[(x,y),(x-d*17,y+7)],'6b6780',4)
def nothing(c,u=0,x=1200,y=675,s=3,d=1,dino=False):
    with at(c,x,y,s,d):
        tube(c,[(-395,259),(-29,98),(397,260)],light,228,5)
        torn(c)
        for i in range(4):line(c,[(-50+i*13,78+i%2*9),(-29+i*13,55+i%2*9)],'b97863',7)
        if dino:plaster(c,-10,75,156,-.31,True)
        finger(c,-12,-27-14*sin(pi*u))
def hands(c,u=1,x=1200,y=675,s=3,d=1,who='ROSIE',t=0):
    with at(c,x,y,s,d):
        b=K.CAST[who];size=.68 if who=='ROSIE3' else .91
        for side,col,skin,k in [(-1,'8fd0c0' if who=='ROSIE3' else blue,light,1),(1,b['top'],b['skin'],size)]:
            with at(c,side*138*(1-u),0,k,-side):
                tube(c,[(-690,75),(-201,26)],col,159,5)
                tube(c,[(-151,18),(-76,0),(0,0)],skin,121,4)
                with at(c,-205,24,1,1,-.13):box(c,-23,-89,47,177,col,12,4)
                for i in range(4):
                    Y=-45+30*i
                    tube(c,[(-9,Y),(74-8*abs(1-i),Y+6)],skin,32,3)
                line(c,[(-39,0),(-8,0)],skin,114)
        for i in range(4):
            X=-37+i*29-138*(1-u)
            tube(c,[(X,52),(X+4,22+i%2*6)],light,30,3)
        with at(c,138*(1-u),0,size):tube(c,[(56,-27),(9,-55),(-41,-40)],b['skin'],39,3)
        if who not in ('ROSIE3','HUSBAND'):plaster(c,-94-138*(1-u),-13,68,.34)
        c.rectangle(-164,-52,328,101);c.clip();heal(c,t,0,0,.59)
TOUCH,NOTHING,HANDS=touch,nothing,hands

def review():
    def people(c,item,w,h):
        i,d=item
        r=draw(c,'BEN',w/2,h-25,.4,d,440/K.height('BEN'),line_id='c05_n4' if i<3 else 'c08_n7',**[{},dict(pull=0),dict(pull=.8),dict(gloves='')][i])
        if i==3:held(c,r,'r' if d>0 else 'l')
    sheet([(i,d) for i in range(4) for d in (1,-1)],'gloves',people)
    def close(c,item,w,h):
        i,d=item
        with at(c,w/2,h/2,.89,d):
            if i==0:touch(c,1.61,'TEO',0,0,1)
            if i==1:nothing(c,.4,0,0,1,dino=d<0)
            if i==2:hands(c,1,0,0,1,who='ROSIE3' if d<0 else 'ROSIE')
    sheet([(i,d) for i in range(3) for d in (1,-1)],'inserts',close,2,720,405)
if __name__=='__main__':review()

def megaphone(c,x,y,s=1,d=1):
    return OB.megaphone(c,x,y,K.M(1)*s,at='grip',d=d)
def laundry_cart(c,x,y,s=1,d=1,travel=0,full=1):
    return OB.laundry_cart(c,x,y,K.M(1)*s,d=d,roll=travel/(s*K.M(1)*.07),full=full)
def wheelchair(c,x,y,s=1,d=1,travel=0,who='PIKE',t=0):
    def layer(k):return OB.wheelchair(c,x,y,K.M(1)*s,d=d,layer=k,roll=travel/(s*K.M(.3)))
    g=layer('back')
    if who:
        p,px,py=X._in_chair(who,g,t,d,s,"shout")
        p.update(mouth=.75,motion_yaw=.69*d)
        g["rider"]=K.draw(c,who,px,py,p,t,s)
    layer('front')
    return g
def rolling_bed(c,x,y,s=1,d=1,travel=0,t=0,riders=('BEN','OMAR'),sparks=False):
    def layer(k):return OB.hospital_bed(c,x,y,K.M(1)*s,d=d,layer=k,roll=travel/(s*K.M(1)*.07))
    g=layer('back')
    if sparks:
        for q in (-1,1):
            with at(c,x+q*K.M(1)*s*.86,y,s,d):
                for j in range(13):
                    u=(t*3+j*.37)%1
                    dx=-u*(53+6*j);dy=-4*u*(1-u)*(12+3*j)
                    line(c,[(dx,dy),(dx+13,dy+5-9*u)],'ff572e',3,1-u)
                    line(c,[(dx,dy),(dx+8,dy+3-6*u)],'fff8ee',1.6,1-u)
    for i,n in enumerate(riders):
        p=M.pose('sit_cross',t,d,n)
        p.update(hospital=n=='BEN',emo='focused',no_shadow=True,_wear=dict(pants=light,shoes='96bdb0') if n=='BEN' else dict(pack='ee6927'))
        if sparks:p.update(emo="shock" if i else "scared",mouth=.72+.21*sin(t*17),face_roll=d*.08*sin(t*13+i),look=(d*.68,.24))
        g[n]=draw(c,n,x+d*K.M(.41 if i==0 else -.45)*s,g['top'][1]+.015*K.height(n,s),t,d,s,p)
    layer('front')
    return g
def foil(c,r,side=1):
    x,y=r['collar']
    with at(c,x,y,r['h']/400,side):
        poly(c,[(-66,-9),(-88,112),(-69,170),(55,159),(87,135),(66,1),(8,38)],'e56c2c',2)
        for j in range(6):
            x=-65+22*j
            poly(c,[(x,23+13*cos(j)),(x-6,153),(x+19,111),(x+13,70)],('ff9944','ffbd6e','c95428')[j%3],0)
            line(c,[(x-5,139),(x+8,94),(x+5,57)],'ffe4c5',2)
        line(c,[(-61,1),(8,44),(58,9)],'ffcc96',7)
def clipboard(c,x,y,s=1,d=1):
    with at(c,x,y,s,d,-d*.13):
        box(c,-9,-42,61,86,'855138',5,2)
        box(c,-5,-39,53,78,white,2,1)
        box(c,10,-45,23,10,'bdb8ae',3,1)
        for j in range(5):
            Y=-23+j*12
            box(c,1,Y,6,6,'ebe6db',1,1)
            line(c,[(11,Y+3),(41,Y+3)],'837674',1.7)
            if j<3:line(c,[(1,Y+2),(4,Y+6),(10,Y-2)],'35985b',2)
def kit(c,x,y,s=1,opened=True):
    with at(c,x,y,s):
        tube(c,[(-36,-129),(-28,-155),(23,-155),(33,-132)],'854330',10)
        box(c,-77,-141,154,141,'cd4b26',34,3)
        box(c,-68,-133,136,115,'663735' if opened else 'f4782c',26,2)
        if opened:
            with at(c,-16,-128,1,1,-.14):
                box(c,-60,-43,120,81,white,18,2)
                box(c,-53,-36,106,68,'eeeadd',15,1)
                for q in (-1,1):line(c,[(q*53,-26),(q*39,-15)],'cecac0',3)
            for i in range(11):
                X=-58+(i%3)*40;Y=-63-14*(i//3)
                box(c,X,Y,38,18,'ce7944',5,1)
                line(c,[(X,Y+10),(X+37,Y+10)],'80ab4e',5)
                box(c,X,Y-1,38,8,'ffdc9b',4,1)
            megaphone(c,46,-111,.88)
        box(c,-73,-55,146,55,'f97b31',16,3)
        line(c,[(-62,-41),(60,-41)],'8f422f',3)
        box(c,41,-43,8,15,'ded3c3',2,1)
        for a in (0,pi/2):
            with at(c,0,-23,1,1,a):rect(c,-14,-4,28,8,white)
def soup_prize(c,x,y,s=1,boxed=False):
    with at(c,x,y,s):
        if boxed:box(c,-64,-58,128,60,'95633d',4,2)
        for q in (-1,1):tube(c,[(26*q,-60),(44*q,-64),(44*q,-46),(27*q,-41)],'cd8359',5)
        box(c,-8,-38,16,29,'bd6b45',4,2)
        box(c,-34,-21,68,21,'763e32',4,2)
        box(c,-29,-18,58,15,'ffe5cb',2,1)
        label(c,'BEST SOUP',0,-10,9)
        box(c,-34,-69,68,41,'d88757',17,2)
        oval(c,0,-67,35,8,'ffe3c8',2)
        oval(c,0,-67,29,5,'98a64d',1)
        label(c,'1',0,-46,22,white)
        if boxed:
            box(c,-64,-34,128,45,'d7a06c',2,2)
            rect(c,-12,-33,24,43,'e7bb87')
def parrot(c,x,y,s=1,d=1,t=0,talk=0):
    with at(c,x,y,s,d):
        for q in (-1,1):
            tube(c,[(q*9,-16),(q*10,-3),(q*10+6,-3)],'db9046',4,1)
        poly(c,[(-17,-48),(-52,-3),(-26,-11),(-39,0),(-4,-19)],'227661',2)
        oval(c,0,-39,23,31,'86c746',2)
        with at(c,7,-65,1,1,.09*sin(t*6)):
            oval(c,0,0,23,22,'55b752',2)
            oval(c,7,0,13,14,'fff4c6',1)
            oval(c,9,-3,6,7,ink,0);oval(c,11,-5,2,2,white,0)
            poly(c,[(17,3),(28,5+talk*7),(19,14+talk*6)],'cf6335',1.5)
            poly(c,[(16,2),(18,-9),(31,-6),(36,1),(35,12),(28,5)],'ffae43',2)
        with at(c,-6,-43,1,1,.72):
            oval(c,0,5,14,24,'228565',2)
            for i in (-7,0,7):oval(c,i,9,4,11,'58ad68',1)
def puppet(c,x,y,s=1,d=1,kind='fish',talk=0):
    with at(c,x,y,s,d):
        col=dict(fish='ef7445',frog='8ac551',bunny='f09fbc')[kind]
        box(c,-18,-45,36,56,col,8,2)
        box(c,-21,-5,42,14,'ffe1a4',4,2)
        if kind=='fish':
            poly(c,[(-22,-44),(-53,-68),(-48,-43),(-54,-21)],col,2)
            poly(c,[(-18,-54),(-9,-77),(12,-60)],col,2)
        if kind=='bunny':
            for q in (-1,1):oval(c,q*11,-76,9,23,col,2)
        oval(c,0,-44,34,24,col,2)
        for X in ([-8,15] if kind!='fish' else [13]):
            oval(c,X,-56,10,12,white,2);oval(c,X+3,-55,4,6,ink,0)
        if kind=='fish':
            for X in (-21,-12,-3):line(c,[(X,-52),(X+4,-46),(X,-39)],'fff1bc',3)
        oval(c,24,-36,10,2+talk*6,'733240',1)
def booth(c,x,y,s=1,t=0,show=True):
    with at(c,x,y,s):
        box(c,-210,-397,420,397,'8e3948',8,4)
        grad(c,-192,-372,384,228,'49234b','a3515d')
        if show:
            for i,k in enumerate(('bunny','fish','frog')):
                puppet(c,(i-1)*102,-172+9*sin(t*6+i),1.14,1 if i<2 else -1,k,.5+.5*sin(12*t+i))
        for q in (-1,1):
            with at(c,0,0,1,q):
                poly(c,[(88,-370),(139,-272),(111,-159),(194,-151),(194,-378)],'cf3f51',3)
                line(c,[(170,-359),(150,-265),(163,-165)],'f56967',9)
                box(c,136,-282,59,16,'ffe0ae',5,2)
        box(c,-217,-176,434,24,'f7b376',5,3)
        for i in range(10):
            X=-189+42*i
            oval(c,X,-382,9,9,'fff4de',2)
            poly(c,[(X-20,-151),(X+20,-151),(X,-109)],'f89b82' if i%2 else 'feebca',2)
        label(c,"ROSIE'S SHOW",0,-62,35,'ffebc6')
def phone(c,x,y,s=1,views=None,live=True):
    with at(c,x,y,s):
        box(c,-23,-61,46,86,'392733',6,1.4)
        box(c,-20,-57,40,76,'fff9ee',4,0)
        box(c,-9,-56,18,3,ink,1,0)
        rect(c,-19,-52,38,36,'73324b')
        puppet(c,2,-20,.37)
        if live:box(c,-18,-51,15,6,'e83c55',1,0);label(c,'LIVE',-10,-48,4.6,white)
        label(c,'11' if views is None else str(views),0,-8,10 if views is None else 6)
        label(c,'FOLLOWERS' if views is None else 'VIEWS',0,1,5)
        box(c,-13,7,26,6,'ea657d',2,0)
def grip(c,r,fn,lab='r',**kw):
    x,y=r['hands'][lab];s=r['h']/K.height(r['who'])
    if fn is phone: y-=15*s
    fn(c,x,y,s,**kw)
    if fn is puppet:return
    if fn is phone:y+=15*s
    oval(c,x,y,r['h']*.025,r['h']*.019,K.CAST[r['who']]['skin'],1)
def prop_review():
    def paint(c,item,w,h):
        i,d=item
        if i==0:wheelchair(c,w/2,h-20,1,d)
        if i==1:rolling_bed(c,w/2,h-20,1,d)
        if i==2:laundry_cart(c,w/2,h-20,1.45,d)
    sheet([(i,d) for i in range(3) for d in (1,-1)],'wheels',paint,2,660,530)
    def objects(c,i,w,h):
        x=w/2;y=h-30
        [lambda:kit(c,x,y,1.77),lambda:soup_prize(c,x,y,4),lambda:parrot(c,x,y,3,1),lambda:parrot(c,x,y,3,-1,1,1),
         lambda:phone(c,x,y-112,3.7),lambda:booth(c,x,y,.84),lambda:soup_prize(c,x,y-50,3,True),lambda:megaphone(c,x-34,y-95,4)][i]()
    sheet(list(range(8)),'props',objects,4,390,398)
    def poses(c,item,w,h):
        n,d=item
        if n=="COOK":carry_prize(c,w/2,h-20,0,d,.79);return
        r=draw(c,n,w/2,h-20,.4,d,421/K.height(n),arms_front=True,reach={'l':(-.18,-.43),'r':(.18,-.43)})
        if n=="NIA":foil(c,r,d)
        else:
            f={'VOSS':clipboard,'ROSIE':phone,'IVY':puppet,'OMAR':megaphone}[n]
            grip(c,r,f,'r' if d>0 else 'l',**({} if n=='ROSIE' else dict(d=d)))
    sheet([(n,d) for n in ['VOSS','ROSIE','IVY','OMAR','NIA','COOK'] for d in (1,-1)],'grips',poses,4,390,490)


def carry_prize(c,x,floor,t=0,d=1,s=1,move='idle'):
    r=draw(c,'COOK',x,floor,t,d,s,move=move,emo='sad',arms_front=True,
           reach={'l':(-.125,-.43),'r':(.125,-.43)})
    y=sum(q[1] for q in r['hands'].values())/2
    soup_prize(c,x,y+7*s,s,True)
    for a,b in r['hands'].values():oval(c,a,b,17*s,13*s,K.CAST['COOK']['skin'],1)
    return r
if __name__=='__main__':prop_review()

def race_review():
    def racing(c,d,w,h):
        grad(c,0,0,w,h,'f1c4a2','cb8681')
        rect(c,0,341,w,h-341,'554957')
        for i in range(6):line(c,[(i*140,403),(i*140+72,403)],'ffece0',5)
        rolling_bed(c,w/2+d*33,515,1,d,156,.45,sparks=True)
    sheet([1,-1],'race',racing,2,740,555)
    sheet([(d,t) for t in (0,.3) for d in (1,-1)],'drum',lambda c,a,w,h:draw(c,'TEO',w/2-60*a[0],h-17,a[1],a[0],1.41,move='drum'),2,532,500)
if __name__=='__main__':race_review()

def variants():
    sheet([(n,d) for n in ('PIKE','IVY','SHIN') for d in (1,-1)],'touch',
          lambda c,a,w,h:touch(c,1.36,a[0],w/2,h/2,.85,a[1]),2,680,384)
if __name__=='__main__':variants()
