"""Heavier Filmkit stages. See PLACES.md for marks and animated options."""
from math import sin, cos, pi, radians
import random
from filmkit.lib import K,M,A,SL,FX,OB
import la_props as P
import sets_home as home
from la_core import house_row,box,rect,oval,line,poly,grad,halo,label,plant,wall_frame,floor_lines,wall_clock,hedge,tree_round
from gatekit import Gate

R,S=SL.R,SL.S
cam=R.Cam(510,1.85,1080)
ink,cream,teal,gold,red,wood='28364a','fff5db','308984','ffbc46','de5042','97533e'
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
moves={}

# Plate footprints. The pool basin is separate so a jump can finish in it.
zones={
    "hill":[[(0,565),(1715,951),(2400,951),(2400,1350),(0,1350)]],
    "buses":[[(735,866),(1665,866),(1665,994),(2400,994),(2400,1350),(0,1350),(0,994),(735,994)]],
    "pool":[[(0,794),(2400,794),(2400,1350),(2300,1350),(1860,885),(540,885),(100,1350),(0,1350)],
            [(910,730),(2390,730),(2390,784),(910,784)],
            [(540,885),(1860,885),(2300,1350),(100,1350)]],
    "field":[[(0,981),(570,981),(570,790),(2400,790),(2400,1350),(0,1350)]],
    "cellar":[[(0,998),(2400,998),(2400,1350),(0,1350)]],
    "ambulance":[[(0,910),(720,910),(720,1110),(1680,1110),(1680,910),(2400,910),(2400,1350),(0,1350)],
                 [(1110,917),(1510,917),(1510,972),(1110,972)]],
    "scale":[[(1880,1000),(2400,1000),(2400,1350),(1880,1350)]],
}

def stage(name, points, views=None, seats=None, blocks=(), lens=cam, back=870, native=False):
    def wrap(fn):
        key='hv_'+name
        floor=[[lens.world(*xy) for xy in polyline] for polyline in zones.get(name,[])]
        if name in ("bedroom","kitchen"):
            floor=R.FLOORS[name]
        R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},
                   floor or [R.box_floor(9,1.45,lens.yz(back))],blocks,seats or {},framings=views or {})
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        S.stage(key,tod='day',native=native,info=fn.__doc__ or name)(fn)
        return fn
    return wrap

def live(s,**opts):
    key,tod=SL.parse(s.stage)[:2]
    if key=='hv_hill' and SL.parse(s.stage)[2]=='pavement': return
    fn=moves.get(key)
    if key=="hallway" and SL.parse(s.stage)[2]=="lockers": fn=dent
    if fn:
        fn(s.put,s.u,tod,**opts)

def landscape(c,tod,g=845):
    R.hsky(c,tod,900)
    for i in range(13):
        tree_round(c,i*210,g,.88+(i%4)*.19,i,bare=True)

def vehicle(c,x,y,p,col,bus=False,d=1):
    c.save()
    c.translate(x,y)
    c.scale(p/180,p/180)
    with cam.on():
        c.translate(-1200,-cam.zy(6))
        (P.school_bus if bus else P.car_side)(c,0,6,d=d,col=col)
    c.restore()

def lot(L,o,sleep):
    c=L.ctx['mid']
    night=o['tod']=='night'
    landscape(c,o['tod'])
    grad(c,0,805,2400,545,*(['c1d9ed','f5faff'] if night else ['ac998b','d8b89a']))
    rng=random.Random(8)
    for i in range(165):
        x,y=rng.randrange(2400),rng.randrange(830,1350)
        line(c,[(x,y),(x+rng.randrange(5,60),y)],ink,3,.13)
    for x in range(0,2400,48):
        if 960<=x<1392: continue
        box(c,x,495+rng.randrange(15),48,333,'88634d' if x%96 else 'a67d5d',3,2)
        if night: box(c,x,492,49,14,cream,6,0)
    gate=Gate(960,1392,835,493)
    gate.leaf(c,0,teal,planks=9)
    gate.posts(c,ink,cap=gold)
    for x in (490,1830):
        for dx in (-185,185): box(c,x+dx,407,22,419,ink)
        for j in range(3): box(c,x-252,782-j*166,505,22,wood)
        for i,col in enumerate((teal,red,gold)):
            vehicle(c,x,790-i*166,119,col,d=(-1)**i)
    for x in (70,215,773):
        box(c,x,561,132,280,'e6e1cd')
        rect(c,x,637,132,7,ink)
        box(c,x+12,663,10,67,wood)
        rect(c,x+71,580,36,22,teal)
    box(c,1930,356,500,517,'c85e41')
    for x in range(1940,2400,36):rect(c,x,357,5,511,wood,.45)
    box(c,1890,320,550,54,ink)
    box(c,1965,460,211,192,cream)
    box(c,1976,471,189,170,gold if night else '9dd9ed')
    rect(c,2064,471,10,170,cream)
    box(c,2200,458,171,407,teal)
    oval(c,2226,683,10,10,gold)
    label(c,'OFFICE',2164,418,45,cream)
    line(c,[(1450,855),(1450,199),(1270,199),(1270,238)],ink,20)
    poly(c,[(1220,262),(1244,222),(1296,222),(1320,262)],gold)
    oval(c,1270,263,46,10,cream)
    if sleep:
        for x,d in [(-390,1),(2790,-1)]:
            vehicle(c,x,982,218,'c5863c' if d==1 else teal,True,d)
        oval(c,1200,1145,532,67,ink,0,.24)
        box(c,726,1060,948,95,'835453',42)
        box(c,738,1045,924,72,'db8052',36)
        box(c,755,1004,237,90,cream,41)
        for x in range(1070,1620,94):rect(c,x,1047,12,67,gold)
    else:
        poly(c,[(535,925),(1690,925),(1940,1212),(223,1212)],ink)
        poly(c,[(550,934),(1676,934),(1900,1195),(269,1195)],'728694')
        for y in range(951,1191,31):
            line(c,[(560-(y-934),y),(1660+.84*(y-934),y)],'adc1be',4)
        for x in range(302,1870,80):
            line(c,[(x,1203),(x+33,1203)],gold,13)
        box(c,1716,556,68,442,ink)
        box(c,1660,966,180,43,teal)
    if night:
        halo(c,1270,283,390,370,gold,.84)
        poly(c,[(1220,262),(1320,262),(1790,1140),(674,1140)],cream,0,.13)

@stage('yard',dict(scale=(1020,1090),omar=(1420,1030),gate=(1150,891),side=(2120,1100)),
       dict(dial=(1750,498,750),pair=(1220,816,1460)),blocks=[('post',1.96,2.42,3.95,4.34)])
def yard(L,o):
    lot(L,o,False)

@stage('buses',dict(gate=(1140,896),left=(955,997),right=(1390,997),front=(1220,1260)),
       dict(bed=(1200,886,1300)),dict(mat=(*cam.world(1230,1155),'front',.26)),
       [('mat',-1.45,1.45,3.07,3.68)])
def buses(L,o):
    lot(L,o,True)

def flakes(put,t,tod):
    if tod=='night':
        put(840,lambda c:halo(c,1270,262,206,174,'ffdb76',.75))
        def draw(c):
            for i in range(134):
                oval(c,(i*647-37*t)%2400,(i*317+(55+i%63)*t)%1350,2+i%4,2+i%4,'ffffff',0,.73)
        put(1400,draw)

def gauge(put,t,tod,value=140,jump=0,tap=0):
    def draw(c):
        c.save()
        c.translate(1750+6*tap*sin(66*t),498)
        for r,col in [(235,ink),(220,teal),(201,cream)]:
            oval(c,0,0,r,r,col,5)
        for i in range(71):
            a=radians(145+i*250/70)
            h=159 if i%5==0 else 177
            line(c,[(h*cos(a),h*sin(a)),(192*cos(a),192*sin(a))],red if i>=60 else ink,5)
            if i%10==0: label(c,str(i//5)+'k' if i else '0',127*cos(a),127*sin(a),25)
        a=radians(145+250*value/14000+14*jump)
        line(c,[(-27*cos(a),-27*sin(a)),(172*cos(a),172*sin(a))],red,12)
        oval(c,0,0,18,18,gold)
        box(c,-112,56,224,68,ink)
        label(c,f'{value:,.0f} lb',0,92,39,cream)
        line(c,[(-171,-67),(-83,-158)],'ffffff',20,.52)
        if tap:
            for i in range(3):
                r=12+i*17
                line(c,[(-151+r*cos(j*pi/24),10+r*sin(j*pi/24)) for j in range(49)],'ffffff',5,tap*.85)
        c.restore()
    put(1000,draw)
    flakes(put,t,tod)
moves.update(hv_yard=gauge,hv_buses=flakes)

def winter_window(L,o,bed=False):
    """Replace just the pane interiors after grading. Curtains stay on mid."""
    if bed and o.get("variant")=="gap": return
    lens,z,w,h=(home.BR,home.BR_Z-.01,1.35,1.15) if bed else (home.KC,home.KC_Z-.012,1.5,1.12)
    x,y=lens.pt(-1.35-w/2,h+1.2,z)
    r,b=lens.pt(-1.35+w/2,h,z)
    tod=o['tod']
    snowy=o.get('variant')=='snow' or o.get('snow')
    top,low,wall,roof,twigs,frost={
        'night':('222947','59648e','485272','303553','242943','9fafd7'),
        'dusk':('798aac','ffd1aa','cd9685','815768','574054','eee4ed'),
        'sunrise':('90a6c9','ffddbd','e6b090','94615d','644954','fff7f3'),
        'red':('6a607e','ff9684','b8675b','753944','492f41','ffd9d2'),
        'storm':('708499','bdcedc','b09d93','696379','4c4851','dce5ee')
    }.get(tod,('87b3cf','e7f1fa','e4c1a0','9d6460','554859','f6fbff'))
    def panes(_):
        c=L.ctx['far']
        c.save()
        for a in (x,(x+r)/2+4):
            for d in (y,(y+b)/2+4):
                c.rectangle(a,d,(r-x)/2-4,(b-y)/2-4)
        c.clip()
        c.translate(x,y)
        c.scale((r-x)/360,(b-y)/288)
        grad(c,0,0,360,288,top,low)
        halo(c,257,122,106,75,low,.52)
        for a,d in ((-32,175),(104,193),(238,164)):
            box(c,a,d,138,128,wall,1,1)
            box(c,a+95,d-62,18,53,roof,1,1)
            ridge=[(a-6,d),(a+62,d-66),(a+143,d)]
            poly(c,ridge,roof,2)
            if snowy:
                line(c,ridge,frost,12)
                line(c,[(a+95,d-62),(a+113,d-62)],frost,7)
            for j in (21,82):
                box(c,a+j,d+14,32,42,'ffcf7d' if tod in ('night','dusk') else '7891a9',1,2)
                line(c,[(a+j+16,d+14),(a+j+16,d+56)],wall,3)
        for a,d in ((73,273),(297,316)):
            def branch(x0,y0,theta,length,n):
                u,v=x0+length*sin(theta),y0-length*cos(theta)
                line(c,[(x0,y0),(u,v)],twigs,1.3+n*n*.38)
                if n:
                    branch(u,v,theta-.49,length*.69,n-1)
                    branch(u,v,theta+.36,length*.78,n-1)
            branch(a,d,.06,78,5)
        for j in range(13):
            d=257+6*sin(j*4)
            oval(c,j*30,d+29,40,40,twigs,0)
            if snowy: oval(c,j*30,d-5,37,12,frost,0)
        c.restore()
    L.post.append(panes)

def inherit(name,lens,views):
    m=marks(name)
    return stage(name,m['stand'],views,{k:(*v,m['seat_face'][k],.34 if k=='bed' else R.SEAT_M)
                 for k,v in m['seat_world'].items()},R.BLOCKS[name],lens,890,True)

@inherit('kitchen',home.KC,dict(table=(1720,843,1300),plate=(1700,920,650)))
def kitchen(L,o):
    home._kitchen(L,dict(o,empty=True))
    winter_window(L,o)
    with home.KC.on():
        home.wall_calendar(L.ctx["far"],3.98,1.35,home.KC_Z-.02,.5,.66,"DEC",red,0)

def envelope(c,x,y,w=96,h=44):
    box(c,x-w/2,y-h/2,w,h,cream,2,2)
    line(c,[(x-w/2,y-h/2),(x,y+6),(x+w/2,y-h/2)],wood,2)
    oval(c,x,y+5,6,4,red,1)

def meal(put,t,tod,plates=1,note=False):
    def draw(c):
        for dx,dz in ((-.42,.22),(.42,.22),(-.53,-.16),(.53,-.16))[:plates]:
            x,y=home.KC.pt(1.75+dx,home.TABLE_M+.01,3.55+dz)
            oval(c,x,y,48,16,'ffffff',2)
            oval(c,x,y,35,11,'ebf6fa',1)
        if note:
            x,y=home.KC.pt(1.95,home.TABLE_M+.01,3.55)
            box(c,x-57,y-27,114,54,'fff298',2,1)
            label(c,'Gone to the fair.',x,y-10,13)
            label(c,'See you at the top.',x,y+10,12)
    put(1218,draw)

desk_xy=home.BR.pt(.48,home.TABLE_M+.08,home.BR_Z-.43)
@inherit('bedroom',home.BR,dict(letter=(*desk_xy,474)))
def bedroom(L,o):
    home._bedroom(L,o)
    winter_window(L,o,True)

def letter(put,t,tod,envelope_on=True):
    if envelope_on: put(932,lambda c:envelope(c,*desk_xy,95,33))

def timber(c,x,y,w,h,col=wood):
    box(c,x,y,w,h,col,3,3)
    for i in range(3):
        line(c,[(x+10,y+h*(i+1)/4),(x+w*.63,y+h*(i+1)/4+4),(x+w-8,y+h*(i+1)/4)],ink,2,.23)
    for xx in (x+14,x+w-14): oval(c,xx,y+h*.5,4,4,ink,0)

def doorway(c,x,rosie=False):
    box(c,x-23,291,422,664,cream)
    box(c,x,315,376,640,'c66a77' if rosie else teal)
    for y in (357,698):
        box(c,x+34,y,308,207,'f19aaa' if rosie else '59aaa0')
    oval(c,x+338,642,17,17,gold)
    if rosie:
        line(c,[(x+84,459),(x+188,390),(x+292,459)],ink,5)
        box(c,x+78,448,220,81,cream)
        label(c,'ROSIE',x+188,491,44,red)
    else:
        box(c,x+92,766,192,50,gold)
        box(c,x+101,781,174,19,ink,3)

def shell(L,o,below=False):
    c=L.ctx['mid']
    grad(c,0,0,2400,960,*(['4b4050','ac8268'] if below else ['ecc592','ffedc7']))
    for x in range(0,2400,88):rect(c,x,0,6,960,wood,.14)
    grad(c,0,950,2400,400,'ad7554','e2ab72')
    floor_lines(c,951,1350,wood)
    timber(c,0,906,2400,48)
    return c

def silhouette(c,x,y,s,col):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    oval(c,0,-122,94,94,col,0)
    poly(c,[(-42,-46),(-157,2),(-132,54),(-68,26),(-78,167),(-21,167),(0,91),(25,169),(82,169),(67,25),(134,55),(159,0),(40,-46)],col,0)
    c.restore()

def cello(c,x,y):
    c.save()
    c.translate(x,y)
    for r,colour in [(1,ink),(.94,'ca6326')]:
        c.save()
        c.scale(r,r)
        c.move_to(0,-153)
        for d in (1,-1):
            c.curve_to(94*d,-153,112*d,-74,63*d,-45)
            c.curve_to(39*d,-14,50*d,3,85*d,12)
            c.curve_to(155*d,112,72*d,161,0,157)
            c.line_to(0,-153)
            c.move_to(0,-153)
        c.close_path()
        c.set_source_rgb(*[int(colour[i:i+2],16)/255 for i in (0,2,4)])
        c.fill()
        c.restore()
    box(c,-15,-319,30,319,ink)
    oval(c,0,-323,22,23,wood)
    for i in range(4):
        line(c,[(0,-301+13*i),(32*(-1)**i,-301+13*i)],ink,9)
        line(c,[(-9+6*i,-280),(-9+6*i,93)],cream,1.8)
    box(c,-39,48,78,13,gold)
    poly(c,[(-24,86),(24,86),(7,152),(-7,152)],ink)
    for d in (-1,1):
        line(c,[(d*44,3),(d*54,-3),(d*47,46),(d*38,54)],ink,7)
    c.restore()

@stage('hall',dict(post=(420,1040),rosie=(1960,1020),foot=(1200,1170),watch=(1630,1090)),
       dict(mail=(420,817,880),stairs=(1200,803,1220),door=(1930,635,1050)),blocks=[("stairs",-1.23,1.23,3.37,4.55)],back=949)
def hall(L,o):
    c=shell(L,o)
    doorway(c,200)
    doorway(c,1770,True)
    plant(c,100,1010,1)
    wall_frame(c,640,387,187,236)
    wall_clock(c,2280,490,86)
    grad(c,868,0,664,921,'674655','ca8254')
    for j in reversed(range(15)):
        w=397-j*11
        y=1100-j*69
        timber(c,1200-w,y-66,2*w,70)
        box(c,1190-w,y-77,2*w+20,19,'f9cb87',3)
    for d in (-1,1):
        for j in range(0,13,2):
            x=1200+(388-j*11)*d
            timber(c,x-13,821-j*65,26,270-j*4)
        line(c,[(1200+388*d,821),(1200+245*d,-24)],wood,34)
        oval(c,1200+388*d,814,32,32,gold)

def step(n):
    """Sole centre on stairs 1..3. Keep the approach scale fixed while climbing."""
    return (1200,1028-69*(n-1))

def stairs(put,t,tod,state='whole',post=False):
    def draw(c):
        if post: envelope(c,390,973,142,53)
        if state!='whole':
            poly(c,[(978,888),(1070,901),(1100,882),(1340,884),(1434,908),(1381,959),(1022,959)],'34263a')
            for x in (925,1450,1500):timber(c,x,1118+(x%37),72,20)
        if state in ('hole','cello'):
            silhouette(c,1200,897,1.36,'251e31')
        if state=='cello': cello(c,1200,862)
    put(955,draw)

@stage('cellar',dict(below=(1200,1140),left=(760,1030),right=(1680,1050)),
       dict(beam=(1200,345,1390)),back=960)
def cellar(L,o):
    c=shell(L,o,True)
    grad(c,0,0,2400,405,'664243','956348')
    for x in range(0,2401,200):line(c,[(x,0),(1200+(x-1200)*.66,402)],ink,6,.44)
    silhouette(c,1200,234,1,cream)
    poly(c,[(1050,217),(1350,217),(1650,1120),(642,1120)],gold,0,.14)
    for x in (487,1890):timber(c,x,470,81,510)
    timber(c,0,389,2400,132,'bc7648')
    for x in (68,1990):
        for y in (723,937):
            box(c,x,y-208,339,212,'b98c59')
            rect(c,x+143,y-206,47,208,'f6cd95')
            box(c,x+33,y-160,97,57,cream)
    for x in (780,1240,1450):timber(c,x,1140+x%83,131,24)

def fracture(put,t,tod,crack=0):
    def draw(c):
        pts=[(552+36*i,448+18*sin(i*4)+12*cos(i*7)) for i in range(39)]
        for i in range(38):
            f=min(1,max(0,crack*38-i))
            if f:
                x,y=pts[i]
                line(c,[(x,y),(x+36*f,y+(pts[i+1][1]-y)*f)],'301f28',10)
                if i%6==3:line(c,[(x,y),(x+14,y+27),(x+55,y+40)],ink,5)
    put(890,draw)
moves.update(hv_kitchen=meal,hv_bedroom=letter,hv_hall=stairs,hv_cellar=fracture)

@stage('field',dict(ben=(1940,1100),pull=(712,1100),hedge=(307,1000),rail=(1340,865),fan=(1740,812)),
       dict(grass=(1940,1090,780),line=(1250,939,1790)),back=790,
       blocks=[('rail',-4,6,5.79,5.95)])
def field(L,o):
    c=L.ctx['mid']
    landscape(c,o['tod'])
    box(c,485,452,1290,314,'cb8c69',5,5)
    box(c,460,435,1340,34,cream)
    for x in range(520,1750,92):
        for y in (484,594):
            box(c,x,y,66,83,cream,1)
            rect(c,x+6,y+7,54,67,'517895')
            rect(c,x+31,y+7,5,67,cream)
    box(c,958,363,350,390,'eab68d')
    poly(c,[(905,390),(1133,254),(1360,390)],cream,6)
    oval(c,1133,342,32,32,ink)
    line(c,[(1133,319),(1133,342),(1150,350)],cream,5)
    box(c,1034,571,195,184,ink)
    for x in (1050,1143): box(c,x,586,71,150,'78a2ae')
    for x in (970,1260): box(c,x,399,34,343,cream)
    label(c,'SCHOOL',1134,489,48,ink)
    for col,w in [(ink,33),('ffe969',22)]:
        line(c,[(1540,278),(1540,558),(1880,558),(1880,278)],col,w)
        line(c,[(1710,558),(1710,748)],col,w)
    box(c,1683,649,54,105,red)
    grad(c,0,748,2400,602,'90ae63','c1cc71')
    for x in range(-400,2700,580):
        poly(c,[(600+.5*x,748),(740+.5*x,748),(x+280,1350),(x,1350)],teal,0,.12)
    rng=random.Random(123)
    for i in range(395):
        x,y=rng.randrange(2400),rng.randrange(777,1350)
        line(c,[(x,y-7),(x+6,y),(x+8,y-6)],'557b42',2,.36)
    poly(c,[(1360,846),(1374,846),(1510,1350),(1473,1350)],cream,0)
    line(c,[(0,920),(2400,920)],cream,13)
    r=L.front(851)
    for x in range(510,2400,207):
        box(r,x,659,17,195,ink)
    for y in (659,758):box(r,511,y,1900,19,cream)
    hedge(c,-90,560,970,311,'48794e')
    for x in (565,2200):
        line(c,[(x,845),(x,296)],ink,11)
        poly(c,[(x,296),(x+150,342),(x,391)],red)

def tug(put,t,tod,sink=0,rope=True,ends=((-20,851),(1904,864)),sag=34):
    if sink:
        def dirt(c):
            fracture(c,1940,1101,sink)
            oval(c,1940,1101,202*sink,69*sink,'936743')
            oval(c,1940,1101,170*sink,48*sink,'55352c')
            for i in range(14):
                a=i*2.4
                oval(c,1940+218*sink*cos(a),1100+80*sink*sin(a),14*sink,8*sink,wood,1)
        put(1020,dirt)
        put(1170,lambda c:oval(c,1940,1106+24*sink,157*sink,44*sink,'947244',2))
    if rope:
        def cord(c):
            (x,y),(u,v)=ends
            def p(i):
                a=i/90
                return x+(u-x)*a,y+(v-y)*a+4*sag*a*(1-a)
            pts=[p(i) for i in range(91)]
            for col,w in [(ink,29),('bd7739',23),('ffd27b',14)]:line(c,pts,col,w)
            for a,b in pts:line(c,[(a-6,b+9),(a+6,b-9)],wood,4)
            x,y=p(62)
            poly(c,[(x-12,y-13),(x+12,y-13),(x+23,y+80),(x-13,y+65)],red)
        put(1099,cord)
moves['hv_field']=tug

def _pavement(c):
    """Side-on walk along the terraces. Monday actors share the 1060–1122 foot line."""
    grad(c,0,0,2400,1350,'9abed8','fff5dc')
    for i,col in enumerate(('e79976','f6d199','d58d75','f3dcb7','c7b4ac','e8ab76')):
        x=i*448-104
        y=920+13*i
        box(c,x,y-786,448,786,col,0,3)
        box(c,x+338,y-890,53,131,wood,2,3)
        poly(c,[(x-15,y-780),(x+224,y-973),(x+463,y-780)],'814c47',3)
        rect(c,x,y-779,448,21,cream)
        rect(c,x,y-74,448,74,'ad8370')
        for j in range(1,14):
            line(c,[(x,y-73-j*50),(x+448,y-73-j*50)],wood,2,.19)
        for a,b in ((36,691),(253,691),(225,344)):
            u,v=x+a,y-b
            box(c,u-11,v-11,179,237,cream,3,2)
            grad(c,u,v,157,215,'6490ad','c2d9dc')
            for dx in (4,116):
                poly(c,[(u+dx,v),(u+dx+37,v),(u+dx+30,v+210),(u+dx+4,v+210)],'b36555',1)
            rect(c,u+75,v,8,215,cream)
            rect(c,u,v+92,157,9,cream)
            box(c,u-21,v+217,199,15,cream,2,2)
        box(c,x+31,y-406,177,397,cream,3,3)
        box(c,x+43,y-393,153,386,(teal,'8e4551','526775')[i%3],3,3)
        box(c,x+65,y-364,108,102,'92b4bf',3,2)
        for j in (0,1):box(c,x+62+j*62,y-174,49,133,'535469',2,2)
        box(c,x+84,y-222,76,15,gold,2,2)
        oval(c,x+174,y-195,10,10,gold)
        box(c,x+9,y-14,222,25,'cbb6a5',3,2)
    for dy,col in ((0,'dcd3c9'),(265,'f2ebda'),(282,'8d8990'),(322,'60677a')):
        poly(c,[(0,920+dy),(2400,990+dy),(2400,1350),(0,1350)],col,0)
    for x in range(-90,2600,204):
        line(c,[(x,920+x*.029),(x+(x-1200)*.14,1185+x*.033)],'aea6a0',3)
    line(c,[(0,1042),(2400,1112)],'aea6a0',3)
    line(c,[(0,1284),(2400,1354)],gold,10)

def _snow_road(c):
    for offset,width,col in ((0,62,'f6fbff'),(155,42,'515d70'),(355,42,'515d70'),
                              (155,6,'919bae'),(355,6,'919bae'),(557,80,'f5fbff')):
        line(c,[(x,slope(x)+offset) for x in (0,1716,2400)],col,width)
    for x in range(0,2440,65):
        for dy in (0,557):
            oval(c,x,slope(x)+dy,69,28+12*sin(x),'f6fbff',0)

def slope(x):
    return min(940,554+.225*x)

@stage('hill',dict(stop=(1650,1080),cross=(2100,1150),top=(310,815),mid=(920,960)),
       dict(bottom=(1790,878,1340)),back=790)
def hill(L,o):
    c=L.ctx['mid']
    if o.get('variant')=='pavement': return _pavement(c)
    snow=o.get('snow') or o.get('variant')=='snow'
    landscape(c,o['tod'])
    for i,col in enumerate(('eba47b','ffdb9c','db8173','efe7bb','aed1bc','ebac78')):
        x=i*420-35
        y=slope(x)-63
        box(c,x,y-479,419,581,col)
        poly(c,[(x-12,y-448),(x+189,y-632),(x+438,y-448)],wood)
        if snow:
            line(c,[(x-12,y-448),(x+189,y-632),(x+438,y-448)],'f5faff',25)
            line(c,[(x-12,y-448),(x+438,y-448)],'e8f2ff',12)
        box(c,x+142,y-219,111,225,teal)
        oval(c,x+230,y-102,9,9,gold)
        for dx in (46,248):box(c,x+dx,y-393,128,151,cream)
    for dy,col in ((-96,'e8d6c3'),(-26,ink),(0,'656b80')):
        poly(c,[(0,slope(0)+dy),(1716,940+dy),(2400,940+dy),(2400,1350),(0,1350)],col,0)
    for i in range(6):
        y=969+65*i
        poly(c,[(1865,y),(2228,y),(2254,y+34),(1870,y+34)],cream,0)
    for x in range(-60,1720,319):
        line(c,[(x,slope(x)+268),(x+172,slope(x+172)+268)],cream,11)
    if snow: _snow_road(c)
    original=c
    c=L.front(941)
    box(c,2280,517,20,420,ink)
    poly(c,[(2290,439),(2400,633),(2180,633)],red)
    poly(c,[(2290,481),(2362,611),(2218,611)],cream)
    for x in (2270,2317):
        oval(c,x,552,10,10,ink)
        line(c,[(x,562),(x-9,580),(x+5,600)],ink,10)
        line(c,[(x-9,580),(x-24,597)],ink,9)
    c=original
    for i,x in enumerate((290,932,1510)):
        c.save()
        c.translate(x,slope(x)-25)
        c.rotate(.221)
        vehicle(c,0,0,125,(red,gold,teal)[i])
        if snow:
            p=cam.pz(6)*125/180
            c.scale(p,p)
            line(c,[(-1.31,-1.45),(-1.16,-1.49),(.31,-1.49),(.44,-1.42)],'f8fcff',.135)
            line(c,[(1.2,-.96),(1.52,-.92),(2.06,-.79)],'f8fcff',.115)
        c.restore()

def weather(put,t,tod,alarm=0,shake=0,storm=False):
    def glass(c):
        for i in range(6):
            for dx in (46,248):
                x=i*420-35
                y=slope(x)-444
                u=x+dx+10+shake*7*sin(63*t+i)
                box(c,u,y,108,128,'7cafc6')
                line(c,[(u+7,y+85),(u+76,y+9)],cream,10,.46)
                rect(c,u+50,y,8,128,cream)
                rect(c,u,y+71,108,9,cream)
    put(570,glass)
    def effects(c):
        for i,x in enumerate((290,932,1510)):
            a=alarm*max(0,sin(17*t-i*2))
            for d in (-1,1):
                u=x+d*242+12
                y=slope(x)-81+d*54
                halo(c,u,y,145,130,gold,a)
                oval(c,u,y,20,12,'fff799',0,a)
        if storm or tod=='storm':
            for i in range(140):
                x=(713*i+1450*t)%2600-120
                y=(267*i+450*t)%1350
                line(c,[(x,y),(x+98,y+24)],cream,3,.48)
            for i,col in enumerate((red,'ae72a8',gold,teal,red)):
                c.save()
                c.translate((630*i+560*t)%3000-280,240+i*71+110*sin(3*t+i))
                c.rotate(t*2+i)
                line(c,[(0,-70),(0,129),(15,148),(37,145),(43,122)],ink,10)
                poly(c,[(132*cos(pi+j*pi/32),92*sin(pi+j*pi/32)) for j in range(33)],col)
                for d in (-1,1):line(c,[(0,-92),(45*d,-53),(59*d,0)],ink,3)
                c.restore()
    put(799,effects)
moves['hv_hill']=weather

@stage('pool',dict(edge=(319,1020),deck=(1140,827),cafe=(1460,759),water=(1200,1120),exit=(2245,993)),
       dict(glass=(1670,589,1400)),dict(stool=(*cam.world(1910,755),'front',.46)),back=730)
def pool(L,o):
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'82cad7','d4fbff')
    for x in range(0,2400,96):rect(c,x,0,3,794,cream)
    for y in range(0,794,96):rect(c,0,y,2400,3,cream)
    grad(c,0,789,2400,561,'fff5de','e3dacc')
    floor_lines(c,789,1350,'cbbfaa')
    box(c,887,181,1512,611,ink)
    grad(c,908,200,1490,570,'e19c6c','ffe8b0')
    rect(c,908,707,1492,62,'ae7251')
    box(c,968,286,425,186,teal)
    label(c,'CAFÉ',1116,375,82,cream)
    for x in (1560,1870,2180):
        line(c,[(x,200),(x,337)],ink,8)
        halo(c,x,382,137,127,cream,.93)
        poly(c,[(x-64,369),(x-28,323),(x+28,323),(x+64,369)],red)
        wall_frame(c,x-72,417,144,118)
    box(c,940,580,391,150,wood)
    box(c,925,566,423,31,cream)
    for x in range(968,1300,71):
        box(c,x,516,43,48,cream)
        oval(c,x+22,517,20,5,wood)
    for x in (1910,2190):
        for d in (-1,1):line(c,[(x+34*d,689),(x+44*d,752)],wood,13)
        box(c,x-55,685,110,24,red)
    box(c,92,208,617,448,cream)
    for i in range(8):
        box(c,116+72*i,230,63,409,teal)
        for j in range(3):rect(c,126+i*72,259+j*16,43,6,ink)
        oval(c,161+i*72,463,7,8,gold)
    wall_clock(c,797,365,74)
    poly(c,[(540,886),(1860,886),(2290,1350),(110,1350)],ink)
    poly(c,[(549,901),(1854,901),(2263,1350),(136,1350)],'7fb3c6')
    poly(c,[(549,901),(1854,901),(1854,1115),(549,1115)],'5291ad')
    for x in range(573,1854,82):line(c,[(x,904),(x,1115)],cream,3,.54)
    for y in range(946,1116,43):line(c,[(550,y),(1852,y)],cream,3,.54)
    poly(c,[(549,1115),(1854,1115),(2260,1350),(140,1350)],'b7e7e1')
    for x in (767,1200,1633):
        line(c,[(x-78,1174),(x+78,1174)],teal,21)
        line(c,[(x,1174),(1200+1.51*(x-1200),1350)],teal,21)
    for x in (405,525):
        line(c,[(x,936),(x,747),(x+39,714),(x+92,724),(x+136,790),(x+136,1110)],ink,23)
        line(c,[(x,936),(x,747),(x+39,714),(x+92,724),(x+136,790),(x+136,1110)],cream,14)
    for y in (960,1029,1098):line(c,[(541,y),(661,y)],ink,17)

def flood(put,t,tod,state='full',wave=1):
    def panes(c):
        if state=='empty':
            pts=[(910+i*31,480+21*sin(t*4+i*.47)) for i in range(49)]
            poly(c,pts+[(2398,769),(910,769)],'1bb5cf',0,.84)
            line(c,pts,cream,16)
            for i in range(29):
                oval(c,941+i*49,546+i*37%183,14+i%5,6,cream,0,.65)
        rect(c,908,200,1492,569,'bdefff',.18)
        for x in range(906,2401,373):
            box(c,x,190,19,595,ink)
            line(c,[(x+55,416),(x+175,234)],cream,18,.35)
    def splash(c):
        if state=='empty':return
        poly(c,[(540,924),(1872,924),(2250,1350),(152,1350)],'0daece',0,.88)
        for i in range(73):
            x=593+(i*469)%1240
            y=945+(i*139)%413
            line(c,[(x,y),(x+58,y+7*sin(i+t*4)),(x+95,y-3)],'94fafa',6,.7)
        for x in (835,1550):
            for j in range(20):
                oval(c,x+(x-1200)*j*.023,933+j*22+5*sin(t*4+j),14,9,red if j%2 else cream,1)
        if state=='wave':
            for i,col in enumerate(('1677af','17bacc','68e2dd')):
                pts=[]
                for j in range(101):
                    u=j/100
                    y=969-815*wave*(sin(pi*u)**1.5)*(1-i*.25)+sin(45*u+4*t)*21
                    pts.append((453+1600*u+wave*258*sin(pi*u),y))
                poly(c,pts+[(2030,1082),(420,1082)],col,0)
                line(c,pts,'ecffff',23)
                for j in range(5,96,2):
                    x,y=pts[j]
                    oval(c,x+14*sin(j),y-10-(j%8)*12*abs(sin(j+4*t)),6+(j*7)%19,9+(j*13)%23,'efffff',0)
    put(785,panes)
    put(1150,splash)
moves['hv_pool']=flood

@stage('zoo',dict(approach=(367,1190),watch=(1170,1290),pen=(1650,947)),
       dict(high=(1750,500,1310)),dict(low=(*cam.world(543,1240),'right',.39)),
       [('pivot',-.46,.46,2.92,3.58)])
def zoo(L,o):
    c=L.ctx['mid']
    landscape(c,o['tod'])
    grad(c,0,775,2400,575,'93bb4e','d3e677')
    hedge(c,-10,2440,802,209)
    for x in range(50,2400,194):
        timber(c,x,540,49,372)
    for y in (618,785):timber(c,0,y,2400,52)
    box(c,115,547,529,148,teal)
    label(c,'ELEPHANTS',380,625,66,cream)
    rng=random.Random(94)
    for i in range(98):
        x,y=rng.randrange(2400),rng.randrange(915,1350)
        oval(c,x,y,8+i%18,3+i%6,wood,0,.23)
    oval(c,1200,1169,332,62,ink,0,.21)

def elephant(c,x,y,t,mode):
    grey,light,pink='8795ad','a7b6cd','e69b99'
    panic=mode=='panic'
    sitting=mode!='idle'
    c.save()
    c.translate(x,y)
    if sitting: c.scale(.59,.59)
    c.set_line_cap(1)
    tail=31*sin(4*t)
    line(c,[(196,-302),(291,-249),(311+tail,-125)],ink,13)
    oval(c,311+tail,-124,18,31,ink)
    for dx in (() if sitting else (-95,140)):
        box(c,dx-52,-260,119,260,grey,40,5)
    oval(c,27,-258 if sitting else -311,263,242,grey,6)
    for dx in (-131,116):
        yy=-66 if not sitting else -79
        if sitting:oval(c,dx,-143,111,130,light,5)
        else:box(c,dx-70,-241,140,237,light,47,5)
        c.save()
        if sitting:
            c.translate(dx,-111)
            c.rotate(.22*sin(6*t+dx))
            c.translate(-dx,111)
            box(c,dx-71,-143,142,290,light,64,6)
            c.translate(0,145)
        oval(c,dx,yy,78,-yy,light,4)
        for j in (-1,0,1):oval(c,dx+j*38,-20-8*abs(j),18,18,cream,2)
        c.restore()
    c.translate(-97,-388+9*sin(t*(13 if panic else 3)))
    c.rotate(-.15 if panic else .045*sin(t*2))
    for d in (-1,1):
        ex=d*(161+14*sin(6*t))
        oval(c,ex,-18,127,162,grey,6)
        oval(c,ex,-13,101,131,pink,3)
    oval(c,0,-7,179,181,light,6)
    for d in (-1,1):
        ex=d*83
        oval(c,ex,12,38 if panic else 26,47 if panic else 32,'ffffff',4)
        oval(c,ex-7,10,14 if panic else 19,22,ink,0)
        oval(c,ex-13,1,6,7,'ffffff',0)
        line(c,[(ex-23,-52),(ex,-62-11*panic),(ex+25,-61)],ink,8)
        oval(c,d*117,73,32,14,pink,0)
        poly(c,[(d*56,96),(d*107,108),(d*129,179),(d*79,153)],cream,3)
    if panic:
        oval(c,10,138,61,54,'401f34',5)
        oval(c,15,166,38,17,'e45b69',2)
    else:line(c,[(-68,117),(-44,142),(29,145),(65,123)],ink,7)
    for col,w in [(ink,91),(light,79)]:
        c.move_to(0,77)
        if panic:c.curve_to(-102,119,-328,190,-347,-10+30*sin(t*13))
        else:c.curve_to(3,249,-95,337,-185,218+34*sin(t*3))
        c.set_line_width(w)
        c.set_source_rgb(*[int(col[i:i+2],16)/255 for i in (0,2,4)])
        c.stroke()
    if panic:
        for j in range(3):
            line(c,[(281+j*35,-70),(300+j*51,-112)],red,12)
    else:
        for y in (105,134,163):line(c,[(-28,y),(-4,y+5),(19,y)],grey,6)
    c.restore()

def fracture(c,x,y,s):
    rng=random.Random(817)
    for i in range(13):
        a=i*2*pi/13
        pts=[]
        for j in range(6):
            b=a+rng.uniform(-.13,.13)
            pts.append((x+s*(100+j*73)*cos(b),y+s*(35+j*23)*sin(b)))
        for j in range(5):
            line(c,pts[j:j+2],'512f25',(25-j*5)*s)
        X,Y=pts[2]
        r=rng.uniform(14,46)*s
        poly(c,[(X-r,Y),(X-r*.6,Y-r),(X+r*.5,Y-r*.8),(X+r,Y),(X,Y+r*.4)],'b47c3e',4*s)
        line(c,[(X-r*.6,Y-r*.8),(X+r*.45,Y-r*.6)],'efbe72',6*s)

def seesaw(put,t,tod,mode='idle'):
    def board(c):
        if mode!='idle':
            oval(c,492,1188,344,86,'553125')
            fracture(c,492,1188,1.12)
        c.save()
        c.translate(1200,815)
        c.rotate(-.396 if mode!='idle' else 0)
        box(c,-1040,-44,2080,130,'a32128',14,8)
        box(c,-1040,-56,2080,72,'fa3336',11,6)
        line(c,[(-1013,-44),(1013,-44)],'ffb989',9)
        line(c,[(-478,-55),(-478,-165)],ink,26)
        box(c,-535,-180,114,41,red,14,6)
        c.restore()
        poly(c,[(983,1167),(1161,793),(1234,793),(1417,1167)],'ffcb20',8)
        line(c,[(1035,1145),(1178,834)],cream,12)
        box(c,951,1151,500,46,'f4a718',9,7)
        oval(c,1200,815,78,78,gold,8)
        oval(c,1200,815,49,49,ink)
        oval(c,1194,809,36,36,'c3d5de')
    put(1150,board)
    if mode=='idle':
        put(987,lambda c:elephant(c,1910,984,t,mode))
    else:
        put(1160,lambda c:elephant(c,2020,425,t,mode))
moves['hv_zoo']=seesaw

@stage('scale',dict(off=(2040,1170)),dict(reading=(1200,454,1100)))
def scale(L,o):
    c=L.ctx['mid']
    grad(c,0,0,2400,1350,'97ccc6','f2ffff')
    for i in range(7):
        rect(c,398*i,0,9,1350,cream)
        rect(c,0,i*288,2400,9,cream)
    for x in (-357,1913):
        box(c,x,296,764,1075,'de8060',65,4)
        for i in range(22):rect(c,x+31,350+44*i,707,13,'e9a270')
    box(c,518,143,1364,1164,ink,170,0,.28)
    box(c,550,96,1300,1164,teal,165,9)
    box(c,556,72,1288,1132,'fffcf3',157,8)
    for x in (887,1513):
        box(c,x-218,566,436,542,'86bdbc',84)
        for j in range(13):line(c,[(x-175,623+j*36),(x+175,623+j*36)],teal,10)
    box(c,814,168,772,342,ink,60)
    box(c,849,203,702,272,'b2d7b2',38)

def display(put,t,tod,state='280'):
    def draw(c):
        if state=='dead':
            for d in (-1,1):
                line(c,[(1200,320),(1200+d*130,375),(1200+d*180,330),(1200+d*335,447)],ink,9)
            for j in range(6):
                oval(c,1210+47*sin(j+t),254-j*34,26+6*j,29+7*j,ink,0,.26-j*.034)
        else:
            label(c,str(state),1150,409,182,ink)
            label(c,'lb',1440,386,65,ink)
    put(1030,draw)
moves['hv_scale']=display

def asphalt(c,o):
    landscape(c,o['tod'])
    house_row(c,775,random.Random(67))
    hedge(c,0,2400,821,145,'557961')
    grad(c,0,815,2400,535,'8b8c94','545968')
    for i in range(6):
        x=480*i
        line(c,[(x,828),(x+(x-1200)*.38,1350)],cream,17)
    rng=random.Random(39)
    for j in range(230):
        x,y=rng.randrange(2400),rng.randrange(842,1350)
        line(c,[(x,y),(x+7,y+1)],cream,2,.32)

@stage('park',dict(start=(440,968),end=(1820,1210),side=(1410,1010)),
       dict(prints=(1170,1100,866)),back=950)
def park(L,o):
    c=L.ctx['mid']
    asphalt(c,o)
    for x,col in zip((286,1110,2060),(red,'96b0bf',gold)):
        vehicle(c,x,924,177,col)

def trail(put,t,tod,prints=8):
    def draw(c):
        for i in range(prints):
            c.save()
            c.translate(309+183*i,965+29*i+33*(-1)**i)
            c.scale(.83+.057*i,.83+.057*i)
            c.rotate(.14+.22*(-1)**i)
            for shift,col in [(6,'acadb5'),(0,ink),(-8,'393947')]:
                box(c,-61,shift-24,121,49,col,23,2)
            for x in range(-36,42,16):
                line(c,[(x,-18),(x+6,-7),(x,4)],'171c27',5)
            for d in (-1,1):
                line(c,[(36*d,19*d),(57*d,34*d),(66*d,27*d),(92*d,43*d)],ink,4)
            c.restore()
    put(945,draw)
moves['hv_park']=trail

@stage('ambulance',dict(out=(540,1190),inside=(1200,943),step=(1190,1150),side=(1870,1180)),
       dict(rear=(1200,691,1760)),dict(bench=(*cam.world(1350,949),'front',.39)))
def ambulance(L,o,*,background=True):
    c=L.ctx['mid']
    if background: asphalt(c,o)
    oval(c,1200,1094,597,73,ink,0,.3)
    for x in (890,1510):box(c,x-59,901,118,208,ink,26)
    box(c,749,179,902,856,'faf3df',73,6)
    box(c,839,140,722,68,ink)
    for x in (852,1330):box(c,x,151,218,43,red)
    label(c,'AMBULANCE',1200,265,72,red)
    box(c,850,322,700,635,ink)
    grad(c,871,339,658,599,'52647b','d4e3e3')
    box(c,889,396,212,401,cream)
    for j in range(4):
        box(c,901,411+96*j,185,84,teal)
        box(c,968,435+96*j,53,12,cream)
    box(c,1204,594,291,329,teal,32)
    box(c,1182,838,321,108,'75c4bc',24)
    rect(c,765,680,73,93,red)
    for x in (769,1567):
        for j,col in enumerate((red,gold,red)):box(c,x,742+j*69,63,59,col)
    box(c,731,976,938,73,ink)
    box(c,912,1023,576,48,'889a9c')

def doors(put,t,tod,opening=1,flash=0):
    def draw(c):
        gate=Gate(855,1545,959,321,'both',persp=9)
        for side in ('left','right'):
            a,b,e,d=gate.leaf_quad(-opening*2.46,side)
            def panel(x0,x1,y0,y1,col):
                def pos(i,j):
                    return (a[0]+i*(b[0]-a[0]),(1-i)*(a[1]+j*(d[1]-a[1]))+i*(b[1]+j*(e[1]-b[1])))
                poly(c,[pos(x0,y0),pos(x1,y0),pos(x1,y1),pos(x0,y1)],col,4)
            panel(0,1,0,1,'faf5e8')
            panel(.09,.91,.06,.45,ink)
            panel(.13,.87,.08,.42,'78a2b2')
            panel(0,1,.55,.69,red)
            panel(.70,.92,.73,.77,ink)
            for v in (.12,.82):panel(-.04,.08,v,v+.09,'9aaeb7')
        if flash:
            for x,d in [(958,1),(1440,-1)]:
                halo(c,x,169,274,172,red,flash*max(0,d*sin(17*t)))
    put(1049,draw)
moves['hv_ambulance']=doors

def dent(put,t,tod,dent=0):
    def draw(c):
        c.save()
        c.push_group()
        for dx,dy,col in [(6,8,'f9d4b9'),(-6,-7,ink),(0,0,'3d4167')]:
            silhouette(c,1418+dx,798+dy,.86,col)
        for x in (1377,1456):
            d=1 if x>1418 else -1
            pts=[(x,631),(x-13*d,673),(x-9*d,743),(x+6*d,785),(x-7*d,843),(x,939)]
            line(c,pts,ink,8)
            line(c,[(u+5,v) for u,v in pts],cream,3)
        for y in range(661,702,13):line(c,[(1397,y),(1435,y-5)],ink,5)
        for d in (-1,1):
            line(c,[(1418+68*d,758),(1418+94*d,731),(1418+121*d,674)],ink,4)
            line(c,[(1418+71*d,861),(1418+116*d,909),(1418+104*d,927)],ink,5)
        c.pop_group_to_source()
        c.paint_with_alpha(.64*dent)
        c.restore()
    def winter(c):
        box(c,366,471,503,88,"895abb",4,2)
        label(c,"WINTER FAIR SATURDAY",617,532,35,cream)
    put(960,winter)
    if dent:put(980,draw)
