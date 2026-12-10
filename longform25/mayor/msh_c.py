"""The birthday, flood, and resolution, chapters 7–10."""
import math
from gcore import static_set, CAST, draw_char, ease, tw, I, head_geometry
from gprops import costume
from msh_a import a, reach, grip, fx, key, desk_front, onesie, ONESIE, dinner_table, dinner
from msh_b import shot, vehicle, bruce, bodyguard, bird
import isets as S


@static_set
def office(c,f):
    S.office_art(c,night=False,roof_slide=True)


@static_set
def calendar(c,f):
    office(c,f)
    S.box(c,361,369,248,220,'eee3c9',5)
    S.box(c,361,369,248,42,'9c5350',5)
    S.label(c,'SEPTEMBER',486,397,20,'fff2da')
    for j in range(28):
        x=386+j%7*32
        y=436+j//7*36
        if j==8:
            S.oval(c,x,y-6,14,14,'ddaa77')
        S.label(c,str(j+1),x,y,14)


def phone_screen(c,x,y,title,detail):
    S.box(c,x-87,y-131,174,262,'353440',19)
    S.box(c,x-76,y-116,152,225,'687588',12)
    S.label(c,title,x,y-22,min(19,218/max(len(title),1)),'ffecd7')
    S.label(c,detail,x,y+15,14,'fff3de')
    S.oval(c,x,y+119,11,5,'a99da3')


def birthdays(f,c):
    phone_screen(c,1015,604,'HAPPY BIRTHDAY','2,000,000 MESSAGES')
    S.box(c,925,733,180,14,'76574e',5)


def key_cake(c,x,y,party=True):
    S.oval(c,x,y+31,162,33,'c5b0a1')
    S.oval(c,x-92,y,54,42,'93614f')
    S.box(c,x-83,y-15,218,43,'96634c',11)
    S.oval(c,x-92,y-13,54,35,'e1b879','986d51')
    S.box(c,x-83,y-24,218,33,'e1b879',10)
    for dx in (86,111):
        S.box(c,x+dx,y+4,14,16,'d8ad73',3)
    S.oval(c,x-94,y-14,22,14,'a16752')
    S.label(c,'HAPPY BIRTHDAY, MAYOR',x+21,y,14,'673e3e')
    if party:
        for dx in (18,42,68):
            S.box(c,x+dx,y-46,5,22,'bd706e',2)
            S.oval(c,x+dx+2,y-51,3,5,'f6cd7e')


def cake_bite(f,c):
    x,y=grip(f,'OWEN')
    S.path(c,[(x-11,y),(x+27,y-23)],'c4bec1',5)
    S.box(c,x+23,y-30,14,10,'d3a47d',3)
    S.box(c,1044,731,61,20,'cda07b',5)


def empty_office(c,f):
    office(c,f)
    for x in (664,1255,1450):
        S.chair(c,x,940,298,'877074')


def calls(c,f):
    office(c,f)
    phone_screen(c,1002,612,'KAI','RING '+str(min(5,1+int(5*f.p))))
    S.box(c,920,743,161,12,'9a7158',4)


def greeting(c,f):
    office(c,f)
    phone_screen(c,1002,612,'KAI','VOICEMAIL')
    S.box(c,920,743,161,12,'9a7158',4)


def phone_contact(f):
    return 1180+69*ease(f.p), 704-21*ease(f.p)


def family_phone(f,c):
    x,y=phone_contact(f)
    S.box(c,x-10,y-17,20,34,'373744',5)
    for who,side in (('ROSIE','r'),('MOM','l')):
        px,py=grip(f,who,side)
        if abs(px-x)<19:
            S.oval(c,px,py,7,8,'e4b798')


def phone_handoff(f,who):
    x,y=phone_contact(f)
    hx,h= (1132,242) if who=='ROSIE' else (1310,390)
    if who=='ROSIE':
        tx,ty=(x-5,y) if f.p<.52 else (hx+48,783)
        side='r'
    else:
        tx,ty=(hx-56,766) if f.p<.45 else (x+5,y)
        side='l'
    return {side:((tx-hx)/h,(ty-913)/h)}


@static_set
def rain_window(c,f):
    S.office_art(c,night=True,roof_slide=True)


birthday = a('OWEN',1000,830,sit=True,nochair=True,emo='sad',height=339)
on_call = dict(birthday,hold='phone')
phone_rosie = a('ROSIE',1132,913,motion_yaw=.3,reach_path=lambda f:phone_handoff(f,'ROSIE'))
phone_mom = a('MOM',1310,913,motion_yaw=-.3,reach_path=lambda f:phone_handoff(f,'MOM'))
cake_owen = reach('OWEN',1000,830,1065,623,.2,height=339,sit=True,nochair=True,emo='sad')

shot('c07_n1',None,calendar,(590,532,1.6),(a('OWEN',699,916,height=339),))
shot('c07_n2',None,office,(1014,597,1.95),(),(birthdays,))
shot('c07_n2','bakery',office,(1141,710,1.52),(a('CREW',1410,926,face=-.45),),(fx(key_cake,1033,722),))
shot('c07_n2','says',office,(1032,704,2.6),(),(fx(key_cake,1033,722),))
shot('c07_n3',None,office,(1047,714,3.2),(),(fx(key_cake,1033,722),),grade='sad')
shot('c07_n4',None,empty_office,(978,667,1.17),(birthday,),(desk_front,fx(key_cake,1033,722)))
shot('c07_n4','Doris','home_kitchen_night',(857,691,1.37),(a('DORIS',769,900,sit=True,hold='cup',emo='sad'),),grade='midnight')
shot('c07_n4','Bruce','cityhall_steps',(1170,697,1.50),(dict(bruce,x=1257,face=-.5),),(bodyguard,fx(bird,1155,933,1)),grade='sad')
shot('c07_n4b',None,office,(1020,646,1.53),(on_call,),(desk_front,))
shot('c07_n4b','rings',calls,(1007,629,2.1))
shot('c07_kai_vm',None,greeting,(984,629,2.1))
shot('c07_owen_vm',None,office,(1008,601,2.1),(dict(on_call,bubble_side=-1),),(desk_front,))
shot('c07_n4c',None,office,(1000,623,1.65),(birthday,),(desk_front,))
shot('c07_n4c','home',office,(1040,585,1.97),(on_call,),(desk_front,))
shot('c07_n4c','Rosie','home_kitchen',(1247,650,1.55),(phone_rosie,phone_mom),(family_phone,))
shot('c07_n4c','dishes','home_kitchen',(1290,627,1.55),(a('ROSIE',1132,913,emo='sad'),a('MOM',1310,913,emo='sad',hold='phone')),())
shot('c07_n5',None,rain_window,(1032,623,1.47),(cake_owen,),(desk_front,cake_bite),grade='midnight')
shot('c07_n5','spin',rain_window,(1000,632,1.98),(birthday,),(desk_front,),grade='midnight')
shot('c07_n5','window',rain_window,(1045,373,1.58),grade='midnight')
shot('c07_n6',None,rain_window,(1050,362,1.92),grade='midnight')


# The set and the closer shore views share the same water and masonry positions.
def storm(clock='10:00', crowd=True, slide=True, bags=False):
    def location(c,f):
        S.river_park_storm(c,lines=clock,crowd=crowd,slide=slide,sandbags=bags,t=f.u if bags else 0)
    return location if bags else static_set(location)


def stage_set(clock):
    def location(c,f):
        storm(clock,False)(c,f)
        for j in range(3):
            S.box(c,1435-j*15,698+j*21,69+j*17,21,'77727e',3)
    return static_set(location)


@static_set
def festival_crowd(c,f):
    storm()(c,f)
    S.crowd_bank(c,801,(
        (763,87,tuple(range(100,1165,49))),
        (854,138,tuple(range(135,1230,82))),
        (981,229,(125,268,402,570,707,835,1040,1210)),
    ))


def umbrellas(f,c):
    for x,y,h in ((394,868,242),(630,852,222),(868,924,286),(1070,879,213)):
        S.path(c,[(x,y-160),(x,y-29),(x+13,y-22)],'b4a597',5)
        S.oval(c,x,y-171,83,51,'6e6974')
        S.oval(c,x,y-171,52,46,'282632')
        for dx in (-18,18):
            S.oval(c,x+dx,y-179,10,13,'ede2d9')
            S.oval(c,x+dx,y-178,5,7,'302b3b')
        S.path(c,[(x-12,y-152),(x,y-146),(x+12,y-152)],'e9dbd5',3)


@static_set
def flood_wall(c,f):
    storm(crowd=False)(c,f)


def leak(f,c):
    for i in range(7):
        q=(f.u*1.7+i/7)%1
        S.oval(c,1031+52*q,603+81*q,3+3*q,5,'c4a789')


def incoming(f,c):
    x,y=grip(f,'OWEN')
    c.save();c.translate(x-7,y-11);c.scale(.31,.31)
    phone_screen(c,0,0,'DAD','CALLING')
    c.restore()
    S.oval(c,x,y,8,9,'edc09c')


def stage_mic(f,c):
    who=next(w for w in ('GRIMSBY','OWEN','HOST') if w in f.hands)
    x,y=grip(f,who)
    S.path(c,[(x+9,y+19),(x-12,y-22)],'4b4953',11)
    S.oval(c,x-14,y-25,12,11,'b4a6a9')


def stage_key(f,c):
    x,y=grip(f,'OWEN')
    key(c,x,y,.84)


def newspaper_cover(f,c):
    x,y=grip(f,'GRIMSBY')
    S.poly(c,[(x-127,y-57),(x+20,y-70),(x+97,y-38),(x-61,y-30)],'c7baa6')
    for dy in (-55,-47,-40):
        S.path(c,[(x-37,y+dy),(x+32,y+dy)],'8d817b',2)


@static_set
def trapped(c,f):
    storm('03:12',False)(c,f)
    for x in (635,1125):
        S.box(c,x-161,679,321,141,'665653',14)
        S.box(c,x+81,685,81,105,'8a7d73',9)
        S.box(c,x+95,695,52,47,'6b7a87',6)
        for d in (-94,98):
            S.oval(c,x+d,821,34,33,'302e39')
        for i in range(4):
            S.sandbag(c,x-128+i*53,681,55,19,i%2)
    S.crowd_bank(c,912,((987,230,(365,530,708,900,1070,1270,1470)),))


def rescue_bus(c,f,door=False):
    storm('02:43',False)(c,f)
    c.save()
    c.translate(828,1010)
    c.scale(1.35,1.57)
    vehicle(c,0,0,True)
    c.restore()
    if door:
        S.box(c,1117,584,92,326,'494553',8)
        S.box(c,1117,884,92,31,'989297',5)
        S.path(c,[(1124,630),(1124,874)],'b3a58d',6)


def megaphone(f,c):
    x,y=grip(f,'KAI')
    S.poly(c,[(x-10,y-6),(x+46,y-42),(x+49,y+3),(x-10,y+7)],'a7a09a')
    S.oval(c,x+48,y-20,7,22,'514e5a')


CHAIN_X = (520,680,840,1000,1160)
def bag_position(f):
    if f.st==tw('c08_n14','Rosie'):
        return 760+160*ease(f.p)
    step=((f.t-tw('c08_n13'))*.86)%(len(CHAIN_X)-1)
    return CHAIN_X[0]+160*step


def chain_reach(f,x,y,h):
    bx=bag_position(f)
    if abs(bx-x)>113:
        return {}
    side='r' if bx>=x else 'l'
    edge=bx-33 if bx>=x else bx+33
    return {side:((edge-x)/h,(681-y)/h)}


def passing_actor(who,x,y,h,**kwargs):
    return a(who,x,y,height=h,motion_yaw=.12,
             reach_path=lambda f:chain_reach(f,x,y,h),**kwargs)


def moving_bag(f,c):
    x=bag_position(f)
    S.sandbag(c,x,681,84,34,1)
    for who,shade in (('DEX','d3a280'),('CROWD','be9274'),('ROSIE','f0c7a8'),
                      ('CREW','d2a581'),('DAD','ca9773')):
        for px,py in f.hands[who]['hands'].values():
            if abs(abs(px-x)-33)<3 and abs(py-681)<3:
                S.oval(c,px,py,7,8,shade)


def drifting_tube(f,c):
    x=1513+334*ease(f.p)
    y=832+58*ease(f.p)
    c.save()
    c.translate(x,y)
    c.rotate(.38+.32*ease(f.p))
    S.path(c,[(-102,-16),(-44,-9),(30,4),(112,13)],'3c506a',69)
    S.path(c,[(-102,-16),(-44,-9),(30,4),(112,13)],'78abc3',53)
    S.oval(c,112,13,10,27,'385873')
    c.restore()


def broke_loose(c,f):
    storm('00:00',False,False,True)(c,f)
    if f.p<.43:
        c.save()
        p=ease(f.p/.43)
        c.translate(350,236)
        c.rotate(.18*p)
        c.translate(-350,-236+32*p)
        S.draw_roof_slide(c,construction=True,scaffolding=False)
        c.restore()
    else:
        drifting_tube(f,c)


def clear_wall(c,f):
    S.park(c,'00:00',storm=True,crack=False,crowd=False,slide=False,sandbags=True,
           t=f.u, rain_strength=0)



def evacuate(c,f):
    storm('04:46',False)(c,f)
    for j in range(3):
        for i in range(6):
            x=160+i*225+(95+38*j)*f.u
            y=790+j*98
            h=119+j*54
            phase=f.u*13+i
            p=dict(face=.55,ll=(.38*math.sin(phase),.35),rl=(-.38*math.sin(phase),.35),
                   la=(-.40*math.sin(phase),0),ra=(.40*math.sin(phase),0))
            draw_char(c,S.EXTRAS[(i+j)%len(S.EXTRAS)],x,y,h,p)


festival_owen = a('OWEN',940,996,height=263,face=.4,crown='new')
phone_out = reach('OWEN',872,923,975,707,.20,crown='new',emo='sad')
dad_levee = a('DAD',1070,830,face=-.28,hard_hat=True,hold='phone',emo='sad')
stage_owen = reach('OWEN',1510,697,1545,570,.32,height=212,crown='new')
stage_host = reach('HOST',1621,697,1550,570,-.25,height=250,side='l')
stage_grim = reach('GRIMSBY',1535,697,1568,561,.18,height=251)
grim_rain = reach('GRIMSBY',622,898,686,544,.22,emo='sad')
give_owen = reach('OWEN',720,925,820,743,.41,crown='new',emo='sad')
give_grim = reach('GRIMSBY',933,922,820,743,-.42,side='l')
kai_bus = reach('KAI',1172,913,1217,691,.37,height=327)
def driver_in_window(f,c):
    c.save()
    c.rectangle(965,593,132,169)
    c.clip()
    S.box(c,1000,663,77,76,'6a5d5c',12)
    pose = dict(sit=True, face=.27)
    draw_char(c,CAST['MR_REED'],1032,821,223,pose)
    costume(c, 'MR_REED', *head_geometry(1032,821,223,pose),
            1032,821,223,pose,behind=False)
    S.path(c,[(1042,730),(1066,716),(1080,723)],'3d3b43',7)
    c.restore()

chain = (
    passing_actor('DEX',520,853,351),
    passing_actor('CROWD',680,856,365,wardrobe=ONESIE),
    passing_actor('ROSIE',840,816,248),
    passing_actor('CREW',1000,855,358),
    passing_actor('DAD',1160,822,361,hard_hat=True),
)

def badge_fx(f,c):
    onesie(f,c)

def dad_top(f,c):
    bx=1174
    S.sandbag(c,bx,410,80,27,1)

def news_camera(f,c):
    x,y=grip(f,'REPORTER')
    S.box(c,x-65,y-37,105,59,'3d414e',7)
    S.box(c,x-83,y-29,25,35,'aaa6ac',5)
    S.oval(c,x+21,y-23,5,5,'e9776c')

@static_set
def broadcast(c,f):
    festival_crowd(c,f)
    for x in (1032,1305):
        S.path(c,[(x,539),(x,799)],'887d76',8)
        S.path(c,[(x-26,799),(x+26,799)],'887d76',8)
    S.box(c,1010,354,328,193,'4a4d56',10)
    S.box(c,1024,369,300,143,'6f7f89',4)
    S.label(c,'LIVE • OWEN FEST',1174,464,26,'fff0db')

@static_set
def forecast(c,f):
    rain_window(c,f)
    phone_screen(c,1024,594,'PINEWOOD','5 INCHES TONIGHT')
    S.box(c,939,724,173,17,'745d55',4)

def cracked_in_dinner(f,c):
    dinner_table(f,c)
    S.box(c,766,784,135,24,'d9cbb5',3)
    S.path(c,[(778,792),(897,792)],'8e7663',2)

def pizza_banner(f,c):
    x,y=grip(f,'CROWD','l')
    rx,ry=grip(f,'CROWD','r')
    S.box(c,x,y-54,rx-x,61,'e8cca2',4)
    S.label(c,'FREE PIZZA!',(x+rx)/2,y-30,15)
    S.label(c,'PROBABLY.',(x+rx)/2,y-12,13)
    for px,py in ((x,y),(rx,ry)):
        S.oval(c,px,py,7,8,'be9274')


def horns(f,c):
    for i in range(3):
        x=1338+i*12
        S.path(c,[(x,660-i*7),(x+8,680),(x,698+i*7)],'e6d1a7',3)

shot('c08_n1',None,festival_crowd,(960,540,1))
shot('c08_n1','thousand',festival_crowd,(844,714,1.22),(festival_owen,))
shot('c08_n1','broadcasting',broadcast,(1172,622,1.39),
     (reach('REPORTER',1171,1012,1119,853,-.28),),(news_camera,))
shot('c08_n1','screen',storm(crowd=False),(1645,506,2.3))
shot('c08_n1','Ten',storm(crowd=False),(1637,509,3.0))
shot('c08_n2',None,festival_crowd,(845,698,1.28),(),(umbrellas,))
shot('c08_n2','umbrellas',festival_crowd,(665,742,1.63),(),(umbrellas,))
shot('c08_n3',None,storm(crowd=False),(899,688,1.72),(phone_out,),(incoming,))
shot('c08_dad4',None,flood_wall,(1063,642,1.74),(dad_levee,))
shot('c08_dad4','rising',flood_wall,(1080,564,2.12),(dict(dad_levee,x=1159),),(leak,))
shot('c08_n4',None,'home_kitchen_night',(701,665,1.59),dinner,(cracked_in_dinner,),grade='midnight')
shot('c08_n4','inch',flood_wall,(763,503,1.97))
shot('c08_n4','forty',festival_crowd,(960,540,1.0))
shot('c08_n4','Tonight',forecast,(1026,604,2.35),grade='midnight')
shot('c08_n5',None,flood_wall,(1005,590,1.69),(a('OWEN',841,830,face=.65,emo='shock',crown='new'),),(leak,))
shot('c08_n5','leaking',flood_wall,(1024,615,3.05),(),(leak,))
shot('c08_n5','people',festival_crowd,(1011,725,1.42),(),(umbrellas,leak))
shot('c08_n6',None,stage_set('05:00'),(1491,593,1.35),
     (a('OWEN',lambda f:1393+110*ease(f.p),lambda f:765-68*ease(f.p),act='walk',speed=.9,height=230,crown='new',
        feet_lock=lambda f:230*I.walk(f.u,.9)['travel']),stage_host))
shot('c08_n6','hands',stage_set('05:00'),(1592,564,2.2),(stage_owen,stage_host),(stage_mic,))
shot('c08_n6','countdown',stage_set('05:00'),(1640,513,3.23))
shot('c08_n6','breath',stage_set('05:00'),(1569,588,2.33),(stage_owen,),(stage_mic,))
shot('c08_owen6',None,stage_set('04:55'),(1551,582,2.04),(dict(stage_owen,bubble_side=-1),),(stage_mic,))
shot('c08_n7',None,festival_crowd,(870,710,1.35),
     (a('CROWD',879,948,height=234,act='laugh_bounce',emo='smile'),))
shot('c08_n7','poster',festival_crowd,(912,688,1.47),(a('CROWD',1024,995,height=279,motion_yaw=0,reach={'l':(-.30,-.55),'r':(.30,-.55)}),),(pizza_banner,))
shot('c08_n8',None,stage_set('04:51'),(1562,579,2.23),(dict(stage_owen,emo='sad'),),(stage_mic,))
shot('c08_n8','listens',festival_crowd,(831,716,1.31))
shot('c08_n8','boring',storm('04:49',False),(652,654,1.48),(grim_rain,),(newspaper_cover,))
shot('c08_n8','newspaper',storm('04:49',False),(636,653,1.70),(grim_rain,),(newspaper_cover,))
shot('c08_n9',None,stage_set('04:48'),(1353,657,1.45),
     (a('OWEN',lambda f:1503-93*ease(f.p),lambda f:697+74*ease(f.p),height=238,act='walk',speed=.8,facing=-1,
        feet_lock=lambda f:238*I.walk(f.u,.8,facing=-1)["travel"],crown='new'),))
shot('c08_n9','crowd',festival_crowd,(927,745,1.28),(a('OWEN',951,958,act='walk',speed=.9,facing=-1,crown='new'),))
shot('c08_n9','key',storm('04:48',False),(828,722,1.83),(give_owen,give_grim),(stage_key,))
shot('c08_owen7',None,storm('04:47',False),(823,668,1.69),(dict(give_owen,bubble_side=-1),give_grim),(stage_key,))
shot('c08_n10',None,stage_set('04:47'),(1613,583,2.12),(stage_grim,),(stage_mic,))
shot('c08_grim2',None,stage_set('04:46'),(1610,569,2.36),(dict(stage_grim,bubble_side=-1),),(stage_mic,))
shot('c08_n11',None,evacuate,(994,631,1.12))
shot('c08_n12',None,trapped,(909,655,1.25))
shot('c08_n12','trucks',trapped,(920,738,1.39))
shot('c08_n12','horn',rescue_bus,(879,676,1.15),(),(horns,))
shot('c08_n12','driving',rescue_bus,(1059,678,1.82),(),(driver_in_window,))
shot('c08_n12','megaphone',lambda c,f:rescue_bus(c,f,True),(1171,697,1.80),(kai_bus,),(megaphone,))
shot('c08_kai4',None,lambda c,f:rescue_bus(c,f,True),(1161,676,1.71),(dict(kai_bus,bubble_side=1),),(megaphone,))
shot('c08_n13',None,storm('00:01',False,True,True),(893,605,1.34),chain,(badge_fx,moving_bag))
shot('c08_n13','passed',storm('00:01',False,True,True),(835,692,1.52),chain,(badge_fx,moving_bag))
shot('c08_n13','faster',storm('00:01',False,True,True),(861,598,1.13),chain,(badge_fx,moving_bag))
shot('c08_n14',None,storm('00:00',False,True,True),(665,697,1.89),chain,(badge_fx,moving_bag))
shot('c08_n14','Rosie',storm('00:00',False,True,True),(852,722,1.89),chain,(badge_fx,moving_bag))
shot('c08_n14','Dad',storm('00:00',False,True,True),(1180,478,1.87),
     (reach('DAD',1190,473,1156,405,face=-.39,hard_hat=True,height=224),),(dad_top,))
shot('c08_n15',None,storm('00:00',False,True,True),(1648,506,2.35))
shot('c08_n15','snaps',broke_loose,(1041,551,1.07))
shot('c08_n15','Nobody',storm('00:00',False,False,True),(880,703,1.48),chain,(badge_fx,moving_bag))
shot('c08_n16',None,clear_wall,(929,554,1.12))
shot('c08_n16','inch',clear_wall,(1237,510,1.96))
shot('c08_n16','holds',clear_wall,(957,515,1.22))


# Resolution. The park epilogue shows the replacement wall and the slide removed.
from msh_a import eat, kai, owen_nachos, set_variant, desk_document, stack
from msh_b import dashboard, steering, reed, play_gym, rosie_stage, sunflower


@static_set
def resolution_office(c, f):
    S.office_art(c, show_chair=False)


@static_set
def rebuilt_levee(c, f):
    S.park(c, '', slide=False, stage=False)
    S.box(c, 0, 415, 1920, 252, '9b9992', 0, '64666a')
    for row in range(5):
        y = 425 + row * 47
        for x in range(-100 + row % 2 * 70, 1930, 139):
            S.box(c, x, y, 136, 44, ('b3aea2', 'aaa79e', 'a7a29a')[(x + row) % 3], 4)
    S.box(c, 0, 403, 1920, 22, 'c2bbae', 4)
    S.box(c, 1202, 475, 246, 128, 'e2d9c5', 6, '666662')
    S.label(c, 'PINEWOOD LEVEE', 1325, 509, 20)
    S.label(c, '12 FT', 1325, 546, 28)
    S.label(c, 'FUNDED BY SLIDE PROCEEDS', 1325, 588, 15, '433d3a')


def mayor_papers(f, c):
    desk_front(f, c)
    stack(c, 1078, 754)
    desk_document(c, 962, 754, 'TOWN BUDGET')


def podium(f, c):
    S.box(c, 882, 778, 184, 163, '805840', 8, '554437')
    S.box(c, 868, 768, 211, 26, 'ab815f', 4)
    S.label(c, 'PINEWOOD', 974, 837, 20, 'fff0d3')


@static_set
def sunny_bus_stop(c, f):
    S.bus_stop_rain(c, wet=False)
    S.halo(c, 560, 200, 570, 'ffe6a2', .26)
    c.save()
    c.translate(1420, 1035)
    c.scale(1.59, 1.92)
    vehicle(c, 0, 0, True)
    c.restore()


@static_set
def recess(c, f):
    S.gradient(c, 0, 0, 1920, 1080, '8dc1d1', 'b8c882')
    S.box(c, 0, 623, 1920, 457, 'b0bc87', 0)
    for x in (220, 494, 1395, 1695):
        S.tree(c, x, 770, .80)
    S.box(c, 690, 346, 540, 286, 'a67963', 4, '835c50')
    S.label(c, 'PINEWOOD ELEMENTARY', 960, 403, 23, 'fff1d5')
    for x in (724, 864, 1004, 1144):
        S.box(c, x, 443, 54, 85, '647d86', 4)
    S.box(c, 781, 778, 362, 46, '997f5e', 4, '675a45')
    for x in (801, 1109):
        S.box(c, x, 852, 18, 66, '716655', 4)
    S.box(c, 779, 846, 367, 25, 'b89c71', 5, '766648')


@static_set
def crown_kitchen(c, f):
    S.kitchen_art(c, dining=False)


def crown_workbench(f, c):
    S.table(c, 706, 872, 503, 1001, 'ac805a')
    S.crown(c, 936, 872, .58, 'taped')
    S.oval(c, 1018, 871, 17, 10, 'f5e3aa', '9a8868')
    S.oval(c, 1018, 870, 7, 5, 'ab8963')
    S.box(c, 1047, 842, 21, 30, 'bd5986', 4)
    S.box(c, 1048, 837, 19, 8, 'e5d9bb', 3)


reading_grim = a('GRIMSBY', 960, 913, sit=True, emo='think',
                 motion_yaw=.06, reach={'l':(-.16,-.40),'r':(.15,-.39)}, look=(.05,.48))
return_bus = a('MRS_ALVAREZ', 669, 913, face=.37, emo='smile')
recess_owen = a('OWEN', 878, 913, face=.37, sit=True, nochair=True)
recess_kai = a('KAI', 1032, 913, face=-.33, sit=True, nochair=True)
watching_owen = a('OWEN', 1172, 811, face=-.32, height=245, sit=True)
applauding_owen = dict(watching_owen, motion_yaw=0, elbow={'l':-1,'r':1},
                      reach_path=lambda f: {
                          'l':(-.045-.08*abs(math.sin(f.u*8)),-.48),
                          'r':(.045+.08*abs(math.sin(f.u*8)),-.48),
                      })

def clap_hands(f, c):
    for side in ('l', 'r'):
        x, y = grip(f, 'OWEN', side)
        S.oval(c, x, y, 8.1, 8.5, 'edc09c', '936446')

old_owen = dict(eat, height=318, emo='smile')
ending_rosie = a('ROSIE', 1295, 971, face=-.35, crown='taped', emo='smile')
ending_board = set_variant(S.gym_night, lines=('GRIMSBY 9,000', 'WRITE-IN: OWEN 1'))
grimsby_board = set_variant(S.gym_night, lines=('GRIMSBY 9,000',))
counting_board = set_variant(S.gym_night, lines=('COUNTING BALLOTS',))

shot('c09_n1', None, resolution_office, (960,665,1.39), (reading_grim,), (mayor_papers,))
shot('c09_n1', 'reads', resolution_office, (960,678,2.02), (reading_grim,), (mayor_papers,))
shot('c09_n1', 'speeches', 'cityhall_steps', (970,580,1.19),
     (a('GRIMSBY',976,921), a('CROWD',784,993, height=263,face=.44),
      a('CREW',1175,993,height=267,face=-.38)), (podium,))
shot('c09_n2', None, sunny_bus_stop, (980,599,1.03), (return_bus,))
shot('c09_n2', 'drives', dashboard, (961,646,1.67), (reed,), (steering,))
shot('c09_n2', 'Alvarez', sunny_bus_stop, (760,665,1.63), (return_bus,))
shot('c09_n3', None, rebuilt_levee, (960,566,1.03),
     (a('DAD',1088,910,face=-.27,hard_hat=True),))
shot('c09_n3', 'paid', rebuilt_levee, (1197,589,1.57),
     (a('DAD',1088,910,face=-.27,hard_hat=True),))
shot('c09_n3', 'dinner', 'home_kitchen_night', (688,719,1.65), dinner,
     (dinner_table,), grade='midnight')
shot('c09_n3', 'listen', 'home_kitchen_night', (688,747,2.19), dinner,
     (dinner_table,), grade='midnight')
shot('c09_n4', None, recess, (961,677,1.37), (recess_owen,recess_kai))
shot('c09_n4', 'Kai', recess, (952,759,2.01), (recess_owen,recess_kai))
encore_gym = static_set(lambda c, f: play_gym(c, f, occupied=True))

shot('c09_n5', None, encore_gym, (965,605,1.13),
     (rosie_stage,watching_owen), (sunflower,), grade='warm')
shot('c09_n5', 'line', encore_gym, (961,516,1.95),
     (dict(rosie_stage,mouth=.5),), (sunflower,), grade='warm')
shot('c09_n5', 'clapping', encore_gym, (1070,654,1.76),
     (rosie_stage,applauding_owen), (sunflower,clap_hands), grade='warm')
shot('c09_n6', None, crown_kitchen, (948,704,1.59),
     (reach('ROSIE',852,983,881,852,face=.1,side='l'),), (crown_workbench,))
shot('c09_n6', 'Tape', crown_kitchen, (949,828,3.68), effects=(crown_workbench,))
shot('c09_n6', 'just', crown_kitchen, (934,820,4.42), effects=(crown_workbench,))

shot('c10_n1', None, counting_board, (1111,597,1.05), (old_owen,kai,ending_rosie), (owen_nachos,))
shot('c10_n1', 'nachos', counting_board, (1060,714,2.82), (old_owen,), (owen_nachos,))
shot('c10_n1', 'Grimsby', grimsby_board, (960,386,2.10))
shot('c10_n1', 'Write', ending_board, (960,397,2.24))
shot('c10_n2', None, ending_board, (1190,786,1.93),
     (dict(old_owen, face=.38, look=(.38,.2)), ending_rosie), (owen_nachos,))
shot('c10_n2', 'shrugs', ending_board, (1295,779,2.57),
     (dict(ending_rosie,la=(-.63,-.86),ra=(.63,.86)),))
shot('c10_rosie1', None, ending_board, (1274,766,2.20),
     (dict(ending_rosie,bubble_side=-1),))
shot('c10_n3', None, ending_board, (1190,772,1.78),
     (dict(old_owen,face=0),ending_rosie), (owen_nachos,))
