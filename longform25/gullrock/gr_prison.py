"""Gull Rock prison. Import before resolving SL keys. Call live once per scene."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label,floor_lines
R,S=SL.R,SL.S
ink,iron,light,cream,gold,wood='202f40','445867','a9c0bc','fff4d6','ffba52','90543c'
actions={}
cam=R.Cam(410,2.05,1080)
def stage(name,variants=(),seats=None,zone=(80,942,2320,1330),points=None,views=None,lens=cam):
    def add(fn):
        key='gr_'+name
        x,y,r,b=zone
        pts=dict(center=(1200,1110),left=(870,1080),right=(1530,1080))
        pts.update(points or {})
        seats3={k:(*lens.world(a,f),"left" if d<0 else "right",(f-top)/lens.pz(lens.yz(f))) for k,(a,f,top,d) in (seats or {}).items()}
        R.register(key,lens,{k:lens.world(*v) for k,v in pts.items()},
             [[lens.world(*v) for v in ((x,y),(r,y),(r,b),(x,b))]],seats=seats3,
             variants=variants,framings=dict(medium=(1200,733,1540),close=(1200,630,850),high=(1200,475,1680),**(views or {})))
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        S.stage(key,native=True,info=fn.__doc__)(fn)
        return fn
    return add
def live(s,**kw):
    name,tod,v,flags=SL.parse(s.stage)[:4]
    if name=='gr_yard' and hasattr(s,'shot') and not {'hour','minute','clock'} & kw.keys():
        kw.setdefault('line_id',s.shot.line)
    if name in actions: actions[name](s.put,s.u,tod,v,**{**flags,**kw})
def clip(c,x,y,w,h):
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()
def dark(tod): return tod in ('night','storm')
def masonry(c,x,y,w,h,tod,size=100):
    clip(c,x,y,w,h)
    grad(c,x,y,w,h,*({'night':('25364d','607586'),'storm':('142b40','476272'),
         'sunrise':('506681','c0a497')}.get(tod,('707d87','d1c2a7'))))
    rng=Random(23)
    for j in range(int(h/size)+1):
        for i in range(-1,int(w/size/2)+1):
            a=x+size*(2*i+j%2)
            b=y+j*size
            box(c,a,b,size*2-2,size-2,rng.choice([cream,iron,ink,light]),7,3,.14)
            line(c,[(a+8,b+5),(a+size*1.8,b+5)],cream,3,.24)
            if rng.random()<.23: line(c,[(a+23,b+3),(a+33,b+16),(a+27,b+26)],ink,3,.33)
    c.restore()
def floor(c,tod,y=910,wet=False):
    grad(c,0,y,2400,1350-y,* (('405464','1d3346') if dark(tod) else ('827d77','cabda3')))
    floor_lines(c,y,1350,ink,step=250,a=.4,rows=(y+48,y+124,y+240,y+390))
    if wet:
        for i in range(52):
            oval(c,i*397%2400,y+20+i*73%(1330-y),27+i%9*13,4+i%6,light,0,.23)
def lamp(c,x,y,s=1,lit=True):
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-12,-91,24,87,ink)
    if lit: halo(c,0,0,245,240,gold,.63)
    box(c,-36,-51,72,106,gold if lit else iron,14,6)
    box(c,-24,-40,48,80,'fffaca' if lit else '778991',7,0)
    for b in (-52,51): box(c,-45,b-8,90,16,iron)
    line(c,[(-34,10),(34,10)],wood,5)
    c.restore()
def ocean(c,tod,t=0,lamp_on=True,h=620,town=True,sun_x=1530,lamp_x=1364):
    sky,edge,sea,deep={'night':('09233f','398597','226273','0c273e'),
      'storm':('081b31','477482','245465','081e32'),'sunrise':('5486b1','ffb6a4','659da8','274762'),
      'dusk':('867195','ffcc78','558a99','25455b')}.get(tod,('459dd0','fff2ce','399ca8','145674'))
    grad(c,0,0,2400,h,sky,edge)
    halo(c,sun_x,h-183,320,315,cream,.36)
    if tod not in ('storm','rain','flood'): oval(c,sun_x,h-183,74,74,cream,0)
    for i in range(30):
        x=i*457%2700-150
        y=(i*83)%(h-80)
        oval(c,x,y,170+i%6*58,15+i%4*11,sky if tod=='storm' else cream,0,.48 if tod=='storm' else .1)
    if town:
        poly(c,[(0,h)]+[(i*120,h-42-35*sin(i*1.52)) for i in range(21)]+[(2400,h)],iron,0)
        for i in range(59):
            x=i*42; y=h-21-i*17%51
            rect(c,x,y,39,h-y,ink)
            poly(c,[(x-3,y),(x+18,y-19),(x+42,y)],ink,0)
        if lamp_on:
            halo(c,lamp_x,h-29,85,85,gold,.95)
            rect(c,lamp_x-9,h-38,18,19,cream)
    grad(c,0,h,2400,1350-h,sea,deep)
    for i in range(215):
        x=(i*373+16*sin(i+t*2))%2520-60; y=h+9+(i*71)%(1340-h)
        line(c,[(x,y),(x+31,y-3),(x+54+i%8*8,y)],cream if i%3 else ink,2+(y-h)/110,.26)
def rain(c,t):
    for i in range(340):
        x=(i*397-t*488)%2500; y=(i*97+t*1800)%1450-50
        line(c,[(x,y),(x-13,y+48)],cream,3,.36)
def door(c,x,y,w,h,opened=0):
    box(c,x-15,y-15,w+30,h+15,ink)
    clip(c,x,y,w,h)
    grad(c,x,y,w,h,'101d2a','53626a')
    c.translate(-w*opened,0)
    box(c,x,y,w,h,iron,6,7)
    for i in (.06,.64,.9):
        b=y+h*i
        box(c,x,b,w,h*.047,'718587',4,4)
        for f in (.06,.94): oval(c,x+w*f,b+h*.023,7,7,light)
    box(c,x+w*.2,y+h*.23,w*.6,h*.17,ink)
    for j in range(4): rect(c,x+w*(.28+.14*j),y+h*.23,w*.037,h*.17,light)
    box(c,x+w*.73,y+h*.49,w*.17,h*.09,ink)
    box(c,x+w*.76,y+h*.51,w*.11,h*.03,gold)
    c.restore()
def bars(c,open=0):
    """Window local units 800 x 500. Contact at (320-160*open,250), (480+160*open,250)."""
    for x,d in ((110,0),(320,-1),(480,1),(690,0)):
        pts=[(x+160*d*open*sin(pi*i/40)**2,i*12.5) for i in range(41)]
        for dx,w,col in ((0,34,ink),(0,24,iron),(-7,5,light)):
            line(c,[(a+dx,b) for a,b in pts],col,w)
        for y in (0,478): box(c,x-25,y,50,22,iron)
windows={'':(800,118,1),'bed':(815,52,.84),'outside':(574,152,1.08),'window':(240,75,2.4),'side':(1280,118,.98)}
def window(c,tod,v,t,open,lamp_on,weather,drawbars=True,view=None):
    x,y,s=windows[v]
    c.save(); c.translate(x,y); c.scale(s,s)
    box(c,-48,-42,896,578,ink)
    box(c,-36,-30,872,556,'778993')
    clip(c,0,0,800,500)
    if v=='outside':
        masonry(c,0,0,800,500,'night')
        door(c,311,86,180,390)
        lamp(c,600,202,.64)
    else:
        c.save(); c.translate(-800,-230)
        ocean(c,'storm' if weather else tod,t,lamp_on,520)
        if view: view(c)
        if weather: rain(c,t)
        c.restore()
    c.restore()
    if drawbars: bars(c,open)
    box(c,-69,502,938,40,light)
    c.restore()
def bed(c,x,y,w,flip):
    c.save(); c.translate(x,y); c.scale(flip*w/710,1)
    oval(c,350,156,371,35,ink,0,.45)
    for a in (28,680):
        box(c,a-13,-116,26,276,iron)
        oval(c,a,-116,19,19,light)
    box(c,0,30,710,44,iron)
    box(c,5,-1,698,50,cream,19)
    box(c,45,-52,214,54,'fff9ec',25)
    box(c,253,-6,433,90,'577e79',13)
    for i in (285,304,640): rect(c,i,-4,9,85,cream,.75)
    c.restore()
def case(c,x,y):
    box(c,x+84,y-21,86,39,wood)
    box(c,x,y,254,139,wood,16,5)
    for a in (43,193):
        rect(c,x+a,y,18,139,'593e36')
        box(c,x+a-5,y+47,28,28,gold)
    line(c,[(x,y+45),(x+254,y+45)],ink,4)
@stage('cell',('reverse','bed','outside','side','window'),dict(ben=(500,1050,890,1),arthur=(1900,1050,890,-1)),
       (735,945,1665,1330),dict(sill=(1200,660),door=(1200,960)),dict(low=(1200,900,1510)))
def cell(L,o):
    """Two iron beds, return window and landing."""
    c=L.ctx['mid']; v=o['variant']; tod=o['tod']
    masonry(c,0,0,2400,1350,tod,134 if v=='outside' else 97)
    if v=='outside':
        c.save()
        c.move_to(1670,0); c.line_to(2400,0); c.line_to(2400,1350); c.line_to(1950,1350); c.clip()
        ocean(c,tod,town=False); c.restore()
        poly(c,[(375,1099),(1710,1099),(1820,1215),(308,1215)],light)
        masonry(c,310,1215,1510,140,tod)
        return
    if v=='window': return
    y=1000 if v=='bed' else 908
    floor(c,tod,y)
    rect(c,0,y-220,2400,220,'234850',.64)
    for b in (y-228,y-24): rect(c,0,b,2400,16,ink)
    if v=="bed":
        for x in (0,2400): poly(c,[(x,0),(x*.8+230,0),(x*.87+150,995),(x,1120)],ink,0,.46)
    for x in (90,2220):
        box(c,x,0,66,y,iron)
        for b in (80,395,725): box(c,x-9,b,84,26,light)
    if v=='reverse':
        door(c,936,92,528,816)
        for x in (540,1850): lamp(c,x,330,1.25)
    elif v=='side':
        door(c,212,106,430,802); lamp(c,882,365)
    else:
        lamp(c,524,377); lamp(c,1864,377)
    c.save()
    if v=="reverse": c.translate(-678,0)
    for x in (1054,1327): box(c,x,784,22,179,wood)
    box(c,1010,756,380,47,wood)
    for x in (1080,1270):
        oval(c,x+46,724,22,20,cream)
        box(c,x,695,50,60,cream)
        oval(c,x+25,697,24,6,wood)
    c.restore()
    if v!='bed': bed(c,0,890,710,1)
    bed(c,2400,890,710,-1)

    if v=='bed': bed(c,-116,1184,1230,1)
    if not dark(tod) and v!='reverse':
        poly(c,[(810,139),(1580,143),(1010,1350),(-60,1350)],cream,0,.13)
def cell_live(put,t,tod,v,open=0,lamp_on=True,weather=None,door_open=0,bar_z=700,drawer=0,suitcase=True,**kw):
    if v not in ('window','outside'):
        def storage(c):
            x=392 if v=='reverse' else 1070
            box(c,x,805,259,75,'593e36')
            box(c,x,805+drawer*49,259,75,'b57850')
            oval(c,x+130,840+drawer*49,13,10,gold)
        put(500,storage)
        if suitcase: put(1120,lambda c:case(c,1728,981))
    if v=='reverse': put(200,lambda c:door(c,936,92,528,816,door_open))
    else:
        put(150,lambda c:window(c,tod,v,t,open,lamp_on,tod=='storm' if weather is None else weather,False))
        def grille(c):
            x,y,s=windows[v]
            c.save(); c.translate(x,y); c.scale(s,s); bars(c,open); c.restore()
        put(bar_z,grille)
    if v=='outside' and tod=='storm' and weather!=False: put(2000,lambda c:rain(c,t))
actions['gr_cell']=cell_live

def clock(c,x,y,r,hour=7,minute=0):
    for k,col in ((1.1,ink),(1.02,gold),(.96,cream)): oval(c,x,y,k*r,k*r,col,4)
    def pt(i,k): return (x+r*k*sin(pi*i/30),y-r*k*cos(pi*i/30))
    for i in range(60):
        line(c,[pt(i,.76 if i%5==0 else .88),pt(i,.92)],ink,r*(.045 if i%5==0 else .014))
    for i,k in ((hour*5+minute/12,.55),(minute,.73)): line(c,[(x,y),pt(i,k)],ink,.064*r)
    oval(c,x,y,.075*r,.075*r,wood)
def board(c,days=9,wipe=0):
    box(c,0,0,1080,535,wood,8,8)
    box(c,21,21,1038,493,'213e40')
    box(c,-9,504,1098,30,'bd8053')
    rect(c,936,491,59,12,cream)
    clip(c,22,24+475*wipe,1034,475*(1-wipe))
    label(c,'ARTHUR',52,115,91,cream,anchor='l')
    if days is not None: label(c,str(days),1008,115,96,cream,anchor='r')
    line(c,[(44,138),(1035,138)],cream,4)
    names=['TINA','FINCH','BORIS']+[a+b for a in 'BCDFGHJKLMNPRSTVW' for b in ('EL','ANA','OLLY','EN','ORA','IA','IL','AD','O','ARA','INA','ESS','IKE')][:207]+['BEN']
    for i,n in enumerate(names):
        x=42+i//24*112; y=156+i%24*14.5
        label(c,n,x,y,13,cream,anchor='l')
        label(c,str(365 if days==365 else (81+days if n=='BEN' and isinstance(days,int) else 1+i*29%360)),x+98,y,13,light,anchor='r')
    c.restore()
FRONT=[0,3,*range(4,19),1,2,211]
def spot(index):
    if index in FRONT: return 98+116*FRONT.index(index),1130
    row,col=divmod(index-19,24)
    return 73+97*col+row%2*19,616+row*46
def prints(c):
    for i in FRONT:
        x,y=spot(i)
        line(c,[(x-47,y+23),(x+47,y+23)],cream,7,.78)
        for d in (-1,1):
            oval(c,x+22*d,y-4,15,11,ink,0,.68)
            oval(c,x+18*d,y-19,10,5,ink,0,.68)
def simple(c,x,y,i,mood,t):
    spec=K.CAST[f'GR{i-3:03}']
    skin,hair=spec['skin'],spec['hair_col']
    c.save(); c.translate(x,y+(i*7%17)-8+2*sin(i+t))
    s=.86+(i*17%18)/100; c.scale(s,s)
    for d in (-1,1):
        box(c,16*d-9,102,18,66,iron)
        oval(c,18*d,170,13,6,ink)
    box(c,-41,22,82,92,ink,19)
    for j in range(3): rect(c,-38,44+j*24,76,13,cream)
    if i%6==0: oval(c,17,-34,19,18,hair)
    oval(c,0,0,34,36,skin,3)
    if i%7:
        oval(c,0,-22,36,18+i%4,hair)
        for a in range(3): oval(c,-24+a*18,-15,10,9+(a+i)%8,hair,0)
    for d in (-1,1):
        x=d*13
        if spec['glasses']: oval(c,x,5,12,11,cream,3,.65)
        oval(c,x+(-5 if mood=='look_left' else 0),7 if mood=='read' else 3,4,6,ink,0)
        line(c,[(x,-7),(x+d*9,-13 if mood=='hostile' else -7)],ink,3)
    line(c,[(-5,20),(6,20)],ink,3)
    if mood=='read': box(c,-28,26,56,38,cream)
    c.restore()
def crowd(c,mood='line',hide=(),t=0,state='dry',scarf=False):
    import gr_people as G
    read=mood=='read'
    for row in range(8):
        for i in range(19+24*row,43+24*row):
            if i not in hide: simple(c,*spot(i),i,mood,t)
        if read: rect(c,0,655+row*46,2400,12,wood)
    if read:
        for x in range(75,2400,225): box(c,x,1052,22,91,wood)
        box(c,0,1040,2400,21,'bb845d')
    for i in FRONT:
        if i in hide: continue
        who=G.LINE[i]; x,y=spot(i)
        p=G.pose(who,t+i*.37,-1 if i%2 else 1,{'hostile':'angry','listen':'focused'}.get(mood,'neutral'),
                 version='scarf' if i==0 and scarf else None,state=state,move='sofa' if read else 'idle')
        p.update(face_yaw=-.65 if mood=='look_left' else .09*(i%5-2),look={'look_left':(-1,0),'read':(0,.9),'listen':(0,-.5)}.get(mood,(.14*(i%5-2),0)))
        if read:
            h=K.CAST[who]['body']['height']*K.PPM*.64
            p.update(reach={'l':(-40/h,-126/h),'r':(40/h,-126/h)},mouth=0)
        K.draw(c,who,x,y,p,t,scale=.64)
        if scarf and who=='ARTHUR':
            for j,col in enumerate((gold,cream,'7d5372','667b46')):
                line(c,[(x-32,y-187+5*j),(x,y-178+5*j),(x+30,y-186+5*j)],col,6)
    if read:
        for x in range(45,2400,385): box(c,x,1020,30,163,wood)
        box(c,0,993,2400,66,'c9935c')
        for i in FRONT:
            if i in hide: continue
            x,y=spot(i)
            box(c,x-39,970,78,56,cream)
            for j in range(4): line(c,[(x-32,980+j*10),(x+22+j%2*10,980+j*10)],iron,2)

@stage('hall',('board','stairs','breakfast'),dict(bench_l=(810,1100,945,1),bench_r=(1590,1100,945,-1)),
       points=dict(laundry=(2090,940),stairs=(315,948),warden=(1200,1280)),
       views=dict(board=(1200,387,1260),gap=(2110,1000,580),clock=(441,245,695)))
def hall(L,o):
    """Count from Holt's side."""
    c=L.ctx['mid']; tod=o['tod']; v=o['variant']
    masonry(c,0,0,2400,940,tod)
    floor(c,tod,925)
    for x in (35,300,1790,2055):
        box(c,x,36,226,490,ink)
        grad(c,x+12,48,202,465,'75b3cd','fff3ce')
        for a in (73,145): rect(c,x+a,40,12,480,iron)
        for b in (156,368): rect(c,x,b,220,12,iron)
        poly(c,[(x+10,513),(x+210,513),(x+540,1110),(x+211,1110)],cream,0,.13)
    for x in (586,1765): box(c,x-28,0,56,924,iron)
    for i in range(9):
        box(c,0,555+i*41,211+i*51,370-i*41,iron,3)
        rect(c,0,555+i*41,211+i*51,7,light)
    line(c,[(80,355),(600,745),(600,922)],ink,17)
    for i in range(5): rect(c,80+i*102,355+i*77,12,224,ink)
    door(c,2000,485,306,437)
    box(c,1980,426,344,69,wood)
    label(c,'LAUNDRY',2152,477,49,cream)
    for x in (600,1766): lamp(c,x,620,.8)
    if v=='breakfast':
        for x in (660,1430):
            for a in (12,268): box(c,x+a,950,23,150,wood)
            box(c,x,945,313,27,wood)
    if v=='stairs':
        door(c,840,130,660,795)
        lamp(c,1590,402)
def hall_live(put,t,tod,v,days=9,wipe=0,hour=7,minute=0,mood=None,hide=(),state='dry',scarf=False,door_open=0,**kw):
    def fittings(c):
        clock(c,427,227,155,hour,minute)
        if v!='stairs':
            c.save(); c.translate(655,68); board(c,days,wipe); c.restore()
        else: door(c,840,130,660,795,door_open)
        prints(c)
    put(100,fittings)
    if v=='breakfast' and not mood:
        def table(c):
            for x in (622,1730): box(c,x,924,38,252,wood)
            box(c,555,882,1290,74,'ba8159')
        put(1180,table)
    if mood: put(1130,lambda c:crowd(c,mood,hide,t,state,scarf))
actions['gr_hall']=hall_live

def tower(c,x,y,s,t,beam=False):
    c.save(); c.translate(x,y); c.scale(s,s)
    poly(c,[(-76,84),(76,84),(124,615),(-124,615)],cream,6)
    for j in range(2):
        y1=176+j*212; w=85+j*19
        poly(c,[(-w,y1),(w,y1),(w+8,y1+95),(-w-8,y1+95)],'9a573a')
        box(c,-17,y1+110,34,54,ink)
    box(c,-93,-54,186,140,iron)
    box(c,-79,-39,158,107,gold if beam else '163243')
    if beam:
        a=cos(t*1.42)
        poly(c,[(0,-34),(8000*a,-420),(8000*a,920),(0,68)],cream,0,.28)
        halo(c,0,5,280,280,gold,.72)
        oval(c,0,5,45,45,cream)
    for i in (-1,0,1): rect(c,52*i-4,-46,8,120,ink)
    box(c,-129,73,258,24,ink)
    poly(c,[(-120,-55),(0,-140),(120,-55)],wood,6)
    c.restore()
def fogbank(c,t,amount):
    for i in range(48):
        x=(i*417+45*t)%3300-450
        halo(c,x,435+i*83%479,510,193,'f5f6ef',amount*.36)
def fall(t):
    """Normalized turn, impact plume age and submergence. t in [0,1]."""
    p=min(1,max(0,t/.72))
    return pi*.5*(.22*p*p+.78*p**4),max(0,min(1,(t-.68)/.32)),max(0,min(1,(t-.72)/.14))
def surge(c,u):
    age=u/.79
    if not 0<age<1:return
    rise=4*age*(1-age)
    rng=Random(321)
    lip=[]
    for i in range(-180,181):
        a=i/180
        k=(1-a*a)**.65*rise
        x=1200+a*(650+400*age)
        y=925-k*(504+48*sin(7*a-2*age)+28*cos(15*a)+14*sin(26*a))
        lip.append((x,y,k))
        if i%12==0:halo(c,x,y-14,185,183,'cefafa',.53*k)
    for depth,col in ((0,'dbfff9'),(.08,'8adbdc'),(.24,'419dae'),(.47,'24708b'),(.77,'205575')):
        pts=[(x,y+k*depth*(440+45*sin(x*.016-age*5))) for x,y,k in lip]
        poly(c,pts+[(pts[-1][0],930),(pts[0][0],930)],col,0)
    # Overlapping rolling breakers, with the underside travelling ahead of the crest.
    for dy,col in ((58,'65bfcb'),(28,'acf0ea'),(0,'ecfffa')):
        for j,(x,y,k) in enumerate(lip[::4]):
            b=(x-1200)/900
            roll=1+.45*sin(j*.65-age*4)+.2*cos(j*2)
            oval(c,x+85*b*k*age,y+k*(dy+age*62*roll),17+54*k, k*(26+32*roll),col,0)
    for i in range(240):
        x,y,k=rng.choice(lip)
        r=rng.uniform(1,5)
        oval(c,x+(x-1200)*age*.09,y-k*rng.uniform(8,119),r,r*1.24,'efffff',0,k)

def wash(c,u):
    if not 0<u<1: return
    u=max(0,(u-.34)/.66)
    reach=sin(pi*u)**1.4
    for j in range(3):
        edge=[]
        for x in range(380,2021,4):
            a=(x-1200)/820
            y=918+reach*(1-a*a)**.5*(201-57*j+32*sin(x*.014+u*4)+14*cos(x*.041)+6*sin(x*.097+8*u))
            edge.append((x,y))
        poly(c,edge+[(2020,916),(380,916)],'44899a',0,.71*reach)
        line(c,edge,'ddfff7',10-j*2,.94*reach)
        for i in range(5,380,17):
            line(c,[(x,y-14) for x,y in edge[i:i+9]],cream,4,.74*reach)

def slab(c,t,tod):
    angle,u,sink=fall(t)
    if 0<u<1:
        clip(c,0,0,2400,919)
        surge(c,u)
        c.restore()
    if sink<1:
        def p(x,h,z=0):
            depth=h*sin(angle)+z*cos(angle)
            k=2050/(2050+depth)
            return 1200+x*k,512+(397-h*cos(angle)+z*sin(angle)+sink*300)*k
        clip(c,0,0,2400,917)
        # Oblique broken return and cap, exposed as the wall pulls free.
        def back(x,h):
            a,b=p(x,h)
            return a+185*sin(angle),b-118*sin(angle)
        for j in range(7):
            h=105*j
            poly(c,[p(820,h),back(820,h),back(820,h+105),p(820,h+105)],'263d50',5)
        for x in range(-820,820,205):
            poly(c,[p(x,735),p(x+205,735),back(x+205,735),back(x,735)],'809b9e',5)
        poly(c,[p(-821,0),p(821,0),p(821,735),p(-821,735)],ink)
        for j in range(7):
            h=j*105
            for i in range(-1,8):
                x=max(-820,-820+i*205+j%2*102)
                a=min(820,-615+i*205+j%2*102)
                if a<=x: continue
                col=('496273','405869','354d61','4b6171')[(j*13+i*7+i*j)%4]
                poly(c,[p(x,h),p(a,h),p(a,h+104),p(x,h+104)],col,5)
                line(c,[p(x+7,h+97),p(a-9,h+97)],light,4,.39)
                if (i+j)%3==0: line(c,[p(x+18,h+101),p(x+38,h+72),p(x+29,h+62)],ink,4)
        for x in (-777,-430,406,730):
            poly(c,[p(x,0),p(x+47,0),p(x+47,730),p(x,730)],iron,5)
            for j in range(7):
                a,b=p(x+24,j*105+50); oval(c,a,b,8,8,light)
        poly(c,[p(-820,711),p(820,711),p(820,742),p(-820,742)],light)
        c.restore()
    rng=Random(76)
    if 0<t<.1:
        for i in range(46):
            x=1200+(-1)**i*(812-t*rng.uniform(0,920))
            halo(c,x,rng.uniform(253,896)-530*t,104,78,'d3b994',.31*sin(10*pi*t))
def yard_minutes(data):
    if data['light']=='storm':
        return 10 if data['ch']==11 else max(1420,data['clock'])
    return data['clock']

def yard_live(put,t,tod,v,fall=0,beam=False,fog=0,flash=0,hour=None,minute=None,weather=None,
              mood=None,hide=(),state='wet',scarf=True,gate=0,wet=None,line_id=None,**kw):
    clock_time=kw.get("clock")
    if clock_time is None and line_id:
        import cast
        clock_time=yard_minutes(cast.state(line_id,'gr_yard:'+tod+'+'+v))
    if clock_time is not None: hour,minute=divmod(clock_time,60)
    if hour is None:
        hour,default_minute=divmod(1420 if tod=="storm" or weather else 420,60)
        if minute is None:minute=default_minute
    if minute is None:minute=0
    def setpiece(c):
        ocean(c,'storm' if weather else tod,t,False,520)
        for i in range(5):
            y=620+i*69
            pts=[(x,y+(13+i*3)*sin(x*.017+t*2+i)+9*cos(x*.046+t)) for x in range(0,2410,12)]
            poly(c,pts+[(2400,942),(0,942)],('244e60' if dark(tod) else '39869a') if i%2 else '32788a',0,.73)
            line(c,pts,'d7f6ed',4+i,.61)
        tower(c,1925,116,.78,t,beam)
        poly(c,[(1660,697),(1787,555),(1846,536),(2040,531),(2150,718)],ink)
        poly(c,[(1660,697),(1787,555),(1866,567),(1802,622)],iron)
        for x,d in ((380,1),(2020,-1)):
            poly(c,[(x,269),(x+d*125,329),(x+d*125,825),(x,918)],ink)
            for j in range(7): line(c,[(x,273+j*92),(x+d*125,332+j*71)],iron,4)
        slab(c,fall,tod)
        for x in (0,2020):
            masonry(c,x,272,380,658,tod)
            box(c,x,255,380,44,light)
            for j in range(5):
                box(c,x+j*78,223,54,46,iron)
        masonry(c,43,117,301,788,tod)
        box(c,24,85,343,40,wood)
        clock(c,193,279,122,hour,minute)
        door(c,61,456,266,463,gate)
        lamp(c,2216,560,1.23,dark(tod))
        floor(c,tod,918,tod!='day' if wet is None else wet)
        wash(c,max(0,(fall-.68)/.32))
        for x in (368,2020):
            for i in range(11):
                a=x+cos(i*19)*76
                poly(c,[(a-45,929),(a-23,883-i%4*13),(a+32,895),(a+58,935)],iron)
        if fog: fogbank(c,t,fog)
        box(c,2040,911,311,154,iron)
        box(c,2028,911,335,34,light)
        prints(c)
    put(50,setpiece)
    if mood: put(1130,lambda c:crowd(c,mood,hide,t,state,scarf))
    if weather if weather is not None else tod=='storm': put(1800,lambda c:rain(c,t))
    if flash: put(1900,lambda c:rect(c,0,0,2400,1350,cream,flash))
@stage('yard',('hole','fog'),seats=dict(stone=(2190,1065,911,-1)),zone=(45,949,2010,1330),points=dict(gate=(210,960),push=(1200,950)),views=dict(gap=(2110,1000,580),tower=(355,245,700)))
def yard(L,o):
    """Sea wall and count yard."""
    ocean(L.ctx['mid'],o['tod'],lamp_on=False)
def yard_options(put,t,tod,v,**kw):
    if v in ('hole','fog'): kw.setdefault('fall',1)
    if v=='fog': kw.setdefault('fog',1)
    yard_live(put,t,tod,v,**kw)
actions['gr_yard']=yard_options

@stage('corridor',('bare','gallery'),points={'cell'+str(i):(220+i*390,980) for i in range(6)},
       seats=dict(bench=(2130,1130,984,-1)),zone=(45,947,1940,1340),views=dict(low=(1150,920,1500)))
def corridor(L,o):
    """Iron gallery, removable doors."""
    c=L.ctx['mid']; tod=o['tod']
    masonry(c,0,0,2400,940,tod)
    floor(c,tod,930)
    for x in range(25,2400,390):
        box(c,x-16,0,36,938,iron)
        for y in range(48,915,186): oval(c,x+2,y,9,9,light)
        box(c,x+53,78,284,135,ink)
        grad(c,x+62,89,265,111,'21578b' if dark(tod) else '4197cc','cdf5ef')
        for a in range(3): rect(c,x+115+a*75,84,11,124,iron)
        poly(c,[(x+62,200),(x+327,200),(x+700,930),(x+411,930)],light,0,.17)
        for a in (359,773): box(c,x+17,a,36,14,light)
    for x in (2020,2270): box(c,x,987,25,143,wood)
    box(c,1960,984,385,33,wood)
def corridor_live(put,t,tod,v,doors=None,removed=(),index=2,open=0,**kw):
    def panels(c):
        for i in range(6):
            x=220+i*390
            gone=(v=='bare' if doors is None else not doors) or i in removed
            door(c,x-138,314,276,617,1 if gone else open if i==index else 0)
            if gone or i==index and open:
                clip(c,x+138-276*(1 if gone else open),314,276*(1 if gone else open),617)
                masonry(c,x-138,314,276,550,'night',54)
                rect(c,x-138,864,276,67,iron)
                c.save(); c.translate(x-136,774); c.scale(.41,.54)
                bed(c,0 if i%2==0 else 655,0,620,1 if i%2==0 else -1); c.restore()
                box(c,x-78,440,156,119,ink)
                grad(c,x-72,446,144,107,"38728c","c0dfd7")
                c.save(); c.translate(x-72,446); c.scale(.18,.214); bars(c); c.restore()
                c.restore()
            box(c,x-63,238,126,56,ink)
            label(c,str(210+i),x,281,42,cream)
            if i%2==0: lamp(c,x+195,438,.75)
    put(80,panels)
    def rail(c):
        for x in range(10,2400,119): rect(c,x,1160,15,310,ink)
        for y in (1150,1280): box(c,-15,y,2430,31,iron)
    if v=='gallery': put(1450,rail)
actions['gr_corridor']=corridor_live

def crag(c,x,y,w,h):
    c.save(); c.translate(x,y); c.scale(w/400,h/400)
    poly(c,[(0,0),(20,-175),(96,-302),(125,-372),(258,-400),(353,-315),(400,0)],ink)
    poly(c,[(0,0),(20,-175),(96,-302),(125,-372),(258,-400),(169,-238),(115,-179)],iron)
    poly(c,[(125,-372),(258,-400),(353,-315),(236,-343),(169,-305)],'84949a')
    poly(c,[(256,-319),(344,-296),(378,-38),(300,-174)],'374656')
    line(c,[(51,-135),(113,-238),(146,-252)],light,5,.42)
    c.restore()
def flock(c,t,count):
    rng=Random(552)
    c.save(); c.set_source_rgba(.98,.98,.89,.75)
    for i in range(count):
        x=(rng.random()*2640+33*t)%2640-120
        y=213+sin(x*.006+t*.3)*93+rng.gauss(0,60)
        s=1.5+rng.random()*3 if i>90 else 11+rng.random()*22
        h=s*(.26+.35*sin(i+t*4))
        c.move_to(x-s,y-h); c.line_to(x,y); c.line_to(x+s,y-h)
        c.line_to(x,y+s*.22); c.close_path()
    c.fill(); c.restore()
def gull(c,x,y,t):
    c.save(); c.translate(x,y)
    for a in (-18,13):
        line(c,[(a,-50),(a,0),(a+19,0)],gold,8)
    poly(c,[(-24,-55),(-126,-77),(-48,-34)],cream)
    oval(c,0,-52,73,37,cream)
    poly(c,[(-91,-67),(23,-78),(42,-59),(-26,-39)],light)
    oval(c,52,-94,35,37,cream)
    oval(c,66,-101,6,7,ink)
    poly(c,[(80,-96),(126,-80),(80,-77)],gold)
    c.restore()
def rock_live(put,t,tod,v,beam=False,lamp_on=None,gulls=9000,fog=0,open=0,weather=None,cover=True,**kw):
    def island(c):
        ocean(c,'storm' if weather else tod,t,tod!='storm' if lamp_on is None else lamp_on,692,sun_x=2150,lamp_x=2180)
        flock(c,t,gulls)
        if v=='cliff':
            masonry(c,0,0,1180,1040,tod,138)
            c.save(); c.translate(186,96); c.scale(.92,.92)
            masonry(c,0,0,800,500,'night')
            lamp(c,400,195,1.1); bars(c,open); box(c,-36,499,872,37,light)
            c.restore()
            tower(c,1510,145,.86,t,beam)
            crag(c,1160,1027,820,392)
        else:
            tower(c,1660,142,.73,t,beam)
            for i in range(4): crag(c,392+i*365,1000,547,510+i%2*67)
            masonry(c,533,359,1052,230,tod,46)
            for x in (502,941,1440):
                masonry(c,x,280,193,312,tod,42)
                box(c,x-12,268,217,33,light)
                for j in range(3): box(c,x+j*71,231,48,43,iron)
            for j in range(2):
                for i in range(13):
                    x=562+i*83; y=389+j*93
                    box(c,x,y,56,46,gold if (j*13+i)%5==0 else ink)
                    c.save(); c.translate(x,y); c.scale(.07,.092); bars(c,open if (i,j)==(5,0) else 0); c.restore()
            for i in range(7): crag(c,260+i*256,1008,404,185+i*103%264)
        if fog or v=='fog': fogbank(c,t,fog or 1)
        for i in range(7):
            y=998+i*63
            box(c,-20,y,2440,64,'96664c' if i%2 else 'ab7654',3,5)
            for x in range(150,2400,375): oval(c,x,y+24,6,6,ink)
        for x in (129,574,1850,2230):
            box(c,x-44,913,88,156,wood)
            oval(c,x,913,44,14,'cc9967')
            for i in range(4): box(c,x-52,955+i*15,104,15,cream)
        if dark(tod): rect(c,0,995,2400,355,ink,.36)
    put(1164,lambda c:gull(c,1810,1164,t))
    put(100,island)
    if cover: put(1200,lambda c:crag(c,-125,1370,839,740))
    if tod=='storm' if weather is None else weather: put(1800,lambda c:rain(c,t))
@stage('rock',('cliff','fog','landing'),zone=(721,1024,2290,1340),points=dict(guard=(1100,1100),landing=(1640,1150)),
       seats=dict(post=(1850,1069,913,-1)),views=dict(cliff=(620,410,1220),island=(1200,498,1760)))
def rock(L,o):
    """Fort, landing, gulls and lamp."""
    ocean(L.ctx['mid'],o['tod'])
actions['gr_rock']=rock_live
