"""Chapters 4–6, from the midnight broadcast through Mia's fading memory."""
from ish_a import (
    a, wide, med, close, fx, art, STREET, PORCH, MERCH, K, KN, LIVING, TVSET,
    sold, contract, hand,
)
from gprops import *

SETS["park_living_tv_clean"] = isets.park_living_tv_clean
STAIRS = "park_living_tv_clean"
BEDROOM = "leo_room"
MUSEUM = "maple_museum"
GUEST = "guest_room"


def ladder_shift(f):
    return 10*math.sin(f.u*18)*math.sin(math.pi*f.p)**2


@B
def shaking_ladder(f, c):
    c.save()
    c.translate(ladder_shift(f), 0)
    isets.stair_ladder(c)
    c.restore()


def climbing_foot(f):
    return 904-104*min(2, int(f.p*3))/2


def climbing_x(f):
    return 1829+(980-climbing_foot(f))*.30


GRIP = {"l":(-.105,-.51),"r":(.11,-.66)}
CLIMB = a("GRAVES", climbing_x, climbing_foot, .53, (.9,-.5), height=480,
          motion_yaw=.65, reach=GRIP)
UPPER = a("GRAVES", 1921, 690, .45, (.9,-.27), height=480, motion_yaw=.57, reach=GRIP)
GRIP_LEO = a("LEO", 1722, 1125, .65, (.9,-.25), height=484, motion_yaw=.59,
             reach_path=lambda f: {"r":((122+ladder_shift(f))/484,-.35),"l":((91+ladder_shift(f))/484,-.32)})


@B
def stair_camera(f, c):
    isets.tripod(c, 2090, 806, 400, camera=True)


def impact_shake(f):
    k = clamp(f.u/.28)
    return (14*math.sin(4*math.pi*k)*(1-k), -19*math.sin(3*math.pi*k)*(1-k))


def fall_x(f):
    return 1921-491*ease(f.u/.76)


def fall_y(f):
    return 690+513*clamp(f.u/1.22)**2


FALL = a("GRAVES", fall_x, fall_y, -.54, (-.8,.3), height=480, motion_yaw=-.52,
         lean_path=lambda f: -.58*ease(f.u/.7), la=(-2.1,-.35), ra=(1.94,.36), emo="shock")
DOWN = a("GRAVES", 1430, 1214, -.72, (-1,-.30), height=480, sit=True, nochair=True,
         motion_yaw=-.87, root_y=.19, lean=1.03,
         reach={"r":(.35,-.045)}, emo="shock")
WITNESS = a("LEO", 1030, 1230, .66, (.9,.67), height=484, emo="shock")


@B
def landing_floor(f, c):
    isets.oval(c, 1520, 1215, 173, 16, "a28a7d")


def injured(c):
    isets.line(c, [(1428,1124),(1500,1175),(1580,1188)], C("dad9d3"), 38)
    isets.line(c, [(1500,1155),(1496,1191)], C("c2c4be"), 3)
    isets.oval(c, 1584, 1186, 21, 19, "ebe9df", "818289")


def local_news(headline, content=None):
    def effect(f, c):
        def display(c, x, y, w, h, f):
            box(c,x,y,w,h,"e9e2d6",0)
            box(c,x,y,w,h*.12,"49464e",0)
            txt(c,"MAPLE NEWS",x+w*.5,y+h*.085,w*.076,(1,1,1))
            if content:
                content(c,x,y+h*.13,w,h*.61,f)
            for row,label in enumerate(headline.split("\n")):
                txt(c,label,x+w*.5,y+h*(.82+row*.087),w*.078)
        phone(c, 1170, 800, .89, display, f)
    return effect


def empty_stairs(c, x, y, w, h, f):
    c.save(); c.rectangle(x,y,w,h); c.clip()
    c.translate(x,y); c.scale(w/760,h/740); c.translate(-1615,-410)
    isets.park_living_tv(c, 2400, 1350)
    c.restore()



def live_replay(f,c):
    def broadcast(c,x,y,w,h,f):
        empty_stairs(c,x,y,w,h,f)
        lower_third(c,x,y,w,h,"REPLAY  •  50 MILLION WATCHING")
    tv(c,790,487,760,broadcast,f)

def cast_notice(c,x,y,w,h,f):
    box(c,x,y,w,h,"84938d",0)
    isets.oval(c,x+w*.52,y+h*.79,w*.41,h*.07,"6a7976")
    isets.line(c,[(x+w*.21,y+h*.31),(x+w*.43,y+h*.61),(x+w*.78,y+h*.65)],C("deded6"),39)
    for k in range(4):
        px=x+w*(.46+k*.073)
        isets.line(c,[(px,y+h*.56),(px-3,y+h*.69)],C("a3a9a4"),3)
    isets.oval(c,x+w*.79,y+h*.65,20,27,"e7e8df","8c9490")


# ---- c04 / the broadcast
X("c04_n1", None, TVSET, wide(1590, 668), None, [CLIMB], [stair_camera], grade="night")
X("c04_n1", "fix", TVSET, med(1930, 479, 1.55), None, [UPPER], [stair_camera], grade="night")
X("c04_n1", "You", TVSET, close(1570, 803), None, [a("LEO", 1570, 1185, .66, (.97,-.62), emo="smile")], grade="night")
X("c04_n1", "shake", STAIRS, wide(1720, 657, 1.04), None, [GRIP_LEO, dict(UPPER,x=lambda f:1921+ladder_shift(f))], [shaking_ladder, stair_camera], grade="night")
X("c04_n2", None, TVSET, close(1930, 480, 1.77), None, [dict(UPPER,la=(-1.1,-.2),emo="shock")], [stair_camera], grade="night")
X("c04_n2", "falls", STAIRS, wide(1635, 680), None, [FALL, GRIP_LEO], [shaking_ladder, stair_camera], grade="night", off=.14)
X("c04_n2", "falls", STAIRS, med(1425, 962, 1.61), None, [DOWN, WITNESS], [landing_floor], grade="night", shake=impact_shake, off=1.36, name="c04_n2_impact")
X("c04_n2", "leg", STAIRS, med(1125, 834, 1.84), None, [WITNESS, DOWN], [landing_floor], grade="night")
X("c04_n3", None, STAIRS, med(1255, 863, 1.52), None, [DOWN, WITNESS], [landing_floor], grade="night")
X("c04_n3", "He's", STAIRS, close(1025, 769, 2.55), None, [WITNESS], grade="night")
X("c04_graves2", None, STAIRS, med(1285, 878, 1.74), None, [dict(DOWN, emo="angry", la=(-1.1,-.18)), WITNESS], [landing_floor], grade="night")
X("c04_n4", None, LIVING, med(1170, 825, 1.94), None, [], [live_replay], grade="night")
X("c04_n4", "morning", "hospital", close(1170, 822, 2.03), None, [], [local_news("GRAVES SHOW\nCANCELED", cast_notice)])
X("c04_n4", "cast", "hospital", med(1420, 845, 1.46), None, [a("GRAVES",1430,1148,-.25,(-.36,.7),sit=True,emo="sad")], [fx(injured)])


# ---- c05 / the footage singles out Theo
def archives(c,x,y,w,h,f):
    box(c,x,y,w,h,"97a3a1",0)
    box(c,x,y+h*.73,w,h*.27,"9b8f84",0)
    c.save(); c.rectangle(x,y,w,h); c.clip(); c.translate(x,y)
    c.scale(w/660,h/620); c.translate(-810,-360)
    isets.facade(c,False)
    c.restore()
    tx=x+w*(.24+.25*f.p)
    h_theo=h*.42
    draw_char(c,CAST["THEO"],tx,y+h*.92,h_theo,I.walk(f.u,.67),f.t)
    rng=random.Random(46+int(f.t*8))
    for _ in range(315):
        c.set_source_rgba(.17,.13,.18,.20 if rng.random()>.5 else .08)
        c.rectangle(x+rng.random()*w,y+rng.random()*h,1+rng.random()*3,2)
        c.fill()
    txt(c,"ARCHIVE",x+w*.15,y+h*.13,17,(1,1,1))


def school_group(f,c):
    for i,(x,y,h,who) in enumerate(((745,1170,511,"PUPIL"),(1050,1150,495,"PLAYER"),(1680,1180,565,"CREW"))):
        draw_char(c,CAST[who],x,y,h,dict(face=.66 if i<2 else -.66,hold="phone_out"),f.t)


def bike(c, egged=True):
    x,y=1220,1180
    for dx in (-142,142):
        isets.oval(c,x+dx,y-67,66,66,"4a4650","27262d")
        isets.oval(c,x+dx,y-67,56,56,"c1b297","8a8179")
        for angle in range(0,360,60):
            rad=math.radians(angle)
            isets.line(c,[(x+dx,y-67),(x+dx+53*math.cos(rad),y-67+53*math.sin(rad))],C("837c78"),2)
    for pts in (((x-142,y-67),(x-59,y-167),(x+23,y-61),(x-142,y-67)),
                ((x-59,y-167),(x+91,y-169),(x+23,y-61)),
                ((x+142,y-67),(x+91,y-169),(x+78,y-197),(x+114,y-202))):
        isets.line(c,pts,C("8c6163"),12)
    box(c,x-87,y-180,58,13,"4e4452",5)
    for dx,dy in (((-105,-101),(-24,-153),(88,-145),(192,-12)) if egged else ()):
        isets.oval(c,x+dx,y+dy,23,11,"eee0b8")
        isets.oval(c,x+dx+5,y+dy-1,9,6,"e5b84d")


THEO_SAD = a("THEO", 1290, 1209, -.3, (-.4,.6), emo="sad")
X("c05_n1", None, LIVING, close(1170, 813, 2.03), None, [], [local_news("WHO IS THE BOY?", empty_stairs)])
X("c05_n2", None, LIVING, close(1170, 813, 2.04), None, [], [local_news("OLD NEWS FOOTAGE", archives)])
X("c05_n2", "orange", LIVING, close(1170, 735, 2.67), None, [], [local_news("THE ORANGE HOODIE", archives)])
X("c05_n3", None, LIVING, close(1170, 814, 2.12), None, [], [local_news("FAKE GHOST?", archives)])
X("c05_n3", "People", "school_gate", wide(1235, 788, 1.13), None, [dict(THEO_SAD,x=1245,act="walk",speed=.31)], [B(school_group)], off=-0.44)
X("c05_n3", "His", LIVING, med(1270, 868, 1.61), None, [
    a("THEO",1120,1190,.55,(.83,.35),act="hand_off",role=0,anchors=((1120,1190,523),(1400,1195,605)),emo="sad"),
    a("PUPIL",1400,1195,-.7,(-.83,.3),height=605,act="hand_off",role=1,anchors=((1120,1190,523),(1400,1195,605))),
])
X("c05_n3", "bike", PORCH, close(1220, 1065, 2.43), None, [], [fx(bike)])

X("c05_n4", None, STREET, med(1300, 800, 1.48), None, [
    a("LEO",1175,1230,.65,(.9,0),emo="sad"),
    a("REPORTER",1580,1200,.66,(.9,0),hold="phone_out"),
])
X("c05_n4", "But", MERCH, med(1315, 870, 1.85), None, [], [fx(sold)])
X("c05_n4", "forty", TVSET, close(1270, 958, 2.61), None, [], [fx(lambda c:(table(c,1070,1515,1020),contract(c)))])
X("c05_n4", "Mom", "hospital", med(1300, 790, 1.64), None, [
    a("MOM",1230,1193,.63,(.92,.05),act="walk",speed=.32,hold="box",emo="sad")], grade="night")


# A shallow porch roof puts Theo at the second-floor window.
def bedroom_window(c, w, h):
    isets.leo_room(c,w,h)
    isets.sash(c,923,278,523,428,True)
    box(c,933,294,504,401,"3e435b",0)
    for x,y in ((980,333),(1265,353),(1362,309),(1163,292)):
        isets.oval(c,x,y,3,3,"e2d6a6")
    isets.poly(c,[(933,618),(1437,589),(1437,695),(933,695)],"716777","554f62")
    for x in range(960,1420,43):
        isets.line(c,[(x,619),(x+19,692)],C("5a5366"),3)


SETS["leo_window_night"] = bedroom_window
WINDOW = "leo_window_night"
OUTSIDE = a("THEO",1165,694,.64,(.95,.42),height=406,emo="sad")
INSIDE = a("LEO",1595,1150,-.8,(-.98,-.76),emo="sad")
DOORSTEP_DOG = a("BISCUIT",1815,1195,dog_pose="sit")


def open_sash(f,c):
    box(c,908,264,27,454,"d4c7b0",4)
    box(c,1435,264,27,454,"d4c7b0",4)
    box(c,904,262,563,23,"e4d4b9",4)
    box(c,899,690,576,33,"e4d4b9",4,"a78c7a")
    box(c,926,713,522,13,"ad9485",3)


def knock(f):
    return {"r":(.25+.042*abs(math.sin(8*f.u)),-.62)}


X("c05_n5", None, STREET, close(1175,790,2.37), None, [
    a("LEO",1175,1230,.65,(.87,.4),emo="sad")], grade="sad")
X("c05_n5", "Theo", WINDOW, med(1300,595,1.46), None, [
    dict(OUTSIDE,motion_yaw=.66,reach_path=knock), INSIDE], [open_sash], grade="night")
X("c05_theo1", None, WINDOW, med(1270,520,1.8), None, [OUTSIDE,INSIDE], [open_sash], grade="night")
X("c05_leo1", None, WINDOW, med(1350,630,1.49), None, [OUTSIDE,INSIDE,DOORSTEP_DOG], [open_sash], grade="night")
X("c05_n6", None, WINDOW, close(1187,452,2.8), None, [OUTSIDE], [open_sash], grade="night")
X("c05_theo2", None, WINDOW, med(1240,552,1.82), None, [OUTSIDE,INSIDE], [open_sash], grade="night")
X("c05_n7", None, BEDROOM, med(1290,740,1.35), None, [INSIDE,DOORSTEP_DOG], grade="warm")
X("c05_n7", "Or", WINDOW, med(1300,733,1.46), None, [INSIDE,DOORSTEP_DOG], [open_sash], grade="night")


# ---- c06 / the house forgets
def paint_roller(f,c):
    x,y=hand(f,"MOM","r")
    isets.line(c,[(x,y),(x+48,y-49),(x+44,y-97)],C("8e8d84"),7)
    box(c,x+2,y-110,87,23,"fffaf0",7,"bbb5a8")
    box(c,1505,1128,77,68,"bbb7ab",7,"847d72")
    isets.oval(c,1544,1129,41,10,"fff9e8","afa99e")


def museum_ticket(f,c):
    box(c,1765,835,175,36,"f5ecd6",3)
    txt(c,"$20 ADMISSION",1853,860,18)


BED_LEO = a("LEO",1100,1230,-.55,(-.75,.16),emo="sad")
TOURIST = a("PUPIL",1125,1220,-.62,(-.92,.55),height=554)
TOURIST_2 = a("CREW",1510,1235,-.54,(-.8,.4),height=568)
X("c06_n1", None, BEDROOM, wide(1160,760), None, [BED_LEO,a("BISCUIT",1370,1225,dog_pose="sit")], grade="sad")
X("c06_n2", None, GUEST, wide(1190,764), None, [a("MOM",1730,1200,-.25,(0,.45),hold="book",mouth=.48),BED_LEO])
X("c06_n2", "forty", GUEST, med(1650,820,1.45), None, [
    a("MOM",1640,1160,.55,(.95,-.39),motion_yaw=.62,reach_path=lambda f:{"r":(.22,-.53-.13*math.sin(f.u*3))}),
], [paint_roller], n=2)
X("c06_n2", "fifty", MUSEUM, wide(1190,741), None, [a("DAD",1630,1220,.55,(.93,.43),hold="box")], [museum_ticket])
X("c06_n2", "Mister", MUSEUM, close(650,471,2.9), None, [], [museum_ticket])
X("c06_n2", "Twenty", MUSEUM, med(1835,865,2.22), None, [a("DAD",1535,1215,.58,(.94,.57),hold="book")], [museum_ticket], off=0.23)
X("c06_n3", None, MUSEUM, wide(1180,765), None, [dict(TOURIST,x=1020,act="walk",speed=.31),TOURIST_2,a("LEO",1810,1195,-.62,(-.9,.07),emo="sad")])
X("c06_n3", "point", MUSEUM, med(965,855,1.50), None, [dict(TOURIST,act="point",direction=-1),TOURIST_2])
X("c06_n3", "asks", MUSEUM, med(1390,805,1.78), None, [a("LEO",1510,1225,-.65,(-.91,-.04),mouth=.35),dict(TOURIST,face=.7,look=(1,0),mouth=.43)])


PORTERS = (Ch("Porter","66615c",hair="bun"), Ch("Porter","ae987c",hair="beanie",hair_col="554944"))


def carrier(f,c,x,y,h,facing):
    draw_char(c,PORTERS[0 if facing>0 else 1],x,y,h,
              dict(I.walk(f.u,.48,facing=1), reach={"r" if facing>0 else "l":(.228*facing,-.46)}),f.t)


def passing_door(f,c):
    elapsed = f.t-tw("c06_n4","Two")
    swap = tw("c06_n4","Behind")-tw("c06_n4","Two")
    if elapsed <= swap:
        x=600+590*ease(elapsed/swap)
    else:
        x=1190+575*ease((elapsed-swap)/(tw("c06_n4","About")-tw("c06_n4","Behind")))
    carrier(f,c,x-114,1138,501,1)
    box(c,x,449,372,645,"ad875d",8,"76594e")
    box(c,x+26,477,313,286,"c5a378",6,"987857")
    box(c,x+26,786,313,277,"c09c6e",6,"987857")
    isets.oval(c,x+319,855,13,12,"e9c172","9a784d")
    carrier(f,c,x+484,1146,491,-1)


ASKER = a("PLAYER",1410,1120,-.60,(-.95,0),hold="book")
SWAPPED = a("CREW",1410,1120,-.62,(-.91,0),hold="book",height=578)
LOCAL = a("PUPIL",1040,1115,.63,(.94,-.08),height=557)
X("c06_n4", None, PORCH, wide(1230,737,1.13), None, [LOCAL,ASKER], grade="flash")
X("c06_n4", "asks", PORCH, med(1200,763,1.62), None, [dict(LOCAL,act="point",direction=1),dict(ASKER,mouth=.44)], grade="flash")
X("c06_n4", "Two", PORCH, wide(1260,736), None, [LOCAL,ASKER], [passing_door], grade="flash")
X("c06_n4", "Behind", PORCH, med(1365,759,1.12), None, [LOCAL,SWAPPED], [passing_door], off=0., grade="flash")
X("c06_n4", "About", PORCH, med(1250,773,1.66), None, [dict(LOCAL,act="point",direction=1),SWAPPED], grade="flash")
X("c06_n4", "Your", K, med(1210,812,1.42), None, [
    a("LEO",635,1205,.64,(.91,.05),emo="sad"),a("DAD",1480,1195,.30,(.62,.56),hold="cup"),
], [art], grade="sad")


def old_photo(c):
    box(c,298,502,101,123,"fffaf0",3,"d4ccbc")
    box(c,307,513,83,88,"fffefa",2)
    isets.oval(c,349,502,9,9,isets.CORAL)


def coupon(c,x=283,y=531):
    box(c,x,y,146,69,"fff2c8",5,"c9a15d")
    txt(c,"MAPLE PIZZA",x+73,y+25,18)
    txt(c,"$5 OFF",x+73,y+53,21,C("9b4e4d"))


@B
def late_fridge(f,c):
    old_photo(c)
    coupon(c)
    isets.drawing(c,255,671,.94,.31)


def place_coupon(f,c):
    x,y=hand(f,"MOM","l")
    coupon(c,x-108,y-35)


X("c06_n5", None, K, close(352,575,4.23), None, [], [fx(old_photo)])
X("c06_n5", "Mom", K, med(535,646,2.22), None, [
    a("MOM",657,1110,-.57,(-.88,-.65),height=625,motion_yaw=-.65,
      reach_path=lambda f:{"l":(-.22-.22*ease(f.u/1.35),-.59-.28*ease(f.u/1.35))}),
], [B(fx(old_photo)),place_coupon])

DINNER_MOM = a("MOM",845,1232,.48,(.82,0),sit=True,hold="cup")
DINNER_DAD = a("DAD",1235,1230,-.52,(-.83,.03),sit=True,hold="cup")
DINNER_MIA = a("MIA",1628,1236,-.22,(-.12,.7),sit=True,emo="sad",**LAP)
DINNER = [DINNER_MOM,DINNER_DAD,DINNER_MIA]
X("c06_n6", None, KN, wide(1190,795,1.16), None, DINNER+[a("LEO",1900,1150,-.63,(-.94,.3),emo="sad")], [late_fridge],grade="night")
X("c06_dad1", None, KN, med(1170,829,1.83), None, DINNER, [late_fridge],grade="night")
X("c06_n7", None, KN, med(1215,825,1.59), None, [dict(DINNER_MOM,emo="laugh",mouth=.71),DINNER_DAD,DINNER_MIA], [late_fridge],grade="night")
X("c06_mia1", None, KN, close(1617,919,2.53), None, [DINNER_MIA], [late_fridge],grade="night")
X("c06_n8", None, KN, med(1040,800,1.7), None, [DINNER_MOM,DINNER_DAD], [late_fridge],grade="night")
X("c06_n8", "tell", KN, med(1410,826,1.68), None, [DINNER_MOM,dict(DINNER_DAD,face=.61,look=(.95,.48),mouth=.55),DINNER_MIA], [late_fridge],grade="night")
X("c06_n8", "quiet", KN, close(1628,928,2.65), None, [dict(DINNER_MIA,look=(0,.94))], [late_fridge],grade="night", off=-0.38)


def draw_phase(f):
    return ease((f.u-.56)/1.0)


def page_reach(f):
    k=draw_phase(f)
    return {"l":(-.53+.24*k,-.82+.20*k),"r":(-.22+.22*k,-.82+.20*k)}


@B
def fridge_before_lift(f,c):
    old_photo(c)
    coupon(c)
    if f.u < .56:
        isets.drawing(c,255,671,.94,.31)


def carried_page(f,c):
    if f.u >= .56:
        k=draw_phase(f)
        isets.drawing(c,255+139*k,671+133*k,.94-.40*k,.31)


X("c06_n8", "takes", K, med(441,785,2.05), None, [
    a("MIA",533,1085,-.65,(-.9,-.63),act="pick_up",duration=1.7,
      motion_yaw=-.57,root_x=0.,root_y=0.,lean=0.,hold=None,grip=None,reach_path=page_reach,emo="sad"),
], [fridge_before_lift,carried_page])
X("c06_n9", None, K, close(456,808,3.0), None, [], [fx(lambda c:isets.drawing(c,266,665,1.57,.31))],grade="warm")
X("c06_n9", "giant", K, close(565,784,5.3), None, [], [fx(lambda c:isets.drawing(c,266,665,1.57,.24))],grade="warm")


def sleeping_mia(f,c):
    box(c,834,1010,692,167,"986f62",18,"6e5560")
    box(c,852,960,663,90,"eee5cf",21,"8e7b77")
    box(c,866,953,177,73,"f6ebd8",16,"b29e8d")
    c.save();c.translate(959,995);c.rotate(-math.pi/2)
    ch=CAST["MIA"]
    I._hair(c,ch,0,0,49,0,False)
    glossy_ball(c,0,0,49,ch.head)
    I._hair(c,ch,0,0,49,0,True)
    speaking = 1 if tw("c06_n10","Leeeh") <= f.t < tw("c06_n10","And") else 0
    I._face(c,ch,0,0,49,{"blink":1,"mouth":.32*speaking*(.65+.35*math.sin(f.t*13))},f.t)
    c.restore()
    box(c,1010,965,491,114,"9d7ba5",19,"6d597b")


X("c06_n10", None, "bedroom_night", wide(1200,820,1.2), None, [], [sleeping_mia],grade="night")
X("c06_n10", "Leeeh", "bedroom_night", close(985,980,3.12), None, [], [sleeping_mia],grade="night")
X("c06_n10", "stops", "bedroom_night", med(1125,926,1.85), None, [], [sleeping_mia],grade="night", off=0.1)
