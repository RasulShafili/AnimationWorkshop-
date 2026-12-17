"""Heavy-house cast. Extends the Luck cast in place (like hidden/hd_cast.py) so assetlib.interact sees the same people.
Hoodie colours reserved for the whole film: BEN blue (house hero, nobody else wears blue), ROSIE pink, OMAR green,
MAYA teal. Adults in clothes (tailored tops): MOM mauve blouse, DAD grey sweater + three keys on a string,
GRANDPA brown cardigan + glasses, MR. PARK maroon bathrobe, DR. VOSS white lab coat, COACH grey tracksuit + whistle.
Skin: mixed — Omar, Voss, Coach and the anchor brown heads; the family light (house black ball).

Story props on the body: Rosie's buns (`buns=` "puff" | "flat" (pancakes at 1,000 G) | "wet" (after the shower) |
"tall" (c08)), Maya's camera (`cam=` "chest" on the lanyard | "hands" filming | "lap" pinned like an anvil | None),
Dad's keys (`keys=` 3..0 still on the string)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (str(ROOT.parent), str(ROOT / "luck"), str(ROOT / "ifn")):
    if p not in sys.path:
        sys.path.append(p)

import longform25.luck.lcast as LC
sys.modules["lcast"] = LC
A, I, K, person_shadow = LC.A, LC.I, LC.K, LC.person_shadow
import acting2 as A2                                        # noqa: F401  (re-exported for shots)
from sets_kit import box, oval, poly, line, label

PPM = 365 / 1.45                       # px per metre (same world scale as every film)
M = lambda m: round(m * PPM)

NEW_H = dict(BEN=M(1.76), ROSIE=M(1.58), OMAR=M(1.79), MAYA=M(1.66), MOM=M(1.68), DAD=M(1.88), GRANDPA=M(1.72),
             PARK=M(1.72), VOSS=M(1.70), COACH=M(1.80), ANCHOR=M(1.75))
NEW_CAST = {
    "BEN": I.Ch("BEN", "2879dc", hair="curly", hair_col="583727"),
    "ROSIE": I.Ch("ROSIE", "ee7fb0", hair="buns", hair_col="4a2c22"),
    "OMAR": I.Ch("OMAR", "3f9a55", head="3a2a24"),
    "MAYA": I.Ch("MAYA", "2fb3a6", hair="long", hair_col="9a5a32"),
    "MOM": I.Ch("MOM", "a8668c", hair="bun", hair_col="855338"),
    "DAD": I.Ch("DAD", "77747d"),
    "GRANDPA": I.Ch("GRANDPA", "8a6a4c", pants="4a4048"),
    "PARK": I.Ch("PARK", "8c3f55", pants="3c3440", shoes="6b4a3a"),
    "VOSS": I.Ch("VOSS", "eef0ee", hair="bun", hair_col="2b1e18", head="3a2a24"),
    "COACH": I.Ch("COACH", "8d9097", pants="5d6068", hair="cap", hair_col="22314f", head="3a2a24"),
    "ANCHOR": I.Ch("ANCHOR", "6a3d5c", hair="long", hair_col="2b1e18", head="3a2a24"),
}
LC.HEIGHT.update(NEW_H)
LC.CAST.update(NEW_CAST)
HEIGHT, CAST = LC.HEIGHT, LC.CAST
TAILORED = {"MOM": "MOM", "DAD": "DAD", "GRANDPA": "MOM", "VOSS": "MOM", "PARK": "DAD"}   # who → tailored_top style
_luck_details = LC.head_details


def slick_hair(c, col):
    c.move_to(-.97, -.31)
    c.curve_to(-1.02, -.64, -.90, -1.02, -.48, -1.02)
    c.curve_to(-.06, -1.10, .75, -1.02, .91, -.77)
    c.line_to(.99, -.37); c.line_to(.64, -.65); c.line_to(-.39, -.74); c.line_to(-.62, -.53)
    c.close_path()
    I.fill_line(c, I.C(col), .035)


def headband(c, yaw, col="f4f4ef", stripe="3f9a55"):
    s = math.sin(yaw)
    c.move_to(-.97, -.42)
    c.curve_to(-.55, -.62 + .03 * s, .55, -.62 - .03 * s, .97, -.42)
    c.line_to(.93, -.24)
    c.curve_to(.55, -.44, -.55, -.44, -.93, -.24)
    c.close_path()
    I.fill_line(c, I.C(col), .03)
    c.move_to(-.95, -.33); c.curve_to(-.55, -.53, .55, -.53, .95, -.33)
    c.set_source_rgb(*I.C(stripe)); c.set_line_width(.05); c.stroke()


def rosie_buns(c, yaw, kind):
    """Drawn on the head (unit radius). puff = ifnlib default (not drawn here)."""
    col, edge = I.C("4a2c22"), I.C("2e1a14")
    s = math.sin(yaw) * .12
    # front hair cap (same as ifnlib bun/buns front)
    c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.1, math.pi * 1.9); c.arc_negative(0, .05, .9, math.pi * 1.85, math.pi * 1.15)
    c.close_path(); I.fill_line(c, col, .03, edge)
    if kind == "flat":                                   # pancakes: wide, thin, drooping over the sides
        for sd in (-1, 1):
            c.save(); c.translate(sd * .48 + s, -.97); c.rotate(sd * .30)
            I.ell(c, 0, 0, .44, .075); I.fill_line(c, col, .03, edge)
            line(c, ((-.32, -.005), (.32, -.005)), "6a4234", .022)
            c.restore()
    elif kind == "tall" or (isinstance(kind, tuple) and kind[0] == "tall"):   # c08: buns stand UP on their own, springy
        st = kind[1] if isinstance(kind, tuple) else 1.
        for sd in (-1, 1):                              # rooted IN the head (base inside the circle): no gap (round 4)
            hgt = .25 + .25 * st                         # half-length; st springs ~.65..1.35
            wid = .38 * (1.15 - .15 * st)
            c.save(); c.translate(sd * .50 + s, -.66); c.rotate(sd * (.20 + .06 * (1 - st)))
            I.ell(c, 0, .06 - hgt, wid, hgt); I.fill_line(c, col, .03, edge)
            line(c, ((-.10, .06 - hgt * 1.3), (.08, .06 - hgt * 1.55)), "6a4234", .025)
            line(c, ((-.12, .06 - hgt * .75), (.1, .06 - hgt * .95)), "6a4234", .022)
            c.restore()
        c.new_path(); c.arc(0, 0, 1.0, math.pi * 1.1, math.pi * 1.9); c.arc_negative(0, .05, .9, math.pi * 1.85, math.pi * 1.15)
        c.close_path(); I.fill_line(c, col, .03, edge)    # cap over the bun roots


def maya_hair(c, yaw):
    c.move_to(-.98, -.25)
    c.curve_to(-1.02, -.95, -.40, -1.16, .10, -1.10)
    c.curve_to(.62, -1.05, .98, -.78, .98, -.25)
    c.curve_to(.78, -.66, .30, -.80, -.05, -.74)
    c.curve_to(-.45, -.70, -.80, -.58, -.98, -.25)
    c.close_path()
    I.fill_line(c, I.C("9a5a32"), .035)
    I.rrect(c, -.70 - .2 * math.sin(yaw), -1.02, .30, .16, .07)
    I.fill_line(c, I.C("2fb3a6"), .03)


def grandpa_hair(c, yaw):
    s = math.sin(yaw)
    for sd in (-1, 1):                                   # white side tufts, bald top (back side only when turned)
        if s * sd > .3:
            continue
        for j in range(4):
            I.ell(c, sd * (.90 - .02 * j) + .06 * s, -.42 + j * .13, .13, .10)
            I.fill_line(c, I.C("ecebe6"), .02, I.C("b8b4aa"))


def park_hair(c, yaw):
    slick_hair(c, "a7a8ae")


def head_details(c, who, yaw, extra=None):
    extra = extra or {}
    if who == "OMAR":
        headband(c, yaw)
    elif who == "MAYA":
        maya_hair(c, yaw)
    elif who == "ROSIE":
        b = extra.get("buns")
        if b in ("flat", "tall") or (isinstance(b, tuple) and b[0] == "tall"):
            rosie_buns(c, yaw, extra["buns"])
    elif who == "GRANDPA":
        grandpa_hair(c, yaw)
        LC.glasses(c, yaw)
    elif who == "PARK":
        park_hair(c, yaw)
    elif who == "DAD":
        _luck_details(c, "DAD", yaw)
    elif who == "COACH":
        pass
    else:
        _luck_details(c, who, yaw)


LC.head_details = head_details


# ------------------------------------------------------------------ worn props
def keys_string(c, rig, h, n=3, f=0.):
    cx, cy = rig["collar"]
    lo = cy + .12 * h
    line(c, ((cx - .045 * h, cy + .005 * h), (cx + f * .01 * h, lo), (cx + .045 * h, cy + .005 * h)), "d9d3c4", .004 * h)
    for j in range(n):
        kx = cx + f * .01 * h + (j - (n - 1) / 2) * .016 * h
        c.save(); c.translate(kx, lo); c.rotate((j - 1) * .25)
        oval(c, 0, .006 * h, .0075 * h, .0075 * h, ("d8b25a", "c9ccd3", "b07a4a")[j])
        box(c, -.0022 * h, .012 * h, .0045 * h, .028 * h, ("d8b25a", "c9ccd3", "b07a4a")[j], 1)
        box(c, -.0022 * h, .030 * h, .009 * h, .004 * h, ("d8b25a", "c9ccd3", "b07a4a")[j], 1)
        c.restore()


def camera_body(c, x, y, s, rot=0.):
    """Maya's small black camera, centred at (x, y); s = width px."""
    c.save(); c.translate(x, y); c.rotate(rot)
    box(c, -.5 * s, -.33 * s, s, .66 * s, "2b2a31", .1 * s)
    box(c, -.40 * s, -.44 * s, .26 * s, .14 * s, "3a3942", .04 * s)
    oval(c, .05 * s, 0, .25 * s, .25 * s, "4a4955"); oval(c, .05 * s, 0, .17 * s, .17 * s, "1a1a22")
    oval(c, .0, -.05 * s, .05 * s, .05 * s, "8fb6d8")
    oval(c, .36 * s, -.22 * s, .04 * s, .04 * s, "e23b3b")
    c.restore()


def maya_camera(c, rig, h, mode, f=0.):
    cx, cy = rig["collar"]
    s = .085 * h
    if mode == "chest":
        x, y = cx + f * .012 * h, cy + .15 * h
        line(c, ((cx - .05 * h, cy + .004 * h), (x - .3 * s, y - .25 * s)), "2b2a31", .005 * h)
        line(c, ((cx + .05 * h, cy + .004 * h), (x + .3 * s, y - .25 * s)), "2b2a31", .005 * h)
        camera_body(c, x, y, s)
    elif mode in ("hands", "lap"):
        (lx, ly), (rx, ry) = rig["hands"]["l"], rig["hands"]["r"]
        x, y = (lx + rx) / 2, (ly + ry) / 2 - (.02 * h if mode == "hands" else .035 * h)
        line(c, ((cx - .05 * h, cy + .004 * h), (x - .3 * s, y)), "2b2a31", .005 * h)
        line(c, ((cx + .05 * h, cy + .004 * h), (x + .3 * s, y)), "2b2a31", .005 * h)
        camera_body(c, x, y, s * (1.5 if mode == "lap" else 1.))
        rig["camera"] = (x, y)


def robe(c, rig, h, f=0.):
    """Mr. Park's bathrobe: wide lapels + belt over the tailored top."""
    cx, cy = rig["collar"]
    col, dk = "8c3f55", "6b2d40"
    for sd in (-1, 1):
        poly(c, ((cx + sd * .055 * h, cy), (cx + sd * .015 * h + f * .01 * h, cy + .16 * h),
                 (cx + sd * .03 * h + f * .01 * h, cy + .17 * h), (cx + sd * .075 * h, cy + .02 * h)), dk)
    box(c, cx - .095 * h + f * .01 * h, cy + .19 * h, .19 * h, .022 * h, dk, .008 * h)
    line(c, ((cx + .02 * h, cy + .21 * h), (cx + .035 * h, cy + .27 * h)), dk, .01 * h)


def whistle(c, rig, h):
    cx, cy = rig["collar"]
    line(c, ((cx - .05 * h, cy + .01 * h), (cx, cy + .09 * h), (cx + .05 * h, cy + .01 * h)), "f2f2f2", .006 * h)
    box(c, cx - .018 * h, cy + .085 * h, .04 * h, .022 * h, "c9ccd2", .008 * h)


def coach_stripes(c, rig, h):
    cx, cy = rig["collar"]
    for sd in (-1, 1):
        line(c, ((cx + sd * .075 * h, cy + .03 * h), (cx + sd * .085 * h, cy + .24 * h)), "f3f3f3", .006 * h)


def coat_pocket(c, rig, h, f=0.):
    """Voss: lab-coat breast pocket with two pens + name badge."""
    cx, cy = rig["collar"]
    x = cx + (.05 + .01 * f) * h
    box(c, x - .025 * h, cy + .07 * h, .05 * h, .045 * h, "dfe3e0", .004 * h)
    for j, col in enumerate(("2f6fc4", "c63c3c")):
        box(c, x - .015 * h + j * .015 * h, cy + .05 * h, .007 * h, .03 * h, col, .002 * h)
    box(c, cx - (.085 - .01 * f) * h, cy + .07 * h, .05 * h, .022 * h, "f6f2e6", .003 * h)
    line(c, ((cx - (.08 - .01 * f) * h, cy + .081 * h), (cx - (.045 - .01 * f) * h, cy + .081 * h)), "6a7a8a", .003 * h)


# ------------------------------------------------------------------ draw
def draw(c, who, x, floor, pose, scale=1, shadow=True, buns="puff", cam="chest", keys=3, headk=None):
    """Draw at floor point (x, floor); returns the rig (head, hands, collar …)."""
    h = HEIGHT[who] * scale
    p = dict(pose)
    yaw = p.get("face_yaw", p.get("motion_yaw", 0))
    f = math.sin(yaw) if "motion_yaw" in p else p.get("face", 0.)
    ch = CAST[who]
    if headk:
        p["headk"] = headk
    if who == "ROSIE" and buns != "puff":
        ch = I.Ch("ROSIE", "ee7fb0", hair="long" if buns == "wet" else None, hair_col="4a2c22")

    def overlay(ctx):
        if who in TAILORED:
            LC.tailored_top(ctx, TAILORED[who], ch, p)
        head_details(ctx, who, yaw, {"buns": buns})
        if who == "ROSIE" and buns == "wet":                   # wet hair: flat cap, a towel-pink tie in the hand
            ctx.new_path(); ctx.arc(0, 0, 1.0, math.pi * 1.05, math.pi * 1.95)
            ctx.arc_negative(0, .12, .88, math.pi * 1.9, math.pi * 1.1); ctx.close_path()
            I.fill_line(ctx, I.C("4a2c22"), .03, I.C("2e1a14"))
    p["head_overlay"] = overlay
    if shadow:
        person_shadow(c, x, floor, h * .28)
    c.push_group()
    rig = I.draw_char(c, ch, x, floor, h, p, .24)
    c.pop_group_to_source()
    c.paint()
    if who == "DAD" and keys:
        keys_string(c, rig, h, keys, f)
    elif who == "MAYA" and cam:
        maya_camera(c, rig, h, cam, f)
    elif who == "PARK":
        robe(c, rig, h, f)
    elif who == "COACH":
        coach_stripes(c, rig, h)
        whistle(c, rig, h)
    elif who == "VOSS":
        coat_pocket(c, rig, h, f)
    rig["h"] = h
    return rig


def sample_sheet(path):
    """All cast members large, front / turned right / turned left (glasses + accessories check)."""
    import cairo
    names = list(NEW_CAST)
    W, Hh = 300 * len(names), 1500
    sf = I.surf(W, Hh)
    c = cairo.Context(sf)
    c.set_source_rgb(.95, .94, .91); c.paint()
    for i, who in enumerate(names):
        for j, d in enumerate((0, 1, -1)):
            x, fl = 150 + 300 * i, 480 + 500 * j
            pose = A.merge(A.talk(.3, d or 1, .3), motion_yaw=.0 if d == 0 else .9 * d, look=(.6 * d, 0))
            kw = {}
            if who == "ROSIE":
                kw["buns"] = ("puff", "flat", "tall")[j]
            draw(c, who, x, fl, pose, scale=380 / HEIGHT[who], **kw)
            label(c, who + (" " + kw.get("buns", "") if kw else ""), x, fl + 20, 22, "333333")
    I.to_pil(sf).convert("RGB").resize((1600, round(1600 * Hh / W))).save(path, quality=88)


if __name__ == "__main__":
    out = HERE / "out" / "cast_sheet.jpg"
    sample_sheet(out)
    print(out)
