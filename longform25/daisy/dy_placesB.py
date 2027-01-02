"""Daisy exterior plates. All geometry in 2400 x 1350 pixels. See PLACES_B.md."""
from math import sin,cos,pi,atan2,hypot,sqrt
from random import Random
from functools import lru_cache
import cairo
from filmkit.lib import K,M,A,SL,FX,OB,Scene
from la_core import box,rect,oval,poly,line,grad,halo,label,tree_round,hedge,shadow,floor_lines,hexmix
from la_nature import asky,hibiscus

R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
sets,views,points,chairs={},{},{},{}
ink='202334'
iron='161927'
ivory='fff1ce'
gold='ffc65b'
def sat(x):return min(1,max(0,x))
def dot(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def fill(c,p,col,a=1):poly(c,p,col,0,a,False)
def local(c,x,y,k=1,angle=0):
    c.save();c.translate(x,y);c.rotate(angle);c.scale(k,k)
def bird(c,x,y,k=1,col=iron):
    from dy_things import crow
    crow(c,x,y,43*k,col)

def jib(c,x,y,xx,yy,w,col=iron):
    d=hypot(xx-x,yy-y)
    local(c,x,y,1,atan2(yy-y,xx-x))
    for a in (-w,w):line(c,[(0,a),(d,a)],col,w*.32)
    n=max(2,round(d/w*.66))
    line(c,[(i*d/n,w*(-1)**i) for i in range(n+1)],col,w*.25)
    for a in (0,d):dot(c,a,0,w*1.17,col)
    c.restore()

def skyline(c,base,night=False,cranes=False,rise=1,pan=0):
    for j in range(3):
        r=Random(81+j)
        x=-450+pan*(j+1)*.17
        while x<2800:
            w=r.randint(94,208)
            h=r.randint(160,430)+120*(2-j)
            y=base-h
            col=(['9582a0','665f86','413e61'] if night else ['b5d4dc','86a9bd','506b86'])[j]
            if cranes and j==2 and x<0:
                for i,(a,b) in enumerate([(183,410),(516,258),(783,522),(1160,330),(1570,144),(1900,450),(2180,250)]):
                    a+=pan*.41
                    b+=(1-rise)*1100
                    d=(-1 if i in (1,4,6) else 1)
                    jib(c,a,base,a,b,14)
                    jib(c,a-87*d,b+27,a+224*d,b-102,11)
                    line(c,[(a-86*d,b+26),(a,b-64),(a+224*d,b-102),(a+224*d,b+53)],iron,4)
                    box(c,a-24,b-24,48,44,iron,4)
                    bird(c,a,b-2,.74,'ffffff')
                    box(c,a+224*d-7,b+50,14,21,iron,4)
                cranes=False
            if j==2:
                col=hexmix(col,'a95751' if int(x)%4 else 'f9c476',.13*(int(x)%3))
                if int(x)%3==0:
                    box(c,x+w*.45,y-70,w*.39,70,col,6,1)
                    fill(c,[(x+w*.41,y-65),(x+w*.64,y-98),(x+w*.88,y-65)],ink,.65)
                    rect(c,x+w*.45,y-50,w*.39,5,ivory,.61)
            rect(c,x,y,w,h,col)
            rect(c,x+w*.73,y,w*.27,h,ink,.19)
            rect(c,x+12,y-24,44,24,col)
            rect(c,x+26,y-53,4,50,col)
            rect(c,x,y,w,6,ivory,.7)
            if j:
                for b in range(26,h,48):
                    for a in range(12,int(w*.72)-12,34):
                        rect(c,x+a,y+b,19,25,gold if night and r.random()<.6 else ivory,.55 if night else .32)
            x+=w+r.randint(-20,15)

def clock_face(c,x,y,clock):
    if isinstance(clock,str):clock=tuple(map(float,clock.split(':')))
    if isinstance(clock,(int,float)):clock=(int(clock),60*(clock%1))
    h,m=clock
    for rad,col in [(103,ink),(97,gold),(91,'745448'),(86,ivory)]:dot(c,x,y,rad,col)
    for i in range(60):
        a=pi*i/30
        local(c,x,y,1,a)
        rect(c,-2 if i%5 else -4,-82,4 if i%5 else 8,7 if i%5 else 17,ink)
        c.restore()
    for angle,L,w in [((h+m/60)*pi/6,47,10),(m*pi/30,68,6)]:
        line(c,[(x,y),(x+L*sin(angle),y-L*cos(angle))],ink,w)
    dot(c,x,y,10,ink);dot(c,x,y,6,gold)

def porthole(c,x,y,r,arm=0,wave=0):
    local(c,x,y,r/50)
    for size,col in [(54,'774143'),(51,'fac996'),(45,ivory),(40,'492f37'),(35,iron)]:dot(c,0,0,size,col)
    for i in range(16):
        a=i*pi/8
        line(c,[(41*cos(a),41*sin(a)),(51*cos(a),51*sin(a))],'b77d5b',1.3)
    if arm:
        a=sat(arm)
        from dy_things import ball
        # Forearm clears the rim. The opening is tiny in the school wide.
        x,y=9+a*(13+9*wave),10-79*a
        w=22 if r<100 else 13
        sleeve=[(-10,21),(9,8),(x,y)]
        line(c,sleeve,'143f35',w+3)
        line(c,sleeve,'2f9e5b',w)
        line(c,[(x-2,y+w*.64),(x,y)],'74bf71',w)
        ball(c,x,y,w*.61,'7a4a30')
    c.restore()

def masonry(c,x,y,w,h,k=1):
    grad(c,x,y,w,h,'a75247','d47b52')
    r=Random(18)
    c.save();c.rectangle(x,y,w,h);c.clip()
    for j in range(int(h/(12*k))+1):
        for i in range(-1,int(w/(30*k))+1):
            rect(c,x+(i*30+j%2*15)*k,y+j*12*k,28*k,10*k,r.choice(('ffc882','722937','f59b68')),r.uniform(.06,.27))
    rect(c,x,y,w,11*k,ink,.26)
    rect(c,x+w*.81,y,w*.19,h,'40263c',.35)
    c.restore()

def sash(c,x,y,w,h):
    box(c,x-5,y-6,w+10,h+12,'fcd5a0',3,2)
    grad(c,x,y,w,h,'35445a','87b4bc')
    fill(c,[(x,y+h*.55),(x+w*.75,y),(x+w,y),(x+w,y+h*.21),(x,y+h*.92)],'ffffff',.24)
    for a in (.33,.66):rect(c,x+w*a-2,y,4,h,'faeac6')
    rect(c,x,y+h*.27,w,5,'faeac6')
    box(c,x-10,y+h,w+20,9,'ffe5b7',2,2)

def dust(c,x,y,r,a,phase=0):
    if a<=0:return
    rng=Random(33)
    for i in range(26):
        ang=i*2.4
        u=x+cos(ang)*r*rng.random()*(1+phase*.4)
        v=y+sin(ang)*r*.35-phase*r*.19
        size=r*rng.uniform(.22,.56)
        halo(c,u,v,size*1.4,size*1.1,'fff2d5',a*.68)
        oval(c,u,v,size,size*.8,('edc9a8','fff0d1','f4dbba')[i%3],0,a*.47,False)
    for i in range(46):
        dot(c,x+r*rng.uniform(-1.2,1.2),y+r*(rng.uniform(-.95,.6)-phase*.32),rng.uniform(1,5),ivory,a*.9)

def tower(c,o):
    hit,lean,fold=[sat(o.get(k,0)) for k in ('hit','lean','fold')]
    # Four hinged storeys. The cap descends intact before it tips.
    local(c,1410,1025,1,-.059*lean)
    c.rectangle(-680,-1300,1250,1320);c.clip()
    for i in range(3):
        f=sat(fold*4-i)
        h=215
        dx=(-1)**i*140*sin(pi*f)
        dy=-h*(1-.94*f)
        c.save()
        c.transform(cairo.Matrix(1,0,-dx/h,-dy/h,0,0))
        masonry(c,-150,-h,300,h)
        box(c,-159,-h,318,15,'efbe92',2)
        if i==0:
            box(c,-59,-141,92,141,'522d33',6)
            box(c,-53,-136,80,134,'73403a',5)
            for a in (-43,-25,-7,11):rect(c,a,-130,3,123,'522d33')
            dot(c,15,-63,6,gold)
        elif i==1:
            for x in (-113,-45,23):sash(c,x,-162,40,114)
        elif i==2:
            opening=c.get_matrix()
            porthole(c,0,-148,48)
        if i<2 and hit:
            local(c,150,-97,hit)
            fill(c,[(0,-112),(-40,-95),(-36,-65),(-83,-57),(-77,-18),(-117,17),(-91,37),(-101,93),(0,97)],'482e38')
            for j in range(5):
                rect(c,-87+j*13,-1-j*13+hit*(60+j*7),27,10,'bc8a73')
            c.restore()
        c.restore()
        c.translate(dx,dy)
    f=sat((fold-.77)/.23)
    c.translate(30*f,0)
    c.rotate(-1.25*f)
    masonry(c,-150,-215,300,215)
    fill(c,[(-181,-212),(-104,-313),(99,-313),(177,-212)],'324155')
    fill(c,[(-181,-212),(-104,-313),(51,-313),(95,-212)],'526777')
    box(c,-182,-222,364,14,'f6ca95',2)
    box(c,-107,-316,211,12,ink,3)
    clock_face(c,-4,-105,o.get('clock',(4,0)))
    c.restore()
    if not fold and o.get('arm') and o.get('rider')!='both':
        c.save();c.set_matrix(opening)
        porthole(c,0,-148,48,o['arm'],o.get('wave',0))
        c.restore()
    if hit:
        for j in range(21):
            q=sat(hit*1.6-j*.029)
            if q:
                local(c,1545+q*(35+80*sin(j)),min(1018-j%3*6,680+j*13+350*q*q),1,q*j)
                box(c,-13,-6,26,12,('bf5b43','e98e5d')[j%2],2,1);c.restore()
        dust(c,1510,920,143,hit*.65,hit)
    a=o.get('dust',hit*(1-sat(o.get('reveal',0))))*(1-sat(fold*12))
    if a>=.95 and not fold:dot(c,1410-34*lean,432,83,'f4dbba')
    dust(c,1405-40*lean,447,165,a,hit)
    dust(c,1380,1000,fold*(202+308*sat((fold-.88)/.12)),min(1,fold*3),fold)

def ball_pos(swing=None,lift=None,ball=None,air=False,**o):
    """Return centre x,y,r. Explicit ball=(x,y) overrides the path."""
    q=sat(int(air) if swing is None else swing);u=sat(int(air) if lift is None else lift)
    if air:
        x=max(1206+o.get('pan',0),1230+670*(1-q)+o.get('pan',0)*.66)
        y=930+500*(1-u)
        r=225
    else:
        r=68
        x=1632+(251-89*u)*(1-q)-(9+22*u)*sat(o.get('lean',0))-12*sat(o.get('impact',0))
        a,b=boom(dict(lift=u))
        length=728-296*u
        y=b+r+sqrt(length**2-(x-a)**2)
        y+=(1025-r-y)*sat(o.get('load',0))
    if ball is not None:x,y=ball
    return x,y,r

def ring(swing=None,lift=None,ball=None,air=False,**o):
    x,y,r=ball_pos(swing,lift,ball,air,**o)
    return x,y-r

def wrecking(c,p,tip):
    x,y,r=p
    a,b=tip
    k=r/45
    d=hypot(x-a,y-r-b)
    local(c,a,b,k,atan2(b-y+r,a-x)+pi/2)
    n=max(1,round(d/k/13))
    step=d/k/n
    line(c,[(0,0),(0,d/k)],iron,4)
    for i in range(n):
        w=2 if i%2 else 5
        box(c,-w,i*step-2,2*w,step+4,'626675',w,3)
        if w>2:rect(c,-2,i*step+2,4,step-3,iron)
    c.restore()
    local(c,x,y,k)
    dot(c,0,0,45,iron);dot(c,-2,-3,41,'333947')
    dot(c,-7,-10,34,'454d5d')
    halo(c,-20,-23,25,23,'bdcadd',.62)
    line(c,[(-39,-13),(-32,-25),(-24,-32)],'e1e6db',3)
    box(c,-33,-45,66,11,'343545',3,2)
    rect(c,-31,-45,62,2,'afb6bb')
    for j in range(-2,3):dot(c,j*13,-39,1.6,'878d93')
    c.restore()

def boom(o):
    u=sat(o.get('lift',0))
    return 1770-105*u,100-65*u

def rider(c,t,air=False,**o):
    """Ben stands on the ring with one ball hand and the harness line on the chain."""
    import dy_people as P
    x,y=ring(air=air,**o)
    a,b=(1310+o.get('pan',0)*.66,-180) if air else boom(o)
    m=300 if air else 60
    if o.get('rider')=='both':
        line(c,[(x,y),(x+.27*m,y-.79*m)],gold,.034*m)
        return P.hug(c,x,y,t,-1,m/K.PPM,o.get('hold',1))
    hx=x+(a-x)*1.06*m/(y-b)
    bx=min(x+.36*m,max(x-.36*m,hx+.26*m))
    line(c,[(x,y),(x+.12*m,y-.47*m),(bx,y-.79*m)],gold,.034*m)
    return P.person(c,'BEN',bx,y,t,-1,m/K.PPM,'idle',ball=True,arms_front=True,
                    reach={'l':((hx-bx)/(1.74*m),-1.06/1.74),'r':(.17,-.42)})

def passenger(c,who,x,y,r,d,t):
    """Upper body only, for the operator behind glass and carried children."""
    s=K.CAST[who]
    p=dict(_who=who,_s=s,_back=False,motion_yaw=.48*d,face_yaw=.56*d,
           emo='focused' if who=='CRANE' else 'surprise',mouth=.17,
           look=(d*.47,-.75),blink=max(0,1-abs((t+x)%4-2)*14))
    local(c,x,y,r)
    box(c,-.73,.63,1.46,1.7,s['top'],.36,.07)
    if who=='CRANE':
        for q in (-1,1):rect(c,q*.42-.06,.78,.12,1.43,'fff0a1')
    else:
        for q in (-1,1):
            line(c,[(q*.62,1.12),(q*1.03,1.99)],s['top'],.51)
            dot(c,q*1.04,2.09,.24,s['skin'])
    K._head_wear(c,p,'back')
    K._draw_hair(c,p,'back')
    K._skin_ball(c,K.C(s['skin']),s['male'])
    K._anime_face(c,p,t)
    K._draw_hair(c,p,'front')
    K._head_wear(c,p,'front')
    c.restore()

def machine(c,o):
    p=ball_pos(**o)
    tip=boom(o)
    shadow(c,2170,1040,246)
    jib(c,2180,912,*tip,26)
    line(c,[(2260,902),(2278,561),tip],iron,7)
    line(c,[(2218,893),(2278,561),(2150,712)],iron,8)
    dot(c,2278,561,15,ink)
    box(c,2030,970,319,70,iron,33)
    for j in range(7):
        dot(c,2067+41*j,1005,19,'555263');dot(c,2067+41*j,1005,10,ink)
    box(c,2000,888,357,92,iron,12)
    for j in range(8):rect(c,2170+20*j,905,9,43,'484756')
    box(c,1984,787,154,181,ink,12)
    box(c,1994,798,129,97,'87b7bf',8)
    fill(c,[(1997,876),(2090,801),(2120,801),(2013,891)],ivory,.4)
    if o.get('driver',True):
        import dy_people as P
        c.save();c.rectangle(1997,801,123,91);c.clip()
        passenger(c,'CRANE',2060,846,23,-1,o.get('phase',0))
        line(c,[(2008,893),(2019,875)],iron,5)
        dot(c,2019,875,6,'a74832')
        line(c,[(2073,875),(2063,892),(2020,875)],ink,14)
        line(c,[(2073,875),(2063,892),(2020,875)],'54483e',11)
        from dy_things import ball
        ball(c,2020,875,7.5,'a56542')
        fill(c,[(2117,801),(2105,801),(2046,894),(2060,894)],ivory,.21)
        c.restore()
    bird(c,2059,931,1.25,'ffffff')
    wrecking(c,p,tip)

def school(c,o,state):
    new=state=='new'
    grad(c,0,950,2400,400,'dba882','ffe0ac')
    floor_lines(c,1025,1350,'c88e71',rows=(1065,1130,1240))
    for x in (24,2390,1730):
        if x==1730 and state=='demolition':continue
        tree_round(c,x,992,1.5,x,('d1793d','ffbd50','ab5037') if not new else ('74a04b','a9ce57','447953'))
    fill(c,[(0,1025),(1490,1025),(2130,1350),(410,1350)],'562d4d',.14)
    masonry(c,91,510,1213,515)
    fill(c,[(55,510),(148,401),(1249,401),(1322,510)],'447a72' if new else '40465d')
    for i in range(4):line(c,[(70+i*20,498-i*25),(1310-i*18,498-i*25)],ivory,3,.25)
    for y in (509,750,1009):box(c,78,y,1240,17,'ffd29a',3)
    for i in range(9):
        x=134+i*130
        sash(c,x,568,83,137)
        if i not in (3,4,5):sash(c,x,801,83,142)
    box(c,554,787,274,229,'9b4a38',4)
    for x in (574,691):
        box(c,x,807,115,200,'35504e',5)
        sash(c,x+17,831,81,86)
    for x in (675,704):box(c,x,948,7,29,gold,3,1)
    for i in range(3):box(c,523-12*i,999+i*10,336+24*i,12,'f9d9ac',2)
    for a,b in [(0,473),(877,1210)]:
        hedge(c,a,b,1035,60,'648944')
        if new:
            for i in range(a+16,b,34):hibiscus(c,i,990+i%23,12)

def demolition(c,o,state):
    if state not in ('after','new'):
        default=(3,55) if state=='demolition' else (4,30) if state=='evening' or o.get('evening') else (8,50)
        tower(c,dict(o,clock=o.get('clock',default)))
    if state=='after':dust(c,1430,988,380,o.get('dust',.78),.9)
    if state=='demolition':
        machine(c,o)
        halo(c,953,285,606,446,'ffe7a5',.28)
        fill(c,[(950,220),(0,693),(0,932)],'ffdf9b',.12)
        for x,w,a in ((-185,395,.15),(280,76,.12),(396,320,.085)):
            fill(c,[(923,211),(x,1350),(x+w,1350)],'fff1bc',a)
        for x in ((969,2240) if o.get("workers",True) else ()):
            fill(c,[(x-19,1047),(x+20,1047),(x+430,1350),(x+285,1350)],'492d49',.18)
        if o.get('workers',True):
            import dy_people as P
            for i,x in enumerate((969,2240)):
                shadow(c,x,1047,76)
                P.person(c,('GROUND1','GROUND2')[i],x,1047,.3+o.get('phase',0),1-i*2,68.8/K.PPM,'talk',
                         view='back' if i else 'side',hat_col=ivory if i else gold)


def fence(c,state,o):
    for a,b in [(0,879),(1920,2400)]:
        for x in range(a,b,38):
            box(c,x,1035,8,140,'394450',4,2)
            dot(c,x+4,1035,7,ink)
        for y in (1052,1135):box(c,a,y,b-a,13,'465160',4,2)
        x=b-39 if a==0 else a-11
        box(c,x,990,39,188,'a65a44',4)
        box(c,x-6,981,51,23,'f4c789',3)
    if state=='demolition':
        local(c,0,300,.73)
    if state!='new' and o.get('sign',True):
        from dy_things import demolition_sign
        local(c,298,1044,.285)
        c.translate(-960,-540)
        demolition_sign(c)
        c.restore()
    if state=='demolition':c.restore()
    if state=='new' and o.get('lemonade',True):
        shadow(c,329,1217,257)
        for x in (137,490):
            box(c,x,1106,24,111,'7f5547',3)
        box(c,87,1092,478,22,ink,6)
        box(c,91,1094,470,10,ivory,4,1)
        for x in (300,340,380,420):
            poly(c,[(x,1063),(x+29,1063),(x+25,1091),(x+4,1091)],'fff1c3',1)
            rect(c,x+5,1071,18,17,'ffbf32')
            line(c,[(x+20,1074),(x+23,1055)],'e45545',3)
        box(c,219,1033,32,37,ivory,11)
        box(c,174,1012,58,80,'fff3c7',10)
        box(c,178,1036,50,51,'ffbe36',8,1)
        dot(c,204,1054,15,'ffec83')
        for x in (465,489,514):dot(c,x,1079,12,'ffca29')
        hibiscus(c,493,1058,13)

def tower_edge(c,x,t,y=490,r=170,arm=None,clock=(4,1)):
    """BALLRIDE paint callback geometry. Same scale ratios as the front tower."""
    local(c,x,y,r/38.4)
    masonry(c,0,-430,300,860)
    for dy in (-363,-67,148,363):
        box(c,-4,dy,308,15,'efbe92',2)
    clock_face(c,146,-172,clock)
    porthole(c,150,0,48,0 if callable(arm) else arm or 0,sin(3*t))
    c.restore()
    if callable(arm):arm(c,x+150*r/38.4,y,r)

def air_plate(c,o):
    pan=o.get('pan',0)
    rect(c,0,0,2400,960,'e9eef0',.37)
    grad(c,0,960,2400,390,'a6998c','dfb78f')
    for j in range(4):
        line(c,[(0,970+j*87),(2400,970+j*87)],'947f72',3)
    local(c,pan*.24,0)
    r=Random(55)
    for i in range(57):
        x=905+70*(i%19)+(i//19)*19;y=1040+70*(i//19)+r.randint(-12,12)
        col=r.choice(('e4ab43','9e514c','543b55','496b57'))
        skin=r.choice(('f3bd88','a26845','b17a54'))
        hair=r.choice(('3a2431','e6ad58','604139'))
        shadow(c,x,y,27)
        for d in (-1,1):
            line(c,[(x+d*7,y-19),(x+d*8,y)],ink,10)
            line(c,[(x+d*13,y-41),(x+d*22,y-25)],col,11)
            dot(c,x+d*23,y-23,6,skin)
        box(c,x-16,y-47,32,32,col,9,2)
        dot(c,x,y-55,21,hair);dot(c,x-2,y-52,18,skin)
        for d in (-1,1):dot(c,x-4+d*7,y-52,2.7,ink)
        oval(c,x,y-67,20,10,hair,0,1,False)
        dot(c,x+12,y-62,7,hair)
    for y in (1116,1163):rect(c,900,y,1440,6,'534953')
    for x in range(920,2340,66):rect(c,x,1110,6,101,'534953')
    c.restore()
    local(c,pan,0)
    masonry(c,-600,-40,1570,1450,5)
    # Same relative clock diameter and centres as the school wide.
    local(c,620,-320,5)
    clock_face(c,0,0,o.get('clock',(4,1)))
    c.restore()
    box(c,-540,205,1545,64,'ffc591',5)
    box(c,-540,1041,1545,64,'ffc591',5)
    porthole(c,640,540,240,0 if o.get('remy') or o.get('rider')=='both' else o.get('arm',1),o.get('wave',0))
    if o.get('remy') and o.get('rider')!='both':
        import dy_people as P
        import dy_things as T
        c.save();c.arc(640,540,188,0,2*pi)
        c.new_sub_path();c.rectangle(710,147,179,434);c.clip()
        rig=P.person(c,'REMY',620,939,0,1,300/K.PPM,'idle',tower=True,emo='scared',
                     arms_front=True,motion_yaw=0,face_yaw=.34,shrug=-.069,reach={'r':(.366+.035*o.get('wave',0),-1.238),'l':(-.202,-.698)},
                     elbows={'r':(.319,-.973),'l':(-.229,-.497)})
        if o.get('pencil'):
            x,y=rig['hands']['l']
            T.pencil(c,x-5,y-13,18,300,1.12,'remy',False)
        c.restore()
    dust(c,640,540,599,o.get('dust',0))
    c.restore()
    if o.get('show_ball',True):
        wrecking(c,ball_pos(air=True,**o),(1310+pan*.66,-180))

def mirror(c,o):
    grad(c,0,0,2400,1350,'1f2639','736273')
    rect(c,1150,0,100,320,iron)
    box(c,190,271,2020,827,iron,150)
    box(c,218,299,1964,771,'4e5160',130)
    box(c,244,325,1912,719,'c7e3ed',116)
    c.save()
    from la_core import I
    I.rrect(c,246,327,1908,715,114);c.clip()
    grad(c,240,325,1920,730,'86bed9','ffe3ae')
    if 'eyes' in o:
        import dy_people as P
        rect(c,240,326,1920,730,'302f40')
        # Frame by head radius so changes in the cast's proportions do not crop the eyes.
        h=810/(.15*K.CAST['CROW']['body']['head_scale'])
        P.person(c,'CROW',1200,504+h-810,.3,1,h/K.height('CROW'),'stare',
                 motion_yaw=0,face_yaw=0,look=(o['eyes'],0),child_eyes=o.get('child',False))
    else:
        local(c,1200,0);c.scale(-1,1);c.translate(-1200,0)
        local(c,-923,244,1.52)
        tower(c,dict(hit=1,dust=0,arm=o.get('arm',1),wave=o.get('wave',0),clock=o.get('clock',(4,0))))
        c.restore()
        dust(c,1380,1063,196,.65)
        c.restore()
    fill(c,[(340,1045),(835,327),(1010,327),(515,1045)],'ffffff',.32)
    fill(c,[(567,1045),(1062,327),(1112,327),(617,1045)],'ffffff',.27)
    c.restore()
    dot(c,1200,1082,9,'9dd99f')

def road(c,o,state):
    if state=='eyes':return mirror(c,dict(o,eyes=o.get('eyes',0)))
    if state=='mirror':return mirror(c,o)
    grad(c,0,650,2400,700,'787982','434354')
    for j in range(6):
        y=650+22*j*j
        rect(c,0,y,2400,5,'272738',.28)
    rear=state not in ('side','door')
    if rear:
        for d in (-1,1):
            fill(c,[(1200+d*230,650),(1200+d*1200,650),(1200+d*1200,1350)],'c5b09d')
            line(c,[(1200+d*160,650),(1200+d*1070,1350)],ivory,10)
            for i in range(5):
                y=662+27*i*i
                tree_round(c,1200+d*(362+1.47*(y-650)),y,(y-560)/240,i)
        u=sat(o.get('drive',0))
        local(c,1200,1160-432*u,1-.72*u)
        oval(c,0,-9,358,39,'211e31',0,.58,False)
        for d in (-1,1):
            box(c,d*298-39,-297,78,42,iron,14)
            rect(c,d*298-32,-284,64,5,'ada5a1')
        for x in (-265,166):box(c,x,-145,99,145,iron,22)
        poly(c,[(-290,-100),(-277,-268),(-208,-423),(208,-423),(277,-268),(290,-100)],iron)
        poly(c,[(-234,-277),(-189,-396),(189,-396),(234,-277)],'556677')
        for x in (-170,75):box(c,x,-353,98,74,'282838',21)
        fill(c,[(-207,-282),(-172,-389),(-45,-389),(-160,-282)],'fffbd9',.16)
        for j in range(4):rect(c,-200,-377+j*26,400,2,ink,.33)
        box(c,-302,-258,604,181,'262634',38)
        for x in (-287,150):
            box(c,x,-232,137,61,'a42d3e',15)
            box(c,x+9,-221,119,18,'ff7865',5,0)
        for d in (-1,1):
            for i in range(4):
                rect(c,d*216-55+i*29,-204,24,20,'e94541')
            if o.get('brake'):halo(c,d*216,-205,162,90,'ff4641',.83)
        rect(c,-285,-252,570,5,'818592')
        rect(c,-290,-117,580,13,'acadb1')
        bird(c,0,-221,1.45,ivory)
        box(c,-74,-188,148,46,'eddfc0',6)
        label(c,'MC  7',0,-152,37,ink)
        c.restore()
        return
    for x in range(50,2500,459):
        tree_round(c,x,684,.86,x,('ac6548','f1b15d','a74939'))
    hedge(c,-10,2450,716,76,'687849')
    rect(c,0,726,2400,15,ivory);rect(c,0,1250,2400,18,ivory)
    local(c,o.get('car_x',1200),1100)
    oval(c,0,-7,831,48,'161624',0,.55,False)
    shadow(c,0,0,835)
    poly(c,[(-770,-104),(-753,-294),(-521,-320),(-347,-439),(232,-439),(428,-302),(752,-257),(770,-98)],iron)
    poly(c,[(-465,-306),(-327,-418),(209,-418),(380,-306)],'687f8d')
    fill(c,[(-444,-312),(-310,-411),(-183,-411),(-306,-312)],ivory,.37)
    rect(c,-45,-423,32,292,iron)
    box(c,-763,-297,1524,190,'252735',45)
    fill(c,[(-750,-286),(-424,-298),(429,-298),(751,-243),(424,-271),(-704,-259)],'9398a8',.5)
    line(c,[(-510,-314),(-346,-435),(233,-435),(427,-298)],'d1cfd1',6)
    rect(c,-328,-413,15,109,iron)
    rect(c,-754,-157,1504,13,'a4a4ad')
    rect(c,-758,-252,55,50,'e95848');rect(c,668,-234,85,37,ivory)
    for x in (-507,506):
        for r,col in [(116,iron),(83,'4b495a'),(67,'b9b9bb'),(54,'666577'),(23,ink)]:dot(c,x,-109,r,col)
        for j in range(10):
            angle=j*pi/5+(o.get('car_x',1200)-1200)/116
            dot(c,x+41*cos(angle),-109+41*sin(angle),7,iron)
    box(c,-329,-266,79,11,'d7c7b6',4)
    d=sat(o.get('door',int(state=='door')))
    box(c,-13,-297,375,184,'131523',10)
    box(c,16,-284,103,146,'533d38',18)
    box(c,45,-187,195,52,'916c56',18)
    line(c,[(237,-214),(332,-245)],'4b4853',17)
    line(c,[(225,-265),(246,-175)],'837475',13)
    rect(c,-6,-122,369,12,'8d898d')
    c.save();c.translate(362,-111);c.transform(cairo.Matrix(cos(d*1.32),-.26*d,0,1,0,0))
    poly(c,[(-376,0),(-376,-320),(-142,-320),(0,-190),(0,0)],'363747')
    poly(c,[(-355,-194),(-355,-302),(-154,-302),(-26,-194)],'839ca6')
    fill(c,[(-340,-198),(-225,-300),(-160,-300),(-275,-198)],ivory,.23)
    box(c,-75,-240,86,46,iron,19)
    rect(c,-64,-227,58,5,'9796a4')
    rect(c,-373,-43,370,11,'d2c6b6')
    box(c,-335,-156,74,12,'ded4bb',5)
    c.restore();c.restore()

def cottage(c,x,col,d,lift,building):
    local(c,x,963)
    fill(c,[(-315,0),(315,0),(459,86),(-207,86)],'713848',.2)
    shadow(c,0,0,366)
    box(c,-315,-585,630,585,col,5)
    for j in range(17):rect(c,-311,-565+j*33,622,3,ink,.14)
    for a in (-229,106):
        sash(c,a,-264,121,163)
        sash(c,a,-510,121,155)
    rect(c,237,-577,74,577,ink,.16)
    rect(c,-313,-578,628,48,ink,.14)
    box(c,-304,-575,17,565,'997c69',6,2)
    box(c,111,-303,29,47,'825646',5,2)
    box(c,116,-298,19,28,gold,4,1)
    for a in (-162,-109,109,162):
        line(c,[(a,-260),(a,-108)],'ebc797',4,.4)
    box(c,-101,-335,202,335,'fff1cf',7)
    box(c,-88,-320,176,320,'3b2933',4)
    if d:
        rect(c,-78,-308,155,306,'52393a')
        rect(c,-78,-62,155,58,'9d694c')
        box(c,-32,-231,74,99,'eac095',3)
        box(c,-24,-222,58,80,'7a8f80',2)
    if d<1:
        c.save();c.translate(-88,0);c.scale(1-.94*d,1)
        box(c,0,-317,175,317,'39655c',4)
        box(c,20,-295,135,96,'96c0bd',3)
        box(c,42,-169,92,16,'b69357',3)
        dot(c,151,-135,10,gold)
        for a in (19,94):box(c,a,-114,60,91,'2c5148',3)
        c.restore()
    fill(c,[(-127,0),(127,0),(156,57),(-156,57)],'87533b')
    rect(c,-129,7,258,6,'d29b62')
    for a in (-232,212):
        hedge(c,a-72,a+72,2,63,'64884f',a+240)
        for j in range(5):hibiscus(c,a-58+j*25,-46+12*sin(j),9,'ffbe54')
    if not building:
        box(c,154,-822,62,180,'9b5540',4)
        box(c,146,-835,78,23,'df925a',3)
    local(c,0,-lift)
    poly(c,[(-357,-576),(-238,-737),(231,-737),(357,-576)],'ad493a')
    for j in range(4):line(c,[(-340+j*25,-594-j*38),(340-j*25,-594-j*38)],'ec8c59',6)
    box(c,-359,-587,718,19,ivory,3)
    if lift:
        line(c,[(-220,-645),(0,-786),(220,-645)],iron,7)
        line(c,[(0,-786),(0,-1200)],iron,7)
        for a in (-220,220):dot(c,a,-645,13,ink);dot(c,a,-645,7,gold)
        box(c,-22,-807,44,37,iron,6)
        bird(c,0,-790,.8,ivory)
    c.restore()
    if building:
        for a in (174,310):rect(c,a,-679,11,679,ink)
        for j in range(4):
            y=-162*j
            line(c,[(175,y),(316,y-161)],ink,6)
            rect(c,156,y-162,177,14,gold)
    c.restore()

def street(c,o,state):
    if state in ('letter','old'):
        from dy_things import ins_letter
        local(c,0,0,1.25)
        ins_letter(c,o.get('drop',1),0,state=='old')
        c.restore()
        return
    grad(c,0,885,2400,465,'a7ad69','75834d')
    rect(c,0,0,2400,960,'e9eef0',.37)
    grad(c,0,960,2400,390,'edcca2','c19677')
    floor_lines(c,962,1350,'a5735b',rows=(1040,1200))
    for x in (16,785,1610,2385):tree_round(c,x,924,1.38,x)
    n=o.get('gone',3 if state=='empty' else int(state=='plot'))
    new=state=='new'
    for j,x in enumerate((1200,395,2005)):
        if j<n:
            fill(c,[(x-264,896),(x+264,896),(x+355,991),(x-355,991)],'866550')
            r=Random(x)
            for i in range(48):
                a=x+r.randint(-255,254);b=r.randint(902,956)
                oval(c,a,b,r.randint(6,22),5,'ac8666',0,1,False)
            for i in range(13):box(c,x-275+i*44,954,42,26,'bd7754',3,2)
            continue
        cottage(c,x,('efc477','cf8660','d99076')[j],o.get('door',0) if not j else 0,
                145*sat(o.get('roof',1)) if new and j==1 else 0,new and j!=0)
    if not n and not new and o.get('letter',True):
        q=1-sat(o.get('drop',1))
        local(c,1200,992-186*q,.37,-.06-.28*sin(pi*q))
        box(c,-79,-23,158,46,'e5c795' if state=='old' else 'fff8e1',2,1)
        label(c,'MOVE OUT BY FRIDAY',0,5,12,iron)
        bird(c,62,15,.35)
        c.restore()
    if o.get('cases',state=='family'):
        for x,col in [(653,'a23d37'),(793,'876335'),(1702,'735076')]:
            OB.suitcase(c,x,1150,242,col=col)
        box(c,490,1126,104,22,'664639',8)
        rect(c,535,886,13,242,'b98542')
        poly(c,[(484,829),(598,829),(631,943),(450,943)],'ffe19c')

@lru_cache(maxsize=1)
def environment(name,state,evening,cranes,rise,pan):
    # One 12.4 MiB raster per process. Moving machinery stays vector-sharp.
    surface=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,1350)
    c=cairo.Context(surface)
    o=dict(cranes=cranes,rise=rise,pan=pan)
    hz=dict(front=950,air=960,road=650,city=1260,street=885)[name]
    asky(c,'dusk' if evening else 'day',hz,seed=17,sun=(928,221,103),clouds=[(61,355,894,324),(633,396,580,200),(2124,463,1150,364)])
    if state in ('demolition','after') or name=='air':rect(c,0,0,2400,hz,'ffecd6',.13 if state=='demolition' else .39)
    if state=='new':rect(c,0,0,2400,hz,'ffbb55',.23)
    if name=='city':
        skyline(c,1260,evening,True,o.get('rise',1),o.get('pan',0))
        grad(c,0,1210,2400,140,'8a655b','ce9779')
        for x in range(0,2400,240):
            line(c,[(x,1224),(x*1.25-300,1350)],ink,3,.23)
            box(c,x-1,1171,241,53,'d09875',2,2)
            rect(c,x,1174,240,9,'ffdf9a')
        for x in (48,2272):
            box(c,x,1070,87,119,'725361',6)
            for i in range(5):rect(c,x+9,1085+i*17,69,7,ink)
        if evening:halo(c,928,221,398,335,'ffd28c',.44)
    else:
        skyline(c,hz+16,evening,name=='air' or o.get('cranes',False),o.get('rise',1),o.get('pan',0))
        if name=='front':school(c,o,state)
    surface.flush()
    return surface

def scenery(c,name,state,o):
    c.save()
    evening=bool(state=='evening' or o.get('evening'))
    plate=environment(name,state,evening,o.get('cranes',False),o.get('rise',1),o.get('pan',0))
    c.set_source_surface(plate);c.paint()
    if name=='front':demolition(c,o,state)
    if name=='air':air_plate(c,o)
    if name=='road':road(c,o,state)
    if name=='street':street(c,o,state)
    if evening:rect(c,0,0,2400,1350,'632c66',.17)
    c.restore()

def register(name,horizon,eye,start,y,extra,frames):
    key='dy_'+name
    cam=R.Cam(horizon,eye,1200)
    p=points[key]=dict(center=(1200,y),stand=(1200,y),hero=(940,y),left=(940,y),right=(1460,y))
    p.update(extra)
    f=views[key]=dict(wide=(1200,675,2400),medium=(1200,820,1460),close=(940,904,760),low=(1200,1024,1120),high=(1200,545,1900))
    f.update(frames)
    chairs[key]={}
    floor=[(0,start),(2400,start),(2400,1350),(0,1350)]
    R.register(key,cam,{k:cam.world(*v) for k,v in p.items()},[[cam.world(*v) for v in floor]],[],{},framings=f,z_main=cam.yz(y))
    R.ENGINE_SETS.add(key);R.MODULE[key]=__file__
    @S.stage(key,native=True,info='Daisy '+name)
    def draw(L,o):
        state=o['variant'] or ('empty' if name=='street' and o['empty'] else 'day')
        if state=='motion':return
        scenery(L.ctx['far'],name,state,dict(evening=o['tod'] in ('night','dusk')))
        if name=='front':fence(L.ctx['mid'],state,{})
    sets[key]=draw

register('front',875,2.5,1025,1200,
    dict(gate=(1025,1180),crowd=(715,1150),crow=(1160,1280),foreman=(1500,1220),tower=(1390,1030),worker=(1780,1075),ball=(1609,1025),school=(690,1031)),
    dict(badge=(238,1115,480),tower=(1410,493,1680),clock=(1406,275,495),window=(1410,447,375),sign=(298,1044,625),bird=(452,1129,176),
         crowd=(653,1037,1240),crow=(1160,1090,725),foreman=(1500,1080,637),cab=(2050,873,466),ball=(1660,891,652),gate=(1050,930,1440),stairs=(1490,802,817),poster=(1200,675,2400)))
register('air',100,2.02,640,705,dict(ball=(1230,705),ben=(1320,705),window=(640,730),remy=(640,730)),
    dict(window=(640,477,1230),ball=(1230,612,1980),rescue=(1000,574,1960),below=(1611,1100,877),hand=(703,320,760)))
register('city',655,4.5,1225,1320,dict(roof=(1770,1300)),dict(cranes=(1200,472,1670),bird=(1570,144,411),roof=(1530,1090,915)))
register('road',540,2,780,1160,dict(door=(1250,1200),run=(2070,1160),rear=(762,1150)),dict(side=(1200,839,1930),rear=(1200,675,2400),mirror=(1200,675,2290),hand=(1180,893,486),eyes=(1200,675,2290),door=(1290,903,962)))
register('street',550,2.6,963,1130,dict(door=(1050,1030),knock=(1080,1020),lena=(845,1060),family=(957,1150),mat=(1200,1017)),
    dict(letter=(1200,675,2400),mat=(1200,903,552),door=(1150,824,990),family=(1030,895,1690),roof=(540,308,1070)))

def live(s,t=None,**o):
    if not hasattr(s,'stage'):s=s.s
    key,tod,v,_,_,_,empty=SL.parse(s.stage)
    if empty and key=='dy_street' and not v:v='empty'
    if key not in sets:return
    name=key[3:]
    state=o.get('state',v if v and v!='motion' else 'day')
    o.setdefault('evening',tod in ('night','dusk'))
    if o.get('arm') or o.get('remy') or name=='air' or state=='mirror':
        o.setdefault('wave',sin(3*(s.u if t is None else t)))
    if v=='motion' or set(o)-{'crowd','hold','evening'} or o['evening']:
        o.setdefault('phase',s.u if t is None else t)
        s.put(10,lambda c:scenery(c,name,state,o))
    if (name=='air' and o.get('show_ball',True) or name=='front' and state=='demolition') and o.get('rider'):
        s.put(798,lambda c:rider(c,s.u,air=name=='air',**o))
    if name=='front':
        s.put(1217 if state=='new' else 1178,lambda c:fence(c,state,o))
        if o.get('crowd'):
            for row in range(2):
                s.put(1104+54*row,lambda c,row=row:spectators(c,s.u,row))


def spectators(c,t,row):
    """Two staggered rows behind both spans of the fence. Leave the gate open."""
    import dy_people as P
    for j in range(20):
        i=j+20*row
        right=j>=13
        d=-1 if right else 1
        x=(1947+(j-13)*64 if right else 22+j*64)+26*row
        y=1104+54*row
        m=108+row*6
        kid=i in (3,10,16)
        umbrella=i in (6,18)
        hat=i%4==0 and not kid
        col=('bf413c','e49532','714466','47806c')[(i//4+row)%4]
        shadow(c,x,y,36)
        if umbrella:
            xx=x-25*d
            line(c,[(xx,y-95),(xx,y-279)],ink,5)
            local(c,xx,y-253,1,.08*d)
            for k in range(-2,2):
                c.move_to(0,-16)
                c.curve_to(k*35,-14,k*45,5,k*47,39)
                c.curve_to(k*47+14,28,k*47+32,28,(k+1)*47,39)
                c.curve_to((k+1)*45,5,(k+1)*35,-14,0,-16)
                from la_core import fin
                fin(c,col if k%2 else 'efaa4d',2)
            c.restore()
        if kid:
            seat=y-m*K.height(P.CITY[i])/K.PPM+30
            passenger(c,P.OLD[j],x,seat-70,23,d,t)
            for side in (-1,1):
                line(c,[(x+side*7,seat-22),(x+side*27,seat-10),
                        (x+side*30,seat+18)],'514654',14)
        pose={}
        if umbrella:
            h=m*K.height(P.CITY[i])/K.PPM
            pose.update(reach={'l' if d>0 else 'r':(-25*d/h,-110/h)},arms_front=True)
        rig=P.person(c,P.CITY[i],x,y,t+i*.19,d,m/K.PPM,'look_up',**pose,
                     emo=('shock','sad','focused','scared','surprise')[i%5],
                     mouth=.18+.14*sin(t*4+i),face_yaw=d*.48)
        hx,hy,r=rig['head']
        if kid:
            for side in (-1,1):
                xx=hx+side*r
                line(c,[(xx,hy+9),(xx+side*5,hy+35)],'514654',13)
                oval(c,xx+side*5,hy+35,10,6,ivory,2)
        if hat:
            local(c,hx,hy,r/30,-.24*d)
            oval(c,-4*d,-22,31,16,col,2)
            box(c,-39 if d<0 else -27,-21,67,7,col,3,2)
            c.restore()

cases={
'front':[('day','wide',{}),('evening','gate',{}),('day','sign',{}),('demolition','poster',dict(crowd=True,swing=.51)),
         ('demolition','stairs',dict(swing=1,hit=.6,impact=1)),('demolition','wide',dict(swing=.8,hit=1,arm=1)),
         ('demolition','window',dict(hit=1,reveal=1,arm=1)),('demolition','wide',dict(hit=1,reveal=1,lean=1,lift=1,swing=1,arm=1)),
         ('demolition','wide',dict(hit=1,reveal=1,lean=1,lift=1,swing=.48,fold=.37,rider='both')),
         ('demolition','wide',dict(hit=1,reveal=1,lean=1,lift=1,swing=.25,fold=.94,rider='both')),('after','wide',{}),('new','wide',{}),('demolition','ball',dict(load=1,swing=.75)),('demolition','cab',dict(swing=1))],
'air':[('day','wide',dict(pan=-120,swing=.23,lift=.65)),('day','wide',dict(swing=.71)),('day','wide',{}),('day','hand',dict(pan=45)),('day','window',dict(remy=True,pencil=True)),('day','below',dict(swing=1)),('day','wide',dict(rider='both',swing=.65)),('day','wide',dict(arm=0,rider='both',swing=.13,pan=80))],
'city':[('day','wide',{}),('evening','wide',{}),('day','wide',dict(rise=.6)),('evening','bird',{})],
'road':[('rear','wide',{}),('rear','wide',dict(drive=.78)),('side','wide',{}),('door','wide',{}),('mirror','mirror',{}),('mirror','hand',{}),('eyes','mirror',dict(eyes=-.65)),('rear','wide',dict(brake=True))],
'street':[('day','wide',{}),('old','letter',{}),('letter','letter',{}),('day','mat',dict(drop=.54)),('family','family',{}),('plot','wide',{}),('empty','wide',{}),('new','wide',{}),('new','door',dict(door=.78)),('new','wide',dict(roof=0))]}

def sheet(name):
    from PIL import Image
    from pathlib import Path
    from types import SimpleNamespace
    import dy_people as P
    out=Image.new('RGB',(1600,450*(len(cases[name])//2)))
    key='dy_'+name
    for i,(state,view,o) in enumerate(cases[name]):
        surf=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,1350)
        c=cairo.Context(surf)
        scene=Scene(c,SimpleNamespace(stage=key+'+motion',duration=1),.4,.4,{})
        live(scene,state=state,**o)
        def actor(who,x,y,d=1,move='look_up',ppm=None,**kw):
            k=(ppm or SL.ppm(key,y))/K.PPM
            def draw(c):
                if not kw.get('ball'):shadow(c,x,y,k*111)
                P.person(c,who,x,y,.36,d,k,move,**kw)
            scene.put(y,draw)
        if name=='front':
            actor('CROW' if state=='demolition' else 'BEN',1120,1280,1,'raise' if state=='demolition' else 'look_up')
            if state=='demolition':actor('FOREMAN',1500,1220,-1)
            else:actor('LENA',1430,1230,-1)
        if (name=='air' or o.get('lift')) and not o.get('rider'):
            scene.put(798,lambda c:rider(c,.36,air=name=='air',**o))
        if name=='city':actor('CROW',600,1330)
        if name=='road' and state in ('side','door'):actor('CROW',2070,1160,-1,'talk')
        if name=='street' and state not in ('letter','old') and view!='mat':
            if state=='new':
                actor('CROW',1060,1025,1,'talk')
                actor('LENA',822,1077)
            else:
                actor('CITY2',960,1150,-1,'talk')
                actor('CITY4',1480,1132,-1,'talk')
        scene.flush();surf.flush()
        im=Image.frombytes('RGB',(2400,1350),bytes(surf.get_data()),'raw','BGRX')
        a,b,w,h=SL.framings(key)[view];x,y=a+w/2,b+h/2
        im=im.crop(tuple(round(v) for v in (x-w/2,y-h/2,x+w/2,y+h/2)))
        out.paste(im.resize((800,450),Image.Resampling.LANCZOS),(800*(i%2),450*(i//2)))
    out.save(Path(__file__).parent/'assets'/('placesB_'+name+'.jpg'),quality=93)
if __name__=='__main__':
    import sys
    sheet(sys.argv[1])
