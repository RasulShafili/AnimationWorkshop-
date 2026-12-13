"""Backpack cast and the film-local costume layers for the closed IFN rig."""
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

CAST = {
    "BEN": I.Ch("BEN", "2479ef"),
    "LILY": I.Ch("LILY", "e65058", hair="buns", hair_col="53312b"),
    "JAY": I.Ch("JAY", "579749", hair="curly", hair_col="49352b"),
    "MOM": I.Ch("MOM", "388e7c", hair_col="754633"),
    "DAD": I.Ch("DAD", "83838e"),
    "COLE": I.Ch("COLE", "905f43"),
    "HOST": I.Ch("HOST", "d79e37"),
    "PRINCIPAL": I.Ch("PRINCIPAL", "55434f"),
    "COACH": I.Ch("COACH", "97583f"),
    "DRIVER": I.Ch("DRIVER", "72654e"),
    "REPORTER": I.Ch("REPORTER", "a65c67"),
    "EXTRA": I.Ch("EXTRA", "8a7770"),
}
HEIGHT = dict(BEN=395, LILY=316, JAY=385, MOM=474, DAD=475, COLE=474, HOST=474, PRINCIPAL=474,
              COACH=474, DRIVER=474, REPORTER=474, EXTRA=380)
SKIN = dict(BEN="cc916c", LILY="dba17d", JAY="ad7354", MOM="d5a17f",
            DAD="c28967", COLE="e3b38d", HOST="b98260", PRINCIPAL="cb967d",
            COACH="bd886a", DRIVER="dbab87", REPORTER="b98260", EXTRA="bd8e70")


ADULTS = {"PRINCIPAL", "COACH", "DRIVER", "REPORTER", "MOM", "DAD", "COLE", "HOST"}
JACKETS = {
    "HOST": ("d79e37", "ba792b", "f7c764"),
    "PRINCIPAL": ("55434f", "3b303d", "826776"),
    "REPORTER": ("a65c67", "80454f", "c6868a"),
}


def relaxed(d=0, emo="neutral"):
    return A.merge(A.slump(d), motion_yaw=d*.55, lean=0, emo=emo,
                   reach={"l": (-.15, -.40), "r": (.15, -.40)})


def tiny_box(c, x, y, w, h, color, radius):
    I.rrect(c, x, y, w, h, min(radius, w/2, h/2))
    K.finish(c, color, .006)


def tiny_oval(c, x, y, rx, ry, color):
    I.ell(c, x, y, rx, ry)
    K.finish(c, color, .009)


def tiny_poly(c, points, color):
    c.move_to(*points[0])
    for point in points[1:]:
        c.line_to(*point)
    c.close_path()
    K.finish(c,color,.004)


def star(c, x, y, r):
    for i in range(10):
        angle = i*math.pi/5
        distance = r*(1 if i%2 == 0 else .48)
        c.line_to(x+math.sin(angle)*distance, y-math.cos(angle)*distance)
    c.close_path()
    K.finish(c, "ffda4c", r*.12)
    I.ell(c, x-r*.08, y-r*.18, r*.16, r*.15)
    c.set_source_rgb(*I.C("fff4b2"))
    c.fill()


def head_details(c, who, yaw, emo):
    turn = I.clamp(math.sin(yaw)*1.28, -1.23, 1.23)
    if who == "JAY" and abs(yaw) < 2.13:
        ey = -.093 + abs(turn)*.042
        c.save()
        I.ell(c, 0, 0, .986, .986)
        c.clip()
        lenses = []
        for side in (-1, 1):
            angle = turn*.93 + side*.35
            if abs(angle) < math.pi/2:
                ex = math.sin(angle)*.95
                rx = .302*math.cos(angle)
                ry = (.387 if emo in {"shock", "scared"} else .329)*(1-.11*abs(angle))
                lenses.append((ex, rx))
                edge = ex + side*rx
                if side*edge > .42:
                    K.line(c, ((side*min(.94, abs(edge)+.15), ey-.11), (edge, ey-.04)), "c29054", .045)
                I.ell(c, ex, ey, rx, ry)
                c.set_source_rgb(*I.C("f2c786"))
                c.set_line_width(.047)
                c.stroke()
        if len(lenses) == 2:
            (lx, lr), (rx, rr) = lenses
            K.line(c, ((lx+lr, ey), ((lx+rx)/2, ey-.047), (rx-rr, ey)), "f2c786", .042)
        c.restore()
    elif who == "COLE":
        tiny_oval(c, -.05*turn, -.76, .93, .41, "614d40")
        tiny_oval(c, turn*.22, -.52, .90, .105, "463a36")
        K.line(c, ((-.60,-.87), (0,-.98), (.51,-.86)), "9b8068", .039)
    elif who in {"DAD", "HOST"}:
        c.save()
        c.translate(.18*turn, 0)
        c.move_to(-.88, -.49)
        if who == "DAD":
            c.curve_to(-.91,-1.19,.65,-1.24,.89,-.58)
            c.curve_to(.59,-.85,-.36,-.61,-.88,-.49)
            K.finish(c,"594337",.045)
        else:
            c.curve_to(-.83,-1.04,-.16,-1.14,.21,-1.13)
            c.curve_to(.60,-1.14,.80,-1.39,.87,-1.24)
            c.curve_to(1.08,-.88,.73,-.65,.34,-.70)
            c.curve_to(-.14,-.74,-.52,-.66,-.88,-.49)
            K.finish(c,"614121",.05)
            K.line(c,((-.47,-.85),(-.12,-.98),(.35,-1.01),(.69,-1.14)),"ad7a41",.045)
        c.restore()
        if who == "DAD":
            c.save()
            I.ell(c,0,0,.96,.96)
            c.clip()
            c.move_to(-.89,.53)
            c.curve_to(-.52,.88,.47,.94,.89,.53)
            c.curve_to(.81,1.22,-.74,1.20,-.89,.53)
            c.set_source_rgba(*I.C("aa8d7d"),.47)
            c.fill()
            for i in range(24):
                x=(i%12-5.5)*.133
                y=.82-.28*x*x+(i//12)*.084+(i%3)*.027
                I.ell(c,x,y,.014,.018)
                c.set_source_rgba(*I.C("584744"),.72)
                c.fill()
            c.restore()
    elif who in {"COACH", "DRIVER"}:
        tiny_oval(c, 0, -.73, .84, .31, "5d4638")
        tiny_oval(c, turn*.33, -.55, .77, .12, "49382e")
    elif who == "MOM":
        K.line(c, ((-.41,-.91), (.05,-1.01), (.49,-.83)), "a37152", .06)


def pack_bounds(f, load):
    bulk = load**.68
    width = .205 + .69*bulk
    height = .25 + 1.10*bulk
    return (-f*(.145+.35*bulk)-width/2, .25-height, width, height)


def backpack(c, f, width, load, front=False, tagged=True, replacement=False):
    """Draw in torso space with one height unit and the shoulder line at y=0."""
    if replacement and not front:
        tiny_box(c,-.13*f-.121,-.010,.242,.258,"496e80",.049)
        tiny_box(c,-.13*f-.107,.007,.214,.207,"80a2ae",.048)
        tiny_box(c,-.13*f-.093,.134,.186,.093,"628793",.029)
        K.line(c,((-.13*f-.067,.16),(-.13*f+.063,.16)),"c1d0c8",.006)
        return
    canvas = "85824c"
    if not front:
        x, y, bw, bh = pack_bounds(f,load)
        tiny_box(c,x,y,bw,bh,"454631",.061)
        tiny_box(c,x+.01,y+.015,bw-.02,bh-.028,canvas,.047)
        tiny_box(c,x+.01,y+.015,bw-.02,bh*.28,"a3a075",.046)
        K.line(c,((x+bw*.19,y+bh*.29),(x+bw*.81,y+bh*.29)),"d2c094",.005)
        tiny_box(c,x+bw*.14,y+bh*.53,bw*.72,bh*.34,"696640",.032)
        tiny_box(c,x+bw*.18,y+bh*.55,bw*.64,bh*.19,"969165",.024)
        for px in (x+bw*.16,x+bw*.78):
            tiny_box(c,px,y+bh*.30,bw*.065,bh*.32,"aa8057",.008)
            tiny_box(c,px-.003,y+bh*.52,bw*.084,.022,"d0af77",.005)
        if load > .65:
            for edge in (x+bw*.12,x+bw*.88):
                K.line(c,((edge,y+bh*.36),(edge,y+bh*.72)),"bbb383",.005)
        return
    for side in (-1, 1):
        sx = side*.083*width
        if side*f > .84:
            continue
        points = ((sx, -.025-.024*load), (sx+f*.014, .021),
                  (sx*(.83-.22*load)+f*.028, .101),
                  (sx*(.91-.19*load)+f*.025, .187))
        K.line(c, points, "15417e", .036+.014*load)
        K.line(c, points, "4d4935", .026+.005*load)
        K.line(c, points, "b5aa78" if not replacement else "91aabc", .014+.004*load)
        bx = points[2][0]
        tiny_box(c, bx-.014, .089, .028, .030, "47352e", .006)
        tiny_box(c, bx-.009, .096, .018, .012, "cfb387", .003)
        if tagged and (side == -1 or f < -.84):
            K.line(c, ((bx,.116),(bx-.004,.143)), "e0d2a2", .006)
            star(c, bx-.004, .151, .024)


def draw(c, who, x, floor, pose=None, *, load=0, bag=True, tagged=True,
         replacement=False, scale=1, flex=False, pack_drop=0, cardigan=False):
    p = dict(pose or relaxed())
    h = HEIGHT[who]*scale
    load = I.clamp(load) if who == "BEN" else 0
    spread = 1.07 if who in ADULTS else 1+.14*load
    if flex:
        spread *= 1.10
    if "reach" in p and spread != 1:
        p["reach"] = {side: (dx/spread, dy) for side, (dx, dy) in p["reach"].items()}
    yaw = p.get("motion_yaw", 0)
    f = math.sin(yaw)
    tx = x+p.get("root_x", 0)*h
    ty = floor+p.get("bob", 0)+(p.get("root_y", 0)+(.127 if p.get("sit") else 0))*h
    r = .15*h*p.get("headk", 1)
    shoulder = ty-h+2*r+.035*h
    head_x = tx+p.get("hx", 0)+p.get("head_x", 0)*h
    head_y = ty-h+r
    width = .62+.38*abs(math.cos(yaw))
    has_bag = who == "BEN" and bag
    if who == "BEN":
        import motionqa
        if motionqa.current is not None and motionqa.current.get("audit_backpack"):
            if not has_bag:
                motionqa.current["pack_hits"].append(("PACK_MISSING", who))
            elif not replacement:
                bx,by,bw,bh = pack_bounds(f,load)
                anchor = -.10*width*f
                if not (bx-.025 <= anchor <= bx+bw+.025 and by+pack_drop <= .14 <= by+bh+pack_drop):
                    motionqa.current["pack_hits"].append(("PACK_CONTACT", (yaw,anchor)))
                facing = p.get("pack_facing")
                if facing is not None and facing*f <= .05:
                    motionqa.current["pack_hits"].append(("PACK_FACING", (yaw,facing)))

    def overlay(ctx):
        head_details(ctx, who, p.get("face_yaw", yaw), p.get("emo"))
        ctx.save()
        ctx.scale(1/r, 1/r)
        ctx.translate(tx-head_x, shoulder-head_y)
        ctx.scale(h, h)
        if has_bag and abs(yaw) < 1.65:
            backpack(ctx, f, width, load, True, tagged, replacement)
        if who in JACKETS:
            light, shade, lapel = JACKETS[who]
            # Cover the rig's sweatshirt front with a tailored jacket and shirt.
            side = .105*width
            for sign in (-1,1):
                edge = sign*side
                tiny_poly(ctx,((0,-.039),(edge*.88,-.020),(edge,.056),(edge*.98,.337),(0,.347)),
                       light if sign<0 else shade)
            tiny_poly(ctx,((-.042,-.039),(.043,-.039),(0,.211)),"fff1d5")
            for sign in (-1,1):
                tiny_poly(ctx,((sign*.043,-.037),(sign*.081,.046),(sign*.048,.100),
                            (sign*.071,.109),(0,.218)),lapel)
            if who == "PRINCIPAL":
                tiny_poly(ctx,((-.017,.011),(.017,.011),(.011,.044),(.018,.155),
                              (0,.180),(-.018,.155),(-.010,.044)),"a65a53")
            elif who == "HOST":
                tiny_poly(ctx,((-.034,.012),(0,.028),(.035,.012),(.027,.052),(0,.038),(-.028,.052)),"503846")
            tiny_oval(ctx,0,.253,.008,.008,"60412b")
            tiny_oval(ctx,0,.304,.008,.008,"60412b")
        if who in {"COACH", "DRIVER"}:
            tiny_poly(ctx,((-.068,-.04),(0,.04),(.068,-.04),(.043,.051),
                          (0,.019),(-.043,.051)),"e1c79e")
            tiny_box(ctx,.022,.092,.045,.031,"e1c79e",.005)
        if who == "MOM" and cardigan and abs(yaw) < 1.65:
            edge = .097*width
            tiny_poly(ctx,((-.057,-.038),(0,.028),(.055,-.038),
                           (edge,.074),(edge,.313),(-edge,.313),(-edge,.074)),"388e7c")
            tiny_poly(ctx,((-.059,-.028),(0,.074),(.060,-.028),
                           (.035,-.041),(0,.029),(-.035,-.041)),"d9d4b7")
            tiny_box(ctx,-edge,.296,2*edge,.034,"2e7166",.009)
            K.line(ctx, ((0,.069),(0,.307)), "27685e", .021)
            for y in (.102,.151,.201,.251,.291):
                tiny_oval(ctx, .007, y, .007, .007, "dec99c")
            for side in (-1,1):
                K.line(ctx,((side*.056,.234),(side*.078,.219)),"2e7166",.009)
        if who in {"DAD", "COLE"} or (who == "MOM" and not cardigan):
            K.line(ctx, ((0,.043),(0,.27)), {"MOM":"225d52","DAD":"595c66",
                   "COLE":"603e32"}[who], .014)
            for y in (.105,.16,.215):
                tiny_oval(ctx, .016, y, .006, .006, "e6ca95")
        ctx.restore()

    p["head_overlay"] = overlay
    c.save()
    c.translate(x, 0)
    c.scale(spread, 1)
    c.translate(-x, 0)
    if has_bag or who == "MOM":
        c.save()
        hip = ty-.36*h
        c.translate(tx, hip)
        c.rotate(p.get("lean", 0))
        c.translate(-tx, -hip)
        if has_bag:
            c.save()
            c.translate(tx, shoulder+pack_drop*h)
            c.scale(h, h)
            if not replacement:
                import motionqa
                motionqa.pack(yaw, pack_bounds(f,load), p.get("travel_facing"))
            backpack(c, f, width, load, replacement=replacement)
            c.restore()
        if who == "MOM":
            side = -1 if f >= 0 else 1
            c.save()
            c.translate(head_x,head_y)
            c.scale(r,r)
            # Attachment follows the back meridian and the sphere occludes it head-on.
            c.translate(-f*1.08,0)
            c.scale(side,1)
            c.move_to(-.19,-.44)
            c.curve_to(.43,-.52,.49,.04,.36,.45)
            c.curve_to(.29,.73,.46,.99,.30,1.16)
            c.curve_to(-.04,1.06,-.09,.76,.01,.47)
            c.curve_to(.12,.13,.10,-.13,-.19,-.25)
            K.finish(c,"754633",.045)
            K.line(c,((.03,-.44),(.14,-.23)),"e29c83",.08)
            c.restore()
        c.restore()
    rig = I.draw_char(c, CAST[who], x, floor, h, p, .17)
    if flex:
        # Redraw the same two sleeve segments with fuller upper arms.
        for side, sign in (("l",-1),("r",1)):
            dx,dy = p["reach"][side]
            target = (x+dx*h,floor+dy*h)
            joint = (tx+sign*.112*width*math.cos(yaw)*h,shoulder)
            elbow = I._natural_elbow(joint,target,h,f,sign)
            wrist = rig["hands"][side]
            for color,outline in (("123966",.009),("2479df",0)):
                K.line(c,(joint,elbow),color,(.119+outline)*h)
                K.line(c,(elbow,wrist),color,(.084+outline)*h)
            cuff = tuple(a+.13*(b-a) for a,b in zip(wrist,elbow))
            K.line(c,(cuff,wrist),"23579a",.070*h)
    for hx, hy in rig["hands"].values():
        K.oval(c, hx, hy, h*.029, h*.028, SKIN[who])
    c.restore()

    def widen(point):
        return x+(point[0]-x)*spread, point[1]

    hx, hy, radius = rig["head"]
    rig["head"] = (*widen((hx, hy)), radius)
    for key in ("hands", "ankles"):
        rig[key] = {side: widen(point) for side, point in rig[key].items()}
    return rig


def cane(c, hand, floor):
    x, y = hand
    K.line(c, ((x-12,y+4),(x-12,y-4),(x-5,y-8),(x+7,y-5),(x+9,floor-5)), "594031", 9)
    K.box(c, x+4, floor-12, 11, 12, "4a454d", 3)


def cast_sheet():
    rows = [(who, 0) for who in CAST if who != "BEN"] + [("BEN", load) for load in (0,.5,1)]
    w, h = 320, 307
    canvas = Image.new("RGB", (5*w, 48+len(rows)*h), "#252235")
    labels = ImageDraw.Draw(canvas)
    title = ImageFont.truetype("DejaVuSans-Bold.ttf", 19)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 14)
    labels.text((16,13), "BACKPACK  /  CAST AND COSTUME STUDIES", font=title)
    views = (("Front",0),("Turn left",-.58),("Turn right",.58),("Side",1.49),("Close-up",.30))
    for row,(who,load) in enumerate(rows):
        for col,(view,yaw) in enumerate(views):
            sf = I.surf(w, h-32)
            c = cairo.Context(sf)
            K.gradient(c, 0, 0, w, h-32, "e6ddd0", "c8b8b2")
            K.box(c, 0, 245, w, 40, "b9a79d", 0)
            scale = 220/HEIGHT[who] if col < 4 else 1.62
            floor = 245 if col < 4 else 137 + .85*HEIGHT[who]*scale
            pose = A.merge(relaxed(0,"smile"), motion_yaw=yaw)
            if who == "COLE":
                pose = A.merge(pose, reach={"r":(.199,-.43)})
            rig = draw(c, who, 160, floor, pose, load=load, scale=scale)
            if who == "COLE":
                cane(c, rig["hands"]["r"], floor)
            px, py = col*w, 48+row*h
            canvas.paste(I.to_pil(sf).convert("RGB"), (px,py))
            name = f"{who} {load:g}" if who == "BEN" else who
            labels.text((px+10,py+h-25), f"{name}   /   {view}", font=font)
    canvas.save(HERE/"out/cast_test.jpg", quality=94)


if __name__ == "__main__":
    cast_sheet()
