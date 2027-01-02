"""Daisy interiors. Queue live(scene, **options) once, then class_sit(frame,mood)."""
from math import pi,sin,cos
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import rect,box,poly,oval,grad,label,line,halo
from gatekit import Gate
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
sets,views,angles,chairs,points={},{},{},{},{}
ink='343135'
cream='fff0c8'
cam=R.Cam(260,2.65,1500)
def clamp(u):return max(0,min(u,1))
def fill(c,p,col,a=1):poly(c,p,col,0,a,False)
def disc(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def layout(angle):
    for r in range(1,6):
        for j in range(1,7):
            if angle=='back':
                y=[819,903,1005,1130,1280][r-1]
                x=1200+(j-3.5)*.96*cam.ppm(y)
            elif angle in ('row','close'):
                y=1155-(j-1)*78
                x=880+(r-3)*1.79*cam.ppm(y)+(j-1)*206
                if angle=='close':x=850+(r-3)*3610+(j-1)*369
            else:
                y=[1280,1130,1005,903,819][r-1]
                x=1200+(3.5-j)*.96*cam.ppm(y)
                if angle=="door":x+=.45*(y-800)+48
            yield f'r{r}c{j}',(x,y)
def register(key,angle):
    angles[key]=angle
    p=dict(center=(1200,1100),left=(760,1100),right=(1640,1100),hero=(980,1100))
    v=dict(wide=(1200,675,2400),medium=(1200,784,1500),close=(980,724,850),low=(1200,980,1240))
    seats={}
    if angle=='tower':
        p.update(window=(1730,1030),door=(1140,966),stairs=(2130,1110),lost=(590,1090))
        v.update(window=(1730,604,922),door=(1140,677,1220),lost=(554,700,1100),stairs=(1810,1000,1160))
    elif angle=='corridor':
        p.update(door=(1460,984),step=(1460,1080),peek=(1310,1020))
        v.update(door=(1460,686,1260),close=(1370,732,924))
    else:
        seats=dict(layout(angle))
        x,y=seats['r3c1']
        seats.update(ben=(x,y),remy=seats['r3c2'])
        p.update(ben=(x,y),remy=seats['remy'],aisle=(x-205,y),teacher=(1180,782),
                 board=(670,756),door=(2080,756),step=(2080,808),window=(x+160,y))
        v.update(door=(2050,548,700),back=(1200,675,2400),board=(1070,460,1310),
                 row=(x-90,y-cam.ppm(y),min(1540,2*(2400-x+90))),
                 close=(x,y-cam.ppm(y),min(840,2*(2400-x))),desk=(1200,880,1600),
                 case=(1230,640,550),front=(1200,675,2400))
        if angle in ('row','close'):
            p.update(aisle=(x-341,y),teacher=(x-345,y),window=(x+237,y))
            v.update(row=(1150,740,2130),close=(x,759,1000),pair=(1030,786,1520))
        if angle=='front':v.update(medium=(1200,764,1930))
        if angle=='desk':v.update(case=(1220,1110,834))
        if angle=='door':
            v.update(close=(1920,702,840),row=(1610,706,1480))
            p.update(door=(262,1270),step=(456,1210))
        if angle=='back':
            p.update(teacher=(1190,753),aisle=(x+144,y),window=(x-137,y))
            v.update(door=(2010,540,780),board=(1070,420,1300),row=(752,719,1460))
    views[key],chairs[key],points[key]=v,seats,p
    R.register(key,cam,{k:cam.world(*xy) for k,xy in p.items()},
        [[cam.world(x,y) for x,y in [(0,700),(2400,700),(2400,1350),(0,1350)]]],[],
        {k:(*cam.world(x,y),'left' if angle in ('row','close') else 'front',.26 if '_old' in key else .38)
         for k,(x,y) in seats.items()},framings=v,z_main=cam.yz(1100))
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    @S.stage(key,native=True,info='Room Nine • '+angle)
    def draw(L,o):
        shell(L.ctx['mid'],angle,state(key,o['tod'],o['variant']))
    sets[key]=draw
for base in ('dy_room9','dy_room9_old'):
    for a in ('front','back','door','row','desk','close'):
        register(base+('' if a=='front' else '_'+a),a)
register('dy_corridor','corridor')
register('dy_tower_in','tower')
def state(key,t,v):
    return 'old' if '_old' in key else v or t
def reaction(m,i,u,side):
    if isinstance(m,dict):return dict(m)
    m=m.lower()
    if m in ('mixed','noisy','normal'):
        # Keep six separate reactions legible across the nearest desks.
        m=('giggle','whisper','shock','sad','startled','focused',
           'smile','surprise','fear','blush','watch','whisper')[(i+i//12)%12]
        if m=='startled':
            return dict(emo='scared',mouth=.19,look=(-.54,-.4),face_roll=-.12,shrug=.02)
    pulse=sin(u*8+i*2.3)
    d=1 if i%2 else -1
    if m=='whisper':
        return dict(emo='focused',face_yaw=.46*d if not side else -.78,look=(.75*d,.03),lean=.079*d,
                    mouth=.20+.15*pulse,face_roll=.084*d)
    if m in ('giggle','laugh'):
        return dict(emo='happy',mouth=.51+.19*pulse,blink=.94,face_roll=.09*pulse,shrug=.018*pulse)
    if m in ('fear','scared'):
        # Keep the direction of the shared look, vary how each pupil reacts.
        j=(i*5+i//6)%6
        return dict(emo=('scared','surprise','focused','scared','shock','sad')[j],
                    mouth=(.24,.35,.02,.08,.46,.05)[j]+.015*pulse,
                    look=(.24*d,-.47+.03*j),lean=-d*(.02+.014*j),
                    face_roll=.032*d*(j-2),shrug=.006*(j%3))
    return dict(emo={'watch':'focused','polite':'smile','gasp':'shock'}.get(m,m),
                mouth=.43 if m in ('shock','surprise','gasp') else .12 if m=='happy' else 0,
                face_roll=.045*sin(i*2.3+u))
def chair_shift(angle,u):
    # Metres in the projected plate. The desk stays put.
    return (.37*u,0) if angle in ('row','close') else (0,(.12 if angle=='back' else -.12)*u)
def _seat_move(s,who,move,seat,d,t,opts,wear,delta):
    # Preserve Scene's rig tracking, including the moving physical contact during c07_n5.
    if who!='REMY' and not delta:
        s.seat(who,move,seat,d=d,t=t,over=opts,wear=wear)
        return
    place=A.on_seat(SL,s.stage,seat,who,d)
    m=place['scale']*K.PPM
    if delta:
        dx,dy=delta
        q=place['seat']
        place['seat']=A._seat(q[0]+dx*m,q[1]+dy*m,q.floor+dy*m)
    def draw():
        from dy_people import shoe_order
        p=M.pose(move,t,d,who)
        p.update(s._face(who,opts)(p))
        order=K.I._limb_order(0 if wear['view']=='back' else p['motion_yaw'])
        token=shoe_order.set(list(order) if who=='REMY' else None)
        try:
            return M.draw(s.c,move,who,t=t,p=p,wear=wear,**place)
        finally:
            shoe_order.reset(token)
    s.q.at(SL.seat(s.stage,seat)['floor'] if delta else A.seat_y(who,place),s._keep(who,draw))
def class_sit(f,mood="mixed",skip=(),kids=None,slide=0,rows=None,occupants=None,**pose):
    """skip uses character IDs, 1-based seat numbers or r3c1 names. mood(i) starts at 0."""
    s=getattr(f,'s',f)
    key,tod,v=SL.parse(s.stage)[:3]
    st=state(key,tod,v)
    lid=getattr(getattr(s,'shot',None),'line',{}).get('id','')
    old='_old' in key
    shifts=s._room9_shifts=getattr(s,'_room9_shifts',{})
    if kids is None:
        from dy_people import KIDS,OLD
        kids=OLD if old else KIDS
    names=list(kids)[:28]
    names[12:12]=['CROW7','PLUM7'] if old else ['BEN','REMY']
    if st=='new':
        names[12:15]=['NEWGIRL','REMY','BEN']
    if rows is not None:s._room9_rows=set(rows)
    scarf=pose.pop('scarf',st not in ('new','last') and not lid.startswith(('c05','c06','c07','c08')))
    ear=pose.pop('pencil_ear',lid.startswith('c01_') and lid not in ('c01_n8','c01_n9'))
    for i,((seat,(x,y)),who) in enumerate(zip(layout(angles[key]),names)):
        if rows is not None and int(seat[1]) not in s._room9_rows:continue
        who=(occupants or {}).get(seat,who)
        if not who or who in skip or who.lower() in skip or seat in skip or i+1 in skip:continue
        side=angles[key] in ('row','close')
        rear=angles[key]=='back'
        if x < -310 or x > 2710:continue
        m=mood(i) if callable(mood) else mood
        if isinstance(m,(list,tuple)):m=m[i%len(m)]
        if isinstance(m,str) and m.lower() in ('mixed','noisy','normal'):
            m={'BEN':'fear','CROW7':'sad','PLUM7':'focused'}.get(who,m)
            if st=='new':m='shame' if who=='NEWGIRL' else ('happy','smile','focused')[i%3]
        m=reaction(m,i,s.u,side)
        opts=dict(mouth=0,no_shadow=True)
        if side and M.legs(who)["hip"]<.34:
            # Settle short-legged pupils slightly deeper on the wooden seat.
            opts["root_y"]=M.legs(who)["hip"]-M.seat_top(who)-.022
        if not side:
            # The physical chair is fixed. Let shorter shins reach its floor line.
            delta=(.26 if old else .38)*K.PPM/K.height(who)-M.SOFA_SEAT(who)
            opts['ankles']={h:(dx,delta-M.SOLE) for h,dx in [('l',-.085),('r',.085)]}
            opts['look']=((1200-x)*.0005,-.11)
        opts.update(m)
        if opts.get('emo')=='laugh':opts.setdefault('blink',.82);opts['mouth']=.76
        if slide:
            dx,dy=chair_shift(angles[key],clamp(slide(i) if callable(slide) else slide))
            shifts[seat]=(dx,dy)
        opts.update(pose)
        if opts.get("emo")=="fear":opts["emo"]="scared"
        # Kit laugh bobs the entire standing rig. Keep seated hips planted.
        if "bob" in opts:
            opts["shrug"]=opts.get("shrug",0)-opts.pop("bob")/K.height(who,cam.ppm(y)/K.PPM)
        wear=dict(view='back' if rear else 'front')
        if who=='REMY' and scarf:wear['scarf']='ff7926'
        if who=='BEN':opts['pencil_ear']=ear
        _seat_move(s,who,'sit' if side else 'sofa',seat,-1 if side or x>1200 else 1,
                   s.u+i*.173,opts,wear,shifts.get(seat))
def live(f,t=None,**o):
    s=getattr(f,'s',f)
    key,tod,v=SL.parse(s.stage)[:3]
    if key not in sets:return
    a=angles[key]; st=o.get('state',state(key,tod,v))
    lid=getattr(getattr(s,'shot',None),'line',{}).get('id','')
    if lid in ('c01_n1','c01_c1','c01_n2','c01_n3','c01_n4','c07_n8'):o.setdefault('case',False)
    if lid in ('c07_b2','c07_n5','c07_c1','c07_n6','c07_b3','c07_n7','c07_c2'):o.setdefault('inside','stub')
    if lid in ('c08_n9','c08_n10'):o.setdefault('inside','fit')
    if lid=='c01_n1':o.setdefault('board','')
    if 'rows' not in o:o['rows']=getattr(s,'_room9_rows',range(1,6))
    u=s.u if t is None else t
    def put(z,fn,*args):
        def draw(c):
            c.save()
            fn(c,*args)
            c.restore()
        s.put(z,draw)
    put(1,interior,a,st,u,o)
    o['_shifts']=s._room9_shifts=getattr(s,'_room9_shifts',{})
    for seat,(x,y) in chairs[key].items():
        if seat in ('ben','remy') or int(seat[1]) not in o['rows']:continue
        if -300<x<2700 and o.get('desks',True):
            put(y-1,furniture,x,y,a,st,False,seat,o)
            put(y+42,furniture,x,y,a,st,True,seat,o)
    if a=='door':put(1700,threshold,o)
    if st=='dawn' and a not in ('tower','corridor'):put(2,nightwash,u,o)
    if a in ('back','desk') and o.get('teacher_desk',True):
        put(1500 if a=='desk' else 796,teacher,a,st,o,u)
def threshold(c,o):
    # Near jamb and brass strike seen from the hall looking into Room Nine.
    rect(c,0,0,201,1350,'422e2d')
    for x,w,col in [(0,133,'833e26'),(121,20,'ca7742'),(144,14,'8d412a'),(175,11,'a2623f')]:
        rect(c,x,0,w,1350,col)
    box(c,139,689,51,151,'c98a47',8)
    box(c,150,736,31,61,'40292c',3)
    for y in (705,826):disc(c,164,y,6,ink)
    fill(c,[(200,0),(425,0),(219,1350),(200,1350)],'48222a',.14)
def nightwash(c,u,o):
    rect(c,0,0,2400,1350,'132842',.14)
    halo(c,811,739,592,760,'beebff',.16)
    motes(c,373,0,361,u,'dawn',o)
def door(c,x,y,u,t,tower=False,through=None):
    p=cam.ppm(y); w=1.06*p; h=1.98*p
    g=Gate(x-w/2,x+w/2,y,y-h,eye_y=260,post_w=16,post_over=12)
    rect(c,x-w/2,y-h,w,h,'333641' if tower else 'f9d39e')
    rect(c,x-w/2,y-h*.51,w,h*.51,'56786e')
    g.floor_strip(c,'b78960',h=h*.16)
    if through and u>0:g.opening(c,through)
    g.posts(c,'603e38',lintel=True)
    b=clamp(u)*pi*.5
    g.leaf(c,b,'794633' if tower else 'aa5431',planks=6,brace=False)
    (_, _),(fx,ft),(bx,by),_=g.leaf_quad(b)
    if tower:
        for h0 in (.13,.83):
            y0=y-h+h0*h
            y1=ft+h0*(by-ft)
            x0=x-w/2
            line(c,[(x0-8,y0),(x0+.43*(fx-x0),y0+.43*(y1-y0))],'342b35',21)
            disc(c,x0,y0,6,'db9f55')
            disc(c,x0+.37*(fx-x0),y0+.37*(y1-y0),5,'db9f55')
    else:
        if u<.96:
            disc(c,fx-.09*w*cos(b),(ft+by)/2,9,'edb859')
        box(c,x-46,y-h-78,92,57,cream,5)
        label(c,'9',x,y-h-32,45,ink)
        if t=='dawn':halo(c,x,y,w*.68,26,'fff7b1',.95)
def furniture(c,x,y,a,t,front,seat,o):
    p=cam.ppm(y)
    c.translate(x,y);c.scale(p/300,p/300)
    rear=a=='back'
    side=a in ('row','close')
    wood='975532' if t=='old' else 'bf713d'
    steel='693f29' if t=='old' else '344547'
    old=t=='old'
    h=78 if old else 114
    if t=='dawn':
        wood='604445'
        steel='1f303e'
    dx,dy=o['_shifts'].get(seat,(0,0))
    if not front or rear:c.translate(300*dx,300*dy)
    if not front:
        shadow=83 if rear or side else -83
        fill(c,[(-97,-14),(97,-14),(97+shadow,46),(-94+shadow,46)],'452821',.13)
        oval(c,0,1,129,21,'452821',0,.25,False)
        if side:oval(c,-141-300*dx,3,102,17,'452821',0,.23,False)
        for j in (-1,1):box(c,j*57-7,-h-90,14,h+92,steel,4,2)
        box(c,-76,-h,152,17,wood,5)
    if front==rear:
        c.translate(0,-h+114)
        box(c,-73,-235,146,91,wood,14)
        rect(c,-63,-227,126,6,'fbc27b',.58)
        for j in (-1,1):disc(c,55*j,-186,4,steel)
        if rear:
            for j in (-1,1):box(c,53*j-6,-145,12,h+33,steel,4,2)
            box(c,-73,-116,146,18,wood,4)
        return
    if rear:c.translate(-300*dx,-300*dy)
    c.translate(-143 if side else 0,-40 if rear else 0)
    if old:c.scale(1,.68)
    w=99 if side else 127
    for j in (-1,1):
        box(c,j*(w-18)-8,-206,16,218,steel,3,2)
        rect(c,j*(w-18)-5,-206,4,210,'ffffff',.27)
    box(c,-w+9,-208,2*w-18,84,wood,5)
    rect(c,-w+11,-206,2*w-22,14,'633c2e',.48)
    for j in (-1,1):disc(c,j*(w-24),-171,4,steel)
    box(c,-w,-229,2*w,31,'8a482b',6)
    poly(c,[(-w,-216),(-w+14,-245),(w-14,-245),(w,-216)],'c4834c' if t=='old' else '977e76' if t=='dawn' else 'f6bc72',2)
    line(c,[(-w+3,-214),(w-3,-214)],'ffda98',4)
    for j in range(3):
        rect(c,-w+29+23*j,-185+14*j,37+9*j,2,'7c402a',.25)
    if seat in ('r1c3','r1c6','r3c4','r2c1','r4c2') and not old:
        x=w-34
        line(c,[(x-14,-148),(x-17,-181),(x,-191),(x+16,-178),(x+14,-148)],ink,6)
        box(c,x-37,-160,74,131,'884338',18)
        box(c,x-31,-106,62,64,'c16b42',11)
        rect(c,x-24,-95,48,6,'f5b04d')
        box(c,x-17,-143,34,16,cream,4,1)
    if int(seat[-1])+int(seat[1])!=4:
        fill(c,[(-51,-220),(-42,-242),(39,-242),(48,-220)],cream)
        for i in range(3):rect(c,-35,-238+i*6,51-i*4,2,'947f66',.58)
def teacher(c,a,t,o,u):
    from dy_things import case,soup
    big=a=='desk'
    x,y,p=(1220,1160,1590) if big else (1230,636,218)
    c.translate(x,y);c.scale(p/300,p/300)
    box(c,-250,3,500,227,'83412b',6)
    for j in range(3):
        box(c,-234,35+j*61,143,50,'ab603a',4)
        box(c,-184,48+j*61,42,9,'ffbd65',3)
    box(c,-261,-9,522,41,'673526',7)
    poly(c,[(-260,11),(-239,-43),(239,-43),(260,11)],'da9151')
    if o.get('bowls',t=='new'):
        for x in (-133,133):soup(c,x,-17,300,t=u)
    elif t!='dawn':
        for k in range(2):
            box(c,-212+k*9,-32-11*k,92,18,'592e27',3,1)
            rect(c,-207+k*9,-29-11*k,82,10,cream)
            fill(c,[(-212+k*9,-32-11*k),(-202+k*9,-48-11*k),(-109+k*9,-48-11*k),(-120+k*9,-32-11*k)],'893537' if k else '426556')
        if not big:
            for j in range(3):line(c,[(166+j*5,-20),(151+j*20,-83+j*8)],['cc4831','763929','f0c754'][j],4)
            box(c,151,-45,40,41,'385754',5,1)
            rect(c,155,-41,31,5,'75a386')
    if o.get('case',t!='old'):
        light=clamp(o.get('light',1))
        fill(c,[(-4,-235),(11,-235),(53,8),(-53,8)],'fff0a7',.19*light)
        oval(c,0,3,61,12,'ffffba',0,.59*light,False)
        case(c,0,-6,300,inside=o.get('inside'),open=clamp(o.get('case_open',0)),light=light)
def wall(c,t,base=755):
    old=t=='old'
    grad(c,0,0,2400,base,'946152' if old else 'a85b4c','d99e74')
    for i in range((base-270)//45+1):
        for j in range(-1,21):
            x=j*127+63*(i%2);y=i*45
            rect(c,x,y,123,41,['a65443','f6b484','cd7952','ffce99'][(i*13+j*j+j*i)%4],.36)
            rect(c,x,y,122,3,'ffe5b5',.25)
    for j in range(32):
        for k in range(4):
            x=j*76;y=base-296+k*74
            rect(c,x,y,76,74,'624232' if old else '365652')
            rect(c,x+2,y+2,72,70,'8f5940' if old else ('608980','598679','70988a')[(j*j+3*j+k)%3])
            rect(c,x+3,y+3,70,4,cream,.28)
    for y in (base-304,base-27):
        rect(c,0,y,2400,27,'643d34')
        rect(c,0,y,2400,7,'e3a466')
    grad(c,0,base,2400,1350-base,'89503b','dfa66a')
    for x in range(-2200,4700,172):
        line(c,[(1200+(x-1200)*(base-260)/1090,base),(x,1350)],'663c35',3,.48)
    for i in range(8):
        y=base+i*39+i*i*7
        rect(c,0,y,2400,3,'562932',.42)
        rect(c,0,y+3,2400,3,'ffe3aa',.29)
def shell(c,a,t):
    if a=='tower':
        grad(c,0,0,2400,1350,'492632','1a1523')
        return
    wall(c,t,984 if a=='corridor' else 755)
    fill(c,[(0,0),(2400,0),(2400,88),(0,88)],'52382e')
    for y,h,col in [(0,45,'fce0b3'),(49,17,'995637'),(79,6,'dd9a6b')]:rect(c,0,y,2400,h,col)
    for x in [625,1670]:
        for j in [-159,159]:rect(c,x+j,0,6,85,ink)
        box(c,x-203,71,406,38,'675550',9)
        box(c,x-183,90,366,22,'fff2c7',6)
        if t!='dawn':halo(c,x,118,346,82,'fff09f',.34)
def clockface(c,x,y,clock):
    if isinstance(clock,str):clock=tuple(map(float,clock.split(':')))
    if isinstance(clock,(int,float)):clock=(int(clock),60*(clock%1))
    h,m=clock
    for r,col in [(90,ink),(84,'9d5737'),(76,'e9af64'),(69,cream)]:disc(c,x,y,r,col)
    for i in range(12):
        a=i*pi/6
        line(c,[(x+60*sin(a),y-60*cos(a)),(x+52*sin(a),y-52*cos(a))],ink,5)
    for v,r,w in [((h+m/60)*pi/6,36,10),(m*pi/30,54,6)]:
        line(c,[(x,y),(x+r*sin(v),y-r*cos(v))],ink,w)
    disc(c,x,y,8,'bd3f32')
def board(c,t,o):
    box(c,527,208,1106,438,'5e392c',5)
    box(c,538,219,1084,411,'cd8951',4)
    grad(c,550,230,1060,390,'1f3637','365f53')
    for i in range(24):
        oval(c,603+i*41,254+(i*133)%339,51,21,'c6ebda',0,.027,False)
    box(c,514,618,1132,23,'995637',3)
    rect(c,536,618,1075,5,'ffda9b')
    for i in range(3):box(c,633+i*46,608,37,10,cream,3,1)
    box(c,1400,584,99,33,'c49564',6)
    rect(c,1401,609,97,9,'2c3331')
    text=o.get('board',o.get('text','' if t in ('dawn','old') else 'MR. DAISY'))
    houses=o.get('houses',False) or 'wipe' in o
    if houses:
        wiped=36*clamp(o.get('wipe',0))
        for i in range(36):
            if i+1<=wiped:continue
            x=628+(i%12)*80;y=333+(i//12)*117
            c.save()
            c.rectangle(x-35,y-80+85*max(0,wiped-i),70,86);c.clip()
            line(c,[(x-25,y),(x-25,y-39),(x,y-65),(x+25,y-39),(x+25,y),(x-25,y)],cream,5)
            line(c,[(x-5,y),(x-5,y-23),(x+7,y-23),(x+7,y)],cream,4)
            c.restore()
        if 'board' not in o:text=''
    if text:
        size=min(119,1510/len(text))
        label(c,str(text),1080,425+size*.31 if not houses else 282,size,cream)
def radiator(c,x,y,w,t):
    white=t=='new'
    for j in (x+33,x+w-52):box(c,j,y-60,17,60,ink,3)
    for h in (63,158):
        box(c,x-25,y-h,w+50,22,'594d46',5)
    for j in range(int(w/34)):
        xx=x+34*j
        box(c,xx,y-194,31,170,'fff4d7' if white else '544e4a',13,3)
        rect(c,xx+5,y-179,6,142,'fffde0' if white else 'a68c72')
        rect(c,xx+21,y-177,4,141,'b6a394' if white else '423b38')
    box(c,x-36,y-191,18,48,'ba824e',4)
    box(c,x-47,y-202,41,17,'b5372d',6)
def plant(c,x,y):
    for j in range(7):
        dx=64*sin(j*3.6);dy=82+37*cos(j*2)
        line(c,[(x,y-32),(x+dx,y-dy)],'326436',6)
        oval(c,x+dx,y-dy,22,32,['648e3b','95bd40','337a44'][j%3],2)
    poly(c,[(x-46,y-62),(x+46,y-62),(x+34,y),(x-34,y)],'c95531')
    box(c,x-51,y-70,102,22,'f38e4b',5)
def windows(c,x,y,w,h,t,o):
    c.save();c.translate(x,y)
    box(c,-14,-13,w+28,h+30,'694234',2)
    c.save();c.rectangle(0,0,w,h);c.clip()
    grad(c,0,0,w,h,'536787' if t=='dawn' else '8fcad4','fff2c1')
    for j in range(10):
        b=h*(.53+.16*sin(j*17))
        rect(c,j*w/10,b,w/10+1,h,'91765a' if t=='old' else '739096',.54)
        if t=='old':
            fill(c,[(j*w/10,b),((j+.5)*w/10,b-39),((j+1)*w/10,b)],'99482c')
        for k in range(4):
            for n in range(3):rect(c,(j+.12+n*.31)*w/10,b+15+k*32,w/58,18,'e3ecda',.56)
    if t=='last' or 'crane' in o or 'ball' in o:
        from dy_placesB import jib,wrecking
        z=clamp(o.get('crane',o.get('ball',.5)))
        X=w*(.12+.76*z)
        jib(c,w*.05,h,X,-30,39)
        wrecking(c,(X,h*.56,h*.205),(X+45,-40))
    for j in range(4):
        X=j*w/3
        fill(c,[(X,0),(X+w*.08,0),(X-w*.11,h),(X-w*.19,h)],'ffffea',.23)
        rect(c,X-11,0,22,h,'604335')
        rect(c,X-6,0,12,h,'ffe2aa')
    for b in (0,h*.29,h-10):
        rect(c,0,b,w,14,'6c4735')
        rect(c,0,b,w,8,'ffdeb1')
    c.restore()
    box(c,-28,h,w+56,23,'935639',4)
    rect(c,-22,h,w+44,7,'ffcf89')
    if t=='new':
        for xx in (.14,.68,.87):plant(c,xx*w,h)
    c.restore()
def drawings(c,x,y,t):
    for i in range(3):
        xx=x+i*128
        rect(c,xx,y,112,151,'ffdeb3' if t=='last' else 'ffefc3',.64 if t=='last' else 1)
        if t=='last':continue
        disc(c,xx+73,y+33,20,'ffad30')
        if i==1:
            fill(c,[(xx+6,y+111),(xx+43,y+34),(xx+96,y+111)],'a2636f')
            fill(c,[(xx+24,y+112),(xx+77,y+65),(xx+105,y+112)],'589588')
            rect(c,xx+6,y+112,100,28,'71b7bd')
            disc(c,xx+56,y+5,6,'b5372d')
            continue
        if i==2:
            rect(c,xx+12,y+113,90,23,'8dba5c')
            for j in range(3):
                x0=xx+25+j*30
                rect(c,x0,y+67,6,52,'795231')
                for k in range(4):
                    fill(c,[(x0-16,y+101-13*k),(x0+3,y+68-13*k),(x0+22,y+101-13*k)],'427551' if j%2 else '689747')
            disc(c,xx+56,y+5,6,'b5372d')
            continue
        fill(c,[(xx+6,y+127),(xx+49,y+52),(xx+106,y+127)],'73954c')
        box(c,xx+26,y+93,41,38,'ed9343',2,1)
        fill(c,[(xx+18,y+94),(xx+46,y+65),(xx+75,y+94)],'a5342f')
        disc(c,xx+56,y+5,6,'b5372d')
def motes(c,x,y,w,u,t,o):
    fill(c,[(x,y),(x+w,y),(x+w+560,1320),(x+325,1320)],'cef6ff' if t=='dawn' else 'ffffcb',.25 if t=='dawn' else .12)
    if o.get('dust',True):
        for i in range(88):
            dy=(i*83+u*(13+i%11))%905
            disc(c,x+dy*.39+(i*157)%w+11*sin(i+u),y+dy,1+i%4,'ffffdf',.45+.22*sin(i+u))
def window_bay(c,right,t,o):
    # Receding side wall. Sills and pipework share the same shear.
    c.save()
    if right:
        c.translate(2400,0)
        c.scale(-1,1)
    fill(c,[(0,0),(493,88),(493,755),(0,968)],'a86549')
    fill(c,[(0,522),(493,457),(493,755),(0,968)],'71503a' if t=='old' else '527a70')
    for j in range(5):
        line(c,[(0,522+j*107),(493,457+j*74)],'324b46',5)
    for j in range(6):
        x=88*j
        line(c,[(x,522-.13*x),(x,944-.4*x)],'324b46',4)
    line(c,[(0,957),(493,744)],'603e30',26)
    line(c,[(0,947),(493,734)],'e5a261',6)
    rect(c,480,82,23,672,'6d3c2d')
    rect(c,480,85,7,668,'e6a568')
    c.transform(cairo.Matrix(1,-.139,0,1,0,67))
    windows(c,-18,69,464,472,t,o)
    c.restore()
    c.save()
    if right:c.translate(2400,0);c.scale(-1,1)
    c.transform(cairo.Matrix(1,-.40,0,1.1,0,113))
    radiator(c,30,748,396,t)
    c.restore()
def interior(c,a,t,u,o):
    if a=='tower':return tower(c,t,u,o)
    if a=='corridor':return corridor(c,t,u,o)
    back=a=='back'
    side=a in ('row','close')
    clock=o.get('clock',dict(last=(15,55),dawn=(6,20),evening=(16,30)).get(t,(8,50)))
    if back:
        board(c,t,o)
        door(c,2080,756,o.get('door',0),t,through=o.get('through'))
        clockface(c,1760,270,clock)
        window_bay(c,False,t,o)
    elif side:
        windows(c,50,56,1620 if a=='row' else 1810,455 if a=='row' else 638,t,o)
        if a=='row':radiator(c,293,755,1212,t)
        drawings(c,1940,364,t)
        clockface(c,2114,213,clock)
    else:
        window_bay(c,True,t,o)
        clockface(c,1120,251,clock)
        for x in (110,620,1300):drawings(c,x,238,t)
        for x in (126,1290):
            box(c,x,471,445,282,'885032',6)
            for j in range(2):
                rect(c,x+15,485+j*126,415,111,'422e2a')
                for i in range(13):
                    h=64+(i*17+j*7)%45
                    box(c,x+19+i*31,595+j*126-h,29,h,['ac4636','b6814c','608a70','dba445'][i%4],2,2)
                    rect(c,x+21+i*31,576+j*126,25,4,cream,.65)
    if t=='last':
        for x,y in [(70,753),(297,753),(138,591)]:
            if back:x+=486
            if a=='close':x+=1840
            box(c,x,y-161,223,161,'bb7b40',5)
            rect(c,x+88,y-160,39,159,'f8d58a',.68)
            line(c,[(x+2,y-129),(x+220,y-129)],ink,3)
    if a=='close':
        radiator(c,260,935,1520,t)
    if t in ('dawn','morning','old','new'):
        rect(c,0,0,2400,1350,{'dawn':'112343','morning':'395663','old':'a35520','new':'ffcd64'}[t],.53 if t=='dawn' else .14)
    if t!='dawn':
        for k in range(3):
            x=86+k*179
            if not back and not side:x=2400-x
            d=1 if side or back else -1
            fill(c,[(x,848),(x+d*119,848),(x+d*762,1350),(x+d*550,1350)],'fff0b6',.18)
        motes(c,0 if back else 310 if side else 1770,125,416,u,t,o)

def corridor(c,t,u,o):
    dark=t in ('night','dawn')
    clock=o.get('clock',(6,20) if dark else (8,50))
    windows(c,35,131,450,526,t,o)
    radiator(c,85,962,365,t)
    box(c,536,188,650,426,'774932',7)
    box(c,555,205,612,389,'b77950',4)
    drawings(c,584,247,t)
    drawings(c,742,416,t)
    box(c,987,247,139,140,'fff5cb',3)
    label(c,'WEEK',1056,296,32,'a13b32')
    for j in range(4):
        for i in range(5):rect(c,1010+i*20,314+j*16,14,10,'ad7150',.48)
    clockface(c,1741,280,clock)
    for j in range(4):
        x=1830+144*j
        box(c,x,291,144,674,'2d4944',3)
        box(c,x+7,300,130,641,'619082' if j%2 else '588376',5)
        rect(c,x+13,306,118,5,'d7e7bd',.6)
        for y in (351,859):
            for i in range(4):box(c,x+29,y+i*16,87,8,'304b49',3,1)
        box(c,x+86,555,32,79,'d4c99d',6)
        box(c,x+93,568,16,46,'4f4740',4)
        box(c,x+39,436,65,38,cream,4)
        label(c,str(21+j),x+71,464,27,ink)
    # Oak bench with a lower stretcher and two feet.
    for x in (612,1093):
        box(c,x,880,30,165,'523730',3)
        oval(c,x+15,1047,59,9,'47212c',0,.36,False)
    box(c,619,974,488,15,'713d2b',2)
    box(c,551,889,625,39,'8b452c',6)
    poly(c,[(551,898),(596,860),(1130,860),(1176,898)],'e4a15a',3)
    for y in (871,882):rect(c,588,y,546,3,'8b452c')
    if t=='new':plant(c,1740,971)
    if dark:
        rect(c,0,0,2400,1350,'09162e',.76)
        halo(c,230,480,633,750,'4484a4',.23)
    else:motes(c,125,130,318,u,t,o)
    u=clamp(o.get('door',0))
    door(c,1460,984,u,t,through=o.get('through'))
    if dark:
        rect(c,1292,426,336,554,'0d162a',.56)
        halo(c,1460,980,351,102,'ffe6ac',.65)
        line(c,[(1317,983),(1604,983)],'fff8bf',8)
        fill(c,[(1317,986),(1604,986),(1530,1350),(899,1350)],'ffed9b',.11+.21*u)
        if u:
            halo(c,1594-92*u,746,42+175*u,384,'fff2b9',.55)

def cog(c,x,y,r,turn):
    c.save();c.translate(x,y);c.rotate(turn);c.scale(r/200,r/200)
    for i in range(24):
        c.rotate(pi/12)
        box(c,-13,-212,26,37,'875331',4,4)
        rect(c,-9,-208,17,6,'f9c875')
    for radius,w,col in [(173,43,'362932'),(173,34,'aa7135'),(184,6,'ffd277'),(161,6,'683628')]:
        c.arc(0,0,radius,0,2*pi)
        c.set_source_rgb(*[int(col[i:i+2],16)/255 for i in (0,2,4)])
        c.set_line_width(w);c.stroke()
    for i in range(7):
        c.rotate(2*pi/7)
        poly(c,[(-18,0),(-8,-155),(8,-155),(18,0)],'a66b33',3)
        line(c,[(-7,-31),(-4,-149)],'edac52',5)
        disc(c,0,-174,7,ink)
    for radius,col in [(54,ink),(48,'be783c'),(38,'855136'),(29,'f0be6a'),(17,ink)]:
        disc(c,0,0,radius,col)
    c.restore()
def lost(c,o):
    from dy_things import hats
    box(c,70,241,736,728,'573127',6)
    grad(c,98,267,679,676,'2a2128','673625')
    for x in (73,778,520):
        box(c,x,243,28,722,'b66839',5)
        rect(c,x+6,250,6,706,'e7944f')
    for y in (242,475,706,927):
        box(c,61,y,757,32,'8a4c2b',3)
        rect(c,65,y,749,7,'efac65')
        for x in (87,533,791):disc(c,x,y+19,4,'e9b165')
    box(c,167,159,513,80,'713c28',6)
    box(c,177,169,493,60,'ffe1a0',5)
    label(c,'LOST PROPERTY',424,213,43,'472d29')
    if o.get('hats',False):hats(c,228,466,490)
    # One school shoe, with sole, stitches and laces.
    box(c,305,421,181,49,'aa3828',21)
    box(c,309,388,96,66,'aa3828',17)
    oval(c,351,392,36,11,'3f2525',3)
    for j in range(3):
        line(c,[(389+j*12,410+9*j),(371+j*12,416+9*j)],cream,5)
    box(c,304,456,186,19,cream,7)
    for i,col in enumerate(('873d56','d57f2f','629588','a64638')):
        box(c,132+i%2*28,667-i*37,288,39,col,15)
        rect(c,173+i%2*28,670-i*37,14,33,cream,.66)
    for j in range(3):
        x=590+66*j
        box(c,x-12,328,23,147,('a34a43','deb54a','648278')[j],6)
        box(c,x-14,316,27,22,'dcc99a',4)
    for x,y,w in [(111,794,199),(325,762,180),(558,777,194)]:
        box(c,x,y,w,927-y,'ba7d41',6)
        box(c,x-6,y-12,w+12,29,'d09a55',4)
        box(c,x+41,y+42,w-82,37,'e7bd81',5)
        box(c,x+54,y+53,w-108,13,'452630',6)
    for j,col in enumerate(('b53e33','eaad3d','77507e')):
        c.save();c.translate(674+j*48,976);c.rotate((j-1)*.21)
        line(c,[(0,0),(0,-362),(8,-376),(25,-376),(35,-358)],'edbe6e',11)
        poly(c,[(0,-13),(-29,-306),(-9,-287),(6,-308),(30,-288)],col)
        line(c,[(0,-23),(-7,-270)],ink,3)
        box(c,-21,-199,42,14,'593431',4)
        c.restore()
    box(c,615,774,215,203,'724130',22)
    for y in (795,914):box(c,609,y,227,26,'bb8750',7)
def falling(c,u,o,t):
    # Separate stairwell and floor. Each timber keeps its length as its support gives.
    f=clamp(o.get('fall',o.get('floor',0)))
    stairs=o.get('stairs','gone' if t=='gone' else 'ok')
    q=clamp(float(stairs=='gone') if isinstance(stairs,str) else stairs)
    grad(c,0,966,2400,384,'140f1e','412835')
    for i in range(7):
        for j in range(15):
            rect(c,j*183-(i%2)*92,967+i*61,178,56,'864a39',.44-i*.05)
    for x in (147,874,1636,2167):
        box(c,x,966,66,390,'42262a',1)
        line(c,[(x,968),(x+284,1350)],'351f28',56)
        for yy in (1003,1062):disc(c,x+33,yy,8,'ad7649')
    for i in range(12):
        b=clamp(f*1.8-.8*i/11)
        x=i*156
        c.save();c.translate(x,966+930*b*b);c.rotate(.54*b*(1 if i%2 else -1))
        poly(c,[(0,0),(155,0),(155+42*(i-5),420),(42*(i-6),420)],'945239' if i%2 else 'ac6941',4)
        for j in (0,1):
            disc(c,30+90*j,22,6,'512e2b')
            line(c,[(30+90*j,44),(30+90*j+(i-6)*24,300)],'713d32',4,.5)
        c.restore()
    # Steps descend from the landing into the shaft at picture right.
    for j in range(8):
        b=clamp(q*1.67-.67*(7-j)/7)
        x=1844+j*37;y=965+j*53+722*b*b
        c.save();c.translate(x,y);c.rotate((.22+.12*(j%4))*b)
        box(c,0,0,614,57,'a65b3a',4)
        for i in range(5):rect(c,63+j%2*55+i*133,5,6,49,'563138')
        fill(c,[(0,0),(20,-22),(617,-22),(614,0)],'ce8556')
        rect(c,2,0,610,7,'ffc484')
        c.restore()
    if 0<q<1 or 0<f<1:
        for j in range(54):
            b=(j*13.73)%1
            x=(1880+530*b if 0<q<1 else 1850*b)+48*sin(41*j)
            y=950+(max(q,f)*295+j*94)%470
            c.save();c.translate(x,y);c.rotate(j+q*8+f*5)
            box(c,-31,-13,62,26,'ba653e',3)
            rect(c,-29,-11,57,4,'eba565')
            c.restore()
    dust=o.get('dust',max(4*q*(1-q),4*f*(1-f)))
    if dust:
        for i in range(26):
            x=1830+468*sin(31.91*i+u*.16)
            y=1023-(i*127+u*56)%550
            halo(c,x,y,153+i*5,133+i*4,'f8d5a7',.36*clamp(dust))
def tower(c,t,u,o):
    wall(c,'day',966)
    for i in range(8):
        for j in range(20):
            rect(c,j*134-67*(i%2),644+i*42,131,39,'924c37' if (i+j)%3 else 'ac6240')
    rect(c,0,0,2400,967,'431a22',.47)
    for x in (0,850,1360,2000,2323):
        box(c,x,-25,78,990,'683932',2)
        rect(c,x+8,0,12,966,'a56442')
        for y in (85,844):
            box(c,x-7,y,92,47,'39303a',4)
            for j in (12,62):disc(c,x+j,y+20,6,'b88249')
    for x in (933,1290,2180):
        rect(c,x,0,12,746,ink)
        box(c,x-23,661,57,251,'a06b3c',18)
        rect(c,x-13,680,8,190,'e6ad60')
    cog(c,1060,101,240,.13*u)
    cog(c,1445,44,142,-.22*u)
    cog(c,2282,314,265,.16*u)
    cog(c,2126,739,179,-.24*u)
    shelf=clamp(o.get('shelf',o.get('fall',o.get('floor',0))))
    c.save()
    c.translate(-233*shelf,1260*shelf**2)
    c.rotate(.32*shelf)
    lost(c,o)
    c.restore()
    door(c,1140,966,o.get('door',0),t,True,o.get('through'))
    for r,col in ((244,'4c2e31'),(230,'c07447'),(181,'543234'),(163,'f2c47a')):disc(c,1730,527,r,col)
    for j in range(20):
        a=pi*j/10
        line(c,[(1730+182*sin(a),527+182*cos(a)),(1730+230*sin(a),527+230*cos(a))],'573037',7)
    c.save();c.arc(1730,527,153,0,2*pi);c.clip()
    grad(c,1577,374,306,306,'83c6da','fff3c4')
    for j in range(9):
        x=1560+j*42;y=620+22*sin(81*j)
        rect(c,x,y,43,96,'7f9ca2')
        for i in range(3):rect(c,x+5+12*i,y+10,7,12,cream)
    c.restore()
    halo(c,1730,527,353,353,'ffedb0',.32)
    fill(c,[(1590,459),(1839,618),(1247,1189),(643,1163)],'fff3c2',.13)
    for j in range(78):
        b=(j*9.16+u*.04)%1
        disc(c,1610-b*688+114*sin(524*j+u*.44),539+b*524+89*cos(j),1+j%4,cream,.56)
    falling(c,u,o,t)
