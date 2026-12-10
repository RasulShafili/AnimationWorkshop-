"""Pinewood chapters 4–6, from the canceled bus to the office couch."""
import math
from gcore import X, CAST, Ch, ease, draw_char, head_geometry, SETS
from gprops import B, costume
from msh_a import a, fx, grip, reach, sign, desk_document, desk_front, dinner_table, dinner, guest, host, studio_desk, audience
from gcore import static_set
import isets as S

RAIN = 'bus_stop_rain'
OFFICE = 'office'
SLIDE_OFFICE = 'office_slide'
CANTEEN = 'cafeteria'
TV = 'studio'
NIGHT = 'midnight'

KAI_MOM = Ch('CROWD','918275',hair='curly',hair_col='43342d',head='3a2a24')
BRUCE = Ch('CROWD','4d4847',hair='cap',hair_col='3f3a37')
DRIVER = Ch('CREW','6a625b',hair='cap',hair_col='534941')


def shot(lid, word, set_, cam, cast=(), effects=(), grade='day', **kw):
    X(lid, word, set_, cam, cast=cast, fx=effects, grade=grade, **kw)


@static_set
def plain_stop(c,f):
    S.bus_stop_rain(c)
    S.halo(c,666,235,570,'ffdfa0',.16)


def vehicle(c, x, y, transit=False):
    w=607 if transit else 692
    h=292 if transit else 161
    paint='c29b5b' if transit else '333039'
    for dx in (-w*.34,w*.34):
        S.oval(c,x+dx,y-43,43,44,'39343b')
        S.oval(c,x+dx,y-43,22,23,'a69c93')
    S.box(c,x-w/2,y-h,w,h-31,paint,18,'4b4341')
    if transit:
        for dx in (-247,-132,-17,98):
            S.box(c,x+dx,y-h+25,104,109,'546578',5,'343f4e')
        S.box(c,x+216,y-h+24,66,188,'95928d',5)
        S.box(c,x+226,y-h+35,45,95,'546578',4)
        S.path(c,[(x-w/2,y-120),(x+w/2,y-120)],'78584a',9)
        S.label(c,'PINEWOOD TRANSIT',x-45,y-91,27)
        S.box(c,x-45,y-h+9,70,41,'3d3c46',6)
        S.label(c,'7',x-10,y-h+41,31,'f7d484')
    else:
        S.poly(c,[(x-278,y-h+27),(x-208,y-h-66),(x+165,y-h-66),
                  (x+260,y-h+26)],paint,'23212a')
        for dx,w_ in ((-197,119),(-64,133),(85,127)):
            S.poly(c,[(x+dx,y-h+12),(x+dx+17,y-h-48),
                      (x+dx+w_-16,y-h-48),(x+dx+w_,y-h+12)],'657383')
        S.path(c,[(x-265,y-98),(x+277,y-98)],'928886',4)
        for dx in (-77,75,202):
            S.path(c,[(x+dx,y-88),(x+dx+23,y-88)],'c4b4a5',4)
    S.box(c,x+w/2-27,y-92,26,16,'e6d2a5',4)
    S.box(c,x-w/2+2,y-92,24,16,'ae6259',4)


@static_set
def bus(c,f):
    plain_stop(c,f)
    c.save()
    c.translate(1320,1050)
    c.scale(1.99,2.60)
    vehicle(c,0,0,True)
    c.restore()


@static_set
def dashboard(c,f):
    S.gradient(c,0,0,1920,1080,'a1b7be','596873')
    S.box(c,169,142,1584,661,'444751',32)
    S.box(c,238,207,1447,518,'889ca7',29)
    S.poly(c,[(790,415),(1110,415),(1491,752),(423,752)],'726c69')
    for depth in range(3,-1,-1):
        y=539+depth*56
        for x in (654-depth*70,1256+depth*70):
            S.box(c,x-88,y-84,176,143,'656165',17)
            S.box(c,x-70,y-73,140,95,'8b7d75',14)
    for y in (261,325):
        S.path(c,[(240,y),(1681,y)],'aba293',8)
    S.box(c,362,228,128,89,'474954',6)
    S.label(c,'7',428,298,64,'e9ce8e')


def steering(f,c):
    S.box(c,214,750,1496,369,'37353e',32)
    S.oval(c,960,761,118,35,'706b68')
    S.oval(c,960,758,104,24,'3d3c45')
    for side in ('l','r'):
        x,y=grip(f,'MR_REED',side)
        S.oval(c,x,y,12,10,'a47358')
    S.path(c,[(960,753),(960,824)],'67646a',14)
    for x in (576,638,1293,1357):
        S.oval(c,x,807,19,14,'8f7e68')


@static_set
def bridge(c,f):
    S.gradient(c,0,0,1920,1080,'687b90','afbbbf')
    for x,y in ((100,521),(350,496),(1440,488),(1760,498)):
        S.tree(c,x,y,.85,True)
    S.gradient(c,0,488,1920,375,'637d8c','88a1a6')
    S.poly(c,[(0,697),(1920,692),(1920,1080),(0,1080)],'95979c')
    for x in range(0,1920,135):
        S.path(c,[(x,715),(x-58,1080)],'737682',3)
        S.box(c,x,568,13,166,'575d68',1)
    S.path(c,[(0,583),(1920,580)],'6b6b75',16)
    S.path(c,[(0,645),(1920,643)],'797883',8)
    for x,y in ((429,882),(725,995),(1030,879),(1475,930)):
        S.oval(c,x,y,67,12,'7e8e9a')
        S.path(c,[(x-34,y),(x+31,y-2)],'bfc6c7',3)
    S.rain(c,0,0,1920,1080,41)


def fallen(f,c):
    x,y=1057,894
    S.oval(c,x,y+22,153,14,'747c83')
    S.path(c,[(x+24,y-11),(x+78,y-1),(x+127,y+14)],'373645',28)
    S.path(c,[(x+20,y-7),(x+58,y+17),(x+102,y+22)],'30313e',25)
    for dx,dy in ((127,14),(102,22)):
        S.oval(c,x+dx,y+dy,17,9,'e6ded1')
    S.oval(c,x-17,y-20,70,32,'918278','625753')
    S.path(c,[(x-45,y-7),(x-77,y+1),(x-112,y+4)],'786a64',23)
    S.oval(c,x-116,y+4,12,10,'b88160')
    S.path(c,[(x-14,y-13),(x-30,y+22),(x-105,y+6)],'8e7b70',19)
    S.oval(c,x-107,y+5,12,11,'b88160')
    c.save()
    c.translate(x-81,y-40)
    c.rotate(-.29)
    S.oval(c,0,0,45,46,'26222d')
    S.oval(c,-24,-41,19,16,'a48e81')
    for ex in (-14,15):
        S.oval(c,ex,-5,8,10,'e9dee2')
        S.oval(c,ex-2,-3,4,5,'231e2a')
    S.path(c,[(-14,22),(-4,15),(9,20)],'e9dee2',3)
    c.restore()
    S.path(c,[(x-189,y-13),(x-117,y+19)],'614c40',7)
    S.path(c,[(x-189,y-13),(x-200,y-12),(x-201,y-22)],'614c40',7)


def clock(c,x,y,hour,minute):
    S.oval(c,x,y,56,56,'ded9c8','575864')
    for i in range(12):
        angle=i*math.tau/12
        S.oval(c,x+43*math.sin(angle),y-43*math.cos(angle),2,2,'5a5260')
    for t,length,w in ((hour/12+minute/720,25,5),(minute/60,40,3)):
        angle=t*math.tau
        S.path(c,[(x,y),(x+length*math.sin(angle),y-length*math.cos(angle))],'575864',w)


def stop_clock(c,f):
    S.bus_stop_rain(c)
    S.path(c,[(510,380),(510,430)],'5d656b',6)
    clock(c,510,485,9 if f.p<.48 else 10,0)


def news(c,f, subject='BRIDGE FALL', views=False):
    S.studio(c)
    S.box(c,422,199,659,344,'384456',14)
    S.box(c,438,216,627,308,'839aa7',8)
    S.label(c,subject,751,489,32,'fff1dc')
    if views:
        c.save();c.rectangle(447,223,608,242);c.clip()
        c.translate(447,223);c.scale(.318,.255)
        S.studio(c)
        for who,x,y,h,p in (('OWEN',485,850,329,dict(sit=True,emo='smile')),
                              ('HOST',1400,812,407,dict(sit=True,emo='smile'))):
            draw_char(c,CAST[who],x,y,h,p)
        studio_desk(None,c)
        c.restore()
        S.label(c,'20,000,000 VIEWERS',751,521,18,'fff1dc')


def television(c,f,switch=False):
    SETS['living_room'](c,1920,1080)
    S.box(c,416,731,825,171,'85695d',9)
    S.table(c,439,730,790,909,'8a6c62')
    S.box(c,495,337,698,408,'343240',23)
    S.box(c,522,361,644,351,'575f77',17)
    if not switch or f.u<.55:
        c.save()
        c.rectangle(528,366,632,338)
        c.clip()
        c.translate(531,373)
        c.scale(.33,.30)
        bridge(c,f)
        draw_char(c,CAST['MRS_ALVAREZ'],1277,854,510,dict(emo='sad',ra=(.17,1.50)))
        S.poly(c,[(1222,531),(1332,652),(1190,650)],'e9e4d8','9f9b9c')
        S.box(c,1193,619,128,42,'e9e4d8',13)
        S.box(c,0,859,1930,154,'eee3cd',3)
        S.label(c,'ELM STREET BRIDGE FALL',1045,954,60)
        S.box(c,52,880,240,100,'a34647',10)
        S.label(c,'NEWS 7',172,949,48,'fff4df')
        c.restore()
    else:
        S.box(c,530,371,626,327,'727d70',6)
        S.path(c,[(681,598),(749,519),(822,595),(883,482),(1039,599)],'bbc8a2',13)
        S.label(c,'LOCAL WEATHER',841,655,26,'f3e9d3')


def clicker(f,c):
    x,y=grip(f,'OWEN','l')
    S.box(c,x-29,y-14,49,17,'44434b',5)
    for dx in (-23,-13,0):
        S.oval(c,x+dx,y-11,2,2,'ddd1bb')


def bus_paper(c,x,y,signed=True):
    desk_document(c,x,y,'ROUTE 7 CANCELED',signed)
    S.label(c,'TRANSIT → FUN FUND',x,y+2,9)


def newspaper(f,c):
    x,y=grip(f,'KAI','l')
    S.box(c,x-11,y-58,119,103,'eee4ce',3)
    S.label(c,'PINEWOOD POST',x+46,y-40,11)
    S.label(c,'ROUTE 7 CUT',x+46,y-15,15)
    for dy in (2,12,22,33):
        S.path(c,[(x+3,y+dy),(x+88,y+dy)],'aaa292',2)
    S.oval(c,x,y,8,9,'ab7755')


@static_set
def street_home(c,f):
    SETS['street'](c,1920,1350)


def lawn(c,f):
    street_home(c,f)
    S.oval(c,1095,844,282,126,'778459')

@static_set
def reed_home(c,f):
    S.interior(c,746,'b8b1a3','8f8878','9b8272')
    S.window(c,640,210,493,369)
    S.books(c,1481,238,313,506)
    S.table(c,285,676,444,925,'a08069')
    S.box(c,324,608,126,59,'e0d0b4',4)
    S.label(c,'TRANSIT',389,646,18)


@static_set
def grimsby_home(c,f):
    S.interior(c,747,'727481','505466','75625d')
    S.box(c,536,138,842,441,'7a6158',8)
    c.save()
    c.rectangle(550,151,813,416)
    c.clip()
    c.translate(550,151)
    c.scale(813/1920,416/1080)
    lawn(c,f)
    lawn_sign(c,1124,753)
    c.restore()
    S.path(c,[(950,151),(950,566)],'9a7c67',9)
    for x in (479,1352):
        S.box(c,x,128,93,540,'7f5860',13)
    S.books(c,1518,271,321,582)
    S.chair(c,598,930,376,'8e6870')


def bodyguard(f,c):
    x,y,r=f.hands['CROWD']['head']
    from gprops import jacket
    jacket(c,x,y+.88*r,r/.15,'423f45')
    for dx in (-.37,.37):
        S.box(c,x+(dx-.34)*r,y-.36*r,.68*r,.53*r,'282833',6,'827878')
    S.path(c,[(x-.13*r,y-.14*r),(x+.13*r,y-.14*r)],'817879',3)
    S.path(c,[(x+.71*r,y-.13*r),(x+.92*r,y-.04*r),(x+.98*r,y+.42*r)],'ccc0b6',4)
    S.oval(c,x+.91*r,y+.10*r,.08*r,.10*r,'ded8cd')


def lawn_sign(c,x,y):
    S.path(c,[(x,y-13),(x,y+105)],'786352',10)
    S.box(c,x-143,y-65,286,108,'c6ae90',7,'665754')
    S.label(c,'BUS THIEF',x,y+9,40,'8a4141')


@static_set
def radio_room(c,f):
    S.interior(c,755,'727481','525564','8b7674')
    for x in (223,521,814,1113,1409):
        S.box(c,x,280,243,327,'65616b',13)
        for d in range(20,229,22):
            S.path(c,[(x+d,315),(x+d,582)],'85808b',7)
    S.box(c,165,220,188,60,'984851',7)
    S.label(c,'ON AIR',260,260,30,'ffe4d1')


def radio_mic(f,c):
    S.table(c,602,802,655,987,'9a7766')
    S.path(c,[(745,798),(745,713),(851,659)],'474550',9)
    S.box(c,838,606,32,83,'3f4048',12)
    for y in range(619,659,10):
        S.path(c,[(845,y),(864,y)],'a19a9b',3)


def press_mic(f,c):
    x,y=grip(f,'REPORTER','l')
    S.path(c,[(x,y),(x-39,y-34)],'46444e',9)
    S.oval(c,x-42,y-36,13,11,'393844')


def bird(c,x,y,k):
    S.oval(c,x,y,28*k,17*k,'9a959d','635958')
    S.oval(c,x+18*k,y-13*k,13*k,13*k,'817d87')
    S.poly(c,[(x+27*k,y-14*k),(x+43*k,y-10*k),(x+26*k,y-6*k)],'b99469')
    S.oval(c,x+22*k,y-16*k,2.5*k,2.5*k,'302e39')
    S.path(c,[(x-4*k,y+11*k),(x-7*k,y+24*k),(x+3*k,y+24*k)],'a27d68',3*k)
    S.path(c,[(x+7*k,y+10*k),(x+8*k,y+24*k),(x+16*k,y+24*k)],'a27d68',3*k)


def portrait(c,x,y,h):
    p={'crown':'new','emo':'smile'}
    draw_char(c,CAST['OWEN'],x,y,h,p)
    costume(c,'OWEN',*head_geometry(x,y,h,p),x,y,h,p,behind=False)


def billboard(c,f):
    street_home(c,f)
    for x in (739,1177):
        S.box(c,x,446,29,366,'686470',5)
    S.box(c,651,226,645,331,'635861',10)
    S.box(c,669,244,609,288,'d5aa75',7)
    c.save();c.rectangle(674,250,598,275);c.clip()
    portrait(c,835,625,332)
    c.restore()
    S.label(c,'MAYOR OWEN',1090,368,39)
    S.label(c,'PINEWOOD',1086,412,23)


@static_set
def cereal(c,f):
    S.home_kitchen(c)
    S.box(c,881,389,230,204,'bc6042',8)
    S.poly(c,[(1111,389),(1161,416),(1161,589),(1111,594)],'924d3c')
    c.save();c.rectangle(889,398,212,181);c.clip()
    portrait(c,994,604,169)
    c.restore()
    S.label(c,'MAYOR CRUNCH',995,425,21,'fff1cd')
    S.oval(c,1160,572,88,22,'e6ded2')
    S.oval(c,1160,565,75,17,'d69c5f')
    for x in (1136,1151,1168,1181):
        S.oval(c,x,562,5,4,'f5cf7d')


def report(f,c):
    x,y=grip(f,'DAD','l')
    rx,ry=grip(f,'DAD','r')
    left,right=min(x,rx)-13,max(x,rx)+13
    S.box(c,left+5,y-55,right-left,106,'c5b59a',4)
    S.box(c,left,y-61,right-left,106,'eae0c7',3)
    S.label(c,'LEVEE REPORT',(left+right)/2,y-35,13)
    S.path(c,[(left+18,y+11),(left+44,y-9),(right-18,y+8)],'738892',4)
    S.label(c,'80 PAGES',(left+right)/2,y+28,11)
    for px,py in ((x,y),(rx,ry)):
        S.oval(c,px,py,8,9,'ca9773')


def reception(c,f):
    S.interior(c,716,'ddd5c7','ad9984','a88c76')
    S.window(c,463,202,497,359)
    S.box(c,1451,317,253,399,'807069',7)
    S.box(c,1476,341,206,353,'b29e8a',5)
    S.label(c,'MAYOR’S OFFICE',1577,395,17)
    S.box(c,186,375,193,104,'a48b73',4)
    S.label(c,'RECEPTION',281,436,21)


def appointment(f,c):
    S.table(c,630,779,538,960,'a0765a')
    S.box(c,656,798,489,116,'98735d',6)
    desk_document(c,916,776,'APPOINTMENT BOOK')
    S.label(c,'AUGUST',(916),784,10)


def take_hat(f,c):
    x,y=grip(f,'DAD','r')
    c.save();c.translate(x,y);c.rotate(-.32)
    x=y=0
    S.oval(c,x,y-17,46,31,'d7a237','8c6b32')
    S.box(c,x-54,y-12,108,13,'f1c968',7)
    S.path(c,[(-9,-43),(-12,-27),(-9,-12)],'f3d481',4)
    S.oval(c,x,y,9,9,'ca9773')
    c.restore()


@static_set
def play_gym(c,f, occupied=False):
    S.gym_night(c,lines=('SUMMER SCHOOL PLAY',),heading='PINEWOOD ELEMENTARY')
    S.box(c,188,523,1533,203,'78616a',5)
    S.box(c,137,712,1636,23,'52474e',4)
    for x in (167,1632):
        S.box(c,x,125,119,625,'8e4e5c',14)
        for d in (22,48,74,100):
            S.path(c,[(x+d,140),(x+d,707)],'a46469',10)
    for row in range(6):
        for i in range(15):
            x=218+i*106+(30 if row%2 else 0)
            y=811+row*50
            if not (occupied and row==0 and i==9):
                S.chair(c,x,y,132+row*10,'83716c')
        if row==0 and not occupied:
            S.box(c,926,724,68,26,'efdbc1',4)
            S.label(c,'OWEN',960,743,16)


def sunflower(f,c):
    x,y,r=f.hands['ROSIE']['head']
    for i in range(11):
        q=i*math.tau/11
        S.oval(c,x+math.cos(q)*r*1.16,y+math.sin(q)*r*1.16,
               .35*r,.35*r,'e7b75b','a87940')


@static_set
def pillow_crown(c,f):
    S.owen_room(c)
    S.crown(c,305,737,.45,'crushed')


def office_sleep(c,f):
    S.office_art(c,night=True,roof_slide=True)
    for x in (307,667):
        S.box(c,x,864,18,51,'55474d',3)
    S.box(c,279,680,428,198,'826068',24)
    S.box(c,272,814,438,60,'a0787c',18)
    for x in (270,678):
        S.box(c,x,768,40,104,'9a7078',11)
    S.oval(c,360,814,56,20,'d6b9ac')
    c.save()
    c.translate(364,789)
    c.rotate(-.24)
    S.oval(c,0,0,40,39,'231e29')
    S.path(c,[(-22,-3),(-14,-7),(-6,-4)],'eadfe7',3)
    S.path(c,[(4,-4),(13,-7),(20,-3)],'eadfe7',3)
    c.restore()
    S.path(c,[(376,809),(423,811)],'2f7de1',27)
    S.box(c,413,791,249,53,'758696',27,'4e5b6b')
    S.path(c,[(434,800),(628,800)],'9aa7b2',3)


# c04. A routine trip gives way to the first concrete cost of the signature.
alvarez = a('MRS_ALVAREZ',788,846,face=.24,emo='sad')
waiting = a('MRS_ALVAREZ',766,787,face=.28,sit=True,nochair=True,emo='sad')
walker = a('MRS_ALVAREZ',lambda f:610+137*ease(f.p),900,act='walk',
           speed=.68,facing=1,face=.42,emo='sad')
remote_owen = reach('OWEN',1301,918,1214,745,-.47,side='l',emo='sad')
shot('c04_n1',None,RAIN,(805,609,1.51),(alvarez,),grade='sad')
shot('c04_n1','seven',bus,(960,553,1.01),(a('MRS_ALVAREZ',537,929,height=299,face=.35),),grade='flash')
shot('c04_n1','waits',RAIN,(797,651,1.44),(waiting,),grade='sad')
shot('c04_n1','hour',stop_clock,(730,615,1.73),(waiting,),grade='sad')
shot('c04_n1','never',RAIN,(1090,626,1.16),(waiting,),grade='sad')
shot('c04_n2',None,OFFICE,(1011,754,2.57),(),(fx(bus_paper,1010,748,False),))
shot('c04_n2','smiley',OFFICE,(1040,757,3.75),(),(fx(bus_paper,1010,748),))
shot('c04_n3',None,bridge,(794,709,1.35),(walker,),grade='sad')
shot('c04_n3','slips',bridge,(1067,762,1.45),
     (a('MRS_ALVAREZ',1043,886,face=.38,emo='shock',hx=15,la=(-.96,0),ra=(.82,0),ll=(-.35,.29),rl=(.34,-.21)),),grade='sad')
shot('c04_n3','breaks',bridge,(1048,838,2.13),(),(fallen,),grade='sad')
shot('c04_n3','news',television,(860,539,1.73),(),grade=NIGHT)
shot('c04_n3','change',lambda c,f:television(c,f,True),(1067,658,1.32),(remote_owen,),(clicker,),grade=NIGHT)

# c05. Kai sees the news, Owen deflects, then the record reaches Kai's family.
owen_stop = a('OWEN',770,857,face=.33,emo='sad')
reed = a('MR_REED',960,836,motion_yaw=0,sit=True,reach={'l':(-.21,-.225),'r':(.21,-.225)})
kai_news = reach('KAI',1126,936,1047,759,-.31,side='l',emo='sad')
owen_lunch = a('OWEN',913,943,face=.42,emo='sad')
owen_studio = dict(guest,emo='smile')
radio_owen = a('OWEN',959,850,face=-.38,sit=True,emo='sad')
proof_mom = reach('CROWD',1194,853,1121,707,-.30,side='l',wardrobe=KAI_MOM)
owen_alone = a('OWEN',985,905,sit=True,emo='sad')
bruce = a('CROWD',1220,951,face=0,wardrobe=BRUCE,height=496,emo='shock',la=(-.54,0),ra=(.44,0))
press = reach('REPORTER',1264,944,1160,752,-.4,side='l')
crowned = a('OWEN',985,950,crown='new',emo='smile')
shot('c05_n1',None,plain_stop,(850,595,1.25),(owen_stop,))
shot('c05_n1','drove',dashboard,(974,550,1.14),(reed,),(steering,),grade='flash')
shot('c05_n1','no',plain_stop,(1150,650,1.17),(),grade='sad')
shot('c05_n1','job',reed_home,(1120,624,1.66),
     (a('MR_REED',1244,905,face=-.33,emo='sad',hold='cup'),),grade='sad')
shot('c05_n2',None,CANTEEN,(1011,690,1.43),(owen_lunch,kai_news),(newspaper,))
shot('c05_n2','newspaper',CANTEEN,(1131,727,2.62),(kai_news,),(newspaper,))
shot('c05_kai3',None,CANTEEN,(1060,665,1.67),(owen_lunch,kai_news),(newspaper,))
shot('c05_n3',None,CANTEEN,(946,673,2.44),(owen_lunch,kai_news),(newspaper,),grade='sad')
shot('c05_owen4',None,CANTEEN,(937,646,2.31),(dict(owen_lunch,bubble_side=-1),kai_news),(newspaper,))
shot('c05_n4',None,TV,(910,650,1.22),(owen_studio,host),(studio_desk,),grade=NIGHT)
shot('c05_n4','radio',radio_room,(954,654,1.62),(radio_owen,),(radio_mic,),grade=NIGHT)
shot('c05_n4','lawn',lawn,(1117,664,1.44),(),(fx(lawn_sign,1082,757),),grade='sad')
shot('c05_n4','stops',grimsby_home,(1151,626,1.56),(a('GRIMSBY',1165,856,face=-.48,emo='sad'),),grade=NIGHT)
shot('c05_n5',None,OFFICE,(1086,614,1.45),(proof_mom,a('DORIS',1435,905,face=-.47)),(desk_front,fx(bus_paper,1104,746)))
shot('c05_n5','canceled',OFFICE,(1016,752,3.22),(),(fx(bus_paper,1010,748),))
shot('c05_n5','Smiley',OFFICE,(1046,759,3.81),(),(fx(bus_paper,1010,748),))
shot('c05_n6',None,CANTEEN,(1036,691,1.42),(owen_alone,a('KAI',1195,966,face=.49,act='walk',speed=.6)))
shot('c05_n6','recess','playground',(1160,714,1.28),(a('OWEN',1160,974,emo='sad'),),grade='sad')
shot('c05_n6','nobody','playground',(1160,731,1.89),(a('OWEN',1160,974,emo='sad'),),grade='sad')
shot('c05_n7',None,OFFICE,(1005,655,1.38),(crowned,a('DORIS',1320,939,hold='book')))
shot('c05_n7','driver',lambda c,f:SETS['street'](c,1920,1350),(1100,722,1.23),
     (a('CREW',729,943,wardrobe=DRIVER),a('OWEN',1412,953,crown='new')),
     (B(fx(S.box,1287,896,81,88,'b8b4a8',1,'b8b4a8')),B(fx(vehicle,1102,933))))
shot('c05_n7','bodyguard',street_home,(1128,679,1.54),(crowned,bruce),(bodyguard,))
shot('c05_n7','birds',street_home,(1140,716,1.53),(crowned,bruce),(bodyguard,fx(bird,1096,930,1),fx(bird,1050,949,.77)))
shot('c05_n7','interviews','cityhall_steps',(1117,687,1.53),(crowned,press),(press_mic,))
shot('c05_n8',None,billboard,(972,524,1.53))
shot('c05_n8','cereal',cereal,(993,498,2.25))

# c06. The levee warning collides with the slide, then the family distance sets in.
dad = a('DAD',1055,929,face=-.30,motion_yaw=-.19,hard_hat=True,
        reach={'l':(-.20,-.47),'r':(.04,-.49)},emo='sad')
desk_owen = a('OWEN',1000,833,face=.38,sit=True,nochair=True,crown='new')
dad_desk = dict(dad,x=1345,yf=928)
doris_desk = a('DORIS',1049,882,face=.26,sit=True)
dad_hatless = reach('DAD',1298,923,1404,736,.13,emo='sad')

def lifting_hat(f):
    p=ease(f.u/.75)
    return {'r':(.11+.148*p,-.91+.455*p)}

dad_lifting = dict(dad_hatless,reach_path=lifting_hat)
rosie_stage = a('ROSIE',939,710,emo='smile',act='wave')
rosie_rehearse = a('ROSIE',1119,925,face=-.34,emo='smile',la=(-.58,.25))
silent_dinner = tuple(dict(v,emo='sad') for v in dinner)
shot('c06_n1',None,'cityhall_steps',(1004,621,1.24),(dad,),(report,))
shot('c06_n1','report',SLIDE_OFFICE,(1046,715,2.30),(dad,),(report,))
shot('c06_n1','appointment',reception,(1104,656,1.49),(doris_desk,dad_desk),(appointment,report))
shot('c06_dad2',None,SLIDE_OFFICE,(1199,610,1.37),(desk_owen,dict(dad_desk,bubble_side=1)),(desk_front,report))
shot('c06_n2',None,SLIDE_OFFICE,(1038,616,1.43),(desk_owen,),(desk_front,))
shot('c06_n2','roof','river_park_day',(921,550,1.08))
shot('c06_n2','slide','river_park_day',(1304,673,1.46))
shot('c06_owen5',None,SLIDE_OFFICE,(1059,591,1.71),(dict(desk_owen,bubble_side=-1),dad_desk),(desk_front,report))
shot('c06_n3',None,SLIDE_OFFICE,(1304,637,1.92),(dad_desk,),(report,),grade='sad')
shot('c06_n3','off',SLIDE_OFFICE,(1290,660,1.74),(dad_lifting,),(take_hat,),grade='sad')
shot('c06_dad3',None,SLIDE_OFFICE,(1295,632,2.08),(dict(dad_hatless,bubble_side=-1),),(take_hat,),grade='sad')
shot('c06_n4',None,OFFICE,(1342,658,1.36),
     (dict(dad_hatless,x=1408),a('DORIS',1563,941,face=.37,ra=(1.05,.06))), (take_hat,),grade='sad')
shot('c06_n5',None,play_gym,(974,580,1.24),(rosie_stage,),(sunflower,),grade='warm')
shot('c06_n5','practiced','home_kitchen',(1260,695,1.57),(rosie_rehearse,a('OWEN',1442,932,face=-.44)),(sunflower,),grade='warm')
shot('c06_n5','front',play_gym,(959,644,1.55),(rosie_stage,),(sunflower,),grade='warm')
shot('c06_n6',None,TV,(941,634,1.24),(owen_studio,host),(studio_desk,),grade=NIGHT)
shot('c06_n6','million',lambda c,f:news(c,f,'LATE NIGHT WITH PINEWOOD',True),(762,378,1.91),(),grade=NIGHT)
shot('c06_n6','ninety',play_gym,(960,596,1.10),(rosie_stage,),(sunflower,),grade='warm')
shot('c06_n7',None,TV,(567,678,1.58),(dict(owen_studio,act='laugh_bounce'),host),(studio_desk,audience),grade=NIGHT)
shot('c06_n7','front',play_gym,(959,644,1.55),(rosie_stage,),(sunflower,),grade='sad')
shot('c06_n8',None,pillow_crown,(580,685,1.34),(a('OWEN',781,966,face=-.53,emo='sad'),),grade=NIGHT)
shot('c06_n8','pillow',pillow_crown,(339,713,2.26),(),grade=NIGHT)
shot('c06_n8','glitter',pillow_crown,(302,723,3.6),(),grade=NIGHT)
shot('c06_n9',None,'home_kitchen_night',(1127,582,1.31),(a('MOM',1186,868,face=-.32,emo='sad'),),grade=NIGHT)
shot('c06_n9','Dinner','home_kitchen_night',(714,698,1.35),silent_dinner,(dinner_table,),grade=NIGHT)
shot('c06_n9','all','home_kitchen_night',(709,661,2.23),silent_dinner,(dinner_table,),grade=NIGHT)
shot('c06_n10',None,office_sleep,(637,641,1.3),(),grade=NIGHT)
shot('c06_n10','slide',office_sleep,(1025,416,1.48),(),grade=NIGHT)
