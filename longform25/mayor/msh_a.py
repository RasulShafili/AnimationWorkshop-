"""Pinewood chapters 1–3, cut at narration word anchors."""
import math
import isets as S
from gcore import X, HT, CAST, Ch, SETS, draw_char, static_set, head_geometry, clamp, ease
from gprops import B, vending, costume, biscuit

GYM, OFFICE, STEPS = 'gym_night', 'office', 'cityhall_steps'
HOME, NIGHT, LUNCH = 'home_kitchen', 'home_kitchen_night', 'cafeteria'
PARK, TV = 'river_park_day', 'studio'


def a(who, x, yf=950, face=0, **pose):
    pose.setdefault("look", (face, .1))
    return dict(who=who, x=x, yf=yf, face=face, **pose)


def fx(draw, *args):
    return lambda f, c: draw(c, *args)


def set_variant(draw, **options):
    return static_set(lambda c, f: draw(c, **options))


def shot(lid, word, set_, camera, cast=(), effects=(), grade='day', **options):
    X(lid, word, set_, camera, cast=cast, fx=effects, grade=grade, **options)


def grip(f, name, hand='r'):
    return f.hands[name]['hands'][hand]


def reach(who, x, yf, tx, ty, face=0, side='r', **pose):
    h = pose.get('height', HT[who])
    return a(who, x, yf, face, motion_yaw=.65*face,
             reach={side: ((tx-x)/h, (ty-yf)/h)}, **pose)


def nachos(c, x, y, scale=1):
    S.oval(c, x, y, 38*scale, 10*scale, 'e9e3d4')
    for dx, dy, col in ((-16, -4, 'f6bc54'), (12, -6, 'e9a741'), (1, -12, 'ffd37d')):
        S.poly(c, [(x+(dx-13)*scale, y+dy*scale), (x+dx*scale, y+(dy-17)*scale),
                   (x+(dx+15)*scale, y+(dy+2)*scale)], col)


def owen_nachos(f, c):
    nachos(c, *grip(f, 'OWEN', 'l'))


def falling_nachos(f, c):
    p = clamp((f.u-.45)/.75)
    nachos(c, 1291+30*p, 747+202*p*p)


def key(c, x, y, size=1):
    c.save()
    c.translate(x, y)
    c.scale(size, size)
    c.rotate(-.40)
    S.box(c, -41, -6, 106, 14, 'e7b444', 6, '9b651f')
    for dx in (35, 55):
        S.box(c, dx, 4, 10, 18, 'e7b444', 2, '9b651f')
    S.oval(c, -47, 0, 23, 21, 'edbd55', '98651e')
    S.oval(c, -47, 0, 9, 8, 'a57231')
    c.restore()


def document(c, x, y, title, signed=False):
    S.box(c, x-91, y-53, 182, 106, 'fff5db', 3, 'b4a07e')
    S.label(c, title, x, y-25, 13)
    for dy in (-12, 0, 12):
        S.path(c, [(x-72, y+dy), (x+52, y+dy)], 'b1a891', 2)
    if signed:
        S.label(c, 'Owen', x+12, y+41, 20, '263c66')
        S.oval(c, x+56, y+32, 10, 10, 'fff5db', '263c66')
        for dx in (-3, 3):
            S.oval(c, x+56+dx, y+29, 1.1, 1.5, '263c66')
        S.path(c, [(x+50, y+33), (x+55, y+38), (x+61, y+34)], '263c66', 1.4)


def stack(c, x, y):
    for dy in (14, 9, 4, 0):
        S.box(c, x-60, y+dy-15, 120, 15, 'f2e7cd', 3, 'b6a687')


def bike(c, x, y, color='a74940', roll=0):
    for dx in (-95, 95):
        S.oval(c, x+dx, y-47, 46, 46, 'c1b7a5', '293442')
        for i in range(0, 12, 2):
            angle = i*math.tau/12+roll
            S.path(c, [(x+dx, y-47), (x+dx+42*math.cos(angle), y-47+42*math.sin(angle))],
                   '777e83', 2)
    S.path(c, [(x-95,y-47),(x-37,y-127),(x+63,y-122),(x+95,y-47),
               (x-4,y-47),(x-37,y-127),(x-95,y-47)], color, 7)
    S.path(c, [(x-37,y-127),(x-45,y-150),(x-67,y-150),
               (x-25,y-150)], '273243', 6)
    S.path(c, [(x+95,y-47),(x+53,y-153),(x+79,y-160)], '273243', 6)
    S.oval(c,x-4,y-47,13,13,'6a6566','303745')


def sign(c, x, y, title, subtitle=''):
    S.box(c, x-117, y-59, 234, 118, 'f1dbac', 7, '79654f')
    S.label(c, title, x, y-3, 23)
    if subtitle:
        S.label(c, subtitle, x, y+29, 16)


def tablet(c,x,y):
    S.box(c,x-160,y+138,320,24,'60544e',6)
    S.box(c,x-237,y-156,474,307,'202a39',18,'7a818a')
    c.save()
    c.rectangle(x-222,y-141,444,221)
    c.clip()
    c.translate(x-222,y-141)
    c.scale(.58,.58)
    c.translate(-642,-435)
    S.office(c)
    p=dict(sit=True,crown='new',motion_yaw=0,reach={'r':(.052,-.17)})
    draw_char(c,CAST['OWEN'],1000,800,329,p)
    costume(c,'OWEN',*head_geometry(1000,800,329,p),1000,800,329,p,behind=False)
    desk_front(None,c)
    desk_document(c,1024,746,'TOWN ORDINANCE',True)
    S.path(c,[(1024,723),(1021,750)],'344066',5)
    c.restore()
    S.oval(c,x+133,y+11,36,34,'2e4057')
    S.poly(c,[(x+123,y-7),(x+123,y+26),(x+150,y+11)],'fff4df')
    S.label(c,'MAYOR TWELVE',x-91,y+119,21,'fff4df')
    S.label(c,'12M views',x+144,y+119,22,'fff4df')


def truck(c, f):
    S.cityhall_steps(c)
    for x in (615, 1350):
        S.oval(c, x, 920, 100, 100, '2e3038')
        S.oval(c, x, 920, 50, 50, 'aaa9a8')
    S.box(c, 397, 489, 1160, 396, 'a7403c', 18, '622d30')
    S.box(c, 415, 519, 570, 259, '952f30', 9)
    for x in range(460,970,30):
        S.path(c, [(x,540),(x,753)], 'bb5751', 3)
    S.box(c, 1035, 535, 460, 252, '79393b', 10)
    S.box(c, 1067, 552, 403, 206, 'b6c5c7', 7)
    S.box(c, 399, 796, 1156, 22, 'e7ddc7', 3)
    S.label(c, 'PINEWOOD FIRE • 1', 718, 850, 36)


def bell(f,c):
    x,y=1295,652
    swing=9*math.sin(f.u*14)
    S.path(c, [(x,551),(x,579),(x+swing,624)], '62534c', 6)
    S.poly(c, [(x+swing-12,y-32),(x+swing+12,y-32),(x+swing+24,y),(x+swing-24,y)], 'e3b55c')
    S.oval(c,x+swing,y+4,6,8,'9a6c3e')


def recess_sign(c, x, y):
    for dx in (-73, 73):
        S.path(c,[(x+dx,y+22),(x+dx,799)],'7c705e',7)
    sign(c,x,y,'RECESS','2 HOURS')


yard_recess_sign = fx(recess_sign,1210,493)
yard_recess_sign.behind = True


def pizza(c,x,y):
    S.oval(c,x,y,70,18,'d49a5e','925839')
    S.oval(c,x,y-4,63,14,'f5cd6c')
    for dx,dy in ((-38,0),(-18,-9),(0,3),(34,-3),(12,-9)):
        S.oval(c,x+dx,y+dy,7,3,'b54b3f')


def dinner_table(f,c):
    S.table(c, 432, 816, 511, 988, 'a67959')
    S.poly(c,[(458,799),(917,799),(954,821),(428,821)],'c8986e')
    for x in (555,690,826):
        S.oval(c,x,811,37,8,'f2e5d1')
        S.oval(c,x,808,18,5,'ab7049')


def studio_desk(f,c):
    S.oval(c,1400,750,250,37,'ad7953')
    S.box(c,1170,748,460,113,'905c50',23)
    S.oval(c,1400,738,250,36,'bd8963')
    S.box(c,1300,722,87,23,'efe3ce',3)


def quarters(c,x,y):
    for k in range(20):
        S.oval(c,x+(k%5)*13,y-(k//5)*5,9,4,'b1b5b8','777e85')


def crane(c,x,y):
    S.path(c,[(x,y),(x,y-342),(x+249,y-342)],'ba843c',12)
    for dy in range(20,320,40):
        S.path(c,[(x-19,y-dy),(x+19,y-dy-29),(x-19,y-dy-39)],'ba843c',5)
    S.path(c,[(x+192,y-342),(x+192,y-207)],'4e4947',3)
    S.box(c,x+167,y-207,50,20,'727b84',3)


def tree(c,x,y,scale=1):
    c.save(); c.translate(x,y); c.scale(scale,scale); x=y=0
    S.box(c,x-22,y-90,44,78,'6e5140',5)
    for i in range(3):
        top=y-338+i*72
        w=62+i*31
        S.poly(c,[(x,top),(x-w,top+120),(x+w,top+120)], '3b7259')
    for dx,dy in ((-37,-147),(11,-220),(58,-118),(-52,-102)):
        S.oval(c,x+dx,y+dy,9,9,'dcb355')
    c.restore()


def stubbs_photo(c,x,y):
    S.path(c,[(x+86,y+12),(x+146,y+93),(x-125,y+93)],'6b4a39',9)
    S.box(c,x-119,y-86,238,172,'e8d4a8',5)
    S.box(c,x-107,y-73,214,115,'9eaba2',4)
    S.oval(c,x,y-12,47,38,'bf824c')
    for d in (-1,1):
        S.poly(c,[(x+d*42,y-7),(x+d*43,y-60),(x+d*12,y-38)],'bf824c')
        S.oval(c,x+d*18,y-18,7,7,'675b3d')
    S.label(c,'STUBBS • TALKEETNA',x,y+65,15)


def desk_front(f,c):
    S.box(c,652,750,685,173,'956248',7)
    S.box(c,685,793,619,102,'ac7953',6)
    S.box(c,630,749,727,29,'a4704a',4)


def desk_document(c,x,y,title,signed=False):
    c.save()
    c.translate(x,y)
    c.scale(1,.48)
    document(c,0,0,title,signed)
    c.restore()


def seated_cab(f,c):
    S.box(c,1178,688,84,81,'65777d',10)
    S.box(c,1172,752,103,28,'788a8d',7)

seated_cab = B(seated_cab)

def cab_door(f,c):
    S.box(c,1049,763,451,93,'a7403c',8)
    S.box(c,1410,779,59,12,'d5c3a9',5)


@static_set
def bowling(c,f):
    S.interior(c,645,'877f91','514d63','b78a64')
    for x in (118,536,954,1372):
        S.box(c,x,455,404,190,'514c69',15)
        S.box(c,x+16,478,369,146,'373649',11)
        S.poly(c,[(x+18,644),(x+384,644),(x+474,1040),(x-53,1040)],'dca878')
        for j in range(3):
            dx=x+170+j*29
            S.oval(c,dx,625,10,20,'e9dece')
            S.oval(c,dx,610,6,8,'e9dece')
    sign(c,960,298,'PINEWOOD LANES')
    bags=('746774','7d8383','9b857e','746f66','8b8066')
    for j,(y,k) in enumerate(((720,.56),(803,.75),(897,.95),(1001,1.10))):
        for i in range(7):
            x=285+i*221+(45 if j%2 else 0)
            c.save()
            c.translate(x,y)
            c.rotate((i%3-1)*.13)
            c.scale(k,k)
            S.oval(c,0,6,90,18,'a17358')
            S.box(c,-83,-34,174,48,bags[(i+j)%len(bags)],19,'514b50')
            S.oval(c,-61,-24,24,25,'29252e')
            S.path(c,[(-71,-24),(-66,-26),(-61,-24)],'ecdcd9',2)
            S.path(c,[(-58,-24),(-53,-26),(-48,-24)],'ecdcd9',2)
            for d in (-18,9,36,63):
                S.path(c,[(d+2,-30),(d,12)],'b1a394',2)
            c.restore()




@static_set
def parking(c,f):
    S.cityhall_steps(c)
    S.box(c,507,341,909,329,'b1a39c',6)
    S.box(c,545,384,829,283,'c4b7af',5)
    sign(c,960,468,'PINEWOOD HOSPITAL')
    S.poly(c,[(292,765),(1510,765),(1920,1080),(0,1080)],'7d8087')
    for x in (530,860,1190,1520):
        S.path(c,[(x,798),(x+60,1065)],'eee5d0',7)
    S.path(c,[(1260,785),(1260,685)],'686c73',9)
    sign(c,1260,656,'RESERVED','OWEN’S MOM')


def pen(f,c):
    x,y=grip(f,'OWEN')
    S.path(c,[(x+3,y-19),(x,y),(x-3,y+19)],'344066',4)
    S.oval(c,x,y,11,10,'edc09c','9b734e')


@B
def stool(f,c):
    S.table(c,1057,762,103,828,'b68358')


def washing(f,c):
    x,y=grip(f,'OWEN','l')
    S.oval(c,x-14,y+4,27,8,'e7e1ce','80918f')
    S.box(c,x-6,y-5,13,8,'d3a946',3)
    for dx,dy in ((-19,-6),(-5,-15),(7,-9)):
        S.oval(c,x+dx,y+dy,4,3,'eff4f3')


@static_set
def audience(f,c):
    for i,x in enumerate((96,231,1681,1820)):
        y=1010+(i%2)*37
        S.oval(c,x,y,53,65,'413945')
        for d in (-1,1):
            S.path(c,[(x+d*38,y+40),(x+d*64,y-50+10*math.sin(f.u*15+i))],'625758',19)


office_spin = set_variant(S.office_art, show_chair=False)
pre_fest = set_variant(S.river_park_day, slide=False, stage=False)

@static_set
def texastown(c,f):
    S.gradient(c,0,0,1920,1080,'80b6cd','e3c997')
    S.clouds(c)
    S.poly(c,[(0,648),(385,568),(880,638),(1248,570),(1920,625),(1920,1080),(0,1080)],'c9aa71')
    S.poly(c,[(790,774),(1030,774),(1395,1080),(483,1080)],'b68b61')
    for i in range(46):
        x=(i*227)%1920
        y=654+(i*83)%383
        S.path(c,[(x-8,y-11),(x,y),(x+9,y-14)],'9e874f',3)
    for x in (405,525):
        S.path(c,[(x,401),(x-14,731)],'535959',10)
    S.path(c,[(400,470),(512,673),(519,472),(394,674)],'666763',6)
    S.box(c,364,329,199,105,'92938c',28)
    S.oval(c,463,331,96,27,'a8a899')
    S.label(c,'CRABB, TX',463,395,28)
    S.box(c,701,582,430,191,'c3a484',5)
    S.poly(c,[(667,588),(911,472),(1161,588)],'77655a')
    S.label(c,'TOWN HALL',917,569,29)
    S.box(c,878,637,78,132,'66564e',5)
    for x in (748,1010):
        S.box(c,x,627,66,70,'8c9992',3)
        S.path(c,[(x+33,629),(x+33,695)],'e2cfb2',5)
    S.box(c,828,758,172,17,'886c57',3)
    S.path(c,[(1134,848),(1134,930),(1277,930),(1277,848)],'78654f',8)
    sign(c,1204,794,'BRIAN ZIMMERMAN','1983')


@static_set
def skatepark(c,f):
    S.gradient(c,0,0,1920,1080,'75b7d0','d0c5ae')
    S.clouds(c)
    S.box(c,0,680,1920,410,'aaa3a1',2)
    for x in range(0,1920,100):
        S.path(c,[(x,646),(x,741)],'5d6865',6)
    S.path(c,[(0,653),(1920,653)],'697b78',7)
    for x,y in ((115,670),(1710,679),(1820,696)):
        S.tree(c,x,y,.72)
    c.move_to(260,720);c.curve_to(340,721,361,967,570,976)
    c.line_to(1300,976);c.curve_to(1495,968,1490,755,1618,698)
    c.line_to(1618,1001);c.line_to(260,1001);c.close_path()
    S.finish(c,'b28767','655959',4)
    c.move_to(260,720);c.curve_to(340,721,361,967,570,976)
    c.line_to(1300,976);c.curve_to(1495,968,1490,755,1618,698)
    c.set_source_rgb(.89,.82,.73);c.set_line_width(10);c.stroke()
    S.path(c,[(596,859),(596,802),(824,802),(824,859)],'5d6870',10)
    S.path(c,[(1015,664),(1015,735),(1207,735),(1207,665)],'626562',7)
    sign(c,1111,621,'SKATE PARK')


def skateboard_x(f):
    return 1020+200*ease(f.p)


@B
def skateboard(f,c):
    x=skateboard_x(f)
    S.path(c,[(x-57,951),(x-47,960),(x+55,960),(x+66,950)],'8a4c47',9)
    for d in (-40,42):
        S.oval(c,x+d,969,8,8,'514851')


@static_set
def station(c,f):
    S.interior(c,739,'c4cbd0','919ea7','8b8984',False)
    for x in (135,1645):
        S.box(c,x,265,211,461,'5f6b76',7)
        S.box(c,x+34,331,139,151,'8da7b1',5)
    S.box(c,572,265,456,152,'4d5d68',10)
    S.poly(c,[(615,290),(668,290),(668,338),(642,361),(615,338)],'d6b976')
    S.label(c,'PINEWOOD POLICE',828,344,28,'f1e1c8')
    vending(c,1370,934)
    S.box(c,1275,344,190,35,'a33f38',5)
    S.label(c,'CANDY',1370,371,24,'fff4d3')


def station_counter(f,c):
    S.table(c,426,755,577,956,'80756f','615c5b')
    S.box(c,454,780,513,135,'716a68',6)
    S.label(c,'FRONT DESK',703,862,26,'eee1cb')


@static_set
def christmas_office(c,f):
    S.office(c)
    c.save()
    c.rectangle(650,126,755,463)
    c.clip()
    tree(c,1031,651,3.2)
    c.restore()
    for x in (650,1405):
        S.box(c,x-4,126,8,463,'f8edda',1)
    S.box(c,1023,126,10,463,'f8edda',1)
    S.box(c,650,338,755,9,'f8edda',1)


@static_set
def sidewalk(c,f):
    SETS['street'](c,1920,1350)
    c.set_source_rgb(*S.C('b8b4a8'))
    c.rectangle(1287,896,81,88)
    c.fill()


def bike_x(f):
    return 990+390*ease(f.p)


def pedal(f,side):
    phi=f.u*7+(math.pi if side=='l' else 0)
    return 23*math.cos(phi), 17*math.sin(phi)


@B
def moving_bike(f,c):
    x=bike_x(f)
    for d in (-119,119):
        S.oval(c,x+d,946,33,6,"979386")
    c.save();c.translate(x,945);c.scale(1.25,1.25)
    bike(c,0,0,roll=(x-990)/58)
    S.path(c,[(69,-155),(84,-170),(94,-169)],'273243',5)
    c.restore()
    for side in ('l','r'):
        dx,dy=pedal(f,side)
        S.path(c,[(x-5,885),(x-5+dx,885+dy)],'48454a',5)
        S.path(c,[(x-13+dx,885+dy),(x+3+dx,885+dy)],'343641',5)


def ride_ankles(f):
    return {side: ((dx+49)/395,(885+dy-4-849)/395)
            for side in ('l','r') for dx,dy in (pedal(f,side),)}


def ticket(f,c):
    x,y=grip(f,'OWEN')
    S.box(c,x-3,y-8,110,64,'f4db9d',4)
    S.label(c,'TICKET',x+52,y+16,15)
    S.label(c,'$100',x+52,y+40,18)
    S.oval(c,x,y,6,7,'edc09c')
    dx,dy=grip(f,'DEX','l')
    S.oval(c,dx,dy,7,8,'d3a280')


# Election night.
gym_wait = set_variant(S.gym_night, lines=('COUNTING BALLOTS',))
gym_first = set_variant(S.gym_night, lines=('GRIMSBY 312',))
ow = a('OWEN', 1070)
kai = a('KAI', 1260, face=-.3)
grim = a('GRIMSBY', 840, face=.27)
rosie = a('ROSIE', 1445, 968)
eat = reach('OWEN',1070,950,1028,755,side='l',emo='smile')
shot('c01_n1',None,gym_wait,(1140,600,1.04),(eat,kai),(owen_nachos,),off=-.7)
shot('c01_n1','eating',gym_wait,(1120,710,3.15),(eat,kai),(owen_nachos,))
shot('c01_n1','screen',gym_wait,(1080,595,1.03),(ow,kai))
shot('c01_n1','Grimsby',gym_first,(960,385,2.10))
shot('c01_n1','You',GYM,(960,395,2.25))
shot('c01_n2',None,GYM,(1170,764,1.81),(a('OWEN',1070,face=.35),kai))
shot('c01_n2','dared','school_gate',(1200,725,1.7),(a('OWEN',1120),a('KAI',1325,act='point',direction=-1)),grade='flash')
def campaign_poster(f,c):
    sign(c,1262,773,'FREE PIZZA','PROBABLY.')
    for side in ('l','r'):
        x,y=grip(f,'KAI',side)
        S.oval(c,x,y,8,9,'ab7755')

holder = a('KAI',1262,965,motion_yaw=0,reach={'l':(-.35,-.58),'r':(.35,-.58)})
shot('c01_n2','poster',gym_wait,(1090,614,1.13),(holder,),(campaign_poster,),grade='flash')
shot('c01_n3',None,STEPS,(949,470,1.68),(a('GRIMSBY',951,746),),grade='flash')
shot('c01_n3','boring',GYM,(689,756,1.76),(a('CROWD',556,932,blink=1,lean=-.11),grim))
shake = (reach('GRIMSBY',865,955,977,783,.6),reach('OWEN',1070,950,977,783,-.6,side='l'))
shot('c01_n3','walks',GYM,(990,680,1.57),shake)
shot('c01_grim1',None,GYM,(948,588,1.48),shake)
key_pose=(reach('GRIMSBY',855,955,965,770,.5),reach('OWEN',1065,950,965,770,-.45,side='l'))
shot('c01_n4',None,GYM,(960,743,2.33),key_pose,(fx(key,967,770,.92),))
ow_key=reach('OWEN',1065,950,1015,785,side='l')
shot('c01_n4','heavier',GYM,(1060,710,2.72),(ow_key,),(fx(key,1015,785,.93),))
shot('c01_n4','sister',GYM,(1320,773,1.95),
     (ow_key,reach('KAI',1260,950,1291,747,emo='shock'),a('ROSIE',1445,968,act='jump',duration=1.1,emo='shock')),
     (fx(key,1015,785,.93),falling_nachos))
shot('c01_n5',None,GYM,(1060,720,2.9),(ow_key,),(fx(key,1015,785,.93),))
shot('c01_n5','mayor',GYM,(1000,537,1.15),(grim,ow_key,kai,rosie),(fx(key,1015,785,.93),))

# The perks, the paperwork, and dinner.
desk_owen = reach('OWEN',1000,800,1015,739,face=.05,sit=True,nochair=True)
doris = reach('DORIS',1227,824,1164,665,face=-.5,side='l')

@B
def rolling_chair(f,c):
    x=1010+15*math.sin(f.u*math.tau)
    c.save()
    c.translate(x,0)
    c.scale(.86+.14*abs(math.cos(f.u*5.5)),1)
    S.spinning_chair(c,0,1048)
    c.restore()

def spin(f):
    return 1010+15*math.sin(f.u*math.tau)

paperwork=(desk_owen,doris)
papers=fx(stack,1164,655)
shot('c02_n1',None,STEPS,(960,540,1),(a('OWEN',960,952,act='wave'),))
shot('c02_n2',None,OFFICE,(960,540,1),(a('OWEN',1460,945,face=-.6),))
shot('c02_n2','chair',office_spin,(1010,809,1.85),
     (a('OWEN',spin,1027,sit=True,nochair=True,emo='smile'),),(rolling_chair,))
shot('c02_n2','spin',office_spin,(1010,809,2.02),
     (a('OWEN',spin,1027,sit=True,nochair=True,face_path=lambda f: .68*math.sin(f.u*5.5),
        ll_path=lambda f: (.25*math.sin(f.u*5.5),0), rl_path=lambda f: (.25*math.sin(f.u*5.5),0),emo='shock'),),(rolling_chair,))
def mop(f,c):
    x,y=grip(f,'JANITOR')
    top_x=x+(64*74)/(951-y)
    S.path(c,[(top_x,y-74),(x-64,951)],'83684a',8)
    S.oval(c,x-76,956,63,14,'786a57','655744')
    S.path(c,[(x-122,954),(x-99,951),(x-85,954)],'baa28a',3)
    S.oval(c,x-64,950,34,9,'dfd2b7','87745b')
    for dx in range(-24,25,8):
        S.path(c,[(x-64,943),(x-64+dx,951)],'aa997d',2)
shot('c02_n2','cleans',OFFICE,(1122,771,1.62),
     (a('OWEN',903,951,emo='sad'),reach('JANITOR',1283,950,1198,758,face=-.5,side='r')),(mop,))
shot('c02_n3',None,OFFICE,(1065,620,1.55),paperwork,(desk_front,papers,))
shot('c02_n3','stack',OFFICE,(1150,705,2.15),paperwork,(desk_front,papers,))
shot('c02_n3','sign',OFFICE,(1015,787,3.92),(desk_owen,),(desk_front,fx(desk_document,1005,749,'TOWN ORDINANCE'),pen,))
shot('c02_n3','smiley',OFFICE,(1005,768,4.25),(),(fx(desk_document,1005,749,'TOWN ORDINANCE',True),))
shot('c02_n4',None,LUNCH,(950,615,1.42),(a('OWEN',1037,954),),(fx(sign,1090,469,'PIZZA FRIDAY'),fx(pizza,886,652)))
shot('c02_n4','Pizza',LUNCH,(901,658,2.58),(),(fx(pizza,886,652),))
shot('c02_n4','second','playground',(1200,645,1.4),(a('OWEN',1090),a('KAI',1310,act='jump',duration=1.2)),
     (yard_recess_sign,))
shot('c02_kai1',None,LUNCH,(1080,696,2.32),(a('OWEN',980),a('KAI',1165,face=-.55)))
bike_shot=fx(bike,1235,943)
def ride_x(f):
    return bike_x(f)-54

ride = a('DEX',ride_x,849,motion_yaw=1.05,sit=True,nochair=True,
         reach={'r':(.385,-.26),'l':(.431,-.29)},ankles_path=ride_ankles)
shot('c02_n5',None,sidewalk,(1190,729,1.4),(ride,),(moving_bike,))
shot('c02_n5','ticket',STEPS,(1120,753,2.1),
     (reach('OWEN',1015,950,1105,776),reach('DEX',1270,950,1213,806,side='l')),
     (bike_shot,ticket))
shot('c02_n5','quarters',LUNCH,(897,706,2.18),(reach('DEX',963,854,908,651,side='l',sit=True),),(fx(quarters,881,651),))
shot('c02_n5','lunch',LUNCH,(903,659,3.1),(),(fx(quarters,881,651),))
mom=a('MOM',1350,827,face=-.42)
dishes = reach('OWEN',1110,762,1090,599,face=-.45,side='l')
shot('c02_n6',None,HOME,(1110,575,1.38),(dishes,mom),(stool,washing))
shot('c02_n6','dishes',HOME,(1100,590,2),(dishes,mom),(stool,washing))
shot('c02_owen1',None,HOME,(1190,597,1.85),(dishes,mom),(stool,washing))
shot('c02_mom1',None,HOME,(1330,551,2.34),(dishes,mom),(stool,washing))
rosie_bell=reach('ROSIE',1223,811,1292,649,.4,sit=True,nochair=True)
shot('c02_n7',None,truck,(1010,634,1.19),(rosie_bell,),(seated_cab,bell,cab_door))
shot('c02_n7','bell',truck,(1250,653,2.57),(rosie_bell,),(seated_cab,bell,cab_door))
shot('c02_n7','firemen',truck,(1300,705,1.38),(rosie_bell,a('FIREFIGHTER',1555,981,face=-.4),a('OWEN',1705,991,face=-.5)),(seated_cab,bell,cab_door))
shot('c02_n8',None,'owen_room',(1300,770,1.47),(reach('ROSIE',1260,948,1347,760,.45,glitter=True),),
     (fx(S.crown,1358,768,.44,'new'),),grade='midnight')
shot('c02_n8','glitter','owen_room',(1270,730,3.22),(reach('ROSIE',1209,913,1300,754,.19,glitter=True),),(fx(S.box,1250,759,270,26,'ac7852',5),fx(S.crown,1358,760,.52,'new'),),grade='midnight')
crowned=a('OWEN',1000,955,crown='new')
shot('c02_n8','meeting',OFFICE,(1070,680,1.62),(crowned,a('DORIS',1255,941,face=-.3),))
shot('c02_n9',None,OFFICE,(1120,668,1.25),(crowned,a('KAI',1460,943,face=-.66)))
shot('c02_n9','chair',OFFICE,(1150,713,1.55),(crowned,a('KAI',1440,950,face=-.4)),
     (B(fx(S.chair,1210,966,345)),))
shot('c02_kai2',None,OFFICE,(1405,672,1.9),(crowned,a('KAI',1400,943,face=-.43)))
shot('c02_n10',None,OFFICE,(1000,675,2.47),(dict(crowned,emo='shock'),))
shot('c02_n11',None,pre_fest,(1070,656,1.26),(a('DAD',1048,804,hard_hat=True,hold='book'),))
shot('c02_n11','pipes',pre_fest,(1010,592,1.78),(a('DAD',1110,770,hard_hat=True,la=(-1.42,-.12),face=-.43),))
dad = a('DAD',555,911,face=.20,sit=True)
dinner = (dad,a('OWEN',705,913,sit=True),a('MOM',862,913,face=-.3,sit=True))
shot('c02_n11','dinner',NIGHT,(706,695,1.42),dinner,(dinner_table,),grade='midnight')
shot('c02_dad1',None,NIGHT,(580,660,2.1),dinner,(dinner_table,),grade='midnight')
shot('c02_n12',None,set_variant(S.river_park_day,crack=True,slide=False,stage=False),(1043,578,2.12))
shot('c02_n13',None,'street',(1225,682,1.51),(a('OWEN',1180),),grade='flash')
shot('c02_n13','Zimmerman',texastown,(835,584,1.27),
     (a('CROWD',865,943,height=306,act='wave'),),grade='flash')
shot('c02_n13','old',OFFICE,(1000,667,2.2),(crowned,),n=2)
shot('c02_n14',None,skatepark,(1020,650,1.20),(a('OWEN',skateboard_x,966,face=.5,
     ll=(-.13,.04),rl=(.15,-.03),la=(-.62,0),ra=(.71,0)),),(skateboard,))
shot('c02_n14','candy',station,(1030,599,1.22),(a('OFFICER',721,853),a('OWEN',1105,976,crown='new')),
     (station_counter,))
shot('c02_n14','Christmas',christmas_office,(985,540,1.09),(a('OWEN',1430,969,face=-.51),))

@static_set
def tourists(c,f):
    S.cityhall_steps(c)
    S.box(c,-3,970,1927,120,'777981',1)
    S.path(c,[(0,969),(1920,969)],'b0a798',8)
    for x in range(35,1920,185):
        S.path(c,[(x,1045),(x+82,1045)],'d8cb9f',6)
    rows=[]
    for j in range(9):
        feet=665+j*46
        height=68+j*24
        step=int(height*.51)
        positions=tuple(x for x in range(90+(j%2)*40,1830,step)
                        if not (j>=7 and 840<x<1020)
                        and not (720<feet<935 and 1370<x<1680))
        rows.append((feet,height,positions))
    S.crowd_bank(c,734,rows)


@static_set
def dining_room(c,f):
    S.interior(c,725,'dbc6a8','bda081','978474')
    S.window(c,680,194,614,376)
    for x in (258,1532):
        S.box(c,x,337,133,173,'886054',5)
        S.box(c,x+10,347,113,151,'efdfc2',4)
        S.label(c,'MENU',x+66,381,19)
        for y in (400,423,446,469):
            S.path(c,[(x+29,y),(x+105,y)],'977e70',3)
    for x in (503,1396):
        S.path(c,[(x,0),(x,193)],'535260',5)
        S.poly(c,[(x-43,234),(x-22,190),(x+22,190),(x+43,234)],'90605a')
    S.table(c,1246,699,465,825,'a17c63')


def dinner_guests(f,c):
    S.table(c,654,790,632,971,'a67658')
    S.poly(c,[(701,763),(1239,763),(1296,799),(643,799)],'dbc1a4')
    for x,y in ((792,781),(960,784),(1094,781)):
        S.oval(c,x,y,39,12,'fff0d4')
        S.oval(c,x,y-2,24,7,'b5754b')
    for who in ('CROWD','CREW'):
        x,y=grip(f,who)
        S.path(c,[(x,y),(x+10,y-41)],'8c8d90',4)
        S.oval(c,x+10,y-42,5,7,'b58355')
    biscuit(c,1315,940,224,'sit',f.u,-1)


def pajama_costume(f,c):
    for who in ('CROWD','DORIS','CREW'):
        x,hy,r=f.hands[who]['head']
        yf=978
        S.box(c,x-.66*r,hy+.91*r,1.32*r,2.31*r,'a2948e',7)
        for d in (-.47,-.235,0,.235,.47):
            S.path(c,[(x+d*r,hy+1.05*r),(x+d*r,hy+3.11*r)],'665f64',.07*r)
        for side in (-1,1):
            sx=x+side*.57*r
            for dx in (-.11,.11):
                S.path(c,[(sx+dx*r,yf-2.19*r),(sx+dx*r,yf-.33*r)],'817478',.065*r)
    sign(c,1403,474,'PAJAMA DAY')


PAJAMAS = Ch('CROWD','a2948e',pants='ab9e98',shoes='857068')
ONESIE = Ch('CROWD','938176',pants='938176',shoes='877568')

def onesie(f,c):
    x,y,r=f.hands['CROWD']['head']
    color='938176'
    for dx in (-.65,.65):
        S.oval(c,x+dx*r,y-.85*r,.34*r,.34*r,color,'63554d')
        S.oval(c,x+dx*r,y-.86*r,.17*r,.18*r,'b39b8a')
    c.new_path()
    c.arc(x,y,r*.98,math.pi*1.06,math.pi*1.94)
    c.set_source_rgb(.60,.53,.48);c.set_line_width(.19*r);c.stroke()
    S.box(c,x-.72*r,y+.88*r,1.44*r,2.35*r,color,9)
    S.oval(c,x,y+2.17*r,.58*r,.87*r,'c3ab96')
    S.poly(c,[(x-.18*r,y+1.03*r),(x+.18*r,y+1.03*r),(x+.09*r,y+1.35*r),
              (x+.18*r,y+2.27*r),(x,y+2.46*r),(x-.18*r,y+2.27*r),(x-.09*r,y+1.35*r)],'51414a')
    S.box(c,x+.21*r,y+1.51*r,.47*r,.28*r,'e9ddc7',3)
    S.label(c,'MANAGER',x+.45*r,y+1.71*r,.107*r)


@static_set
def bank(c,f):
    S.gradient(c,0,0,1920,1080,'84bcd0','d9d3c2')
    S.box(c,234,246,1452,483,'827c77',8)
    S.box(c,209,228,1502,32,'625d5e',5)
    for x in range(253,1660,47):
        S.path(c,[(x,267),(x,279)],'5f5a5b',3)
    for x in (339,615,1109,1385):
        S.box(c,x,416,174,213,'474c57',4)
        S.box(c,x+9,426,156,190,'7c9ba8',4)
        S.path(c,[(x+16,575),(x+154,457)],'a9c2c8',5)
    S.box(c,852,403,217,323,'454751',7)
    for x in (861,963):
        S.box(c,x,416,98,303,'8b9aa4',4)
        S.path(c,[(x+62,565),(x+62,626)],'d6c1a1',7)
    S.box(c,734,290,452,90,'514d50',8)
    S.label(c,'PINEWOOD BANK',960,346,39,'f5e3c9')
    S.box(c,0,726,1920,361,'c5b9a7',1)
    for x in range(0,1930,190):
        S.path(c,[(x,726),(x-30,1080)],'aa9c8d',3)
    for x in (246,1654):
        S.box(c,x-53,718,106,104,'817062',7)
        S.oval(c,x,691,66,48,'718163')


def construction_workers(c,f):
    rows=((793,123,(277,381,903,1087,1221,1380,1500,1610,1711)),
          (887,186,(203,408,603,791,1028,1294,1529,1742)),
          (983,248,(330,635,1117,1447,1680)))
    for j,(yf,h,positions) in enumerate(rows):
        for i,x in enumerate(positions):
            worker=S.EXTRAS[(i+j)%len(S.EXTRAS)]
            p={'face':(.38 if i%2 else -.42),'ra':(.74,.25) if i%3==0 else (.08,0)}
            draw_char(c,worker,x,yf,h,p,f.t)
            r=.15*h
            hy=yf-.85*h
            S.oval(c,x,hy-.78*r,.92*r,.43*r,'c8a353','806738')
            S.box(c,x-r,hy-.80*r,2*r,.22*r,'e4c47d',3)


def building_site(c,f):
    S.river_park_day(c,stage=False,construction=True)
    for x,y,scale in ((218,659,1.47),(1435,720,1.50)):
        c.save();c.translate(x,y);c.scale(scale,scale)
        crane(c,0,0)
        c.restore()
    construction_workers(c,f)


# Viral fame and the decision to build the slide.
signed=fx(desk_document,1005,749,'TOWN ORDINANCE',True)
signed_owen=dict(desk_owen,crown='new')
report=a('REPORTER',1173,945,face=-.58,hold='phone_out')
shot('c03_n1',None,STEPS,(960,540,1),(a('OWEN',958,935,crown='new'),))
shot('c03_n2',None,OFFICE,(1005,649,1.44),(signed_owen,a('CROWD',1463,930,face=-.4,hold='phone_out')),(desk_front,signed,pen,))
shot('c03_n2','morning','owen_room',(1225,722,2.25),(),(fx(tablet,1225,722),))
shot('c03_n2','internet','owen_room',(1225,722,2.77),(),(fx(tablet,1225,722),))
shot('c03_n3',None,STEPS,(1070,667,1.52),(crowned,report))
shot('c03_n3','Alaska',OFFICE,(1030,735,2.57),(),(fx(stubbs_photo,1030,656),),grade='flash')
shot('c03_n3','happy',STEPS,(1000,677,2.27),(dict(crowned,emo='smile'),report))
crowd_steps= tourists
shot('c03_n4',None,crowd_steps,(960,540,1))
shot('c03_n4','tourists',crowd_steps,(925,704,1.35),(a('OWEN',914,952,crown='new'),))
shot('c03_n4','hotel','street',(1270,640,1.43),(a('CROWD',1070),a('CREW',1240)),(fx(sign,1480,543,'PINEWOOD HOTEL','NO VACANCY'),))
shot('c03_n4','bowling',bowling,(960,640,1.14))
shot('c03_n5',None,dining_room,(1010,671,1.43),
     (reach('CROWD',793,887,823,717,.35,sit=True),
      reach('CREW',1097,887,1064,744,-.35,sit=True,side='l',
            reach_path=lambda f:{'r':(-.025,-.45),'l':(-.09,-.30)})),
     (dinner_guests,))
shot('c03_n5','Wednesday',STEPS,(1007,691,1.48),
     (a('CROWD',770,978,wardrobe=PAJAMAS),a('DORIS',1035,978,wardrobe=PAJAMAS),a('CREW',1309,978,wardrobe=PAJAMAS)),(pajama_costume,))
shot('c03_n5','bank',bank,(968,615,1.32),(a('CROWD',967,963,wardrobe=ONESIE),),(onesie,))
guest=a('OWEN',485,831,face=.38,motion_yaw=.93,sit=True,nochair=True,
        seat_contact=.80,ankles={'l':(.116,.111),'r':(.263,.117)},
        reach={'l':(.109,-.219),'r':(.249,-.213)})
host=a('HOST',1400,812,face=-.56,sit=True,nochair=True)
shot('c03_n6',None,TV,(890,652,1.21),(guest,host),(studio_desk,),grade='midnight')
shot('c03_n6','host',TV,(1340,588,1.85),(guest,host),(studio_desk,),grade='midnight')
shot('c03_owen2',None,TV,(535,681,1.77),(guest,host),(studio_desk,),grade='midnight')
shot('c03_n7',None,TV,(919,637,1.15),(dict(guest,emo='smile'),host),(studio_desk,audience),grade='midnight')
shot('c03_n7','hundred',PARK,(835,549,1.09))
shot('c03_n7','Fest',PARK,(1450,561,1.65))
shot('c03_n8',None,parking,(1170,688,1.34),(a('MOM',1100,933),))
shot('c03_n8','haircut',HOME,(1230,642,1.8),(a('OWEN',1110,867,crown='new'),a('MOM',1340,866,face=-.46)))
folder=a('GRIMSBY',1255,937,face=-.45,motion_yaw=-.29,
         reach={'l':(-.22,-.48),'r':(-.045,-.43)})

def river_folder(f,c):
    lx,ly=grip(f,'GRIMSBY','l')
    rx,ry=grip(f,'GRIMSBY','r')
    S.poly(c,[(lx,ly-51),(lx+32,ly-51),(lx+42,ly-43),(rx+2,ly-43),
              (rx+2,ry+24),(lx,ry+24)],'c69a60','816344')
    S.label(c,'LEVEE',.5*(lx+rx),ly-13,16)
    for x,y in ((lx,ly),(rx,ry)):
        S.oval(c,x,y,8,9,'dcb596')

shot('c03_n9',None,OFFICE,(1130,626,1.36),(crowned,folder),(river_folder,))
shot('c03_n9','river',OFFICE,(1232,693,2.36),(crowned,folder),(river_folder,))
shot('c03_owen3',None,OFFICE,(1010,667,2.08),(dict(crowned,emo='neutral',bubble_side=-1),folder),(river_folder,))
shot('c03_n10',None,OFFICE,(1101,660,1.59),(signed_owen,doris),(desk_front,papers,))
shot('c03_n10','river',OFFICE,(1010,759,3.58),(),(fx(desk_document,1010,750,'RIVER FUND → FUN FUND'),))
shot('c03_n10','smiley',OFFICE,(1010,770,4.16),(),(fx(desk_document,1010,750,'RIVER FUND → FUN FUND',True),))
shot('c03_n11',None,building_site,(960,540,1))
shot('c03_n11','cranes',building_site,(969,550,1.09))
shot('c03_n11','country','owen_room',(1225,723,2.45),(),(fx(S.box,1010,771,405,27,'785a43',8),fx(S.screen,1010,553,430,226,('SLIDE CONSTRUCTION',), 'LIVE • PINEWOOD'),))
shot('c03_n12',None,OFFICE,(1170,662,2.05),(doris,),(desk_front,papers,))
shot('c03_n12','one',OFFICE,(1010,757,4.08),(),(fx(desk_document,1010,750,'RIVER FUND → FUN FUND',True),),grade='sad')
