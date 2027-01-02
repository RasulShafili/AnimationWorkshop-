"""Enemy King river valley. Marks in plate pixels. See PLACES_B.md."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,line,oval,poly,grad,halo,label,shadow,tree_round,hexmix,plant
from ek_things import at
import cairo
import ek_things as T
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,wood,cream,gold,red='392638','844437','fff2cc','ffbe4b','bd3537'
sets,views,points,chairs={},{},{},{}
def sat(x):return min(1,max(0,x))
def reg(ns,name,fn,extra,frames,seats=None,start=910,y=1100,tod='day',eye=1.85):
    key='ek_'+name
    cam=R.Cam(-120,3.64,1300) if name=="whitetown" else R.Cam(485,eye,1300)
    p=dict(center=(1200,y),hero=(940,y),left=(700,y),right=(1660,y),stand=(1200,y))
    p.update(extra)
    f=dict(wide=(1200,675,2400),medium=(1200,804,1570),close=(940,880,820),low=(1200,1030,1100))
    f.update(frames)
    floor=[(0,start),(2400,start),(2400,1350),(0,1350)]
    m=R.register(key,cam,{k:cam.world(*v) for k,v in p.items()},[[cam.world(*v) for v in floor]],
        seats={k:(*cam.world(x,b),('left' if d==-1 else 'right'),(b-top)/cam.ppm(b)) for k,(x,b,top,d) in (seats or {}).items()},
        framings=f,z_main=cam.yz(y))
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=ns['__file__']
    @S.stage(key,native=True,tod=tod,info='Enemy King '+name)
    def draw(L,o):
        state=o['variant']
        fn(L.ctx['far'],light(o['tod'],state),state)
    ns['sets'][key]=draw
    ns['views'][key]=f
    ns['points'][key]=p
    ns['chairs'][key]=m['seats']
def light(t,v):
    t=v if v in ('morning','evening','night','dawn','storm','rain','day','dusk','sunrise') else t
    return dict(morning='day',evening='dusk',dawn='sunrise',rain='storm').get(t,t)
def relight(s,key,tod,v,state,o,draw):
    """Use a baked key for normal shots, repaint only for live time overrides."""
    original=light(tod,v)
    chosen=light(o.get('light',tod),state)
    if chosen!=original:
        s.put(-50,lambda c:draw(c,chosen,state))
    return chosen
def sky(c,t):
    R.hsky(c,t if t in R.SKIES else 'day',700,sun=(1780,186,68))
    for j,col in enumerate(('93999c','637d68','455b52')):
        poly(c,[(0,850)]+[(x,405+85*j+76*sin(x/298+j)+22*sin(x/80)) for x in range(0,2500,50)]+[(2450,850)],col,0)
def house(c,x,y,k=1,r=False,lit=True):
    with at(c,x,y,k):
        wall,roof=('d55341','8d2535') if r else ('ffefd0','876151')
        box(c,-95,-160,190,160,wall,2,5)
        rect(c,49,-245,26,84,wood)
        box(c,44,-250,36,14,ink,2)
        poly(c,[(-98,-157),(0,-256),(98,-157)],wall,4)
        for a in (-88,0,88):rect(c,a-5,-160,10,160,wood)
        for a in (-151,-84,-9):rect(c,-95,a,190,10,wood)
        for d in (-1,1):
            line(c,[(0,-155),(d*43,-205)],wood,9)
            for yy in (-117,-46):
                box(c,d*45-19,yy-23,38,44,'ffcf66' if lit else '403547',3,5)
                line(c,[(d*45,yy-20),(d*45,yy+19)],wood,4)
                rect(c,d*45-24,yy+19,48,6,cream)
        box(c,-19,-66,38,66,'663442',9)
        oval(c,10,-29,3,3,gold,0)
        poly(c,[(-118,-145),(0,-278),(118,-145),(91,-145),(0,-240),(-91,-145)],roof,5)
        line(c,[(-114,-148),(0,-275),(115,-148)],'ffbf82',5)
def water(c,y,t):
    grad(c,0,y,2400,1350-y,'daa474' if t=='storm' else '9acabb','734b44' if t=='storm' else '225465')
    q=Random(11)
    for i in range(148):
        x=q.randrange(2400);b=q.randint(y,1330)
        line(c,[(x,b),(x+q.randint(14,122),b)],cream if i%3 else ink,q.randint(2,8),.36)
def shade(c,t):
    if t=='night':rect(c,0,0,2400,1350,'111635',.62)
    if t=='storm':rect(c,0,0,2400,1350,'38304b',.31)
    if t in ('dusk','sunrise'):rect(c,0,0,2400,1350,'ff9857',.17)
def valley(c,t,v):
    sky(c,t)
    for i in range(15): house(c,168*i,675,.81,i>6)
    water(c,675,t)
def ground(c,y):
    grad(c,0,y,2400,1350-y,'e7be87','b26e52')
    q=Random(55)
    for i in range(190):
        x=q.randint(0,2400);a=q.randint(y,1350)
        oval(c,x,a,q.randrange(8,58),q.randrange(2,10),q.choice((cream,wood)),0,.26)
def white(c,t,v):
    sky(c,t)
    for i in range(9):house(c,i*303,835,1.65,False,False)
    for i,k in enumerate((2.6,2.04,2.5,2.19,2.37,2.5)):
        house(c,48+460*i,910,k,False,t in ('dusk','night'))
    for x in (245,685,2090,2310):
        tree_round(c,x,915,1.39+.35*cos(x),x,('dc7031','ffa536','b3492a'))
    ground(c,910)
    for x in (35,400,782,2195):plant(c,x,925,1.12)
    shade(c,t)
def redside(c,t,v):
    sky(c,t)
    poly(c,[(0,740),(302,230),(788,154),(1770,162),(2233,360),(2400,731),(2400,885),(0,885)],'636750',0)
    for j in range(5):
        b=252+136*j
        for d in (-1,1):
            x=1200+d*(694+j*58)
            tree_round(c,x,b,.52+j*.066,9*j+d,('b4563c','d88d3d','943e38'))
        box(c,531-57*j,b-11,1338+114*j,30,'56504a',5)
        rect(c,532-57*j,b-10,1336+114*j,8,'c39c6b')
        for d in (-1,1):
            for i in range(12 if j<4 else 0):
                x=1200+d*(667+j*55+i*4.5)
                box(c,x-26,b+i*11,52,10,'b49464',2,1)
        for i in range(8):
            x=1200+(i-3.5)*(147+11*j)
            for h in (-1,1):
                oval(c,x+9*h,b-14,14,16,'788436',1)
                oval(c,x+9*h,b-19,11,10,'b7b246',0)
    water(c,815,t)
    ground(c,950)
    for x in (95,835,1580,2260):
        box(c,x,862,36,141,wood)
        oval(c,x+18,861,19,7,'e5b477')
    for x in (22,2271):
        plant(c,x,999,.81)
    shade(c,t)
def reeds(c,x,y,k=1):
    with at(c,x,y,k):
        for i in range(14):
            a=sin(i*4)*122;b=99+48*cos(i*3.4)
            poly(c,[(0,0),(a*.4,-b*.6),(a,-b),(a*.6,-b*.54),(12,0)],('4b5936','917332','747837')[i%3],2)
        for i in (-1,1):
            line(c,[(5,0),(i*35,-195)],'696b3a',7)
            line(c,[(i*31,-170),(i*41,-218)],'643738',16)
def bank(c,t,v):
    sky(c,t)
    for j in range(2):
        for i in range(17):
            house(c,154*i+44*j,503+88*j,.65,j==0,j==0)
    for i in range(6):tree_round(c,i*432,615,.91,i,('945145','cc7842','ab4932'))
    water(c,615,'storm')
    for x,y,k in ((185,701,.6),(384,714,.38),(1866,765,.73),(2120,791,1)):
        with at(c,x,y,k,-.22):
            poly(c,[(-33,0),(-31,-260),(-12,-196),(5,-241),(18,-177),(32,-226),(37,0)],'693c30',4)
            line(c,[(-17,-169),(-17,-13)],'af6d46',8)
            for h in range(3):box(c,-41,-118+14*h,83,14,'ce985d',6,2)
        oval(c,x,y,82*k,8,'f5c694',0,.6)
    grad(c,0,913,2400,437,'9f6952','5d3934')
    q=Random(15)
    for j in range(3):
        a=[(x,865+37*j+24*sin(x/179)+16*sin(x/83+j)+6*sin(x/21)) for x in range(-10,2430,16)]
        poly(c,a+[(2430,974),(-10,974)],('dbac7d','925d43','a26a50')[j],0)
        line(c,a,'ffe4af' if j==0 else '653c38',6,.57)
    for i in range(122):
        x=q.randrange(2400);y=q.randrange(949,1350)
        w=q.randrange(6,58)
        oval(c,x,y,w,.17*w,'492d2e',0,.41)
        oval(c,x,y-3,w*.76,.14*w,'e69965',0,.33)
    for x,y,w in ((110,1126,301),(695,1275,337),(2048,1020,188),(1674,1190,204),(1015,981,134)):
        oval(c,x,y,w,31,'4e3030',0)
        oval(c,x,y+3,w-8,29,'b18a73',0)
        for j in range(6):
            a=x+w*q.uniform(-.72,.53);b=y+q.randrange(-14,18)
            line(c,[(a,b),(a+.26*w,b)],'f8c593',5,.76)
    for x,y,k in ((90,974,1.24),(392,931,.67),(1822,919,.66),(2240,929,1.04),(2340,1129,1.79),(140,1321,1.64)):
        reeds(c,x,y,k)
    shade(c,t)
def ripples(c,t):
    for i in range(26):
        x=(i*297+31*t)%2540-70;y=680+i*73%169
        w=43+26*cos(t*3+i)
        line(c,[(x-w,y),(x,y-3),(x+w,y)],cream,4,.4)
def bridge(c,t,v):
    sky(c,t)
    for i in range(17):
        house(c,151*i,623,.69+.08*cos(i),i>8,t=='dusk')
    for i in range(9):tree_round(c,11+i*300,634,.76,41+i,('cd5b2c','f99733','b43a31'))
    water(c,632,t)
    mill(c,1980,639,.86)
    for x in range(0,2500,300):
        box(c,x-24,608,48,321,'b86535')
        rect(c,x-17,617,11,299,'ffcc7e')
        box(c,x-33,586,66,39,'804033')
        box(c,x-35,578,70,19,'f9bf70')
        oval(c,x,654,10,10,ink)
    for b in (637,821):
        box(c,-10,b,2420,38,'b56332',4)
        rect(c,0,b,2400,10,'ffd799')
    grad(c,0,910,2400,440,'ffda9f','d28c4f')
    rng=Random(88)
    for x in range(-1000,3600,220):
        a=1200+(x-1200)*.6
        line(c,[(a,910),(x,1350)],wood,5)
        line(c,[(a+6,910),(x+8,1350)],'fff6bf',4)
        for i in range(7):
            b=rng.randint(918,1300)
            z=(x-1200)*.4/440
            h=a+(b-910)*z+rng.randint(18,104)
            line(c,[(h,b),(h+21*z-3,b+21),(h+57*z,b+57)],'aa6840',3,.44)
        for w in (22,108):oval(c,a+w,943,7,5,wood,1)
    for x in range(0,2500,300):
        poly(c,[(x-23,910),(x+23,910),(x-167,1119),(x-228,1119)],'8e4844',0,.15)
    shade(c,t)
def garland(c,t):
    """Summer bunting: cloth flags and yellow, orange, blue flowers. No green branch, no red and white (lead 2 Jan)."""
    cols=('ffc93c','f58a3c','5b9fd6')
    for x in range(0,2400,300):
        p=[(x+j*15,630+(81+3*sin(2*t+x))*sin(j*pi/20)) for j in range(21)]
        line(c,p,'8a6a4a',5)
        for j in range(2,20,3):
            a,b=p[j]
            w=3*sin(3*t+j+x)
            poly(c,[(a-15,b),(a+15,b),(a+w,b+35)],cols[(j//3+x//300)%3],2)
        flower(c,x,628,27,cols[(x//300)%2])
def mixed(s,t):
    from ek_people import person
    for i,x in enumerate((80,286,477,690,1676,1876,2075,2306)):
        y=935+i%2*46
        w=('RED' if i%3 else 'WHITE')+str(i+1)
        s.put(y,lambda c,x=x,y=y,w=w,i=i:person(c,w,x,y,t+.21*i,1 if i%2==0 else -1,SL.ppm(s.stage,y)/K.PPM,'idle',mood='happy'))
def mill(c,x,y,k=1):
    with at(c,x,y,k):
        house(c,0,0,1,False,False)
        for a in range(12):
            with at(c,100,-44,1,a*pi/6):
                line(c,[(0,0),(79,0)],ink,9)
                box(c,69,-8,29,16,wood,2)
        line(c,[(100+73*cos(i*pi/18),-44+73*sin(i*pi/18)) for i in range(37)],'b87136',12)
        oval(c,100,-44,15,15,gold)
def hill(c,t,v):
    sky(c,t)
    water(c,421,t)
    for d in (-1,1):
        with at(c,1200,0,d=d):
            shore=[(171+(.63*(y-421))+31*sin(y/75)*d,y) for y in range(421,1381,16)]
            poly(c,shore+[(1250,1380),(1250,421)],'aab153',0)
            line(c,shore,'d9b872',17)
            line(c,[(x-11,b) for x,b in shore],cream,5)
            for j in range(5):
                y=465+j*126
                k=.34+.069*j
                for i in range(9-j):
                    x=271+86*j+i*(99+j*14)
                    house(c,x,y,k,d>0,t!='day')
                line(c,[(261+86*j,y+10),(1211,y+10)],'e7bd78',15)
            for j in range(6):
                tree_round(c,320+117*j,572+j*94,.49+j*.07,4+j,('d66c35','ffa633','ae5634'))
            poly(c,[(401,701),(858,679),(1150,714),(1210,804),(730,786),(458,857)],'d8ae6f',0)
    mill(c,974,450,.48)
    grade=Random(79)
    poly(c,[(0,1061),(591,999),(1058,1102),(1590,1098),(2400,987),(2400,1350),(0,1350)],'8a913f',0)
    for i in range(260):
        x=grade.randrange(2400);y=grade.randrange(1122,1360)
        line(c,[(x,y),(x+grade.randint(-16,17),y-grade.randrange(8,31))],grade.choice(('5d743c','c5ba56')),5)
    for x in (65,272,2127,2360):tree_round(c,x,1240,1.8,x,('d56632','fc9e36','943831'))
    shade(c,t)
def span(c,t,new=False):
    for i in range(9):
        x=704+i*124
        box(c,x,801,22,145,wood,2)
        line(c,[(x-26,948),(x+53,948)],cream,5)
        line(c,[(x,915),(x+47,854)],wood,11)
    box(c,650,835,1100,37,wood,1)
    for i in range(44):
        x=650+i*25
        a=hexmix('d8a468' if new else ('dfd0b0' if i<22 else 'b46849'),wood,.13*(i%3))
        poly(c,[(1200+.84*(x-1200),679),(1200+.84*(x+25-1200),679),(x+25,840),(x,840)],a,1.5)
    if not new:rect(c,1194,680,12,158,ink)
    for y,w in ((679,460),(840,550)):
        for d in (-1,1):
            col='d69a62' if new else (cream if d==-1 else red)
            for i in range(9):
                x=1200+d*w*i/8
                box(c,x-4,y-26,8,26,col,1,1)
                if new:flower(c,x,y-32,10,red if i%2 else cream)
            line(c,[(1200,y-22),(1200+d*w,y-22)],col,8)
            if not new:
                x=1200+d*(w-27)
                line(c,[(x,y),(x,y-96)],ink,6)
                poly(c,[(x,y-96),(x+58,y-87+6*sin(t*3)),(x+41,y-69),(x+58,y-53),(x,y-60)],col,2)
def homecoming(c,u,t):
    from ek_people import person
    for j in range(7):
        y=531+j*84
        d=1 if j%2 else -1
        x=1200+d*(u*2-1)*(.52*y-90)+64*sin(5*j)
        with at(c,x,y+2*sin(t*3+j),.24+j*.048):
            for i in range(6 if j<6 else 5):
                person(c,('WHITE' if d<0 else 'RED')+str(i+1),-133+53*i,-26,t,d,72/K.PPM,'idle',no_shadow=True)
            skiff(c,0,0)
def flower(c,x,y,r,col):
    for i in range(5):
        oval(c,x+r*.64*sin(i*2*pi/5),y+r*.64*cos(i*2*pi/5),r*.49,r*.49,col,0)
    oval(c,x,y,.45*r,.45*r,gold,0)
def lanterns(c,t,y=140):
    pts=[(i*40,y+58*sin(i*pi/20)**2) for i in range(61)]
    line(c,pts,ink,6)
    for i in range(2,61,4):
        x,b=pts[i]
        with at(c,x,b,1,.09*sin(2*t+i)):
            line(c,[(0,0),(0,38)],ink,4)
            halo(c,0,68,120,120,'ffb227',.64)
            box(c,-29,31,58,74,'ff913b',19)
            box(c,-19,38,38,59,'fff599',15,0)
            for h in (26,99):box(c,-18,h,36,9,wood)
def throne(c):
    for i in range(3):
        box(c,1370+i*57,966-i*48,825-114*i,51,'a46749',5)
        box(c,1365+i*57,961-i*48,835-114*i,12,cream,4)
    box(c,1620,330,330,511,gold,104,7)
    box(c,1644,354,282,388,'a53043',90,5)
    for i in range(3):
        for j in range(5):
            oval(c,1710+75*i,421+50*j,8,8,gold)
    for x in (1620,1912):box(c,x,654,38,216,wood)
    box(c,1607,682,356,54,'bb3844',22)
def biscuit(c,x=1430,y=1030):
    shadow(c,x,y+8,64)
    T.biscuit(c,x,y-8,693)
    with at(c,1316,948,1,-.09):
        box(c,-50,-34,100,98,cream,3)
        box(c,-50,-34,100,31,red,3)
        label(c,'MARCH',0,-11,21,cream)
        for i in range(31):
            label(c,str(i+1),-39+i%7*13,13+i//7*11,9,ink)
def statue(c,unveil=1):
    shadow(c,660,1022,152)
    box(c,550,989,220,34,'775858')
    box(c,565,951,190,43,'b38860')
    from ek_people import person
    c.save();c.rectangle(440,450,440,515);c.clip();c.push_group()
    person(c,'BEN',660,952,0,1,290/K.PPM,'idle',helmet=0,no_shadow=True)
    a=c.pop_group()
    c.set_source(a);c.paint()
    c.set_operator(cairo.OPERATOR_HSL_COLOR)
    c.set_source_rgba(.76,.52,.21,1);c.mask(a)
    c.set_operator(cairo.OPERATOR_OVER)
    c.set_source_rgba(.68,.47,.28,.46);c.mask(a)
    c.restore()
    if unveil<1:
        with at(c,660,492-985*sat(unveil)):
            poly(c,[(-116,445),(-96,166),(-76,82),(-31,54),(37,54),(83,99),(105,331),(134,450),(35,467),(-76,456)],'992c3b',4)
            for i in range(5):
                line(c,[(-42+23*i,116),(-74+i*36,441)],'ca4b42',12)
            line(c,[(-112,426),(0,438),(125,428)],gold,11)
def doors(c,t,lit=1,opened=0):
    dark=t=='night'
    for x in (180,970,1760,2550):
        box(c,x-396,-75,792,978,'4c3d57' if dark else 'f2c494',3)
        for a in (-374,362):rect(c,x+a,0,25,901,ink)
        for y in (68,744,838):
            box(c,x-392,y,784,24,'312838' if dark else wood,2)
        box(c,x-230,85,460,811,'794537',31)
        box(c,x-221,98,442,811,ink,31)
        box(c,x-194,123,388,768,hexmix('251c39','ffe7a1',sat(lit)),20)
        if opened and x==970:
            for y in (767,804,853):
                rect(c,x-185,y,377,11,wood)
            halo(c,x+160,707,310,388,gold,.49*opened)
        with at(c,x-195,121):
            c.scale(max(.04,1-opened) if x==970 else 1,1)
            box(c,0,0,390,770,'543244' if dark else wood,24)
            for i in range(1,6):line(c,[(65*i,23),(65*i,750)],ink,5)
            for y in (59,642):box(c,5,y,380,50,ink)
            oval(c,195,268,49,60,'a16538',6)
            for col,w in [(ink,29),(gold,17)]:
                line(c,[(195+57*sin(i*pi/16),331-69*cos(i*pi/16)) for i in range(33)],col,w)
            oval(c,195,261,21,17,gold)
        box(c,x-237,887,474,43,'665569' if dark else 'ba895e')
        box(c,x+247,252,100,315,wood)
        box(c,x+258,263,78,289,hexmix('252338','ffcf64',sat(lit)))
        for i in range(3):
            a,b=x+297,265+i*95
            line(c,[(a,b),(a+35,b+47),(a,b+94),(a-35,b+47),(a,b)],wood,4)
        if lit:halo(c,x+296,404,177,270,gold,.41*lit)
def map_room(c):
    grad(c,0,0,2400,910,'d4b397','f3e4c4')
    for x in range(0,2410,300):
        rect(c,x,0,15,900,'c39d80')
        box(c,x+18,673,280,225,'b98b70',5)
    for x in (132,1834):
        box(c,x,85,458,509,wood,65)
        box(c,x+26,112,406,453,'ffe6a8',57)
        for a in range(3):house(c,x+97+a*137,565,.7,False,False)
        box(c,x-26,559,510,48,wood)
        for a in (109,325):rect(c,x+a,112,18,453,wood)
    box(c,-4,889,2410,32,wood)
    poly(c,[(1834,113),(2256,113),(1770,1350),(888,1350)],'fff8bf',0,.28)
def map_table(c,roll=0,n=8):
    for x in (1040,1885):box(c,x,834,48,303,wood)
    box(c,985,812,992,85,wood)
    c.save();c.translate(0,843);c.scale(1,.74);c.translate(0,-843)
    poly(c,[(1080,601),(1884,601),(1980,840),(980,840)],'d88b51',5)
    poly(c,[(1094,610),(1870,610),(1950,820),(1010,820)],cream,3)
    poly(c,[(1600,611),(1666,611),(1719,818),(1652,818)],'57948e',0)
    for j in range(5):
        for i in range(5):house(c,1722+34*i+j*6,649+j*39,.138,j==0,j==0)
    for i in range(9):box(c,1587+i*15,690,16,48,wood,1,1)
    for i in range(min(8,int(n))):
        T.map_roller(c,1140+118*(i%4)+108*roll,705+100*(i//4),691,roll=roll*4)
    c.restore()
def rows(c,n,tod,paint=0):
    for j in range(5):
        k=.482+j*.035
        y=252+136*j
        for i in range(9):
            x=1200+(i-4)*(147+11*j)
            r=j<n
            house(c,x,y,k,r,r)
            if r and j==n-1 and paint:
                c.save();c.rectangle(0,0,2400*paint,1350);c.clip()
                house(c,x,y,k,False,False);c.restore()
            if tod in ('night','storm'):
                with at(c,x,y,k):
                    poly(c,[(-97,0),(-97,-160),(0,-275),(97,-160),(97,0)],'141637',0,.18 if r else .42)
                    if r and not (j==n-1 and x<2400*paint):
                        for d in (-45,45):halo(c,d,-112,85,83,gold,.65)
def skiff(c,x,y,k=1):
    with at(c,x,y,k):
        oval(c,0,13,184,15,ink,0,.39)
        poly(c,[(-211,-81),(208,-81),(139,3),(-140,3)],wood,4)
        line(c,[(-211,-80),(211,-80)],'f9be7a',11)
        line(c,[(-180,-41),(179,-41)],ink,4)
        line(c,[(-174,6),(159,6)],cream,5,.7)
def mooring(c,t):
    for x in (220,697,780):
        box(c,x,746,25,152,wood,3)
    box(c,130,765,710,28,'b17146',3)
    line(c,[(697,756),(680,854)],cream,4)
    with at(c,0,3*sin(t*2)):
        skiff(c,516,913,.89)
        box(c,432,810,169,36,'79364b',14)
        for j in range(5):line(c,[(468+j*24,812),(475+j*24,845)],'b36354',4)
        for x in (414,451):
            box(c,x,814,53,25,'4f3532',6)
            oval(c,x,812,15,28,ink)
            oval(c,x,811,10,22,'714143',2)
            for j in (-1,1):line(c,[(x-7,810+j*8),(x+6,810+j*8)],ink,2)
        line(c,[(750,777),(750,817),(742,817),(742,808)],ink,5)
        T.crown(c,742,808,117)

    line(c,[(333,923),(672,923)],cream,4,.55)
def live(s,t=None,**o):
    if not hasattr(s,'stage'):s=s.s
    key,tod,v,flags=SL.parse(s.stage)[:4]
    if key not in sets:return
    t=s.u if t is None else t
    state=o.get('state',v)
    o={**flags,**o}
    tod=relight(s,key,tod,v,state,o,dict(ek_whitetown=white,ek_redtown=redside,ek_hill=hill,ek_bank=bank,ek_newbridge=bridge)[key])
    if key=='ek_whitetown':
        night=tod=='night'
        if state in ('doors','night','dawn','door') or (night and not state and not o.get('party')):
            s.put(10,lambda c:doors(c,light(tod,state),o.get('lit',1),o.get('door',0)))
        else:
            party=o.get('party',state=='party')
            showmap=o.get('map',state=='map')
            royal=not party and state not in ('street','morning')
            if o.get('throne',royal and not showmap):s.put(805,throne)
            if showmap:s.put(8,map_room)
            if showmap:s.put(1115,lambda c:map_table(c,o.get('roll',0),o.get('rollers',8)))
            if o.get('biscuit',royal):s.put(997,biscuit)
            if party:s.put(100,lambda c:lanterns(c,t))
            if o.get('statue',party or state=='statue'):s.put(1000,lambda c:statue(c,o.get('unveil',1)))
    if key=='ek_newbridge':
        if o.get('flowers',True):s.put(12,lambda c:garland(c,t))
        if o.get('mixed',o.get('crowd',state=='mixed')):mixed(s,t)
    if key=='ek_hill':
        if not SL.parse(s.stage)[-1] and 'boats' not in o and state not in ('broken','boats','empty') and not o.get('broken',False):s.put(10,lambda c:span(c,t,o.get('new',state=='new')))
        if state=='boats' or 'boats' in o:s.put(20,lambda c:homecoming(c,o.get('boats',.5),t))
    if key=='ek_bank':
        s.put(12,lambda c:ripples(c,t))
        if o.get('mud') is not None:s.put(1210,lambda c:T.mud(c,o.get('x',1200),o.get('y',1100),o['mud'],o.get('size',300)))
    if key=='ek_redtown':
        n=o.get('rows',int(state[-1]) if state[-1:].isdigit() else 5)
        n=max(1,min(5,int(n)))
        s.put(20,lambda c:rows(c,n,tod,o.get('paint',0)))
        if o.get('boat',n<=2):s.put(40,lambda c:mooring(c,t))
        if o.get('pillows'):
            from ek_people import person
            for i,who in enumerate(('RED1','TEACHER','RED3','BAKER')):
                x,y=315+454*i,1030+i%2*78
                s.put(y,lambda c,w=who,x=x,y=y:person(c,w,x,y,t,1,SL.ppm(key,y)/K.PPM,'pillow'))
reg(globals(),'whitetown',white,dict(king=(1780,865),throne=(1780,865),biscuit=(1430,1016),door=(970,930),statue=(660,1020),map=(1750,1050)),
    dict(throne=(1580,642,1520),biscuit=(1430,1020,375),door=(970,628,1380),statue=(727,817,1120),map=(1490,727,1060),room=(1310,692,1890)),dict(throne=(1780,865,682,-1)))
reg(globals(),'redtown',redside,dict(shore=(920,1010)),dict(rows=(1200,483,1710),boat=(600,850,830)),start=950)
reg(globals(),'bank',bank,dict(mud=(1200,1110),edge=(1400,954)),dict(mud=(1200,970,1320)),tod='storm')
reg(globals(),'hill',hill,dict(overlook=(1200,1190)),dict(bridge=(1200,790,1390)),start=1110,y=1190,eye=2.95)
reg(globals(),'newbridge',bridge,dict(rail=(1160,949)),dict(rail=(1200,735,1440),low=(1200,965,1160)),tod='dusk')
SETS=tuple(sets)
