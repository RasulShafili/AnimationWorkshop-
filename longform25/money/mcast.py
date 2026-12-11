"""Money cast and recurring props."""
import math

import cairo
from PIL import Image, ImageDraw

import storyboard as S
import acting as A
import camera as CM
import emotion as E
import ifnlib as I
import sets_kit as K

CAST = dict(S.CAST, ANCHOR=I.Ch("ANCHOR", "736964", hair="long"),
            LAWYER=I.Ch("LAWYER", "645d57", hair="bun"))
HT = dict(S.HT, ANCHOR=391, LAWYER=406)
# Keep the head ball dark. The closed rig also uses head colour for mittens.
CAST["KAI"] = I.Ch("KAI", "e8842f", hair="curly", hair_col="34221b", head="28212a")
CAST["HOST"] = I.Ch("HOST", "433145", hair="long", hair_col="beaa99")
CAST["FIRE"] = I.Ch("FIRE", "8d745a")
CAST["FIRE_DARK"] = I.Ch("FIRE", "343338")
HT["FIRE_DARK"] = HT["FIRE"]


def glasses(c, rig, pose):
    """Match the eye projection in ifnlib._face, including the rig's lean."""
    hx, hy, radius = rig["head"]
    yaw = pose.get("face_yaw", pose.get("motion_yaw"))
    turn = pose.get("face", 0) if yaw is None else I.clamp(math.sin(yaw) * 1.28, -1.23, 1.23)
    ey = -.093 + abs(turn) * .042
    c.save()
    c.translate(hx, hy)
    c.rotate(pose.get("lean", 0))
    c.scale(radius, radius)
    I.ell(c, 0, 0, .97, .97)
    c.clip()
    lenses = []
    for side in (-1, 1):
        angle = .93 * turn + side * .35
        if abs(angle) < math.pi / 2:
            lenses.append((side, .95 * math.sin(angle), .296 * math.cos(angle)))
    c.set_source_rgb(*I.C("ceaa91"))
    c.set_line_width(.039)
    for side, x, rx in lenses:
        c.move_to(x + side * rx, ey)
        c.line_to(side * .94, ey - .10)
        c.stroke()
    if len(lenses) == 2:
        _, left, lr = lenses[0]
        _, right, rr = lenses[1]
        c.move_to(left + lr, ey)
        c.line_to(right - rr, ey)
        c.stroke()
    for _, x, rx in lenses:
        I.ell(c, x, ey, rx, .344)
        c.stroke()
    c.restore()


def hospital_badge(c, x, floor, pose):
    """Clip the ID to the screen-facing side of Mom's hoodie."""
    h = HT["MOM"]
    yaw = pose.get("motion_yaw")
    turn = math.sin(yaw) if yaw is not None else pose.get("face", 0)
    x += h * pose.get("root_x", 0) if yaw is not None else 0
    y = floor + pose.get("bob", 0) + h * (.127 if pose.get("sit") else 0)
    y += h * pose.get("root_y", 0) if yaw is not None else 0
    c.save()
    c.translate(x, y - .36*h)
    c.rotate(pose.get("lean", 0))
    c.translate(h * (-.061 + .030 * turn), -.267*h)
    c.scale(h / 390, h / 390)
    K.box(c, -12, 0, 28, 33, "8a343d", 3)
    K.box(c, -14, -2, 28, 32, "fff7ed", 3)
    K.box(c, -4, -7, 8, 8, "b1b8c4", 2)
    K.box(c, -11, 10, 11, 13, "bfceda", 1)
    K.oval(c, -5.5, 14, 2.2, 2.7, "795e61")
    K.oval(c, -5.5, 20, 3.9, 2.7, "596780")
    K.line(c, ((3, 12), (11, 12)), "cf454f", 2.6)
    K.line(c, ((7, 8), (7, 16)), "cf454f", 2.6)
    K.line(c, ((3, 21), (11, 21)), "657388", 1.4)
    K.line(c, ((-10, 26), (10, 26)), "657388", 1.4)
    c.restore()


def draw(c, name, x, floor, pose, time):
    rig = I.draw_char(c, CAST[name], x, floor, HT[name], pose, time)
    if name == "PRATT":
        glasses(c, rig, pose)
    elif name == "MOM":
        hospital_badge(c, x, floor, pose)
    elif name == "HOST":
        suit(c, rig)
    return rig


def suit(c, rig):
    hx, hy, radius = rig["head"]
    y = hy + radius - 4
    K.poly(c, [(hx-30,y+1),(hx+30,y+1),(hx+13,y+85),(hx-12,y+85)], "fff0df")
    K.poly(c, [(hx-5,y+17),(hx+6,y+17),(hx+8,y+24),(hx+4,y+29),
               (hx+10,y+70),(hx+1,y+81),(hx-8,y+70),(hx-3,y+29),
               (hx-8,y+24)], "af534f")
    for side in (-1,1):
        K.poly(c, [(hx+side*36,y+3),(hx+side*26,y+3),(hx+side*8,y+87),
                   (hx+side*32,y+49),(hx+side*24,y+37),(hx+side*39,y+31)], "594157")
    K.line(c, ((hx+20,y+64),(hx+31,y+64)), "e8c9b1", 3)


def diamond(c, x, y, time, *, pinched=False):
    """A gold chain held at the clasp, with a grape-sized faceted stone."""
    if not pinched:
        K.line(c, ((x-7,y-2),(x-3,y+2),(x+6,y+1),(x+13,y-3)), "f5ca68", 2.4)
        x += 7
        y -= 21
    drop = 29 if pinched else 7
    if pinched:
        c.move_to(x-7,y)
        c.curve_to(x-13,y+14,x-10,y+drop-3,x+2,y+drop)
        c.curve_to(x+12,y+drop-4,x+15,y+8,x+5,y)
        c.set_source_rgb(*I.C("916138"))
        c.set_line_width(4)
        c.stroke_preserve()
        c.set_source_rgb(*I.C("f5ca68"))
        c.set_line_width(2)
        c.stroke()
    y += drop
    K.poly(c, [(x-13,y+3),(x-7,y-3),(x+8,y-3),(x+15,y+3),(x+1,y+20)], "c7edf5")
    K.poly(c, [(x-13,y+3),(x-3,y+5),(x+1,y+20)], "75a3c4")
    K.poly(c, [(x+15,y+3),(x+6,y+5),(x+1,y+20)], "93c6dd")
    K.line(c, ((x-13,y+3),(x+15,y+3),(x+1,y+20),(x-13,y+3)), "56758b", 1.6)
    K.line(c, ((x-3,y+5),(x+1,y+17),(x+6,y+5)), "f5ffff", 1.6)
    for dx, dy, phase in ((12,1,0),(-13,12,2)):
        r = 2+8*max(0,math.sin(time*8+phase))**2
        px, py = x+dx, y+dy
        K.poly(c, [(px-r,py),(px-1,py-1),(px,py-r),(px+1,py-1),
                   (px+r,py),(px+1,py+1),(px,py+r),(px-1,py+1)], "fff8d4")


def heart(c, x, y, r):
    c.move_to(x, y + r)
    c.curve_to(x - 2*r, y - .5*r, x - .65*r, y - 1.45*r, x, y - .55*r)
    c.curve_to(x + .65*r, y - 1.45*r, x + 2*r, y - .5*r, x, y + r)
    c.set_source_rgb(*I.C("ff5ba0"))
    c.fill()


def held(c, name, rig, side, kind, angle=0):
    scale = {"penny": 1.65, "lemonade": 1.48}.get(kind, E.PROP_SCALE)
    base = {"penny": "coin", "lemonade": "cup"}.get(kind, kind)
    height = HT[name]
    x, y = E.held(c, CAST[name], rig, side, base, height, angle, scale=scale)
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    if kind == "penny":
        heart(c, 0, -.025 * height * scale, .010 * height * scale)
    elif kind == "lemonade":
        K.oval(c, 0, -.058 * height * scale, 6, 8, "eda73a")
    c.restore()


def test_glasses():
    mark = K.MARKS["bank"]["stand"]["teller"]
    bg = K.bake("bank", "day", counter=False)
    result = Image.new("RGB", (1600, 950), "#202029")
    labels = ImageDraw.Draw(result)
    for index, (label, yaw, size) in enumerate((
        ("Front / close-up", 0, "cu"), ("Left / close-up", -.49, "cu"),
        ("Right / close-up", .49, "cu"), ("Right / wide", .49, "wide"),
    )):
        def cast(c):
            pose = A.merge(A.hands_on_hips(), E.arc(0, [(0, "neutral")]),
                           face_yaw=yaw, look=(yaw, 0))
            draw(c, "PRATT", *mark, pose, 0)
            K.bank_counter(c)

        camera = CM.frame(*mark, HT["PRATT"], size)
        if size == "cu":
            camera["cy"] -= 11
        panel = CM.render_shot(bg, camera, cast, size)
        x, y = index % 2 * 800, index // 2 * 475
        result.paste(panel.resize((800, 450), Image.Resampling.LANCZOS), (x, y))
        labels.text((x + 8, y + 454), label, fill="white")
    result.save(S.O + "/glasses_test.jpg", quality=94)


if __name__ == "__main__":
    test_glasses()
