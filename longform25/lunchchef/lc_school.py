"""School interiors and grounds. Import in each worker, then live(scene)."""
from math import sin, cos, pi
import random, cairo
from filmkit.lib import SL,K,M,A
import la_props as P
from la_core import box,rect,oval,line,poly,grad,halo,label,wall_clock,floor_lines,tree_round
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,red,teal,steel,white='303446','fff3d4','ffbb44','b74332','287872','82959b','fffcf1'
cam=R.Cam(510,1.85,1080)
def stage(name,points,views,variants=(),seats=None,zones=None,lens=cam):
    def register(fn):
        key='lc_'+name
        floor=zones or [[(40,929),(2360,929),(2360,1310),(40,1310)]]
        R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},
                   [[lens.world(*v) for v in p] for p in floor],seats=seats,
                   variants=variants,framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        S.stage(key,native=True,info=fn.__doc__)(fn)
        return fn
    return register

def live(s,**kw):
    name,tod,v,flags=SL.parse(s.stage)[:4]
    if name=='lc_kitchen' and v=='stove': kw.setdefault('steam',True)
    if name in actions: actions[name](s.put,s.u,tod,v,**{**flags,**kw})

def room(c,night=False,cold=False):
    grad(c,0,0,2400,900,'8296ad' if cold else 'ffd694','edf1e7' if cold else 'fff3cc')
    for y in range(74,900,86):
        for x in range(-172+(y//86%2)*86,2400,172):
            box(c,x,y,170,84,white,4,1,.26)
    rect(c,0,670,2400,210,teal)
    rect(c,0,880,2400,24,ink)
    grad(c,0,900,2400,450,'766c69','c2ced0' if cold else 'ffd49d')
    floor_lines(c,900,1350,ink,step=180,a=.3,rows=(953,1034,1153,1310))
    rect(c,0,0,2400,72,'864431')
    rect(c,0,56,2400,16,gold)

def window(c,x,y,w,h,snow,night):
    box(c,x-14,y-14,w+28,h+28,'784638')
    c.save()
    c.rectangle(x,y,w,h); c.clip()
    grad(c,x,y,w,h,'192343' if night else '89c7dd','617495' if night else 'fff4cd')
    for j in range(3):
        tree_round(c,x+(j+.4)*w/3,y+h+48,.45+.17*j,j,bare=True)
    if snow:
        for j in range(49):
            oval(c,x+j*71%w,y+j*119%h,4,4,white,0)
        rect(c,x,y+h-26,w,26,white)
    c.restore()
    for i in (1,2): rect(c,x+i*w/3-6,y,12,h,cream)
    rect(c,x,y+h*.42,w,12,cream)
    box(c,x-26,y+h,w+52,22,cream)

def metal(c,x,y,w,h):
    box(c,x,y,w,h,steel,8,4)
    grad(c,x+4,y+4,w-8,h-8,'dfecee','7c929c',True)
    rect(c,x+12,y+6,w-24,5,white,.85)
    rect(c,x+w*.24,y+4,w*.08,h-8,white,.28)

def pot(c,x,y,r):
    for d in [-1,1]:
        box(c,x+d*r-32,y-r*.79,64,24,ink)
    metal(c,x-r,y-r,r*2,r)
    oval(c,x,y-r,r,19,cream)
    oval(c,x,y-r,r-7,14,'683c30')
    for i in range(9): oval(c,x-72+i*17,y-r+5*sin(i*4),7,4,'de8139',1)

def dishes(c,x,y,n):
    for i in range(n):
        oval(c,x,y-i*13,84,16,'e3edec',2)
        oval(c,x,y-i*13-5,84,13,white,2)

def tap(c,x,y):
    for col,w in [(ink,31),(steel,25),(white,6)]:
        line(c,[(x,y),(x,y-144),(x+24,y-176),(x+93,y-176),(x+122,y-140),(x+122,y-109)],col,w)

def portrait(c,x,y):
    box(c,x-83,y-94,166,188,'87472a')
    box(c,x-71,y-82,142,164,'edb766')
    oval(c,x,y+26,49,48,'efb18b')
    for d in (-1,1):
        oval(c,x+18*d,y+14,5,7,ink,0)
        oval(c,x+15*d,y+38,19,9,'664335',1)
    line(c,[(x-11,y+51),(x,y+56),(x+11,y+51)],ink,4)
    c.save(); c.translate(x,y); c.rotate(-.19)
    for j in (-1,0,1): oval(c,j*33,-48-9*(1-abs(j)),29,25,white)
    box(c,-47,-46,94,38,cream)
    c.restore()

def station(c,kind,x,snow,night,spring):
    c.save(); c.translate(x,0)
    if kind=='door':
        box(c,60,174,480,730,'644338')
        box(c,82,195,436,704,teal)
        window(c,158,258,283,255,snow,night)
        metal(c,111,618,97,27)
        metal(c,102,789,398,90)
    elif kind=='store':
        box(c,23,155,554,746,'96543a')
        for y in (365,590,842):
            box(c,49,y-189,502,195,'583932')
            for i in range(3):
                a=66+164*i
                box(c,a,y-150,141,150,cream,19)
                rect(c,a,y-136,141,16,red)
                label(c,["FLOUR","SUGAR","FLOUR"][i],a+70,y-62,29,red)
            box(c,36,y,528,19,'d4874b')
        oval(c,257,898,178,22,ink,0,.3)
        box(c,108,653,309,243,'c1925e',72)
        for i in range(11):
            oval(c,148+i%5*52,677-i//5*31,39,29,'e3af54')
        box(c,111,677,304,39,'e4bc7d')
        label(c,'POTATOES',265,797,40,'714331')
    else:
        box(c,3,570,594,330,teal)
        for j in (0,1):
            a=17+j*290
            box(c,a,613,273,268,'459790')
            metal(c,a+63,641,146,21)
        if kind=='sink':
            window(c,45,154,510,312,snow,night)
            tap(c,216,563)
            oval(c,299,555,146,24,ink)
            dishes(c,97,555,12)
            dishes(c,498,555,7)
        elif kind=='stove':
            metal(c,190,60,220,144)
            poly(c,[(120,161),(480,161),(586,270),(14,270)],steel)
            metal(c,12,257,576,42)
            for j in range(8): rect(c,173+j*34,266,21,22,ink)
            for j in (140,442): pot(c,j,550,112)
            metal(c,12,601,575,290)
            box(c,67,687,465,163,ink)
            for j in range(6): oval(c,69+j*91,644,23,23,red)
            if spring: portrait(c,300,384)
        else:
            box(c,18,136,564,434,'964638')
            box(c,37,169,526,387,'ffdf96')
            rect(c,38,198,524,356,teal)
            metal(c,12,137,576,63)
        metal(c,0,554,600,44)
    c.restore()

angles={'':'stove hatch sink door','sink':'door stove store hatch',
        'stove':'store sink door hatch','hatch':'sink store stove door',
        'door':'hatch sink stove store','table':'store stove hatch sink','sack':'store stove sink door','corner':'store stove hatch sink'}
def bay(c,v,j):
    # Same projection for painted stations and timed water, steam and diners.
    if v in ('table','corner','stove','sink','sack'):
        pivot={'stove':1800,'sink':600,'sack':600}.get(v,1200)
        slope=(-1 if j*600<pivot else 1)*(.09 if v=='sink' else .18)
        if v=='sack' and j==0: return
        c.translate(pivot,0)
        c.transform(cairo.Matrix(1,slope,0,1,-pivot,-slope*pivot-100))

def rail(c,x):
    metal(c,x,83,537,27)
    for i in range(5):
        a=x+52+i*104
        line(c,[(a,95),(a,218)],ink,15)
        oval(c,a,222,43 if i%2 else 23,43 if i%2 else 31,steel)
        oval(c,a,224,34 if i%2 else 15,33 if i%2 else 22,ink,0)

def produce(c,x,y):
    for i in range(6):
        a=x+i*45
        oval(c,a,y-17,29,28,red if i<4 else gold)
        oval(c,a-9,y-29,7,6,cream,0,.6)
        oval(c,a+6,y-44,14,6,teal,1)

def towel(c,x,y):
    box(c,x,y,124,209,cream,12)
    for a in (15,32,99): rect(c,x+a,y,7,209,red)
    for b in (175,188): rect(c,x,y+b,124,6,red)

@stage('kitchen',dict(center=(1160,1060),left=(740,1040),right=(1560,1040),
       **{f'bay{i}':(300+600*i,962) for i in range(4)}),
       dict(high=(1200,790,1910),pot=(300,490,848),sign=(900,245,806)),
       tuple(angles)[1:]+('steam','c13','cold','snow'),lens=R.Cam(345,2.45,1080))
def kitchen(L,o):
    """Four kitchen bays and six camera positions."""
    c=L.ctx['mid']
    v=o['variant']
    night=o['tod']=='night'
    cold=v=='cold' or o.get('cold')
    snow=night or cold or v=='snow' or o.get('snow')
    room(c,night,cold)
    for j,k in enumerate(angles.get(v,angles['']).split()):
        c.save(); bay(c,v,j)
        a=j*600
        if v in ('table','corner','stove','sink','sack') and not (v=='sack' and not j):
            c.rectangle(a,-400,600,1301); c.clip()
            grad(c,a,-400,600,1300,'edaa63' if j<2 else 'ffcd87',cream)
            for y in range(-360,900,90):
                for b in range(4): box(c,a+b*150,y,149,89,white,1,1,.27)
            rect(c,a,670,600,230,teal)
            rect(c,a,874,600,26,ink)
        station(c,k,j*600,snow,night,v=='c13' or o.get('c13'))
        if k=='door':
            wall_clock(c,a+299,106,71)
            box(c,a+242,524,150,158,'fff1af')
            for b in range(4): rect(c,a+263,561+b*24,92-b*8,6,red)
            oval(c,a+315,535,9,9,red)
        if k=='sink':
            rail(c,a+30); towel(c,a+334,632)
        if k=="hatch": produce(c,a+149,573)
        c.restore()
    if night: rect(c,0,0,2400,1350,'071335',.77)
    elif cold: rect(c,0,0,2400,1350,'7d91ab',.33)
    else: halo(c,940,280,1600,1100,'ffca64',.25)
    for x in ([1200] if night else [614,1790]):
        line(c,[(x,0),(x,83)],ink,12)
        oval(c,x,128,110,35,white)
        poly(c,[(x-47,68),(x+47,68),(x+121,133),(x-121,133)],red)
        halo(c,x,153,274,159,'ffe1a0',.64)
    if night:
        poly(c,[(1090,142),(1310,142),(1860,1160),(540,1160)],'ffd384',0,.12)
        halo(c,1200,879,704,531,'ffbf58',.64)

def sign(c,x,y,text):
    box(c,x-279,y,558,123,'723d2e')
    box(c,x-267,y+9,534,105,'214e49')
    label(c,"TODAY'S COOK IS",x,y+46,32,cream)
    label(c,text.upper(),x,y+99,min(42,810/len(text)),gold)

def slats(c,x,y,w,h):
    if h<=0: return
    c.save(); c.rectangle(x,y,w,h); c.clip()
    for i in range(0,int(h)+1,33):
        grad(c,x,y+i,w,33,'ebf4ef','71828e')
        rect(c,x,y+i,w,3,ink)
    c.restore()

def through(c,x,t,mood,night,crowd):
    c.save(); c.rectangle(x+37,198,526,356); c.clip()
    c.translate(x+37,198); c.scale(.22,.31)
    grad(c,0,0,2400,900,'ffd694','fff3cc')
    rect(c,0,580,2400,320,teal)
    rect(c,0,900,2400,260,'be8655')
    for a in (380,1200,2020):
        line(c,[(a,0),(a,145)],ink,14)
        box(c,a-240,132,480,55,cream)
        if not night: halo(c,a,194,390,219,gold,.55)
    wall_clock(c,1200,325,97)
    if crowd and not night: diners(c,t,mood)
    for a in (25,1410): plank(c,a,1020,965,150)
    if night: rect(c,0,0,2400,1160,'071335',.7)
    c.restore()

def kitchen_live(put,t,tod,v,steam=False,c13=False,mood='',shutter=0,water=False,**kw):
    def back(c):
        for j,k in enumerate(angles.get(v,angles['']).split()):
            c.save(); bay(c,v,j)
            x=j*600
            if k=='hatch':
                if shutter<1: through(c,x,t,mood if mood in moods else kw.get('hall_mood','eat'),tod=='night',kw.get('crowd',True))
                slats(c,x+36,198,528,356*shutter)
                if c13 or v=='c13' or (mood and mood not in moods): sign(c,x+300,165,mood if mood and mood not in moods else 'NERVOUS')
            if k=='sink' and water:
                line(c,[(x+338,449),(x+338,548)],'ceffff',9)
                oval(c,x+338,545,20+6*sin(22*t),5,white,0)
            if k=='stove' and (steam or v=='steam'):
                for p in (140,442):
                    for i in range(3):
                        line(c,[(x+p+i*34-35+11*sin(t*4+j*.5+i),433-j*9) for j in range(16)],white,12,.66)
            c.restore()
    def front(c):
        if v=='hatch':
            for x in (0,2210): metal(c,x,0,190,1350)
            metal(c,0,0,2400,186)
            slats(c,185,186,2030,724*shutter)
            metal(c,0,909,2400,441)
            return
        if v=='sack':
            # Close lip of the next sack looking up past the sleeping cook.
            poly(c,[(0,1090),(654,1120),(1110,1350),(0,1350)],'a16a43')
            for i in range(12):
                x=74+i%6*152; y=1204-i//6*97+x*.13
                oval(c,x,y,113,84,'e8ad54')
                for a in (-32,16,48): oval(c,x+a,y+20*sin(a+i),7,5,'99532f',0)
            box(c,-25,1220,1045,193,'c58a54',49)
            box(c,-25,1206,1057,75,'edc489',37)
            for a in range(21,1000,42):
                line(c,[(a,1232),(a+19,1252)],'996137',7)
            return
        if v=='stove':
            poly(c,[(0,746),(472,746),(2110,1350),(0,1350)],steel)
            for n,(x,y,r) in enumerate([(274,836,232),(804,1056,230),(1420,1370,391)]):
                oval(c,x,y,r+51,51,ink)
                pot(c,x,y,r)
                if steam:
                    for b in range(4):
                        line(c,[(x-110+b*70+21*sin(i*.5+t*4+b),y-r-20-i*14) for i in range(16)],white,21,.72)
            return
        if v=='sink':
            metal(c,-10,943,2420,430)
            oval(c,1210,1142,834,178,ink)
            oval(c,1210,1154,768,138,'80ced1')
            tap(c,611,1060)
            if water: line(c,[(733,951),(733,1140)],'dbffff',23)
            for i in range(95):
                a=i*2.4; r=25+15*sin(i*5+t)
                oval(c,1200+654*cos(a),1157+102*sin(a),r,r,white,2)
            for x,h in [(104,23),(308,35),(2113,28),(2300,43)]:
                c.save(); c.translate(x,1195); c.scale(1.42,1.42); dishes(c,0,0,h); c.restore()
            return
        if v=='door':
            for x in (0,2180):
                box(c,x,-10,220,1390,teal)
                metal(c,x+26,667,160,61)
            poly(c,[(220,1350),(657,932),(1732,932),(2180,1350)],ink,0,.24)
            return
        h=274 if v in ('corner','table') else 105
        poly(c,[(403,921),(1997,921),(2335,921+h),(65,921+h)],'d2e3df')
        for x in [121,2173]: metal(c,x,927+h,84,390)
        metal(c,65,921+h,2270,69)
        box(c,464,937,392,64 if h==105 else 178,'cc8443',14)
        produce(c,540,962)
        dishes(c,1857,977,5)
        towel(c,303,925+h)
        if tod=='night':
            rect(c,0,921,2400,429,'0c1937',.42)
            halo(c,1200,967,718,254,gold,.53)
    put(912,back)
    put(1340,front)
actions={'lc_kitchen':kitchen_live}

hall=R.Cam(288,2.65,1080)
chairs={'left':(*hall.world(1620,1190),'right'),'right':(*hall.world(2180,1190),'left')}
moods=('eat','dance','hum','swans','sleepy','cry','still')
def hall_view(c,v):
    if v=='gallery':
        c.transform(cairo.Matrix(.78,.071,0,.53,512,-41))
    elif v=='low':
        c.translate(0,260)
    elif v=='six':
        c.translate(-360,-55); c.scale(1.3,1.3)

@stage('cafeteria',dict(center=(1010,1170),aisle=(370,1170),radiator=(205,1050),
       wall=(1620,1190),serve=(1200,949)),dict(high=(1200,537,1870),wall=(1880,936,1050),
       sign=(1190,213,966),radiator=(260,752,1020)),moods+('grey','snow','c13','low','six','gallery'),chairs,
       [[(10,1025),(1470,1025),(1470,1330),(10,1330)],[(1450,1040),(2360,1040),(2360,1220),(1450,1220)],
        [(300,915),(1460,915),(1460,1025),(300,1025)]],hall)
def cafeteria(L,o):
    """Dining hall with a wall table and a service counter."""
    c=L.ctx['mid']
    v=o['variant']
    snow=o.get('snow') or v=='snow'
    if v=='gallery':
        grad(c,0,0,2400,1350,'a26c41','ffdfaa')
        for x in range(-1600,4800,300):
            line(c,[(1640,300),(x,1350)],ink,4,.22)
        for y in (583,701,856,1059,1326):
            line(c,[(0,y),(2400,y+210)],ink,4,.22)
        poly(c,[(0,0),(512,0),(512,436),(0,805)],'e6ae70')
        poly(c,[(0,549),(512,345),(512,436),(0,805)],teal)
        for i in range(3):
            window(c,i*166,78,148,348-41*i,snow,False)
    if v=='low':
        grad(c,0,0,2400,270,'864431','eeb575')
        for x in range(-600,3200,480):
            line(c,[(x,0),(1200+(x-1200)*.53,265)],cream,21)
    c.save(); hall_view(c,v)
    if v=='gallery': c.rectangle(0,0,2400,905); c.clip()
    room(c,cold=o.get('grey') or v in ('grey','still'))
    for x in (54,1660):
        window(c,x,147,685,410,snow,o['tod']=='night')
    box(c,787,180,826,657,'994934')
    box(c,816,216,768,561,'f9cd8c')
    for x in (866,1166,1466):
        pot(c,x,573,94)
    metal(c,786,569,828,331)
    metal(c,749,543,902,51)
    for x in (75,655):
        line(c,[(x,840),(x,882),(x+44,882)],steel,17)
    for i in range(19):
        metal(c,36+i*36,640,34,206)
    wall_clock(c,1617,117,65)
    for x in (378,2012):
        box(c,x-242,15,484,44,cream)
        halo(c,x,69,375,192,'ffec9e',.36)
    c.restore()

def heads(c,t,mood):
    rng=random.Random(207)
    for row in range(10):
        for i in range(58):
            x=(i+.3+row%2*.38)*41
            phase=t*5+i*2+row
            if mood=='swans': x=(x+42-57*t)%2484-42
            y=420+row*30+rng.randrange(-9,10)+(17*sin(phase) if mood=='dance' else 0)
            hair=rng.choice(('472820','392a26','b75131','e1a049','302328','613f2e'))
            col=rng.choice((red,gold,teal,'944d7b',cream,'a06244'))
            r=15+row*.79
            if 805<x<1595: continue
            if mood not in ('still','dance'): y+=3*sin(phase)
            if mood=='dance':
                line(c,[(x-30,y-24),(x,y+40),(x+32,y-28)],col,10)
            if mood=="swans" and row==9:
                for d in [-1,1]: line(c,[(x,y+46),(x+d*17*sin(phase),y+119)],ink,14)
            oval(c,x,y+35,r*1.25,28,col,1)
            oval(c,x,y-4,r,r*1.1,hair,1)
            oval(c,x,y+3,r*.82,r*.88,K.SKINS[(0,4,9,2,6,8)[(i+row*5)%6]],1)
            oval(c,x-4,y-r*.61,r*.88,r*.5,hair,0)
            for d in [-1,1]: oval(c,x+d*7,y+4,2,1 if mood=='sleepy' else 3,ink,0)
            if mood in ('hum','dance'): oval(c,x,y+12,4,3,ink,0)

def plank(c,x,y,w,depth):
    for a in (x+38,x+w-72): box(c,a,y,31,depth,'654234')
    box(c,x,y,w,35,'a45534')
    box(c,x,y-32,w,48,'f3b762')

def pupil(n):
    tone=(0,4,9,1,5,8)[n%6]
    return next(K.extra(i,'teen') for i in range(500+30*n,530+30*n)
                if K.CAST[K.extra(i,'teen')]['skin']==K.SKINS[tone])

def banks(c,y,h):
    for x in (0,1610): plank(c,x,y,790,h)

def diners(c,t,mood,view='',occupied=True):
    close=view=='six'
    def boards(c,y,h):
        if close: plank(c,0,y,1540,h)
        else: banks(c,y,h)
    if view=='' and occupied:
        heads(c,t,mood)
        if mood!="swans": banks(c,661,107)
    for row in (range(5) if view=='gallery' else [1] if view else (0,1)):
        base=767+row*248 if view!='gallery' else 1050+row*173
        top=base-127
        size=(198+min(row,1)*42)/K.PPM
        if close: size=319/K.PPM
        if view=='low': size=400/K.PPM
        if mood!='swans': boards(c,base-76,83)
        if mood=='dance': boards(c,top,131)
        for i in range(6):
            n=i+6*row
            who=pupil(n)
            x=115+i%3*248+1610*(i//3)+48*(1-row%2)
            if close: x=132+254*i + (0 if mood in ("dance","swans") else (22 if i%2 else -22))
            if view=="low": x=93+287*(i%3)+1630*(i//3)
            if not occupied: continue
            d=1 if i%2==0 else -1
            u=t+.28*n
            if mood=='swans':
                x=(x+195-128*t)%(1950 if close else 2790)-195
                M.draw(c,'walk',who,x,base,t=u,scale=size,d=-1,travel=False,over=dict(emo='smile'))
            elif mood=='dance':
                M.draw(c,'dance',who,x,top-17,t=u,d=d,scale=size)
            else:
                face={'cry':dict(emo='cry',mouth=.19),'sleepy':dict(blink=1,face_roll=.22,lean=.15),
                      'hum':dict(emo='smile',mouth=.2+.14*sin(7*t),face_roll=.1*sin(5*t)),
                      'still':dict(look=(0,.42),mouth=0)}.get(mood,{})
                rig=M.draw(c,'table',who,seat=(x,base-76),scale=size,t=u if mood!='still' else 0,
                       d=d,eat=mood=='eat',over=face)
                if mood=="cry":
                    hx,hy,r=rig["head"]
                    for a in (-.27,.68):
                        line(c,[(hx+d*a*r,hy+.18*r),(hx+d*a*r,hy+.64*r)],"caf6ff",5)
                if mood=="eat":
                    hx,hy=rig["hands"][M.lead(d)[0]]
                    poly(c,[(hx-14,hy-3),(hx+14,hy-3),(hx,hy-24)],"ffdd8d",2)
                    line(c,[(hx-9,hy-9),(hx+9,hy-9)],teal,3)
        if mood not in ('dance','swans'):
            boards(c,top,146)
            if not occupied: continue
            for i in range(6):
                x=141+i%3*248+1610*(i//3)
                if close: x=132+254*i
                oval(c,x,top-14,65,13,white,2)
                oval(c,x,top-16,48,9,'b95822',1)
                for j in range(5): oval(c,x+j*14-28,top-19,8,4,gold,1)
                box(c,x-89,top-59,31,47,cream,5,2)
                rect(c,x-88,top-53,29,13,red)

def hall_live(put,t,tod,v,mood=None,count=600,crowd=True,chair=True,shutter=0,
              cook='',grey=False,**kw):
    mood=mood or (v if v in moods else 'dance' if v=='low' else 'still' if v=='grey' else 'eat')
    def service(c):
        c.save(); hall_view(c,v)
        if kw.get("server") and shutter<1:
            c.save(); c.rectangle(816,218,768,325); c.clip()
            kw["server"](c,t); c.restore()
        slats(c,816,218,768,325*shutter)
        if cook or v=='c13': sign(c,1200,100,cook or 'NERVOUS')
        else:
            box(c,814,84,762,194,'753a2a')
            box(c,828,98,734,166,cream)
            label(c,'LUNCHES TODAY',1200,161,58,ink)
            label(c,f'{count:,}' if isinstance(count,int) else str(count),1200,242,89,red)
        c.restore()
        if v in ('gallery','low','six'):
            c.save()
            if v=='gallery': c.transform(cairo.Matrix(.95,.087,0,.87,50,-399))
            elif v=='six':
                if crowd:
                    heads(c,t,mood)
                    banks(c,714,201)
                c.translate(-32,-435 if mood=='swans' else -365)
                c.scale(1.6,1.6)
            elif v=='low':
                c.translate(-275,-55); c.scale(1.23,1.23)
            diners(c,t,mood,v,crowd)
            c.restore()
        elif crowd: diners(c,t,mood)
        if grey or v=='grey' or mood=='still': rect(c,0,0,2400,1350,'788493',.53)
    def seating(c):
        with hall.on():
            for k,(x,z,d) in chairs.items():
                if k!='left' or chair: P.chair(c,x,z,red,d,wd=.51)
    def table(c):
        plank(c,1740,1001,340,245)
    put(905,service)
    if v in ("gallery","low","six"): return
    put(1090,seating)
    put(1305,table)
actions['lc_cafeteria']=hall_live

yard=R.Cam(359,3.05,1110)
sx,sz=yard.world(1390,793)
@stage('gate',dict(center=(740,1100),left=(401,1124),right=(1012,1135),stop=(1380,953),bank=(1560,1090),gate=(564,863)),
       dict(high=(1240,778,2130),boat=(2040,996,805),panes=(247,518,611),stop=(1320,655,902)),
       ('line','snow','broken','fixed'),{'bench':(sx,sz+.3,'front')},
       [[(340,805),(747,805),(747,926),(1650,926),(1435,1320),(32,1320),(32,927),(340,927)]],yard)
def gate(L,o):
    """Red brick school at the bend in the river."""
    c=L.ctx['mid']
    v=o['variant']
    snow=v=='snow' or o.get('snow')
    R.hsky(c,o['tod'],672)
    for i in range(11): tree_round(c,970+i*147,675,.43+.13*((i*3)%5),i,bare=True)
    grad(c,0,666,2400,684,'f5f9ff' if snow else 'd1a16a','c0cdda' if snow else 'ffdb95')
    if not snow:
        floor_lines(c,736,1350,"956543",step=290,rows=(801,883,996,1150,1340),a=.31)
    c.save()
    c.move_to(1830,670); c.line_to(2400,670); c.line_to(2400,1350); c.line_to(1378,1350); c.close_path(); c.clip()
    grad(c,1378,670,1022,680,"89bec1","357e9a")
    c.restore()
    line(c,[(1830,671),(1378,1350)],'866249',36)
    line(c,[(1815,671),(1363,1350)],white if snow else 'c99250',22)
    box(c,-15,141,1080,602,'ab4838')
    for i in range(22):
        y=145+27*i
        rect(c,0,y,1060,2,cream,.34)
        for x in range(i%2*39,1060,78): rect(c,x,y,2,27,cream,.32)
    for y in (121,394,703): box(c,-18,y,1100,25,cream)
    for x in [39,212,705,878]:
        for y in (197,474):
            box(c,x-6,y-7,151,177,cream)
            grad(c,x,y,139,160,'34536a','ffcb66' if o['tod']!='day' else 'b1dbdd')
            rect(c,x+65,y,8,160,cream)
            rect(c,x,y+57,139,8,cream)
            box(c,x-13,y+160,165,15,cream)
    box(c,395,182,272,562,cream)
    wall_clock(c,531,287,84,red)
    box(c,415,460,232,284,ink)
    for x in (411,600):
        box(c,x,460,51,284,teal)
        box(c,x+8,484,35,138,'aec5c1')
    box(c,353,390,358,62,teal)
    label(c,'SCHOOL',532,420,42,cream)
    for a,b in [(0,311),(779,1040)]:
        for x in range(a,b,31): line(c,[(x,606),(x,850)],ink,9)
        for y in (631,795): rect(c,a,y,b-a,13,ink)
    for x in (283,747):
        box(c,x,576,75,288,red)
        box(c,x-12,556,99,23,cream)
        oval(c,x+38,526,30,30,cream)
    with yard.on():
        P.bus_shelter(c,sx,sz,3.06,roof=teal)
        P.bus_stop_sign(c,*yard.world(1664,807),col=red)
    if snow:
        for x,y,w in [(0,108,1082),(1148,418,477),(270,545,100),(735,545,100)]:
            box(c,x,y,w,20,white)
    if o['tod']!='day': rect(c,0,0,2400,1350,'50234c',.25)

def boat_people(c,t,bob,passengers=None):
    c.save(); c.translate(2040+11*cos(t),1094+bob*8*sin(3*t))
    oval(c,0,21,310,35,ink,0,.25)
    oval(c,0,-75,299,56,'703e28')
    box(c,-211,-85,421,33,'b97b49')
    for j,d in [(-115,1),(111,-1)]:
        if passengers:
            passengers(c,j,d,t)
            continue
        M.draw(c,'sit',K.extra(500+j,'adult'),seat=(j,-83),scale=204/K.PPM,d=d,t=t)
    poly(c,[(-318,-111),(-202,-68),(207,-68),(318,-111),(238,11),(159,27),(-204,27)],red)
    line(c,[(-310,-103),(-200,-63),(201,-63),(312,-103)],cream,16)
    line(c,[(-249,-29),(261,-29)],gold,6)
    for d in (-1,1):
        line(c,[(d*50,-109),(d*251,83)],'794637',14)
        line(c,[(d*222,56),(d*274,105)],'d99456',31)
        oval(c,d*274,113,57,6,'b0e5e9',0,.67)
    c.restore()

def gate_live(put,t,tod,v,queue=None,boat=None,bob=1,broken=0,advance=0,**kw):
    if queue is None: queue=20 if v=='line' else 0
    if boat is None: boat=bool(queue)
    def water(c):
        for i in range(45):
            y=701+i*89%640
            a=1870-.63*(y-690)
            x=a+(i*137)%(2340-a)
            oval(c,x+17*sin(i+2*t),y,19+i%29,3,white,0,.57)
        for i in range(2):
            x=75+i*173
            if v=='fixed':
                rect(c,x-34,539,63,94,['76bdcd','abd5d4'][i])
                line(c,[(x-26,601),(x+13,553)],white,4,.8)
                oval(c,x,679,19,5,ink,0,.57)
            elif i<max(broken,2 if v=='broken' else 0):
                poly(c,[(x+cos(j*pi/7)*(28 if j%2 else 18),581+sin(j*pi/7)*(44 if j%2 else 24)) for j in range(14)],ink)
    put(737,water)
    for i in range(min(queue,20)):
        u=max(0,i-advance)
        x=479+min(u,5)*21+max(0,u-5)*70
        y=747+min(5,u)*31+max(0,u-5)*7
        put(y,lambda c,i=i,x=x,y=y:M.draw(c,'idle',K.extra(690+i,'teen'),x,y,
            t=t+i*.3,d=-1,scale=yard.ppm(y)/K.PPM))
    if boat: put(1128,lambda c:boat_people(c,t,bob,kw.get('passengers')))
actions['lc_gate']=gate_live

pitch=R.Cam(380,2.28,1090)
def net(c,x,y,w,snow):
    h=w/3
    a=y-h
    for i in range(31):
        xx=x+w*i/30
        line(c,[(xx,a),(xx,a+h*.13),(xx,y-h*.17)],cream,2,.73)
    for i in range(10):
        yy=a+h*.83*i/9
        line(c,[(x,yy),(x+w,yy)],cream,2,.8)
    for xx in (x,x+w):
        line(c,[(xx,y),(xx,y-.17*h),(xx,a)],steel,11)
    for col,d in [('48616a',24),(white,17)]:
        line(c,[(x,y),(x,a),(x+w,a),(x+w,y)],col,d)
    if snow:
        line(c,[(x,a-13),(x+w,a-13)],white,28)
        for xx in (x,x+w): oval(c,xx,y-16,101,35,white,0)

@stage('field',dict(center=(1200,1060),left=(790,1090),right=(1570,1090),
       keeper=(1200,915),spot=(1200,1220)),dict(high=(1200,638,2190),goal=(1200,724,1440),
       boots=(1200,1090,1200),clock=(2030,414,690)),('mud','fog','snow','aerial'),
       zones=[[(0,893),(2400,893),(2400,1345),(0,1345)]],lens=pitch)
def field(L,o):
    """School football ground, running clock and untouched drifts."""
    c=L.ctx['mid']
    v=o['variant']
    snow=v in ('snow','aerial')
    R.hsky(c,o['tod'],709)
    for j in range(16):
        tree_round(c,155*j,727,.61+(j*7%9)*.064,82+j,bare=True)
    for x in range(0,2401,96):
        line(c,[(x,530),(x,737)],'44635c',6)
    for y in range(530,740,27): rect(c,0,y,2400,3,'44635c')
    if snow:
        grad(c,0,706,2400,644,'b3c9df','f8fdff')
        for j in range(22):
            oval(c,j*119,716,182,49+25*sin(j*27),white,0)
        halo(c,1270,1120,1260,226,white,.71)
    else:
        grad(c,0,706,2400,644,'69733d','bbbb54')
        for i in range(0,11,2):
            poly(c,[(i*220,706),((i+1)*220,706),((i+1)*424-1100,1350),(i*424-1100,1350)],'47642e',0,.26)
        line(c,[(0,1240),(202,877),(2198,877),(2400,1240)],cream,11)
        line(c,[(0,1260),(2400,1260)],cream,14)
        oval(c,1200,1164,22,9,cream,0)
        rng=random.Random(720)
        for i in range(29):
            x=rng.randrange(2400); y=rng.randrange(801,1350)
            r=rng.randrange(26,135)
            oval(c,x,y,r,r*.27,'92623b',0,.82)
            oval(c,x-r*.33,y+7,r*.42,r*.12,'654834',0,.8)
            for j in range(6): oval(c,x+r+rng.randrange(70),y+rng.randrange(-33,32),9,4,'835033',0)
    if v=='aerial':
        grad(c,0,0,2400,1350,'a9c5dd','f3faff')
        for y in (66,1284):
            line(c,[(0,y),(2400,y)],'58738c',18)
            for i in range(32):
                x=i*78
                oval(c,x,y+27,65,24,'839fb7',0,.51)
                oval(c,x,y-5,60,35,white,0)
        for x,d in [(185,-1),(2215,1)]:
            box(c,x-62 if d==-1 else x,575,62,200,'92abc3')
            for i in range(11):
                line(c,[(x,575+i*20),(x+d*62,575+i*20)],white,3)
            for i in range(5):
                line(c,[(x+d*15*i,575),(x+d*15*i,775)],white,3)
            line(c,[(x,575),(x,775)],ink,17)
            line(c,[(x,575),(x,775)],white,12)
        return
    net(c,556,878,1288,snow)
    for x in (1936,2189): box(c,x,435,26,286,ink)
    box(c,1862,237,432,245,ink)
    box(c,1878,248,400,218,'262936')
    label(c,'HOME     AWAY',2078,285,37,cream)
    label(c,'0    -    0',2078,351,77,gold)
    if snow: box(c,1858,219,442,32,white)

def field_live(put,t,tod,v,fog=None,clock=None,depth=1,drifts=(),flakes=0,**kw):
    if fog is None: fog=1 if v=='fog' else 0
    def air(c):
        if fog:
            rect(c,0,0,2400,1350,'c5d1d7',.64*fog)
            for i in range(7):
                halo(c,(i*478+55*t)%3270-433,569+105*sin(i),780,204,white,.65*fog)
        if fog:
            box(c,1878,248,400,218,'374453',8,2,.78)
            label(c,'HOME     AWAY',2078,285,37,cream)
            label(c,'0    -    0',2078,351,77,gold)
        if v!='aerial':
            label(c,clock or ('100:00' if v=='fog' else '00:00' if v=='snow' else '34:17'),2078,430,52,white)
    def near(c):
        if fog:
            for i in range(4): halo(c,((i*862-96*t)%3400)-500,1176+93*cos(i),810,185,white,.45*fog)
        for i in range(flakes):
            oval(c,(i*733+t*53)%2400,(i*541+t*(124+i%77))%1350,4+i%4,4+i%4,white,0)
    put(880,air)
    for mark in drifts:
        x,y=marks('lc_field')['stand'][mark] if isinstance(mark,str) else mark
        def bury(c,x=x,y=y):
            h=pitch.ppm(y)*.43*depth
            c.save()
            c.rectangle(x-178,y-h,356,h+40); c.clip()
            if v=='aerial': grad(c,0,0,2400,1350,'a9c5dd','f3faff')
            else:
                grad(c,0,706,2400,644,'b3c9df','f8fdff')
                halo(c,1270,1120,1260,226,white,.71)
            c.restore()
            oval(c,x,y-h+30,213,34,"88a6c7",0,.37)
            oval(c,x,y-h+16,219,35,white,0)
            for a in (-109,102):
                oval(c,x+a,y-h-3,76,27,white,0)
                oval(c,x+a,y-h+7,41,6,"cadcec",0,.73)
        if depth: put(y+2,bury)
    put(1360,near)
actions['lc_field']=field_live

# Special open floor for the sleeping cook. The sack top is at y=639.
_kcam=R.CAMS['lc_kitchen']
R.register('lc_kitchen+sack',_kcam,marks('lc_kitchen')['world'],R.FLOORS['lc_kitchen'],
           seats={'sack':(*_kcam.world(270,930),'right',291/_kcam.ppm(930))},
           framings=dict(high=(738,653,1420),sack=(295,508,744),pot=(900,478,760)))
