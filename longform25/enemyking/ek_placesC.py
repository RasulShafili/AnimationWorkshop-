"""Enemy King interiors and mooring. See PLACES_C.md."""
from math import sin,cos,pi
from random import Random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,line,oval,poly,grad,halo,label,shadow,plant,hexmix
from ek_placesB import reg,light,relight,house,lanterns,valley,shade,ink,cream,gold,wood,red,sat,at
import ek_things as T
import cairo
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
sets,views,points,chairs={},{},{},{}
oak='ae623e'
def window(c,x,t):
    with at(c,x,224):
        box(c,-260,-23,520,446,wood,5,6)
        c.save();c.rectangle(-235,0,470,398);c.clip()
        grad(c,-235,0,470,400,*{'night':('161a44','92618a'),'dusk':('e17d71','ffda89')}.get(t,('72bde0','ffedbd')))
        oval(c,72,74,36,36,cream,0)
        for i in range(4):house(c,-246+i*160,440,.85,False,t!='day')
        c.restore()
        for d in (-1,1):
            rect(c,d*98-6,0,12,400,wood)
            poly(c,[(d*270,-7),(d*111,-7),(d*153,131),(d*214,257),(d*161,425),(d*268,423)],'964038',4)
            line(c,[(d*169,22),(d*190,154),(d*234,257),(d*219,390)],'c35b40',11)
            box(c,min(d*206,d*265),249,60,23,gold)
        box(c,-302,399,604,32,oak)
        box(c,-295,-27,590,26,oak)
def shell(c,t,v):
    grad(c,0,0,2400,920,'9c5542','f8be78')
    for y,h in [(48,97),(780,120),(886,31)]:
        box(c,-9,y,2420,h,wood,2)
        rect(c,0,y,2400,9,'e6995a')
    for x in (36,680,1550,2288):
        box(c,x,0,59,912,wood,2,4)
        rect(c,x,0,9,900,oak)
    grad(c,0,917,2400,433,'995032','dea064')
    rng=Random(21)
    for i,y in enumerate((919,972,1044,1137,1255)):
        line(c,[(0,y),(2400,y)],'633a38',5)
        rect(c,0,y+3,2400,5,'f8b46c',.63)
        for x in range(i*313%690,2400,690):rect(c,x,y,4,(53,72,93,118,140)[i],wood)
        for j in range(29):
            x=rng.randint(0,2400);b=y+rng.randint(10,49)
            line(c,[(x,b),(x+33,b-2),(x+rng.randrange(65,162),b+2)],wood,2,.52)
    window(c,1120 if v!='sleep' else 1650,t)
    if t!='night':
        a=530 if v=='sleep' else 0
        poly(c,[(882+a,228),(1358+a,228),(2120+a,1350),(1120+a,1350)],'ffefaf',0,.16)
def doorway(c,t,opened):
    box(c,47,170,533,815,wood,35,6)
    box(c,70,196,485,754,ink,21)
    grad(c,80,219,463,702,* (('202047','8d6681') if t=='night' else ('ffbb75','ffe6ac')))
    for j in range(3):house(c,158+j*152,886,.77,False,t=='night')
    rect(c,80,880,463,48,oak)
    with at(c,74,207):
        c.scale(max(.06,1-sat(opened)),1)
        box(c,0,0,478,724,'744538',9,6)
        box(c,33,34,412,629,oak,7)
        for x in range(65,440,51):rect(c,x,36,7,621,wood)
        for y in (72,579):box(c,17,y,449,56,wood,6)
        oval(c,417,447,23,23,gold)
    box(c,28,921,571,66,oak)
    if t!='night':
        poly(c,[(81,936),(547,936),(998,1350),(92,1350)],'ffe191',0,.23*opened)
def home(c,t,v):
    shell(c,t,v)
    for i in range(0 if v=="door" else 10):
        x=535-i*81;y=958-i*87
        box(c,-259,y,x+345,87,wood,1)
        box(c,-252,y-10,x+350,24,'da8950',3,4)
        if i%2==0:box(c,x+36,y-276,22,271,oak)
    if v!="door":
        line(c,[(-36,34),(602,708)],ink,32)
        line(c,[(-36,31),(602,705)],'d78a4b',21)
        box(c,592,669,38,353,wood,9)
        oval(c,611,664,30,31,oak)
    plant(c,1290,623,.54)
    for x in (1660,1940):
        box(c,x,683,280,233,oak,3)
        box(c,x+17,704,246,187,wood,4)
        box(c,x+26,715,228,162,oak,3)
        oval(c,x+140,737,11,11,gold)
    box(c,1630,658,620,37,'edab62')
    for i in range(3):
        x=2040+i*66;h=82+16*(i%2)
        box(c,x,658-h,55,h,('9c4939','698367','e7aa55')[i],14)
        box(c,x-2,651-h,59,16,wood)
        box(c,x+9,676-h,37,25,cream,3,0)
    shade(c,t)
    if t=='night':rect(c,0,0,2400,1350,'26122c',.22)
    halo(c,1140,709,933,873,'ff9d30',.53 if t=='night' else .23)
    line(c,[(1140,0),(1140,240)],ink,11)
    oval(c,1140,298,48,56,'fffbb7')
    poly(c,[(998,300),(1077,217),(1203,217),(1282,300)],'b63533',5)
    box(c,987,291,306,20,gold)
    halo(c,1140,331,278,265,'ffce53',.68)
def cupboard(c,u,helmet=True):
    u=sat(u)
    box(c,1660,203,534,323,wood,4,6)
    box(c,1684,226,486,274,'392134',2)
    for i in range(4):box(c,1990,477-i*14,126,21,cream)
    box(c,1712,413,221,18,oak,3)
    if helmet:
        T.helmet(c,1820,357,398,tiny=True)
    box(c,1640,494,573,32,oak)
    for d in (-1,1):
        x=1927+d*266
        w=266*cos(2.12*u)
        if abs(w)<9:w=9
        with at(c,x,216,d=-d):
            c.transform(cairo.Matrix(w/266,-.12*sin(u*pi*.7),0,1,0,0))
            box(c,0,0,266,303,oak,4,5)
            box(c,18,15,230,272,wood,6)
            box(c,29,26,208,250,'bd6d42',4)
            for j in range(3):rect(c,70+46*j,26,3,250,wood,.38)
            oval(c,222,244,15,15,gold)
def chair(c,x):
    shadow(c,x,1046,172)
    for d in (-1,1):box(c,x+d*87-12,669,24,380,wood)
    for y in (662,727):box(c,x-110,y,220,47,oak,12,5)
    box(c,x-119,887,238,29,'cb8347')
    if x==900:
        box(c,x-97,843,194,44,'954336',12)
        box(c,x-99,971,198,18,wood)
        for a in (-86,84):box(c,x+a,984,12,56,wood,3)
def table(c,plates=3,fade=0,flat=False):
    shadow(c,1160,1138,560)
    for x in (755,1510):box(c,x,825,52,307,wood)
    box(c,690,797,940,90,wood,8,5)
    poly(c,[(760,738),(1560,738),(1630,829),(690,829)],'f2b970',5)
    for y in (751,782,811):line(c,[(760,y),(1570,y)],oak,3,.38)
    box(c,685,823,950,27,'d98c50',6)
    box(c,712,849,898,60,'854132',4)
    for i,x in enumerate((900,1160,1420)):
        a=sat(plates-i)*(1-sat(fade) if i!=1 else 1)
        if a<=0:continue
        c.save();c.rectangle(x-122,742,244,87);c.clip();c.push_group()
        T.plate(c,x,779,700,col=T.IRON if flat and i==2 else T.WHITE)
        c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def bedroom(c,t,v):
    shell(c,t,'sleep')
    box(c,157,274,449,557,'613934',9)
    for j in range(3):
        b=424+j*183
        box(c,181,b-127,401,128,ink,0)
        for i in range(7):
            h=64+24*(1+sin(14*i+j))
            x=200+i*42
            box(c,x,b-h,34,h,('99524b','52765c','b98736','df9569')[(i+j)%4],3,2)
            rect(c,x+5,b-h+16,24,6,cream)
        box(c,147,b,468,21,oak)
    for x in (230,532):box(c,x,827,42,93,wood)
    poly(c,[(242,226),(444,226),(407,269),(281,269)],cream)
    poly(c,[(329,226),(329,116),(427,221)],'ffc965')
    line(c,[(325,112),(325,224)],wood,6)
    for i in range(4):
        x=861+i*139;y=195+57*(i%3)
        line(c,[(x,0),(x,y)],cream,3)
        SL.R.star(c,x,y,42 if i!=1 else 56,gold)
    oval(c,1160,1140,749,151,'7f3841',5)
    oval(c,1160,1140,700,129,'c86c50',5)
    plant(c,2020,921,1.5)
    shade(c,t)
    if t=='night':
        halo(c,1590,525,764,663,'9cbdee',.24)
        poly(c,[(1439,420),(1844,420),(1475,1294),(285,1294)],'edc9af',0,.11)
def scratch(c):
    glyphs=[[(0,0),(1,-68),(29,-69),(38,-50),(30,-37),(2,-32),(40,0)],
        [(0,-69),(1,-12),(12,0),(31,-3),(38,-14),(40,-71)],
        [(1,-1),(0,-69),(26,-67),(37,-54),(30,-39),(0,-35),(29,-34),(41,-19),(31,-4),(0,-1)],
        [(0,-67),(21,-37),(39,-69),(21,-37),(18,1)]]
    for i,g in enumerate(glyphs):
        with at(c,866+58*i,881+4*sin(i*3),1,.06*cos(i*4)):
            for y,col in ((4,'f2b570'),(0,'673128')):
                line(c,[(a,b+y) for a,b in g],col,6)
                line(c,[(-3,4+y),(19,-41+y)],col,1.6)
def sleeper(c,who,t,x=897,y=677,h=557):
    import ek_people as P
    pose=dict(coat=False,motion_yaw=.64,ankles={'l':(-.051,-.046),'r':(.063,-.046)}) if who=='RUFUS' else {}
    with at(c,x,y,1,pi/2):
        P.person(c,who,0,0,t,1,h/K.height(who,1),'idle',no_shadow=True,helmet=False,crown=False,emo='sleep',blink=1,**pose)
def bed(c,lift=0,stars=True,blanket=True,sleep=None,t=0):
    shadow(c,1160,1053,533)
    for x,h in ((730,295),(1550,461)):
        box(c,x,1045-h,59,h,wood)
        oval(c,x+30,1045-h,35,35,oak)
    box(c,765,777,807,172,'bc7344',7,5)
    box(c,737,907,861,57,wood)
    for j in range(11):
        x=783+j*63
        line(c,[(x,789+j%4*31),(x+82,790+j%4*31),(x+124,785+j%4*31)],'84402a',2,.68)
    if stars:scratch(c)
    with at(c,1562,894,1,sat(lift)*.385):
        box(c,-797,-146,800,150,cream,36,6)
        if sleep:
            box(c,-796,-248,796,162,'e1c6a4',48,4)
            oval(c,-632,-182,92,15,wood,0,.32)
        T.pillow(c,-144,-174,329)
        if sleep:sleeper(c,sleep,t,-667,-218)
        if blanket:
            if stars:
                with at(c,-500,-91-52*lift-65*bool(sleep)):
                    c.scale(.85 if sleep else 1,.82 if lift else 1)
                    T.blanket(c,0,0,594)
            else:
                b=-326 if sleep else -152
                x=-592 if sleep else -796
                w=307 if sleep else 560
                box(c,x,b,w,66-b,'678572',31)
                box(c,x+w-31,b,37,66-b,'96b591',16,2)
                for h in range(4):line(c,[(x+16,b+12+h*14),(x+w-33,b+12+h*14)],cream,4,.5)
def boat(c,t,v):
    valley(c,t,v)
    for x in (265,1894,2200):
        for col,w in ((ink,92),(oak,74)):
            line(c,[(x+52,582),(x+(324 if x<1200 else -262),212)],col,w)
        box(c,x,47,119,1041,wood,5,7)
        oval(c,x+59,46,59,13,'ca814e')
        for j in range(5):
            line(c,[(x+14+j*21,89),(x+19+j*21,721),(x+10+j*21,1050)],ink,5,.4)
            box(c,x-11,310+19*j,142,20,'d2a673')
            box(c,x-2,966+19*j,125,20,'385453')
        for y in (101,202,607):oval(c,x+52,y,16,16,'765a50')
        oval(c,x+62,1083,115,12,'ecc79c',0,.67)
    box(c,-18,121,2440,128,oak)
    for j in range(16):
        box(c,j*154,94,154,41,'b47551',4)
        oval(c,j*154+40,181,12,12,wood)
    shade(c,t)
    halo(c,1390,580,702,567,'ffd386',.17)
    halo(c,1979,513,364,340,'ffc053',.31)
def hull(c):
    oval(c,1200,1118,698,68,ink,0,.6)
    poly(c,[(375,862),(2025,862),(1823,1118),(679,1118)],wood,8)
    for y in (932,1020,1095):
        a=375+(y-862)*1.19;b=2025-(y-862)*.79
        line(c,[(a,y),(b,y)],ink,6)
        line(c,[(a+11,y+6),(b-11,y+6)],'c87846',4)
        for x in (a+31,b-36):oval(c,x,y-21,8,8,'b17e59')
        for j in range(4):
            x=730+233*j
            line(c,[(x,y-49),(x+65,y-45),(x+177,y-48)],'572f31',4,.51)
    box(c,366,838,1673,54,'c07348',9,6)
    rect(c,379,842,1643,12,'ffbb72')
    for x in (476,1820):
        for j in range(4):box(c,x+16*j,831,17,68,'ebc38d')
    line(c,[(541,1124),(971,1121),(1154,1133),(1837,1118)],'f4dba9',7,.66)
def bunk(c,t,sleep,blanket):
    box(c,409,791,1564,82,'593335',19,5)
    if sleep:
        box(c,602,651,1022,200,'693b3d',48)
        box(c,602,704,402,120,'a57452',40)
    T.pillow(c,1530,773,495)
    if sleep:sleeper(c,'RUFUS',t,747,700,892)
    if blanket:
        box(c,874,538 if sleep else 749,526,326,'733742',44,6)
        for j in range(9):
            x=902+j*54
            line(c,[(x,555 if sleep else 759),(x+18,741 if sleep else 825),(x+42,850)],'a7554c',10)
        box(c,1359,549 if sleep else 749,52,318,'d59a72',15)
def live(s,t=None,**o):
    if not hasattr(s,'stage'):s=s.s
    key,tod,v,flags=SL.parse(s.stage)[:4]
    o={**flags,**o}
    if key not in sets:return
    t=s.u if t is None else t
    state=o.get('state',v)
    tod=relight(s,key,tod,v,state,o,dict(ek_home=home,ek_bedroom=bedroom,ek_boat=boat)[key])
    v=state
    if key=='ek_home':
        if v=='door' or 'door' in o:s.put(5,lambda c:doorway(c,tod,o.get('door',1)))
        if o.get('party',v=='party'):
            def outside(c):
                c.save();c.rectangle(953,369,336,214);c.clip();lanterns(c,t,357);c.restore()
            s.put(1,outside)
        def cabinet(c):
            u=o.get('cupboard',o.get('open',0))
            cupboard(c,u,o.get('helmet',True))
            if light(tod,v)=='night':
                rect(c,1660,203,534,323,'341d36',.29*(1-u))
        s.put(10,cabinet)
        if o.get('cake'):s.put(16,lambda c:T.cake(c,1822,613,380))
        if o.get('table',True):
            for x in (900,1160,1420):s.put(930,lambda c,x=x:chair(c,x))
            s.put(1110,lambda c:table(c,o.get('plates',3),o.get('fade',0),o.get('flat',False)))
        s.put(120,lambda c:halo(c,1140,690,637,548,'ffcc51',.18+.023*sin(t*6)))
    if key=='ek_bedroom' and o.get('bed',True):
        s.put(790,lambda c:bed(c,o.get('lift',o.get('mattress',0)),o.get('stars',v!='old'),o.get('blanket',True),o.get('sleep'),t))
    if key=='ek_boat':
        def hook(c):
            box(c,1917,427,76,98,'665655',26)
            oval(c,1956,449,10,10,'c0a37d')
            line(c,[(1956,482),(1956,549),(1908,557),(1902,510)],ink,21)
            line(c,[(1956,482),(1956,549),(1908,557),(1902,510)],'a29b87',12)
            if o.get('crown',True):T.crown(c,1905,506,427)
            oval(c,1902,530,13,13,'544954')
        s.put(100,hook)
        dy=o.get('bob',1)*7*sin(t*1.6)
        def inside(c):
            line(c,[(373,389),(431,662),(491,860+dy)],cream,8)
            with at(c,0,dy):bunk(c,t,o.get('sleep',v=='sleep'),o.get('blanket',True))
        def front(c):
            with at(c,0,dy):hull(c)
            for i in range(13):
                x=299+(i*175+25*t)%1770
                line(c,[(x,1166+i*57%159),(x+87,1166+i*57%159)],'a6bbc1',4,.51)
        s.put(175,inside)
        s.put(1120,front)
reg(globals(),'home',home,dict(hero=(767,1160),door=(384,955),stairs=(424,1044),cupboard=(1810,986),table=(1150,1170),mum=(1665,1070),window=(1110,985)),
    dict(door=(608,666,1206),plates=(1160,789,1060),table=(1160,682,1440),stairs=(640,807,1270),cupboard=(1900,434,980),lamp=(1150,550,1300),chair=(1420,703,665),cake=(1830,560,695)),
    dict(ben=(900,984,843,1),mum=(1160,1040,887,-1),rufus=(1420,1040,887,-1),stairs=(420,1040,861,1)),tod='dusk')
reg(globals(),'bedroom',bedroom,dict(bed=(1100,1040),floor=(1130,1200),pillow=(1420,1040)),dict(bed=(1170,740,1335),ruby=(979,844,477),window=(1650,445,979)),dict(bed=(1120,1040,748,1)),tod='night')
reg(globals(),'boat',boat,dict(hook=(1810,1060),bunk=(1160,1060)),dict(hook=(1934,484,530),boat=(1200,770,2060),boots=(851,761,717),bunk=(1230,733,1294)),tod='night')
SETS=tuple(sets)
