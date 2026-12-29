"""Bellwater. Import once, then live(scene, **options) on each frame."""
from math import sin, cos, pi
from random import Random
from filmkit.lib import SL, K, M, A
import la_nature as N
from la_core import box,rect,line,poly,halo,oval,grad,label
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,berry,green='282442','fff3d5','ffbd48','c34254','147577'
sets,views,actions={},{},{}
cam=R.Cam(470,2.5,1200)

def stage(name,extra,frames,zones,seats=None):
    key='ts_'+name
    points=dict(center=(1200,1095),left=(910,1095),right=(1490,1095),**extra)
    points.setdefault('hero',points['center'])
    views[key]=dict(wide=(1200,675,2400),medium=(1200,850,1410),close=(910,801,764),**frames)
    def register(fn):
        sets[key]=fn
        floors=[[cam.world(x,y) for x,y in z] for z in zones]
        chairs={k:(*cam.world(x,y),'front',h) for k,(x,y,h) in (seats or {}).items()}
        R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},floors,[],chairs,framings=views[key])
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info=name)
        def draw(L,o): fn(L.ctx['mid'],o['tod'],o['variant'])
        return fn
    return register

def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**opts)

def patch(c,p,col,a=1): poly(c,p,col,0,a,False)
def dot(c,x,y,r,col,a=1): oval(c,x,y,r,r,col,0,a,False)
def ring(c,x,y,r,col,w):
    c.new_path()
    c.arc(x,y,r,0,2*pi)
    c.set_line_width(w)
    c.set_source_rgb(*(int(col[i:i+2],16)/255 for i in (0,2,4)))
    c.stroke()

def bulb(c,x,y,r,p):
    dot(c,x,y,r*1.22,'975049')
    dot(c,x,y,r,cream if p else 'c28864')
    if p: halo(c,x,y,r*5,r*5,'ffcc56',.72*p)

def cabin(c,i,rot,lamps,riders,top):
    col=[berry,green,'ef8037','935094',green][i%5]
    opts=riders if isinstance(riders,dict) else {}
    rosie=opts.get('rosie',riders in (True,'rosie','all','full'))
    special=i==(top if rosie is True else rosie if type(rosie)==int else -1)
    door=opts.get('door',0) if special or i==top else opts.get('doors',{}).get(i,0)
    c.save()
    c.translate(0,-27)
    c.rotate(max(-.19,min(.19,opts.get('swing',.045)*sin(3*rot+i*2*pi/20))))
    c.translate(0,27)
    box(c,-72,-21,144,93,ink,20,2)
    box(c,-65,-15,130,80,'56899a',15,1)
    patch(c,[(-62,-6),(-27,-13),(-59,30)],'b3edee',.6)
    box(c,-64,30,128,20,'682f4d',6,1)
    c.save()
    c.rectangle(-65,-15,130,85);c.clip()
    if special and not opts.get('hide_rosie'):
        M.draw(c,'idle','ROSIE',t=opts.get('t',0),x=0,floor=69,scale=70/K.height('ROSIE',1),d=1,over=dict(mouth=.65,expr='shock'))
    elif not special and opts.get('crowd',bool(riders) and riders!='rosie'):
        triple=rosie is not False and rosie is not None and i==((top if rosie is True else rosie)+10)%20
        for j,x in enumerate((-41,0,41) if triple else (-29,29)):
            n=i*2+j
            skin=['fbc39b','b77350','e99e69','ffe0c0','925038'][n%5]
            hair=['472538','a84f28','372638','683635'][n%4]
            oval(c,x,54,19,23,[gold,'80c982','f28b91'][n%3],2)
            dot(c,x,16,19,hair)
            dot(c,x,20,16,skin)
            patch(c,[(x-16,16),(x-14,3),(x+12,3),(x+16,14),(x+1,9),(x-4,14)],hair)
            for d in (-1,1):
                dot(c,x+d*6,19,2.5,ink)
                dot(c,x+d*6,18,.8,cream)
            oval(c,x,28,4,4 if opts.get('panic',True) else 1,ink,0)
    c.restore()
    box(c,-79,-28,158,17,col,8,2)
    line(c,[(-70,-21),(70,-21)],cream,3)
    for a,b in [(-74,39),(35,39),(-35,70*(1-door))]:
        if b>0:
            box(c,a,32,b,41,col,5,2)
            rect(c,a,39,b,5,gold)
    if door:
        patch(c,[(-35,32),(-35-door*53,16),(-35-door*53,59),(-35,73)],col)
    rect(c,-63,70,126,4,ink)
    for x in (-54,54):bulb(c,x,54,5,lamps)
    dot(c,0,-27,7,ink);dot(c,0,-27,4,gold)
    c.restore()

def wheel(c,x,y,r,rot=0,damage=0,lamps=1,riders=False):
    """Hub, radius, clockwise radians. Damage is scuffing. Riders may be an options dict."""
    c.save();c.translate(x,y);c.scale(r/1000,r/1000)
    opts=riders if isinstance(riders,dict) else {}
    top=round(-rot*10/pi)%20
    lo,up,hi,down=c.clip_extents()
    for j in range(20):
        a=rot+j*pi/10
        c.save();c.rotate(a)
        for d in (-1,1):
            line(c,[(d*49,-86),(d*147,-962)],ink,12)
            line(c,[(d*49,-86),(d*147,-962)],'eb9771',6)
        line(c,[(0,-110),(0,-951)],green,17)
        line(c,[(0,-110),(0,-951)],cream,5)
        line(c,[(-133,-828),(0,-968),(133,-828)],berry,14)
        c.restore()
    for radius,w,col in [(825,28,ink),(825,15,gold),(969,60,ink),(966,43,berry),(985,6,cream),(953,6,gold),(288,19,green),(288,6,cream)]:
        ring(c,0,0,radius,col,w)
    for j in range(100):
        a=rot+j*pi/50
        u,b=968*sin(a),-968*cos(a)
        if lo-62<u<hi+62 and up-62<b<down+62:
            bulb(c,u,b,10,lamps if not damage or j%17 else 0)
    if damage:
        for j in range(16):
            a=rot+1.4+j*.034
            line(c,[(945*sin(a),-945*cos(a)),(997*sin(a+.022),-997*cos(a+.022))],ink,7,min(1,damage))
    c.save();c.rotate(rot)
    for radius,col in [(174,ink),(161,berry),(123,gold),(108,green)]:
        dot(c,0,0,radius,col)
    for j in range(12):
        c.rotate(pi/6)
        bulb(c,0,-141,9,lamps)
        patch(c,[(-14,-45),(0,-98),(14,-45)],gold)
    dot(c,0,0,49,ink)
    poly(c,[(39*cos(i*pi/3),39*sin(i*pi/3)) for i in range(6)],'e5b489')
    dot(c,0,0,20,cream)
    c.restore()
    for j in range(max(0,min(20,int(opts.get('cabins',20))))):
        a=rot+j*pi/10
        # Hinge radius + distance to the farthest corner stays below the tyre.
        u,b=867*sin(a),27-867*cos(a)
        if lo-130<u<hi+130 and up-130<b<down+130:
            line(c,[(957*sin(a),-957*cos(a)),(u,b-27)],ink,12)
            c.save();c.translate(u,b)
            cabin(c,j,rot,lamps,riders,top)
            c.restore()
    c.restore()

def dark(tod):return tod in ('night','storm','red')
def sky(c,tod,h=900):
    top,bot=dict(day=('48beec','fff6d5'),sunrise=('69d7e7','ffedbf'),gold=('639fde','ffd676'),
                 dusk=('7553a4','ffaf98'),storm=('414467','ba9bb0'),night=('121837','55538e')).get(tod,('242344','cf6176'))
    grad(c,0,0,2400,1350,top,bot)
    rng=Random(313)
    if dark(tod):
        for _ in range(140):dot(c,rng.randrange(2400),rng.randrange(h),rng.uniform(1,3),cream,.72)
    halo(c,1850,202,342,342,'ffecb9',.49)
    dot(c,1850,202,74,cream)
    for i in range(6):
        N.cumulus(c,i*485-90,h*(.29+.18*sin(4*i)),574,100,'day' if tod=='gold' else tod,21+i,.35 if dark(tod) else .72)
    for j,col in enumerate(('666697','34466f') if dark(tod) else ('91bcc8','498f90')):
        patch(c,[(0,1350)]+[(i*100,h-100+68*j+55*sin(i*.81+j)+22*cos(2*i)) for i in range(25)]+[(2400,1350)],col)

def house(c,x,y,w,h,i=0,night=False):
    wall=(['645680','4c527d','754766','3f526d'] if night else ['ffab7e','ffe2aa','f59188','92d7c2'])[i%4]
    c.save(); c.rectangle(x,y,w,h); c.clip()
    rect(c,x,y,w,h,wall)
    rect(c,x,y,w*.12,h,'753769',.24)
    for j in range(int(h/(w*.45))+1):
        for k in range(2):
            a=x+w*(.19+.42*k)
            b=y+w*(.11+.45*j)
            box(c,a,b,.24*w,.29*w,('aea3b4' if night else cream),w*.04,2)
            box(c,a+w*.025,b+w*.02,.19*w,.245*w,('ffbf68' if (k+j+i)%3 else '303057') if night else '346581',w*.03,1)
            rect(c,a+w*.11,b+w*.02,w*.015,w*.25,cream)
            rect(c,a,b+w*.13,w*.22,w*.015,cream)
            rect(c,a-.038*w,b+.27*w,.31*w,.04*w,berry)
            if w>300:
                for n in range(9):
                    dot(c,a+n*w*.03,b+.255*w+sin(n*5)*10,15,green)
                    dot(c,a+n*w*.03,b+.235*w+sin(n*5)*10,7,cream if n%2 else 'fa396e')
    c.restore()
    poly(c,[(x-12,y),(x+w*.18,y-w*.14),(x+w*.86,y-w*.14),(x+w+12,y)],berry)
    line(c,[(x-10,y),(x+w+10,y)],cream,max(4,w*.028))

def town(c,tod,h):
    sky(c,tod,h-97)
    for j in range(2):
        for i in range(16):
            house(c,i*169-80*j,h-170+72*j+39*sin(3*i+j*5),177,300,i+j,dark(tod))
    rect(c,0,h-220,2400,400,'332654',.33 if dark(tod) else .09)

def paving(c,tod,h=915):
    night=dark(tod)
    grad(c,0,h,2400,1350-h,*(['515078','292e52'] if night else ['c78178','ffca96']))
    rect(c,0,h,2400,18,'a998ad' if night else cream)
    for i in range(-8,9):
        line(c,[(1200+i*178,h+18),(1200+i*358,1350)],ink,3,.2)
    for y in (h+72,h+192,h+360):
        line(c,[(0,y),(2400,y)],ink,3,.28)
        line(c,[(0,y+4),(2400,y+4)],cream,2,.16)

def bench(c):
    for a in (832,1510):
        box(c,a,825,42,249,ink,8,3)
        box(c,a+9,855,10,188,green,4,0)
    for j in range(3):
        box(c,796,814+j*49,784,44,'b75144',8,4)
        for a in (853,1531):dot(c,a,836+j*49,6,gold)
    box(c,768,978,840,39,ink,9,3)
    box(c,768,970,840,24,'ec9b5b',9,3)

def zone(x=50,y=960,w=2300,b=1340):
    return [(x,y),(x+w,y),(x+w,b),(x,b)]

def variant(key,v,points,zones,lens,frames=None,seats=None):
    k=key+'+'+v
    points.setdefault('hero',points['center'])
    R.register(k,lens,{a:lens.world(*p) for a,p in points.items()},
               [[lens.world(x,y) for x,y in z] for z in zones],[],
               {n:(*lens.world(x,y),'front',h) for n,(x,y,h) in (seats or {}).items()},
               framings=dict(views[key],**(frames or {})))

def clock(c,x,y,r,minute):
    c.save();c.translate(x,y);c.scale(r/100,r/100)
    for rad,col in [(100,ink),(95,gold),(88,berry),(83,cream)]:dot(c,0,0,rad,col)
    for j in range(60):
        c.rotate(pi/30)
        line(c,[(0,-77),(0,-65 if j%5==4 else -74)],ink,4 if j%5==4 else 1)
    for a,b,w in [(minute*pi/360,43,9),(minute*pi/30,69,5)]:
        line(c,[(0,0),(b*sin(a),-b*cos(a))],ink,w)
    dot(c,0,0,8,berry)
    c.restore()

def landmark(c,x,y,h,minute=-1):
    c.save();c.translate(x,y);c.scale(h/1000,h/1000)
    rect(c,-95,-827,190,827,'9c5b59')
    rect(c,-77,-827,137,827,'da8d67')
    for j in range(4):
        box(c,-37,-592+132*j,68,102,ink,32,4)
        box(c,-27,-581+132*j,48,78,gold,24,2)
        rect(c,-4,-581+132*j,6,85,ink)
    poly(c,[(-125,-817),(0,-1000),(125,-817)],green)
    patch(c,[(0,-1000),(51,-817),(121,-817)],ink,.46)
    dot(c,0,-995,10,gold)
    for b in (-830,-638,-100,-50):box(c,-115,b,230,27,cream,3,5)
    clock(c,0,-720,96,minute)
    c.restore()

WHEELS={'':(1200,612,524),'top':(1200,9800,11000),'hub':(1200,685,3160),
        'bench':(1200,490,410),'rim':(50,-2430,3525),'low':(1200,1260,1170),'roofs':(1220,680,480)}
@stage('wheel',dict(run=(1800,1095)),dict(low=(1200,560,1830),whole=(1200,652,2220),
       hub=(1200,612,533),rim=(1200,1077,870),top=(1200,151,520)),[zone()])
def wheel_set(c,tod,v):
    if v in ('top','hub','low'):sky(c,tod,1350)
    else:
        town(c,'gold' if v=='build' and tod=='day' else tod,932)
        paving(c,tod)
    if v=='build':
        for x in (286,2080):
            for k in range(7):
                b=960-k*116
                line(c,[(x,b),(x+116,b-116),(x,b-116),(x+116,b)],gold,10)
            for u in (x,x+116):line(c,[(u,981),(u,145)],ink,12)
            line(c,[(x-90,144),(x+450 if x<500 else x-400,144)],gold,23)
    if v=='roofs':landmark(c,530,1170,970)

def ride(put,t,tod,v,rot=None,roll=0,damage=0,lamps=None,riders=None,rosie=None,
         door=0,swing=.045,stand=None,spin=None,cabins=None,x=None,y=None,r=None,**kw):
    X,Y,R0=WHEELS.get(v,WHEELS[''])
    r=r or R0
    x=(X if x is None else x)+roll
    y=Y if y is None else y
    if spin is None:spin=0 if v in ('build','top','rim') or roll else .09
    if rot is None:rot=spin*t+roll/r
    if lamps is None:lamps=int(tod in ('dusk','night','storm'))
    if stand is None:stand=v not in ('top','rim') and not roll
    if riders is None:riders=v=='top' or (tod=='night' and v!='build')
    opts=dict(crowd=bool(riders) and riders!='rosie',rosie=riders in (True,'rosie','all','full'),
              swing=swing,t=t,door=door,cabins=(12 if v=='build' else 20) if cabins is None else cabins,
              panic=bool(roll or damage))
    if isinstance(riders,dict):opts.update(riders)
    if rosie is not None:opts['rosie']=rosie
    for name in ('hide_rosie','doors','panic'):
        if name in kw:opts[name]=kw[name]
    def draw(c):
        if stand:
            for d in (-1,1):
                path=[(x,y),(x+d*r*.55,y+r*1.055)]
                for w,col in [(.122,ink),(.092,green),(.032,cream)]:line(c,path,col,w*r)
                box(c,path[1][0]-r*.11,y+r*1.02,r*.22,r*.07,ink,6)
        wheel(c,x,y,r,rot,damage,lamps,opts)
        if v=='roofs':
            for i in range(8):house(c,i*320-90,891+92*sin(i*5),325,675,i,dark(tod))
            for u in (18,2160):
                box(c,u,738,222,498,'934959',5,5)
                for j in range(8):rect(c,u,742+j*58,222,6,'d68376')
                box(c,u-23,703,268,50,ink,4)
            paving(c,tod,1190)
    put(40,draw)
    if v=='bench':put(800,bench)
actions['ts_wheel']=ride
for _v in ('whole','build'):
    variant('ts_wheel',_v,dict(center=(1200,1190),left=(606,1190),right=(748,1190)),
            [zone(0,1170,2400)],R.Cam(470,20,1200))
variant('ts_wheel','roofs',dict(center=(1200,1260),left=(510,1260),right=(1890,1260)),
        [zone(255,1200,1890)],R.Cam(470,3.15,1200),dict(close=(510,941,764),medium=(1200,921,1470)))
for _v in ('top','rim','hub'):
    variant('ts_wheel',_v,dict(center=(1200,1095),left=(910,1095),right=(1490,1095)),
            [zone()],cam,{_v:(1200,675,2400)})

def gate(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    for d in (-1,1):
        box(c,d*235-19,-330,38,330,berry,7,5)
        for j in range(6):rect(c,d*235-19,-48-44*j,38,16,cream)
        dot(c,d*235,-354,26,gold)
    box(c,-264,-337,528,96,ink,34,4)
    box(c,-253,-327,506,75,berry,28,3)
    label(c,'BELLWATER FAIR',0,-273,43,cream)
    for j in range(13):bulb(c,-216+36*j,-330,7,1)
    c.restore()

def lamp(c,x,y,s,p=1,fall=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(fall*1.49)
    line(c,[(0,0),(0,-498)],ink,20)
    line(c,[(-4,0),(-4,-488)],green,6)
    box(c,-26,-71,52,74,ink)
    poly(c,[(-41,-571),(41,-571),(26,-485),(-26,-485)],cream if p else '877589',6)
    poly(c,[(-60,-570),(0,-620),(60,-570)],ink)
    dot(c,0,-615,8,gold)
    if p:halo(c,0,-537,183,183,'ffb943',.83*p)
    c.restore()

def shop(c,x,y,w,tod,i):
    c.save();c.translate(x,y);c.scale(w/500,w/500)
    h=733+73*sin(i*7)
    house(c,0,-h,500,h,i,dark(tod))
    rect(c,0,-390,500,390,'624057' if dark(tod) else 'b55455')
    for u in (16,175,334):
        box(c,u,-296,147,283,ink,4)
        grad(c,u+9,-284,129,260,'e48755','ffe9a0')
        if u==175:
            box(c,u+7,-284,133,276,'4b3045',5,3)
            box(c,u+16,-269,115,156,'654e71',6,2)
            rect(c,u+69,-269,8,156,ink)
            rect(c,u+16,-195,115,8,ink)
            dot(c,u+116,-85,9,gold)
            continue
        if i%3!=1:
            grad(c,u+9,-284,129,260,*(['635482','342848'] if dark(tod) else ['55baba','376085']))
            for a in range(4):
                dot(c,u+21+34*a,-61,21,'287876')
                dot(c,u+21+34*a,-79+9*sin(a),11,berry if a%2 else gold)
            box(c,u+8,-52,131,46,'975049',7,2)
            patch(c,[(u+10,-192),(u+69,-245),(u+95,-245),(u+10,-160)],cream,.23)
            continue
        for b in (-155,-67):
            for a in range(3):
                oval(c,u+31+a*39,b-17,19,14,'c15b35',2)
                line(c,[(u+29+a*39,b-25),(u+34+a*39,b-18)],cream,3)
            rect(c,u,b,147,12,ink)
    for k in range(10):
        col=(green if i%2 else berry) if k%2 else cream
        patch(c,[(k*50,-391),(k*50+50,-391),(k*55+30,-305),(k*55-25,-305)],col)
        box(c,k*55-25,-311,55,49,col,16,2)
    c.restore()

def slope(x):return 927+.078*(x-1200)
@stage('street',dict(start=(285,1095),end=(2180,1095)),dict(high=(1200,550,1900),
       gate=(323,788,630),tower=(1260,542,1650),lake=(2025,922,750),bakery=(934,720,1100)),
       [zone(0,970,2400)])
def street(c,tod,v):
    night=dark(tod)
    if v in ('down','up'):
        sky(c,tod,508)
        if v=='down':
            N.sea(c,355,1350,tod,sun_x=1200)
            patch(c,[(1149,517),(1265,517),(1246,539),(1168,539)],berry)
            line(c,[(1200,514),(1200,412)],ink,5)
            patch(c,[(1194,420),(1194,506),(1148,506)],cream)
            for b in range(4):line(c,[(1140+b*10,545+b*7),(1256-b*8,545+b*7)],cream,3,.66)
        patch(c,[(0,1350),(0,795),(1060,610),(1340,610),(2400,795),(2400,1350)],'47506c' if night else 'd49075')
        for d in (-1,1):
            for j in range(7):
                s=1.48**j
                x=1200+d*(162+92*s)
                b=599+58*s
                shop(c,x-(142*s if d<0 else 0),b,142*s,tod,j)
                if j%2==0:lamp(c,x-d*18*s,b+5*s,.19*s,.6 if night else 0)
            for offset,col in [(0,ink),(9,cream)]:
                line(c,[(1200+d*(146-offset),610),(1200+d*(1030-offset),1350)],col,7)
        for j in range(10):
            u=1.36**j
            b=590+36*u
            patch(c,[(1200-3*u,b),(1200+3*u,b),(1200+4*u,b+7*u),(1200-4*u,b+7*u)],gold,.62)
        if v=='down':landmark(c,750,827,675)
        return
    if v in ('run','bakery','shore','bench'):
        sky(c,tod,725)
        if v in ('shore','bench'):N.sea(c,645,1350,tod,sun_x=1850)
        else:
            for i in range(4):shop(c,-252+i*962,928,950,tod,i)
        paving(c,tod)
        return
    sky(c,tod,755)
    N.sea(c,730,1350,tod,sun_x=1850)
    for i in range(12):
        x=149*i-40
        shop(c,x,slope(x)-7,153,tod,i-1)
    patch(c,[(0,slope(0)-10),(2020,slope(2020)-10),(2320,1350),(0,1350)],'47436a' if night else 'c98679')
    for b,col,w in [(0,cream,11),(15,ink,6),(177,cream,6)]:
        line(c,[(0,slope(0)+b),(2020+b,slope(2020+b)+b)],col,w)
    for x in range(30,2100,156):line(c,[(x,slope(x)+98),(x+72,slope(x+72)+98)],gold,8)
    for i in range(20):
        a=40+i*101
        patch(c,[(a,slope(a)+202),(a+96,slope(a+96)+202),(a+120,slope(a+120)+263),(a+24,slope(a+24)+263)],'636187' if night else 'e9a686')
    for i in range(5):
        x=2140+i*54
        line(c,[(x,1110),(x,1174)],ink,14)
    for i in range(9):
        x=2070+38*i
        box(c,x,1098,38,59,'be886e',2,3)
    gate(c,208,slope(208),.68)
    for j in range(5):rect(c,1090-13*j,868+17*j,320+26*j,17,'ba9093' if j%2 else cream)

def street_live(put,t,tod,v,roll=None,rot=None,damage=None,lamps=1,riders=True,minute=None,
                fall=None,sign=None,posts=1,tracks=0,**kw):
    after=v=='after'
    if minute is None:minute=-2 if tod=='sunrise' else 0 if after else -1
    damage=int(after) if damage is None else damage
    if isinstance(riders,dict):
        riders=dict(riders)
    else:
        riders=dict(crowd=bool(riders) and riders!='rosie',rosie=riders in (True,'rosie','all','full'))
    riders.update({k:kw[k] for k in ('rosie','swing','doors','door','hide_rosie','cabins') if k in kw})
    riders['t']=t
    def draw(c):
        if v in ('up','down'):
            if v=='up':
                line(c,[(1070,619),(1200,393),(1330,619)],ink,20)
                line(c,[(1070,619),(1200,393),(1330,619)],gold,8)
                wheel(c,1200,393,216,.07*t if rot is None else rot,damage,lamps,riders)
                gate(c,1200,630,.6)
            return
        near=v in ('run','bakery','shore','bench')
        if not near:landmark(c,1250,925,900,minute)
        if v not in ('shore','bench'):
            for i,x in enumerate([334,2110] if near else [479,713,1046,1522,1744,1930]):
                lamp(c,x,926 if near else slope(x),1.16 if near else .249,
                     int(tod not in ('day','sunrise'))*max(0,min(1,posts*(2 if near else 6)-i)),
                     (damage if fall is None else fall) if not i else 0)
            c.save();c.translate(1160 if near else 854,270 if near else slope(854)-170)
            k=1.52 if near else .37
            c.scale(k,k)
            f=damage if sign is None else sign
            c.translate(110*f,(402 if near else 437)*f);c.rotate(.19*f+1.12*sin(pi*f))
            box(c,-160,-36,320,82,ink,16,4)
            box(c,-153,-29,306,68,berry,12,2)
            label(c,'BAKERY',-32,24,50,cream)
            oval(c,105,5,36,20,gold,3)
            for j in (-1,0,1):line(c,[(96+j*15,-5),(105+j*15,8)],cream,4)
            c.restore()
        if not near and (after or tracks):
            for j in range(18):
                a=730+j*17
                patch(c,[(a,slope(a)+24+9*sin(j)),(a+12,slope(a)+42),(a-11,slope(a)+38)],(berry,gold,cream)[j%3])
        if tracks:
            for y in (0,24):
                line(c,[(350,1073+y if near else 950+y),(350+1600*tracks,1073+y if near else 950+y+125*tracks)],ink,10)
        if roll is not None:
            x=roll
            r=3750 if near else 449
            b=1095 if near else slope(x)+54
            oval(c,x,b,r*.26,11,ink,0,.45)
            wheel(c,x,b-r,r,(x-1380)/r if rot is None else rot,damage,lamps,riders)
    put(34,draw)
    if v=='bench':put(800,bench)
actions['ts_street']=street_live
for _v in ('side','after','high'):
    variant('ts_street',_v,dict(center=(1200,1010),left=(905,987),right=(1480,1032),
        gate=(208,932),bakery=(854,982),tower=(1250,1014),lake=(1940,1068)),
        [[(0,slope(0)+27),(2000,slope(2000)+27),(2000,slope(2000)+253),(0,slope(0)+253)]],
        R.Cam(-1800,94,1200),dict(medium=(1200,950,1300),close=(905,944,520)))
for _v in ('up','down'):
    variant('ts_street',_v,dict(center=(1200,1095),left=(910,1095),right=(1490,1095)),
        [[(1060,650),(1340,650),(2020,1345),(380,1345)]],cam)

def masonry(c,x,w,tod):
    night=dark(tod)
    rect(c,x,0,w,1350,'764965' if night else 'd27b5e')
    rng=Random(11)
    for j in range(16):
        for i in range(-1,int(w/198)+1):
            a=x+i*198+97*(j%2)
            l=max(x,a);r=min(x+w,a+198)
            if r-l>9:
                box(c,l,j*89,r-l-4,84,rng.choice(('91536a','a5646e','83516a') if night else ('e49571','efa97b','db8561')),8,0)
    for a in (x,x+w-83):
        rect(c,a,0,83,1350,'603b53')
        for j in range(11):box(c,a,j*138,80,134,'bd847a',5,2)

def stair(j):
    return 190+j*153,1300-j*64

@stage('tower',dict(step=(1200,960),door=(1200,840)),dict(low=(1200,535,1810),
       steps=(1200,904,1540),clock=(822,533,1515),ledge=(1640,812,1420)),
       [zone(0,1040,2400),zone(801,818,795,1030)],dict(steps=(1200,1095,.46),step=(912,1095,.46),ben=(1056,1095,.46),omar=(1344,1095,.46)))
def tower(c,tod,v):
    if v=='low':
        sky(c,tod,980)
        for d in (-1,1):
            for j in range(4):
                x=1200+d*(550+260*j)
                house(c,x-174,856-130*j,356,1090,j,dark(tod))
        patch(c,[(650,1280),(1750,1280),(1390,250),(1010,250)],'8d5365')
        patch(c,[(780,1280),(1500,1280),(1290,250),(1030,250)],'cf7862')
        poly(c,[(958,253),(1200,20),(1442,253)],green)
        dot(c,1200,27,15,gold)
        for j in range(3):
            w=60+14*j
            box(c,1200-w,674+j*164,w*2,134,ink,55,4)
            box(c,1212-w,685+j*164,w*2-24,110,gold,51,2)
        for y,w in ((236,250),(640,360),(1140,558)):
            box(c,1200-w,y,w*2,36,cream,8,5)
        paving(c,tod,1190)
        return
    if v in ('clock','ledge','face'):
        town(c,tod,1270)
        masonry(c,-100,1550,tod)
        rect(c,0,0,1450,67,ink)
        rect(c,0,67,1450,24,gold)
        if v=='ledge':
            box(c,967,354,454,974,'e6ab7c',208,6)
            box(c,1002,390,388,971,ink,183,5)
            for j in range(8):
                rect(c,1010,1076-j*53,360-j*35,14,'846076')
        for j in range(4):
            box(c,0,1095+j*65,1530-j*27,63,'e9ab84' if not j else '80556a',4,4)
        return
    if v in ('steps','inside','stairs'):
        masonry(c,-60,2530,tod)
        for x in (439,1284,2130):
            box(c,x-160,50,320,798,ink,159,9)
            box(c,x-132,75,264,747,'413c74',132,2)
            for j in range(17):dot(c,x+108*sin(j*4.36+x),178+j*34,3,cream)
            for j in range(3):rect(c,x-138,298+171*j,276,16,ink)
            rect(c,x-8,75,16,740,ink)
        for j in range(16):
            x,y=stair(j)
            rect(c,x-77,y,155,1350-y,'72425a')
            box(c,x-77,y,156,65,'a76668',1,3)
            box(c,x-85,y,166,19,'ffc593',5,2)
            if j%4==0:lamp(c,x-37,y,.44)
        return
    town(c,tod,916)
    masonry(c,463,1474,tod)
    for w,col in [(791,'e2a484'),(694,ink),(624,'503446')]:
        box(c,1200-w/2,50+(791-w)*.55,w,1172,col,w/2,8)
    for x in range(940,1510,80):line(c,[(x,346),(x,930)],ink,6)
    rect(c,894,342,613,36,ink)
    for x in (1075,1325):
        ring(c,x,572,28,gold,10)
        dot(c,x,544,12,cream)
    paving(c,tod,1028)
    for j in range(4):
        x=696-j*82;y=781+j*66
        box(c,x,y,2400-2*x,70,'916472',4,3)
        box(c,x-12,y,2424-2*x,21,'f2c098',5,2)

def tower_live(put,t,tod,v,minute=None,hour=0,lamps=1,door=0,rosie=None,riders=None,**kw):
    if v=='low':
        put(30,lambda c:clock(c,1200,456,182,hour*60+(minute or 0)))
        return
    if v in ('inside','stairs','steps'):
        def numbers(c):
            for j in range(15):
                x,y=stair(j)
                label(c,str(kw.get('first',186)+j),x,y+52,34,cream)
        put(27,numbers)
        return
    if v not in ('clock','ledge','face'):
        def lights(c):
            for j,x in enumerate((645,1755)):
                lamp(c,x,913,1.27,max(0,min(1,2*lamps-j)))
            flags=kw.get('flags',0)
            if flags:
                for a in (0,1900):
                    for i in range(6):
                        x=a+84*i
                        b=120+47*sin(pi*i/6)-240*(1-flags)
                        line(c,[(x,b),(x+84,120+47*sin(pi*(i+1)/6)-240*(1-flags))],ink,6)
                        patch(c,[(x,b),(x+71,b+4),(x+35+12*sin(t*4+i),b+102)],(berry,gold,green)[i%3])
        put(25,lights)
        return
    def face(c):
        c.save()
        if v=='ledge':c.rectangle(0,0,962,1350);c.clip()
        clock(c,530 if v=='ledge' else 743,575,417 if v=='ledge' else 493,hour*60+((-2 if tod in ('day','sunrise') else 0) if minute is None else minute))
        c.restore()
        if v=='ledge' or riders or rosie:
            c.save()
            c.rectangle(1450,0,950,1095)
            c.rectangle(1530,1095,870,255)
            c.clip()
            ride(lambda z,fn:fn(c),t,tod,'top',rot=0,lamps=lamps,door=door,rosie=rosie,
                 riders=riders if riders is not None else 'rosie',x=1960,y=5374,r=5550,swing=0)
            c.restore()
    put(30,face)
actions['ts_tower']=tower_live
for _v in ('inside','stairs','steps'):
    variant('ts_tower',_v,dict(center=stair(7),left=stair(4),right=stair(10),
            **{f's{i}':stair(i) for i in range(15)}),
            [zone(x-77,y-7,154,y+7) for x,y in map(stair,range(15))],R.Cam(-5000,23.2,1200))
for _v in ('face','clock','ledge'):
    variant('ts_tower',_v,dict(center=(1130,1095),left=(910,1095),right=(1400,1095),edge=(1490,1095)),
            [zone(0,1080,1530,1110)],cam)

variant('ts_tower','low',dict(center=(1200,1270),left=(724,1270),right=(1676,1270)),
        [zone(0,1210,2400)],R.Cam(470,3.2,1200),dict(clock=(1200,458,780),low=(1200,675,2400)))

for _key in ('ts_street','ts_wheel'):
    variant(_key,'bench',dict(center=(1200,1220),left=(574,1095),right=(1840,1095)),
            [zone(10,1120,2380),zone(10,949,740,1125),zone(1620,949,770,1125)],cam,
            seats=dict(ben=(1040,1095,.46),omar=(1340,1095,.46),steps=(1200,1095,.46)))
