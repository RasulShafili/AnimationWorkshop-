"""Little Kettle. Plate coordinates. Call live once per scene frame."""
import cairo
from math import sin,cos,pi
from random import Random
from filmkit.lib import SL,K,M,A,OB
from gatekit import Gate
import la_nature as N
from la_core import box,rect,line,poly,halo,oval,grad,label,tree_round,floor_lines
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,berry,green='33283e','fff3d5','ffbd48','bd4149','146868'
sets,views,actions={},{},{}
cam=R.Cam(470,2.5,1200)
leaves=('cb4326','f77b22','ffbe36')
def layout(key,extra,frames,zones,seats=None,lens=cam,base=1095):
    points=dict(center=(1200,base),left=(910,base),right=(1490,base),hero=(910,base))
    points.update(extra)
    f=dict(wide=(1200,675,2400),medium=(1200,825,1460),close=(910,765,800),low=(1200,900,1590))
    f.update(frames)
    views[key]=f
    floors=[[lens.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
    chairs={k:(*lens.world(x,y),face,h) for k,(x,y,face,h) in (seats or {}).items()}
    R.register(key,lens,{k:lens.world(*p) for k,p in points.items()},floors,[],chairs,framings=f,z_main=lens.yz(base))
def state(tod,v):
    if v=='festival':return 'gold',''
    prefix,_,part=v.partition('_')
    return (prefix,part) if prefix in ('wet','gold','mist','rescue') else (tod,v)
def stage(key):
    def register(fn):
        sets[key]=fn
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info='Little Kettle '+key)
        def draw(L,o):
            c=L.ctx['mid']
            tod,v=state(o['tod'],o['variant'])
            fn(c,tod,v)
            light(c,tod)
        return fn
    return register
def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    tod,v=state(tod,v)
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**opts)
def patch(c,p,col,a=1):poly(c,p,col,0,a,False)
def dot(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def light(c,tod):
    tint=dict(sunrise=('ff8eb1',.15),gold=('ffac30',.14),dusk=('e64531',.19),night=('0e1747',.5),mist=('fffaf6',.37),storm=('bcc2d1',.28),wet=('a2f2fc',.06),rescue=('ffe097',.19))
    if tod in tint:rect(c,0,0,2400,1350,*tint[tod])
    if tod in ('mist','rescue'):
        for i in range(6):halo(c,475*i,718+85*sin(i),860,297,cream,.38 if tod=='mist' else .18)
        if tod=='rescue':halo(c,1996,498,805,535,'ffd864',.62)
# Sister's terraced houses
def house(c,x,y,w,h,i=0,night=False):
    wall=['f8aa74','ffdfa2','e68166','94ceba'][i%4]
    c.save(); c.rectangle(x,y,w,h); c.clip()
    rect(c,x,y,w,h,wall)
    rect(c,x,y,w*.12,h,'753769',.24)
    for j in range(int(h/(w*.45))+1):
        for k in range(2):
            a=x+w*(.19+.42*k)
            b=y+w*(.11+.45*j)
            box(c,a,b,.24*w,.29*w,cream,w*.04,2)
            box(c,a+w*.025,b+w*.02,.19*w,.245*w,gold if night else '346581',w*.03,1)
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

def town(c,tod,g=830):
    night=tod=='night'
    sky=tod if tod in N.SKYG else 'day'
    N.sky_grad(c,0,1000,sky)
    halo(c,1850,210,390,390,cream,.48)
    dot(c,1850,210,69,cream)
    for i in range(6):N.cumulus(c,485*i,235+90*sin(7*i),670,128,sky,i+15,.8)
    for j,col in enumerate(('94b5c0','458b86')):
        patch(c,[(0,g)]+[(i*100,g-365+115*j+77*sin(i*.61+j)+34*cos(i*1.4)) for i in range(25)]+[(2400,g)],col)
    for i in range(10):
        h=235+70*sin(12*i)
        house(c,267*i-125,g-h,255,h,i,night)
        tree_round(c,i*267+90,g,1+.25*sin(i),i,leaves)
    grad(c,0,g,2400,1350-g,'c48a76','f4c991')
    floor_lines(c,g,1350,'975655',a=.35)
    box(c,-8,g,2420,29,cream,2,2)
    rng=Random(86)
    for i in range(145):
        x,y=rng.randrange(2400),g+rng.random()**3*(1350-g)
        if tod=='wet' and i%6==0:oval(c,x,y,87,8,'b2e7ed',0,.6,False)
        oval(c,x,y,11,4,leaves[i%3],0,.85,False)
def breeze(c,t,wind=1):
    for i in range(18):
        x=(i*379+wind*85*t+47*sin(i+t))%2500-50
        y=(i*283+wind*t*121)%1130-50
        c.save();c.translate(x,y);c.rotate(i+t*wind*2)
        oval(c,0,0,13,5,leaves[i%3],1);c.restore()
def window(c,x,y,w,h,lit=False):
    box(c,x-15,y-15,w+30,h+30,cream,10,5)
    grad(c,x,y,w,h,'ffb03d' if lit else '2b5468','ffe18e' if lit else '86cbca')
    patch(c,[(x,y),(x+w*.62,y),(x,y+.74*h)],cream,.24)
    rect(c,x+w*.48,y,w*.04,h,cream);rect(c,x,y+.46*h,w,15,cream)
    box(c,x-29,y+h,w+58,27,'974836',5,4)
def wheel(c,x,y):
    for r,col in [(77,ink),(47,'9795a1'),(30,cream),(14,ink)]:dot(c,x,y,r,col)
def crane(c,t,tx=1020,ty=620,driver=True,load=True,cover=None):
    # Mobile telescopic crane with outrigger pads.
    oval(c,1940,950,430,34,ink,0,.23,False)
    for x in (1610,2225):
        box(c,x,816,36,135,'81738a')
        box(c,x-38,928,112,22,ink)
    box(c,1580,745,710,134,gold,25,6)
    for i in range(13):line(c,[(1600+i*52,801),(1623+i*52,766)],ink,17)
    for x in (1740,1930,2110):wheel(c,x,879)
    for w,col in [(95,ink),(83,gold),(32,'ffda60')]:line(c,[(2140,735),(tx,76)],col,w)
    for j in range(2):
        x=tx+(2140-tx)*(.31+j*.24);y=76+659*(.31+j*.24)
        line(c,[(x+22,y-39),(x-22,y+39)],ink,16)
    box(c,2010,548,256,197,'e28b21',18,6)
    for j in range(5):box(c,2116,581+23*j,113,11,ink)
    box(c,1630,388,362,365,gold,44,7)
    box(c,1656,411,308,254,'25526a',25,5)
    if driver:
        from we_people import person
        c.save();c.rectangle(1662,417,296,245);c.clip()
        person(c,'DRIVER',1820,786,t,-1,.78,'wave',no_shadow=True,_mq_air=True)
        c.restore()
    patch(c,[(1666,422),(1810,422),(1666,575)],cream,.2)
    box(c,1901,690,57,13,ink)
    for r,col in ((50,ink),(42,gold),(23,ink)):dot(c,tx,76,r,col)
    if load:
        for j in (-1,1):
            line(c,[(tx+14*j,76),(tx+14*j,ty-475)],ink,7)
            line(c,[(tx,ty-456),(tx+j*234,ty-360),(tx+j*234,ty-50)],ink,10)
        box(c,tx-36,ty-503,72,62,'ed4b26',13,5)
    if cover is not None:
        # Pan past the near maple. The suspended load stays in front of its crown.
        x=1730+1790*cover
        poly(c,[(x-147,966),(x-80,315),(x+83,315),(x+147,966)],'784331',6)
        for j in range(6):
            line(c,[(x-95+j*37,946),(x-58+j*22,435)],'975235',9)
        for j in range(4):
            oval(c,x-45+j*181,803,244,168,leaves[j%3],4)
        for j in range(13):
            oval(c,x-975+j*139,26+31*sin(j)+max(0,j-4)*59,222,197,leaves[j%3],4)
            oval(c,x-1025+j*139,-5+31*sin(j)+max(0,j-4)*59,71,31,cream,0,.24,False)
        for j in range(8):
            oval(c,x-668+175*j,68+j*55+25*sin(3*j),244,215,leaves[(j+1)%3],3)
        oval(c,x+433,548,351,213,leaves[1],3)
    from we_things import truck
    if load:truck(c,tx,ty+6,.45)
gate=Gate(595,1805,935,413,post_w=74)
layout('we_street',dict(wave=(618,1040),lamp=(870,1095),ladder=(1350,1080),gate=(1200,970),driver=(1815,965)),
       dict(hook=(862,640,1380),reveal=(1270,601,2090),sign=(1200,328,1570),lamp=(1190,650,1710)),[(50,952,2350,1320),(615,865,1785,965)])
@stage('we_street')
def street(c,tod,v):
    town(c,tod)
    for x in (70,2340):tree_round(c,x,930,2.76,24,leaves)
    if v in ('gate','sign','weak'):
        for x in (-30,1844):
            for i in range(10):box(c,x+60*i,702,53,227,'ad5740',20,4)
            for y in (747,853):box(c,x,y,600,33,'733533')
        gate.floor_strip(c,'eeb073');gate.posts(c,green,outline=ink)
    if v=='lamp':
        for x in (154,2190):lamp(c,x,919,0,.65,tod)
def lamp(c,x,y,q,k,tod):
    c.save();c.translate(x,y);c.rotate(q*1.45);c.scale(k,k)
    box(c,-20,-790,40,790,green,12,6)
    box(c,-48,-145,96,145,green,18,6)
    for a in (-768,-145,-33):box(c,-53,a,106,24,gold)
    poly(c,[(-65,-778),(-102,-928),(102,-928),(65,-778)],'ffe294',6)
    for a in (-1,1):line(c,[(27*a,-778),(42*a,-928)],green,9)
    poly(c,[(-122,-930),(0,-1012),(122,-930)],green,5)
    dot(c,0,-1015,18,gold)
    if tod=='night':halo(c,0,-850,330,330,'ffe07b',.78)
    c.restore()
def street_live(put,t,tod,v,reveal=0,fall=0,sign=None,hoist=1,gate_open=1,wind=1,driver=True,truck=None,crane_on=None,tree=True,**kw):
    def draw(c):
        show_crane=v in ('truck','crane') if crane_on is None else crane_on
        if show_crane:
            crane(c,t,1020+5*sin(2*t),620,driver,v=='truck' if truck is None else truck,reveal if tree and v=='truck' else None)
        if v=='lamp':lamp(c,1000,1070,fall,1,tod)
        if v in ('gate','sign','weak'):
            if gate_open<1:gate.leaf(c,gate_open*pi/2)
            word=sign if sign is not None else dict(sign='strongest',weak='weakest').get(v)
            if word:
                c.save();c.translate(1200,263+390*(1-hoist));c.rotate(.012*sin(2*t))
                for x in (-588,588):line(c,[(x,90),(x,226-390*(1-hoist))],green,33)
                box(c,-698,-174,1396,348,green,52,9)
                box(c,-678,-154,1356,308,cream,39,4)
                label(c,'LITTLE KETTLE',0,-67,80,berry)
                label(c,'HOME OF THE '+word.upper()+' BOY',0,10,62,ink)
                label(c,'IN THE WORLD',0,77,60,ink)
                if word.lower()=='weakest':label(c,'PLEASE HELP HIM WITH THE DOOR',0,133,39,berry)
                c.restore()
        breeze(c,t,wind)
    put(50,draw)

actions['we_street']=street_live

def boards(c,y=928):
    grad(c,0,y,2400,1350-y,'a96145','efab67')
    floor_lines(c,y,1350,'703a37',w=4,a=.56)
def frame(c,x,y,w,h):
    box(c,x,y,w,h,'914937',10,6)
    box(c,x+14,y+14,w-28,h-28,cream,5,2)
    dot(c,x+w*.66,y+.33*h,h*.13,gold)
    patch(c,[(x+23,y+h-25),(x+w*.38,y+h*.35),(x+w*.6,y+h*.7),(x+w*.72,y+h*.54),(x+w-23,y+h-25)],green)
def seat(c,x,y,h,w,side=0):
    top=y-h
    box(c,x-w/2,top-151,w,157,'873933',21,6)
    box(c,x-w/2+14,top-137,w-28,127,berry,17,4)
    for a in (-1,1):box(c,x+a*(w/2-26)-11,top,22,h,'773e31',6,4)
    box(c,x-w/2-9,top,w+18,27,'e99446',9,5)
    if side:box(c,x+side*(w/2-13)-13,top-177,26,191,'773e31',10,5)
front=Gate(1353,1603,950,410,post_w=31,post_over=8)
for variant in ('','+hall','+room'):
    hall=variant=='+hall'
    layout('we_home'+variant,dict(door=(1246,960),omar=(1830,990),window=(1450,1070)),
        dict(door=(1470,714,1080),hall=(1560,766,1600),window=(1510,536,1470),bench=(552,805,1010)),
        [(90,955,2310,1320),(1355,901,1601,970)] if not variant else [(95,955,2310,1320)],
        dict(bench_l=(396,1020,'front',.30),bench_r=(678,1020,'front',.30)) if hall else {})
@stage('we_home')
def home(c,tod,v):
    room=v=='room'
    hall=v=='hall'
    if not v:town(c,tod)
    grad(c,0 if v else 244,0,2400 if v else 1912,950,'f4bb75' if v else 'e18654','ffdeb0')
    for y in range(0,945,65):rect(c,0 if v else 244,y,2400 if v else 1912,4,'ba724a',.32)
    box(c,0 if v else 244,887,2400 if v else 1912,63,'94452e')
    if v:boards(c,950)
    if room:
        frame(c,180,183,365,310)
        box(c,99,641,723,316,'a04c39',12,5)
        for i in range(3):
            box(c,117,659+i*95,686,82,'d4794a');dot(c,450,700+i*95,11,gold)
        for i in range(10):box(c,162+37*i,641-103-16*(i%3),36,103+16*(i%3),(green,berry,cream)[i%3])
        box(c,613,514,39,127,green)
        poly(c,[(522,537),(565,393),(704,393),(748,537)],gold,5)
        window(c,1090,133,850,630)
        return
    if hall:
        frame(c,318,243,440,330)
        box(c,869,410,333,61,'984738')
        for i in range(4):dot(c,909+i*81,448,13,gold)
        line(c,[(960,650),(980,450),(1013,641)],berry,12)
        box(c,915,582,149,154,green,28,5)
        box(c,937,658,103,58,'329684')
        dot(c,989,651,10,gold)
        for x in (396,678):seat(c,x,1020,66,281)
        window(c,1987,217,305,469,True)
    else:
        for x in (300,924,1760):window(c,x,356,258,350,tod=='night')
        for x in (300,924,1760):
            for i in range(10):
                dot(c,x+26*i,699+7*sin(i),24,green)
                dot(c,x+26*i,682-8*sin(4*i),13,gold if i%2 else berry)
            box(c,x-24,710,298,62,'a24a34',8,4)
        for i in range(16):box(c,182+i*125,121,127,108,cream if i%2 else berry,25,3)
        box(c,147,40,2077,121,berry,18,6)
        for x in (260,2150):tree_round(c,x,956,1.62,9,leaves)
    rect(c,1353,410,250,540,'613e45')
    for y in range(715,951,47):rect(c,1353,y,250,43,'aa6247')
    front.floor_strip(c,'c78a52');front.posts(c,cream,outline=ink,lintel=True)
    box(c,1301,943,353,18,'754232',4,3)
    if not hall:box(c,1286,972,385,71,green,17,4)
def home_live(put,t,tod,v,fall=0,door=True,peek=0,curtain=0,wind=1,**kw):
    def draw(c):
        if v=='room':
            c.save();c.rectangle(1090,133,850,630);c.clip()
            if peek:
                from we_things import balloon
                balloon(c,1515+1130*(1-peek),1890+19*sin(2*t),1.55,t=t,peek=True)
            rect(c,1498,133,32,630,cream);rect(c,1090,425,850,18,cream)
            c.restore()
            box(c,943,85,1140,24,ink)
            for d in (-1,1):
                for i in range(9):
                    w=175+430*curtain
                    x=1515+d*(578-w*(i+1)/9)
                    box(c,x-w/16,95,w/8+5,746+8*sin(i+t*wind),('923349','c64852','de6056')[i%3],13,3)
        elif door:
            from we_things import door as panel
            # Rotate into the hall around the threshold, in opposite projections.
            angle=pi*.5*fall**2
            h=cos(angle)+(-.32 if v=='hall' else .34)*sin(angle)
            c.save();c.translate(1478,950)
            c.transform(cairo.Matrix(1,0,0,h if abs(h)>.008 else .008,0,0))
            if v=='hall' and h<0:
                box(c,-125,-540,250,540,'98462d',7,6)
                box(c,-103,-511,206,270,'77c7c7',12,5)
                box(c,-103,-196,206,166,'883826',7,4)
            else:panel(c,0,0,home=True)
            c.restore()
            if abs(h)<.07:box(c,1352,943,252,14,'8b4232')
            for y in (478,833):box(c,1599,y,14,58,gold,4,2)
        if not v:breeze(c,t,wind)
        if tod=='night':halo(c,540,551,730,670,'ffb947',.25)
    put(943,draw)
actions['we_home']=home_live

layout('we_bridge',dict(rope=(1200,907),ben=(862,907),fifty=(1538,907),ford=(1200,1190)),
       dict(rope=(1200,666,2330),water=(1200,909,1560),close=(860,647,815),medium=(1200,668,1580)),
       [(0,766,2400,954),(0,1100,2400,1300)],lens=R.Cam(235,2.966,1200),base=907)
@stage('we_bridge')
def bridge(c,tod,v):
    town(c,tod,654)
    grad(c,0,670,2400,680,'488ba0','58c9bb')
    for x,d in ((0,1),(2400,-1)):
        patch(c,[(x,659),(x+490*d,659),(x+194*d,764),(x,1195)],'7eac51')
        for i in range(12):oval(c,x+d*i*28,801-i*8,44,28,'937473')
    for x in (155,2245):
        box(c,x-14,115,28,660,'874334')
        dot(c,x,112,24,gold)
        box(c,x-142,155,284,137,green if x<1200 else berry,14,6)
        label(c,'LITTLE' if x<1200 else 'BIG',x,211,49,cream)
        label(c,'KETTLE',x,270,48,cream)
    if v!='ford':
        for x in (244,2077):
            box(c,x,919,78,270,'794536',7,5)
            line(c,[(x-154,953),(x+41,1116),(x+215,953)],'884a32',36)
        for x in range(-35,2450,199):box(c,x,754,199,199,'e4a060',6,3)
        box(c,-9,945,2420,68,'8e4932',5,5)
        for x in range(40,2400,111):dot(c,x,978,9,gold)
def river(put,t,tod,v,splash=0,side=1,wind=1,waders=(865,1550),**kw):
    def flow(c):
        for i in range(143):
            x=(i*427+58*t)%2540-80;y=691+(i*89)%645
            if x<175 or x>2180 or (v!='ford' and (754<y<1022 or (y<1195 and (x<340 or x>1990)))):continue
            line(c,[(x,y),(x+38+22*sin(t+i),y)],cream,6,.57)
        pts=[(x,22+105*sin(pi*x/2400)) for x in range(0,2401,60)]
        line(c,pts,ink,5)
        for i,(x,y) in enumerate(pts):
            poly(c,[(x-25,y),(x+25,y),(x+15*sin(i+wind*t*3),y+61)],(berry,gold,cream,green)[i%4],2)
    def foam(c):
        if v=='ford':
            for x in waders:
                oval(c,x,1190,121,13,'76d9cc',0,.81,False)
                line(c,[(x-78,1198),(x+69,1198)],cream,5,.8)
        if 0<splash<1:
            rng=Random(93)
            a=1200+530*side
            b=sin(pi*splash)
            for i in range(19):
                x=a+(i-9)*54
                y=1182-b*rng.uniform(38,207)
                patch(c,[(x-74,1195),(x+.34*(x-a),y),(x+68,1195)],'9cefea',b)
                oval(c,x,1190,78,36*b,'e3fffa',0,b,False)
            for i in range(48):
                x=a+rng.uniform(-790,790)*splash
                y=1194-rng.uniform(105,439)*b
                oval(c,x,y,rng.uniform(5,15),rng.uniform(9,26),'f6ffef',0,b,False)
    put(10,flow);put(1325,foam)
actions['we_bridge']=river

layout('we_roof',dict(edge=(963,515),pip=(963,515),catch=(1210,1125),pile=(1490,1150),lund=(2015,1120)),
       dict(edge=(862,397,1150),catch=(1250,718,1990),pile=(1530,896,1380),high=(1110,640,2250)),
       [(25,485,1010,521),(40,1040,2360,1300)],lens=R.Cam(-1250,9.5,1400))
@stage('we_roof')
def roof(c,tod,v):
    town(c,tod,926)
    house(c,-80,503,1090,580,1,tod=='dusk')
    house(c,2030,265,795,749,2,True)
    for i in range(13):
        box(c,-36+i*84,455,89,76,'934336',21,5)
        rect(c,-22+i*84,467,18,43,'df6750')
    box(c,-40,509,1082,46,'553347',10,6)
    box(c,945,544,38,539,'654658',7,4)
    for y in (614,972):box(c,939,y,50,24,'ba8950')
    tree_round(c,2253,1059,2.4,42,leaves)
def mound(c,t,impact,front):
    from we_things import leaves as heap
    heap(c,1490,1150,1.12,front,impact)
def roof_live(put,t,tod,v,impact=0,wind=1,pile=True,**kw):
    put(5,lambda c:breeze(c,t,wind))
    if pile:
        put(1080,lambda c:mound(c,t,impact,False))
        put(1180,lambda c:mound(c,t,impact,True))
actions['we_roof']=roof_live

layout('we_table',dict(center=(1200,1240),hero=(691,1095),left=(691,1095),right=(1740,1095),exit=(431,985),oven=(1960,1015),pad=(1200,1195)),
       dict(close=(948,810,765),pad=(1200,889,787),duel=(1200,810,1350),gate=(475,694,950)),
       [(65,975,2350,1030),(58,1030,750,1290),(1660,1030,2350,1290),(70,1190,2330,1320)],
       dict(ben=(950,1095,'right',.3),champ=(1450,1095,'left',.38)))
pizza_gate=Gate(218,657,957,337,post_w=38)
@stage('we_table')
def pizza(c,tod,v):
    grad(c,0,0,2400,972,'ae4137','ffab67')
    for i in range(14):
        for j in range(19):box(c,139*j-69*(i%2),69*i,133,64,'bd4933',7,0,.4)
    boards(c,962)
    box(c,0,814,2400,149,green)
    c.save();c.rectangle(218,337,439,620);c.clip();town(c,tod);c.restore()
    pizza_gate.posts(c,cream,outline=ink,lintel=True)
    box(c,756,174,828,260,green,49,8)
    label(c,'PIZZA',1170,365,188,cream)
    for x in (826,1512):dot(c,x,300,23,gold)
    box(c,1693,612,633,354,'833834',17,6)
    oval(c,2005,594,309,293,'ed9e4f',7)
    oval(c,2005,594,225,214,ink,6)
    box(c,1638,648,743,65,cream,9,6)
    rect(c,1700,716,610,208,'883537')
    for i in range(7):oval(c,1750+84*i,843,41,41,'c27239',4)
    for j in range(7):
        x=1750+84*j
        for r in (16,26):oval(c,x,843,r,r,'a64b2c',3,.8,False)
    for x in (397,1860):
        line(c,[(x,0),(x,144)],ink,12)
        poly(c,[(x-137,202),(x-48,99),(x+48,99),(x+137,202)],green,6)
        oval(c,x,204,135,23,cream)
    seat(c,950,1095,75,180,-1);seat(c,1450,1095,95,211,1)
def table_live(put,t,tod,v,gate_open=1,fire=1,hop=0,table=True,**kw):
    def bake_pizza(c):
        if gate_open<1:pizza_gate.leaf(c,gate_open*pi/2,green)
        for x in (397,1860):halo(c,x,220,324,316,'ffe18e',.32)
        if not fire:return
        for i in range(9):
            x=1846+39*i
            y=593-(84+53*sin(i*6.7+8*t)+31*sin(i*1.59))*fire
            poly(c,[(x-34,644),(x,y),(x+35,644)],'fa5523',0)
            oval(c,x,612,27,32,gold,0)
        halo(c,2000,589,467,391,'ff9126',.48*fire)
    def desk(c):
        for x in (1090,1255):box(c,x,990,55,176,'7c3327',8,6)
        box(c,988,949,424,60,'a4512b',12,6)
        box(c,971,930,458,48,'f8b24e',12,6)
        box(c,988,920,116,24,berry,9,4)
        box(c,1296,863,118,80,'8f382f',10,4)
        box(c,1291,854,128,30,berry,10,5)
        y=929-79*sin(pi*hop)
        box(c,1164,y-85,72,85,cream,15,4)
        box(c,1160,y-109,80,31,'91939a')
        for i in range(4):dot(c,1174+i*17,y-95,4,ink)
    put(30,bake_pizza)
    if table:put(1166,desk)
actions['we_table']=table_live

def review(place):
    """Development contact sheets. Run from weakest with pipeline on PYTHONPATH."""
    from types import SimpleNamespace
    from PIL import Image
    from we_people import person
    states={
      'street':[('+truck',{}),('+truck',dict(reveal=1)),(':dusk+sign',{}),('+lamp',dict(fall=1)),(':night+lamp',{}),('+gold_crane',dict(reveal=1)),('+wet_weak',{}),('+wet',{}),('+gate',dict(gate_open=.5)),('+mist',{}),('+rescue',{})],
      'home':[(':sunrise',{}),(':sunrise',dict(fall=.86)),(':sunrise+hall',dict(fall=1)),(':night+hall',{}),('+gold_room',dict(peek=1)),(':dusk+room',dict(peek=1,curtain=1))],
      'bridge':[(':day+festival',{}),('+gold',dict(splash=.48)),('+wet',dict(side=-1,splash=.56)),('+gold_ford',{})],
      'roof':[(':dusk',{}),(':dusk',dict(impact=.43)),(':dusk',dict(impact=1,pile=False))],
      'table':[('',{}),('+gold',dict(hop=.5,gate_open=.33)),(':night',dict(gate_open=0))]
    }[place]
    sheet=Image.new('RGB',(960,540*len(states)))
    for i,(suffix,opts) in enumerate(states):
        key='we_'+place+suffix
        layers=[]
        def put(z,fn):layers.append((z,SL.cast_layer(fn)))
        live(SimpleNamespace(stage=key,u=.43,put=put),**opts)
        def actor(who,x,y,d=1,**kw):
            put(y,lambda c:person(c,who,x,y,.43,d,SL.ppm(key,y)/K.PPM,**kw))
        def sitter(who,seat,move):
            q=A.on_seat(SL,key,seat,who)
            put(1095,lambda c:M.draw(c,move,who,t=.45,**q))
        if place=='table':
            from we_things import wrestle
            put(1095,lambda c:wrestle(c,1200,1095,t=.43,table=False,yawn=i*.5,sweat=i*.5))
        elif place=='roof':
            actor('BEN',1190,1125,scarf='ff7228')
            from we_things import pip
            if not i:put(515,lambda c:pip(c,963,515,.43,1,.738,'spread',.9))
            elif i==1:actor('PIP',1490,1150,-1)
            else:put(1150,lambda c:pip(c,1490,1150,.43,-1,1.12,'sit',1))
        elif place=='bridge':
            if not i:
                from we_things import tug
                put(907,lambda c:tug(c,1200,907,k=.90,count=7))
            else:
                actor('BEN',865,907 if i==1 else 1190,scarf='ff7228')
                actor('BIG1',1550,907 if i==2 else 1190,-1)
        elif place=='home' and i==3:
            sitter('BEN','bench_l','sofa');sitter('ROSIE','bench_r','sofa')
        elif place=='home':
            actor('BEN',1246 if i<3 else 830,960 if i<3 else 1095)
            actor('OMAR' if i==2 else 'ROSIE',1830 if i==2 else 610,1045,-1 if i==2 else 1)
        else:
            if i<2:
                from we_things import hello
                put(1040,lambda c:hello(c,618,1040,.43,tyre=(712+5*sin(.86),626)))
            else:actor('BEN',870,1095)
            actor('OMAR',370 if i<2 else 1400,1095,-1)
        im=SL.paint(key,layers,t=.43)
        sheet.paste(im.resize((960,540),Image.Resampling.LANCZOS),(0,i*540))
    sheet.save('assets/placesB_'+place+'.jpg',quality=90)
if __name__=='__main__':
    import sys
    review(sys.argv[1])
