"""Summer in Bell Quay. Import before stage lookup. All screen units at 2400x1350."""
from math import pi, sin, cos
from random import Random
from functools import lru_cache
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,label,plant,wall_frame,floor_lines,wall_clock,house_row,tree_round,hedge,string_lights,dk
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,teal,gold,red,wood='30344a','fff4d6','218782','ffb83f','ce4338','995639'
moves={}

def layout(key,points,y0=900,seats=None,lens=None,zones=None):
    cam=lens or R.Cam(515,1.85,1080)
    floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]]
            for a,b,d,e in (zones or [(0,y0,2400,1350)])]
    R.register('sm_'+key,cam,{k:cam.world(*xy) for k,xy in points.items()},floors,
               seats={k:(*cam.world(x,y),'front',h) for k,(x,y,h) in (seats or {}).items()})

def stage(name):
    def wrap(fn):
        key='sm_'+name
        R.MODULE[key]=__file__
        R.ENGINE_SETS.add(key)
        S.stage(key,tod='day',info=fn.__doc__ or name)(fn)
        return fn
    return wrap

def live(s,**opts):
    key,tod,v,_,_,_,empty=SL.parse(s.stage)
    if key in moves:
        moves[key](s.put,s.u,tod,v,empty,**opts)

def town(c,tod,g=820):
    R.hsky(c,tod,g,sun=(1930,176,87))
    house_row(c,g,Random(7),lit=.75 if tod=='night' else 0)
    for i in range(7):
        tree_round(c,i*420-55,g,.7+i%3*.19,i)
    grad(c,0,g,2400,1350-g,'ffebbc','dfab80')
    floor_lines(c,g,1350,'b4785a',rows=range(g+32,1350,95),a=.42)

def pane(c,x,y,w,h):
    box(c,x-9,y-9,w+18,h+18,cream)
    grad(c,x,y,w,h,'335368','78b5bc')
    poly(c,[(x,y+h*.7),(x+w*.55,y),(x+w*.83,y),(x,y+h)],'fffef1',0,.22)
    rect(c,x+w*.5-4,y,8,h,cream)
    rect(c,x,y+h*.43,w,7,cream)
    box(c,x-17,y+h,w+34,13,'efce9d',3)

def canopy(c,x,y,w,col):
    for i in range(11):
        a=x+w*i/11
        b=w/11
        hue=cream if i%2 else col
        box(c,a,y,b,65,hue,12,2)
        poly(c,[(a,y+35),(a+12,y-18),(a+b+12,y-18),(a+b,y+35)],hue,1)

def masonry(c,x,y,w,h,size=60):
    rect(c,x,y,w,h,'c59066')
    for i in range(int(h/size)):
        for j in range(-1,int(w/(2*size))+1):
            a=j*size*2+(i%2)*size
            b=min(w,a+size*2)
            if b>max(0,a):
                box(c,x+max(0,a),y+i*size,b-max(0,a),size,('f2c997','fedba6','efc48e','ffdeaf')[(i*7+j*j)%4],5,2)

def _beach_spots():
    """200 people in loose groups on the sand, 100 each side, size by the beach lens (horizon 680). Far to near."""
    r=Random(17);out=[]
    for y,n in ((768,22),(792,19),(824,16),(862,14),(904,12),(950,10),(996,7)):
        for side in (0,1):
            lo,hi=(6,790 if y<800 else 850) if not side else (1612 if y<800 else 1555,2394)
            step=(hi-lo)/n;a=lo+step*.5
            for j in range(n):
                shift=step*.30*sin(j*1.9+y)+r.uniform(-.16,.16)*step     # groups of two and three, then a gap
                yy=y+r.uniform(-9,9)
                out.append((a+j*step+shift,yy,max(48,1.66*(yy-680)/2.92*r.uniform(.93,1.07)*1.06)))
    return sorted(out,key=lambda q:q[1])
BEACH_SPOTS=_beach_spots()

def citizen(c,i,x,y,h,down=1,bucket=False,fire=False,soup=False,*,face_yaw=None):
    who=K.extra(321+i,'adult')
    # Preserve all 200 beach extras in two staggered banks of five rows.
    if 80<=i<280:
        x,y,h=BEACH_SPOTS[i-80]
        y-=603
        if 0<down<1:
            down=max(0,min(1,1-((1-down)*210-((i-80)*73%200))/11))
            bucket=False
    import cast as wardrobe
    if fire:who=wardrobe.FIRE[i%4]
    if 32<=i<38:who=wardrobe.QUEUE[i-32]
    scale=h/K.height(who)
    if fire or 32<=i<38:
        pose=M.pose('idle',.3+i*.04,1 if fire else -1,who)
        if soup:pose.update(reach={'l':(-.15*_pot_size(i),-.47),'r':(.15*_pot_size(i),-.47)},arms_front=True,emo='happy' if i%3 else 'smile')
        rig=K.draw(c,who,x,y,pose,scale=scale)
        if soup:
            pot(c,x,y-.47*h+.3*h*250/530*_pot_size(i),h/530,variant=i)
            M._hands(c,dict(who=who,r=rig))
        return
    top=('bf4551','e29333','449578','8a5980','a55437','779246')[i%6]
    pose=dict(reach={'r':(.245,-.82+.44*down)},arms_front=True) if down<1 or bucket else {}
    if pose:pose.update(motion_yaw=.19 if x<1200 else -.19)
    if down<1:
        pose['reach']['r']=(.11+.06*down,-.98+.58*down)
    if face_yaw is not None:
        pose.update(face_yaw=face_yaw,motion_yaw=.19 if x<1200 else -.19,look=(0,-.46))
    if soup: pose=dict(emo='happy' if i%2 else 'smile',reach={'l':(-.15*_pot_size(i),-.47),'r':(.15*_pot_size(i),-.47)},arms_front=True)
    rig=K.draw(c,who,x,y,pose,scale=scale,top=ink if fire else top,outfit='worker' if fire else 'tee')
    if fire:
        oval(c,x,y-h*.965,h*.159,h*.078,gold,2)
        box(c,x-.19*h,y-.96*h,.38*h,.04*h,gold,4)
        for k in (.4,.51):
            rect(c,x-h*.105,y-h*k,h*.21,h*.032,'e6ef77')
    if down<1:
        a,b=rig['hands']['r']
        box(c,a-.048*h,b-.081*h,h*.096,h*.162,ink,3,1)
        oval(c,a-.018*h,b-.054*h,h*.013,h*.013,cream,0)
        box(c,a-.054*h,b-.102*h,.108*h,.185*h,'202135',3,1)
        box(c,a-.044*h,b-.088*h,.088*h,.146*h,'8cb7bf',2,0)
        oval(c,a-.022*h,b-.066*h,.016*h,.016*h,ink,0)
        line(c,[(a-.026*h,b+.024*h),(a+.028*h,b-.036*h)],cream,.012*h)
    if bucket:
        a=x+h*.245
        line(c,[(a-h*.09,y-h*.29),(a,y-h*.38),(a+h*.09,y-h*.29)],ink,h*.017)
        poly(c,[(a-h*.1,y-h*.29),(a+h*.1,y-h*.29),(a+h*.07,y-h*.09),(a-h*.07,y-h*.09)],gold,1)
        oval(c,a,y-h*.29,h*.1,h*.022,'58cbce',1)
    if soup:
        pot(c,x,y-.47*h+.3*h*250/530*_pot_size(i),h/530,variant=i)
        M._hands(c,dict(who=who,r=rig))

def crane(c,x,y,tip,hook,col=gold):
    a,b=tip
    box(c,x-97,y-56,194,41,col)
    for j in (-66,-22,22,66): oval(c,x+j,y-17,17,17,ink)
    line(c,[(x,y-44),tip],ink,24)
    line(c,[(x,y-44),tip],col,17)
    line(c,[(x,y-44),(x-28,y-156),tip,hook],ink,5)
    box(c,x-40,y-100,80,55,col)
    box(c,x-26,y-95,47,31,ink)
    oval(c,a,b,14,14,col)
    oval(c,*hook,9,9,red)

def _rim(x=1040,y=1056,rx=240,ry=44,seed=5,n=34):
    r=Random(seed)
    out=[]
    for i in range(n):
        t=i*2*pi/n
        k=1+(r.uniform(-.085,.06) if i%2 else r.uniform(-.02,.085))
        out.append((x+rx*k*cos(t),y+ry*k*sin(t)))
    return out

def pit(c,grow=1,x=1040,y=1056,rx=240,ry=44,ledge=False):
    """Sinkhole seen from standing height: paving edge, sand, dark earth, broken old pipe. Mom's place is the near lip at x 1180."""
    if grow<=.02:return
    pts=_rim(x,y,rx*grow,ry*(.25+.75*grow))
    c.save()
    c.new_path();c.move_to(*pts[0])
    for q in pts[1:]:c.line_to(*q)
    c.close_path()
    K._rgb(c,'241a2e');c.fill_preserve();c.clip()
    for dy,col in ((0,'e3b283'),(6,'b9794f'),(9,'d9a266'),(19,'a5683f'),(31,'6b4038'),(45,'3a2736'),(58,'1f1729')):
        poly(c,[(a,b+dy*grow) for a,b in pts],col,0)
    r=Random(9)
    for i in range(26):
        a=x+r.uniform(-.8,.8)*rx*grow
        oval(c,a,y-ry*grow*(1-((a-x)/rx/max(grow,.1))**2)**.5+r.uniform(13,33)*grow,r.uniform(2,5),r.uniform(1.5,3),('8d5a3e','c58d5b')[i%2])
    if grow>.6:                                             # the old pipe that broke, still running
        px,py=x-128,y-ry*.55+15
        box(c,px-42,py-8,54,16,'7d8c94',3)
        box(c,px+5,py-11,10,22,'98a6ad',2)
        oval(c,px+16,py,4.5,8,'2b3440')
        poly(c,[(px+15,py-4),(px+30,py+2),(px+37,py+40),(px+24,py+40),(px+22,py+6),(px+15,py+5)],'9fdcee',0,.85)
    c.restore()
    line(c,pts+[pts[0]],'8a5638',2.2)
    if ledge:                                               # the last solid stone, under her feet
        shelf=[(1122,1106),(1131,1083),(1150,1074),(1181,1071),(1230,1070),(1262,1078),(1278,1096)]
        poly(c,[(a,b+13) if 1131<a<1270 else (a,b) for a,b in shelf],'8a5638',0)
        poly(c,shelf,'f0d09c',0)
        line(c,shelf,'8a5638',2.2)
    near=[q for q in pts if q[1]>y+3]
    line(c,sorted((a,b+2.2) for a,b in near),'fbe0b4',2.4)
    for i,(a,b) in enumerate(pts):                          # short cracks and loose paving round the rim
        if i%4==1:
            dx,dy=(a-x)/rx,(b-y)/ry
            line(c,[(a,b),(a+17*dx+5,b+7*dy),(a+36*dx,b+11*dy+1)],'8a5638',1.8)

def crack(c,pts,w=9,share=1.,branches=()):
    """Split in the paving: a tapering dark wedge with a lit far edge, never a drawn line."""
    if share<=.01:return
    m=max(2,int(round(1+share*(len(pts)-1))))
    use=pts[:m]
    up,down=[],[]
    for i,(a,b) in enumerate(use):
        k=w*(1-i/(len(use)-.98))**.8*(1.25 if i%2 else .8)
        up.append((a+(i%2)*3,b-k*.42));down.append((a-(i%2)*4,b+k*.58))
    poly(c,[(a,b+2.4) for a,b in up]+[(a,b+2.6) for a,b in down[::-1]],'ffe8bf',0)
    poly(c,up+down[::-1],'3a2433',0)
    for i,(dx,dy) in branches:
        if i<m-1:
            a,b=use[i]
            poly(c,[(a-3,b),(a+dx*.5+2,b+dy*.42),(a+dx,b+dy),(a+dx*.5-3,b+dy*.6)],'3a2433',0)

SPLIT=[(1262,1062),(1300,1078),(1322,1074),(1361,1090),(1380,1085),(1424,1100),(1450,1096),(1502,1108)]

def rubble(c,x=1535,g=1096):
    """Fallen stones heaped against the café door, never a laid wall."""
    r=Random(21)
    rows=((0,((-118,31),(-72,39),(-21,44),(33,41),(82,37),(125,27))),(-31,((-84,31),(-35,38),(17,40),(68,33),(103,21))),(-62,((-55,29),(-10,33),(36,29))),(-88,((-27,23),(7,21))))
    oval(c,x+3,g+8,158,15,'8a5638',0,.28)
    for j,(dy,stones) in reversed(list(enumerate(rows))):
        for i,(dx,sz) in enumerate(stones):
            tilt=r.uniform(-.5,.5)
            n=6+(i+j)%2
            pts=[]
            for q in range(n):
                t=tilt+q*2*pi/n
                rr=sz*r.uniform(.84,1.08)
                pts.append((x+dx+rr*cos(t)*.80,g+dy-sz*.40+rr*sin(t)*.60))
            col=('d9a878','c48d66','e8bf8b','b87c58')[(i*3+j)%4]
            poly(c,pts,col,2)
            top=[(a,b) for a,b in pts if b<g+dy-sz*.40]
            if len(top)>1:line(c,[(a+1,b+4) for a,b in sorted(top)],'ffe2b4',3)
    for i in range(9):
        a=x-172+i*41+r.uniform(-9,9)
        oval(c,a,g+10+r.uniform(-3,9),r.uniform(5,10),r.uniform(3.5,6),('c48d66','d9a878','b87c58')[i%3],1.6)

def clocktower(c,state='before',lean=1,time=(10,8),shift=None,hole=1):
    k=lean if state in ('open','cranes') else 0
    x=1140-55*((state!='before') if shift is None else shift)
    y=1080-86*k
    if state in ('open','cranes'):
        pit(c,hole,ledge=lean>.95)
        crack(c,SPLIT,10,1,((2,(14,-9)),(4,(24,13))))
        rubble(c)
    if state=='repaired':
        box(c,x-200,1064,400,34,'aaa1a0')
    if state=='cranes':
        for j,(a,b) in enumerate(((315,1130),(770,1151),(1930,1125))):
            dy=-670+j*155
            hx=x+(-110 if j<2 else 110)*cos(.19*k)-dy*sin(.19*k)
            hy=y+dy*cos(.19*k)+(-110 if j<2 else 110)*sin(.19*k)
            crane(c,a,b,(hx+(-155,-49,274)[j],100+j*80),(hx,hy))
    c.save()
    c.translate(x,y)
    c.rotate(.19*k)
    masonry(c,-120,-864,240,864,32)
    # The shaded return meets Mom's cheek in the moving shot.
    rect(c,71,-864,49,864,'774454',.34)
    rect(c,69,-864,2,864,cream,.84)
    for b in (-835,-569,-308,-64,-28):
        box(c,-139,b,278,27,'ca8862',4)
        rect(c,-136,b,272,7,cream)
        rect(c,71,b,67,27,'774454',.34)
        rect(c,69,b,2,27,cream,.84)
    for b in (-519,-266):
        for a in (-52,52):
            oval(c,a,b+35,25,29,ink)
            rect(c,a-25,b+35,50,95,ink)
            line(c,[(a,b+12),(a,b+127)],gold,4)
            box(c,a-34,b+129,68,11,wood)
    poly(c,[(-147,-848),(0,-1000),(147,-848)],'247875')
    poly(c,[(-147,-848),(0,-1000),(-56,-848)],'22515f')
    oval(c,0,-1000,12,12,gold)
    for r,col in [(106,ink),(97,gold),(89,cream)]: oval(c,0,-702,r,r,col)
    for i in range(12):
        t=i*pi/6
        line(c,[(r*sin(t),-702-r*cos(t)) for r in (69,82)],ink,6)
    for t,r in [((time[0]+time[1]/60)*pi/6,48),(time[1]*pi/30,70)]:
        line(c,[(0,-702),(r*sin(t),-702-r*cos(t))],ink,9)
    oval(c,0,-702,8,8,red)
    c.restore()

wide=dict(mom=(1180,1093),ben=(1280,1093),front=(990,1190))
for key in ('square','square+wide'):
    layout(key,wide,1085,lens=R.Cam(1008,1.8),zones=[(0,1160,2400,1350),(1110,1086,1390,1160)])
for v,g,h in [('under',1230,865),('face',2000,1890)]:
    layout('square+'+v,dict(mom=(1100,g),ben=(1100+h*.49,g)),g-45,lens=R.Cam(610,(g-610)*K.height('MOM')/K.PPM/h),zones=[(200,g-45,2390,g+55)])
layout('square+back',dict(exit=(1200,955),ben=(1770,1110)),945)

@stage('square')
def square(L,o):
    """Market, leaning tower and rescue."""
    c=L.ctx['mid']
    v=o['variant']
    if v=='back':
        town(c,o['tod'],910)
        masonry(c,230,-50,1910,960,80)
        for x in (390,1670): pane(c,x,140,300,380)
        for x in (288,2070): line(c,[(x,0),(x,815),(x+34,893)],teal,26)
        return
    if v in ('under','face'):
        town(c,o['tod'],810)
        for x in (-200,1740):
            rect(c,x,410,855,425,'efaf7b')
            pane(c,x+256,520,240,258)
            canopy(c,x,465,840,red)
        # spectators drawn live
        for x in (0,1970):
            masonry(c,x,970,430,390,130)
        return
    town(c,o['tod'],994)
    string_lights(c,-20,317,880,472)
    string_lights(c,1530,470,2460,270)
    for x in (25,388,1910,2250):
        for a in (x+20,x+295): rect(c,a,871,11,172,wood)
        box(c,x,979,320,66,wood)
        for i in range(14): oval(c,x+14+i*22,975,12,13,(red,gold,teal)[i%3])
        canopy(c,x,866,321,teal if x<100 else red)
    masonry(c,1420,710,460,360,45)
    box(c,1402,690,493,34,wood)
    for x in (1486,1660): pane(c,x,752,121,94)
    box(c,1482,932,107,141,cream,4)
    box(c,1490,940,91,133,teal,3)
    pane(c,1507,953,57,30)
    box(c,1504,1010,63,52,'1b6f6b',4)
    box(c,1564,985,11,24,gold,3)
    pane(c,1620,967,177,76)
    canopy(c,1408,907,483,red)
    box(c,1550,853,202,56,teal)
    label(c,'CAFÉ',1651,881,44,cream)

def palms(lean=1,view='under',who='MOM'):
    """Return M.draw over= dict, local normalized hand centres on soffit."""
    key='sm_square+'+view
    x,g=marks(key)['stand']['mom']
    h=SL.ppm(key,g)*K.height(who)/K.PPM
    return dict(arms_front=True,reach={side:(dx,(edge(lean,view,x+dx*h)-g)/h)
                                     for side,dx in [('l',-.207),('r',.207)]})

def edge(lean,view,x):
    if view=='wide':
        return 1080-86*lean+(x-1085)*sin(.19*lean)/cos(.19*lean)
    return (288 if view=='under' else 45)+lean*(61+.09*(x-1100))

@lru_cache(maxsize=6)
def onlookers(close,down):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,300)
    c=cairo.Context(sf)
    c.translate(0,-620 if close else -895)
    # Stable IDs keep the existing phone timing even where depth changes draw order.
    if close:
        banks=((818,161,[(0,61),(2,254),(5,725),(7,1010),(10,1423),(13,1887),(15,2194)]),
               (856,190,[(1,153),(4,628),(8,1105),(11,1535),(14,1980)]),
               (900,228,[(3,373),(6,832),(9,1315),(12,1751),(16,2301)]))
    else:
        banks=((1067,102,[(0,37),(2,158),(5,388),(8,545),(10,700)]),
               (1110,122,[(1,96),(4,323),(7,481),(11,757)]),
               (1163,146,[(3,226),(6,419),(9,635)]))
    for floor,height,group in banks:
        for bank in range(1 if close else 2):
            for index,x in group:
                i=index+12*bank
                a=2397-x if bank else x
                d=max(0,min(1,down*20-(i*7%17)))
                direction=1 if a<1200 else -1
                yaw=direction*(.27,.59,.16,-.31,.36,.21,.51)[i%7]
                citizen(c,i,a,floor+(i*13%11)-5,height+(i*17%15)-7,d,face_yaw=yaw)
    return sf

WALL_HOLE=[(-256,0),(-278,-121),(-225,-166),(-241,-347),(-127,-388),(-52,-448),(82,-423),(200,-450),(245,-253),(212,-199),(280,0)]

def market(put,t,tod,v,empty,state='before',lean=1,time=(10,8),phones_down=0,shift=None,hole=1):
    def draw(c):
        if v=='back':
            c.save()
            c.translate(1190,900)
            c.scale(max(.001,hole),max(.001,hole))
            poly(c,WALL_HOLE,'5b3a35',16)
            poly(c,[(a*.93+5,b*.95) for a,b in WALL_HOLE],'3a2a3a',0)
            c.save()
            c.new_path()
            for q in WALL_HOLE:c.line_to(*q)
            c.clip()
            halo(c,0,-330,330,300,'ffbe6b',.55)
            c.restore()
            for i in range(11): box(c,-324+59*i,-16+i%3*8,61,39,'e1ae7b')
            c.restore()
            if not empty:
                for i,x in enumerate((743,1610)): citizen(c,i,x,975,438,fire=True)
        elif v in ('under','face'):
            y=edge(lean,v,0)
            for i in range(4):
                a=1560+i*155
                poly(c,[(a,0),(a+78,0),(a-483,1350),(a-802,1350)],'fff5bf',0,.21)
            c.save()
            c.translate(0,y)
            c.transform(cairo.Matrix(1,.09*lean,0,1,0,0))
            c.save()
            c.rectangle(-250,-800,1710,801);c.clip()
            masonry(c,-195,-750,2870,600,150)
            box(c,-100,-161,2700,164,'925a46',8)
            for i in range(7): box(c,i*407-72,-149,407,108,'ce9566')
            c.restore()
            corner(c,1100,0)
            c.restore()
            for i in range(82):
                x=(i*397+13*t)%2400
                oval(c,x,edge(lean,v,x)+(i*73+t*58)%960,4+i%4,6,'fff6cb',0,.73)
        else:
            clocktower(c,state,lean,time,shift)
        if not empty and v!='back':
            close=v in ('under','face')
            c.save()
            c.set_source_surface(onlookers(close,round(phones_down,3)),0,620 if close else 895)
            c.paint()
            c.restore()
        if tod=='night':
            rect(c,0,0,2400,1350,'121d47',.33)
            halo(c,1140,376,211,211,'ffd479',.32)
            halo(c,1640,925,400,380,'ffbc68',.38)
    put(975 if v=='back' else 800,draw)
moves['sm_square']=market

def car(c,x,y,m=250,colour='red',**kw):
    colour='red'
    return OB.car(c,x,y,m,colour=colour,**kw)

POT_COLORS=('a5b5c2','d9583d','5bac87','f6b637','ae749b')

def _pot_size(i):
    return (1,.81,1.15)[(i-32)%3]

def pot(c,x,y,p=1,t=0,*,variant=None):
    if variant is None:return OB.soup_pot(c,x,y,250*p,t=t)
    k=250*p*_pot_size(variant)
    anchors=OB.soup_pot(c,x,y,k,t=t,col=POT_COLORS[(variant-32)%5])
    if variant==32:
        line(c,[(x+.06*k,y-.41*k),(x+.19*k,y-.71*k)],ink,.044*k)
        line(c,[(x+.06*k,y-.41*k),(x+.19*k,y-.71*k)],'d5904b',.027*k)
        oval(c,x+.19*k,y-.71*k,.038*k,.055*k,'d5904b',2)
    return anchors

def desk(c,x,y,w,h):
    """Front edge at y-h-13. The top is seen from above: 40 px deep, so flat things lie ON it."""
    for a in (x-w/2+44,x+w/2-76):box(c,a,y-h,24,h-26,'5f3427',2)      # far legs
    for a in (x-w/2+23,x+w/2-55):
        box(c,a,y-h,32,h,wood)
    box(c,x-w/2,y-h,w,47,wood)
    e=y-h-13
    poly(c,[(x-w/2+24,e-38),(x+w/2-24,e-38),(x+w/2+5,e+9),(x-w/2-5,e+9)],'f4c283',5)
    line(c,[(x-w/2+34,e-24),(x+w/2-34,e-24)],'dfa765',2.5)
    line(c,[(x-w/2+20,e-8),(x+w/2-20,e-8)],'dfa765',2.5)
    box(c,x-w/2-6,e+4,w+12,23,'d99a58',5)

def chair(c,x,g,h):
    for a in (x-66,x+46): box(c,a,g-h-191,20,h+191,wood)
    box(c,x-92,g-h-202,184,119,teal,21)
    box(c,x-97,g-h,194,21,wood)

def machine(c,x,y,p=1):
    c.save()
    c.translate(x,y)
    c.scale(p,p)
    box(c,-74,-17,148,17,ink)
    box(c,-15,-68,30,60,wood)
    box(c,-76,-151,152,114,red,43)
    box(c,-61,-91,122,26,ink)
    label(c,'TAKE ONE',0,-118,19,cream)
    poly(c,[(-37,-79),(36,-79),(46,-27),(-30,-27)],cream,2)
    line(c,[(-30,-57),(38,-57)],red,3)
    c.restore()

def stamp(c,x,y,p=1):
    box(c,x-44*p,y-25*p,88*p,25*p,red)
    box(c,x-14*p,y-66*p,28*p,46*p,red)
    oval(c,x,y-71*p,28*p,19*p,red)
    rect(c,x-41*p,y-6*p,82*p,6*p,ink)

def shed(c,x,g,lift=0):
    y=g-lift
    halo(c,x,g,399,38,ink,.39)
    box(c,x-242,y-381,484,381,'b56b44')
    for a in range(-235,235,39): rect(c,x+a,y-378,6,376,wood)
    box(c,x-129,y-325,258,319,'513949')
    poly(c,[(x-293,y-370),(x,y-509),(x+293,y-370)],teal)
    line(c,[(x-290,y-368),(x,y-503),(x+290,y-368)],cream,18)
    box(c,x-246,y-22,492,22,wood)

@lru_cache(maxsize=6)
def queue(length,soup=False):
    """Feet at local y 732-14i; paint at y 362. Everyone has the size the street lens gives that floor line."""
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2000,780)
    c=cairo.Context(sf)
    for i in reversed(range((0,3,7,13)[length])):
        who=__import__('cast').QUEUE[i] if i<6 else K.extra(353+i,'adult')
        h=K.height(who)*(1094-i*14-515)/1.85/K.PPM
        citizen(c,32+i,171+i*128,732-i*14,h,soup=soup)
    return sf

street_points=dict(door=(523,897),drive=(1340,1150),shed=(1980,954),front=(880,1260))
for v in ('','+turned','+window','+old'):
    layout('street'+v,street_points,seats=dict(boss=(462,1090,.30),lunch=(135,1090,.30)),
           zones=[(0,886,810,1090),(0,1100,2400,1350),(1590,935,2399,1100)])

@stage('street')
def street(L,o):
    """Apricot house, sea green shutters and garden."""
    c=L.ctx['mid']
    town(c,o['tod'],812)
    hedge(c,850,2400,846,127)
    poly(c,[(757,856),(1510,856),(2080,1350),(262,1350)],'f5dcb0')
    for y in (948,1090,1280): line(c,[(745-(y-856),y),(1500+1.14*(y-856),y)],'cd9a70',4)
    c.save()
    if o['variant']=='window':
        hedge(c,0,860,847,123)
        tree_round(c,262,853,1.63,4)
        c.rectangle(0,0,0,0)
        c.clip()
    if o['variant']=='turned':
        c.translate(135,-17)
        c.transform(cairo.Matrix(.87,.044,0,1,0,0))
    # Mom's childhood home is another house: pale blue walls, brown roof and door
    wall,side,roof,shut=('cfe0e6','93aebc','7a5644','a0603a') if o['variant']=='old' else ('ffd392','cd895e',red,teal)
    rect(c,-140,151,1070,731,wall)
    poly(c,[(930,151),(1095,238),(1095,822),(930,882)],side)
    poly(c,[(-180,183),(335,12),(943,137),(1130,261),(930,187)],roof)
    rect(c,-110,165,1056,31,wood)
    rect(c,-60,469,990,28,cream)
    for x,y in [(20,259),(361,259),(678,259),(38,569),(679,565)]:
        for a in (x-56,x+201):
            box(c,a,y,43,159,shut,4)
            for b in range(10,150,18): line(c,[(a,b+y),(a+42,b+y)],dk(shut),3)
        pane(c,x,y,184,158)
    box(c,364,529,245,352,cream)
    box(c,377,544,219,339,shut)
    pane(c,417,573,138,117)
    box(c,417,738,132,111,dk(shut))
    oval(c,564,739,13,13,gold)
    canopy(c,313,504,327,red if o['variant']!='old' else '4f7d9c')
    box(c,329,865,314,24,'deb48b')
    for a in (258,775): plant(c,a,886,.95)
    c.restore()
    if o['variant']=='window':
        f=L.front(1500)
        for x in (-14,2260):
            rect(f,x,0,158,1350,wood)
            rect(f,x+21,0,105,1350,'f3be84')
        box(f,-40,1221,2500,177,'e3a76b')
        box(f,-40,1216,2500,38,cream)
        plant(f,2060,1220,1.35)

def street_live(put,t,tod,v,empty,length=0,number=None,soup=False,desk_on=False,
                shed_lift=0,neighbor=True,neighbor_lift=0,stamped=True):
    put(861,lambda c:shed(c,1990,861,shed_lift))
    if neighbor:
        put(919,lambda c:car(c,1270,919-neighbor_lift,183,'silver'))
    if length and not empty:
        def people(c):
            c.set_source_surface(queue(length,soup),660,362)
            c.paint()
        put(1040,people)
    if number is not None or desk_on:
        def seats(c):
            for a in (135,462): chair(c,a,1090,93)
            if number is not None:
                box(c,267,490,20,587,wood)
                box(c,114,333,331,215,red,23)
                label(c,'NOW SERVING',279,380,36,cream)
                box(c,144,417,271,109,ink)
                label(c,str(number),279,503,86,'ff7650')
        put(972,seats)
        def station(c):
            desk(c,470,1160,561,213)
            machine(c,684,934)
            if stamped: stamp(c,351,934)
        put(1160,station)
moves['sm_street']=street_live

def room(c,tod):
    grad(c,0,0,2400,901,'ffebbd','f7c995')
    rect(c,0,865,2400,35,wood)
    grad(c,0,900,2400,450,'bf7750','ffcf87')
    floor_lines(c,900,1350,wood,step=105,a=.6)
    rect(c,0,0,2400,48,'cc8050')
    for x in range(0,2400,189):
        rect(c,x,48,11,817,'fffcef',.17)

def picture_window(c,tod,x,y,w,h,coast=False):
    box(c,x-34,y-34,w+68,h+70,wood)
    box(c,x-22,y-22,w+44,h+44,cream)
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()
    c.translate(x,y)
    c.scale(w/2400,h/1350)
    town(c,tod,812)
    hedge(c,0,2400,846,123)
    shed(c,1990,861)
    car(c,1160,1004,205,'silver')
    if coast:
        R.hsky(c,tod,543)
        sea(c,543,1360,tod)
        boat(c,1400,1018,181)
    if tod=='night': rect(c,0,0,2400,1350,'172553',.49)
    c.restore()
    rect(c,x+w*.48,y,21,h,cream)
    box(c,x-54,y+h,w+108,37,'fff0c3')
    for a in (x-53,x+w-72):
        poly(c,[(a,y-34),(a+125,y-34),(a+104,y+h*.74),(a+121,y+h),(a,y+h)],teal)
        for b in (25,49,73): line(c,[(a+b,y-27),(a+b-7,y+h)],'60bcb0',7)
        box(c,a-6,y+h*.67,119,31,gold)

def fridge(c,x,y,tickets=False):
    box(c,x-197,y-641,394,641,'83cec1',38,6)
    for a,b in ((-636,211),(-412,403)):
        box(c,x-194,y+a,354,b,'c1e7d6',27)
        box(c,x-163,y+a+48,24,115,cream)
    for a,b,col in [(14,-352,cream),(-25,-530,'ffce66')]:
        box(c,x+a-63,y+b,124,112,col,3)
        for i in range(3): rect(c,x+a-45,y+b+31+i*21,76-i*8,6,wood)
        oval(c,x+a,y+b,15,15,red)
    if tickets: machine(c,x,y-641)

layout('kitchen',dict(window=(1200,960),fridge=(620,978),stairs=(2150,995),front=(1980,1210)),
       seats={k:(x,1090,.30) for k,x in zip(('left','middle','right'),(805,1195,1585))},
       zones=[(0,951,2400,1040),(0,1040,526,1350),(1820,1040,2400,1350),(0,1240,2400,1350)])
@stage('kitchen')
def kitchen(L,o):
    """House interior with sunrise over the drive."""
    c=L.ctx['mid']
    tod=o['tod']
    room(c,tod)
    picture_window(c,tod,809,179,799,391)
    for i in range(3):
        x=522+401*i
        box(c,x,619,396,284,teal)
        for j in (0,1):
            box(c,x+11+193*j,643,180,244,'50a598')
            oval(c,x+174+50*j,711,11,11,gold)
    box(c,494,599,1260,36,'fff1d5')
    plant(c,654,599,.79)
    oval(c,1474,590,99,21,wood)
    for i in range(5): oval(c,1400+i*35,572-i%2*23,26,24,(red,gold)[i%2])
    wall_clock(c,1847,247,96,red)
    if tod!='day':                                           # the hands follow the light: 8 in the evening, 7 at sunrise
        a=2*pi*(8 if tod in ('dusk','night') else 7)/12
        oval(c,1847,247,62,62,'fffdf6',0)
        line(c,[(1847,247),(1847+34*sin(a),247-34*cos(a))],ink,5)
        line(c,[(1847,247),(1847,247-55)],ink,3.5)
        oval(c,1847,247,5,5,ink,0)
    for i in range(8):
        a=1890+i*72
        b=848-i*84
        box(c,a,b,74,902-b,wood,1)
        rect(c,a,b,75,15,'e5ac6d')
        rect(c,a+26,b-278,14,278,wood)
    line(c,[(1892,607),(2432,-23)],wood,25)
    for x in (805,1195,1585):
        chair(L.front(1020),x,1090,93)
    f=L.front(1220)
    desk(f,1195,1220,1260,259)
    line(c,[(1195,0),(1195,125)],ink,8)
    oval(c,1195,136,55,53,'fffadf')
    poly(c,[(1030,139),(1141,51),(1249,51),(1360,139)],red)
    R.home_grade(L,tod)
    L.lights.append(('mid',1195,154,740,'ffbc66',.38))

S.NATIVE.add('sm_kitchen')
def kitchen_live(put,t,tod,v,empty,tickets=False,lift=0):
    def appliance(c):
        fridge(c,273,926-lift,tickets)
        if tod!='day': box(c,76,285-lift,394,641,'28213b' if tod=='night' else 'd37d4a',38,0,.34 if tod=='night' else .12)
    put(931,appliance)
moves['sm_kitchen']=kitchen_live

from la_nature import sea,sand,rock
from la_core import fin

def whale(c,x,y,p=1,t=0):
    """Belly contact at x,y. Nose to the right. Animate breath about the belly."""
    c.save()
    c.translate(x,y)
    c.scale(p,p*(1+.024*sin(t*1.23)))
    c.move_to(-941,-302)
    c.curve_to(-776,-158,-535,-490,-332,-468)
    c.curve_to(-156,-532,662,-632,854,-456)
    c.curve_to(1081,-263,937,-74,592,-18)
    c.curve_to(412,8,105,-1,-92,0)
    c.curve_to(-551,-3,-705,-197,-953,-213)
    c.close_path()
    fin(c,'476687',9)
    c.move_to(-739,-246)
    c.curve_to(-160,-112,402,-258,945,-271)
    c.curve_to(931,-126,744,-33,580,-19)
    c.curve_to(302,7,30,-4,-92,-4)
    c.curve_to(-385,-4,-600,-149,-739,-246)
    fin(c,'c6e4df',4)
    for i in range(12):
        a=270+i*50
        line(c,[(a,-206-i*3),(a+56,-113-i*4),(a+105,-38-i*i*.6)],'76a5b2',6)
    c.move_to(-928,-214)
    c.curve_to(-1066,-306,-1126,-471,-1106,-596)
    c.curve_to(-1063,-545,-972,-526,-929,-412)
    c.curve_to(-874,-557,-763,-569,-674,-568)
    c.curve_to(-828,-487,-773,-352,-928,-214)
    fin(c,'425d80',8)
    c.move_to(194,-175)
    c.curve_to(130,-146,-61,-61,-358,-97)
    c.curve_to(-200,-211,45,-376,164,-264)
    fin(c,'354f72',7)
    c.move_to(389,-224)
    c.curve_to(491,-159,797,-186,950,-302)
    c.set_source_rgb(.12,.23,.33)
    c.set_line_width(11)
    c.stroke()
    for r,col in [(55,ink),(47,cream),(38,'684239'),(29,ink)]:
        oval(c,407,-294,r,r,col,2)
    oval(c,421,-309,14,14,'ffffff',0)
    oval(c,392,-283,7,7,'ffffff',0)
    line(c,[(350,-366),(385,-383),(430,-387),(453,-380)],ink,10)
    for i in range(28):
        oval(c,-605+i*52,-322-126*sin(i*.11)+22*sin(i*5),8+i%5*3,7+i%4,'a6d4e1',0,.48)
    oval(c,585,-522,77,11,'bdd9ed',0,.7)
    c.restore()

@lru_cache(maxsize=2,typed=True)
def beach_crowd(phones):
    sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,2400,430)
    c=cairo.Context(sf)
    for row in range(4):
        for j in range(50):
            if isinstance(phones,float):
                n=row*50+j
                phase=max(0,min(1,(phones*210-(n*73%200))/11))
                if 0<phase<1:
                    citizen(c,80+n,0,0,0,down=1-phones)
                else:
                    tile,x,y=beach_tile(n,phase)
                    c.set_source_surface(tile,x,y)
                    c.rectangle(x,y,tile.get_width(),tile.get_height())
                    c.fill()
                continue
            citizen(c,80+row*50+j,j*48+16+row%2*19,165+row*83,141+row*8,
                    down=0 if phones else 1,bucket=not phones)
    return sf

for v in ('','+side','+behind'):
    layout('beach'+v,dict(mom=(1240,1150),ben=(1710,1170),shore=(994,815)),801,lens=R.Cam(680,2.92))
@stage('beach')
def beach(L,o):
    """Low tide and two hundred bucket carriers."""
    c=L.ctx['mid']
    R.hsky(c,o['tod'],492,sun=(1885,151,80))
    sea(c,492,815,o['tod'])
    sand(c,727)
    for i in range(39):
        oval(c,i*65,723+8*sin(i),66,10,'faffff',0,.84)
    for i in range(6):
        rock(c,78+i*81,610,170,40+i%3*22,seed=i)
    for i in range(7):
        rock(c,2347-i*49,1300+i*11,114,46+i%4*15,seed=i)

def beach_live(put,t,tod,v,empty,mode=None,phones=False,x=1240,y=1150,who='MOM',progress=0):
    mode=mode or ('carry' if v else 'sand')
    if not empty:
        def crowd(c):
            c.set_source_surface(beach_crowd(phones),0,603)
            c.paint()
        put(988,crowd)
    def animal(c):
        if mode=='swim':
            c.save()
            c.rectangle(0,0,2400,599)
            c.clip()
            whale(c,x,701,.49,t)
            c.restore()
            for i in range(15): oval(c,x-547+i*74,600+6*sin(i+t*4),58,6,cream,0,.84)
            return
        p=(y-680)/470
        h=K.height(who)*p*470/2.92/K.PPM
        halo(c,x,y,p*1160,74*p,ink,.47)
        if mode=='carry' and who in ('MOM','MOMSEA'):
            from sm_kit import hold
            hold(c,'whale',x=x,g=y,h=h,back=v=='behind',walk=True,t=progress)
            return
        if mode=='carry':
            pose=M.walk(progress,1,who)
            pose.update(face_yaw=0 if v=='behind' else 1.22,motion_yaw=0 if v=='behind' else 1.22,arms_front=True,
                        reach={'l':(-.18,-1.012),'r':(.18,-1.012)},emo='sad')
            whale(c,x,y-h*1.012,p,t)
            K.draw(c,who,x,y,pose,scale=h/K.height(who),view='back' if v=='behind' else 'front')
        elif mode=='sand': whale(c,x,y,p,t)
    if mode!='gone': put(575 if mode=='swim' else y,animal)
moves['sm_beach']=beach_live

layout('road',dict(rail=(1200,1140),blind=(722,1130),path=(1803,1170)),1114)
@stage('road')
def road(L,o):
    """Road home along the estuary."""
    c=L.ctx['mid']
    R.hsky(c,o['tod'],540)
    sea(c,540,854,o['tod'])
    grad(c,0,779,2400,580,'bbcb68','7a9c4f')
    poly(c,[(0,539),(1290,539),(1770,779),(0,779)],'a6bd62')
    poly(c,[(971,539),(1041,539),(1480,609),(1020,610)],'ae7151')
    house_row(c,660,Random(4),x1=997)
    for i in range(5): tree_round(c,i*197,807,.88+i*.16,i)
    for j in (0,1):
        pts=[]
        for i in range(8):
            x=1640+i*121
            y=779+i*64
            rect(c,x,y-114-51*j,21,123+j*51,wood)
            pts.append((x,y-97-j*52))
        line(c,pts,'e59957',21)
    poly(c,[(1020,609),(1480,609),(2460,1360),(0,1360)],'ae7151')
    for a in (915,1456):
        for i in range(14):
            x=a+(a-1200)*i*.055
            y=909+i*35
            oval(c,x,y,83+i*7,23,'86523d',0)
            line(c,[(x-44,y),(x+46,y+4)],'673f33',7)
    for x,y in ((863,1072),(1491,1054),(419,1271)):
        oval(c,x,y,225,51,'78483a')
        oval(c,x,y,194,32,'b38c6c')
        line(c,[(x-141,y-8),(x-52,y-8)],cream,6,.59)

def bus(c,x,g,p=1):
    c.save()
    c.translate(x,g)
    c.scale(p,p)
    for a in (-302,198):
        box(c,a,-251,104,251,ink,18)
        for j in range(4): rect(c,a+14+21*j,-116,6,109,'535465')
    box(c,-361,-895,722,773,'ffb122',98,9)
    box(c,-361,-667,722,517,'ffbf32',12,6)
    for b in (-462,-297,-241): rect(c,-360,b,720,21,ink)
    box(c,-137,-731,274,583,'f9a225',7,6)
    for a,w in ((-322,163),(-114,228),(159,163)):
        box(c,a,-701,w,221,ink)
        grad(c,a+10,-691,w-20,201,'2d3c57','7391a1')
        poly(c,[(a+10,-546),(a+w-72,-691),(a+w-18,-691),(a+10,-493)],cream,0,.23)
    label(c,'SCHOOL BUS',0,-797,57,ink)
    label(c,'EMERGENCY EXIT',0,-430,21,ink)
    box(c,58,-386,60,23,ink)
    for d in (-1,1):
        for a,b,col in ((228,-789,gold),(299,-789,red),(264,-382,red),(264,-202,red)):
            oval(c,a*d,b,36,36,ink)
            oval(c,a*d,b,27,27,col)
            oval(c,a*d-6,b-8,10,8,cream,0,.72)
    box(c,-375,-171,750,75,ink,16)
    box(c,-91,-149,182,50,cream)
    label(c,'QV  27',0,-124,36,ink)
    for i in range(43):
        a=sin(i*7)*330
        oval(c,a,-165-(i*37)%139,6+i%9,8+i%12,'874b33',0,.76)
    c.restore()

def road_live(put,t,tod,v,empty,lift=0,away=0,splash=0):
    g=1082-360*away
    p=(g-515)/567
    def rear(c):
        halo(c,1200,g,530*p,78*p,ink,.5)
        bus(c,1200,g-lift,p)
        if away==0:
            for d in (-1,1):
                for i in range(18):
                    x=1200+d*(160+i*11)
                    oval(c,x,1062+i%3*7,31,19,'744332',1)
                    if splash:
                        u=(t*1.9+i*.37)%1
                        oval(c,x+d*302*u,1065-819*splash*u*(1-u),6+i%8,10,'83442b',1)
    put(g,rear)
moves['sm_road']=road_live

def crate(c,x,g,w,h,open_top=True):
    if open_top:
        box(c,x-w/2,g-h-33,w,51,wood,5)
        box(c,x-w/2+12,g-h-23,w-24,35,'523843')
    box(c,x-w/2,g-h,w,h,'a95c36',4)
    for i in range(3):
        box(c,x-w/2,g-h+i*h/3,w,h/3-3,'e7a260',3,2)
    for d in (-1,1):
        box(c,x+w*.39*d-13,g-h,26,h,wood,2)
        for a in (.2,.8): oval(c,x+w*.39*d,g-a*h,4,4,cream,1)
    box(c,x-w*.13,g-h*.9,w*.26,h*.18,'654134',8)

layout('yard',dict(gate=(1830,946),ben=(1630,1140),rosie=(705,1140),front=(1220,1265)),
       seats=dict(crate=(1060,1100,.3)),zones=[(1510,930,2030,1200),(568,1020,876,1200),(420,1180,2030,1350)])
@stage('yard')
def yard(L,o):
    """Back of the fishmonger."""
    c=L.ctx['mid']
    town(c,o['tod'],821)
    masonry(c,-50,-38,1550,960,80)
    box(c,-23,64,1554,57,wood)
    for a in (112,982): pane(c,a,245,331,309)
    box(c,537,274,349,639,cream)
    box(c,557,292,309,621,teal)
    for i in range(13): rect(c,573+i*22,302,6,590,'1c625e')
    oval(c,811,648,18,18,gold)
    canopy(c,437,219,521,red)
    for x in (1452,2106): box(c,x,359,70,560,teal)
    for i in range(5): box(c,2172+i*63,396,63,531,'55aa9b')
    line(c,[(1426,163),(1890,163)],wood,24)
    for x in (1612,1813): line(c,[(x,163),(x,251)],ink,8)
    box(c,1531,225,361,189,teal,29)
    oval(c,1688,284,78,34,cream)
    poly(c,[(1751,281),(1818,241),(1818,323)],cream)
    oval(c,1647,278,8,8,ink)
    label(c,'FRESH FISH',1711,364,45,cream)
    for x,y in ((213,935),(213,769),(400,1000),(2223,992)):
        crate(c,x,y,303,152)
    halo(c,1060,1100,314,37,ink,.34)
    crate(c,1060,1100,298,95,False)
    plant(c,1360,929,1.13)
    f=L.front(1410)
    for x in (32,2288): crate(f,x,1425,524,225)
    L.lights.append(('mid',740,309,688,'ffbe70',.49))

def sofa(c,x,y,m=300,layer='both'):
    for part in ('back','front'):
        if layer in ('both',part):
            M.sofa_prop(c,x,y,m*1.71,part,w=1.55,seat=.30/1.71-.03)

def piano(c,x,y,m=315):
    return OB.piano(c,x,y,m)

def boat(c,x,y,m=206,rock=0):
    return OB.fishing_boat(c,x,y,m,rock=rock)

def quay(c,a,b):
    masonry(c,a,953,b-a,400,80)
    box(c,a-4,926,b-a+8,55,'fbe2ad')
    for x in (a+117,b-110):
        box(c,x-28,815,56,115,ink)
        box(c,x-49,803,98,35,ink)
        for j in range(4): box(c,x-35,848+j*14,70,13,'df9f5d')

def bridge(c,lift=0):
    c.save()
    c.translate(632,940)
    c.rotate(-lift*.31)
    c.translate(0,-17)
    for i in range(9):
        a=153*i
        box(c,a-12,-288,24,289,teal)
        if i<8: line(c,[(a,-23),(a+153,-260)],'46696b',13)
    line(c,[(0,-274),(1224,-274)],wood,30)
    box(c,-32,-25,1298,76,teal)
    for i in range(16): box(c,i*80-28,-35,80,27,'e59859')
    for a in (0,1218):
        for r,col in [(55,ink),(41,gold),(21,wood),(11,cream)]: oval(c,a,17,r,r,col)
    c.restore()

layout('harbour',dict(mom=(1210,1120),omar=(1730,1130),edge=(530,1040)),995)
layout('harbour+bridge',dict(mom=(1960,991),omar=(501,992)),zones=[(0,966,639,1350),(1837,960,2400,1350)])
layout('harbour+room',dict(mom=(1115,1070),guest=(2030,1100),piano=(395,1140)),1000,
       seats=dict(guest_l=(1405,1090,.30),guest_r=(1735,1090,.30)))
@stage('harbour')
def harbour(L,o):
    """Fishing quay, hinged walkway and waterfront apartment."""
    c=L.ctx['mid']
    v=o['variant']
    tod=o['tod']
    if v=='room':
        room(c,tod)
        picture_window(c,tod,1100,127,990,538,True)
        wall_frame(c,275,171,534,293)
        plant(c,2270,948,1.6)
        oval(c,1370,1112,799,138,'ae4943')
        oval(c,1370,1112,733,114,'f5bf73')
        return
    R.hsky(c,tod,514,sun=(1920,202,88))
    sea(c,514,1350,tod)
    house_row(c,551,Random(4),x1=768)
    for i in range(6):
        rock(c,i*159,587,230,65,seed=i)
    for x,y in ((1910,570),(2150,632),(990,592)):
        poly(c,[(x,y-198),(x-101,y-38),(x,y-38)],cream)
        line(c,[(x,y),(x,y-206)],wood,5)
        poly(c,[(x-133,y-26),(x+91,y-26),(x+62,y),(x-99,y)],red)
    if v=='bridge':
        quay(c,-10,650)
        quay(c,1840,2410)
    else:
        quay(L.front(925),-10,2410)
        grad(L.front(925),0,976,2400,384,'f6d2a2','c89168')
        floor_lines(L.front(925),976,1350,wood,a=.34)
        c=L.front(1080)
        crate(c,2160,1080,339,155)
        crate(c,182,1078,298,149)

def harbour_live(put,t,tod,v,empty,lift=0,slide=0,piano_lift=0):
    if v=='bridge': put(937,lambda c:bridge(c,lift))
    elif v=='room':
        put(976,lambda c:piano(c,422,975-piano_lift,284))
        for z,part in ((1041,'back'),(1147,'front')):
            put(z,lambda c,part=part:sofa(c,1570+slide,1090-lift,311,part))
    else:
        def vessel(c):
            c.save()
            if not lift:
                c.rectangle(0,0,2400,910)
                c.clip()
            boat(c,1180,909-lift,186,.12*sin(2*t))
            c.restore()
            if lift:
                for i in range(17):
                    a=648+i*69
                    b=900-lift+((i*.37+t*1.27)%1)*lift
                    oval(c,a,b,4,10,'b4faf3',0)
            else:
                for i in range(27):
                    oval(c,543+i*48,910+7*sin(i+t*2),61,11,'7ddde0',0)
        put(900,vessel)
moves['sm_harbour']=harbour_live

def jar(c,x,y,p=1,lid=0):
    """Base centre, 90 x 130 px. Lid twists then lifts right, 0..1."""
    c.save()
    c.translate(x,y)
    c.scale(p,p)
    box(c,-36,-115,72,29,'cee7da',4,2)
    oval(c,0,-113,36,7,'88b8b8',2)
    oval(c,0,-113,31,5,'801339',1)
    box(c,-45,-101,90,101,'dbefdc',16,2)
    box(c,-41,-95,82,89,'ac1739',14,1)
    oval(c,0,-89,38,7,'e73c4b',1)
    for i in range(19):
        oval(c,32*sin(i*4),-86+4*i,2,1,'ed6664',0)
    box(c,-41,-77,82,56,cream,6,1)
    label(c,'JAM',0,-60,17,'a22c35',True,'Fredoka')
    c.move_to(0,-52)
    c.curve_to(-28,-64,-13,-32,0,-26)
    c.curve_to(13,-32,28,-64,0,-52)
    fin(c,red,1)
    for d in (-1,1):
        poly(c,[(0,-55),(13*d,-57),(7*d,-50),(0,-48)],'509047',.6)
        for b in (-45,-39): oval(c,d*6,b,.9,1.5,gold,0)
    box(c,-37,-89,5,68,'ffffff',2,0,.6)
    a=max(0,(lid-.38)/.62)
    c.translate(112*a,-119-62*a)
    c.rotate(.48*a)
    box(c,-42,-8,84,18,'d88a21',3,1.6)
    for i in range(14): rect(c,-41+i*5.9+lid*5,-5,2,12,'ffdc77')
    oval(c,0,-8,41,6,'ffcf4f',1)
    oval(c,0,-8,31,4,'e9a12e',.7)
    rect(c,-32+53*lid,-5,7,11,cream,.9)
    c.restore()

TICKETS={1:('A piano.','piano'),9:('A fishing boat.','boat'),
         30:('A bridge.','bridge'),106:('A sofa.','sofa'),
         200:('A man.','man'),412:('The clock tower.','tower')}

def ticket_picture(c,kind):
    if kind=='piano':piano(c,0,65,112)
    if kind=='boat':boat(c,0,48,65)
    if kind=='sofa':sofa(c,0,52,114)
    if kind=='man':M.draw(c,'idle','LATE',0,86,.3,1,scale=.41)
    if kind=='bridge':
        for d in (-1,1):
            box(c,d*88-12,-42,24,110,red,3)
            line(c,[(d*141,24),(d*88,-46),(d*46,-4),(0,13)],ink,7)
        box(c,-150,22,300,15,wood,3)
        line(c,[(-149,67),(150,67)],teal,8)
    if kind=='tower':
        box(c,-41,-55,82,145,'edb26b',3)
        poly(c,[(-55,-51),(0,-111),(55,-51)],teal)
        oval(c,0,-12,32,32,cream,4)
        line(c,[(0,-34),(0,-12),(16,-5)],ink,5)
        box(c,-10,49,20,40,wood,8)

def ticket(c,x,y,p=1,number=413,handwriting=None,stamped=False):
    """970 x 940. Pass a blank triple for an unfilled slip."""
    c.save()
    c.translate(x,y)
    c.scale(p,p)
    box(c,-485,-470,970,940,'fff6db',16,5)
    box(c,-449,-436,898,862,'ffeac9',6,3)
    for a in range(-452,470,38):
        line(c,[(a,-174),(a+17,-174)],wood,4)
    label(c,'TAKE A NUMBER',-211,-352,39,red)
    # Old montage calls supply draft numbers along with their load.
    if handwriting and number!=413:
        load=handwriting[0].lower().rstrip('.')
        if load=='a boat':load='a fishing boat'
        number=next((n for n,(name,_) in TICKETS.items()
                     if name.lower().rstrip('.')==load),number)
    label(c,str(number),184,-211,218,red,True,'Fredoka')
    label(c,"What's too heavy?",-394,-102,54,ink,True,'Nunito','l')
    for a in (10,194,378):
        line(c,[(-391,a),(390,a)],'c38d74',3)
    thing,kind=TICKETS.get(number,('',None))
    first=thing if handwriting is None else handwriting[0]
    if number==413:
        first='A jam jar.' if handwriting is None else first
        if first:label(c,'Tuesday',-206,-228,102,'344770',False,'Z003')
        _,who,when=handwriting or ('','Ben.','Any evening. I can wait.')
        rows=(first,'Who can help? '+who if who else '', 'When? '+when if when else '')
    else:
        rows=(first or ('A parcel.' if stamped and handwriting is None else ''),)
        if kind and first and handwriting is None:
            c.save();c.translate(-178,165);ticket_picture(c,kind);c.restore()
    for i,s in enumerate(rows):
        c.save()
        c.translate(-374,(-7,177,361)[i])
        c.rotate((-.021,.009,-.016)[i])
        c.select_font_face('Z003')
        c.set_font_size(110)
        size=min(110,110*750/max(1,c.text_extents(s).x_advance))
        label(c,s,0,0,size,'304879',False,'Z003','l')
        c.restore()
    if stamped and number!=413:
        c.translate(218,242);c.rotate(-.28)
        c.set_source_rgb(.78,.15,.19);c.set_line_width(10)
        c.rectangle(-157,-69,314,138);c.stroke()
        label(c,'DONE',0,32,96,red)
    c.restore()

def tractor(c,x,y,p=1):
    c.save()
    c.translate(x,y)
    c.scale(p,p)
    box(c,-298,-342,343,271,'287768')
    pane(c,-252,-315,236,142)
    box(c,-317,-374,376,42,'d64535')
    box(c,207,-309,29,164,ink)
    box(c,179,-316,63,20,wood)
    box(c,-21,-215,347,145,'cf4836',26)
    for a in range(58,230,29): box(c,a,-191,13,71,ink,3)
    oval(c,304,-168,19,25,cream)
    box(c,228,-108,134,37,ink)
    for a,r in ((-186,147),(207,91)):
        for k,col in ((1,ink),(.72,'555369'),(.54,gold),(.21,red)):
            oval(c,a,-r,k*r,k*r,col)
        for j in range(15):
            ang=j*pi*2/15
            line(c,[(a+r*k*sin(ang),-r+r*k*cos(ang)) for k in (.81,.96)],'7d7985',8)
    c.restore()

def dog(c,x,y,p=1):
    c.save()
    c.translate(x,y)
    c.scale(p,p)
    line(c,[(-40,-38),(-70,-58),(-74,-84)],wood,15)
    for a in (-38,-20,21,35): box(c,a,-41,14,41,wood,6,2)
    oval(c,0,-47,54,32,'d58b43')
    oval(c,28,-44,22,26,cream)
    box(c,3,-78,62,18,red)
    oval(c,36,-98,44,39,'e2a24d')
    for a in (1,76): oval(c,a,-97,14,28,wood)
    for a in (23,55):
        oval(c,a,-104,6,9,ink,1)
        oval(c,a+2,-107,2,2,cream,0)
    oval(c,39,-78,8,14,'ee7980')
    oval(c,39,-84,23,14,cream)
    oval(c,39,-91,10,7,ink)
    c.restore()

def flashback(c,x,y,p=1,lift=0):
    c.save()
    c.translate(x,y)
    c.scale(p,p)
    halo(c,0,0,410,47,ink,.35)
    tractor(c,0,-lift)
    dog(c,18,0)
    c.restore()

def corner(c,x,y,slope=0,scale=1):
    """Near corner, return in perspective and underside along the palm line."""
    c.save()
    c.translate(x,y)
    c.transform(cairo.Matrix(scale,slope*scale,0,scale,0,0))
    masonry(c,-1510,-1040,2030,900,150)
    poly(c,[(520,-1040),(982,-1190),(982,-251),(520,-122)],'bd8057')
    for j in range(7):
        a=-130-j*150
        line(c,[(520,a),(982,a-129)],ink,4)
        b=670+130*(j%2)
        line(c,[(b,a-(b-520)*.28),(b,a-150-(b-520)*.28)],ink,4)
    for j in range(5):
        box(c,330,-299-j*165,192,164,'fee3b0',6,4)
    poly(c,[(-1510,0),(556,0),(1024,-135),(-1042,-135)],'774437')
    for i in range(6):box(c,-1544+i*350,-156,350,110,'d89e70',5,4)
    poly(c,[(556,-156),(1024,-288),(1024,-135),(556,0)],'ab6848',4)
    line(c,[(-1510,-134),(556,-134),(1024,-266)],cream,12)
    c.restore()


@lru_cache(maxsize=400)
def beach_tile(n,phase):
    # Two endpoints per person keep the ripple affordable. Only moving arms repaint.
    x,y,h=BEACH_SPOTS[n]
    x,y=round(x-.5*h),round(y-603-1.32*h)
    tile=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(h)+2,int(1.40*h)+3)
    ctx=cairo.Context(tile)
    ctx.translate(-x,-y)
    citizen(ctx,80+n,0,0,0,down=1-phase)
    return tile,x,y

# Insets return an image surface for a window or a full master frame.
def _plate(w=2400,h=1350):
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h)
    return sf,cairo.Context(sf)

def _glass_palm(c,x,y,k,d,skin):
    c.save();c.translate(x,y);c.scale(d*k,k);c.rotate(.23)
    for i,h in enumerate((32,40,36,28)):
        x=(i-1.5)*8
        line(c,[(x,-5),(x*1.48,-h)],ink,10)
        line(c,[(x,-4),(x*1.48,-h)],skin,7)
    line(c,[(-6,4),(-26,-10)],skin,11)
    oval(c,0,0,18,19,skin,0)
    line(c,[(-10,-2),(-3,1),(4,10)],'924b47',2,.6)
    c.restore()

def cafe_window(t=0):
    """1650 x 680 surface. Paint at .1 inside the square's 165 x 68 opening."""
    sf,c=_plate(1650,680)
    grad(c,0,0,1650,680,'ad5337','ffd886')
    for x in (152,834,1442):
        line(c,[(x,0),(x,68)],ink,6)
        halo(c,x,99,242,178,'ffed99',.96)
        oval(c,x,98,28,27,'fffaca',0)
        poly(c,[(x-31,44),(x+31,44),(x+84,96),(x-84,96)],'863947',4)
    for i in range(29):
        x=i*61-20
        y=208+38*sin(4*i)
        oval(c,x,y+122,55,98,'87473f',0,.77)
        oval(c,x,y,44,51,'743e3a',0,.79)
        oval(c,x-9,y+14,31,31,'e39c67',0,.75)
    def diner(i,x,y,h,front=False):
        who=K.extra(650+i,'adult' if i!=8 else 'teen')
        d=1 if x<720 else -1
        p=M.pose('idle',t+i,d,who)
        p.update(emo=('scared','shock','scared')[i%3],mouth=.38+.35*abs(sin(t*4+i)),
                 face_yaw=d*(.26+.23*sin(i*9+t)),motion_yaw=d*.16,
                 look=(-.36,-.73),face_roll=.12*sin(i*9+t*3),arms_front=True)
        if front:
            a=.73+.034*sin(t*5+i)
            p['reach']={'l':(-.22,-a),'r':(.214,-.68 if i%2 else -.5)}
        elif i%2:p['reach']={'r':(.25,-.93)}
        r=K.draw(c,who,x,y,p,t,scale=h/K.height(who),top=('bb4542','6d803c','824469','ce8128','408b80')[i%5])
        if front:
            for lab in ('lr' if i%2 else 'l'):
                _glass_palm(c,*r['hands'][lab],h/455,-1 if lab=='l' else 1,K.CAST[who]['skin'])
    for i,x in enumerate((64,292,599,801,1000,1319,1580)):
        h=(468,542,417,527,452,560,486)[i]
        diner(i,x,106+h+24*sin(i*8),h)
    for x in (285,850,1410):
        box(c,x-22,482,44,210,wood)
        oval(c,x,470,211,53,'864536',3)
        oval(c,x,456,211,49,'ffc17d',3)
        for dx in (-68,72):
            oval(c,x+dx,453,50,14,cream,2)
            box(c,x+dx-23,401,46,49,cream,9)
            oval(c,x+dx,403,23,7,wood,2)
    for i,(x,y,h) in enumerate(((115,889,593),(436,893,656),(815,893,549),(1206,884,609),(1497,937,675))):
        diner(i+7,x,y,h,True)
    rect(c,0,0,1650,680,'bcebec',.075)
    for x in (398,930,1544):
        poly(c,[(x,0),(x+72,0),(x-225,680),(x-297,680)],'fffde5',0,.12)
    for x in (550,1100):box(c,x-9,-10,18,700,cream,2)
    return sf

def bus_inside(t=0):
    """2400 x 1350 bus insert with clear central room for a driver."""
    sf,c=_plate()
    # The driver faces us, so behind him is the inside of the bus: side windows, seats, rear door with the road we leave.
    grad(c,0,0,2400,1350,'c98a45','e6bd7e')
    poly(c,[(0,0),(2400,0),(1640,232),(760,232)],'f0d9ae',3)
    for a in range(5):line(c,[(300+a*450,0),(892+a*154,232)],'cfa565',5)
    for d in (-1,1):
        line(c,[(1200+d*330,60),(1200+d*262,232)],'fff6d8',16)
        poly(c,[(1200+d*1200,0),(1200+d*440,232),(1200+d*440,930),(1200+d*1200,1350)],'e2a34f',4)
        for i,(u0,u1) in enumerate(((.03,.30),(.36,.60),(.65,.93))):
            def at(u,v):                                    # u: from the camera to the rear, v: down the wall
                q=1-(1-u)**1.35
                x=1200+d*(1200-760*q);top=232*q;bot=1350-420*q
                return x,top+(bot-top)*v
            win=[at(u0,.20),at(u1,.20),at(u1,.52),at(u0,.52)]
            c.save();c.new_path()
            for q in win:c.line_to(*q)
            c.close_path();c.clip()
            grad(c,0,150,2400,560,'74c6ea','e9f6e4')
            for j in range(9):
                x=(j*331+(-d)*0+t*520*(1 if d>0 else -1))%2700-150
                oval(c,x,640+20*(j%3),120,110,'7db27a',0)
            c.restore()
            line(c,win+[win[0]],ink,13);line(c,win+[win[0]],'fff0cc',4)
    box(c,760,232,880,700,'eeb25a',10,6)
    for x in (806,1410):                                    # rear corner windows
        box(c,x,318,184,232,ink,16,3);grad(c,x+11,329,162,210,'74c6ea','bfe0b0')
    box(c,1016,268,368,664,'d9923c',14,6)                   # rear door
    box(c,1046,304,308,268,ink,18,3)
    c.save();c.rectangle(1058,316,284,244);c.clip()
    grad(c,1058,316,284,130,'74c6ea','f3f8d8');rect(c,1058,436,284,130,'9cc367')
    poly(c,[(1192,436),(1208,436),(1300,566),(1100,566)],'9a5f45',0)
    for i in range(5):
        k=((i-1.1*t)%5)/5;a=k*k
        for d in (-1,1):oval(c,1200+d*(16+190*a),434-26*a,8+46*a,10+52*a,'5f9f5b',2)
    c.restore()
    label(c,'EMERGENCY EXIT',1200,626,28,ink)
    line(c,[(1300,700),(1348,700)],ink,16)
    poly(c,[(1030,932),(1370,932),(1660,1350),(740,1350)],'7d6460',3)
    for a in range(5):line(c,[(1030-a*a*14,955+a*a*20),(1370+a*a*14,955+a*a*20)],'6b5351',5)
    for i,(x,y,h) in enumerate(((288,797,654),(2074,790,623),(660,1034,791),(1736,1038,792),(206,1300,956),(2191,1306,963))):
        w=h*.55
        box(c,x-w*.5,y-h*.47,w,h*.54,'7e3941',54,9)
        box(c,x-w*.45,y-h*.43,w*.9,h*.43,'b55c42',41,5)
        box(c,x-w*.5,y,w,h*.1,'da875d',18)
        who=K.extra(70+i,'kid')
        pose=M.pose('sofa',t,1,who)
        a=.86+.09*sin(7*t+i*3)
        pose.update(emo='laugh',mouth=.6+.31*sin(t*9+i),arms_front=True,face_yaw=.23 if x<1200 else -.23,
                    reach={'l':(-.23,-a),'r':(.24,-.89+.07*cos(t*8+i))})
        M.draw(c,'sofa',who,t=t,d=1 if x<1200 else -1,scale=h/K.height(who),
               seat=(x,y),p=pose,top=('a24346','439673','904773','f6bd38','e5593f','609e58')[i])
        box(c,x-w*.56,y-h*.1,w*1.12,h*.65,'8f4444',42,8)
        box(c,x-w*.5,y-h*.07,w,h*.6,'be6b4d',31)
    return sf

@lru_cache(maxsize=1)
def _beach_soft():
    from PIL import Image,ImageFilter
    sf,c=_plate()
    R.hsky(c,'day',362,sun=(1815,112,65))
    sea(c,362,854,'day')
    sand(c,795)
    for i in range(41):
        oval(c,i*62,790+15*sin(i*2),65,14,'faffff',0,.92)
    whale(c,1121,805,.91,.45)
    for i in range(23):
        x=33+105*i
        h=238+43*sin(i*7)
        citizen(c,10+i,x,824+23*sin(i*2),h,bucket=True)
    sf.flush()
    im=Image.frombytes('RGB',(2400,1350),bytes(sf.get_data()),'raw','BGRX')
    im=im.filter(ImageFilter.GaussianBlur(13))
    sf.get_data()[:]=im.tobytes('raw','BGRX')
    sf.mark_dirty()
    return sf

def beach_blur(t=0):
    """Soft-focus shoreline for the moving close-up camera."""
    return _beach_soft()

blurred_beach=beach_blur
beach_close=beach_blur

def shoes_flat(c,x=1445,y=1180,k=.59,d=1,lift=0):
    """Her two empty shoes on the sand, seen from the side. lift is the second shoe's height in local px."""
    c.save();c.translate(x,y);c.scale(k*d,k)
    for i in range(2):
        c.save()
        c.translate(-26+58*i,-16+15*i)
        oval(c,4,3,64,9,'8a5a3a',0,.30)
        c.translate(0,-lift*i);c.rotate(-.30*min(1,lift/40)*i)
        c.new_path();c.move_to(-54,-4);c.curve_to(-62,-30,-58,-52,-44,-55)
        c.curve_to(-30,-50,-14,-50,-2,-44);c.curve_to(16,-34,50,-34,60,-14);c.curve_to(63,-6,60,-2,58,-2);c.close_path()
        fin(c,'934e3b',3)
        oval(c,-27,-50,20,6.5,'4c2b29',2.4)
        line(c,[(-4,-43),(6,-33),(20,-30)],'e9956b',3)
        box(c,-57,-7,118,10,'4c3034',4,2)
        c.restore()
    c.restore()
