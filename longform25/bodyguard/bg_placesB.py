"""Kettle Lake. Import once to register. Scene hooks and plate coordinates in PLACES_B.md."""
from math import pi, sin, cos, exp
from random import Random
import cairo
from filmkit.lib import K,M,SL,A
from la_core import rect,box,line,oval,poly,grad,halo,label,floor_lines
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
cam=R.Cam(470,2.5,1200)
views={}
sets={}
def ppm(y): return (y-470)/2.5
def scale(y): return ppm(y)/K.PPM
def state(tod,v):
    if tod=='sunrise':tod='dawn'
    a,_,b=(v or '').partition('_')
    return (a,b) if a in SKY else (tod,v or '')
def register(name,extra,seats=None,frames=None,start=520):
    key='bg_'+name
    points=dict(center=(1200,1095),hero=(910,1095),left=(910,1095),right=(1490,1095))
    points.update(extra)
    f=dict(wide=(1200,675,2400),medium=(1200,835,1460),close=(910,795,760),
           low=(1200,1030,1120),high=(1200,905,1580))
    f.update(frames or {})
    views[key]=f
    R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},
        [[cam.world(x,y) for x,y in ((0,start),(2400,start),(2400,1350),(0,1350))]],[],
        {k:(*cam.world(x,y),'front',h) for k,(x,y,h) in (seats or {}).items()},
        framings=f,z_main=cam.yz(1095))
    if name in ('lake','mill','shore','porch'):
        for angle,factor in angles.items():
            lens=R.Cam(row(470,factor),2.5*factor,1200)
            R.register(key+'+'+angle,lens,{k:cam.world(*p) for k,p in points.items()},
                [[cam.world(x,y) for x,y in ((0,start),(2400,start),(2400,1350),(0,1350))]],
                framings=dict(f,**{angle:(1200,850,1700) if angle=='low' else (1200,675,2400)}),
                z_main=lens.yz(1095))
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    @S.stage(key,native=True,info='Kettle Lake '+name)
    def draw(L,o):
        tod,v=state(o['tod'],o['variant'])
        c=L.ctx['mid']
        if name in ('lake','mill','shore','porch'): outdoor(c,name,tod,v)
        else: indoor(c,name,tod,v)
    sets[key]=draw

angles={'low':.35,'high':1.95}
def row(y,factor):return 1095+(y-1095)*factor
ice_marks=dict(town=(315,665),school=(2110,665),mill=(1110,635),flag=(1250,1030),
               lip=(1370,1095),plate=(1590,1095),far=(1200,580))
for name in ('mill','lake','shore'):
    register(name,dict(ice_marks,tree=(690,1095),hide=(450,1020)) if name=='shore' else ice_marks,
             frames=dict(rescue=(1340,965,1330),boots=(1550,1075,630)),start=980 if name=='shore' else 520)
register('home',dict(window=(785,1020),door=(1850,990)),dict(bench=(785,1030,.41)),dict(window=(785,714,1180),outside=(785,665,1280)),start=985)
register('room',dict(bed=(840,1050),flag=(860,1020)),dict(bed=(840,1050,.38)),dict(flag=(865,580,540)),start=980)
register('house',dict(stove=(380,1060),map=(1000,1040),window=(1910,1020),hook=(1400,1010)),
         dict(chair_l=(790,1040,.29),chair_r=(1310,1040,.29)),dict(window=(1910,595,940),map=(990,565,720)),980)
register('porch',dict(door=(1010,1010),step=(1030,1140)),start=1010)

ink='253047'
snow='f5faff'
gold='ffc451'
SKY={'day':('50b5ea','fdf6de','cdfaff','6ed1dc'),
     'dawn':('a59bda','ffb8b1','ffe8df','80d9e1'),
     'dusk':('45487e','ff927a','ffd0b8','579cc0'),
     'night':('080f38','415ba4','82dae2','2778a1')}
def dot(c,x,y,r,col,a=1): oval(c,x,y,r,r,col,0,a,False)
def fill(c,p,col,a=1): poly(c,p,col,0,a,False)
def pine(c,x,y,h,dark):
    for i in range(3):
        w=h*(.15+.043*i)
        top=y-h+i*.22*h
        fill(c,[(x,top),(x+w,top+.56*h),(x,top+.50*h),(x-w,top+.56*h)],'1c3659' if dark else '386982')
        fill(c,[(x,top),(x+w*.71,top+.40*h),(x,top+.34*h),(x-w*.71,top+.40*h)],'86a9cc' if dark else snow)
def cabin(c,x,y,w,h,i,dark):
    wall=('cf6356','e8aa58','60a49a','b68999')[i%4]
    roof='a5c9e4' if dark else snow
    rect(c,x-w*.5,y-h,w,h,wall)
    rect(c,x+w*.21,y-h,w*.29,h,ink,.25)
    rect(c,x-w*.33,y-h*1.53,w*.13,h*.7,ink)
    poly(c,[(x-.6*w,y-h),(x-.35*w,y-h*1.53),(x+.36*w,y-1.53*h),(x+.6*w,y-h)],roof,3)
    for j in (-.31,0,.31):
        box(c,x+j*w-.076*w,y-.76*h,.152*w,.38*h,'ffe080' if dark else '396080',2,2)
        if dark:halo(c,x+j*w,y-.6*h,w*.25,w*.25,gold,.48)
    rect(c,x-.1*w,y-.30*h,.20*w,.30*h,ink)
def mill(c,x,y,k,dark):
    c.save();c.translate(x,y);c.scale(k,k)
    roof='bfe1fd' if dark else snow
    rect(c,-118,-328,47,160,'653c42')
    box(c,-125,-335,61,20,roof,4,3)
    box(c,-166,-210,292,203,'9e5241',3,6)
    for j in range(12):line(c,[(-162,-18-j*16),(122,-18-j*16)],'633848',3)
    poly(c,[(-183,-205),(-68,-316),(132,-316),(209,-205)],roof,5)
    poly(c,[(-170,-202),(-55,-310),(61,-202)],'b85f43',5)
    line(c,[(-185,-200),(-55,-322),(68,-200)],roof,14)
    for a,b in ((-140,-174),(-68,-174),(-75,-265)):
        box(c,a,b,42,52,'ffcf61' if dark else '4d7890',4,5)
        line(c,[(a+21,b),(a+21,b+52)],ink,4)
        if dark:halo(c,a+21,b+26,65,65,gold,.6)
    box(c,-137,-92,55,87,'533742',3,4)
    line(c,[(-137,-8),(-84,-88)],'aa6748',6)
    c.translate(103,-82)
    for r,w in ((107,22),(82,11)):
        for col,d in ((ink,w+7),('90523b',w)):
            c.arc(0,0,r,0,2*pi);c.set_source_rgb(*[int(col[j:j+2],16)/255 for j in (0,2,4)]);c.set_line_width(d);c.stroke()
    for i in range(16):
        c.rotate(pi/8)
        if i%2:line(c,[(0,0),(0,99)],ink,15);line(c,[(0,0),(0,99)],'ac6848',8)
        box(c,-13,-122,26,17,'c78152',2,3)
    dot(c,0,0,24,ink);dot(c,0,0,13,'dd9451')
    c.restore()
def tower_clock(c,tod,clock=None):
    h,m=clock or {'dawn':(5,0),'dusk':(3,40),'night':(11,40),'day':(10,5)}[tod]
    dot(c,2075,299,35,'ffe4a0')
    for angle,length,width in ((pi*(h+m/60)/6,20,6),(pi*m/30,29,4)):
        line(c,[(2075,299),(2075+length*sin(angle),299-length*cos(angle))],ink,width)

def outdoor(c,name,tod,v,clock=None):
    night=tod=='night';dark=night or tod=='dusk'
    a,b,top,bot=SKY[tod]
    factor=angles.get(v,1)
    c.save()
    c.translate(0,row(470,factor)-470)
    rect(c,0,-600,2400,601,a)
    grad(c,0,0,2400,502,a,b)
    r=Random(64)
    if night:
        for i in range(185):dot(c,r.randrange(2400),r.randrange(360),r.uniform(.7,2.8),snow,r.uniform(.45,1))
    sx,sy=1660,126 if night else 201
    halo(c,sx,sy,340,330,'ffedbb',.36 if night else .85)
    dot(c,sx,sy,58,'fff6d9')
    for j in range(2):
        for x in range(-120,2700,255):
            y=r.randrange(165,305)+j*92
            fill(c,[(x-370,490),(x,y),(x+390,490)],('334980','243c68')[j] if dark else ('aec5de','739abb')[j])
            fill(c,[(x-124,y+(490-y)*.335),(x,y),(x+119,y+(490-y)*.31),(x+28,y+36),(x-12,y+59),(x-50,y+39)],'7391ba' if dark else snow)
    for x in range(0,2430,22):pine(c,x,471,r.randrange(48,139),dark)
    for i in range(9):cabin(c,42+i*102,475,96,r.randrange(52,103),i,dark)
    cabin(c,2075,480,430,113,0,dark)
    box(c,2025,244,100,230,'af6551',3,4)
    poly(c,[(2006,246),(2075,129),(2144,246)],'a9ccef' if dark else snow,4)
    dot(c,2075,299,42,ink)
    tower_clock(c,tod,clock)
    label(c,'SCHOOL',2075,423,25,snow)
    if night:rect(c,0,0,2400,470,'102454',.14)
    c.restore()
    c.save();c.translate(0,row(0,factor));c.scale(1,factor)
    rect(c,0,470,2400,1600,bot)
    grad(c,0,470,2400,880,top,bot)
    for x in range(0,2460,90):
        oval(c,x,473,120,r.randrange(7,20),'bddaf1' if dark else snow,0,1,False)
    if name=='mill':
        fill(c,[(1140,507),(1380,510),(1490,658),(1680,722),(1745,888),(1950,1090),(2060,1350),(2280,1950),(500,1950),(780,1350),(970,1080),(890,970),(1150,792),(1080,690)],'103965' if dark else '267da2',.65)
        c.save();c.translate(0,526);c.scale(1,1/factor)
        mill(c,1120,0,1,dark);c.restore()
        oval(c,1090,550,273,19,'badcf0' if dark else snow,0,1,False)
    for i in range(250):
        x,y=r.randrange(2400),r.randrange(494,1350)
        w=r.uniform(10,139)
        fill(c,[(x-w,y),(x+w,y-4),(x+w*.3,y+3)],snow,.27)
        if i%12==0:
            line(c,[(x,y),(x+55,y+16),(x+94,y+13),(x+184,y+44)],snow,2,.54)
    for i in range(35):
        x,y=r.randrange(2400),r.randrange(550,1350)
        if 700<x<1800:continue
        oval(c,x,y,r.randrange(44,164),r.randrange(6,18),snow,0,.65,False)
    if v=='low':
        for j in range(87):
            x=r.randrange(2400);y=r.randrange(1350,1850)
            line(c,[(x-73,y),(x+64,y-8)],snow,6,.28)
    if dark:
        for x in [42+i*102 for i in range(9)]+[1010,1080,2075]:
            halo(c,x,548,42,142,gold,.35)
            for j in range(12):
                xx=x+r.uniform(-22,22);yy=498+j*9
                line(c,[(xx-16,yy),(xx+18,yy)],'ffe698',4,.55-j*.04)
    c.restore()
    if name in ('shore','porch'):
        c.save();c.translate(0,row(1010,factor)-1010)
        bank(c,name,tod,v);c.restore()

def clamp(v):return max(0,min(1,v))
def flags(c,spots,t=0):
    for x,y in spots:
        h=.60*ppm(y)
        oval(c,x,y,.25*h,.038*h,ink,0,.28,False)
        from bg_things import flag
        flag(c,x,y,ppm(y),t,base=True)
def lantern(c,x,y,m,star=False):
    from bg_things import lantern as draw
    draw(c,x,y,m,star=star,stick=False)
def bend_y(x,y,b):
    return y+65*clamp(b)*exp(-((x-887)/393)**2-((y-808)/208)**2)
def bend(c,progress):
    p=clamp(progress)
    if not p:return
    halo(c,887,843,580,231,'14345d',p*.74)
    for j in range(6):
        y=696+j*53
        line(c,[(x,bend_y(x,y,p)) for x in range(347,1410,23)],'c0ffff',3,p*.59)
PATH=((1195,548),(1140,621),(1290,696),(1240,778),(1400,865),(1350,990),(1390,1050),(1370,1100),(1420,1215),(1340,1350))
def crack(c,path=PATH,progress=1):
    if isinstance(path,(int,float)):progress,path=path,PATH
    n=(len(path)-1)*clamp(progress)
    if not n:return
    i=min(int(n),len(path)-2);q=n-i
    pts=list(path[:i+1])+[tuple(a+(b-a)*q for a,b in zip(path[i],path[i+1]))]
    for w,col in ((16,'cafafa'),(9,'163458')):line(c,pts,col,w)
    for j,(x,y) in enumerate(pts[1:-1]):
        d=(-1)**j
        line(c,[(x,y),(x+d*53,y-4),(x+d*94,y+21)],'204569',3)
def plate_point(x=0,tilt=0,dx=0):
    """Offset x (0..85 px), angle in radians, local horizontal dx. Returns surface x,y,K scale."""
    y=1095+dx*sin(tilt)
    return 1590+max(0,min(85,x))+dx*cos(tilt),y,scale(y)
def plate(c,x=0,tilt=0,flip=0):
    px,py,k=plate_point(x,tilt)
    shape=[(-190,-30),(-93,-73),(150,-60),(185,-24),(190,43),(83,74),(-145,63),(-190,32)]
    fill(c,[(1360,1012),(px-100,992),(px+155,1010),(px+215,1060),
            (px+220,1173),(px+85,1215),(px-150,1200),(1398,1168),(1370,1100),(1390,1050)],'102d52')
    c.save();c.translate(px,py);c.rotate(tilt)
    phase=pi*clamp(flip)
    c.scale(1,max(.08,abs(cos(phase))))
    base=[(a,b+27+115*sin(phase)) for a,b in shape]
    poly(c,base,'408db5',4)
    for i in range(3,8):
        j=(i+1)%8
        poly(c,[shape[i],shape[j],base[j],base[i]],'408db5' if i!=6 else '347ca6',3)
    poly(c,shape,'88dce5' if flip<.5 else '57b4ce',4)
    line(c,shape[4:]+[shape[0]],snow,6)
    line(c,[(-160,-25),(-69,-54),(48,-46)],snow,5,.77)
    fill(c,[(-70,45),(135,-19),(19,38)],snow,.44)
    c.restore()
    return px,py,k
def falling(c,progress):
    p=clamp(progress)
    x,y=1540+27*sin(5*p),1090+220*p
    c.save();c.push_group()
    lantern(c,x,y,250*(1-.71*p),True)
    for i in range(6):
        dot(c,x+15*sin(i*19),y-40-i*19,4-i*.4,'dcffff',.58)
    c.pop_group_to_source();c.paint_with_alpha(1-.92*p);c.restore()
def steam(c,t):
    for i in range(16):
        p=(i/16+t*.22)%1
        halo(c,1245+i%4*35+58*p+24*sin(i*27+3*p),573-205*p,47+55*p,32+54*p,snow,.65*(1-p))
def carried_light(c,rig,m):
    hx,hy=rig['hands']['r']
    x,y,r=rig['head']
    lx,ly=max(hx+.1*m,x+.36*m),min(hy-.56*m,y-.36*m)
    line(c,[(hx,hy),(lx,ly)],'72452c',max(1.4,m*.026))
    lantern(c,lx,ly,m)

def crowd(c,count=18,spread=1000,progress=0,mode='walk',positions=None,t=0,b=0,lights=False,
          people=None,x=180,y=600,star=False,factor=1):
    import bg_people as P
    pool=people or tuple(getattr(P,'TOWN',()))+tuple(getattr(P,'KIDS',())) or ('MOM','DAD','GRANNY')
    mode={'standing':'stand','walking':'walk','running':'run','lying':'lie','sliding':'slide'}.get(mode,mode)
    flat=mode in ('lie','slide')
    d=-1 if mode in ('run','slide','lie') else 1
    positions_auto=positions is None
    if positions_auto:
        drift={'walk':600,'run':-600,'slide':-600}.get(mode,0)*clamp(progress)
        positions=[(x+spread*i/max(1,count-1)+drift,y+((i*7)%5)*17+15*sin(i*.55)) for i in range(count)]
        if count>38:
            cols=max(12,int(spread/41))
            rows=(count+cols-1)//cols
            positions=[(x+spread*(i%cols+.45*(i//cols%2))/cols+drift,
                        y-80+(i//cols)*max(11,170/rows)+6*sin(i*3.3)+19*sin(i%cols*.17)) for i in range(count)]
        if star and count:positions[-1]=(x+spread+drift+85,y+68)
    for i,(xx,yy) in sorted(enumerate(positions),key=lambda z:z[1][1]):
        yy=bend_y(xx,yy,b)
        k=scale(yy);m=k*K.PPM
        yy=row(yy,factor)
        if m<=0 or xx < -2*m or xx>2400+2*m:continue
        leader=lights and star and i==len(positions)-1
        who='TOBY' if leader else pool[(i*13)%len(pool)]
        h=K.height(who,k)
        u=t+i*.183
        if mode in ('walk','run') and positions_auto:
            speed=abs(M.pose(mode,1,d,who)['travel'])*h
            u=600*clamp(progress)/speed+i*.183
        if flat:
            from bg_things import seal
            seal(c,who,xx,yy,u,-1,k,slide=False,stretch=None if mode=='slide' else .4)
            continue
        if leader:
            from bg_things import toby_star
            toby_star(c,xx,yy,u,d,k,mode if mode in ('run','walk') else 'idle')
            continue
        opts={'reach':{'r':(.28,-.64)}} if lights else {}
        rig=P.person(c,who,xx,yy,u,d,k,mode if mode in ('run','walk') else 'idle',**opts)
        if lights:
            carried_light(c,rig,m)
            halo(c,xx,yy+7,m*.65,m*.17,'ffd65a',.49)
def lanterns(c,count=18,spread=1000,progress=0,**kw):
    crowd(c,count,spread,progress,lights=True,**kw)
def _args(value,names):
    if isinstance(value,dict):return value
    if isinstance(value,(tuple,list)):return dict(zip(names,value))
    return {names[0]:value}
def live(s,t=None,**o):
    key,tod,v=SL.parse(s.stage)[:3]
    tod,v=state(tod,v)
    t=s.u if t is None else t
    factor=angles.get(v,1)
    if key in ('bg_lake','bg_mill') and 'clock' in o:
        def hands(c):
            c.save();c.translate(0,row(470,factor)-470)
            tower_clock(c,tod,o['clock'])
            if tod=='night':dot(c,2075,299,35,'102454',.14)
            c.restore()
        s.put(19,hands)
    def ice(depth,fn):
        def draw(c):
            c.save();c.translate(0,row(0,factor));c.scale(1,factor)
            fn(c);c.restore()
        s.put(depth,draw)
    if key=='bg_home' and v=='outside':s.put(2000,lambda c:exterior(c,t))
    if key=='bg_house':
        s.put(20,lambda c:halo(c,331,825,204,153,'ffae27',.23+.074*sin(t*8)))
    if key=='bg_home' and 'door' in o:
        s.put(90,lambda c:hall_door(c,o['door']))
    if key=='bg_porch' and 'door' in o:
        def swing(c):
            c.save();c.translate(0,row(1010,factor)-1010);door(c,o['door']);c.restore()
        s.put(90,swing)
    if key=='bg_mill':
        def plume(c):
            c.save();c.translate(0,row(550,factor)-550);steam(c,t);c.restore()
        s.put(30,plume)
    if o.get('bend'):ice(31,lambda c:bend(c,o['bend']))
    if o.get('crack'):ice(32,lambda c:crack(c,**_args(o['crack'],['progress'] if isinstance(o['crack'],(int,float)) else ['path','progress'])))
    if o.get('plate') is not None:ice(33,lambda c:plate(c,**_args(o['plate'],['x','tilt','flip'])))
    if o.get('falling') is not None:s.put(34,lambda c:falling(c,o['falling']))
    for x,y in o.get('flags',()):
        def plant(c,x=x,y=y):
            c.save();c.translate(0,row(y,factor)-y);flags(c,[(x,y)],t);c.restore()
        s.put(row(y,factor),plant)
    if key=='bg_shore':
        def foreground(c):
            c.save();c.translate(0,row(1010,factor)-1010)
            bank(c,'shore',state(tod,v)[0],v);c.restore()
        s.put(row(1046,factor),foreground)
    for name,fn in (('crowd',crowd),('lanterns',lanterns)):
        if not o.get(name):continue
        kw=_args(o[name],['count','spread','progress','mode'])
        def paint(c,fn=fn,kw=kw):
            c.save()
            if key=='bg_house':
                c.rectangle(1600,340,620,410);c.clip();c.translate(1600,340);c.scale(620/2400,410/1350)
            fn(c,t=t,factor=factor,b=o.get('bend',0),**kw)
            c.restore()
        s.put(40,paint)

def sheet(name):
    import cairo
    from PIL import Image
    from types import SimpleNamespace
    import bg_people as P
    extras={'home':(':dusk+open',':night+outside'),'room':('+bare',':night'),
            'house':('+axe',':night'),'porch':(':night+low',':night+high',':dusk+open',':night+open')}
    states=('', '+dawn',':dusk',':night')+extras.get(name,(':night+low',':night+high'))
    out=Image.new('RGB',(1600,len(states)*225))
    for i,suffix in enumerate(states):
        stage='bg_'+name+suffix
        im=bake(stage).convert('RGB')
        surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,1350)
        c=cairo.Context(surf)
        queue=[]
        s=SimpleNamespace(stage=stage,u=1,put=lambda y,fn:queue.append((y,fn)))
        options={}
        if name in ('mill','shore','lake','house'):
            options=dict(lanterns=(18,1030,.23)) if i>=2 else {}
        if name in ('mill','lake'):
            if i==0:options.update(flags=[(1250,1030),(610,763)],crowd=(10,1170,.2,'walk'))
            if i==1:options.update(crowd=(9,980,.2,'run'),bend=.94)
            if i==3:options.update(plate=(65,.07),crack=1,crowd=dict(count=6,mode='slide',y=780,x=200,spread=900))
        if name in ('home','porch') and '+open' in suffix:options['door']=.66 if i!=7 else 1
        if name=="shore" and i==5:options=dict(lanterns=dict(count=18,y=680,spread=1190,progress=.38))
        if name=="lake" and i==5:options=dict(lanterns=dict(count=400,y=705,spread=1800,progress=.18,star=True))
        if name=='mill' and i==5:options=dict(plate=(78,0,.52),crack=1,falling=.42)
        if name=='house' and i==5:options=dict(lanterns=dict(count=80,spread=1300,progress=.45,star=True))
        live(s,**options)
        for y,fn in sorted(queue,key=lambda z:z[0]):
            if y<1095:fn(c)
        pair={'mill':(900,1655),'lake':(900,1655),'shore':(750,1140),'house':(980,1570),
              'room':(1230,1620),'home':(1110,1530),'porch':(885,1280)}[name]
        if name=='mill' and i==5:pair=(600,1030)
        for j,x in enumerate(pair):
            who='GRETA' if j else 'BEN'
            if j and i==3 and name in ('lake','mill'):who='TOBY'
            if name in ('house','porch'):who='GRANDPA' if j else 'BEN'
            if name=='home' and i==5:
                x=(570,950)[j];who=('BEN','TOBY')[j]
            if i==5 and name in ('room','house') or i==3 and name=='home' and not j:
                seat={'home':'bench','room':'bed','house':('chair_l','chair_r')[j]}[name]
                if name!='room' or not j:
                    if name=='home':who='TOBY'
                    M.draw(c,'sit' if name=='house' else 'sofa',who,t=.4,**A.on_seat(SL,stage,seat,who,1-2*j))
                    continue
            if who=='TOBY' and name in ('mill','lake'):
                from bg_things import toby_star
                toby_star(c,x,1095,.4,-1,scale(1095))
            else:P.person(c,who,x,1095,.4,1-2*j,scale(1095),'idle',outside=name in ('lake','mill','shore','porch'))
        for y,fn in sorted(queue,key=lambda z:z[0]):
            if y>=1095:fn(c)
        surf.flush()
        overlay=Image.frombytes('RGBa',(2400,1350),bytes(surf.get_data()),'raw','BGRa').convert('RGBA')
        im.paste(overlay,(0,0),overlay)
        out.paste(im.resize((800,450),Image.Resampling.LANCZOS),(800*(i%2),450*(i//2)))
    out.save('assets/placesB_'+name+'.jpg',quality=94)

def bank(c,name,tod,v):
    night=tod in ('night','dusk')
    s='cadff7' if night else 'fffcfa'
    rect(c,0,1290,2400,210,'7a9acb' if night else 'b3d8ed')
    grad(c,0,907,2400,443,s,'7a9acb' if night else 'b3d8ed')
    for x in range(-20,2500,155):
        oval(c,x,911,177,32+13*sin(x),s,0,1,False)
    for x in range(120,2490,239):
        oval(c,x,1102+95*sin(x),114,9,s,0,.65,False)
    if name=='porch':
        porch(c,tod,v);return
    # Split trunk and low snow-laden branches frame the last tree.
    oval(c,443,1046,426,56,'395481',0,.35,False)
    bark='433549' if night else '774736'
    for pts,w in [([(448,611),(700,356),(899,293),(1040,99)],67),
                  ([(466,462),(189,317),(20,104)],77),
                  ([(436,298),(558,120),(561,-60)],91),
                  ([(722,355),(758,85),(839,-60)],34),
                  ([(271,351),(54,444),(-60,429)],42)]:
        line(c,pts,bark,w)
        line(c,[(x,y-w*.38) for x,y in pts[1:]],s,w*.34)
    poly(c,[(245,1053),(354,944),(399,537),(339,-110),(514,-110),(548,508),
            (506,710),(552,958),(682,1054),(473,1018)],bark,7)
    for i in range(5):
        x=388+29*i
        line(c,[(x-24,-110),(x+11,462),(x-3,683),(x+12*i-50,973)],'b47357',9,.38)
    for x,y,w in [(8,119,236),(223,235,184),(594,20,200),(888,83,248),(195,1032,153),(574,1040,124)]:
        oval(c,x,y,w,w*.29,s,0,1,False)
    for x in (2150,2320,2440):pine(c,x,988,340+126*cos(x),night)
    for j in range(7):
        x=1910+34*j;y=974+48*sin(j)
        line(c,[(x,y),(x+24,y-108)],'986143',6)
        line(c,[(x+17,y-86),(x+27,y-132)],'7c4938',14)

def window(c,x,y,w,h,tod,lake=False):
    frame='673f39' if lake else 'fff2d7'
    box(c,x-24,y-24,w+48,h+48,frame,9,5)
    c.save();c.rectangle(x,y,w,h);c.clip()
    if lake:
        c.translate(x,y);c.scale(w/2400,h/1350)
        outdoor(c,'mill',tod,'',clock=(7,30) if tod=='night' else None)
    else:
        grad(c,x,y,w,h,*SKY[tod][:2])
        rect(c,x,y+.74*h,w,h,'c6e6f2')
        for j in range(6):
            pine(c,x+30+j*w/5,y+h*(.8+.07*sin(j)),h*(.43+.27*cos(j)),tod in ('night','dusk'))
        cabin(c,x+w*.63,y+h*.86,w*.33,h*.3,0,tod in ('night','dusk'))
        for j in range(55):dot(c,x+(j*73)%w,y+(j*117)%h,3,snow,.92)
    c.restore()
    if not lake:
        for q in (.31,.69):rect(c,x+w*q-7,y,14,h,frame)
        rect(c,x,y+h*.32,w,13,frame)
        for d in (-1,1):
            a=x+w*(d+1)/2
            poly(c,[(a+d*53,y-44),(a-d*106,y-44),(a-d*38,y+h*.65),
                    (a-d*72,y+h+32),(a+d*59,y+h+30)],'cf6856',4)
            line(c,[(a-d*62,y+h*.65),(a+d*52,y+h*.65)],gold,16)
        line(c,[(x-106,y-46),(x+w+106,y-46)],'603b3c',14)
    box(c,x-44,y+h+15,w+88,26,frame,6,4)

def indoor(c,name,tod,v):
    import la_props as P
    from la_core import wall_frame,wall_clock,plant
    import bg_things as T
    dark=tod in ('night','dusk')
    cabin_room=name=='house'
    trim='693e39' if cabin_room else 'fff0d5'
    wall={'home':'f7cd99','room':'a0d6c8','house':'bc7950'}[name]
    grad(c,0,0,2400,975,'704950' if cabin_room else 'd39275',wall)
    rect(c,0,222,2400,735,wall)
    if cabin_room:
        for y in range(224,956,73):
            line(c,[(0,y),(2400,y)],'764334',5)
            line(c,[(0,y+5),(2400,y+5)],'e5a365',3)
            for x in range(y%491,2400,670):
                oval(c,x,y+37,31,8,'925037',0,.55,False)
        for x in (85,1510,2290):box(c,x,190,56,794,'794330',4,4)
    else:
        rect(c,0,787,2400,180,'da8266' if name=='home' else '489a94')
        for x in range(0,2400,72):rect(c,x,794,4,160,ink,.17)
        box(c,-10,765,2420,30,trim,2,3)
    for y in (196,926):box(c,-10,y,2420,44,trim,2,4)
    for x in range(120,2400,420):line(c,[(x,190),(x+(x-1200)*.45,0)],trim,22,.65)
    grad(c,0,970,2400,380,'a15d44','efad72')
    floor_lines(c,970,1350,'763c36',a=.58,w=3)
    for w,h,col in ((790,127,'623742'),(769,118,'b6443f'),(695,94,'f3b969'),(682,89,'ba5144')):
        oval(c,1200,1153,w,h,col,0,1,False)
    with cam.on():
        if name=='home':
            if v!='outside':window(c,466,369,638,427,tod)
            else:
                wall_frame(c,615,465,313,207)
                halo(c,780,720,540,535,'ffdb84',.66)
            P.door(c,*cam.world(1850,970),wd=1.12,hd=2.31,col='519085',frame='fff3d5',knob=gold,open_=v=='open')
            if v=='open':
                grad(c,1734,490,232,480,*SKY[tod][:2])
                rect(c,1734,856,232,114,snow)
                pine(c,1920,880,182,dark)
            box(c,411,942,748,88,'9b543b',10,4)
            for x in (435,680,922):
                box(c,x,958,215,55,'d68b4f',8,3);dot(c,x+107,986,9,ink)
            box(c,397,938,776,32,'d74941',14,4)
            box(c,412,847,744,91,'e86e4a',20,4)
            line(c,[(432,922),(1135,922)],'ffcb83',5)
            wall_clock(c,1440,525,78)
            plant(c,2180,1025,2.1)
            wall_frame(c,79,480,215,191)
        elif name=='room':
            window(c,1533,383,476,387,tod)
            xm,z=cam.world(840,1050)
            P.bed(c,xm-.1,z+.38,lm=2.32,wm=1,frame='9a5238',quilt='3b9996')
            if v!='bare':
                T.flag(c,855,640,222,base=True,rot=-.17)
                for x,y in ((853,627),(837,536)):box(c,x-18,y,36,11,'ffe8ae',2,1)
            wall_frame(c,277,482,224,198)
            P.counter(c,1.41,3.73,cam.yz(975),dm=.38,hm=.72,body='bf7543',drawers=True)
            plant(c,1860,839,1.12)
            for j,col in enumerate(('d25543','ffba42','fff0ce')):
                box(c,1555+j*9,826-j*19,141,19,col,4,3)
            wall_clock(c,2190,520,61)
        else:grandpa(c,tod,v,T)
    if dark:
        rect(c,0,0,2400,1350,'1d174b',.32 if tod=='night' else .19)
    if tod=='dawn':rect(c,0,0,2400,1350,'ff967b',.15)
    x=1190 if name=='house' else 1350
    line(c,[(x,0),(x,276)],ink,7)
    halo(c,x,367,520,545,'ffd184',.74 if dark else .34)
    dot(c,x,316,41,'fff3b5')
    poly(c,[(x-46,263),(x+46,263),(x+105,326),(x-105,326)],'b94c3b',5)
    line(c,[(x-99,322),(x+99,322)],gold,7)

def grandpa(c,tod,v,T):
    window(c,1600,340,620,410,tod,True)
    box(c,681,332,608,390,'734236',10,4)
    T.lake_map(c,985,527,644)
    for x in (718,1252):
        for y in (360,694):dot(c,x,y,7,'ad6540')
    box(c,1360,488,81,66,'6a4233',8,4)
    line(c,[(1382,518),(1382,564),(1419,564),(1419,534)],ink,12)
    if v=='axe':T.axe(c,1400,562,211)
    # Iron stove and flue
    halo(c,348,832,418,427,'ffac42',.77)
    box(c,294,-10,92,725,'393440',8,6)
    rect(c,312,0,15,705,'72606a')
    for y in (185,569):box(c,281,y,119,32,'574652',6,3)
    oval(c,354,1008,248,42,ink,0,.32,False)
    for x in (228,443):box(c,x,944,30,65,'483748',5,4)
    box(c,191,683,322,275,'443949',24,7)
    box(c,166,664,372,36,'574753',14,6)
    box(c,221,730,236,167,'1c2132',22,4)
    dot(c,486,806,15,gold)
    for j in range(4):
        x=253+j*51
        fill(c,[(x-24,877),(x-20,822),(x+8,765+j%2*43),(x+31,866)],'f57a26')
        fill(c,[(x-22,874),(x,820),(x+18,874)],'ffe266')
    halo(c,334,847,204,170,'ff8421',.76)
    for x,d in ((790,1),(1310,-1)):
        oval(c,x,1040,110,18,ink,0,.26,False)
        T.chair(c,x,1040,scale(1040),d,.29)
    for i in range(5):
        x=1960+i%3*77+(i//3)*38;y=971-i//3*66
        dot(c,x,y,42,'62383b');dot(c,x,y,35,'edb170');dot(c,x,y,23,'b6653d');dot(c,x,y,18,'f3bc7e')

def door(c,progress):
    # Hinges at x=879. Leaf swings inward, exposing the lit room.
    a=clamp(progress)*pi*.48
    w=262*cos(a);dy=46*sin(a)
    c.save();c.translate(879,503)
    c.transform(cairo.Matrix(w/262,dy/262,0,1-dy/506,0,0))
    box(c,0,0,262,507,'834431',5,6)
    for x in range(8,250,42):
        box(c,x,8,36,489,'af6141',3,2)
    for y in (31,439):box(c,8,y,247,36,'793e32',2,4)
    box(c,64,103,136,151,ink,6,4)
    for x in (72,137):box(c,x,110,56,136,'ffda75',4,2)
    dot(c,220,302,18,ink);dot(c,219,300,12,gold)
    c.restore()
def porch(c,tod,v):
    dark=tod in ('night','dusk')
    for j in range(14):
        box(c,-20,180+j*59,1570,65,'80433c' if dark else 'ac6041',19,5)
        line(c,[(0,192+j*59),(1525,192+j*59)],'ef9a57',5,.41)
    box(c,-20,112,1660,101,'532d35',10,6)
    box(c,-30,80,1705,89,'d8e6fa',36,5)
    for x in (55,1460):box(c,x,193,72,831,'643438',7,5)
    box(c,266,484,347,315,'532d35',6,5)
    for x in (284,442):box(c,x,504,149,269,'ffdb83',6,4)
    halo(c,444,631,353,331,gold,.61)
    box(c,241,778,402,43,snow,16,4)
    box(c,845,469,330,562,'492836',4,6)
    grad(c,879,503,262,507,'ffe2a4','c26f44')
    rect(c,879,887,262,123,'934932')
    line(c,[(880,886),(1141,886)],'f7be73',13)
    if v!='open':door(c,0)
    for x in (740,1266):
        box(c,x-32,566,64,100,ink,8,5)
        box(c,x-24,578,48,76,'ffe693',8,3)
        halo(c,x,620,238,224,'ffb23d',.92)
    c.save();c.translate(0,1010);c.scale(1,angles.get(v,1));c.translate(0,-1010)
    fill(c,[(0,1010),(1544,1010),(1672,1150),(0,1150)],'a36249')
    for y in (1010,1041,1075,1112):line(c,[(0,y),(1540+y-1010,y)],'64373b',5)
    box(c,-20,1145,1695,67,'5a3838',6,4)
    for x in (0,135,279,442,621,1550,1666):
        oval(c,x,1148,109,20,'dfeffd',0,1,False)
    c.restore()
    pine(c,2210,992,706,dark)
    pine(c,1960,962,386,dark)

def hall_door(c,progress):
    c.save();c.translate(1734,490)
    a=clamp(progress)*pi*.48
    c.transform(cairo.Matrix(cos(a),.13*sin(a),0,1-.13*sin(a),0,0))
    box(c,0,0,232,480,'519085',3,3)
    box(c,21,304,190,144,'4a847a',2,2)
    box(c,31,96,170,136,'bfe3f2',2,2)
    dot(c,210,269,13,gold)
    c.restore()

def exterior(c,t):
    # Room and actors are visible only between the exterior casings.
    for y in range(0,1350,82):
        for x,w in ((0,338),(1232,1175)):
            box(c,x,y,w,84,'755358',4,3)
    rect(c,0,0,2400,353,'684752')
    rect(c,0,984,2400,370,'684752')
    rect(c,338,353,894,631,'8dcfff',.12)
    for x in (301,1210):box(c,x,307,57,715,'a9d3ee',6,5)
    for y in (310,973):box(c,280,y,1003,55,'acd8ed',6,5)
    box(c,255,962,1057,46,'edf8ff',21,2)
    for i in range(82):dot(c,(157*i+t*41)%2400,(413*i+t*89)%1350,2+i%6,snow,.86)
