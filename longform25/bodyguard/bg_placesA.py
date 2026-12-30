"""Kettle Lake School. Import before resolving a stage. Queue live(s) once."""
from math import sin, cos, pi
from functools import lru_cache
from random import Random
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label,floor_lines,wall_clock
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
sets,views,actions={},{},{}
ink,cream,mint,wood,red='353042','fff7dd','45877e','cf7842','ce493c'
def patch(c,p,col,a=1):poly(c,p,col,0,a,False)
def disc(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def room(key,points,seats=None,frames=None,cam=None,zone=(0,740,2400,1340)):
    cam=cam or R.Cam(380,2.55,1200)
    f=dict(wide=(1200,675,2400),medium=(1200,806,1480),close=(960,760,820),low=(1200,972,1320))
    f.update(frames or {})
    views[key]=f
    a,b,d,e=zone
    R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},
        [[cam.world(x,y) for x,y in ((a,b),(d,b),(d,e),(a,e))]],[],
        {k:(*cam.world(x,y),face,h) for k,(x,y,face,h) in (seats or {}).items()},
        framings=f,z_main=cam.yz(points['center'][1]))
    def reg(fn):
        sets[key]=fn
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info='Kettle Lake '+key)
        def draw(L,o):
            L.interior=True
            fn(L.ctx['mid'],o['tod'],o['variant'])
        return fn
    return reg
def live(s,t=None,**kw):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**kw)

def snow(c,x,y,w,h,sun=False,frame=True):
    c.save();c.rectangle(x,y,w,h);c.clip()
    grad(c,x,y,w,h,'84becd' if not sun else 'ffbf68','fffae4')
    rng=Random(37)
    for i in range(35):
        a=x+rng.random()*w;b=y+h*.76;r=rng.uniform(38,186)
        for j in range(3):
            z=b-r+j*r*.21;u=r*(.18+.052*j)
            patch(c,[(a,z),(a-u,z+r*.55),(a+u,z+r*.55)],'719798' if i%3 else '487b78')
            patch(c,[(a,z),(a-u*.79,z+r*.44),(a,z+r*.34),(a+u*.79,z+r*.44)],'f8ffff')
    grad(c,x,y+h*.76,w,h*.24,'ffffff','b4dbe0')
    for i in range(88):disc(c,x+rng.random()*w,y+rng.random()*h,rng.uniform(1,5),'ffffff',.9)
    halo(c,x+w*.6,y+h*.31,240,240,'fff7b4',.96 if sun else .49)
    disc(c,x+w*.6,y+h*.31,53,'fffce2')
    c.restore()
    if not frame:return
    for a in range(x,x+w,245):
        box(c,a,y,16,h,cream,1,2)
    box(c,x,y+103,w,15,cream,1,2)
    box(c,x-8,y+h,w+16,24,'598e86',5)
def floor(c,y):
    grad(c,0,y,2400,1350-y,'89aaa2','e8d7b4')
    floor_lines(c,y,1350,'617872',300,rows=(y+40,y+100,y+191,y+320,y+490,y+690),a=.48)
    box(c,-5,y-29,2410,30,'47776d',1)
def chair(c,x,y,m):
    c.save();c.translate(x,y);c.scale(m/250,m/250)
    oval(c,0,0,106,17,ink,0,.22,False)
    for a in (-66,66):line(c,[(a,0),(a,-213)],ink,12)
    box(c,-89,-230,178,88,mint,16,5)
    box(c,-93,-92.5,186,24,'e39b54',7,5)
    c.restore()
CAFE=dict(ben_seat=(410,1190,'right',.37),greta_seat=(856,1190,'left',.37),
          round_l=(1755,1080,'right',.37),round_r=(2185,1080,'left',.37))
@room('bg_cafe',dict(center=(1310,1190),hero=(1310,1190),left=(218,1310),right=(2060,1310),
      aisle=(1310,1100),step=(1510,1080),hatch=(835,680),otis=(1490,1140)),CAFE,
      dict(medium=(752,908,1504),close=(633,868,1020),round=(1840,815,1120),
           low=(1800,1012,1200),hatch=(800,395,1220)),zone=(0,648,2400,1340))
def bg_cafe(c,tod,v):
    sun=v=='sun';grey=v in ('grey','clouds') or tod=='storm'
    grad(c,0,0,2400,670,'64958c','e9edca')
    floor(c,650)
    for a in range(-140,1500,300):
        box(c,a,0,25,628,'77ab9d',0,1)
    box(c,135,152,1140,417,'34736b',14,6)
    grad(c,160,174,1090,355,'304450','ab8370')
    for i in range(11):
        x=190+i*96
        for j in range(5+i%4):box(c,x,459-j*11,78,15,cream,7,2)
        box(c,x,259,61,47,('ffb345','df6c3f','91b99a')[i%3],9)
        box(c,x-2,250,65,13,cream)
    box(c,157,305,1094,20,'714940')
    box(c,88,486,1238,50,'ffd08a')
    box(c,102,528,1204,120,mint)
    for x in range(120,1300,70):rect(c,x,532,9,110,'2a6159')
    box(c,409,76,605,119,'ffedbf',24,6)
    label(c,'KETTLE  LAKE  •  LUNCH',712,136,43,ink)
    wall_clock(c,1404,242,90,red)
    snow(c,1540,0,910,570,sun)
    box(c,1510,-10,43,646,'346b64')
    patch(c,[(1570,654),(2400,654),(2400,1260),(1300,1260)],'ffedaf',.62 if sun else .26)
    patch(c,[(1620,848),(2400,848),(2400,1140),(1510,1140)],'eab978')
    box(c,1510,1140,912,46,'975137',3)
    box(c,1508,1133,914,15,'ffdf96',3)
    if not grey:
        patch(c,[(1940,0),(2360,0),(2100,1126),(1518,1126)],'fff299',.34 if sun else .15)
        halo(c,1960,830,551,550,'ffcb52',.64 if sun else .28)
    else:rect(c,0,0,2400,1350,'455172',.28)

def kid(i):
    import bg_people
    return bg_people.KIDS[i]

def plank(c,x,y,w,h):
    for a in (x+22,x+w-48):box(c,a,y,26,h,ink,4)
    box(c,x,y,w,34,wood)
    box(c,x,y-28,w,42,'ffd184')
def tablefront(c,round_table):
    if round_table:
        oval(c,1970,1110,242,33,ink,0,.23,False)
        oval(c,1970,1102,136,23,ink,4)
        box(c,1942,911,56,194,'71514a')
        oval(c,1970,947,337,43,wood,5)
        oval(c,1970,923,337,43,'ffd88c',5)
        oval(c,1970,923,303,34,'ffe7ab',0)
    else:plank(c,44,988,1120,247)
ROWS=((708,12),(845,10),(1018,8))
@lru_cache(24)
def bank(row,mood,phase,target,cast):
    base,n=ROWS[row];m=(base-380)/2.55
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1512,552)
    c=cairo.Context(surf);c.translate(0,510-base)
    top=base-.60*m
    for j in range(n):chair(c,30+(j+.5)*1420/n,base,m)
    for j,who in enumerate(cast):
        i=j+sum(k for _,k in ROWS[:row])
        x=30+(j+.5)*1420/n
        d=(1 if target[0]>x else -1) if target else (1 if row%2==0 else -1)
        u=phase*.3+.31*i
        face=dict(motion_yaw=d*.62)
        if target:
            h=K.height(who,m/K.PPM)
            # Correct the standing head offset used by look_at for a seated rig.
            fy=base+M.sit(0,d,who)['root_y']*h
            face=A.look_at(face,who,x,fy,m/K.PPM,target)
        if mood=='laugh':face.update(emo='happy',mouth=.52+.36*sin(7*u),face_roll=.11*sin(9*u))
        if mood=='freeze':
            face.update(emo='surprise',mouth=.17,reach=M.table(.44+.08*(i%3),d,who)['reach'])
        if mood=='clap':face.update(emo='smile',reach=M.clap(phase*.066+.21*i,d,who)['reach'])
        seat=A._seat(x-d*.05*K.height(who,m/K.PPM),base-.37*m,base)
        rig=M.draw(c,'table',who,seat=seat,scale=m/K.PPM,t=u,
                   d=d,eat=mood=='eat',over=face)
        if mood=='freeze':
            a,b=rig['hands'][M.lead(d)[0]]
            line(c,[(a,b),(a+d*.115*m,b-.097*m)],ink,5)
            line(c,[(a,b),(a+d*.115*m,b-.097*m)],'f4f2e7',2)
            oval(c,a+d*.115*m,b-.097*m,.046*m,.028*m,'f4f2e7',1)
        if mood=='eat':
            a,b=rig['hands'][M.lead(d)[0]]
            poly(c,[(a-12,b),(a+12,b),(a,b-16)],'ffe995',2)
    plank(c,-18,top,1510,base-top+13)
    for j in range(n):
        x=30+(j+.5)*1420/n
        oval(c,x,top-13,.22*m,.045*m,cream,2)
        oval(c,x,top-16,.16*m,.035*m,'ce5a38',1)
        box(c,x-.34*m,top-.24*m,.11*m,.2*m,cream,3,2)
        rect(c,x-.34*m,top-.19*m,.11*m,.05*m,red)
    return surf

def cafe_live(put,t,tod,v,mood='eat',crowd=True,look=None,target=None,empty=(),fill=(),tables=True,**kw):
    target=target if target is not None else look
    if isinstance(mood,tuple):mood,target=mood
    if target is None and mood!='eat':target=(620,835)
    if isinstance(target,(float,int)):target=(target,805)
    if target is not None:target=tuple(round(q/32)*32 for q in target)
    phase=0 if mood in ('freeze','look') else int(t*(15 if mood=='clap' else 3.333))%(4 if mood=='clap' else 8)
    if crowd:
        start=0
        for row,(base,n) in enumerate(ROWS):
            surf=bank(row,mood,phase,target,tuple(kid(j) for j in range(start,start+n)))
            def blit(c,q=surf,y=base-510):
                c.save();c.set_source_surface(q,0,y);c.rectangle(0,y,q.get_width(),q.get_height());c.fill();c.restore()
            put(base,blit);start+=n
    if not tables:return
    if fill is True:fill=CAFE
    for i,name in enumerate(CAFE):
        x,y,_,_=CAFE[name]
        if tables in ('round','long') and name.startswith('round')!=(tables=='round'):continue
        put(y-1,lambda c,x=x,y=y:chair(c,x,y,(y-380)/2.55))
        if fill and name in fill and name not in empty:
            who=kid(30+i)
            place=A.on_seat(SL,'bg_cafe',name,who)
            def extra(c,w=who,k=place,x=x,y=y):
                d=k['d']
                over={}
                if target:
                    h=K.height(w,k['scale'])
                    over=A.look_at(dict(motion_yaw=.55*d),w,x,y+h*M.sit(0,d,w)['root_y'],k['scale'],target)
                if mood=='freeze':over.update(emo='surprise',mouth=.17)
                if mood=='laugh':over.update(emo='happy',mouth=.5+.3*sin(7*t))
                if mood=='clap':over.update(emo='smile',reach=M.clap(t,d,w)['reach'])
                M.draw(c,'table',w,t=0 if mood=='freeze' else t,eat=mood=='eat',over=over,**k)
            put(y,extra)
    if tables!='long':put(1128,lambda c:tablefront(c,True))
    if tables!='round':put(1243,lambda c:tablefront(c,False))
actions['bg_cafe']=cafe_live

@room('bg_hall',dict(center=(1200,1120),left=(978,1120),right=(1400,1120),hero=(978,1120),
       entry_l=(1000,1280),entry_r=(1400,1280),locker=(580,880),door=(1925,870),far=(1200,834),front=(1200,1260)),
       frames=dict(high=(1200,669,2130),locker=(550,566,1090),close=(1180,725,915)),zone=(0,810,2400,1340))
def bg_hall(c,tod,v):
    grad(c,0,0,2400,820,'649d98','e5f0c9')
    floor(c,805)
    box(c,-10,50,2420,29,cream)
    for x in (344,1200,2058):
        halo(c,x,99,390,223,'fffabe',.55)
        box(c,x-290,92,580,37,'fffbe3',16)
    for i in range(13):
        x=7+182*i
        if 9<=i<=11:continue
        box(c,x,294,181,503,'286760',6,5)
        if i==3 and v!='intact':
            grad(c,x+10,307,160,473,'273543','47746d',True)
            box(c,x+10,414,160,14,'90c3b2',2)
            for j,col in enumerate((red,cream,'bb7935')):
                box(c,x+25,390-j*23,119,22,col,3)
            for y in (338,693):
                box(c,x-5,y,25,49,'b7cfc6',3)
                line(c,[(x+15,y+8),(x+29,y-4)],ink,6)
            continue
        box(c,x+6,303,168,484,('79c5ae','7ebdb0','6ab7a6')[i%3],7)
        box(c,x+54,328,72,36,cream,4)
        label(c,str(201+i),x+90,346,25,ink)
        for j in (386,402,418,708,724,740):
            line(c,[(x+48,j),(x+133,j)],'326661',8)
        box(c,x+21,508,24,77,cream,6)
        disc(c,x+33,530,8,ink)
        if i in (1,5,7):
            box(c,x+94,494,56,86,'ffdc82')
            line(c,[(x+105,524),(x+139,524)],wood,5)
            line(c,[(x+105,544),(x+127,544)],wood,5)
    box(c,1652,243,501,559,'554140')
    for x in (1667,1904):
        box(c,x,260,232,535,'c27c48')
        box(c,x+31,297,170,220,'92cecc')
        patch(c,[(x+35,452),(x+195,312),(x+195,369),(x+35,509)],cream,.5)
        box(c,x+14,571,204,24,cream)
    box(c,1740,175,312,78,mint)
    label(c,'GYM',1896,214,48,cream)
    wall_clock(c,1200,218,65,red)
@lru_cache(54)
def hall_kid(i,y,d,startled):
    # Individual transparent cels let three rows part at independent speeds.
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,316,624)
    c=cairo.Context(surf)
    M.draw(c,'idle',kid(i),158,589,t=i*.21,d=d,scale=SL.ppm('bg_hall',y)/K.PPM,
           over=dict(emo='surprise' if startled else 'neutral',look=(d*.75,0),lean=-d*.055 if startled else 0))
    return surf

def hall_live(put,t,tod,v,open=0,crowd=True,look=1200,**kw):
    if not crowd:return
    if isinstance(look,(tuple,list)):look=look[0]
    for j,y in enumerate((857,988,1156)):
        q=max(0,min(1,open*1.6-.3*j));q=q*q*(3-2*q)
        for side in (-1,1):
            for k in range(4):
                i=8*j+4*(side==1)+k
                x=1200+side*(111+273*k+(420-79*k)*q+41*(j%2))
                d=1 if look>x else -1
                cel=hall_kid(i,y,d,q>.1)
                def draw(c,x=x,y=y,cel=cel):
                    c.save();c.translate(round(x),y)
                    c.set_source_surface(cel,-158,-589);c.rectangle(-158,-589,316,624);c.fill();c.restore()
                put(y,draw)
actions['bg_hall']=hall_live

def chalk(c,text,x,y,size,heavy=True):
    # Square capitals with broken chalk grain. Anchor at the centre.
    c.save()
    c.select_font_face('DejaVu Sans Mono',cairo.FONT_SLANT_NORMAL if heavy else cairo.FONT_SLANT_ITALIC,
                       cairo.FONT_WEIGHT_BOLD if heavy else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    a,b,w,h,*_=c.text_extents(text)
    c.move_to(x-a-w/2,y-b-h/2);c.text_path(text);c.clip()
    rect(c,x-w,y-h,2*w,2*h,'fff4ce',.94)
    rng=Random(122)
    for i in range(int(w*h/140)):
        u=x+rng.uniform(-w/2,w/2);z=y+rng.uniform(-h/2,h/2)
        line(c,[(u,z),(u+4,z-2)],'873a2d',1.6,.42)
    c.restore()
def pipe(c,points,w):
    line(c,points,ink,w+8);line(c,points,'8d5546',w)
    line(c,[(x-w*.17,y-w*.17) for x,y in points],'e29453',w*.33)
CRATES=dict(crate=(913,1070,'right',.37),crate_r=(1250,1070,'left',.37))
@room('bg_boiler',dict(center=(1300,1150),hero=(960,1150),left=(960,1150),right=(1650,1150),
      wall=(1640,945),hide=(692,970),fire=(430,1210)),
      CRATES,
      dict(wall=(1690,493,1420),tiny=(1695,798,650),fire=(466,700,930),
           close=(1084,767,840),medium=(1100,826,1630)),zone=(0,925,2400,1340))
def bg_boiler(c,tod,v):
    rng=Random(62)
    rect(c,0,0,2400,940,'593a39')
    for j in range(10):
        for k in range(-1,13):
            x=k*205+102*(j%2);y=j*92
            box(c,x,y,200,87,rng.choice(('934a39','894137','964e41','9a5341')),8,0)
            rect(c,x+7,y+3,185,5,'ffa662',.24)
    grad(c,0,924,2400,426,'654039','bf7751')
    floor_lines(c,922,1350,'53302a',380,rows=(997,1120,1290),a=.45)
    box(c,-8,897,2416,32,'543338')
    halo(c,370,742,940,940,'ff771d',.62)
    pipe(c,[(350,511),(350,291),(925,291),(925,106),(2460,106)],63)
    pipe(c,[(576,797),(826,797),(826,0)],32)
    for a in (1002,1530,2115):box(c,a,63,41,87,'b46e42')
    for j in range(6):
        x=922-j*184;y=j*81-20
        box(c,x,y,184,165,'704234')
        box(c,x-8,y,208,29,'c07a48')
    line(c,[(-80,608),(1300,0)],ink,58)
    line(c,[(-80,608),(1300,0)],'97503a',46)
    halo(c,1685,411,790,620,'ffab56',.22)
    for j,(txt,y,size) in enumerate([('IS ANYBODY HERE?',281,118),('YES',443,98),
                                     ('NOT ANY MORE',613,117),('is anybody here?',811,42)]):
        if j<=int(v[-1] if v[-1:].isdigit() else 0):
            chalk(c,txt,1694,y,size,j%2==0)
    for x,y,_,_ in CRATES.values():
        oval(c,x,y,180,26,ink,0,.35,False)
        box(c,x-156,y-100,312,100,'844326',4,5)
        for j in range(6):box(c,x-152+j*51,y-96,50,93,'cc7a43',2,2)
        for z in (y-99,y-21):
            box(c,x-157,z,314,23,'f3a95a',3)
            for a in (-137,137):disc(c,x+a,z+12,4,ink)
    boiler(c)
def boiler(c,shadow=True):
    if shadow:oval(c,376,1048,354,48,ink,0,.45,False)
    for a in (161,539):box(c,a,957,79,90,ink)
    box(c,61,371,622,628,'9a4125',119,8)
    box(c,76,378,557,595,'dc6229',109,0)
    box(c,132,425,66,504,'ff9c42',33,0)
    for y in (484,886):
        box(c,42,y,661,43,'683c38')
        for i in range(10):disc(c,76+i*65,y+21,9,'e89653')
    for r,col in ((160,ink),(146,'ffbc64'),(126,'773435'),(108,'371e2c')):
        disc(c,368,704,r,col)
    for i in range(10):disc(c,368+137*cos(i*.628),704+137*sin(i*.628),6,ink)
    disc(c,379,430,61,ink);disc(c,379,430,51,cream)
    for j in range(7):
        a=pi+j*pi/6
        line(c,[(379+r*cos(a),430+r*sin(a)) for r in (33,43)],ink,4)
    line(c,[(379,437),(402,400)],red,6)
    disc(c,379,437,7,ink)
def boiler_live(put,t,tod,v,fire=1,**kw):
    def burn(c):
        c.save();c.arc(368,704,106,0,2*pi);c.clip()
        grad(c,259,596,218,219,'50202b','ff771a')
        for i in range(12):
            x=265+(i%6)*40
            h=(151 if i<6 else 87)+26*sin(6*t+i*17)
            patch(c,[(x-47,814),(x+13*sin(i+5*t),814-h),(x+43,814)],'ff9b26' if i<6 else 'ffeb80')
        c.restore()
        halo(c,368,715,373,361,'ff9d2c',fire*(.31+.04*sin(5*t)))
    put(1049,lambda c:boiler(c,shadow=False))
    if fire:put(1050,burn)
actions['bg_boiler']=boiler_live

def school(key,source,variants,frames,extra):
    """Preserve library camera, furniture masks and alternate-angle marks."""
    from copy import deepcopy
    views[key]=R.FRAMES[key]=frames
    for suffix in variants:
        old,new=source+suffix,key+suffix
        m=S.MARKS[new]=deepcopy(marks(old))
        S.WALK[new]=deepcopy(walk(old))
        for name,(x,y) in extra.items():
            m['stand'][name]=(x,y)
            if source in R.CAMS:m['world'][name]=R.CAMS[source].world(x,y)
            m['hs'][name]=round(SL.hs_at(old,y))
            m.setdefault('ppm',{})[name]=SL.ppm(old,y)
    if source in R.CAMS:
        for table in (R.CAMS,R.FLOORS,R.BLOCKS):table[key]=table[source]
    R.ENGINE_SETS.add(key);R.MODULE[key]=__file__
    def reg(fn):
        sets[key]=fn
        S.stage(key,native=True,info='Kettle Lake '+key)(fn)
        return fn
    return reg

@school('bg_class','classroom',('','+board'),
        dict(wide=(1200,675,2400),medium=(1200,854,1590),close=(1200,791,837),low=(1200,1010,1200),
             board=(1200,623,1100)),dict(left=(988,1240),right=(1412,1240),hero=(988,1240)))
def bg_class(L,o):
    pal=dict(S.PALS['classroom'][0],chair='559786',desk='efbb76',wall='f7efd9',
        side='c0ddce',trim='87583d',board='285850',accent='c76744',floor=('e5c493','cca475'))
    S.DRAW['classroom'](L,dict(o,pal=pal))
    # Re-glaze only the library window openings in winter.
    def winter(L):
        c=L.ctx['far']
        for z in (3.2,4.8,6.4):
            pts=[S.pt(-5,h,d) for h,d in ((1,z),(2.45,z),(2.45,z+1.1),(1,z+1.1))]
            c.save();c.move_to(*pts[0])
            for pt in pts[1:]:c.line_to(*pt)
            c.close_path();c.clip()
            snow(c,-340,420,900,490,frame=False)
            c.restore()
            line(c,[S.pt(-5,h,z+.55) for h in (1,2.45)],'ffffff',7)
            line(c,[S.pt(-5,1.725,d) for d in (z,z+1.1)],'ffffff',6)
    L.post.append(winter)
    if o['variant']!='board':
        x,y=marks('bg_class')['props']['noticeboard']
        box(L.ctx['mid'],x-162,y-97,324,40,mint,6)
        label(L.ctx['mid'],'KETTLE LAKE',x,y-77,25,cream)
    halo(L.ctx['near'],135,435,910,788,'fff5b8',.21)
def class_live(put,t,tod,v,lesson='',**kw):
    if lesson and v=='board':
        x,y,w,h=marks('bg_class+board')['board_rect']
        put(690,lambda c:chalk(c,lesson,x+w/2,y+h*.4,min(52,w*1.4/len(lesson))))
actions['bg_class']=class_live

@school('bg_gym','gym',('',),dict(wide=(1200,675,2400),medium=(1200,731,1550),
        close=(1200,810,870),low=(1200,976,1300)),dict(left=(1005,1064),right=(1395,1064)))
def bg_gym(L,o):
    S.DRAW['gym'](L,o)
    c=L.ctx['far']
    import sets_academy as gym
    with gym.GY.on():
        for xm in (4.6,7.0):
            R.arch_window(L,'far',xm,2.9,1.7,2.4,gym.GY_Z,o['tod'],'sky',seed=int(60+xm))
        for z in (5.,7.4,9.8):
            for side in (-1,1):
                R.side_arch(L,side*gym.GY_HW,z,z+1.6,2.9,5.2,o['tod'],'sky',int(z*11+side))
    x,y=gym.GY.P2(0,5.35,gym.GY_Z)
    for u in (x-202,x+202):
        poly(c,[(u-53,y-41),(u+53,y-41),(u+53,y+94),(u,y+134),(u-53,y+94)],mint,4)
        box(c,u-58,y-46,116,13,'f2bc50')
        label(c,'K',u,y+26,66,cream)
        line(c,[(u-41,y+82),(u,y+111),(u+41,y+82)],'ffca70',9)
    box(c,x-135,y-57,270,110,mint,22,4)
    label(c,'KETTLE LAKE',x,y-14,34,cream)
    label(c,'ATHLETICS',x,y+23,24,'ffcc60')
    halo(L.ctx['near'],250,487,935,702,'ffcd80',.2)

def gym_live(put,t,tod,v,team=False,**kw):
    if team:
        for i,x in enumerate((550,724,874,1526,1676,1850)):
            y=871+abs(x-1200)*.095
            put(y,lambda c,x=x,y=y,i=i:M.draw(c,'idle',kid(24+i),x,y,d=1 if x<1200 else -1,
                t=t+i*.18,scale=SL.ppm('bg_gym',y)/K.PPM,over=dict(emo='surprise')))
actions['bg_gym']=gym_live
