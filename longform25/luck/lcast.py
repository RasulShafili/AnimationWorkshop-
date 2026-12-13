"""Luck cast and hand props for the closed IFNation rig."""
import math
from pathlib import Path
import sys

import cairo
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ifn"))
import acting as A
import ifnlib as I
import sets_kit as K
from sets_kit import box, oval, poly, line, label

person_shadow = K.shadow

HEIGHT = dict(BEN=365, LILY=292, JAY=370, MOM=423, DAD=473, HOST=448,
              VANCE=480, EXTRA=428, FIREFIGHTER=455)
CAST = {
    "BEN": I.Ch("BEN", "2879dc", hair="curly", hair_col="583727"),
    "LILY": I.Ch("LILY", "ce4d50", hair="buns", hair_col="633c2c"),
    "JAY": I.Ch("JAY", "53944a"),
    "MOM": I.Ch("MOM", "428b80", hair="bun", hair_col="855338"),
    "DAD": I.Ch("DAD", "77747d"),
    "HOST": I.Ch("HOST", "c99337"),
    "VANCE": I.Ch("VANCE", "aaa9b1"),
    "EXTRA": I.Ch("EXTRA", "8a776a", hair="long", hair_col="735c50"),
    "FIREFIGHTER": I.Ch("FIREFIGHTER", "b3965b"),
}


def glasses(c, yaw):
    turn = I.clamp(math.sin(yaw)*1.28, -1.23, 1.23)
    ey = -.093 + abs(turn)*.042
    lenses = []
    for side in (-1, 1):
        angle = turn*.93 + side*.35
        if abs(angle) < math.pi/2:
            lenses.append((side, .95*math.sin(angle), .285*math.cos(angle)))
    gold = "dcb67e"
    c.save()
    I.ell(c, 0, 0, .998, .998)
    c.clip()
    temple = 1 if turn >= 0 else -1
    for side, x, rx in lenses:
        if abs(turn) < .18 or side == temple:
            line(c, ((side*.98, ey-.10), (x+side*rx, ey-.05)), "99704f", .050)
    if len(lenses) == 2:
        _, x, rx = lenses[0]
        _, xx, rr = lenses[1]
        line(c, ((x+rx, ey-.03), ((x+rx+xx-rr)/2, ey-.085), (xx-rr, ey-.03)), gold, .045)
    for _, x, rx in lenses:
        I.ell(c, x, ey, rx, .317)
        c.set_source_rgb(*I.C(gold))
        c.set_line_width(.043)
        c.stroke()
    c.restore()


def head_details(c, who, yaw):
    if who == "JAY":
        glasses(c, yaw)
    elif who == "DAD":
        c.move_to(-.97,-.31)
        c.curve_to(-1.02,-.64,-.90,-1.02,-.48,-1.02)
        c.curve_to(-.06,-1.10,.75,-1.02,.91,-.77)
        c.line_to(.99,-.37)
        c.line_to(.64,-.65)
        c.line_to(-.39,-.74)
        c.line_to(-.62,-.53)
        c.close_path()
        I.fill_line(c,I.C("443026"),.035)
        line(c,((-.39,-.74),(-.48,-.96),(-.35,-1.02)),"8b6449",.043)
        c.save()
        I.ell(c,0,0,.979,.979)
        c.clip()
        turn=.43*math.sin(yaw)
        c.move_to(turn-.53,.51)
        c.curve_to(turn-.24,.82,turn+.30,.77,turn+.57,.49)
        c.curve_to(turn+.57,.87,turn+.30,.99,turn+.02,.99)
        c.curve_to(turn-.32,.99,turn-.50,.83,turn-.53,.51)
        c.close_path()
        I.fill_line(c,I.C("584035"),.035)
        for i in range(5):
            x=turn-.25+i*.12
            line(c,((x,.79),(x+.035,.89)),"84624f",.026)
        c.restore()
    elif who == "HOST":
        c.move_to(-.96,-.28)
        c.curve_to(-1.03,-.96,-.48,-1.20,-.08,-1.19)
        c.curve_to(.37,-1.21,.70,-1.30,.73,-1.60)
        c.curve_to(1.24,-1.35,1.03,-.79,.73,-.66)
        c.curve_to(.39,-.51,-.34,-.72,-.64,-.54)
        c.close_path()
        I.fill_line(c,I.C("e9bd62"),.045)
        for offset in (0,.13):
            c.move_to(-.69,-.67-offset)
            c.curve_to(-.34,-1.03-offset,.51,-.71-offset,.82,-1.22-offset)
            c.set_source_rgb(*I.C("ffe3a1"))
            c.set_line_width(.034)
            c.stroke()
    elif who == "VANCE":
        dx = .13*math.sin(yaw)
        c.move_to(-.97, -.27)
        c.curve_to(-1.10, -.81, -.74, -1.21, -.12, -1.13)
        c.curve_to(.23, -1.08, .67+dx, -1.02, .96+dx, -1.23)
        c.curve_to(1.06, -.76, .76, -.55, .46, -.56)
        c.curve_to(-.14, -.77, -.55, -.81, -.97, -.27)
        c.close_path()
        I.fill_line(c, I.C("4f4545"), .04)
        for offset in (0, .12, .24):
            line(c, ((-.82+offset, -.68-offset/2), (-.53+offset, -.95-offset/3),
                     (.24+offset, -.91-offset/3), (.72+dx, -.99-offset/3)), "88716a", .033)
    elif who == "FIREFIGHTER":
        I.ell(c, 0, -.60, 1.14, .19)
        I.fill_line(c, I.C("776048"), .043)
        c.move_to(-.91,-.65)
        c.curve_to(-.99,-1.49,.97,-1.49,.91,-.65)
        c.close_path()
        I.fill_line(c, I.C("d6ad61"), .045)
        I.rrect(c, -.16+.18*math.sin(yaw), -1.14, .32, .39, .07)
        I.fill_line(c, I.C("e9cc86"), .032)
        line(c, ((-.64,-.93),(-.52,-1.06),(-.30,-1.14)), "f4d894", .043)


def tailored_top(c, who, ch, pose):
    # The head overlay runs before the near arms. Match the rig's chest
    # gradient while covering its hoodie trim, then add the garment seams.
    yaw = pose.get("motion_yaw", 0)
    half = .215 * (.62 + .38*abs(math.cos(yaw))) / 2
    radius = .15 * pose.get("headk", 1)
    offset = pose.get("head_x", 0)
    color = ch.top
    c.save()
    c.rectangle(-.34,.90,.68,.108)
    c.clip()
    I.glossy_ball(c,0,0,1,ch.head)
    c.restore()
    c.save()
    c.rectangle(-2, -2, 4, 6)
    c.new_sub_path()
    c.arc(0,0,1,0,math.tau)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    if who == "MOM":
        # Clear the raised back edge of the hoodie inside this character's
        # transparent group. The near sleeves are painted after this callback.
        c.save()
        c.rectangle(-1.1,.59,2.2,.39)
        c.clip()
        I.ell(c,0,.87,.75,.25)
        c.set_operator(cairo.OPERATOR_CLEAR)
        c.fill()
        c.restore()
    c.scale(1/radius,1/radius)
    c.translate(-offset,radius-.015)
    fabric = cairo.LinearGradient(-half,0,half,0)
    for stop, shade in ((0,I.dark(color,.14)),(.31,I.mix(color,(1,1,1),.105)),
                        (.69,color),(1,I.dark(color,.19))):
        fabric.add_color_stop_rgb(stop,*shade)
    if who != "MOM":
        I.ell(c,offset,.015-.13*radius,.72*radius,.037)
        c.set_source(fabric)
        c.fill()
    c.rectangle(-half+.004,-.005,2*(half-.004),.334)
    c.set_source(fabric)
    c.fill()
    def seam_shape(points, fill):
        c.move_to(*points[0])
        for point in points[1:]:
            c.line_to(*point)
        c.close_path()
        I.fill_line(c,I.C(fill),.003)

    def button(x,y,rx,ry,fill):
        I.ell(c,x,y,rx,ry)
        I.fill_line(c,I.C(fill),.002)

    if who == "MOM":
        seam_shape(((-.061,.018),(.059,.018),(.017,.113),(.014,.252),
                 (-.021,.252),(-.028,.112)), "f3e2c3")
        line(c, ((-.060,.024),(-.031,.112),(-.024,.266)), "316e65", .008)
        for y in (.123,.167,.211,.248):
            button(-.036,y,.0065,.0065,"d6ddad")
    elif who in {"HOST","VANCE"}:
        seam = "80551f" if who == "HOST" else "6a6674"
        seam_shape(((-.071,.017),(.071,.017),(0,.171)), "fff7e9")
        seam_shape(((-.016,.047),(.015,.047),(.009,.071),(.020,.119),
                 (0,.150),(-.020,.119),(-.009,.071)), "38313e")
        for d in (-1,1):
            line(c, ((d*.060,.023),(d*.084,.075),(d*.060,.093),
                     (d*.077,.113),(0,.172)), seam,.009)
        line(c, ((0,.172),(0,.256)),seam,.007)
        line(c, ((.049,.145),(.083,.141)),"e9d7ba",.006)
        button(.011,.206,.005,.005,seam)
    else:
        line(c, ((-.060,.041),(0,.075),(.061,.041)), "b7aab0", .011)
    c.restore()


def draw(c, who, x, floor, pose, scale=1, injured=False, outfit=None):
    h = HEIGHT[who]*scale
    p = dict(pose)
    if injured:
        p["reach"] = {**p.get("reach", {}), "l": (.035, -.54)}
    yaw = p.get("face_yaw", p.get("motion_yaw", 0))
    ch = CAST[who] if outfit is None else I.Ch(who, outfit, hair=CAST[who].hair)
    def overlay(ctx):
        if who in {"MOM", "DAD", "HOST", "VANCE"}:
            tailored_top(ctx, who, ch, p)
        head_details(ctx, who, yaw)
    p["head_overlay"] = overlay
    person_shadow(c, x, floor, h*.28)
    if who == "MOM":
        c.push_group()
    rig = I.draw_char(c, ch, x, floor, h, p, .24)
    if who == "MOM":
        c.pop_group_to_source()
        c.paint()
    cx, cy = rig["collar"]
    if who == "FIREFIGHTER":
        line(c, ((cx-.089*h,cy+.197*h),(cx+.089*h,cy+.197*h)), "615643", .059*h)
        line(c, ((cx-.089*h,cy+.197*h),(cx+.089*h,cy+.197*h)), "e9d38b", .031*h)
    if injured:
        wx, wy = rig["hands"]["l"]
        elbow = (wx-.157*h, wy+.041*h)
        line(c, ((cx+.092*h, cy+.022*h), (wx+.009*h, wy+.038*h), elbow,
                 (cx-.068*h,cy+.030*h)), "694f48", .036*h)
        I.tube(c, elbow, (wx-.023*h,wy+.007*h), .087*h, I.C("f3ede3"), .006*h)
        for offset in (.04,.075,.11):
            xx = elbow[0]+offset*h
            line(c, ((xx, wy+.007*h),(xx+.014*h,wy+.052*h)), "c7bbb2", .004*h)
        label(c, "ow", wx-.095*h, wy+.026*h, .024*h)
        line(c, ((elbow[0]-.025*h,elbow[1]+.02*h),(wx,wy+.046*h)), "997d64", .016*h)
    return rig


def coin(c, x, y, r=22, heads=True):
    oval(c,x,y,r*.88,r,"c38b35")
    oval(c,x-2,y,r*.76,r*.87,"ffdc81")
    if heads:
        poly(c, ((x-r*.33,y+r*.42),(x-r*.17,y+r*.10),(x-r*.25,y-r*.08),
                 (x-r*.19,y-r*.38),(x+r*.08,y-r*.48),(x+r*.25,y-r*.30),
                 (x+r*.23,y-r*.12),(x+r*.39,y+.01*r),(x+r*.23,y+r*.09),
                 (x+r*.18,y+r*.24),(x+r*.05,y+r*.29),(x+r*.23,y+r*.42)), "be873b")
    else:
        for d in (-1,1):
            line(c, ((x,y+r*.45),(x+d*r*.22,y),(x+d*r*.27,y-r*.40)), "be873b", r*.11)
            for j in range(3):
                oval(c,x+d*r*(.20+j*.044),y-r*(j*.22),r*.105,r*.054,"bc8845")
    for j in range(12):
        a = j*math.tau/12
        oval(c,x-2+.58*r*math.cos(a),y+.73*r*math.sin(a),max(1,r*.033),max(1,r*.033),"c49146")


def clover(c, x, y, s=1, taped=False):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    poly(c, ((-43,-40),(29,-45),(47,-18),(41,36),(4,45),(-43,33),(-49,2)), "fffdfa")
    line(c, ((1,0),(-2,17),(-10,31)), "507d39", 4)
    # Separate each lobe with white space all the way to the small central knot.
    for dx,dy,rx,ry,angle in ((-16,-10,13,8,.50),(-5,-21,8,12,-.20),
                             (22,-13,21,12,-.50),(12,13,11,8,.77)):
        line(c, ((0,0),(dx*.73,dy*.73)), "54883c", 3)
        I.ell(c,dx,dy,rx,ry,angle)
        I.fill_line(c,I.C("79ae52"),1.5,I.C("518137"))
        for shift in (-3,0,3):
            line(c, ((dx-rx*.51,dy+shift+2),(dx+rx*.46,dy+shift-2)), "639640", 1.1)
    if taped:
        c.move_to(20,-34)
        for x0,y0 in ((29,-36),(43,2),(34,5)):
            c.line_to(x0,y0)
        c.close_path()
        c.set_source_rgba(.88,.94,.98,.45)
        c.fill_preserve()
        c.set_source_rgba(.69,.76,.74,.70)
        c.set_line_width(1)
        c.stroke()
        line(c, ((23,-32),(36,1)), "f5f8ef", 1.6)
    c.restore()


def notebook(c,x,y,s=1,title="COIN STREAK", values=("2×","4×","8×")):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    box(c,-77,-60,154,120,"926953",6)
    box(c,-73,-57,146,111,"fff0d5",4)
    for yy in range(-29,54,12):
        line(c, ((-63,yy),(67,yy)), "d6cdb8", .9)
    for yy in range(-49,53,12):
        oval(c,-72,yy,7,3,"6a6063")
    label(c,title,5,-37,11 if len(title) > 15 else 13)
    line(c, ((-50,-22),(-50,33),(62,33)), "806c64", 2)
    pts = ((-37,25),(0,16),(46,-20))
    line(c,pts,"a54d4b",3)
    for (xx,yy), val in zip(pts,values):
        oval(c,xx,yy,3,3,"a54d4b")
        label(c,val,xx,48,10)
    c.restore()


def ticket(c,x,y,s=1):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    box(c,-82,-33,164,66,"fff0cf",5)
    label(c,"CITY DRAW",0,-9,16)
    label(c,"04  12  23  31  49  07",0,12,13)
    for xx in range(-49,51,4):
        line(c,((xx,20),(xx,28)),"79655d",1+xx%3*.35)
    c.restore()


def teddy(c,x,y,s=1,color="ba845a"):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    oval(c,0,-26,26,26,color)
    for d in (-1,1):
        oval(c,d*25,-30,11,16,color)
        oval(c,d*18,-9,13,9,color)
        oval(c,d*17,-11,7,5,"dfae7d")
        oval(c,d*18,-68,10,10,color)
        oval(c,d*18,-68,5,6,"daa175")
    oval(c,0,-55,23,22,color)
    oval(c,0,-48,12,8,"edc59a")
    for d in (-1,1):
        oval(c,d*9,-58,2.5,3.1,"30232a")
    oval(c,0,-51,4,2.5,"4d3534")
    poly(c, ((0,-34),(-12,-40),(-12,-28),(0,-32),(12,-28),(12,-40)), "955653")
    c.restore()


def cat(c,x,y,s=1,d=1,*,stride=0):
    c.save()
    c.translate(x,y)
    c.scale(d*s,s)
    def tail(color,width):
        c.move_to(-27,-37)
        c.curve_to(-42,-37,-51,-48,-48,-58)
        c.curve_to(-46,-65,-53,-71,-59,-67)
        c.set_source_rgb(*I.C(color))
        c.set_line_width(width)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()
    tail("17141d",9)
    tail("454054",4)
    def leg(hip,step,color):
        foot = hip+step
        line(c,((hip,-30),(hip+step*.36,-15),(foot,-4)),color,8)
        oval(c,foot+1,-3,4.7,3,color)

    leg(-24,-7-stride,"26222e")
    leg(17,-5+stride,"26222e")
    oval(c,-5,-30,29,13,"302a38")
    oval(c,-21,-29,13,12,"383142")
    leg(-24,3+stride,"3c3546")
    leg(16,8-stride,"3c3546")
    poly(c, ((14,-43),(15,-65),(27,-52),(35,-63),(39,-43)), "2e2837")
    poly(c, ((17,-57),(18,-47),(23,-51)), "927884")
    oval(c,27,-43,15,13,"302a39")
    oval(c,33,-45,4,3,"d9ce8d")
    line(c,((34,-47),(34,-43)),"23202b",1.5)
    oval(c,41,-41,2,1.6,"b9888d")
    for dy in (0,4):
        line(c,((36,-38),(48,-40+dy)),"766879",.9)
    c.restore()


def sample_pose(who,d):
    if who == "HOST":
        return A.merge(A.talk(.2,d), emo="smile", mouth=0, reach={"r":(.20,-.57)})
    return A.merge(A.talk(.19,d), emo="smile", mouth=0)


def microphone(c,x,y,s=1):
    line(c, ((x-5*s,y+22*s),(x+6*s,y-16*s)), "494350", 12*s)
    oval(c,x+8*s,y-21*s,10*s,12*s,"615b64")
    line(c, ((x+3*s,y-23*s),(x+12*s,y-20*s)), "a09ba6", 2*s)


def test_sheet():
    import autoqa as QA
    QA.watch(I, heights=HEIGHT)
    rows = list(CAST) + ["JAY · CAST"]
    sheet = Image.new("RGB", (1600, 44+len(rows)*407+205), "#241e2d")
    labels = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf",19)
    labels.text((16,11),"LUCK  /  CAST & HAND PROPS",font=font,fill="#fff5e6")
    issues = []
    for row,name in enumerate(rows):
        who = name.split()[0]
        for col,yaw in enumerate((0,-.69,.69,.55)):
            sf = I.surf(384,380)
            c = cairo.Context(sf)
            K.gradient(c,0,0,384,380,"ead9cd","cbb5b0")
            box(c,0,338,384,42,"ad8880",0)
            d = -1 if yaw < 0 else int(yaw > 0)
            p = A.merge(sample_pose(who,d), motion_yaw=yaw)
            injured = row == len(rows)-1
            if col == 3:
                rig = draw(c,who,191,574,p,scale=435/HEIGHT[who],injured=injured)
                if who == "HOST":
                    microphone(c,*rig["hands"]["r"],1.4)
            else:
                QA.begin(name, wide=True,size=(384,380))
                rig = draw(c,who,191,338,p,scale=.64,injured=injured)
                if who == "HOST":
                    microphone(c,*rig["hands"]["r"])
                issues.extend((name,yaw,*issue) for issue in QA.end())
            x,y = 12+col*397,44+row*407
            sheet.paste(I.to_pil(sf).convert("RGB"),(x,y))
            labels.text((x+5,y+381),f"{name}  ·  {('Front','Left turn','Right turn','Close-up')[col]}",font=font)
    sf = I.surf(1576,157)
    c = cairo.Context(sf)
    K.gradient(c,0,0,1576,157,"ead9cd","cbb5b0")
    line(c,((20,128),(1556,128)),"b98d80",2)
    cat(c,118,128,1.6)
    cat(c,300,128,1.6,-1)
    clover(c,466,73,1.20)
    clover(c,613,73,1.20,taped=True)
    coin(c,741,73,30)
    coin(c,824,73,30,False)
    notebook(c,986,69,.91)
    ticket(c,1192,73,.95)
    teddy(c,1370,128,1.44)
    y = 44+len(rows)*407
    sheet.paste(I.to_pil(sf).convert("RGB"),(12,y))
    labels.text((17,y+164),"Cat  ·  Paper clover / taped  ·  Heads / tails  ·  Spiral notebook  ·  Lottery ticket  ·  Teddy bear",font=font)
    sheet.save(HERE/"out/cast_test.jpg",quality=94)
    for issue in issues:
        print(*issue)
    print(f"Cast sheet: 40 views, 9 prop drawings, {len(issues)} autoqa issues")
    return not issues


if __name__ == "__main__":
    raise SystemExit(0 if test_sheet() else 1)
