"""Say No plates. Import once in sets.py. Call live(s, **options) before Scene.flush()."""
import math
from filmkit.lib import SL, K, M, A, FX, OB
import sets_home as home
import sets_city as city
import cairo
from functools import lru_cache
from sets_venue import studio_camera
import sets_academy as school
import sets_nature as nature
from la_nature import rock
import la_props as P
from la_core import rect, box, oval, poly, line, label, grad, halo

R, S = SL.R, SL.S
cream, gold, red, ink, teal = 'fff4da','ffbf50','cf493e','25334a','287876'
LIVE = {}


def place(name, cam, marks, seats=None, blocks=(), far=5, views=None, tod='day', native=False):
    def add(fn):
        key = 'sn_'+name
        hw = {'kitchen':4.35,'bakery':4.4,'chess':4.35,'town':12,'gym':8.6}.get(name,8)
        R.register(key, cam, marks, [R.box_floor(hw, 1.5, far)], blocks, seats, framings=views or {})
        R.ENGINE_SETS.add(key)
        R.MODULE[key] = __file__
        S.stage(key, tod=tod, native=native, info=fn.__doc__ or name)(fn)
        return fn
    return add


def live(s, **options):
    name, tod = SL.parse(s.stage)[:2]
    if name in LIVE:
        LIVE[name](s.put, s.u, tod, **options)


bake, marks, walk, camera = SL.bake, SL.marks, SL.walk, SL.camera
kc = home.KC
ks = SL.marks('kitchen')
@place('kitchen', kc, dict(ks['world'], hall=kc.world(285,1030), path=kc.world(570,1150)),
       {**{k:(*v,ks['seat_face'][k]) for k,v in ks['seat_world'].items()},
        'stairs':(*kc.world(265,985),'front',.31)}, R.BLOCKS['kitchen'],4.8,
       dict(table=(1690,860,1200),stairs=(410,800,810),page=(1980,615,440)), native=True)
def kitchen(L,o):
    """Family kitchen with an open stair hall and a clear table."""
    home._kitchen(L,dict(o,empty=True))
    c=L.ctx['mid']
    night=o['tod']=='night'
    wood='704552' if night else 'b36843'
    trim='b69383' if night else cream
    box(c,24,342,410,650,wood,8,5)
    box(c,41,356,375,622,trim)
    grad(c,60,374,339,600,'34334e' if night else 'a77462','916554' if night else 'ffda96')
    for i in reversed(range(10)):
        x,y=65+i*10,982-i*46
        box(c,x,y-44,326-20*i,45,wood,2,2)
        box(c,x-4,y-54,334-20*i,13,trim,3,2)
    for x,d in [(76,1),(379,-1)]:
        for i in range(0,10,2):
            line(c,[(x+d*i*10,922-i*46),(x+d*i*10,738-i*40)],wood,10)
        line(c,[(x,738),(x+90*d,378)],trim,18)
        oval(c,x,738,14,14,gold)
    box(c,400,648,16,80,gold)


def pizza(c,x,y,n,pitch,night):
    c.save()
    c.translate(x,y)
    c.scale(pitch/15,pitch/15)
    lid,base=('e0ac89','b87761') if night else ('ffebbe','e5a56a')
    for j in range(n):
        u=4*math.sin(j*1.64+x)+2*math.cos(j*.43)
        v=-15*j
        box(c,u-65,v-15,130,15,base,2,1.5)
        box(c,u-67,v-16,134,6,lid,1,1.4)
        for a in (-61,38):
            for b in range(4):
                rect(c,u+a+b*6,v-10+(b%2)*4,6,4,red)
        rect(c,u-25,v-14,50,13,red)
        label(c,'PIZZA',u,v-7,12,cream)
    c.restore()


def stamp(c,sf,x,y):
    c.save()
    c.set_source_surface(sf,x,y)
    c.rectangle(x,y,sf.get_width(),sf.get_height())
    c.fill()
    c.restore()


@lru_cache(14)
def tower(x,n,p,night):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,224,math.ceil(n*p)+10)
    c=cairo.Context(sf)
    c.translate(112-x,sf.get_height()-4)
    pizza(c,x,0,n,p,night)
    return sf


def family(put,t,tod,boxes=0,frame=False):
    if frame:
        def page(c):
            box(c,1902,516,158,200,'874738',5)
            box(c,1912,526,138,180,gold,3)
            box(c,1920,534,122,164,cream,1,2)
            for y in range(564,686,20):
                line(c,[(1925,y),(2037,y)],'a5c0bf',1)
            label(c,'413',1981,556,25,ink)
            label(c,'Rosie',1981,596,23,ink,font='Serif')
            label(c,'NO',1981,642,38,red)
            line(c,[(1942,674),(2018,659)],red,3)
        put(900,page)
    left=max(0,min(400,int(boxes)))
    for x,y,h,p,z in [(1732,950,26,14.4,1218),(1565,955,29,15,1219),(1896,963,30,15,1220),
                      (2130,1230,48,17,1230),(1360,1230,49,17,1230),(1160,1231,49,17,1231),
                      (938,1250,48,18,1250),(2315,1290,49,19,1290),(740,1320,47,20,1320),
                      (1620,1338,25,21,1338)]:
        if not left:
            break
        n=min(h,left)
        sf=tower(x,n,p,tod=='night')
        put(z,lambda c,x=x,y=y,sf=sf:stamp(c,sf,x-112,y-sf.get_height()+4))
        left-=n


LIVE['sn_kitchen']=family


bc=R.Cam(560,1.9,1080)
@place('bakery',bc,dict(hero=(.9,3.6),bell=(.12,3.65),till=(-1.45,4.6),door=(2.85,4.3)),
       dict(stool=(3.5,4.7,'front')), [('counter',-3.5,-.2,3.6,4.2),('stool',3.25,3.75,4.45,4.95)],4.95,
       dict(catch=(1380,830,1210)),native=True)
def bakery(L,o):
    """Honey-coloured bakehouse. Counter ends at Bell's left shoulder."""
    c=L.ctx['mid']
    with bc.on():
        P.room(L,5.5,9,3.25,'ffe3be','d68d73',('e8ba8b','f4d5a2'),'tile',.48,lights=None,wains=(1,'479392'))
        P.window(L,'far',1.35,4.15,.8,2.7,5.45,o['tod'],'city',panes=(3,2))
        P.awning(c,1.26,4.22,2.85,5.4,(red,cream),.46)
        P.chair(c,3.5,4.7,red)
        P.box3(c,-4,-2.47,4.95,5.4,0,2.32,'948a85')
        for h in (.18,1.21):
            P.quad(c,-3.92,-2.55,h,h+.89,4.93,ink)
            P.quad(c,-3.8,-2.67,h+.12,h+.61,4.91,'a65134')
            P.quad(c,-3.75,-2.72,h+.13,h+.25,4.90,gold)
            P.quad(c,-3.84,-2.65,h+.68,h+.75,4.89,cream)
        box(c,722,385,677,500,'9d573e',14)
        for y in (474,561,648,735,822):
            box(c,740,y-65,640,65,'673846',4)
            box(c,723,y,677,16,'eaa865',3)
        f=L.front(bc.zy(3.6))
        P.counter(f,-3.5,-.2,3.6,.6,.86,teal,cream)
        box(f,350,760,172,99,ink,13)
        box(f,361,769,150,55,'9ce0cd')
        label(f,'5.00',435,796,40,ink)
        for i in range(7):
            rect(f,370+20*i,834,14,9,gold)
        for x in (634,1340,2030):
            line(c,[(x,150),(x,376)],ink,6)
            poly(c,[(x-29,324),(x+29,324),(x+83,392),(x-83,392)],red)
            oval(c,x,392,82,14,cream)
            halo(c,x,410,290,270,gold,.38)
            L.light('mid',x,450,620,'ffbf62',.4)
    R.home_grade(L,o['tod'])


@lru_cache(None)
def bun():
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,96,64)
    c=cairo.Context(sf)
    oval(c,48,51,45,11,ink,0,.23,False)
    oval(c,48,32,42,24,'b9622f',3)
    oval(c,48,27,40,21,'ee9d45',0,1,False)
    for x in (27,46,65):
        line(c,[(x+7,13),(x,23),(x-2,29)],cream,6)
    return sf


def bread(put,t,tod,rolls=0):
    rolls=min(900,max(0,int(rolls)))
    def draw(c,start,end):
        sf,y=batch(start,end)
        stamp(c,sf,0,y)
    if rolls:
        put(920,lambda c:draw(c,0,min(rolls,80)))
    for i in range(80,rolls,41):
        put(1015+(i-80)//41*17,lambda c,i=i:draw(c,i,min(i+41,rolls)))


@lru_cache(27)
def batch(start,end):
    top=420 if start==0 else 928+(start-80)//41*17
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,430 if start==0 else 128)
    c=cairo.Context(sf)
    c.translate(0,-top)
    for i in range(start,end):
        if i<80:
            x,y,w=760+i%16*40,474+i//16*87,44
        else:
            row,col=divmod(i-80,41)
            y=1015+row*17+9*math.sin(i*9.31)
            x=21+col*59+17*math.sin(i*3.8)
            if row<8 and 80<x<1510:
                x=1540+(col%14)*60+12*math.cos(i)
                y+=12*math.sin(i)
            w=(48+row*1.7)*(1+.08*math.cos(i))
        c.save()
        c.translate(x,y)
        c.rotate(.19*math.sin(i*7))
        c.scale(w/96,w/96)
        c.set_source_surface(bun(),-48,-56)
        c.paint()
        c.restore()
    return sf,top


LIVE['sn_bakery']=bread

cs=city.CS
@place('front',cs,dict(door=(-2.15,4.15),bell=(.35,4.55),hero=(1.4,3.35),left=(-2.9,3.25)),
       dict(bench=(-3.45,3.9,'front')), [('bench',-3.7,-3.2,3.7,4.1)],4.6,
       dict(blind=(1420,727,1160)))
def front(L,o):
    """Street outside Bell's bakery."""
    with cs.on():
        for a,b,title,col,trim,kind in [(-9,-3,'BOOKS','f2bd74',teal,'books'),(3,9,'CAFE','ffeac2',teal,'cafe'),(-3,3,'BAKERY','f4c098',red,'bakery')]:
            city.shop(L,a,b,4.6,title,col,trim,kind,o['tod'],2)
        L.lights.clear()  # spill belongs to live lamp
        P.sidewalk(L.ctx['mid'],.8,4.6,'dbcbbe',.95)
        P.chair(L.ctx['mid'],-3.45,3.9,teal)
        R.planter(L.ctx['mid'],3.75,4.1,1.27,6)


def shutter(put,t,tod,light=True,blind=0,inside=None):
    if inside:
        def clerk(c):
            c.save()
            c.rectangle(855,496,963,410)
            c.clip()
            M.draw(c,'idle',inside,1280,1002,t,scale=cs.ppm(1002)/K.PPM)
            c.restore()
        put(1034,clerk)
    def glass(c):
        if not light:
            for x,y,w,h in [(855,493,963,414),(612,501,154,406)]:
                rect(c,x,y,w,h,ink,.91)
            box(c,629,636,119,58,cream,3)
            label(c,'CLOSED',689,665,23,red)
        elif tod=='night':
            halo(c,1320,910,662,560,gold,.37)
        h=410*min(1,max(0,blind))
        if h:
            rect(c,855,500,963,h,'c78e62')
            for i in range(1,int(h/18)+1):
                rect(c,855,500+i*18-4,963,4,'925344')
            box(c,850,494+h,973,14,ink,4)
    put(1038,glass)


LIVE['sn_front']=shutter

tv=R.Cam(560,1.8,1080)
@place('studio',tv,dict(host=(-1.14,4),camera=(2.72,3.4),hero=(0,3.2)),
       dict(gold=(0,4.25,'front')), [('chair',-.56,.56,3.85,4.65),('cam_l',-2,-1.4,3,3.5),('cam_r',1.4,2,3,3.5)],5.8,
       dict(air=(1200,660,1070),lamp=(1940,842,890)),native=True)
def studio(L,o):
    """Warm soundstage, gold chair between two audience banks."""
    c=L.ctx['mid']
    with tv.on():
        P.room(L,7,16,5,'422846','241e3d',('442841','50314a'),'lino',1,lights=None,ceil_col=ink)
        for x in range(0,2400,120):
            box(c,x,82,106,755,'65324d',8)
            rect(c,x,82,7,755,gold)
        box(c,825,209,750,542,ink,32,7)
        grad(c,845,229,710,505,'512249','ae4249')
        for j in range(8):
            line(c,[(872,700-j*15),(1528,700-j*15)],gold,5,.55)
        box(c,969,284,462,132,'e33336',24,7)
        label(c,'ON AIR',1200,350,99,cream)
        for x in (330,720,1680,2070):
            box(c,x-64,75,128,100,ink)
            oval(c,x,174,60,24,cream)
            poly(c,[(x-60,174),(x+60,174),(x+212,890),(x-212,890)],gold,0,.09,False)
            halo(c,x,200,405,400,'ffb45d',.55)
        box(c,-10,38,2420,40,ink)
        P.rug(c,0,4.25,3,.99,'b33243',gold)
        P.armchair(c,0,4.25,gold,1.12,.8)
        for d in (-1,1):
            f=L.front(tv.zy(3.2))
            studio_camera(f,d*1.68,3.2,-d)
            x,y=tv.pt(d*1.68,1.56,3.2)
            box(f,x-27,y-11,54,22,'ff2626',6)
            halo(f,x,y,70,50,'ff291a',.6)
    line(c,[(2240,73),(2240,216)],ink,9)


@lru_cache(None)
def audience():
    people=K.crowd(40,81,('teen','adult','elder'))
    return [A.Audience(A.rows(x,x+655,519,839,4,5,238,266),people=people[i*20:i*20+20],
                       d=1-2*i,bench='99434b') for i,x in enumerate((75,1670))]


def broadcast(put,t,tod,lamp_fall=0,smiling=False):
    for bank in audience():
        put(875,lambda c,b=bank:b.draw(c,t,'smile' if smiling else 'watch'))
    def lamp(c):
        u=max(0,min(1,lamp_fall))
        c.save()
        c.translate(2240-90*u**6,257+811*u*u)
        c.rotate(1.57*u)
        box(c,-45,-43,90,71,'465166',12,5)
        poly(c,[(-40,8),(40,8),(59,48),(-59,48)],ink)
        oval(c,0,48,56,13,cream if u<1 else 'bfa492')
        if u<1:
            halo(c,0,58,130,120,gold,.64)
        c.restore()
    put(1140, lamp)


LIVE['sn_studio']=broadcast

street=SL.marks('city_street')
@place('town',cs,dict(street['world'],boy=cs.world(970,1240),owner=cs.world(1870,1040)),
       {k:(*v,street['seat_face'][k]) for k,v in street['seat_world'].items()},
       R.BLOCKS['city_street'],7.6,dict(lost=(950,956,790),shop=(1900,640,1000)),tod='night')
def town(L,o):
    """Night high street with television light upstairs."""
    city._street(L,o)
    def windows(layers):
        c=layers.ctx['far']
        for x in (266,501,738,1654,1966):
            grad(c,x,56,132,198,'5883ce','aaf6ff')
            rect(c,x+63,56,6,198,'485a86')
            halo(c,x+65,166,246,262,'65caff',.42)
    L.post.append(windows)


def tears(c,rig,t):
    """Front-facing performers. Keep expression 'smile' and yaw zero."""
    x,y,r=rig['head']
    for d in (-1,1):
        u=x+d*.4*r
        v=y+r*(.54+.12*math.sin(6*t+d))
        line(c,[(u,y+r*.23),(u+d*.04*r,v)],'85d8ff',r*.071,.92)
        oval(c,u+d*.04*r,v,.045*r,.067*r,'dcfaff',0,1,False)


@lru_cache(None)
def residents():
    return K.crowd(10,71,('adult','teen','elder'))+[K.extra(772,'kid','m')]


@lru_cache(24)
def still(who,x,y,mood):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,450,670)
    c=cairo.Context(sf)
    c.translate(225-x,630-y)
    rig=M.draw(c,'idle',who,x,y,0,1 if x>1200 else -1,cs.ppm(y)/K.PPM,
               over=dict(emo=mood,mouth=0,face_yaw=0,face_roll=0))
    return sf,rig


def neighbours(put,t,tod,people='smile_still',fire=False,lost=True):
    if fire:
        def flame(c):
            FX.smoke_column(c,2070,505,t+2,size=330,dark=.42,drift=.15)
            FX.fire_ground(c,2070,529,t,size=85,width=128,night=1,scorch=False)
        put(879,flame)
    if not people:
        return
    mood={'smile_still':'smile','shock':'shock','run':'scared'}[people]
    spots=[(1870,1040),(225,1060),(476,1075),(752,1002),(1010,1010),(1220,1015),
           (1410,1008),(1610,1020),(2130,1080),(2335,1055),(970,1240)]
    for i,((x,y),who) in enumerate(zip(spots,residents())):
        if not lost and i==10:
            continue
        def actor(c,x=x,y=y,i=i,who=who):
            run=people=='run'
            wave=i==0 and people=='smile_still' and fire
            if not run and not wave and K._mq() is None:
                sf,rig=still(who,x,y,mood)
                stamp(c,sf,x-225,y-630)
                if people=='smile_still':
                    tears(c,rig,t+i)
                return
            move='run' if run else 'wave' if wave else 'idle'
            face=dict(emo=mood,mouth=0)
            if not run:
                face.update(face_yaw=0,face_roll=0)
            if wave:
                face.update(motion_yaw=0,arms_front=True,reach={"r":(.33+.035*math.sin(t*9),-.78),"l":(-.14,-.37)})
            rig=M.draw(c,move,who,x,y,t if run else t+.38*i,1 if x>1200 else -1,
                       cs.ppm(y)/K.PPM,over=face)
            if people=='smile_still':
                tears(c,rig,t+i)
        put(y,actor)


LIVE['sn_town']=neighbours

gy=school.GY
@place('gym',gy,dict(SL.marks('gym')['world'],mat=(0,4.8),coach=(1.85,4.85)),
       dict(bleach1=(7.05,6.9,'front',.37),bleach2=(7.05,8,'front',.37)),
       R.BLOCKS['gym'][1:],12.5,dict(pike=(1200,918,930)))
def gym(L,o):
    """School sports hall with a push-up lane under the wall clock."""
    school._gym(L,o)
    with gy.on():
        c=L.ctx['mid']
        P.rug(c,0,4.8,2.7,1.15,teal,'9fe8cc')
        P.clock(c,-1.96,4.23,school.GY_Z-.05,.46,red)

@place('chess',kc,dict(door=(-2.6,4),hero=(-2,3.35),other=(2.1,3.35)),
       dict(left=(-1,3.7,'right'),right=(1,3.7,'left'),president=(0,4.46,'front')),
       [('desk',-.76,.76,3.12,4.28),('left',-1.24,-.76,3.42,3.98),
        ('right',.76,1.24,3.42,3.98),('chair',-.23,.23,4.3,4.7)],4.9,
       dict(board=(1200,897,990)))
def chess(L,o):
    """Three club chairs and a game in progress."""
    with kc.on():
        c=L.ctx['mid']
        P.room(L,5.45,9,3.15,'ffe9c4','e9b294',wains=(1.06,teal))
        P.window(L,'far',-4.1,-1.8,.93,2.67,5.41,o['tod'])
        P.shelf_unit(c,3.17,4.96,1.6,2.27)
        P.bigplant(c,-3.84,4.53)
        box(c,850,410,704,284,'955038',12)
        box(c,864,424,676,256,'255655',4)
        label(c,'CHESS CLUB',1202,507,84,cream)
        for i in range(8):
            for j in range(2):
                rect(c,1072+i*32,575+j*32,32,32,cream if (i+j)%2 else '69988b')
        P.clock(c,2.05,2.3,5.4,.19,red)
        for x,d in [(-1,'right'),(1,'left'),(0,'front')]:
            P.chair(c,x,3.7 if x else 4.46,red,d)
        f=L.front(kc.zy(3.12))
        P.table(f,0,3.7,1.52,1.16)
        for j in reversed(range(8)):
            for i in range(8):
                a,b=(i-4)*.108,3.268+j*.108
                P.hquad(f,a,a+.108,b,b+.108,.628,cream if (i+j)%2 else '754035',1)
        for i,j in [(0,6),(2,5),(3,4),(5,6),(6,7),(7,7),(4,3),(6,2),(2,1),(0,0),(4,0),(7,1)]:
            x,y=kc.pt((i-3.5)*.108,.63,3.322+j*.108)
            col=ink if j>=4 else cream
            h=48 if j in (0,7) else 31
            poly(f,[(x-12,y),(x-5,y-h+6),(x+5,y-h+6),(x+12,y)],col,2)
            oval(f,x,y-h+4,10,10,col,2)
            oval(f,x,y,13,4,col,2)


@place('zoo',kc,dict(omar=(-.84,3.36),hero=(-1.72,3.5),kevin=(.43,3.52),keeper=(1.65,3.7)),
       dict(bench=(3.23,4.15,'front')), [('bench',2.48,3.98,3.9,4.4)],4.8,
       dict(pool=(1200,844,1420),hold=(930,850,740)))
def zoo(L,o):
    """Penguin keeper's deck beside the pool."""
    c=L.ctx['mid']
    with kc.on():
        R.sky_layer(L,o['tod'],560,seed=21,sun=(1590,200,64))
        nature.ridge(L.ctx['far'],160,35,18,'91bbbf',5,snow='fff7ec')
        grad(c,0,630,2400,430,'2a96ae','98f8eb')
        for i in range(56):
            x,y=(i*283)%2400,670+(i*134)%307
            line(c,[(x,y),(x+36+i%6*14,y)],cream,4,.58)
        for i,(x,y,w,h) in enumerate([(40,775,630,420),(549,722,490,288),(900,746,410,125),
                                       (1700,726,530,232),(2080,760,630,472),(2380,815,490,257)]):
            rock(c,x,y,w,h,'8194a3',i)
            rock(c,x,y-h*.59,w*.76,h*.46,'eaf8fe',i)
        P.sidewalk(c,.9,4.8,'e9d8bd',.75)
        P.bench(c,3.23,4.15,1.5)
        for x in (314,756):
            box(c,x,468,38,557,'985234',4)
        box(c,215,405,657,215,teal,30,7)
        box(c,237,425,612,177,'215664',22,2)
        label(c,'PENGUINS',540,502,85,cream)
        for x in range(330,810,66):
            oval(c,x,567,12,7,gold,1)


def kevin(c,x,floor,h,t=0,pose='idle',d=1):
    """x is the starting point. Waddle advances 0.6 heights/sec. h includes feet."""
    if pose not in ('idle','waddle','look','held'):
        raise ValueError(pose)
    walk=pose=='waddle'
    phase=t*math.tau*1.6
    sway=math.sin(phase) if walk else 0
    x+=d*.6*h*t*walk
    c.save()
    c.translate(x,floor)
    c.scale(d*h/200,h/200)
    if pose!='held':
        oval(c,0,0,72,10,ink,0,.2,False)
    for a in (-1,1):
        step=a*math.cos(phase)*10 if walk else 0
        lift=max(0,a*sway)*13
        oval(c,26*a+step,-8-lift,24,9,'f4972b',3)
    c.translate(sway*9,-8)
    c.rotate(.11*sway)
    for a in (-1,1):
        c.save()
        c.translate(a*46,-87)
        c.rotate(-a*(.49+.16*math.sin(5*t)))
        oval(c,0,22,14,43,ink,3)
        c.restore()
    oval(c,0,-73,57,76,'17263d',3)
    oval(c,4,-60,46,60,'fffbef',2)
    c.translate(0,-140+2*math.sin(t*3))
    if pose=='look':
        c.rotate(-.38*(.7+.3*math.sin(4*t)))
    oval(c,0,0,58,54,ink,3)
    for a in (-1,1):
        oval(c,8+a*21,8,25,32,'fffaf1',0,1,False)
        eye=9+a*21
        oval(c,eye,2,7,10,ink,1)
        oval(c,eye+2,-1,2.8,3,'ffffff',0,1,False)
        oval(c,10+30*a,16,7,4,'ffb89d',0,1,False)
    poly(c,[(-6,14),(13,9),(30,16),(13,25)],'f59525',2)
    c.restore()
    return x,floor


HOLD=dict(motion_yaw=0,face_yaw=0,arms_front=True,reach={'l':(-.093,-.428),'r':(.093,-.428)})


def held(c,rig,t=0):
    a,b=rig['hands'].values()
    h=rig['h']*.355
    kevin(c,(a[0]+b[0])/2,(a[1]+b[1])/2+.34*h,h,t,'held')
    M._hands(c,dict(who=rig['who'],r=rig))


def penguins(put,t,tod,pose='idle',who='OMAR',d=1):
    if pose=='held':
        x,y=SL.marks('sn_zoo')['stand']['omar']
        def carry(c):
            rig=M.draw(c,'idle',who,x,y,t,scale=kc.ppm(y)/K.PPM,over=HOLD)
            held(c,rig,t)
        put(y,carry)
    elif pose:
        x,y=SL.marks('sn_zoo')['stand']['kevin']
        put(y,lambda c:kevin(c,x,y,.59*kc.ppm(y),t,pose,d))


LIVE['sn_zoo']=penguins

@place('engine',cs,dict(hero=(-1.86,3.12),crew=(1.9,3.2)),
       dict(driver=(.58,3.5,'front',1.39),passenger=(-.58,3.5,'front',1.39)),
       [('truck',-1.42,1.42,3.15,5.5)],4.65,dict(cab=(1200,582,1130)))
def engine(L,o):
    """Fire appliance seen head-on, with two raised cab seats."""
    city._street(L,o)
    c=L.ctx['mid']
    oval(c,1200,1189,571,55,ink,0,.45,False)
    box(c,756,270,888,852,red,62,9)
    box(c,786,324,828,447,ink,34,8)
    grad(c,805,345,790,410,'34445e','728b97')
    for d in (-1,1):
        x=1200+d*179
        box(c,x-126,490,252,254,'233044',36,6)
        box(c,x-87,440,174,96,'344057',26,4)
        box(c,x-118,706,236,42,'586877',12)
        box(c,1110+327*d,956,180,244,'1f2533',32,7)
        line(c,[(1200+d*432,397),(1200+d*518,397),(1200+d*518,552)],ink,22)
        box(c,1160+521*d,431,80,158,ink,17)
        box(c,1170+521*d,447,60,113,'748b94',14)
    box(c,963,212,474,68,ink,18)
    for i in range(6):
        box(c,971+77*i,218,72,52,'f04235' if i not in (2,3) else cream,9)
    f=L.front(1218)
    box(f,1184,326,32,380,ink,5)
    box(f,743,658,914,465,'c73332',24,8)
    box(f,750,761,900,71,gold,1,1)
    label(f,'FIRE & RESCUE',1200,728,74,cream)
    box(f,953,850,494,206,ink,22)
    for i in range(6):
        box(f,975,863+31*i,450,14,'bbc9cb',5)
    for d in (-1,1):
        x=1200+353*d
        box(f,x-80,849,160,181,ink,14)
        box(f,x-68,860,136,42,'f68732',8)
        oval(f,x,963,58,52,cream,5)
        oval(f,x,963,41,37,'ffe09f',3)
    box(f,724,1055,952,94,'d9e3e0',22,6)
    for x in (805,1490):
        box(f,x,1074,105,57,ink,8)
        oval(f,x+52,1102,31,22,'8a99ac',4)


DRIVE=dict(reach={'l':(-.131,-.428),'r':(.131,-.428)},motion_yaw=0,face_yaw=0,arms_front=True)


def driving(c,rig):
    """Use after=driving with over=DRIVE on the driver's sofa move."""
    a,b=rig['hands'].values()
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    r=abs(a[0]-b[0])/2
    line(c,[(x,y),(x,747)],ink,20)
    line(c,[a,b],ink,14)
    line(c,[(x+r*math.cos(i*.1),y+.48*r*math.sin(i*.1)) for i in range(64)],ink,15)
    oval(c,x,y,19,19,'475272',4)
    M._hands(c,dict(who=rig['who'],r=rig))


def rescue(put,t,tod,driver=None,flash=True):
    if driver:
        def seated(c):
            kw=A.on_seat(SL,'sn_engine','driver',driver)
            c.save()
            c.rectangle(1220,346,373,411)
            c.clip()
            rig=M.draw(c,'sofa',driver,t=t,over=DRIVE,**kw)
            driving(c,rig)
            c.restore()
        put(1160,seated)
    if flash:
        def light(c):
            for d in (-1,1):
                a=.5+d*.48*math.sin(10*t)
                halo(c,1200+d*155,239,234,182,'ff5429',a)
                rect(c,1131+d*154,227,137,30,cream,a)
        put(1220,light)


LIVE['sn_engine']=rescue
