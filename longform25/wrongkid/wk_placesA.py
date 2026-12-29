"""Snowford. Import before resolving stages, queue live(scene) once."""
from math import sin,cos,pi
from filmkit.lib import SL,M,A
import la_props as P
from la_core import box,rect,line,poly,halo,oval,grad,label
from gatekit import Gate
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,ice,white,red,gold,teal='223550','bae1f7','f7fdff','e94b46','ffbc45','127780'
cam=R.Cam(415,2.6,1120)
sets={}
views={}
def stage(name,points,seat,**shots):
    key='wk_'+name
    def register(fn):
        sets[key]=fn
        views[key]=dict(wide=(1200,675,2400),medium=(1200,797,1430),
                        close=(1200,765,730),low=(1200,1030,1100),**shots)
        zones=[(20,945,2380,1320)]
        if name=='rink': zones.extend([(1000,460,1400,825),(495,824,1905,945),(120,865,340,945),(2060,865,2280,945)])
        floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
        R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},floors,[],
                   {'bench':(*cam.world(*seat),'front',.30)},framings=views[key])
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info=name)
        def draw(L,o):
            fn(L.ctx['mid'],o['tod'],o['variant'])
        return fn
    return register

def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**opts)

def patch(c,p,col,a=1):
    poly(c,p,col,0,a,False)

def dot(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)

def bench(c,x,y,w=1.45):
    with cam.on(): P.bench(c,*cam.world(x,y),w,'d97648',ink)

def door(c,x,y,w,h,opening=1,out=False):
    g=Gate(x-w/2,x+w/2,y,y-h,post_w=w*.064,post_over=8,eye_y=y-h*.34)
    grad(c,x-w/2,y-h,w,h,'497293' if out else '112454',ice if out else '6397d1')
    g.floor_strip(c,ice if out else white,h=h*.14)
    g.posts(c,ink,lintel=True)
    if opening is not None:
        g.leaf(c,opening*pi*.59,teal,planks=1,brace=False)
        a,b,d,e=g.leaf_quad(opening*pi*.59)
        def uv(u,v):
            return tuple((1-u)*((1-v)*a[i]+v*e[i])+u*((1-v)*b[i]+v*d[i]) for i in (0,1))
        patch(c,[uv(u,v) for u,v in ((.14,.095),(.86,.095),(.86,.39),(.14,.39))],ink)
        patch(c,[uv(u,v) for u,v in ((.17,.12),(.83,.12),(.83,.36),(.17,.36))],ice)
        line(c,[uv(.71,.56),uv(.88,.56)],gold,10)
    box(c,x-55,y-h-61,110,43,'09815e',6,3)
    label(c,'EXIT',x,y-h-29,31,white)

def snow(c,t,n=100,top=0):
    for i in range(n):
        x=(i*137.3+55*sin(i+t*2)+t*70)%2400
        y=top+(i*233+t*(80+i%7*23))%(1350-top)
        dot(c,x,y,2+i%5,white,.72)

def drift(c,x,y,w,h):
    oval(c,x,y,w,h,'9ec5ee',0)
    oval(c,x,y-h*.1,w,h,white,0)
    for j in range(-4,5):
        oval(c,x+j*w*.19,y-h*(.94-j*j*.03),w*.19,h*(.21+.1*sin(j*5)),white,0)

def sky(c,tod):
    dark=tod in ('night','dusk')
    grad(c,0,0,2400,1350,*({'night':('101940','5496d4'),'dusk':('515197','ffa677'),
        'storm':('627a96','c9e5f5')}.get(tod,('299dea','d6faff'))))
    halo(c,1835,149,330,330,ice if dark else 'fff0ae',.6)
    dot(c,1835,149,77,white)
    for i in range(62):
        if dark: dot(c,i*277%2400,i*163%510,1+i%3,white,.7)
    for i in range(7):
        x=i*453-146
        y=284+116*sin(34*i)
        patch(c,[(x-577,850),(x,y),(x+640,850)],'3d648c' if dark else '72b1d5')
        patch(c,[(x-191,y+187),(x,y),(x+190,y+168),(x+40,y+103),(x+12,y+151),(x-72,y+109)],ice)
    for i in range(47):
        x=i*54
        for j in range(3):
            y=457+89*sin(i*42)+j*77
            patch(c,[(x-85,y+195),(x,y),(x+85,y+195)],'234563' if dark else '277a87')
            patch(c,[(x-59,y+151),(x,y),(x+15,y+77)],ice)

def ground(c,y,dark):
    grad(c,0,y,2400,1350-y,ice if dark else white,'82afe0' if dark else ice)
    for j in range(60):
        oval(c,j*207%2400,y+(j*123+j*j*17)%(1350-y),14+j%8*9,4+j%3,white,0,.55,False)

def seats(c,x,y,n,w):
    for j in range(n):
        a=x+j*w
        box(c,a,y-w*.85,w*.93,w*.87,('b63443','e05044','d04539')[j%3],w*.15,3)
        line(c,[(a+9,y-w*.68),(a+w*.7,y-w*.68)],'ff9480',4)
        box(c,a,y,w*.95,w*.22,'f3774a',5,3)

def hundred(u):
    """Feet y after a fraction of 60 metres from far door toward hero."""
    return 415+2912/(2912/685+60*(1-u))

def lengthwise(c):
    grad(c,0,0,2400,1350,'152640','557caa')
    box(c,940,248,520,216,'4377a1',2,4)
    for i in range(11):
        rect(c,953+45*i,323,38,61,ice)
    label(c,'SNOWFORD ICE',1200,414,25,white)
    c.save(); c.translate(1200,461); c.scale(.125,.125)
    door(c,0,0,247,364); c.restore()
    grad(c,0,462,2400,888,'77b5e0','edffff')
    for flip in (False,True):
        c.save()
        if flip: c.translate(2400,0); c.scale(-1,1)
        for i in range(26):
            a=1000-i*40
            y=415+(1200-a)*.24
            patch(c,[(a,y),(a+32,y-8),(a-228,1350),(a-373,1350)],white,.09)
        patch(c,[(1000,461),(0,700),(0,0),(1000,0)],'253754')
        for j in range(20):
            x=1000-j*52
            line(c,[(x,0),(x,430)],'43668b',8)
            rect(c,x-41,189,31,170,ice)
        for j in range(4):
            for i in range(25):
                k=1.077**i
                seats(c,1200-220*k,415+(21-21*j)*k,1,17*k)
        for m,col in ((46,gold),(41,white),(19,red)):
            patch(c,[(1000,415+m),(0,415+6*m),(0,415+6*(m-5 if m!=41 else 19)),(1000,415+(m-5 if m!=41 else 19))],col)
        for j in range(10):
            x=1200-200*1.21**j
            line(c,[(x,415+(1200-x)*.10),(x,415+(1200-x)*.21)],'478aab',3)
        line(c,[(1160,462),(416,1350)],'548cce',12,.72)
        c.restore()
    for u in (.15,.61,.86,.97):
        y=hundred(u)
        w=(y-415)*4.25
        line(c,[(1200-w,y),(1200+w,y)],red if u==.61 else '3279bd',w*.016,.6)
    for j in range(87):
        x=j*127%2400; y=701+j*189%658
        line(c,[(x,y),(x+32+j%75,y-17+j%31)],white,4,.58)

@stage('rink',dict(hero=(1200,1100),friend=(840,1100),left=(410,1100),right=(1930,1100),
    far=(1200,461),back=(1200,825),frontL=(965,825),frontR=(1435,825),run=(220,1150),slide=(2170,1150)),
    (220,895),whole=(1200,675,2400),beam=(1200,540,1560),rows=(570,663,1140),back=(1200,624,905),
    front=(1200,631,1300),slide=(1720,990,1360),high=(1200,457,1620))
def rink(c,tod,v):
    if v=='whole': return lengthwise(c)
    sky(c,tod)
    side=v in ('side','slide')
    grad(c,0,329,2400,530,'223659','547fac')
    for i in range(16):
        x=i*150
        box(c,x+6,347,137,151,'7ec9e8',5,6)
        line(c,[(x+12,440),(x+85,355)],ice,19,.65)
        rect(c,x+65,345,10,154,ink)
    rect(c,0,500,2400,25,red)
    ground(c,825,True)
    grad(c,0,825,2400,525,'85c1ea','e3fcff')
    for i in range(27):
        x=i*96
        patch(c,[(x,825),(x+52,825),(x*1.5-532,1350),(x*1.5-600,1350)],white,.13)
    for x in (0,2400):
        line(c,[(1200+(x-1200)*.32,825),(x,1350)],'4079be',18,.63)
    for r in (386,352,70):
        oval(c,1200,1110,r,r*.29,ice,0,1,False)
        c.save(); c.translate(1200,1110); c.scale(1,.29)
        c.arc(0,0,r,0,2*pi); c.set_source_rgba(.8,.16,.23,.7); c.set_line_width(11); c.stroke(); c.restore()
    line(c,[(0,1110),(2400,1110)],red,13,.59)
    for i in range(55):
        x=i*191%2400; y=865+i*173%481
        line(c,[(x,y),(x+94,y-28+i%8*6)],white,3,.55)
    for mirror in (False,True):
        c.save()
        if mirror: c.translate(2400,0); c.scale(-1,1)
        for j in range(4):
            seats(c,0,558+55*j,6+j,82)
        box(c,-10,735,770,91,white,3,5)
        rect(c,0,745,760,11,red)
        rect(c,0,806,760,19,gold)
        for i in range(5): rect(c,i*152,756,4,50,ice)
        c.restore()
    bench(c,220,895)
    if not side: bench(c,2180,895)
    if side:
        seats(c,758,700,11,82)
        box(c,755,735,890,91,white,3,4)
        label(c,'SNOWFORD ICE',1200,800,56,teal)
    for x in (446,1954):
        patch(c,[(x-78,315),(x+78,315),(x+78,522),(x,580),(x-78,522)],teal)
        patch(c,[(x+r*sin(i*pi/5),441-r*cos(i*pi/5)) for i,r in enumerate([55,24]*5)],white)

# The underside between x=950 and 1450 is flat for two hand contacts.
def beam_y(state=0,contact=650,throw=0,fall=0):
    if fall:
        p=min(1,9*fall)**2
        return (contact-264*(1-min(1,fall*2)))*(1-p)+1100*p
    return (1-state)*209+state*contact-264*throw

def roof(c,state=0,t=0,*,contact=650,throw=0,fall=0,crack=0,swing=.04,side=False):
    """state is deflection 0..1. throw and fall are separate 0..1 controls."""
    c.save()
    if not side:
        # One continuous ceiling, torn away bay by bay towards the far exit.
        edge=378-310*fall
        grad(c,0,0,2400,edge,'142341','507da2')
        for x in range(-400,2900,200):
            line(c,[(x,0),(1200+(x-1200)*.22,edge)],'92c6da',7,.36)
    for i in reversed(range(8)):
        p=max(0,min(1,fall*9-i*1.12))**2
        if side:
            x=i*310-12
            y=beam_y(state,contact,throw,p)
            if fall: y=(contact-264)*(1-p)+1100*p
            rect(c,x,y-1100,311,1080,'294867')
            for j in range(2):
                line(c,[(x+j*155,y-520),(x+155+j*155,y-90)],'547493',20)
            box(c,x,y-90,311,90,'456682',6,6)
            rect(c,x,y-81,311,11,ice)
            if p>.86: drift(c,x+155,y-50,209,113)
            continue
        k=1/(1+i*.47)
        floor=415+685*k
        y=415+(beam_y(state,contact,throw,0)-415)*k
        if fall: y=415+(contact-264*(1-min(1,fall*2))-415)*k
        y+=(floor-y)*p
        sag=123*state*k
        def curve(d):
            return [(x,y+d+sag*max(0,(abs(x-1200)-250)/950)**1.5) for x in range(0,2401,50)]
        h=115*k
        if i==0 and not fall:
            c.save()
            c.move_to(0,0)
            for point in curve(-h): c.line_to(*point)
            c.line_to(2400,0); c.close_path(); c.clip()
            c.push_group()
            grad(c,0,0,2400,530,'0e173c','426b9d')
            for j in range(89): dot(c,(j*457+j*j*157)%2400,(j*271+j*j*19)%520,2+j%3,white,.7)
            halo(c,1850,141,260,242,ice,.65)
            dot(c,1850,141,77,white)
            for x in (0,2230):
                patch(c,[(x,0),(x+187,0),(x+217,185),(x+118,132),(x+101,247),(x,190)],ink)
            c.pop_group_to_source(); c.paint_with_alpha(state); c.restore()
        if p or (not i and state):
            patch(c,curve(-h)+curve(-h-231*k)[::-1],ice)
            for x,b in curve(-h-210*k)[::2]:
                oval(c,x,b,76,37*k,white,0)
        patch(c,curve(0)+curve(-h)[::-1],'3b6587')
        for d,col,w in [(0,ink,12),(-h,ink,13),(-h+11*k,'aadbee',8),(-15*k,'1b3858',10)]:
            line(c,curve(d),col,max(3,w*k))
        for x,b in curve(0)[::4]:
            rect(c,x-9*k,b-h+9*k,18*k,h-22*k,'203854')
            dot(c,x,b-h*.32,5*k,ice)
        if p>.88: drift(c,1200,y-32,1260,74*k)
    if not side and crack and not fall:
        y=beam_y(state,contact,throw)
        pts=[(1340,y-114),(1301,y-73),(1336,y-64),(1286,y-30),(1298,y-17),(1277,y)]
        line(c,pts[:max(2,round(6*crack))],ink,12)
    if not fall or (side and fall<.83):
        y=beam_y(state,contact,throw)
        for j,x in enumerate((310,665,1735,2090)):
            if side and fall:
                if fall*9 > int(x/310)*1.12: continue
                y=contact-264
            c.save(); c.translate(x,y+(0 if side else 123*state*max(0,(abs(x-1200)-250)/950)**1.5))
            c.rotate(swing*sin(t*4+j*1.9))
            line(c,[(0,0),(0,85)],ink,7)
            patch(c,[(-28,63),(28,63),(75,102),(-75,102)],ink)
            halo(c,0,106,180,126,'cefaff',.6)
            oval(c,0,104,70,12,white,0)
            c.restore()
    c.restore()

def hall(put,t,tod,v,state=None,throw=None,fall=None,contact=650,crack=None,swing=None,
         doors=1,buried=0,dust=None):
    if state is None and (fall is not None or throw is not None): state=1
    state=dict(held=1,bent=1,thrown=1,falling=1,crack=.07).get(v,0) if state is None else state
    if v=='bent' and contact==650: contact=766
    if throw is None: throw=float(v=='thrown' or fall is not None)
    if fall is None: fall=.5 if v=='falling' else 0
    side=v in ('side','slide')
    def paint(c):
        if side: door(c,2190,825,235,351,doors)
        elif v=='back': door(c,1200,825,241,351,doors)
        elif v!='whole':
            for x in (965,1435): door(c,x,825,301,363,doors)
            if buried:
                c.save(); c.rectangle(0,0,2400,870); c.clip()
                for x,h in ((1190,510),(1435,443),(965,475)):
                    drift(c,x,863,370,h*buried)
                c.restore()
                for j in range(13): drift(c,672+j*85,852,98,buried*(40+33*sin(j)))
        roof(c,state,t,contact=contact,throw=throw,fall=fall,side=side,
             crack=(1 if state else 0) if crack is None else crack,
             swing=(.045+state*.33) if swing is None else swing)
    put(22,paint)
    n=int((state if dust is None else dust)*156)
    if n: put(1700,lambda c:snow(c,t,n,300))

@stage('rinkout',dict(hero=(1200,1090),friend=(825,1090),exit=(1200,951),
    left=(435,1090),right=(1980,1090)),(438,939),roof=(1200,441,1568),boots=(1200,1130,780))
def rinkout(c,tod,v):
    sky(c,tod)
    ground(c,852,tod in ('night','dusk'))
    for x in (61,2339):
        rect(c,x-8,367,16,556,ink)
        box(c,x-41,312,82,111,gold,15,6)
        halo(c,x,370,186,199,gold,.47)
    oval(c,1200,952,1090,56,'416db2',0,.36,False)
    for x in (214,1770):
        box(c,x,466,416,419,'416889',8,5)
        for j in range(5): rect(c,x+18+j*80,470,17,415,'365471')
    bench(c,438,939)

def outside(put,t,tod,v,collapse=None,opening=1,flakes=1,crowd=None):
    p=(1 if v=='collapsed' else 0) if collapse is None else collapse
    def paint(c):
        y=302+337*p
        grad(c,575,y,1250,950-y,'1c3755','457497')
        for x in range(590,1820,62): rect(c,x,y,8,946-y,'254565')
        if p<.5:
            for x in (655,1475):
                box(c,x,543,270,248,ink,6,5)
                for j in range(3):
                    grad(c,x+10+85*j,555,76,222,'ffaf57','ffe7ac')
                    rect(c,x+10+85*j,625,76,12,ink)
                halo(c,x+130,650,239,202,gold,.22)
            box(c,780,403,840,72,teal,24,8)
            label(c,'SNOWFORD ICE',1200,459,64,white)
        for d,col in ((0,ink),(-31,red),(-62,ice)):
            line(c,[(170,501+d+353*p),(1200,y+d),(2230,501+d+353*p)],col,45)
        for i in range(46):
            x=174+i*46
            b=y-80+abs(x-1200)*.19
            oval(c,x,b-55,89,97+13*sin(i*5),white,0)
        if p:
            c.save(); c.rectangle(0,0,2400,970); c.clip()
            drift(c,1200,939,1170,345*p)
            for j in range(8):
                x=255+245*j
                a=-abs(sin(j*8))*266
                b=931-14*p+10*cos(j*12)
                line(c,[(x,b),(x+240,b+a*p)],ink,61)
                line(c,[(x,b-8),(x+240,b-8+a*p)],red,25)
                line(c,[(x+240,b+a*p),(x+270,b+12)],ink,15)
                drift(c,x+90,952,262,123*p)
            c.restore()
            for j in range(18): drift(c,130+j*125,956,116,46*p)
        if p<.8: door(c,1200,949,295,409,opening,True)
        for x in (705,1700,2120): drift(c,x,924,145,61+43*p)
    put(15,paint)
    if (v=='boots' if crowd is None else crowd):
        from wk_people import TOWN
        for j,(x,y) in enumerate([(131,976),(361,980),(586,973),(1770,974),(2010,984),(2250,976),
                                   (99,1200),(409,1220),(1925,1220),(2240,1200),(692,1304),(1634,1304)]):
            def spectator(c,x=x,y=y,j=j):
                M.draw(c,'idle',TOWN[j],t=t+j*.17,d=1 if x<1200 else -1,
                       **A.on_floor(SL,'wk_rinkout',x,y))
            put(y,spectator)
    if flakes: put(1800,lambda c:snow(c,t,int(114*flakes)))

def rail_y(x): return 1080-.135*x

@stage('street',dict(hero=(1200,1100),friend=(805,1100),stop=(930,1040),school=(1200,950),
    bank=(790,1080),pizza=(1730,1080),left=(330,1100),right=(2120,1100)),
    (295,937),bus=(1280,735,1560),pizza=(1670,668,1430),school=(1200,659,1370),hill=(1200,600,2100))
def street(c,tod,v):
    dark=tod in ('night','dusk')
    sky(c,tod)
    ground(c,747,dark)
    if v in ('hill','rail','river'):
        for i in range(18):
            x=i*144
            y=635+43*sin(i)
            box(c,x,y,142,126,['ea8054','ffb468','369797'][i%3],2,3)
            for j in range(3): rect(c,x+20+39*j,y+31,27,43,gold if dark else ink)
            patch(c,[(x-12,y),(x+71,y-62),(x+155,y)],ink)
            line(c,[(x-12,y),(x+71,y-62),(x+155,y)],white,15)
        if v=='river':
            grad(c,875,760,1525,590,'086e91','49c4d2')
            for j in range(12):
                drift(c,855+25*sin(j),790+j*50,115,46)
            for i in range(12):
                x=1040+i*313%1380; y=811+i*119%530
                patch(c,[(x,y),(x+34,y-19),(x+125,y-12),(x+151,y+5),(x+91,y+16)],ice)
        else:
            patch(c,[(0,1080),(2400,756),(2400,1350),(0,1350)],ice)
            for x in range(0,2450,76):
                line(c,[(x-30,rail_y(x)-8),(x+41,rail_y(x)+44)],'806054',25)
            for d in (0,38):
                line(c,[(0,1080+d),(2400,756+d)],ink,21)
                line(c,[(0,1074+d),(2400,750+d)],white,6)
    else:
        for i,x in enumerate((-215,525,1265,2005)):
            y=140+69*sin(i*4)
            box(c,x,y,735,945-y,['db7561','efac53','138988','e06f45'][i],3,6)
            for j in range(3):
                a=x+38+j*232
                box(c,a,259,192,210,white,8,4)
                grad(c,a+12,271,168,185,'27597a',gold if dark else '86dbe7')
                rect(c,a+89,271,12,185,white)
                rect(c,a+12,338,168,10,white)
                box(c,a-7,458,205,22,white,10,2)
            box(c,x-12,y-31,750,53,ink,5,4)
            for j in range(12): oval(c,x+j*65,y-31,53,23+7*sin(j),white,0)
            box(c,x+24,568,683,362,ink,12,4)
            for j in range(6):
                grad(c,x+42+j*109,587,99,299,'f58253','ffe295')
            for j in range(12):
                box(c,x+6+j*60,514,61,114,white if j%2 else red,13,2)
        if v=='pizza':
            box(c,1370,481,505,119,red,27,6)
            label(c,'ROSIE PIZZA',1622,561,65,white)
            dot(c,1632,745,102,'d95529')
            dot(c,1632,745,88,gold)
            for j in range(7): dot(c,1632+56*cos(j*2*pi/7),745+56*sin(j*2*pi/7),13,red)
        elif v!='school':
            box(c,603,521,558,94,teal,12,4)
            label(c,'SNOWFORD',882,591,69,white)
        if v=='school':
            box(c,618,85,1164,860,'c65f4b',5,7)
            line(c,[(614,81),(1784,81)],white,42)
            for y in range(135,940,45):
                rect(c,620,y,1157,3,'9b493a')
                for x in range(633+y%90,1770,104): rect(c,x,y,3,45,'9b493a')
            for x in (711,1410):
                box(c,x,422,277,402,white,5,4)
                grad(c,x+12,434,253,377,'31678b','72c6d8')
                rect(c,x+131,434,13,377,white)
                rect(c,x+12,554,253,12,white)
            box(c,577,226,1246,157,teal,8,6)
            label(c,'SNOWFORD SCHOOL',1200,336,97,white)
            line(c,[(585,219),(1816,219)],white,32)
        for x in range(0,2400,300): line(c,[(x,950),(x*1.6-720,1350)],'87b8d6',3,.58)
        rect(c,0,1213,2400,137,'6485a6')
        rect(c,0,1214,2400,34,white)
        for x in (42,2240): drift(c,x,931,183,57)
    bench(c,295,937)

def stop(c,tip):
    oval(c,1350+600*tip,998,330,26,ink,0,.18,False)
    c.save()
    c.translate(1665,997); c.rotate(tip*pi/2); c.translate(-1665,-997)
    with cam.on():
        P.bus_shelter(c,*cam.world(1360,977),frame=ink,roof=teal,ad=(teal,'BUS'))
    c.restore()

def plough(c,x,y,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-385,-227,686,147,'eb7124',27,8)
    box(c,-165,-474,309,287,'fa9325',33,8)
    box(c,-141,-441,265,158,ink,12,6)
    for a in (-129,12):
        grad(c,a,-429,98,135,'2d5779','98e1e7')
        line(c,[(a+8,-346),(a+71,-417)],white,11,.55)
    box(c,-58,-508,64,32,red,10,5)
    box(c,150,-289,151,106,gold,14,6)
    for a in (-241,172):
        dot(c,a,-91,92,ink); dot(c,a,-91,53,ice); dot(c,a,-91,26,'546984')
    line(c,[(213,-98),(423,-85)],ink,33)
    patch(c,[(298,-231),(431,-215),(501,-23),(375,-12)],red)
    for a in (315,376): line(c,[(a,-213),(a+64,-29)],gold,21)
    line(c,[(375,-12),(501,-23)],ink,22)
    c.restore()

def train(c,x):
    c.save(); c.translate(x,rail_y(x)); c.rotate(-.13419)
    for j in range(4):
        a=j*815
        rect(c,a,-127,865,26,ink)
        for dx in (106,215,560,669):
            dot(c,a+dx,-57,56,ink); dot(c,a+dx,-57,31,'809ca7')
            line(c,[(a+dx,-57),(a+dx+24*cos(x/56),-57+24*sin(x/56))],ink,6)
        box(c,a,-489,795,387,red if j==3 else teal,45,8)
        box(c,a+13,-502,769,44,white,20,4)
        rect(c,a,-222,794,46,gold)
        for i in range(5):
            b=a+36+i*149
            box(c,b,-415,123,140,ink,14,4)
            grad(c,b+9,-406,105,122,'286d96',ice)
            line(c,[(b+20,-342),(b+73,-394)],white,10,.61)
    c.restore()

def town(put,t,tod,v,tip=0,opening=0,flakes=.5,truck=True,train_x=970):
    if v in ('bus','stop') and tip is not None: put(30,lambda c:stop(c,tip))
    if v=='school': put(30,lambda c:door(c,1200,945,275,445,opening,True))
    if v in ('hill','rail') and train_x is not None: put(30,lambda c:train(c,train_x))
    if v=='river':
        if truck: put(30,lambda c:plough(c,*(truck if isinstance(truck,tuple) else (1515,1190,.92))))
        def ripples(c):
            for i in range(51):
                x=997+(i*237+t*55)%1400; y=797+(i*137+i*i*19)%545
                if truck is True and 1100<x<1995 and y<1100: continue
                line(c,[(x,y),(x+61,y+sin(t*3+i)*5)],white,6,.68)
            if truck is True:
                oval(c,1540,1158,460,83,'178ca8',0,.62,False)
                for i in range(22): oval(c,1150+i*39,1113+sin(t*3+i)*9,34,9,white,0)
        put(31,ripples)
    if flakes: put(1800,lambda c:snow(c,t,int(130*flakes)))

actions={'wk_rink':hall,'wk_rinkout':outside,'wk_street':town}
