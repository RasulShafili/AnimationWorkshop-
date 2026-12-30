"""Little Kettle. Import once, then live(scene, **options) on each frame."""
from math import sin, cos, pi, atan2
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
    key='we_'+name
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
def dark(tod):return tod in ('night','storm','red')
def sky(c,tod,h=900):
    top,bot=dict(day=('48beec','fff6d5'),sunrise=('ef9eb1','ffedbf'),gold=('639fde','ffd676'),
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

from la_core import tree_round
import la_props as P

def light(c,tod,v):
    if dark(tod): rect(c,0,0,2400,1350,'17184c',.47)
    elif tod=='dusk': rect(c,0,0,2400,1350,'b54158',.21)
    elif tod=='sunrise': rect(c,0,0,2400,1350,'ffb9cc',.18)
    elif v in ('mist','fog','rescue'): rect(c,0,0,2400,1350,'e6f7ff',.38)
    elif v in ('gold','festival','sun','break'): 
        N.rays(c,1850,202,'day',length=2500,a=.19)
        rect(c,0,0,2400,1350,'ffae36',.13)

def flags(c,x,y,w,t):
    pts=[(x+w*i/24,y+75*sin(pi*i/24)) for i in range(25)]
    line(c,pts,ink,4)
    for i,(a,b) in enumerate(pts[:-1:2]):
        poly(c,[(a,b),(a+w/24,pts[2*i+1][1]),(a+w/50+14*sin(t*3+i),b+59)],(berry,gold,green,cream)[i%4],2)

def pulley(c,x,y,r,turn=0,split=0):
    c.save();c.translate(x,y);c.rotate(turn)
    for d in (-1,1):
        c.save();c.translate(d*split*r*.32,split*r*(d+1)*.36)
        c.rectangle(min(0,d*r*1.2),-r*1.2,1.2*r,2.4*r);c.clip()
        for f,col in [(1,ink),(.91,'8aa4a9'),(.77,ink),(.67,'4f6372')]:dot(c,0,0,r*f,col)
        for j in range(8):
            c.rotate(pi/4)
            line(c,[(0,0),(0,r*.8)],gold,r*.11)
        dot(c,0,0,r*.32,ink);dot(c,0,0,r*.18,cream)
        c.restore()
    c.restore()

def rope(c,pts,w=16):
    if w>=12:
        from we_things import rope as braid
        return braid(c,pts,w,steel=True)
    for col,l in [(ink,w+5),('ae633b',w),('ffda89',w*.46)]:line(c,pts,col,l)

def lift(step,k):
    """Match we_things.pull in metres using its cumulative beat count."""
    n=int(step)
    u=step-n
    return (n+u*u*(3-2*u))*52*200*k/K.PPM

DECK=361          # cabin floor level with the station deck in the wide valley
REST=610          # the loaded cabin hangs straight below the roller
def climb(step,total=6,start=1180):
    """Cabin floor y in the wide valley. Same easing as lift, fog to deck in total strokes."""
    n=int(step);u=step-n
    return start-(start-DECK)*min(1,(n+u*u*(3-2*u))/total)

def drop(p,end=1180):
    """Wide valley fall, p 0..1: two floors down, cable catches, swing in under the roller. Returns x, floor y, tilt."""
    p=max(0,min(1,p));h=.068*625
    if p<.3:return 1200,303+h+190*(p/.3)**2,0
    q=(p-.3)/.7;e=q*q*(3-2*q)
    x0,y0=1200-576,303+190-329
    a0=atan2(x0,y0);l0=(x0*x0+y0*y0)**.5
    a1=atan2(REST-576,end-h-329);l1=((REST-576)**2+(end-h-329)**2)**.5
    a=a1+(a0-a1)*(1-e)**1.6+.09*e*(1-q)*sin(11*q)**2
    l=l0+(l1-l0)*e
    return 576+l*sin(a),329+l*cos(a)+h,.34*sin(11*q)*(1-q)

def steps(i):return (1110-92*i,900+48*i)

def dock(c,tod):
    sky(c,tod,896)
    for i in range(8):house(c,i*185,670+55*sin(i),185,440,i,dark(tod))
    # The gorge opens to the right of the platform
    for j,col in enumerate(('9fb0c6','7b97a9','56808a')):
        patch(c,[(1470,1350)]+[(1470+i*78,640+j*130+70*sin(i*1.7+j)+34*cos(3*i)) for i in range(13)]+[(2400,1350)],col)
    rect(c,0,0,2400,1350,'f5f6ff',.32)
    paving(c,tod,1085)
    c.save();c.rectangle(1480,560,920,790);c.clip()
    rect(c,1480,1085,920,265,'56808a')
    for j in range(4):N.cumulus(c,1500+j*300,1330+40*sin(2*j),760,330,'day',j+3,.86)
    c.restore()
    poly(c,[(1480,1140),(1530,1140),(1512,1230),(1524,1350),(1480,1350)],'855869',4)
    for i in range(5):
        x,y=steps(i)
        box(c,x-46,y,1526-x,1140-y,'9b5e53',3,4)
        box(c,x-52,y,1532-x,20,cream,4,3)
        line(c,[(x,y),(x,y-178)],green,16)
    line(c,[(742,914),(1110,722),(1350,722)],green,18)
    for a,b in [((1390,900),(1390,90)),((1390,420),(1700,90)),((1360,90),(1960,90))]:
        line(c,[a,b],ink,46);line(c,[a,b],green,32)
    for x in range(1410,1950,55):dot(c,x,90,6,gold)
    light(c,tod,'wet')

@stage('square',dict(door=(1262,959),handle=(1394,959),stage=(565,852),lip=(2110,981),
    band=(350,852),speaker=(740,852)),dict(door=(1470,714,1080),stage=(595,600,1180),
    low=(1200,1010,1150),high=(1200,630,2240),tower=(750,420,1480),roller=(2110,815,564),
    dock=(1610,653,1570),pull=(1478,543,430)),[zone(30,955,2340),zone(128,845,868,858)],
    dict(chair=(346,852,.30)))
def square(c,tod,v):
    if v=='dock':return dock(c,tod)
    town(c,'gold' if v=='festival' and tod=='day' else tod,810)
    paving(c,tod,888)
    for i,x in enumerate([0,368,1950,2360]):
        tree_round(c,x,895,1.65+i*.11,i,('c54c39','ffb02d','ec712e'))
    landmark(c,772,870,826,12)
    # Station, glazed side lights, copper roof
    box(c,1070,369,822,588,'f5b872',8,6)
    for y in range(406,950,44):line(c,[(1075,y),(1887,y)],'b96b45',3)
    for x in (1090,1735):
        box(c,x,495,130,369,cream,50,6)
        box(c,x+13,510,104,341,'438892',40,4)
        for y in range(600,840,76):rect(c,x+13,y,104,8,cream)
        rect(c,x+62,510,7,341,cream)
        N.bush(c,x+64,945,1.1,118,seed=x,flowers=(gold,cream))
    poly(c,[(997,394),(1160,209),(1810,209),(1960,394)],green,7)
    for i in range(10):line(c,[(1160+i*72,215),(1010+i*103,390)],ink,4,.35)
    box(c,1020,376,915,33,cream,6,5)
    box(c,1255,244,445,78,ink,18,4)
    label(c,'LITTLE KETTLE',1477,300,46,cream)
    box(c,1238,431,480,529,cream,12,6)
    box(c,1255,444,446,510,ink,6,3)
    for j in range(6):rect(c,1260,777+j*28,435,7,'80624f')
    # Stage and lamps
    for x in (106,1015):
        box(c,x-13,367,26,502,ink,6,3)
        box(c,x-46,356,92,59,ink,16,4)
    box(c,61,817,1001,141,berry,9,6)
    for x in range(80,1040,51):rect(c,x,854,14,98,'862f4c')
    box(c,45,834,1034,32,'ffb963',6,5)
    with cam.on():P.chair(c,*cam.world(346,852),col='cb7457',wd=.62)
    for x in range(1930,2400,115):box(c,x,648,14,297,green)
    line(c,[(1910,650),(2400,650)],green,19)
    for i in range(65):
        x=(i*487)%2400;y=977+(i*127)%365
        if v=='wet':oval(c,x,y,53,5,'fff3cd',0,.48)
        oval(c,x,y,10+i%9,5,('cb5332','ffa333',gold)[i%3],0)
    light(c,tod,v)

variant('we_square','dock',dict(center=(1240,900),left=(510,1160),right=(1370,900),
    **{'step'+str(i):steps(i) for i in range(5)}),[zone(30,1100,655),zone(1080,895,390,907)]+
    [zone(x-43,y-5,86,y+6) for x,y in map(steps,range(5))],cam)

def square_live(put,t,tod,v,door=0,minute=8,height=0,swing=0,riders=True,doors=0,
                cable=None,end=-20,turn=0,lamps=None,balloon=None,shrink=0,shadow=None,**kw):
    def draw(c,shadow=shadow):
        if v=='dock':
            rope(c,[(1290 if doors or cable is False else end,790),(1290,790),(1350,730),(1350,50),(1900,50),(1940,90),(1940,300-height)])
            for x,y in ((1290,730),(1390,90),(1900,90)):pulley(c,x,y,60 if y==730 else 40,turn)
            cabin(c,1940,900,.96,height,swing,dict(_opts(riders),doors=doors,t=t))
            return
        clock(c,1478,384,61,minute)
        import we_things as props
        for x in (1260,1600):
            box(c,x,451,94,498,green,4,4)
            box(c,x+11,469,72,293,'82cacc',6,3)
            for y in (565,667):rect(c,x+10,y,74,6,cream)
        if door is not None:
            c.save();c.translate(1594,950);c.transform(_matrix(door))
            props.door(c,-116,0,.93)
            c.restore()
        show=dark(tod) or tod=='dusk' or v in ('mist','rescue','sun','fog','break')
        if (show if balloon is None else balloon):
            line(c,[(772,239),(499,368)],'d9b98a' if dark(tod) else ink,6)
            props.balloon(c,499,368,.31,shrink,t)
        if shadow is None:shadow=.34*(1-shrink) if v!='festival' and tod=='night' and balloon is not False else 0
        if shadow:oval(c,520,868,390,46,'101a5c',0,shadow)
        if v in ('festival','mist','rescue','sun','fog','break') or dark(tod):flags(c,106,372,909,t)
        for x in (106,1015):
            on=dark(tod) if lamps is None else lamps
            oval(c,x,405,35,12,cream if on else gold)
            if on:
                patch(c,[(x-29,404),(x+29,404),(x+362,875),(x-220,875)],cream,.16)
                halo(c,x,413,171,171,gold,.67+.06*sin(t*5))
        box(c,2170,786,103,188,ink,12,4)
        loaded=v in ('rescue','sun','break','fog') if cable is None else cable
        if loaded:
            rope(c,[(end,755),(2220,755),(2290,825),(2290,1380)])
        pulley(c,2220,825,70,turn)
    put(3,draw)
actions['we_square']=square_live

def _matrix(door):
    from la_core import cairo
    return cairo.Matrix(max(.025,cos(door*pi*.49)),-.19*sin(door*pi*.49),0,1,0,0)
def _opts(riders):
    return riders if isinstance(riders,dict) else dict(show=bool(riders))

def cabin(c,x,y,k,height=0,swing=0,riders=True):
    """x,y is the unloaded floor centre. Positive height raises it in plate pixels."""
    o=_opts(riders)
    c.save();c.translate(x,y-height-625*k);c.rotate(swing);c.scale(k,k);c.translate(0,625)
    line(c,[(-239,-493),(0,-625),(239,-493)],ink,29)
    for a in (-177,177):line(c,[(a,-489),(0,-606)],'819795',13)
    dot(c,0,-625,30,ink);dot(c,0,-625,16,gold)
    box(c,-479,-515,958,539,'a52439',66,8)
    box(c,-467,-504,934,505,'ee3941',58,4)
    box(c,-441,-454,882,443,'293445',32,8)
    box(c,-427,-440,854,374,'83bbc3',24,0)
    rect(c,-429,-106,858,102,ink)
    for a in range(-350,390,140):
        line(c,[(a,-434),(a,-365)],ink,6)
        box(c,a-22,-373,44,32,gold,12,4)
    c.save();c.rectangle(-434,-448,868,448);c.clip()
    if o.get('show',True):
        from we_people import person
        t=o.get('t',0)
        if o.get('crowd',True):
            if k>.3:
                for j,a in enumerate((-398,-262,-212,-112,6,122,228,296,402)):
                    extra='TOWN'+str((2,6,12,8,11,3,7,13,15)[j])
                    person(c,extra,a,-78+9*(j%2),t+.37*j,1 if j%2 else -1,372/K.height(extra,1),
                           no_shadow=True,_mq_air=True)
                rect(c,-434,-448,868,448,'6fa3b0',.26)
            for j,a in enumerate((-361,-159,-65,74,169,356)):
                extra='TOWN'+str((0,5,4,1,14,9)[j])
                person(c,extra,a,-45,t,1 if j<3 else -1,365/K.height(extra,1),
                       no_shadow=True,_mq_air=True,**(dict(emo="scared",mouth=.72+.22*sin(t*9+j)) if o.get("alarm") else {}))
        for who,a in [('ROSIE',-119),('PIP',109)]:
            p=o.get(who.lower(),{})
            if p is not False:
                pose=dict(_mq_air=True,no_shadow=True)
                if who=='PIP':pose.update(motion_yaw=-1.08)
                person(c,who,a,0,t,1 if a<0 else -1,p.get('size') or 200/K.M(1),**dict(pose,**{q:v for q,v in p.items() if q!='size'}))
    c.restore()
    opening=o.get('doors',0)
    for d in (-1,1):
        c.save();c.rectangle(-465,-476,930,479);c.clip()
        c.translate(d*opening*236,0)
        x=-467 if d<0 else 0
        for a in (x,x+236,x+460):box(c,a-7,-475,14,470,'cc2737',5,3)
        box(c,x,-104,467,102,'e93240',9,4)
        rect(c,x,-88,467,18,cream)
        for a in (x+30,x+271):
            patch(c,[(a,-435),(a+70,-435),(a,-265)],cream,.17)
        c.restore()
    box(c,-482,-523,964,56,'fe5a47',25,7)
    line(c,[(-446,-510),(441,-510)],'ffbc86',7)
    for a in (-409,409):
        dot(c,a,-39,23,ink);dot(c,a,-39,15,gold)
    box(c,-462,0,924,24,ink,9,4)
    c.restore()

def gorge(c,tod,v):
    sky(c,'gold' if v=='sun' else tod,815)
    for j,col in enumerate(('788aaa','4f7485','285969')):
        pts=[(i*60,292+j*124+420*sin(i*pi/40)+48*sin(i*1.4+j)+28*cos(4*i)) for i in range(41)]
        patch(c,pts+[(2400,1350),(0,1350)],col)
        for i,(x,y) in enumerate(pts):
            patch(c,[(x,y),(x-140,y+310),(x+61,y+128)],ink,.14)
        rect(c,0,0,2400,1350,'fff4de',.14)
    for d in (0,1):
        c.save()
        if d:c.translate(2400,0);c.scale(-1,1)
        poly(c,[(0,350),(550,350),(515,690),(405,904),(385,1200),(240,1350),(0,1350)],'544259',4)
        for i in range(10):
            x=55*i
            patch(c,[(x,370),(x+55,370),(x-64,756+220*sin(i)),(x-115,920)],['9f6871','855869','c1806c'][i%3])
        for i in range(9):
            house(c,i*61,218+48*sin(i+d),75,161,i+2*d,dark(tod))
        landmark(c,310,361,286,8)
        for i in range(11):tree_round(c,45*i,373,.25+.06*sin(i*5),i,('c85031','ffb72d','ec762e'))
        box(c,-15,359,580,21,ink,4,2)
        box(c,471,300,82,331,cream,5,4)
        for i in range(6):box(c,482,318+i*52,58,31,green,4,3)
        line(c,[(535,361),(535,151)],ink,9)
        poly(c,[(535,151),(675,182),(535,217)],berry if d else gold,4)
        c.restore()
    rect(c,0,1230,2400,120,"ecf5fc")
    for j in range(8):
        N.cumulus(c,j*382,1280+87*sin(j),850,420,'day',j,.6)
    light(c,tod,v)

@stage('valley',dict(rosie=(954,1135),pip=(1426,1135)),dict(low=(1200,481,1690),
    high=(1200,739,2130),wheel=(549,318,385),inside=(1200,660,2240),
    cabin=(1200,792,1100),rescue=(830,765,1300),deck=(760,420,760)),[zone(315,1060,1770,170)])
def valley(c,tod,v):
    gorge(c,tod,v)
    if v=='inside':
        rect(c,0,0,2400,1350,'d4f7ff',.3)
        for x in (70,2070):box(c,x,-20,260,1240,'c52840',27,8)
        box(c,-10,-30,2420,198,'fc5041',30,9)
        for x in range(420,2070,260):
            line(c,[(x,149),(x,280)],ink,14)
            box(c,x-55,248,110,71,gold,21,7)
        rect(c,0,920,2400,430,ink)
        grad(c,0,999,2400,351,'9b756a','503748')
        for y in range(1010,1350,58):line(c,[(0,y),(2400,y)],ink,5,.45)
        for x in (25,1970):
            box(c,x,796,405,312,'752d45',18,6)
            box(c,x,976,405,46,'d76346',19,6)
        line(c,[(300,862),(2100,862)],gold,22)

variant('we_valley','inside',dict(center=(1200,1135),left=(954,1135),right=(1426,1135),
    rosie=(954,1135),pip=(1426,1135)),[zone(444,1050,1512,229)],R.Cam(470,1.45,1200),
    seats=dict(bench=(230,1108,.30),right=(2170,1108,.30)))

def close_cable(c,x,y,p):
    # Keep the strand legible through the tracking zoom. The bowed span
    # straightens as the rescue line takes the weight at p=.30.
    w=12/c.user_to_device_distance(1,0)[0]
    sag=6+17*max(0,1-p/.30)**2
    span=[]
    for i in range(201):
        u=i/200
        span.append((550+(x-550)*u,303+(y-303)*u+4*sag*u*(1-u)))
    for color,width,dy in [(ink,1,0),('536374',.60,0),('b6c9cd',.15,-.19)]:
        line(c,[(a,b+dy*w) for a,b in span],color,w*width)
    # Short severed drive-line stub flicks up, then falls beside the car.
    tip=[]
    for i in range(61):
        u=i/60
        tip.append((x+74*u-10*u**3,y+u*(12*sin(19*p)-9)+u**3*(44+11*sin(23*p))))
    line(c,tip,ink,w*.85)
    line(c,tip,'697d88',w*.32)
    a,b=tip[-1]
    for j in (-1,0,1):
        line(c,[(a,b),(a+2+j*2,b+4),(a+4+j*4,b+8-j*j*2)],ink,w*.23)
    pulley(c,x,y,4.4,turn=p*6)

def valley_live(put,t,tod,v,height=0,swing=0,riders=True,x=None,y=None,k=None,
                split=None,turn=0,fog=None,doors=0,**kw):
    if kw.get('climb') is not None:y=climb(kw['climb'])
    if kw.get('drop') is not None:x,y,swing=drop(kw['drop'])
    if split is None:split=float(v in ('break','fog','rescue','sun'))
    if v=='inside':
        if _opts(riders).get('crowd',bool(riders)):
            def background(c):
                from we_people import person
                for j,x0 in enumerate((494,727,1290,1682,1906)):
                    person(c,'TOWN'+str((1,5,11,8,9)[j]),x0,1032,t,1 if j<3 else -1,1.41)
            put(3,background)
        return
    def draw(c):
        wide=v in ('wide','mist','fog','sun','rescue','break','travel')
        scale=k if k is not None else (.068 if wide else 1.35 if v=='low' else .92)
        a=(REST if v in ('rescue','sun','fog') else 1200) if x is None else x
        floors=dict(sun=815,rescue=1000)
        if wide and not split:floors[v]=303+625*scale     # wheel whole: the cabin rides on the drive line
        b=floors.get(v,1180 if wide else 1120) if y is None else y
        hook=b-height-scale*625
        if wide:
            # The red drive wheel fails independently of the rescue sheave.
            line(c,[(550,305),(550,247)],ink,13)
            pulley(c,550,250,34,turn,split)
            if not split:line(c,[(550,250),(a,hook),(1850,303)],ink,6)
            else:
                for s,d in ((550,1),(1850,-1)):line(c,[(s,250 if d==1 else 303),(s+d*235,338),(s+d*343,559)],ink,6)
            if kw.get("close_cable"):
                close_cable(c,a,hook,kw["drop"])
            else:
                rope(c,[(0,303),(550,303),(a,hook)],6)
            if not split:dot(c,a,hook,7,ink)
            pulley(c,550,329,26,turn)
            pulley(c,1850,329,26,-turn)
        else:
            rope(c,[(a,-30),(a,hook)])
            if v=='low':
                for d in (-1,1):
                    line(c,[(a+d*1500,hook-91),(a+d*(80+300*split),hook-91+223*split)],ink,19)
                pulley(c,a,hook-91,80,turn,split)
        if v=='low':
            c.save();c.translate(a,hook);c.rotate(swing);c.scale(scale,scale)
            poly(c,[(-454,640),(454,640),(378,699),(-378,699)],'712941',6)
            for u in range(-360,361,120):line(c,[(u,642),(.84*u,696)],ink,11)
            c.restore()
        cabin(c,a,b,scale,height,swing,dict(_opts(riders),t=t,doors=doors))
        haze=fog if fog is not None else (1158 if v in ('fog','mist','rescue') else None)
        if haze is not None:
            for j in range(6):N.cumulus(c,j*480+43*sin(t+j),haze+240,920,275,'day',j,.79)
    put(3,draw)
actions['we_valley']=valley_live
