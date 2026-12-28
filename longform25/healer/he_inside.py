"""St Wren's interiors. Import before bake, call live(scene) before flush."""
from math import sin, cos
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,poly,grad,line,label,halo,plant,floor_lines,wall_clock
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
white,ink,mint,sea,red='fffaf1','30435b','92d8c9','277f80','e56262'
lens=R.Cam(460,1.86,1200)
moves={}

def register(key,draw,points,views,seats=None,back=970,cam=lens,blocks=(),native=True,**kw):
    R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},
               [R.box_floor(10,cam.yz(1350),cam.yz(back))],blocks,
               {k:(*cam.world(x,y),face,h) for k,(x,y,face,h) in (seats or {}).items()},
               framings=views,**kw)
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    S.stage(key,native=native,info=key)(draw)

def live(s,**params):
    key,tod,variant=SL.parse(s.stage)[:3]
    if key in moves:
        moves[key](s.put,s.u,key,tod,variant,**params)

def shell(c,tod,g=815):
    night=tod=='night'
    grad(c,0,0,2400,g,'425475' if night else 'b5d9d9','839ab6' if night else 'fff8e9')
    rect(c,0,g-255,2400,255,'446780' if night else mint)
    for y in range(g-255,g,85):
        line(c,[(0,y),(2400,y)],white,3,.3)
        for x in range(0,2400,170): line(c,[(x,y),(x,y+85)],white,3,.3)
    for y,h,col in [(g-270,22,sea),(g-246,6,white),(g-26,26,ink),(14,34,sea),(48,9,white)]:
        rect(c,0,y,2400,h,col)
    grad(c,0,g,2400,1350-g,'425674' if night else '96bdc3','758ba4' if night else 'edf5ef')
    floor_lines(c,g,1350,ink,210,rows=(g+56,g+133,g+235,g+375,1330),a=.22)

def window(c,x,y,w,h,tod,moon=False):
    night=tod=='night'
    box(c,x-14,y-14,w+28,h+28,'71969f',9)
    c.save(); c.rectangle(x,y,w,h); c.clip(); c.translate(x,y)
    grad(c,0,0,w,h,*{'night':('202853','7889bd'),'dusk':('b58bb2','ffbf99'),'grey':('85949e','e1eaec')}.get(tod,('65c5ef','fff9e4')))
    if night:
        for i in range(35): oval(c,i*83%w,i*i*23%h,2,2,white,0)
        if moon:
            halo(c,w*.59,h*.28,100,100,'d3edff',.5)
            oval(c,w*.59,h*.28,43,43,'ecf7ff',0)
    else:
        for i in range(8): oval(c,w*.14+i*19,h*.26-12*sin(i),38,15,white,0,.63)
    for i,col in enumerate(('536187','374766') if night else ('749ea7','438883')):
        poly(c,[(0,h)]+[(w*j/12,h*(.52+i*.2+.14*sin(j*.62+i*3))) for j in range(13)]+[(w,h)],col,0)
    for i in range(int(w/41)):
        a=i*42; b=h*.72+17*sin(i)
        rect(c,a,b,32,43,'667391' if night else 'ffecd4')
        poly(c,[(a-5,b),(a+16,b-17),(a+37,b)],ink if night else red,1)
        rect(c,a+9,b+8,7,11,'ffcfac' if night else sea)
    poly(c,[(w*.46,h*.72),(w*.62,h*.82),(w*.28,h),(w*.62,h),(w*.69,h*.82)],'9cd9eb',0)
    line(c,[(w*.25,0),(0,h)],white,31,.12)
    c.restore()
    for a in (x,x+w/2,x+w): box(c,a-6,y,12,h,'e2efee',1,1)
    box(c,x-25,y+h,w+50,18,white,3)

def bed(c,i,t,who,deep,night):
    c.save(); c.translate(0,-deep);
    steel='94aac0'; cloth='88a9c8' if night else 'd7eeed'
    oval(c,0,deep,175,23,ink,0,.27)
    for a in (-116,116):
        line(c,[(a,-90),(a,-16+deep)],steel,17)
        oval(c,a,-16+deep,18,18,ink); oval(c,a,-16+deep,8,8,white)
    box(c,-115,-349,230,210,steel,25)
    box(c,-96,-321,192,101,white,25)
    poly(c,[(-113,-240),(113,-240),(159,-91),(-159,-91)],white)
    if who:
        c.save(); c.rectangle(-140,-460,280,253); c.clip()
        K.draw(c,who,0,-368+K.height(who,1)*.91+sin(t*3+i)*2,t=t,scale=.91,**({} if who=="BEN" else dict(top=('ec9576','97c997','e79eb4')[i%3])))
        c.restore()
    poly(c,[(-114,-218),(114,-218),(157,-88),(-157,-88)],cloth)
    line(c,[(-111,-204),(111,-204)],white,19)
    for a in (-97,-72,72,97): line(c,[(a,-188),(a*1.29,-100)],steel,3)
    if deep:
        poly(c,[(-151,-134),(151,-134),(161,-94+deep),(-161,-94+deep)],cloth)
        for a in (-107,107): line(c,[(a,-131),(a,-95+deep)],steel,4)
    c.restore()
    box(c,-162,-150,324,95,steel,17)
    box(c,-152,-140,304,66,sea,12)
    label(c,str(i+1).zfill(2),0,-105,36,white)
    for a in (-95,95): box(c,a-29,-116,58,14,ink,7,1)

def drape(c,x,y,w,h,t,v):
    line(c,[(x,y),(x+w,y)],ink,10)
    width=w*(.09+.91*v)
    for j in range(13):
        a=x+width*j/13
        line(c,[(a,y),(a,y+24)],white,4)
        b=4*sin(t*2+j)
        box(c,a,y+21,width/13+4,h+b,'62aaab' if j%2 else '91d3ca',5,1)
        rect(c,a,y+68,width/13+4,22,white,.66)

def row(key):
    for i in range(6):
        j=5-i if key.endswith('right') else i
        k=1.48-.17*j if key.endswith(('left','right')) else 1
        x=300+sum(347*(1.48-.17*n) for n in range(j)) if k!=1 else 250+380*i
        yield i,2400-x if key.endswith('right') else x,(1095 if key.endswith("high") else 940 if key.endswith("low") else 620+355*k),k

def ward(L,o):
    c=L.ctx['mid']; tod=o['tod']; night=tod=='night'
    key=L.ward_key
    g=662 if key.endswith("high") else 865 if key.endswith("low") else 815
    shell(c,tod,g)
    for i,x,y,k in row(key):
        c.save(); c.translate(x,y); c.scale(k,k)
        if key.endswith("high"): c.translate(0,-241)
        if key.endswith("low"): c.translate(0,100)
        c.save(); c.rectangle(-166,-890,332,385); c.clip()
        window(c,-x,-870,2400,326,'grey' if o['variant'] in ('grey','rain') else tod,True)
        c.restore()
        for a in (-153,0,153): box(c,a-7,-877,14,340,white,2,2)
        for a in (-883,-545): box(c,-166,a,332,16,white,2,2)
        box(c,-154,-499,308,85,'ccdce1',10)
        box(c,-143,-489,286,19,sea)
        for j,col in enumerate((red,sea,ink)): oval(c,-118+j*32,-442,10,10,col)
        box(c,5,-456,127,23,'ffc4a1' if night else white,6)
        if night: halo(c,66,-439,143,101,'ffb095',.42)
        c.restore()
    if o['variant'] in ('grey','rain'): rect(c,0,0,2400,1350,'485774',.19)

def ward_live(put,t,key,tod,v,patients=0,curtain=0,show=None,cast=None,puppets=False,light=1,**kw):
    if not 0<=patients<=6: raise ValueError('patients 0..6')
    for i,x,y,k in row(key):
        def draw(c,i=i,x=x,y=y,k=k):
            c.save(); c.translate(x,y); c.scale(k,k)
            halo(c,66,-393,188,220,"ffad86" if tod=="night" else "ffffff",light*(.14+.05*sin(2*t+i)))
            if v=='rain':
                for j in range(32):
                    a=-140+j*73%280; b=-867+(j*47+t*470)%296
                    line(c,[(a,b),(a-6,b+22)],white,3,.65)
            who=(cast or {}).get(i+1,K.extra(31+i,'teen') if i<patients else None)
            bed(c,i,t,who,140 if key.endswith("high") else -58 if key.endswith("low") else 0,tod=='night')
            c.restore()
        put(y,draw)
        if i==3 and (curtain or v=='curtain'):
            put(y+8,lambda c,x=x,y=y,k=k:drape(c,x-180*k,y-900*k,360*k,811*k,t,curtain))
    if show or (show is None and v=='show'):
        def theatre(c):
            box(c,775,225,850,765,'813c58',30)
            grad(c,830,300,740,545,'372544','a55764')
            for x in (810,1450): drape(c,x,271,140,430,t,.91+.08*sin(t))
            for j in (-1,1):
                x=1200+136*j+52*sin(t*2+j)
                poly(c,[(1200+j*232,283),(x-145,701),(x+145,701)],"ffcebd",0,.13*light)
                halo(c,x,576,187,197,"ff958a",.32*light)
                if puppets:
                    OB.sock_puppet(c,x,716+14*sin(t*4+j),675,at="grip",d=-j,col=mint if j==1 else "f68870",mouth=.5+.5*sin(12*t+j))
            box(c,778,698,844,295,'b54256',14)
            for x in range(830,1600,92):
                R.star(c,x,855,27,white)
                oval(c,x,262,14,14,'ffdfc8')
                halo(c,x,269,74,85,'ff966b',.44)
        put(1000,theatre)

for suffix in ('','_left','_right','_high','_low'):
    name='he_ward'+suffix
    def paint(L,o,key=name):
        L.ward_key=key
        ward(L,o)
    cam={'_high':R.Cam(60,2.75,1200),'_low':R.Cam(760,1.04,1200)}.get(suffix,lens)
    register(name,paint,dict(left=(440,1190),right=(1960,1190),center=(1180,1210),ivy=(1520,1170)),
             dict(BEDS=(1200,675,2400),ivy=(1390,675,950),show=(1200,615,1350)),
             {'edge'+str(i+1):(x,y-25,'front',.56) for i,x,y,k in row(name)},1120 if suffix=="_high" else 1150 if suffix in ('_left','_right') else 1010,cam)
    moves[name]=ward_live

def chair(c,x,y,cam):
    c.save(); c.translate(x,y); c.scale(cam.ppm(y)/300,cam.ppm(y)/300)
    oval(c,0,0,99,14,ink,0,.26)
    for a in (-61,61): line(c,[(a,0),(a,-260)],ink,13)
    box(c,-83,-302,166,133,sea,24)
    box(c,-88,-138,176,28,mint,11)
    c.restore()

def corridor(L,o):
    c=L.ctx['mid']; tod=o['tod']; shell(c,tod,900)
    # left snack machine
    box(c,55,250,432,678,'ab414d',28)
    box(c,68,255,396,643,red,24)
    box(c,94,298,272,403,ink,9)
    for j in range(4):
        for i in range(4):
            x=113+i*61; y=330+94*j
            box(c,x,y,37,66,(mint,'ffa96d','da7895',white)[(i+j)%4],9)
            rect(c,x,y+17,37,21,sea)
            oval(c,x+18,y+27,7,7,white,1)
        box(c,99,y+67,261,10,'abd3d8',2)
    line(c,[(272,306),(106,633)],white,42,.13)
    box(c,383,406,65,160,ink,7)
    for j in range(4):
        for i in range(3): oval(c,397+17*i,482+21*j,6,6,white,1)
    box(c,115,756,245,90,ink,16)
    box(c,126,764,223,47,'624159',8)
    # elevator and linen cupboard
    for x,w,title,col in [(759,580,'LIFT','93b2bf'),(1650,520,'LINEN','ba8364')]:
        box(c,x-22,213,w+44,705,col,9)
        box(c,x,245,w,655,ink,4)
        box(c,x+138,120,w-276,74,sea,12)
        label(c,title,x+w/2,160,41,white)
        if x==759:
            grad(c,x+12,258,w-24,630,'74929f','dce7df')
            box(c,x+31,290,w-62,20,white)
            box(c,x+21,611,w-42,23,sea)
        else:
            for j in range(3):
                for i in range(2):
                    box(c,x+24+i*223,269+36*j,207,37,white if j%2 else mint,17)
            box(c,x,375,w,19,'d59573')
            box(c,x+8,749,w-16,128,'936958')
    box(c,1396,535,85,174,ink)
    for y in (582,664): oval(c,1438,y,24,24,white)
    wall_clock(c,604,352,77)
    plant(c,2303,919,1.27)
    chair(c,607,948,L.corr_cam)

def doors(put,t,key,tod,v,lift=0,cupboard=0,cart=None,full=1,parrot=False,**kw):
    def draw(c):
        for x,w,f,col in [(759,580,lift,'accad1'),(1650,520,cupboard,'e9bb92')]:
            a=(1-f)*w/2
            for j in (x,x+w-a):
                if a>1:
                    box(c,j,245,a,655,col,3)
                    rect(c,j+3,250,a*.14,645,white,.25)
                    if x==1650 and a>52: box(c,j+(a-41 if j==x else 16),539,23,119,ink)
        box(c,389,419,53,43,mint if sin(t*4)>0 else white)
        oval(c,1438,582,16,16,mint if lift else red)
    put(927,draw)
    if parrot: put(928,lambda c:OB.parrot(c,277,251,361,at='feet',t=t,mouth=.5+.5*sin(10*t)))
    if cart is not None:
        put(1220,lambda c:OB.laundry_cart(c,cart,1220,SL.ppm(key,1220),full=full,roll=cart/24))

low=R.Cam(630,.96,1200)
for name,cam in [('he_corridor',R.Cam(400,1.65,1200)),('he_corridor_low',low)]:
    def hall(L,o,cam=cam):
        L.corr_cam=cam
        corridor(L,o)
    register(name,hall,dict(left=(481,1120),right=(1560,1110),center=(1030,1140),vend=(284,1030),lift=(1048,890),linen=(1910,897)),
             dict(lift=(1050,610,1310),linen=(1885,610,1100),vend=(380,628,1150)),
             dict(wait=(607,948,'front',.46),shelf=(1910,897,'front',148/cam.ppm(897))),880,cam)
    moves[name]=doors

steps=[(580+i*148,696+i*53) for i in range(9)]
def stairs(L,o):
    c=L.ctx['mid']; shell(c,o['tod'],1040)
    for x in (140,903,1680):
        c.save(); c.rectangle(x-12,138,559,383); c.clip()
        window(c,0,151,2400,348,o['tod'],True); c.restore()
        for a in (x,x+535): box(c,a-10,141,20,369,white,3)
    for j,(x,y) in enumerate(steps):
        rect(c,x-74 if j else 0,y,148 if j else x+74,1190-y,'83b6b5')
        box(c,x-74 if j else -4,y,148 if j else x+78,23,white,3)
        line(c,[(x+73,y+23),(x+73,y+54)],ink,3)
    box(c,1838,1120,570,70,mint)
    plant(c,2160,1120,1.8)

def rail(put,t,key,tod,v,rail=True,**kw):
    def front(c):
        for x,y in steps[1::2]: line(c,[(x,y+38),(x,y-208)],ink,16)
        line(c,[(504,460),(1844,940)],ink,31)
        line(c,[(504,455),(1844,935)],mint,15)
    if rail: put(1196,front)

register('he_corridor_stairs',stairs,dict(left=(394,696),center=steps[4],right=(1902,1120),**{'step'+str(i):p for i,p in enumerate(steps)}),
         dict(rail=(1180,655,1630)),back=680,cam=R.Cam(-2600,10.4,1200))
moves['he_corridor_stairs']=rail

def desk(L,o):
    c=L.ctx['mid']; shell(c,o['tod'],900)
    window(c,87,160,604,386,o['tod'],True)
    box(c,817,148,951,272,sea,24)
    label(c,"ST. WREN'S",1290,261,103,white)
    label(c,'RECEPTION',1290,359,42,mint)
    wall_clock(c,2050,296,112)
    plant(c,2220,959,2)
    chair(c,1285,972,lens)
    c=L.front(1085)
    box(c,808,747,1180,342,sea,32)
    for x in range(854,1980,62): rect(c,x,791,16,273,mint,.32)
    box(c,766,716,1267,67,white,21)
    box(c,1510,691,183,25,ink)
    box(c,1577,610,47,100,ink)
    box(c,1437,485,324,166,ink,14)
    oval(c,1600,559,21,21,white)
    for j in range(5): box(c,867+j*7,698-j*18,165,17,white if j%2 else red,3)
register('he_corridor_desk',desk,dict(left=(508,1150),right=(1285,975),center=(989,1170)),
         dict(counter=(1220,700,1650)),dict(reception=(1285,972,'front',.46)),935)

# Preserve the library room's world coordinates and its depth-sorted near rail.
import sets_venue as venue
def room(L,o):
    venue._hospital(L,o)
    L.post.append(lambda layer:window(layer.ctx['far'],1258,444,329,242,o['tod'],True))
    L.front(1062).set_source_surface(L.movable['quilt'],0,0)
    L.front(1062).paint()
    L.off.add('quilt')

def bedside(put,t,key,tod,v,patient=None,awake=False,pulse=72,**kw):
    if patient:
        def rest(c):
            c.save(); c.translate(980,891); c.rotate(.28)
            M.draw(c,'lie' if awake else 'sleep',patient,x=0,floor=0,seat=(0,0),t=t,scale=1.23)
            c.restore()
        put(1046,rest)
    def monitor(c):
        x,y,w,h=marks(key)['rects']['monitor']
        rect(c,x+2,y+2,w-4,h-4,'10242c')
        pts=[]
        for j in range(81):
            a=(j/40-t*pulse/60)%1
            pts.append((x+6+j,y+33+(-20 if a<.04 else 10 if a<.09 else -4 if a<.19 else 0)))
        line(c,pts,'60f894',3)
        line(c,[(x+6+j,y+65+5*sin(j*.18-t*4)) for j in range(81)],mint,3)
        label(c,str(round(pulse)),x+106,y+30,22,'60f894')
        label(c,'98',x+106,y+65,20,mint)
    put(913,monitor)

source='hospital_room'
R.register('he_room',venue.HP,marks(source)['world'],R.FLOORS[source],R.BLOCKS[source],
           {k:(*p,marks(source)['seat_face'][k],marks(source)['seat_h'][k]) for k,p in marks(source)['seat_world'].items()},
           framings=dict(R.FRAMES[source],valley=(1430,567,804)),lying=marks(source)['lying'],rects=marks(source)['rects'])
R.ENGINE_SETS.add('he_room')
R.MODULE['he_room']=__file__
S.stage('he_room',native=True)(room)
moves['he_room']=bedside

def foot_view(L,o):
    c=L.ctx['mid']; shell(c,o['tod'],692)
    window(c,677,65,1120,435,o['tod'],True)
    chair(c,1824,977,high)
    plant(c,2169,813,1.48)
    wall_clock(c,358,294,118)
    box(c,632,536,1094,77,white)
    for j,col in enumerate((red,sea,ink)): oval(c,705+j*52,574,17,17,col)

def single(put,t,key,tod,v,patient=None,curtain=.12,**kw):
    def draw(c):
        c.save(); c.translate(1180,1150); c.scale(1.45,1.45)
        bed(c,0,t,patient,123,tod=='night'); c.restore()
    put(1150,draw)
    put(1160,lambda c:drape(c,534,37,1070,974,t,curtain))
high=R.Cam(90,2.62,1200)
register('he_room_high',foot_view,dict(left=(338,1120),right=(1980,1200),center=(797,1210)),
         dict(pillow=(1180,648,1050)),dict(chair=(1824,977,'front',.46)),940,high)
moves['he_room_high']=single

def kitchen(L,o):
    c=L.ctx['mid']; shell(c,o['tod'],917)
    window(c,108,157,550,400,o['tod'],True)
    box(c,773,128,1531,659,'b36e56',30)
    grad(c,799,150,1478,582,'466374','d9e6de')
    for x in range(808,2277,102):
        line(c,[(x,154),(x,706)],white,3,.27)
    for y in range(158,717,83):
        line(c,[(802,y),(2275,y)],white,3,.27)
    for x in (923,1970):
        for i in range(3):
            box(c,x+84*i,231,70,93,(mint,red,'e6ab7f')[i],11)
            box(c,x+84*i,225,70,16,white,4)
            rect(c,x+6+84*i,260,58,31,white)
        box(c,x-42,324,317,18,ink)
    box(c,1293,183,522,99,ink,14)
    label(c,'SOUP OF THE DAY',1554,232,43,white)
    chair(c,370,1075,L.kcam)
    c=L.front(1004)
    box(c,761,710,1557,290,sea,27)
    for j in range(10):
        box(c,802+j*147,772,135,200,mint,7,1)
    box(c,708,684,1653,75,'d99e76',15)
    box(c,703,675,1663,38,'fff2d8',9)
    for i in range(6):
        OB.bowl(c,2045,675-18*i,353,at='base')
    c=L.front(1170)
    for x in (132,632): box(c,x,851,46,314,ink)
    box(c,34,800,724,71,'b37054',26)
    box(c,27,781,738,59,'ffcf99',22)
    OB.bowl(c,468,789,468,at='base')

def soup(put,t,key,tod,v,prize=None,pot=True,steam=1,peek=False,**kw):
    def serve(c):
        if pot:
            OB.soup_pot(c,1185,677,614,t=t)
            if peek: soup_peek(c,t)
            FX.steam(c,1185,428,t,196,width=.95,k=steam)
        if prize or (prize is None and v=='prize'):
            OB.gold_ladle(c,1791,675,480)
    put(1006,serve)

for name,cam in [('he_canteen',R.Cam(395,1.72,1200)),('he_canteen_low',low)]:
    def hatch(L,o,cam=cam):
        L.kcam=cam
        kitchen(L,o)
    register(name,hatch,dict(left=(855,1190),right=(1524,927),center=(1420,1174),cook=(1510,945),queue=(2103,1186)),
             dict(pot=(1190,525,1050),prize=(1791,537,870),bowl=(422,732,822)),dict(diner=(370,1075,'front',.46)),910,cam)
    moves[name]=soup

def soup_peek(c,t):
    # Two peas spy on the diners, then dive into the stock.
    v=max(0,min(1,2*sin(t*2)))
    c.save(); c.rectangle(1075,290,216,134); c.clip()
    for x in (1141,1228):
        y=474-84*v
        oval(c,x,y,44,43,'86bc4a')
        oval(c,x,y,31,33,white)
        oval(c,x+14*sin(3*t),y+7,14,19,ink)
        oval(c,x+14*sin(3*t)+5,y,5,5,white,0)
    c.restore()

# Restrict walking to the aisle and recesses. Furniture with a front is
# repainted by Scene.flush. Step polygons follow the actual tread heights.
def zones(key,*areas):
    cam=R.CAMS[key]
    polys=[[(x,y),(r,y),(r,b),(x,b)] for x,y,r,b in areas]
    R.FLOORS[key]=[[cam.world(*pt) for pt in p] for p in polys]
    S.WALK[key]['floor']=polys

for key in ('he_corridor','he_corridor_low'):
    zones(key,(0,965,2400,1350),(765,881,1332,976),(1655,881,2163,976))
zones('he_corridor_stairs',(0,680,506,734),(1838,1104,2400,1165),
      *((x-74,y-17,x+74,y+38) for x,y in steps))
zones('he_corridor_desk',(0,1090,2400,1350),(0,935,745,1100),(815,935,1960,995))
zones('he_room_high',(0,1160,2400,1350),(0,940,901,1170),(1470,940,2400,1170))
for key in ('he_canteen','he_canteen_low'):
    zones(key,(0,1171,2400,1350),(778,1010,2400,1180),(813,911,2240,969))
