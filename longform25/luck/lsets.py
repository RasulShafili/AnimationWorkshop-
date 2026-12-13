"""World-space set dressing and reusable Luck locations."""
from contextlib import contextmanager
from functools import lru_cache
import math
import random

import cairo

from lcast import A, I, K, cat, clover, draw, person_shadow, teddy, ticket
from sets_kit import box, oval, poly, line, label, gradient, halo

F = K.FLOOR
W, H = K.W, K.H
GROUND = {"street":1155, "arcade":1120, "schoolyard":1120, "classroom":1120,
          "soccer":1120, "shop":1120, "house":1130, "studio":1110,
          "market":1120, "fair":1225}
KITCHEN_TOP = 929
BED = K.MARKS["bedroom"]["seats"]["bed"][1]
WHEEL_HUB = (1440, 565)
# Roughly 31 world units per metre at the wheel's depth.
WHEEL_RADIUS = 425
WHEEL_TILT = math.radians(-7)
CABIN_HEIGHT = 78
LILY_CABIN_TILT = -.14
WHEEL_GROUND = 1120
GARAGE_SEAT = (1438, 996)
GARAGE_BENCH = 958
QUIZ_SEAT = 1018


@contextmanager
def prop_drawing():
    """Suppress the set kit's furniture shadows during this film's draw pass."""
    original = K.shadow
    K.shadow = lambda *_: None
    try:
        yield
    finally:
        K.shadow = original


def wheel_well(c,axle,radius,travel=0):
    c.new_sub_path()
    c.save()
    c.translate(axle,-radius)
    c.scale(radius*1.20,radius*1.18+travel)
    c.arc(0,0,1,math.pi,math.tau)
    c.restore()
    c.set_source_rgb(*I.C("38313c"))
    c.fill()


def wheel_tire(c,x,y,r,roll=0):
    center = y-r
    oval(c,x,center,r,r,"292632")
    oval(c,x,center,r*.81,r*.81,"413c48")
    oval(c,x,center,r*.58,r*.58,"c6c0c3")
    oval(c,x,center,r*.47,r*.47,"76717e")
    for j in range(5):
        angle = roll+j*math.tau/5
        dx,dy = math.cos(angle),math.sin(angle)
        line(c,((x+dx*r*.16,center+dy*r*.16),(x+dx*r*.45,center+dy*r*.45)),
             "c6c0c3",r*.092)
    oval(c,x,center,r*.19,r*.19,"ded6d6")


def vehicle_path(c, start, segments, fill, edge=None, weight=4):
    c.new_path()
    c.move_to(*start)
    for segment in segments:
        if len(segment) == 2:
            c.line_to(*segment)
        else:
            c.curve_to(*segment)
    c.close_path()
    I.fill_line(c,I.C(fill),weight,I.C(edge) if edge else None)


def fenders(c, axles, radius, color):
    for axle in axles:
        center = -radius
        c.new_sub_path()
        c.arc(axle,center,radius*1.15,math.pi,math.tau)
        c.set_source_rgb(*I.C(color))
        c.set_line_width(radius*.13)
        c.stroke()


TRUCK_AXLES = (-1565,-1300,25)
TRUCK_TIRE = 107
RESCUE_DECK = -372


def truck(c,x,ground,s=1,kind="delivery",driver=False,*,pitch=0,roll=0,projection=1):
    c.save()
    c.translate(x,ground)
    c.scale(s*projection,s)
    rescue = kind == "rescue"
    news = kind == "news"
    body,trim = {"delivery":("ce8056","874e3c"), "news":("e4ded0","686c79"),
                 "rescue":("bd5355","833743")}[kind]
    roof = RESCUE_DECK-16 if rescue else -907
    bed = -255
    # The wheel centers stay on the road as the chassis moves on its springs.
    for axle in TRUCK_AXLES:
        wheel_well(c,axle,TRUCK_TIRE,abs(pitch*axle))
        wheel_tire(c,axle,0,TRUCK_TIRE,roll)
    c.save()
    c.translate(0,-135)
    c.rotate(pitch)
    c.translate(0,135)
    # Mask the wheel openings out of the entire sprung assembly.
    c.rectangle(-2050,-1100,2450,1250)
    for axle in TRUCK_AXLES:
        c.new_sub_path()
        c.arc(axle,-TRUCK_TIRE,TRUCK_TIRE*1.17,0,math.tau)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    box(c,-1819,-259,2034,132,"43404b",20)
    box(c,-1130,-200,431,87,"615a61",12)
    box(c,-1720,-156,548,22,"706069",5)
    box(c,-1852,roof,1495,bed-roof,body,14)
    box(c,-1840,roof+13,1469,16,"edb095" if not news else "f6ecdd",5)
    line(c,((-1838,bed-17),(-376,bed-17)),trim,8)
    box(c,-1854,-312,22,59,"9b3c4b",5)
    if rescue:
        box(c,-1799,roof+28,1400,81,trim,8)
        for xx in range(-1784,-415,215):
            for yy in range(roof+41,roof+101,10):
                line(c,((xx,yy),(xx+165,yy)),"d58178",3)
        box(c,-1815,bed-24,1420,12,"f4d69a",3)
        box(c,-484,RESCUE_DECK,238,28,"524953",5)
    else:
        panel = "e8bc95" if not news else "bec5cc"
        box(c,-1767,roof+84,1325,bed-roof-160,panel,9)
        label(c,"CITY NEWS" if news else "KEYS & CARGO",-1104,-551,99,"544958")
        if not news:
            label(c,"PIANO DELIVERY",-1104,-428,52,"6e4e4c")
            for key in range(9):
                xx = -1306+45*key
                box(c,xx,-743,42,58,"fff0d8",3)
                if key not in (2,5,8):
                    box(c,xx+31,-743,16,34,"634d51",2)
        else:
            line(c,((-1610,roof),(-1550,roof-106),(-1495,roof)),trim,14)
            I.ell(c,-1550,roof-109,102,24,-.39)
            I.fill_line(c,I.C("f4e7d9"),5,I.C(trim))
    vehicle_path(c,(-319,-163),[
        (-319,-669),(-319,-707,-298,-728,-248,-728),(-96,-728),
        (-42,-727,-20,-696,1,-652),(102,-454),(202,-418),
        (226,-407,238,-385,241,-350),(255,-200),
        (245,-174,230,-158,196,-155),(-319,-163)],body,trim,7)
    # The hood and its front fascia are part of the same cab silhouette.
    vehicle_path(c,(74,-443),[(192,-414),(225,-393),(237,-341),(111,-362)],body,trim)
    vehicle_path(c,(-283,-461),[(-283,-661),(-281,-682,-266,-695,-239,-695),
                 (-126,-695),(-110,-682),(-50,-479),(-73,-460)],"4b6573",trim,8)
    poly(c,((-98,-695),(-62,-680),(63,-462),(-26,-471)),"93afb8")
    poly(c,((-267,-668),(-243,-683),(-185,-683),(-278,-502),(-278,-572)),"8da6af")
    if driver:
        c.save()
        c.rectangle(-269,-672,165,199)
        c.clip()
        oval(c,-181,-459,71,53,"9f7765")
        oval(c,-177,-556,63,63,"1b1820")
        halo(c,-196,-581,34,25,"736679",.65)
        for xx in (-174,-140):
            oval(c,xx,-555,10,15,"fff4ed")
            oval(c,xx+3,-553,4,7,"302934")
        oval(c,-151,-522,11,10,"f1dad9")
        line(c,((-145,-473),(-96,-497)),"c7a08b",22)
        c.restore()
    line(c,((-292,-452),(-292,-213),(-158,-213),(-75,-297),(-70,-448)),trim,6)
    box(c,-266,-423,64,13,"f0c8a6" if not news else "eee6db",5)
    line(c,((-64,-467),(-37,-492),(36,-492)),trim,11)
    box(c,18,-526,41,78,"49434c",11)
    box(c,-310,-211,142,31,"77717a",6)
    box(c,157,-315,86,49,"4b414b",8)
    for yy in range(-305,-270,11):
        line(c,((172,yy),(238,yy)),"b5a8ac",4)
    box(c,140,-359,93,35,"ffe3b5",8)
    box(c,171,-231,93,49,"6c6570",8)
    if rescue:
        box(c,-278,-752,144,23,"716671",5)
        box(c,-272,-771,132,24,"f29178",8)
    fenders(c,TRUCK_AXLES,TRUCK_TIRE,trim)
    c.restore()
    c.restore()


def braking_truck(c, offset=0, phase=0, sliding=0):
    ground = 1152
    anchor = 1150+offset
    projection = .60
    for depth in (0,-34):
        for axle in TRUCK_AXLES:
            end = anchor+axle*projection
            for j in range(4):
                right = end-j*93
                line(c,((right-68,ground+depth),(right-8,ground+depth)),"716673",4)
    for j in range(24):
        trail = (j/24+phase*1.2)%1
        wheel = TRUCK_AXLES[j%3]*projection
        halo(c,anchor+wheel-trail*245,ground-12-trail*(82+12*(j%4)),
             20+73*trail,14+43*trail,"f6e9de",(.12+.52*sliding)*(1-trail))
    truck(c,anchor,ground,driver=True,pitch=.033*sliding,
          roll=offset/TRUCK_TIRE,projection=projection)


def car(c,x,y,s=1,color="37313e",ambulance=False,*,roll=0,door=0,pitch=0):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    c.rotate(pitch)
    if ambulance:
        ambulance_van(c)
        c.restore()
        return
    axles = (-344,354)
    radius = 85
    for axle in axles:
        wheel_well(c,axle,radius)
        wheel_tire(c,axle,0,radius,roll)
    c.save()
    c.rectangle(-660,-460,1320,480)
    for axle in axles:
        c.new_sub_path()
        c.arc(axle,-radius,radius*1.16,0,math.tau)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    vehicle_path(c,(-550,-116),[
        (-571,-146,-566,-203,-544,-218),(-407,-245),
        (-350,-257,-303,-316,-246,-340),(-173,-377,-26,-378,81,-364),
        (174,-351,211,-305,278,-248),(459,-218),
        (519,-210,542,-191,556,-164),(562,-105),
        (558,-82,529,-68,501,-65),(-519,-65),
        (-550,-78,-557,-98,-550,-116)],color,"332c3b",7)
    vehicle_path(c,(-348,-245),[
        (-310,-271,-278,-310,-228,-331),(-152,-363,-15,-361,76,-346),
        (149,-334,176,-304,239,-249),(-348,-245)],"8195a1","383342",8)
    poly(c,((-287,-293),(-221,-330),(-171,-344),(-240,-249),(-300,-249)),"aebdc0")
    line(c,((-96,-355),(-85,-248)),"413847",15)
    line(c,((97,-340),(179,-249)),"514857",9)
    line(c,((-343,-239),(-277,-188),(-238,-93),(197,-93),(230,-236)),"332d3c",5)
    line(c,((-82,-247),(-67,-95)),"332d3c",5)
    line(c,((-503,-215),(-341,-234),(233,-238),(470,-202)),"ac9299",4)
    for xx in (-205,-43):
        box(c,xx,-219,49,9,"c6b6b9",4)
    box(c,185,-257,58,22,color,9)
    box(c,-556,-209,65,25,"c7626a",7)
    box(c,478,-195,72,32,"ffe8b7",7)
    box(c,524,-144,38,27,"4e4655",6)
    box(c,-552,-112,47,17,"82757d",5)
    fenders(c,axles,radius,"524654")
    if door:
        # Front door stays attached at the front hinge as it swings outward.
        hinge = 229
        width = 278
        inset = 75*door
        poly(c,((hinge,-239),(hinge-width,-240),(hinge-width+12,-95),(hinge-30,-94)),"302c39")
        edge = hinge-width*(1-.41*door)
        poly(c,((hinge,-239),(edge,-240+inset*.26),(edge+11,-95+inset),
                (hinge-30,-94)),color)
        line(c,((hinge,-239),(edge,-240+inset*.26),(edge+11,-95+inset),
                (hinge-30,-94)), "8d7885",5)
        box(c,edge+18,-219+inset*.33,39,8,"c6b6b9",4)
    c.restore()
    c.restore()


def bicycle(c,x,y,s=1,color="a76666",roll=0,parked=False):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    for wx in (-124,124):
        for i in range(10):
            angle = i*math.tau/10+roll
            line(c,((wx,-64),(wx+55*math.cos(angle),-64+55*math.sin(angle))),
                 "99a1a7",2)
        I.ell(c,wx,-64,59,59)
        c.set_source_rgb(*I.C("3a3947"))
        c.set_line_width(10)
        c.stroke()
        I.ell(c,wx,-64,53,53)
        c.set_source_rgb(*I.C("b3babd"))
        c.set_line_width(2)
        c.stroke()
        oval(c,wx,-64,7,7,"6f7984")
    if parked:
        line(c,((-12,-67),(-51,-2)),"63636c",5)
    line(c,((-124,-60),(20,-55),(-124,-72),(20,-87)),"5a565e",3)
    line(c,((-124,-64),(-37,-160),(20,-71),(-124,-64)) ,color,8)
    line(c,((-37,-160),(82,-153),(20,-71)),color,8)
    line(c,((124,-64),(82,-153),(68,-193),(91,-203)),"515b65",8)
    box(c,86,-209,22,9,"4c444f",4)
    line(c,((-37,-160),(-47,-182)),"515b65",6)
    box(c,-70,-190,53,10,"55515e",5)
    oval(c,20,-71,14,14,"565263")
    oval(c,20,-71,8,8,"beb7b8")
    for d in (-1,1):
        px=20+d*21*math.cos(roll)
        py=-71+d*21*math.sin(roll)
        line(c,((20,-71),(px,py)),"777481",4)
        box(c,px-10,py-3,20,6,"3f3846",2)
    c.restore()


def helicopter(c,x,y,s,d,u):
    c.save()
    c.translate(x,y)
    c.scale(d*s,s)
    vehicle_path(c,(-73,-10),[(-151,-40),(-171,-41),(-180,-74),
                 (-151,-74),(-130,-46),(-63,-28)],"867487","51485c")
    vehicle_path(c,(-79,7),[(-80,-25,-38,-44,18,-44),
                 (51,-43,78,-24,89,-6),(96,18,60,35,20,39),
                 (-24,42,-70,34,-79,7)],"66586c","51485c")
    vehicle_path(c,(35,-38),[(59,-31,78,-18,87,-5),
                 (79,8,67,14,53,16),(23,13),(11,-31)],"a1b6bf","51485c",3)
    line(c,((12,-33),(23,13),(20,34),(-30,34),(-40,-28)),"51485c",3)
    box(c,-49,6,73,20,"ba6971",4)
    line(c,((-39,33),(-40,50),(50,50),(69,43)),"53465c",5)
    line(c,((32,34),(38,50)),"53465c",5)
    line(c,((0,-44),(0,-65)),"564758",7)
    span = 45+86*abs(math.cos(u*34))
    line(c,((-span,-65),(span,-65)),"5c4d61",5)
    oval(c,-163,-51,6,6,"5c4d61")
    for j in range(2):
        angle = u*46+j*math.pi/2
        dx,dy = 17*math.cos(angle),17*math.sin(angle)
        line(c,((-163-dx,-51-dy),(-163+dx,-51+dy)),"69536a",3)
    c.scale(d,1)
    label(c,"NEWS",-12*d,21,13,"fff1d9")
    c.restore()


def ambulance_loading_bay(c,x,y,s):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    poly(c,((-502,-451),(-618,-487),(-618,-208),(-500,-177)),"635968")
    poly(c,((-618,-487),(-506,-491),(-423,-460),(-502,-451)),"d9ccc9")
    poly(c,((-618,-208),(-500,-177),(-429,-206),(-548,-235)),"b2a1a5")
    poly(c,((-618,-487),(-650,-472),(-650,-196),(-618,-208)),"f3e8de")
    line(c,((-647,-460),(-647,-216)),"a28d94",6)
    line(c,((-620,-484),(-620,-209),(-505,-179)),"dbcbc8",8)
    c.restore()


def ambulance_van(c):
    axles = (-310,319)
    radius = 79
    for axle in axles:
        wheel_well(c,axle,radius)
        wheel_tire(c,axle,0,radius)
    c.save()
    c.rectangle(-600,-620,1200,650)
    for axle in axles:
        c.new_sub_path()
        c.arc(axle,-radius,radius*1.16,0,math.tau)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    vehicle_path(c,(-475,-91),[
        (-503,-115,-505,-141,-505,-183),(-505,-438),
        (-505,-498,-479,-530,-427,-530),(41,-530),
        (134,-530,166,-476,215,-403),(326,-269),(435,-243),
        (472,-230,484,-203,489,-152),(481,-92),(440,-67),
        (-464,-67)],"f3e8de","817080",7)
    poly(c,((47,-482),(113,-482),(191,-397),(251,-301),(47,-301)),"8298a4")
    poly(c,((124,-469),(181,-409),(285,-286),(261,-306)),"c0d0d1")
    box(c,-441,-472,124,115,"647586",12)
    line(c,((-457,-482),(-457,-121),(-303,-121),(-303,-481)),"b4a1a5",5)
    line(c,((32,-291),(32,-103),(202,-103),(245,-281)),"ac989e",5)
    box(c,57,-270,53,10,"8e7885",4)
    poly(c,((-500,-283),(265,-283),(369,-255),(478,-232),(484,-205),(-500,-233)),"c65963")
    box(c,-210,-442,108,32,"c65963",4)
    box(c,-172,-480,32,108,"c65963",4)
    label(c,"AMBULANCE",-143,-173,39,"8a5260")
    box(c,-198,-554,258,24,"756874",7)
    box(c,-187,-577,238,25,"de6873",8)
    box(c,-501,-303,25,39,"c85866",6)
    box(c,418,-227,61,27,"fff0c3",6)
    box(c,444,-139,43,46,"756672",5)
    fenders(c,axles,radius,"95818a")
    c.restore()


def piano(c,x,y,s=1,angle=0):
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(s,s)
    # Upright piano with a deep case, exposed keyboard and tapered front legs.
    poly(c, ((-185,-117),(173,-117),(217,-149),(-134,-149)), "825963")
    poly(c, ((173,-117),(217,-149),(217,74),(174,141)), "302838")
    box(c,-185,-117,359,254,"4e3643",4)
    box(c,-165,-100,314,99,"644451",4)
    line(c,((-154,-88),(133,-88)),"ac7880",5)
    poly(c, ((-192,16),(174,16),(190,44),(-174,44)), "d7b5a6")
    for j in range(22):
        xx = -167+j*15
        box(c,xx,19,14,23,"fff3da",1)
        if j%7 not in (2,6):
            box(c,xx+9,19,8,14,"342a35",1)
    box(c,-175,46,364,20,"86535c",2)
    for xx in (-150,124):
        poly(c, ((xx,67),(xx+31,67),(xx+25,154),(xx+7,154)), "49313d")
    for xx in (-18,0,18):
        oval(c,xx,144,7,4,"bc9469")
    c.restore()


def lightning(c, points, width=12):
    for w,color in ((width*5,"c2a7d6"),(width*2.3,"e0c9ec"),(width,"fff7e6")):
        line(c,points,color,w)


def main_street(c):
    K.draw_set(c,"main_street")
    gradient(c,0,0,W,450,"777eac","b9a6bf")
    # The tower recedes behind the storefronts. Ten numbered sill levels read from bottom up.
    poly(c, ((1535,324),(1744,260),(2112,293),(2112,931),(1535,982)), "988695")
    poly(c, ((1744,260),(2112,293),(2112,931),(1744,964)), "c5a7a7")
    for level in range(1,11):
        yy = 899-(level-1)*64
        for col in range(4):
            xx = 1770+col*81
            box(c,xx,yy-45,57,40,"565a77",3)
            poly(c, ((xx+3,yy-42),(xx+42,yy-42),(xx+17,yy-9),(xx+3,yy-9)), "9ca5bc")
            line(c,((xx+29,yy-41),(xx+29,yy-7)),"777389",3)
            box(c,xx-5,yy-5,67,7,"ac898f",1)
        line(c,((1600,yy+9),(1744,yy+4),(2111,yy-1)),"a58b99",2)
    box(c,1766,313,64,57,"352f46",4)
    poly(c, ((1766,315),(1741,304),(1745,358),(1766,367)), "9cb7c4")
    # A second skyline through the lane; warm shop fronts at human scale below.
    for xx,ww,hh,col in ((45,230,443,"968da9"),(270,172,387,"aa92a4"),
                         (457,253,502,"9d8a9b"),(720,198,367,"ada0aa")):
        box(c,xx,740-hh,ww,hh,col,4)
        for yy in range(780-hh,720,74):
            for wx in range(xx+18,xx+ww-24,52):
                box(c,wx,yy,32,37,"747c9c",2)
    K.facade(c,15,440,"BAKERY","cb9c94","c77b70","day")
    K.facade(c,467,410,"FLOWERS","b7aca1","a08f93","day")
    K.facade(c,1920,477,"MARKET","bb9e9a","a86b68","day")
    poly(c,((0,1141),(2400,1117),(2400,1350),(0,1350)),"8f8697")
    line(c,((0,1140),(2400,1117)),"debdac",18)
    for xx in range(70,2400,390):
        line(c,((xx,1293),(xx+191,1287)),"ddc6a9",9)


def stack_pancakes(c,x,y):
    oval(c,x,y,68,15,"a7a597")
    oval(c,x,y-3,61,12,"ece4d4")
    for dy in (9,16,23):
        oval(c,x,y-dy,47,11,"cd9252")
    oval(c,x,y-27,44,9,"e1aa67")
    box(c,x-9,y-34,18,7,"ffe295",2)


def toast(c,x,y,s=1):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    oval(c,0,0,48,12,"dbd8cf")
    poly(c,((-31,-7),(-23,-19),(21,-21),(36,-14),(35,-5),(-29,2)),"b77b49")
    poly(c,((-25,-7),(-19,-16),(22,-17),(30,-12),(27,-6),(-23,-2)),"f2c281")
    c.restore()


def cupcake(c,x,y,s=1,lit=True):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    oval(c,0,2,62,12,"d3b4a0")
    poly(c,((-36,-37),(36,-37),(26,0),(-26,0)),"b86e68")
    for xx in range(-24,28,12):
        line(c,((xx,-33),(xx*.85,-4)),"dd9190",2)
    for xx,yy,r in ((-19,-41,22),(16,-42,23),(0,-61,22)):
        oval(c,xx,yy,r,14,"e9c2a4")
    box(c,-4,-98,8,31,"f1b679",2)
    if lit:
        oval(c,0,-104,5,10,"ffcb68")
        oval(c,0,-102,2,5,"fff3ca")
    c.restore()


def kitchen(c):
    K.draw_set(c,"kitchen",table=False,pendant=False)
    # Cover the kit's foreclosure notice with a family calendar.
    box(c,381,613,165,123,"f9e7d4",4)
    box(c,381,613,165,25,"ae6662",4)
    label(c,"JUNE",464,632,15,"fff2dc")
    for row in range(5):
        for col in range(7):
            x,y = 396+col*22,650+row*17
            label(c,str(1+row*7+col) if row*7+col<30 else " ",x,y,11)
    K.pendant(c,1610,402,"day")


def kitchen_table(c):
    for xx in (985,1407):
        box(c,xx,KITCHEN_TOP+8,22,F-KITCHEN_TOP-26,"765245",4)
    K.table(c,925,KITCHEN_TOP,545)
    poly(c,((947,925),(1443,925),(1414,950),(975,950)),"d2a283")
    for xx in range(992,1435,48):
        line(c,((xx,933),(xx-10,947)),"e5bc95",3)


def bedroom(c, bears=False, night=False, lily=False):
    K.draw_set(c,"bedroom","night" if night else "day")
    if night:
        halo(c,1647,883,455,355,"ffbf80",.45)
        halo(c,1647,821,221,162,"ffd39c",.45)
        box(c,1622,908,49,12,"805849",4)
        line(c,((1647,909),(1647,798)),"a78669",7)
        poly(c,((1598,816),(1614,770),(1680,770),(1696,816)),"ffdb99")
        oval(c,1647,816,49,5,"fff1c3")
    if bears:
        for x,y,s,col in ((904,980,1.27,"bf8b60"),(979,979,.87,"d7ab7a"),
                          (1090,975,1,"a76f58"),(1191,975,1.32,"cc985d"),
                          (1290,975,.84,"b97e70"),(1363,975,1.06,"d6ad84"),
                          (1456,1118,1.39,"9e6753"),(1359,1117,1.06,"ba8b74"),
                          (907,1118,1.3,"c39162"),(969,1117,.71,"e4b380"),
                          (1520,1119,.94,"b17659"),(1641,920,.79,"cb9b76")):
            teddy(c,x,y,s,col)
    if lily:
        box(c,1111,470,192,171,"ac7c65",7)
        box(c,1120,479,174,153,"eed8bf",5)
        clover(c,1207,553,1.44,True)
        for xx in range(1054,1467,42):
            box(c,xx,978,27,42,"d79591",5)


def arcade(c):
    K.room(c,"c4a3be","a887ac","857890")
    K.rug(c,1190,1220,1670,"9d819e")
    for i,x in enumerate((381,802,1223,1644)):
        col = ("c4797f","9d78ae","cf985c","79a6a0")[i]
        box(c,x,F-645,291,643,"4e435e",17)
        box(c,x+12,F-630,267,614,col,13)
        box(c,x+22,F-612,247,66,"553f5b",10)
        label(c,"PLUSH CLUB",x+145,F-564,30,"fff0d4")
        box(c,x+23,F-533,246,318,"b7c7c1",8)
        line(c,((x+68,F-521),(x+32,F-334)),"e6e6d9",7)
        for j in range(4):
            teddy(c,x+55+j*56,F-226,.55)
        xx = x+124
        line(c,((x+30,F-508),(x+247,F-508)),"77737f",6)
        line(c,((xx,F-508),(xx,F-405)),"77737f",6)
        line(c,((xx-25,F-380),(xx-20,F-396),(xx,F-408),(xx+21,F-396),(xx+27,F-379)),"776878",5)
        box(c,x+28,F-206,235,57,"edc1ae",5)
        oval(c,x+77,F-182,16,10,"ba6d76")
        line(c,((x+139,F-179),(x+139,F-204)),"544454",6)
        oval(c,x+139,F-206,9,9,"c98560")
        box(c,x+87,F-117,120,71,"514152",8)
        label(c,"PRIZE",x+147,F-73,20,"e5c9b4")
    for xx in (265,2078):
        K.plant(c,xx,1057,1.4)
    for xx in range(365,2100,220):
        halo(c,xx,340,110,86,"ffccaf",.35)
        oval(c,xx,340,11,11,"f8cda3")


def schoolyard(c):
    K.sky(c,0,0,W,H,"day")
    box(c,0,806,W,544,"b4b992",0)
    box(c,190,460,1920,562,"d2a68f",8)
    for x in range(270,2050,210):
        K.window(c,x,540,146,177,"day")
    K.door(c,1198,1020,"926b66",True)
    box(c,1097,459,231,62,"806577",4)
    label(c,"SCHOOL",1214,501,37,"fff0d4")
    K.rug(c,1190,1180,1730,"c5a7a5")
    for x in (380,1870):
        K.seat(c,x,970,1090,214,"b68568")
        K.plant(c,x+175,1015,1.6)
    for x,y in ((500,1200),(1720,1105),(2000,1200)):
        oval(c,x,y,13,8,"7e7887")
        oval(c,x+9,y-7,6,6,"737181")
        line(c,((x+3,y+5),(x+4,y+11)),"8f6573",2)


def classroom(c):
    K.room(c,"e6d6bb","bd9f8e","cfb193")
    K.window(c,275,345,360,336,"day")
    box(c,782,354,932,448,"69635b",10)
    box(c,802,374,892,408,"4e716b",4)
    label(c,"MATH QUIZ",1248,463,53,"e7d9bd")
    for xx,t in ((993,"2² = 4"),(1248,"2³ = 8"),(1510,"2⁴ = 16")):
        label(c,t,xx,604,40,"d4d8bb")
    K.clock(c,1248,300)
    K.door(c,2110,color="ad896e")
    for x,y in ((693,890),(1430,890),(440,1060),(1810,1065)):
        K.seat(c,x+103,y+66,F,w=106,color="b88475")
        K.table(c,x,y,215)
        K.books(c,x+10,y)
    K.plant(c,1965,1038,1.38)


GOAL_FRONT = ((1210,786),(1680,813),(1680,1100),(1210,1073))
GOAL_BACK = ((1305,803),(1730,825),(1795,1065),(1285,1042))


def soccer(c):
    K.sky(c,0,0,W,H,"day")
    for x in range(0,W+140,145):
        oval(c,x,726,117,66+(x%37),"779b82")
        oval(c,x+57,753,100,44,"8eaf88")
    box(c,0,753,W,610,"89aa74",0)
    for x in range(-500,W+500,230):
        c.move_to(1180+(x-1180)*.38,753)
        c.line_to(1180+(x+112-1180)*.38,753)
        c.line_to(x+112,H)
        c.line_to(x,H)
        c.close_path()
        c.set_source_rgb(*I.C("95b580"))
        c.fill()
    line(c,((0,1105),(1210,1073),(1680,1100),(W,1110)),"dce2ba",5)
    line(c,((1162,1075),(1041,1178),(1840,1220),(1760,1105)),"dce2ba",5)
    line(c,((0,1223),(W,1269)),"dce2ba",6)
    left_top,right_top,right_foot,left_foot = GOAL_FRONT
    back_left,back_right,back_right_foot,back_left_foot = GOAL_BACK
    # Net panels share corners, so the side and roof mesh meets the rear mesh.
    for tl,tr,br,bl,columns,rows in (
        (left_top,right_top,back_right,back_left,19,5),
        (back_left,back_right,back_right_foot,back_left_foot,19,11),
        (left_top,back_left,back_left_foot,left_foot,5,11),
        (right_top,back_right,back_right_foot,right_foot,5,11),
    ):
        def along(a,b,k):
            return tuple(x+(y-x)*k for x,y in zip(a,b))
        for i in range(1,columns):
            k = i/columns
            line(c,(along(tl,tr,k),along(bl,br,k)),"d1dfbf",2)
        for i in range(1,rows):
            k = i/rows
            line(c,(along(tl,bl,k),along(tr,br,k)),"d1dfbf",2)
    line(c,(*GOAL_BACK,back_left),"bfcfb6",5)
    for front,back in zip(GOAL_FRONT,GOAL_BACK):
        line(c,(front,back),"d9e2c9",6)
    mouth = (left_foot,left_top,right_top,right_foot)
    line(c,mouth,"6c876d",17)
    line(c,mouth,"f6f3de",12)
    for left,ground in ((810,1045),(1880,1020)):
        y=ground-69
        for x in (left+20,left+248):
            line(c,((x,y),(x-9,ground)),"625c53",9)
            line(c,((x+32,y-9),(x+24,ground-17)),"625c53",7)
        poly(c,((left,y),(left+268,y),(left+294,y-19),(left+29,y-19)),"b88960")
        box(c,left,y,268,11,"96694d",2)
        for x,col in ((left+9,"cb805b"),(left+267,"a593bc")):
            box(c,x,y-49,16,32,col,4)
            box(c,x+3,y-55,10,7,"ede0ce",2)
            box(c,x+1,y-42,14,8,"e3c8a7",2)


def board_screen(c,x,y,w,h,title,value,accent="a2dfb0"):
    box(c,x,y,w,h,"514959",12)
    box(c,x+9,y+9,w-18,h-18,"292738",8)
    label(c,title,x+w*.5,y+h*.35,w*.054,"e2cebf")
    label(c,value,x+w*.5,y+h*.79,w*.11,accent)


def shop(c):
    K.draw_set(c,"grocery_checkout")
    box(c,780,334,829,199,"e5c399",9)
    label(c,"CORNER FUEL",1194,414,63,"75545c")
    label(c,"SNACKS  •  COFFEE  •  CITY DRAW",1194,475,28,"805d61")
    board_screen(c,1365,606,380,165,"CITY DRAW TERMINAL","READY")
    box(c,1497,765,108,112,"77737c",5)
    box(c,1438,862,234,21,"66606b",4)
    ticket(c,1550,828,.42)
    for i in range(10):
        box(c,1001+i%5*38,675+i//5*61,27,42,("ca866a","9e9c75","d4a475")[i%3],5)


def house(c):
    K.pavement(c,"day")
    box(c,627,419,1256,601,"cfad98",12)
    poly(c,((535,429),(1179,186),(1979,429)),"8f6171")
    for y in range(538,992,42):
        line(c,((632,y),(1877,y)),"bb9489",3)
    K.door(c,1250,1010,"895f61")
    for x in (759,1494):
        K.window(c,x,597,252,204,"day")
        box(c,x-10,792,273,23,"a47262",4)
        for dx in (20,77,144,210):
            oval(c,x+dx,791,16,12,"b88074")
    for x in (675,1770):
        K.plant(c,x,1002,1.38)
    box(c,1124,1011,337,38,"d4b49f",5)
    box(c,1098,1046,388,32,"c6a597",5)
    for xx in (1771,1969):
        box(c,xx,945,11,122,"8d6b68",3)
    box(c,1747,885,248,88,"e1c595",8)
    label(c,"LUCK LINE",1871,923,30,"614651")
    label(c,"$1 A TOUCH",1871,955,23,"7d5454")
    for x in (190,450,1610,1860,2120):
        box(c,x,945,13,164,"816169",4)
        oval(c,x+7,946,13,7,"ebc992")
    for aa,bb in ((198,456),(1618,1868),(1868,2128)):
        line(c,((aa,965),((aa+bb)/2,990),(bb,965)),"9c5961",8)


def neutral_crowd(c,x0,x1,ground,rows=3,seed=6,near=175, density=1):
    rng = random.Random(seed)
    palette = ("796b68","af9a89","6d6467","a48773","918685","776b60")
    heads = []
    layers = []
    for row in range(rows):
        scale = .83**row
        step = near*.57*scale/density
        y = ground-row*near*.32
        people = []
        for i in range(int((x1-x0)/step)):
            x = x0+(i+.5+.24*(row%2)+rng.uniform(-.11,.11))*step
            h = near*scale*rng.uniform(.82,1.08)
            hy = y-.85*h
            r = h*.161
            if any(math.hypot(x-a,hy-b)<r+rr+3 for a,b,rr in heads):
                continue
            heads.append((x,hy,r))
            people.append((x,y,h,rng.choice(palette),rng.choice((-1,1))))
        layers.append(people)
    for people in reversed(layers):
        for x,y,h,col,d in people:
            # The engine excludes CROWD from lead-cast framing checks.
            ch = I.Ch("CROWD",col,hair="cap" if int(x)%3==0 else None)
            p = A.merge(A.talk(.14,d),emo="shock",mouth=.22,look=(.5*d,-.64))
            I.draw_char(c,ch,x,y,h,p,.2)


def studio(c, audience=True):
    K.draw_set(c,"studio")
    gradient(c,0,130,W,987,"5b507b","655777")
    for x in (0,420,1830,2260):
        box(c,x,164,146,947,"7e5b83",3)
        for dx in range(14,140,24):
            line(c,((x+dx,180),(x+dx,1108)),"926b8e",4)
    for x,y,w in ((40,645,448),(1912,645,448),(24,770,498),(1878,770,498)):
        box(c,x,y,w,123,"51485f",4)
    if audience:
        neutral_crowd(c,25,471,896,3,7,146)
        neutral_crowd(c,1924,2376,896,3,8,146)
    poly(c,((507,888),(1875,888),(2234,1198),(165,1198)),"ad8bb3")
    line(c,((180,1199),(2234,1199)),"e2a7c2",10)
    for x in (496,1880):
        halo(c,x,957,270,214,"ffddaa",.37)
    box(c,580,402,798,231,"483651",16)
    box(c,592,413,774,207,"785477",13)
    label(c,"THE UNLUCKIEST DAY",979,493,48,"fbe3bd")
    label(c,"ON EARTH",979,566,66,"ffe8bd")
    box(c,610,421,105,39,"b74f57",7)
    oval(c,627,441,5,5,"f4c2aa")
    label(c,"LIVE",674,448,22,"fff0e2")
    board_screen(c,635,676,364,115,"LUCK METER","8,388,608×")
    for yy in (257,332):
        line(c,((226,yy),(2180,yy)),"423b56",18)
    for x in range(231,2170,103):
        line(c,((x,326),(x+78,258),(x+107,326)),"9b88a5",7)
    for x in (434,707,1720,1941):
        line(c,((x,331),(x,374)),"41354a",7)
        box(c,x-31,360,62,36,"514151",5)
        oval(c,x,394,25,8,"edcba3")


def stage_ladder(c,x,y):
    for d in (-1,1):
        line(c,((x+d*19,y-408),(x+d*145,y)),"584750",19)
        line(c,((x+d*19,y-408),(x+d*145,y)),"c39a75",11)
    for h in range(42,384,48):
        dx = 145-h*.31
        line(c,((x-dx,y-h),(x+dx,y-h)),"c9a58b",10)
    box(c,x-37,y-420,75,17,"e3b997",4)


def mirror(c,x,y):
    box(c,x-70,y-315,140,297,"b49178",13)
    box(c,x-59,y-303,118,273,"604c61",9)
    for shard in (((-57,-301),(55,-301),(13,-239),(-55,-180)),
                  ((55,-298),(56,-188),(14,-224)),
                  ((-55,-165),(-29,-186),(-14,-124),(-56,-83)),
                  ((-56,-74),(-12,-112),(1,-48),(-55,-33)),
                  ((54,-164),(52,-32),(15,-33),(18,-88))):
        poly(c,tuple((x+dx,y+dy) for dx,dy in shard),"d3c4c7")
    line(c,((x-55,y-233),(x-2,y-276)),"fae9df",5)
    for dx,dy in ((-68,-8),(33,-19),(91,0),(68,4)):
        poly(c,((x+dx,y+dy),(x+dx+26,y+dy+2),(x+dx+13,y+dy-13)),"d6bfc4")
    for d in (-1,1):
        line(c,((x+d*59,y-153),(x+d*92,y)),"806573",10)
    line(c,((x-59,y-143),(x-12,y-165),(x+9,y-121),(x+56,y-171)),"887c91",4)


def hill_y(x):
    return 963+.137*x


def hill(c):
    K.sky(c,0,0,W,H,"day")
    for x in range(120,2240,345):
        y = hill_y(x)-122
        poly(c,((x-9,y-253),(x+117,y-372),(x+264,y-235)),"9c7685")
        box(c,x,y-253,243,253,"c8a992",4)
        K.window(c,x+25,y-178,80,86,"day")
        K.window(c,x+141,y-178,69,86,"day")
        box(c,x+106,y-99,44,99,"8b6e69",3)
        oval(c,x+223,y-6,47,31,"8fa18c")
    poly(c,((0,830),(W,1160),(W,H),(0,H)),"9c949a")
    poly(c,((0,836),(W,1166),(W,1208),(0,878)),"cdb3a1")
    line(c,((0,923),(W,1252)),"e1caba",9)
    for x in range(0,W,274):
        yy=hill_y(x)
        line(c,((x,yy+139),(x+124,yy+156)),"d8bfa8",7)
    for x in (241,2044):
        K.streetlamp(c,x,hill_y(x)-95)


def market(c):
    K.room(c,"95879e","6e657e","a89ba2")
    box(c,364,241,1686,494,"494357",22)
    box(c,386,262,1642,451,"312d40",14)
    label(c,"CITY EXCHANGE   /   BLACK TUESDAY",1210,331,48,"e1c8bc")
    for col,x in enumerate(range(620,1960,283)):
        label(c,("VANCE","UTILITIES","RETAIL","TRANSIT","HOUSING")[col],x,406,24,"dfc8bf")
        for row in range(4):
            num = 16+(col*29+row*18)%79
            label(c,("+" if col==0 else "−")+f"{num}.{row+2}%",x,459+row*53,38,
                  "9ee3a4" if col==0 else "f78c95")
    for x in (460,804,1438,1790):
        K.table(c,x,932,248)
        box(c,x+28,839,107,64,"6e6174",6)
        line(c,((x+80,897),(x+80,922)),"514658",8)
        box(c,x+49,922,64,10,"6e6066",3)
        for j in range(4):
            line(c,((x+38,856+j*9),(x+119-(j%3)*9,856+j*9)),"bb878e",2)


def garage(c):
    K.draw_set(c,"garage","night")
    # The closed interior door has a lit threshold facing the concrete.
    box(c,1050,447,307,657,"403b4d",8)
    box(c,1064,460,278,634,"64596a",4)
    for y in (500,777):
        box(c,1087,y,229,235,"756779",4)
        box(c,1100,y+12,203,211,"685c6e",4)
    oval(c,1298,800,12,13,"c7aa82")
    poly(c,((1071,1094),(1337,1094),(1412,1127),(982,1127)),"b18b70")
    box(c,1070,1093,268,7,"ffdfa1",1)
    halo(c,1206,1104,222,65,"ffd397",.74)
    bicycle(c,605,1099,.76,"c29468",parked=True)
    box(c,558,626,159,377,"6c5461",5)
    for y in (730,847,983):
        box(c,539,y,165,11,"a17d72",3)
    for x,col in ((552,"a87862"),(598,"8a9b83"),(652,"bf976e")):
        box(c,x,783,37,61,col,3)
        box(c,x-2,779,41,9,"c0aba0",3)
        box(c,x+3,800,31,19,"eee1c9",2)
    for x,y in ((551,727),(629,727),(548,979),(623,979)):
        box(c,x,y-50,64,50,"b28e72",3)
        box(c,x+24,y-50,16,28,"dec4a2",1)
    for x,y in ((1549,509),(1669,521),(1786,497),(1895,519)):
        line(c,((x,y),(x,y+117)),"4e4556",12)
        line(c,((x-17,y-16),(x,y),(x+17,y-16)),"c7a89d",8)
        box(c,x-10,y+90,20,35,"a37868",3)
    poly(c,((1810,666),(1933,632),(1953,667),(1827,721)),"b9a6a5")
    for i in range(7):
        x=1829+i*17
        y=719-i*7.5
        poly(c,((x,y),(x+15,y-7),(x+9,y+6)),"c0a8a3")
    box(c,1804,669,46,39,"896657",5)
    wheel_tire(c,1912,F,69)
    K.table(c,1548,GARAGE_BENCH,290,color="a8897d")


def garage_stool(c):
    x,y = GARAGE_SEAT
    for dx in (-28,28):
        line(c,((x+dx,y+5),(x+dx*1.85,F-19)),"705661",10)
    for dx in (-42,42):
        line(c,((x+dx,y+8),(x+dx*1.30,F-4)),"a68080",11)
    line(c,((x-47,y+(F-y)*.53),(x+47,y+(F-y)*.53)),"926d75",8)
    oval(c,x,y,58,15,"be9691")
    oval(c,x,y-3,49,10,"cfa79d")



def wheel_point(a, radius=WHEEL_RADIUS):
    x,y=WHEEL_HUB
    dx,dy=.79*radius*math.cos(a),radius*math.sin(a)
    return (x + dx*math.cos(WHEEL_TILT) - dy*math.sin(WHEEL_TILT),
            y + dx*math.sin(WHEEL_TILT) + dy*math.cos(WHEEL_TILT))


def wheel_cabin(c, pin, tilt=0, passenger=None, low_angle=False):
    x,y=pin
    c.save()
    c.translate(x,y)
    c.rotate(tilt)
    h=CABIN_HEIGHT
    # All gondolas share one shell and pivot, including the occupied one.
    line(c,((0,0),(-31,20),(31,20),(0,0)),"bca9b0",5)
    box(c,-35,19,70,59,"473e55",8)
    box(c,-30,25,60,32,"a28b9c",4)
    rail_grip=passenger(c) if passenger else None
    poly(c,((-35,51),(35,51),(33,70),(27,h),(-27,h),(-33,70)),"a7656b")
    if low_angle:
        poly(c,((-33,70),(33,70),(27,h),(-27,h)),"714954")
        poly(c,((-27,h),(27,h),(23,h+5),(-21,h+5)),"473e55")
        line(c,((-23,h-2),(23,h-2)),"a7656b",1.5)
    box(c,-35,49,70,5,"f2c29f",2)
    box(c,-25,68,50,4,"714954",2)
    for post_x in (-32,32):
        box(c,post_x-2,21,4,29,"c3a0a7",2)
    if rail_grip:
        rail_grip(c)
    oval(c,0,0,5,5,"f1c9aa")
    c.restore()


def fair_wheel(c, rim=True):
    x,y=WHEEL_HUB
    # Raised loading deck, ramp and two braced steel towers.
    poly(c,((1160,1084),(1240,1084),(1198,1114),(1077,1114)),"a48a97")
    line(c,((1077,1114),(1160,1084),(1240,1084)),"c2a7a9",4)
    for xx in (1082,1120,1161):
        yy=1114-(xx-1077)*30/83
        line(c,((xx,yy),(xx,yy-21)),"c2a7a9",4)
    line(c,((1082,1091),(1161,1064),(1240,1064)),"c2a7a9",4)
    box(c,1160,1081,558,29,"65586d",4)
    box(c,1160,1081,558,6,"cab0af",2)
    for foot_x,cap_x in ((1195,x-12),(1700,x+12)):
        # Tapered box trusses carry the hub down to the existing footings.
        bays = []
        for i in range(8):
            t = i / 7
            xx = cap_x + (foot_x-cap_x)*t
            yy = y + (1097-y)*t
            half_width = 12+19*t
            bays.append(((xx-half_width,yy),(xx+half_width,yy)))
        left, right = zip(*bays)
        poly(c,(*left,*reversed(right)),"433e54")
        for (top_left,top_right),(bottom_left,bottom_right) in zip(bays,bays[1:]):
            line(c,(top_left,bottom_right),"a896a5",8)
            line(c,(top_right,bottom_left),"a896a5",8)
            line(c,(bottom_left,bottom_right),"c2a6b0",5)
        for rail in (left,right):
            line(c,rail,"35344d",15)
            line(c,rail,"b29ba9",7)
        box(c,foot_x-38,1096,76,16,"544b62",4)
    line(c,((1303,867),(1565,867)),"827187",15)
    if rim:
        fair_rim(c)


def fair_rim(c):
    x,y=WHEEL_HUB
    for radius,color,width in ((WHEEL_RADIUS,"66546c",18),(WHEEL_RADIUS-24,"ae8e9f",6)):
        points=[wheel_point(i*math.tau/160-math.pi/2,radius) for i in range(161)]
        line(c,points,color,width)
    for i in range(16):
        pin=wheel_point(i*math.tau/16-math.pi/2)
        if i == 0:
            px,py=pin
            line(c,((x,y),(px+26,py+119),(px+12,py+99),(px+21,py+87)),"ab899d",8)
            line(c,((px,py),(px+6,py+63),(px-3,py+78)),"b08a97",8)
        else:
            line(c,((x,y),pin),"9d899f",5)
    oval(c,x,y,33,31,"ae7888")
    oval(c,x,y,18,17,"e4b0a0")
    for i in range(80):
        xx,yy=wheel_point(i*math.tau/80-math.pi/2)
        col=("f4c983","d09bb6","efab8c")[i%3]
        if i%3==0:
            halo(c,xx,yy,13,13,col,.55)
        oval(c,xx,yy,2.7,2.7,col)


def fair_cabins(c, passenger, low_angle=False):
    for i in range(16):
        pin=wheel_point(i*math.tau/16-math.pi/2)
        tilt={0:LILY_CABIN_TILT, 2:.20, 13:-.19}.get(i,0)
        wheel_cabin(c,pin,tilt,passenger if i == 0 else None,low_angle)


def distant_fair_crowd(c):
    rng = random.Random(21)
    # Ten thousand attendees occupy the fair beyond the access lane. Their
    # heads and shoulders merge into a crowd texture at this distance.
    for row in range(40):
        depth = row/39
        y = 721+1.30*row+depth*depth*70
        for col in range(250):
            x = 6+9.58*col+rng.uniform(-2.7,2.7)
            if 1040<x<1815:
                continue
            yy = y+rng.uniform(-1.8,1.8)
            r = rng.uniform(.55,1.25)*(1+depth)
            oval(c,x,yy+r,r*1.3,r*.86,("766971","6c6172","9e827e","585268")[rng.randrange(4)])
            oval(c,x,yy,r,r,"423b50")


def fair_sky(c):
    gradient(c,0,0,W,H,"33344f","6b596e")
    for x,y,rx,ry in ((147,131,440,111),(615,99,400,86),(1030,11,480,102),
                      (2025,46,612,120),(2300,240,355,116)):
        halo(c,x,y,rx,ry,"a68aa8",.28)


def fair(c, rim=True):
    fair_sky(c)
    for i in range(23):
        x=61+i*106
        hh=75+(i*61)%181
        box(c,x,634-hh,94,hh,"4c435b",3)
        for j in range(2):
            for yy in range(648-hh,626,27):
                box(c,x+18+j*39,yy,18,8,"ad8b8c",1)
    gradient(c,0,634,W,716,"65546e","4b445b")
    for x,w,col in ((203,356,"a76c82"),(539,325,"a98185"),(2040,360,"ad747d")):
        bg_y=803
        box(c,x,bg_y-168,w,168,"66556e",5)
        poly(c,((x-17,bg_y-165),(x+w/2,bg_y-286),(x+w+18,bg_y-165)),col)
        for i in range(9):
            oval(c,x+17+i*(w-37)/8,bg_y-170,6,6,"f5c88e")
        box(c,x+30,bg_y-128,w-60,38,"c1a191",5)
        label(c,"CITY FAIR" if x==203 else ("RING TOSS" if x==539 else "CAROUSEL"),x+w/2,bg_y-101,23)
        halo(c,x+w/2,bg_y-92,w*.58,183,"e9b982",.34)
    distant_fair_crowd(c)
    poly(c,((1033,880),(1544,880),(1912,H),(563,H)),"716074")
    fair_wheel(c,rim)
    box(c,977,1024,100,86,"796375",4)
    box(c,988,1047,54,27,"d0aa92",3)
    box(c,967,1016,120,19,"956f80",4)
    label(c,"LOADING",1027,1039,11,"f5d8c5")
    adult_height=CABIN_HEIGHT/1.8
    neutral_crowd(c,12,968,1103,3,11,adult_height)
    neutral_crowd(c,1825,2395,1103,3,13,adult_height)
    for left,right in ((15,967),(1820,2380)):
        for xx in range(left,right,68):
            line(c,((xx,1087),(xx,1117)),"514656",5)
        line(c,((left,1092),(right,1092)),"c19a9d",5)
        line(c,((left,1105),(right,1105)),"94808a",4)
    for i in range(25):
        x=i*97
        yy=1186+i*19%117
        line(c,((x,yy),(x+52+i%4*18,yy-2)),"9d7e8e",3)
    for x in (286,2032):
        halo(c,x,1026,308,270,"f4be87",.29)
    for x in (85,736,1930,2310):
        line(c,((x,664),(x,1000)),"4f4558",10)
        oval(c,x,663,19,10,"f1c491")


def fair_access_road(c):
    # The access lane opens out from the wheel base toward the camera.
    poly(c,((497,1097),(1865,1097),(1845,1178),(470,1178)),"595168")
    line(c,((497,1097),(1865,1097)),"978492",3)
    poly(c,((1072,1109),(1530,1109),(1980,H),(595,H)),"595168")
    for far,near in ((1072,595),(1530,1980)):
        line(c,((far,1109),(near,H)),"978492",3)
        for t in (.08,.23,.48,.81):
            x=far+(near-far)*t
            y=1109+(H-1109)*t
            h=11+28*t
            line(c,((x,y-h),(x,y)),"554759",3+2*t)
        line(c,((far,1099),(near,H-46)),"b39aa4",4)
        line(c,((far,1105),(near,H-23)),"8d798e",3)
    for x,y,rx,ry,col in ((794,1138,43,2,"997a8b"),(1018,1147,56,3,"a08a9e"),
                         (1364,1129,34,2,"938298"),(1460,1152,86,4,"9e879a"),
                         (1648,1159,68,3,"b27d82"),(1699,1164,61,3,"856873")):
        line(c,((x-rx*.70,y),(x+rx*.40,y-.7)),col,1.8)
        line(c,((x-rx*.16,y+ry*.53),(x+rx*.64,y+ry*.40)),"736779",1)


def fair_foreground_rain(c):
    rain(c,seed=49,bounds=(300,225,2190,1190),drops=65,scale=3.2)


def rescue_ladder(c,x,y,end_x,end_y,*,rung_step=36,from_tip=False,rail_half=16,weight=1):
    dx,dy=end_x-x,end_y-y
    length=math.hypot(dx,dy)
    nx,ny=-dy/length*rail_half,dx/length*rail_half
    for i in range(math.ceil(int(length)/rung_step)):
        t=i*rung_step/length
        if from_tip:
            t=1-t
        xx,yy=x+t*dx,y+t*dy
        line(c,((xx-nx,yy-ny),(xx+nx,yy+ny)),"b09da7",6*weight)
    if not from_tip:
        line(c,((end_x-nx,end_y-ny),(end_x+nx,end_y+ny)),"b09da7",6*weight)
    for d in (-1,1):
        line(c,((x+d*nx,y+d*ny),(end_x+d*nx,end_y+d*ny)),"61596d",13*weight)
        line(c,((x+d*nx,y+d*ny),(end_x+d*nx,end_y+d*ny)),"baa7ad",7*weight)


def rain(c,seed=8,bounds=(0,0,W,H),drops=430,scale=1):
    rng = random.Random(seed)
    c.save()
    left,top,right,bottom=bounds
    for _ in range(drops):
        x,y=rng.uniform(left,right),rng.uniform(top,bottom)
        length=rng.uniform(8,36)*scale
        c.move_to(x,y)
        c.line_to(x-6*scale,y+length)
        c.set_source_rgba(.78,.75,.87,rng.uniform(.17,.47))
        c.set_line_width(rng.uniform(1.2,3.0)*scale)
        c.stroke()
    c.restore()


@lru_cache(maxsize=18)
def bake(name):
    """Bake the reusable background once. Principal props and cast stay sharp."""
    sf=I.surf(W,H)
    c=cairo.Context(sf)
    backgrounds = {
        "street":main_street, "kitchen":kitchen, "arcade":arcade,
        "bedroom":lambda c: bedroom(c,bears=True),
        "bedroom_night":lambda c: bedroom(c,night=True),
        "lily_room":lambda c: bedroom(c,lily=True), "hall":hall,
        "schoolyard":schoolyard, "classroom":classroom, "soccer":soccer,
        "shop":shop, "house":house, "studio":studio, "hill":hill,
        "market":market, "garage":garage, "fair":fair,
    }
    backgrounds[name](c)
    return I.to_pil(sf).convert("RGB")

# Film blocking. Each tuple identifies an x and the actual ground line for
# that actor. The moving Ben and ball routes are anchored to the same marks.
MARKS = {
    "street": dict(ben=(1458,1152), owner=(1755,1152), walk=(1090,1140)),
    "kitchen": dict(ben=(1120,F), lily=(1467,F), jay=(1455,F), mom=(1655,F)),
    "arcade": dict(ben=(1050,F)),
    "bedroom": dict(ben=(1480,F)),
    "bedroom_night": dict(ben=(1460,F), door=(1020,1090), pillow=(953,933)),
    "hall": dict(door=(1020,1120)),
    "schoolyard": dict(ben=(950,F), jay=(1370,F), left=(687,F), right=(1680,F)),
    "classroom": dict(ben=(1035,F), teacher=(1323,F), jay=(1537,F),
                      fair_ben=(864,F), sleeve_ben=(1064,F), sleeve_teacher=(1280,F)),
    "soccer": dict(ben=(510,1175), goalie=(1420,1118), post=(1680,911),
                   fan_left=(803,1064), fan_right=(1854,1040)),
}


def bedroom_threshold(c):
    x,y = MARKS["bedroom_night"]["door"]
    # Close view of the bedroom entry wall and its sill.
    K.room(c,"a693a3","8e7b91","85758c")
    for xx in (510,1505):
        K.frame(c,xx,555,140,170)
    K.rug(c,1050,1233,620,"9e83a0")
    K.door(c,x,y,"8f6976")
    box(c,x-89,y-2,174,4,"f8cd94",1)
    poly(c,((x-87,y),(x+83,y),(x+145,y+53),(x-115,y+53)),"9e7e77")


def quiz_desk(c):
    K.table(c,900,942,283,color="ad7e69")
    poly(c,((905,934),(1175,934),(1154,958),(922,958)),"d7a78e")


def science_display(c):
    K.table(c,985,961,483)
    box(c,1070,782,295,178,"aca27e",5)
    box(c,1085,796,265,151,"ede2b9",4)
    label(c,"SCIENCE FAIR",1215,829,30,"685264")
    for x,y,r in ((1145,884,32),(1228,882,24),(1293,886,19)):
        oval(c,x,y,r,r,("a98486" if r==32 else "a3a385"))
        line(c,((x-r*.65,y+5),(x+r*.7,y-7)),"e7cdb5",4)
    poly(c,((1381,907),(1418,905),(1429,958),(1376,959)),"e9d4ad")
    label(c,"JAY",1402,941,20)


def hall(c):
    K.room(c,"b8929e","9d7a91","896e83")
    K.door(c,1020,1104,"906778")
    K.seat(c,1500,966,1093,188,"a78081")
    K.plant(c,682,1099,1.5)
    K.rug(c,1185,1180,1010,"a98491")
    K.clock(c,1485,546)
