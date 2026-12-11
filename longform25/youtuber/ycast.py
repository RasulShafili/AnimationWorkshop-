"""Film-local cast and scale tests for Baby Leo."""
import math
from pathlib import Path
import sys

import cairo
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ifn"))
import ifnlib as I
import acting as A
import sets_kit as K

CAST = {
    "LEO": I.Ch("LEO", "ffd22b", pants="ffc92a", shoes="fff4db"),  # yellow onesie = owner thumbnail (overrides AGENTS blue-hero rule)
    "DAD": I.Ch("DAD", "191820"),
    "MOM": I.Ch("MOM", "32a99c", hair="bun", hair_col="584038"),
    "MIA": I.Ch("MIA", "9259cf", hair_col="61402f"),
    "SAM": I.Ch("SAM", "777982"),
    "TOM": I.Ch("TOM", "894957", hair="curly", hair_col="493026"),
    "ROCCO": I.Ch("ROCCO", "f78131", pants="eb682e"),
}
HEIGHT = dict(LEO=143, DAD=380, MOM=355, MIA=264, SAM=372, TOM=366, ROCCO=378)


PAJAMAS = tuple(I.Ch("SLEEPER", top, pants=top, shoes="fff3e6")
                for top in ("bd688b", "779d6a", "ad83b5", "cf925b"))

def relaxed(d=0, emo="neutral"):
    return A.merge(A.slump(d), motion_yaw=d*.42, lean=0, emo=emo,
                   reach={"l": (-.13, -.40), "r": (.13, -.40)})


def lying(c, who, x, y, height, pose):
    """Place a rig on a mattress, with its pillow at the left end."""
    c.save()
    c.translate(x, y)
    c.rotate(-math.pi/2)
    if isinstance(who, int):
        I.draw_char(c, PAJAMAS[who % len(PAJAMAS)], 0, 0, height, pose, .2)
    else:
        draw(c, who, 0, 0, pose, scale=height/HEIGHT[who])
    c.restore()


def stroke(c, start, curves, color, width):
    c.move_to(*start)
    for curve in curves:
        c.curve_to(*curve)
    c.set_source_rgb(*I.C(color))
    c.set_line_width(width)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.stroke()


def mini_oval(c, x, y, rx, ry, color):
    I.ell(c, x, y, rx, ry)
    I.fill_line(c, I.C(color), .034, I.C("382932"))


def accessories(c, who, rig, pose):
    x, y, radius = rig["head"]
    yaw = pose.get("motion_yaw", 0)
    turn = max(-1.23, min(1.23, math.sin(yaw) * 1.28))
    c.save()
    c.translate(x, y)
    c.rotate(pose.get("lean", 0))
    c.scale(radius, radius)
    if who == "DAD":
        c.move_to(-1.01, -.34)
        c.curve_to(-1.18, -.87, -.76, -1.23, -.10, -1.16)
        c.curve_to(.28, -1.22, .69, -1.13, .95, -1.32)
        c.curve_to(1.15, -.82, .90, -.64, .66, -.58)
        c.curve_to(.16, -.79, -.58, -.76, -1.01, -.34)
        c.close_path()
        I.fill_line(c, I.C("75462c"), .037, I.C("352119"))
        for i in range(4):
            offset = i * .10
            stroke(c, (-.92 + offset, -.46 - offset), [(-.66, -1-offset, .48, -.72-offset, .88, -1.14)], "ac7047", .035)
        c.save()
        I.ell(c, 0, 0, .99, .99)
        c.clip()
        shift = turn * .55
        stroke(c, (shift-.40, .48), [(shift-.42,.89,shift+.40,.98,shift+.42,.49)], "805035", .15)
        stroke(c, (shift-.27, .45), [(shift-.13,.29,shift+.11,.29,shift+.28,.45)], "a26942", .085)
        c.restore()
    elif who == "LEO":
        stroke(c, (-.12, -.95), [(-.40,-1.25,.01,-1.36,.13,-1.16),(.22,-1.01,.04,-1.00,.01,-1.12)], "673d28", .12)
        stroke(c, (-.18, -1.08), [(-.25,-1.24,.01,-1.28,.08,-1.17)], "ac7450", .035)
        px = turn * .13
        mini_oval(c, px, 1.30, .19, .094, "fff6db")
        mini_oval(c, px, 1.38, .094, .092, "a77131")
        mini_oval(c, px, 1.38, .053, .050, "ffe58c")
    elif who == "MIA":
        for side in (-1, 1):
            root = side*.88 + turn*.12
            for j in range(4):
                mini_oval(c, root + side*(.07+j*.025), -.05+j*.24,
                          .13, .145, "61402f")
    elif who == "MOM":
        side = -1 if turn >= 0 else 1
        stroke(c, (side*.76, -.54), [(side*1.11,-.30,side*1.11,.53,side*1.04,.85)], "584038", .25)
        stroke(c, (side*.88, -.45), [(side*1.06,-.19,side*1.02,.34,side*1.07,.66)], "8b6050", .04)
    elif who == "ROCCO":
        eyes = [(.95*math.sin(turn*.93+s*.35), .272*math.cos(turn*.93+s*.35)) for s in (-1, 1)]
        ey = -.093 + abs(turn)*.042
        c.save()
        I.ell(c, 0, 0, .995, .995)
        c.clip()
        K.line(c, ((-.98, ey-.11), (eyes[0][0], ey), (eyes[1][0], ey), (.98, ey-.11)), "342334", .07)
        for ex, rx in eyes:
            I.ell(c, ex, ey, rx, .315)
            c.set_source_rgba(.20, .12, .26, .37)
            c.fill_preserve()
            c.set_source_rgb(*I.C("302034"))
            c.set_line_width(.058)
            c.stroke()
        c.restore()
    elif who in ("SAM", "TOM"):
        stroke(c, (-.91, -.05), [(-1.14,-1.26,1.14,-1.26,.91,-.05)], "635873", .15)
        for side in (-1, 1):
            mini_oval(c, side*.94, .05, .135, .26, "332d40")
        if who == "TOM":
            stroke(c, (.96,.18), [(.90,.44,.72,.55,.52,.54)], "332d40", .079)
    c.restore()


def draw(c, who, x, floor, pose=None, scale=1., mode="stand"):
    height = HEIGHT[who] * scale
    pose = dict(pose or A.talk(0))
    if who == "LEO":
        pose.setdefault("headk", 1.53)
        pose.setdefault("root_y", .085)
        if mode == "sit":
            yaw = pose.get("motion_yaw", 0.)
            pose = K.seated_pose((x, floor-6*scale), floor, height, pose)
            pose["motion_yaw"] = yaw
            pose.setdefault("reach", {"l": (-.23, -.14), "r": (.23, -.14)})
            pose["ankles"] = {"l": (-.18, -.038), "r": (.16, -.038)}
        elif mode == "crawl":
            pose = A.merge(pose, motion_yaw=.70, lean=.57, root_y=.26,
                           ankles={"l": (-.32, -.04), "r": (-.20, -.04)},
                           reach={"l": (.23, -.04), "r": (.31, -.04)})
            pose.pop("elbow", None)
        elif mode == "wobble":
            pose = A.merge(pose, lean=.12, ankles={"l": (-.12, -.038), "r": (.17, -.09)})
    rig = I.draw_char(c, CAST[who], x, floor, height, pose, .2)
    accessories(c, who, rig, pose)
    return rig


def test_sheet():
    sheet = Image.new("RGB", (1600, 2210), "#211d2b")
    labels = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 21)
    for row, who in enumerate(CAST):
        for col, angle in enumerate((0., -.64, .64, .32)):
            sf = I.surf(384, 270)
            c = cairo.Context(sf)
            K.gradient(c, 0, 0, 384, 270, "eacfe8", "a995b9")
            K.box(c, 0, 239, 384, 31, "c9abc8", 0)
            c.translate(192, 237)
            scale = 207 / HEIGHT[who]
            if col == 3:
                c.translate(0, 168 if who == "LEO" else 290)
                c.scale(2.15, 2.15)
            pose = (A.merge(relaxed(emo="smile"), reach={"l": (-.23,-.14), "r": (.23,-.14)})
                    if who == "LEO" else A.talk(.1))
            draw(c, who, 0, 0, A.merge(pose, motion_yaw=angle, emo="smile"),
                 scale, mode="sit" if who == "LEO" else "stand")
            x, y = 12 + col*397, 10 + row*314
            sheet.paste(I.to_pil(sf).convert("RGB"), (x, y))
            labels.text((x+5, y+274), f"{who}  ·  {('Front', 'Left', 'Right', 'Close-up')[col]}", font=font)
    sheet.save(HERE / "out/cast_test.jpg", quality=94)


if __name__ == "__main__":
    test_sheet()
