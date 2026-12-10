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
CAST["FIRE"] = I.Ch("FIRE", "77716b", hair="cap")


def glasses(c, rig, pose, height):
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


def draw(c, name, x, floor, pose, time):
    rig = I.draw_char(c, CAST[name], x, floor, HT[name], pose, time)
    if name == "PRATT":
        glasses(c, rig, pose, HT[name])
    return rig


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
        panel = CM.render_shot(bg, camera, cast, size)
        x, y = index % 2 * 800, index // 2 * 475
        result.paste(panel.resize((800, 450), Image.Resampling.LANCZOS), (x, y))
        labels.text((x + 8, y + 454), label, fill="white")
    result.save(S.O + "/glasses_test.jpg", quality=94)


if __name__ == "__main__":
    test_glasses()
