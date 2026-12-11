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
    c.save()
    c.translate(x, y)
    c.scale(radius, radius)
    head_details(c, who, pose)
    c.restore()


def head_details(c, who, pose):
    yaw = pose.get("face_yaw", pose.get("motion_yaw", 0))
    turn = max(-1.23, min(1.23, math.sin(yaw) * 1.28))
    c.save()
    if who == "DAD":
        if not pose.get("helmet"):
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
        if abs(yaw) < math.pi*.68:
            mouth_x = math.sin(turn*1.11)*.85
            # A close-cropped jawline leaves the cheeks and mouth exposed.
            c.push_group()
            c.move_to(-.80,.50)
            c.curve_to(-.61,.72,-.30,.85,.02,.86)
            c.curve_to(.35,.86,.65,.71,.80,.50)
            c.curve_to(.76,.82,.42,1.00,.02,1.01)
            c.curve_to(-.42,1.00,-.76,.83,-.80,.50)
            c.close_path()
            I.fill_line(c,I.C("845137"),.031,I.C("4a2c25"))
            c.translate(mouth_x,0)
            c.scale(1-.32*abs(turn),1)
            for side in (-1,1):
                stroke(c,(side*.025,.247),
                       [(side*.080,.220,side*.148,.249,side*.177,.275)],"996140",.051)
            c.pop_group_to_source()
            c.paint_with_alpha(I.ease((math.pi*.68-abs(yaw))/.4))
        c.restore()
    elif who == "LEO":
        stroke(c, (-.12, -.95), [(-.40,-1.25,.01,-1.36,.13,-1.16),(.22,-1.01,.04,-1.00,.01,-1.12)], "673d28", .12)
        stroke(c, (-.18, -1.08), [(-.25,-1.24,.01,-1.28,.08,-1.17)], "ac7450", .035)
        px = turn * .13
        mini_oval(c, px, 1.30, .19, .094, "fff6db")
        mini_oval(c, px, 1.38, .094, .092, "a77131")
        mini_oval(c, px, 1.38, .053, .050, "ffe58c")
    elif who == "MIA":
        rear = abs(yaw) > 1.7
        for side in (-1, 1):
            if not rear and side*turn > 1.04:
                continue
            root = side * (.70 if rear else .90) - .10*turn
            depth = 1 - .28*max(0, side*turn)
            swing = pose.get("braid_swing", 0)
            for j in range(6):
                xx = root + side*(.045*j-.005*j*j) + swing*(j/5)**2
                mini_oval(c, xx, -.25+j*.235, .17*depth, .163,
                          ("63412e","795139")[j%2])
            box_y = .96
            mini_oval(c, xx, box_y, .141*depth, .057, "e5a0c8")
            mini_oval(c, xx+swing*.08, 1.08, .10*depth, .145, "63412e")
        c.save()
        I.ell(c,0,0,1.012,1.012)
        c.clip()
        c.move_to(-1.03,.18 if rear else -.08)
        c.curve_to(-.51,-.47,.53,-.42,1.03,.14 if rear else -.15)
        c.line_to(1.08,-1.12)
        c.line_to(-1.08,-1.12)
        c.close_path()
        I.fill_line(c,I.C("64432f"),.045,I.C("39261f"))
        for j in range(3):
            stroke(c,(-.83+j*.18,-.51),[(-.63+j*.13,-.84,.24,-.93,.74,-.59)],"936546",.027)
        c.restore()
    elif who == "MOM":
        side = -1 if turn >= 0 else 1
        stroke(c, (side*.76, -.54), [(side*1.11,-.30,side*1.11,.53,side*1.04,.85)], "584038", .25)
        stroke(c, (side*.88, -.45), [(side*1.06,-.19,side*1.02,.34,side*1.07,.66)], "8b6050", .04)
    elif who == "ROCCO":
        ey = -.093 + abs(turn)*.042
        lenses = []
        for side in (-1,1):
            angle = turn*.93 + side*.35
            if abs(angle) < math.pi/2 and abs(yaw) < 1.94:
                lenses.append((side,.95*math.sin(angle),.272*math.cos(angle)))
        for side, ex, rx in lenses:
            K.line(c, ((side*.97,ey-.10),(ex+side*rx,ey-.025)), "504662", .045)
        if len(lenses)==2:
            (_,left,lr),(_,right,rr)=lenses
            stroke(c,(left+lr,ey-.015),
                   [(left+lr+.05,ey-.085,right-rr-.05,ey-.085,right-rr,ey-.015)],
                   "685778",.061)
        for _,ex,rx in lenses:
            I.ell(c,ex,ey,max(.035,rx),.319)
            c.set_source_rgb(*I.C("665778"))
            c.set_line_width(.064)
            c.stroke()
    elif who in ("SAM", "TOM"):
        ear = .99*math.cos(yaw)
        offset = -.56*math.sin(yaw)
        left, right = sorted((offset-ear,offset+ear))
        span = max(.14,right-left)
        stroke(c, (left,.17), [(left-.28,-1.26,right+.28,-1.26,right,.17)], "635873", .146)
        mini_oval(c,left,.19,.134,.23,"332d40")
        if span>.15:
            mini_oval(c,right,.19,.134,.23,"332d40")
        if who == "TOM" and abs(yaw)<1.76:
            ear_x = left if turn>.25 else right
            end_x = math.sin(turn*1.11)*.72
            stroke(c,(ear_x,.24),[(ear_x,.49,end_x,.59,end_x,.57)],"332d40",.072)
    if pose.get("helmet"):
        color = {"DAD":"c4497d","MOM":"e9d5d9","ROCCO":"e68449"}[who]
        c.move_to(-1.15,.19)
        c.curve_to(-1.39,-.60,-.92,-1.39,.01,-1.38)
        c.curve_to(.89,-1.42,1.28,-.70,1.16,.14)
        c.line_to(.90,.14)
        c.curve_to(.88,-.52,.60,-.70,.03,-.71)
        c.curve_to(-.60,-.70,-.86,-.55,-.88,.15)
        c.close_path()
        I.fill_line(c,I.C(color),.075,I.C("393143"))
        stroke(c,(-.86,-.78),[(-.39,-1.35,.62,-1.29,.92,-.69)],"fff1df",.07)
        mini_oval(c,-1.00,.05,.15,.25,"493849")
        mini_oval(c,1.01,.06,.13,.24,"493849")
    c.restore()


def traveled_run(distance, height, facing, *, view="profile"):
    """Sample the rig's running stride at a world distance in pixels."""
    stride=.58 if view=="profile" else .58*math.sin(.65)
    return I.run(.4*distance/(height*stride),view=view,facing=facing)


def mark_stance(name,rig,pose):
    from motionqa import contact

    for side,point in rig["ankles"].items():
        contact((name,side),point,side in pose["stance"])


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
    if who == "MIA":
        pose.setdefault("braid_swing", .10*math.sin(2.8*height/HEIGHT[who] + 8*pose.get("lean", 0) + 2*pose.get("motion_yaw", 0)))
    pose["head_overlay"] = lambda context: head_details(context, who, pose)
    ch = CAST[who]
    if who == "MOM" and pose.get("helmet"):
        ch = I.Ch("MOM", "32a99c")
    rig = I.draw_char(c, ch, x, floor, height, pose, .2)
    import motionqa
    motionqa.actor(c, who, rig, pose, height)
    return rig


def test_sheet():
    sheet = Image.new("RGB", (1600, 2210), "#211d2b")
    labels = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 21)
    for row, who in enumerate(CAST):
        for col, angle in enumerate((0., -.64, 1.57, math.pi)):
            sf = I.surf(384, 270)
            c = cairo.Context(sf)
            K.gradient(c, 0, 0, 384, 270, "eacfe8", "a995b9")
            K.box(c, 0, 239, 384, 31, "c9abc8", 0)
            c.translate(192, 237)
            scale = 207 / HEIGHT[who]
            if col == 2:
                c.translate(0, 168 if who == "LEO" else 290)
                c.scale(2.15, 2.15)
            pose = (A.merge(relaxed(emo="smile"), reach={"l": (-.23,-.14), "r": (.23,-.14)})
                    if who == "LEO" else A.talk(.1))
            draw(c, who, 0, 0, A.merge(pose, motion_yaw=angle, emo="smile"),
                 scale, mode="sit" if who == "LEO" else "stand")
            x, y = 12 + col*397, 10 + row*314
            sheet.paste(I.to_pil(sf).convert("RGB"), (x, y))
            labels.text((x+5, y+274), f"{who}  ·  {('Front', 'Three-quarter', 'Side close-up', 'Back')[col]}", font=font)
    sheet.save(HERE / "out/v2/cast_facings.jpg", quality=94)


if __name__ == "__main__":
    test_sheet()
