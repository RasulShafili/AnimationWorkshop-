"""Bellwater sets. Register on import, queue live(scene) once. Units are plate pixels."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import SL,K,M,A,OB
import la_nature as N
import la_props as P
from la_core import box,rect,line,poly,halo,oval,grad,label,plant,house_row,tree_round,floor_lines
R,S=SL.R,SL.S
marks,walk,camera,bake,views=SL.marks,SL.walk,SL.camera,SL.bake,SL.framings
ink,cream,gold,berry,green='32334d','fff3d5','ffc553','b74657','157174'
sets=tuple('ts_'+n for n in 'fair stage home lake park stairs'.split())
actions={}
cam=R.Cam(405,2.55,1120)

def layout(key,points,zones,seats=None,lens=cam,**angles):
    floors=[[lens.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
    chairs={k:(*lens.world(x,y),'front',.30) for k,(x,y) in (seats or {}).items()}
    R.register(key,lens,{k:lens.world(*v) for k,v in points.items()},floors,[],chairs,
               framings=dict(low=(1200,909,1500),**angles))

def register(name):
    key='ts_'+name
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    return S.stage(key,native=True,info='Bellwater '+name)

def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    if key in actions: actions[key](s.put,s.u if t is None else t,tod,v,**opts)

def patch(c,p,col,a=1):
    poly(c,p,col,0,a,False)

def dot(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)

def tint(c,tod):
    if tod in ('night','storm','dusk','sunrise'):
        rect(c,0,0,2400,1350,*dict(night=('101743',.49),storm=('48476a',.34),dusk=('fa7446',.15),sunrise=('ffbeda',.09))[tod])

def string_lights(c,t,n,y,level,sag=0):
    pts=[(i*2400/n,y+sag*abs(sin(2*pi*i/n))) for i in range(n+1)]
    line(c,pts,ink,6)
    for i,(x,b) in enumerate(pts):
        box(c,x-8,b,16,23,ink,4)
        lit=min(1,max(0,level*(n+1)-i))
        dot(c,x,b+30,14,cream if lit else '867988')
        if lit:halo(c,x,b+30,73,73,'ffbf43',lit*(.72+.13*sin(4*t+i)))

layout('ts_fair',dict(hero=(952,1130),friend=(1448,1130),center=(1200,1240),gate=(1200,937),swing=(451,1100),floss=(2040,1090)),
       [(50,1050,2350,1320),(750,910,1670,1070)],dict(chair=(191,1220)),
       match=(1200,864,1320),swings=(478,766,1210),prize=(1915,755,1230))
@register('fair')
def fair(L,o):
    c,tod=L.ctx['mid'],o['tod']
    N.asky(c,tod,880,sun=(1550,241,64))
    house_row(c,872,Random(33),lit=.9)
    grad(c,0,866,2400,484,'df9468','ffdc9c')
    for x in (777,1623):
        box(c,x-38,312,76,590,berry)
        for y in range(420,905,89):box(c,x-42,y,84,30,cream)
    box(c,673,247,1054,166,green,77,9)
    box(c,693,266,1014,127,berry,54,4)
    label(c,'BELLWATER FAIR',1200,362,94,cream)
    for x,name,col in [(12,'LEMONADE',berry),(1710,'CANDYFLOSS',green)]:
        box(c,x+18,453,640,471,'784455')
        for j in range(8):
            a=x+80+80*j
            tone=cream if j%2 else col
            box(c,a-56,661,80,267,tone,1)
            poly(c,[(x+328,193),(a-69,448),(a+12,448)],tone)
            box(c,a-69,439,81,86,tone,31)
            dot(c,a-27,616,36,gold if x<100 else ink)
            dot(c,a-35,606,9,cream)
        box(c,x+14,636,640,45,'e59147')
        box(c,x+79,305,504,101,col)
        label(c,name,x+331,376,52,cream)
    r=Random(12)
    for _ in range(135):
        x,y=r.randrange(2400),r.randrange(946,1350)
        line(c,[(x,y),(x+10,y-4)],r.choice([berry,green,cream,gold]),6)
    for i in range(21):
        x=i*120
        y=36+93*sin(i*pi/20)
        line(c,[(x,y),(x+120,36+93*sin((i+1)*pi/20))],ink,5)
        poly(c,[(x,y),(x+88,y+6),(x+46,y+97)],[gold,berry,green,cream][i%4])

    tint(c,tod)

def midway(put,t,tod,v,swing=.24,bulbs=None,table=None,floss=1):
    closed=v=='closing'
    level=(.28 if closed else 1) if bulbs is None else bulbs
    def ride(c):
        string_lights(c,t,32,140,level,60)
        for x in (292,686):
            line(c,[(x-41,1010),(x,452),(x+97,1010)],ink,22)
        line(c,[(223,452),(749,452)],gold,24)
        for x in (395,562):
            a=swing*sin(2*t+x)
            c.save(); c.translate(x,452); c.rotate(a)
            for dx in (-54,54):line(c,[(dx,0),(dx,447)],ink,6)
            box(c,-68,438,136,24,berry)
            c.restore()
        if floss:
            for i in range(13):
                x=1760+i*45
                y=936-67*floss*(1+sin(i*7))
                dot(c,x,901,78,"f294ba"); dot(c,x,y,80,'ef88b3'); dot(c,x-8,y-15,63,'ffc5d9')
            box(c,1710,944,630,106,green,32)
            box(c,1690,921,673,39,cream)
    put(20,ride)
    def seat(c):
        with cam.on():P.chair(c,*cam.world(191,1220),col=berry,wd=.55)
    put(1210,seat)
    def desk(c):
        for x in (1032,1368):
            box(c,x-21,900,42,264,'914333')
            box(c,x-36,1143,72,24,ink)
        box(c,941,884,518,54,'ca593b')
        box(c,928,862,544,41,gold)
        for x in (1060,1340):box(c,x-61,844,122,24,green)
    if (not closed if table is None else table):put(1165,desk)
actions['ts_fair']=midway

# Front of house. Both shows share all forty seat positions and lens.
ROWS={}
for r,y in enumerate((1160,1004,898,819,761)):
    for j in range(8):
        ROWS['front' if (r,j)==(0,3) else f'r{r}c{j}']=(round(1200+(j-3.5)*278*(y-405)/755),y)
for v in ('','show','dark','gold','audience','full','emptyhall','final'):
    reverse=v in ('audience','full','emptyhall','final')
    if reverse:
        layout('ts_stage+'+v,dict(hero=(1061,1280),friend=(1550,1280),center=(1061,1280)),
               [(80,1230,2320,1340)],ROWS,seat=(1061,868,905),row=(1200,940,1920),
               medium=(1061,909,1360),close=(1061,849,610))
    else:
        layout('ts_stage'+('+'+v if v else ''),dict(hero=(935,975),center=(1200,975),friend=(1465,975)),
               [(430,879,1970,1023)],mic=(1200,765,984),high=(1200,481,1620))

def festival(v):return v in ('gold','final')
def audience(v):return v in ('audience','full','emptyhall','final')
def dark(v):return v in ('dark','emptyhall')

@register('stage')
def theatre(L,o):
    c,v=L.ctx['mid'],o['variant']
    warm=festival(v) or o['tod']=='day'
    grad(c,0,0,2400,925,'b34348' if warm else '302443','ee9554' if warm else '754868')
    for x in range(0,2500,120):
        rect(c,x,0,25,925,'180f35',.21)
    y=655 if audience(v) else 852
    grad(c,0,y,2400,1350-y,'945353','f7b961' if warm else 'c68267')
    floor_lines(c,y,1350,'743548')
    if audience(v):
        for x in (100,1970):
            box(c,x,201,330,495,ink)
            for i in (0,1):
                box(c,x+12+i*154,223,152,457,'884243')
                box(c,x+36+i*154,256,101,197,'fec674' if warm else '80597e')
                dot(c,x+133+i*42,516,9,gold)
            label(c,'EXIT',x+165,278,45,cream)
        if v=='final':
            # Standing gallery on rising tiers, 13 rows of twenty behind the forty chairs.
            for r in reversed(range(13)):
                for j in range(20):
                    x=1200+(j-9.5)*(113-r*1.8)+(r%2-.5)*43
                    M.draw(c,'idle',K.extra(800+r*20+j),x,725-28*r,.2,1 if j<10 else -1,.51-r*.011)
    else:
        for i in range(21):
            x=670+i*53
            line(c,[(1200,813),(x,200)],gold,6,.13)
        for x in (253,2147):
            box(c,x-78,180,156,790,'733743')
            for b in range(262,914,138):dot(c,x,b,26,gold)
        box(c,0,1029,2400,181,'773749')
        box(c,0,1020,2400,47,gold)
        for j,x in enumerate(range(150,2400,300)):
            if v in ('show','gold') and (v=='gold' or j!=2):
                who='BEN' if j==4 else K.extra(537-j)
                K.draw(c,who,x,1109+K.height(who,1.04)*.85,dict(motion_yaw=0),.5,1.04,view='back')
            box(c,x-113,1165,226,243,ink,41)
            box(c,x-95,1180,190,126,'84374c',34)
    if dark(v):rect(c,0,0,2400,1350,'0f183a',.68)

def show(put,t,tod,v,bulbs=None,curtain=0,crowd=None,reserve=('front',),applause=0):
    level=(0 if dark(v) else 1) if bulbs is None else bulbs
    def lights(c):
        if not audience(v):
            halo(c,1200,805,840,740,'ffcc79',.38*level)
            oval(c,1200,947,673,78,cream,0,.34*level,False)
            for d in (-1,1):
                c.save(); c.translate(1200+d*1200,-curtain*1150); c.scale(-d,1)
                for j in range(5):
                    x=j*85+9*sin(t*2+j)
                    box(c,x-35,-56,137,1070-22*j,'992137' if level else '452546',55)
                    box(c,x-14,-68,73,1052-22*j,'df4048' if level else '593459',35,0)
                box(c,-33,632,485,43,gold if level else ink)
                c.restore()
        string_lights(c,t,24,48,level,108)
    put(15,lights)
    if not audience(v):return
    total=(30 if v=='full' else 39 if v=='final' else 0) if crowd is None else int(crowd)
    pool=[k for k in ROWS if k not in reserve]
    Random(17).shuffle(pool)
    for i,(name,(x,y)) in enumerate(ROWS.items()):
        def chair(c,x=x,y=y):
            with cam.on():P.chair(c,*cam.world(x,y),col='66374e' if dark(v) else 'cb4854',wd=.68,leg_col=ink)
        put(y-5,chair)
        if name in pool[:total]:
            who=K.extra(530+i)
            pos=A.on_seat(SL,'ts_stage+'+v,name,who,1 if x<1200 else -1)
            def sitter(c,who=who,pos=pos,i=i):
                beat=t+i*.47
                over={}
                if applause:
                    hands=M.clap(beat,pos["d"],who)["reach"]
                    over=dict(reach={k:(x,y+.16) for k,(x,y) in hands.items()},emo="happy")
                M.draw(c,"sofa",who,t=beat,over=over,**pos)
            put(A.seat_y(who,pos),sitter)
actions['ts_stage']=show

ROOMS=dict(hall='upstairs_hall',ben='bedroom',kitchen='kitchen')
for v,src in [('', 'kitchen'),*ROOMS.items()]:
    dst='ts_home'+('+'+v if v else '')
    for table in (S.WALK,R.CAMS,R.FLOORS,R.BLOCKS):
        table[dst]=table[src]
    m=S.MARKS[dst]=S.MARKS[src].copy()
    for field in ('stand','hs','world','ppm'):
        m[field]=m[field].copy()
        a,b={'bedroom':('center','right'),'upstairs_hall':('ben','rosie'),'kitchen':('sink','stove')}[src]
        m[field].update(hero=m[field][a],friend=m[field][b])
    R.FRAMES[dst]=dict(R.FRAMES[src],low=(1200,925,1500))
    if src=='kitchen':R.FRAMES[dst].update(fridge=(1680,793,1040))
layout('ts_home+garden',dict(hero=(900,1130),friend=(1510,1130),center=(1200,1130)),[(100,951,2300,1320)],dict(chair=(390,1080)))
@register('home')
def home(L,o):
    v=o['variant'] or 'kitchen'
    c,tod=L.ctx['mid'],o['tod']
    if v!='garden':
        S.DRAW[ROOMS[v]](L,dict(o,variant=''))
        if v=='kitchen':
            rect(c,0,0,2400,1350,'ffb527',.105)
        return
    N.asky(c,tod,800,sun=(1660,234,83))
    house_row(c,802,Random(77),hmin=260,hmax=412,lit=.8)
    grad(c,0,770,2400,580,'65ac58','c4d867')
    tree_round(c,312,798,2.23,8)
    tree_round(c,2130,800,1.94,6)
    for x in range(-10,2450,69):
        poly(c,[(x,905),(x,686),(x+32,654),(x+64,686),(x+64,905)],cream)
    box(c,-10,750,2450,39,'d49c65')
    for i in range(10):N.bush(c,255*i,917,2,132,i,flowers=[cream,gold,berry])
    N.grass_tufts(c,0,2400,943,1340,115)
    with cam.on():P.chair(c,*cam.world(390,1080),col=berry,wd=.6)
    tint(c,tod)

def indoors(put,t,tod,v,lamp=1,door=True,wind=1):
    def wash(c):
        if v in ('','kitchen'):
            box(c,1934,538,101,30,berry,2)
            label(c,'JULY',1984,560,19,cream)
            if door:
                from ts_things import fridge
                fridge(c,1693,775,.98)
            else:
                box(c,1671,561,193,407,'568190')
                for j in range(5):
                    for i in range(4):
                        x,y=1685+i*42,628+j*80
                        box(c,x,y-43,29,43,[cream,berry,gold,green][(i+j)%4])
                        box(c,x+1,y-48,27,10,cream)
                    box(c,1674,y,186,10,'baf6fa')
        if v=='ben':
            c.save(); c.translate(-35,-111)
            line(c,[(2072,946),(2072,817)],ink,12)
            box(c,2022,935,100,16,berry)
            poly(c,[(2016,760),(2128,760),(2160,858),(1984,858)],cream if lamp else berry)
            c.restore()
        if v=='garden':
            if tod=='night':
                line(c,[(616,901),(616,449)],ink,20)
                box(c,563,433,106,142,cream)
                poly(c,[(536,449),(616,374),(696,449)],green)
                halo(c,616,537,552,590,gold,.65*lamp)
            for i in range(12):
                x=(213*i+wind*t*61)%2450
                oval(c,x,750+16*i+33*sin(2*t+i),10,4,cream,0,.8,False)
        elif tod=='night':
            rect(c,0,0,2400,1350,'101344',.39)
            halo(c,2037 if v=='ben' else 1174,704 if v=='ben' else 827,555,474,'ffb44b',lamp*(.59+.025*sin(3*t)))
        else:halo(c,879,530,586,530,'fff0aa',lamp*(.17+.025*sin(t)))
    put(8,wash)
actions['ts_home']=indoors

layout('ts_lake',dict(hero=(525,1110),friend=(997,1110),center=(768,1110),edge=(1280,1090),van=(705,1030)),
       [(40,966,1360,1210)],dict(chair=(212,1235)),water=(1840,967,1120),edge=(1330,897,1440))
@register('lake')
def lake(L,o):
    c,tod=L.ctx['mid'],o['tod']
    N.asky(c,tod,592,sun=(1760,341,79))
    for j,col in enumerate(('83779d','486c86','376470')):
        patch(c,[(0,655)]+[(i*120,437+55*j+61*sin(i*.61+j)+26*sin(i*2)) for i in range(21)]+[(2400,655)],col)
    house_row(c,598,Random(72),hmin=38,hmax=87,lit=.9)
    N.sea(c,595,1350,tod,sun_x=1750)
    for x,y in [(123,920),(1310,928),(1280,1214),(178,1221)]:
        box(c,x-36,y-30,72,243,'714747')
    box(c,-60,1120,1460,160,'864f43')
    for i in range(14):
        x=i*100
        poly(c,[(x+53,927),(x+155,927),(x+100,1214),(x,1214)],'db935e' if i%2 else 'f0b570')
        for y in (957,1185):dot(c,x+47+(1214-y)*.19,y,6,ink)
    patch(c,[(0,890),(600,923),(660,1215),(540,1350),(0,1350)],'777883')
    for i in (0,268):box(c,i,1030,159,14,cream)
    lake_grade(c,tod)
def lake_grade(c,tod):
    if tod=='dusk':rect(c,0,0,2400,1350,'354799',.34)
    else:tint(c,tod)
def waterfront(put,t,tod,v,wave=1,van=None,sink=0,roll=0,wet=0,waterline=None):
    def ripple(c):
        for i in range(45):
            x=(i*311)%2400+wave*34*sin(t+i)
            y=640+(i*79)%656
            if y>880 and x<1440:continue
            line(c,[(x,y),(x+65+24*sin(i+2*t),y)],cream,4,.5)
    put(8,ripple)
    def seat(c):
        with cam.on():P.chair(c,*cam.world(212,1235),col=green,wd=.58)
    put(1230,seat)
    if van is not None:
        from ts_things import van as bell
        x,y=van
        def vehicle(c):
            c.save()
            if sink or waterline is not None:
                # Behind the pier as the van goes under. Match the planks' sloping end.
                c.move_to(0,0)
                for pt in [(2400,0),(2400,1350),(1400,1350),(1400,1214),(1455,927),(0,927)]:c.line_to(*pt)
                c.close_path(); c.clip()
            bell(c,x,y,SL.ppm('ts_lake',1030)/K.PPM,roll=roll,sink=sink,wet=wet)
            c.restore()
        put(1030,vehicle)
    if waterline is not None:
        def mask(c):
            c.save(); c.rectangle(1400,waterline,1000,1350-waterline); c.clip()
            c.move_to(1455,927); c.line_to(2400,927); c.line_to(2400,1350)
            c.line_to(1400,1350); c.line_to(1400,1214); c.close_path(); c.clip()
            N.sea(c,595,1350,tod,sun_x=1750)
            lake_grade(c,tod); ripple(c); c.restore()
            line(c,[(1454,waterline),(2400,waterline)],cream,6,.7)
        put(1032,mask)
actions['ts_lake']=waterfront

layout('ts_park',dict(hero=(756,1160),friend=(1596,1160),center=(1200,1160),truck=(1250,986),run=(2210,1160)),
       [(30,933,2370,1200)],dict(chair=(175,875)),high=(1200,500,1730),ditch=(1500,815,1450))
@register('park')
def park(L,o):
    c,tod,v=L.ctx['mid'],o['tod'],o['variant']
    N.asky(c,tod,820,sun=(1620,192,61))
    if v=='forest':
        N.canopy(c,0,2400,822,408,seed=7)
    else:house_row(c,810,Random(82))
    grad(c,0,794,2400,556,'69b751','bed65a')
    for i in range(12):
        if v=='forest' or i not in (4,5,6,7):
            tree_round(c,i*226,784,1.54+.54*sin(3*i),3+i)
    for i in range(12):N.bush(c,i*215,837,2,112,i)
    N.grass_tufts(c,0,2400,847,1320,220)
    grad(c,0,909,2400,308,'64667a','969198')
    for y in (931,1191):rect(c,0,y,2400,10,cream)
    for x in range(0,2450,334):rect(c,x,1059,166,12,cream,.86)
    with cam.on():P.chair(c,*cam.world(175,875),col=berry,wd=.55)
    if v=='ditch':
        patch(c,[(656,847),(1030,789),(1733,784),(2320,843),(2080,996),(1078,995)],'8b553f')
        patch(c,[(838,871),(1100,843),(1810,836),(2160,886),(2000,969),(1110,981)],'533e48')
        for i in range(15):
            N.rock(c,876+i*94,850+32*sin(i*2),74,59,seed=i)
    if v=='forest':rect(c,0,0,2400,1350,'0b947d',.12)
    if v=='ditch':rect(c,0,0,2400,1350,'ffbf39',.19)
    tint(c,tod)
def roadside(put,t,tod,v,truck=None,lift=0,wind=1,car=False):
    if v=='ditch':
        if car:
            put(980,lambda c:OB.car(c,1500,963,cam.ppm(986),rot=.087,colour='red'))
        def bank(c):
            patch(c,[(901,911),(1290,935),(1720,925),(2160,910),(2100,1018),(1020,1018)],'92b54c')
            N.grass_tufts(c,1060,2080,933,994,116)
        put(994,bank)
    if (v=='truck' if truck is None else truck):
        from ts_things import pickup
        k=cam.ppm(986)/K.PPM
        put(986,lambda c:pickup(c,1250,986-107*k-lift,k))
    def leaves(c):
        for i in range(22):
            x=(299*i+t*95*wind)%2430
            y=239+(i*37)%655+25*sin(i+3*t)
            oval(c,x,y,11,5,gold if i%2 else 'bae04a',0,.82,False)
    put(20,leaves)
actions['ts_park']=roadside

def step(i):return 91+82*i,1270-44*i
layout('ts_stairs',dict(hero=(1126,830),friend=(1480,830),center=(1290,830),
       **{'step'+str(i):step(i) for i in range(11)}),
       [(860,775,2350,891)]+[(step(i)[0]-40,step(i)[1]-25,step(i)[0]+40,step(i)[1]+25) for i in range(11)],
       dict(chair=(2240,830)),lens=R.Cam(-2000,11.5,1120),landing=(1550,623,1650),high=(980,530,1600))
@register('stairs')
def stairs(L,o):
    c,tod=L.ctx['mid'],o['tod']
    grad(c,0,0,2400,1350,'f5c78d','fff2cd')
    rect(c,0,502,2400,848,'5fa29b')
    box(c,0,502,2400,33,cream)
    for x in (115,534):
        box(c,x,63,334,572,cream)
        c.save(); c.rectangle(x+21,82,292,527); c.clip()
        N.asky(c,tod,485,sun=(350,172,58))
        house_row(c,620,Random(x),x0=x-92,x1=x+399,hmin=180,hmax=322)
        c.restore()
        for y in (230,443):box(c,x+18,y,298,19,cream)
        box(c,x+159,80,18,533,cream)
        box(c,x-19,622,372,37,'b06543')
    box(c,1575,181,380,579,cream)
    box(c,1600,203,330,559,'b35947')
    for y in (236,507):box(c,1634,y,261,216,'c6694b')
    dot(c,1880,490,18,gold)
    box(c,1240,183,184,177,green)
    label(c,'2',1332,324,147,cream)
    box(c,870,758,1560,659,'e4ab70')
    box(c,870,889,1560,526,'37837e')
    for i in range(11):
        x,y=step(i)
        box(c,x-41,y-58,85,660,'37837e',0)
        box(c,x-41,y-58,83,111,'e4ab70',0)
        box(c,x-47,y+46,94,21,'a04f3b',2)
        if i%2==0:line(c,[(x-24,y-61),(x-24,y-268)],ink,12)
    line(c,[(64,1000),(892,556)],'9b4935',26)
    box(c,862,875,1570,24,'a04f3b')
    plant(c,2070,817,1.25)
    # Long lens keeps the risers at a constant scale. Draw the chair in elevation.
    for x in (2188,2292):
        box(c,x-6,687,12,143,ink,2)
    box(c,2174,627,132,88,berry,15)
    box(c,2165,743,150,21,berry,6)
    for i in range(11):
        x,y=step(i)
        box(c,x-40,y+95,83,621,'307471',1,0)
    for x in range(955,2400,254):
        box(c,x,972,203,341,'327676',11,4)
    line(c,[(0,1461),(942,957),(2400,957)],'ecbb78',14)
    tint(c,tod)
def landing(put,t,tod,v,piano=None,x=1740,y=837,open_=0):
    put(4,lambda c:halo(c,540,396,730,699,'fff1ae',.31+.05*sin(t*2)))
    if (v=='piano' if piano is None else piano):
        put(y,lambda c:OB.piano(c,x,y,SL.ppm('ts_stairs',y),open_=open_))
actions['ts_stairs']=landing
