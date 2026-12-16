"""Hidden-strength cast (copied from nevermiss nm_cast). Never-Miss cast on the closed IFNation rig. Extends the Luck cast in place (like language/lcast_l.py) so
assetlib.interact sees the same characters. Teens are 17 → adult-ish heights (owner 2026-12-15), Rosie 14 a bit shorter.
Hoodie colours reserved for the whole film: BEN blue (house hero), ROSIE pink, OMAR green, MAYA teal, TOMMY orange.
Mom is mauve (not teal, so she never reads as Maya)."""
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
from sets_kit import box, oval, poly, line, label

PPM = 365 / 1.45                       # px per metre (same world scale as every film)
M = lambda m: round(m * PPM)

NEW_H = dict(BEN=M(1.76), ROSIE=M(1.58), OMAR=M(1.79), MAYA=M(1.66), TYLER=M(1.86), MOM=M(1.68), DAD=M(1.85),
             KANE=M(1.84), COACH=M(1.80), ANCHOR=M(1.75), TMOM=M(1.66), GUARD=M(1.86), KID=M(1.70))
NEW_CAST = {
    "BEN": I.Ch("BEN", "2879dc", hair="curly", hair_col="583727"),
    "ROSIE": I.Ch("ROSIE", "ee7fb0", hair="buns", hair_col="4a2c22"),
    "OMAR": I.Ch("OMAR", "3f9a55", head="3a2a24"),
    "MAYA": I.Ch("MAYA", "2fb3a6", hair="long", hair_col="9a5a32"),
    "TYLER": I.Ch("TYLER", "c23a3a"),
    "MOM": I.Ch("MOM", "a8668c", hair="bun", hair_col="855338"),
    "DAD": I.Ch("DAD", "77747d"),
    "KANE": I.Ch("KANE", "24252b", pants="1d1e23", shoes="111114"),
    "COACH": I.Ch("COACH", "5a6270", hair="cap", hair_col="22314f"),
    "ANCHOR": I.Ch("ANCHOR", "6a3d5c", hair="long", hair_col="2b1e18"),
    "TMOM": I.Ch("TMOM", "9c7b6a", hair="long", hair_col="3a2a22", head="3a2a24"),
    "GUARD": I.Ch("GUARD", "2a2c33", pants="24262c", shoes="111114"),
    "KID": I.Ch("KID", "9a8f84"),
}
LC.HEIGHT.update(NEW_H)
LC.CAST.update(NEW_CAST)
HEIGHT, CAST = LC.HEIGHT, LC.CAST
TAILORED = {"MOM", "DAD"}

_luck_details = LC.head_details


def slick_hair(c, col):
    """Short swept hair (Dad's shape) in any colour."""
    c.move_to(-.97, -.31)
    c.curve_to(-1.02, -.64, -.90, -1.02, -.48, -1.02)
    c.curve_to(-.06, -1.10, .75, -1.02, .91, -.77)
    c.line_to(.99, -.37)
    c.line_to(.64, -.65)
    c.line_to(-.39, -.74)
    c.line_to(-.62, -.53)
    c.close_path()
    I.fill_line(c, I.C(col), .035)


def headband(c, yaw, col="f4f4ef", stripe="3f9a55"):
    """Sweatband across the forehead (Omar = the player who practises)."""
    s = math.sin(yaw)
    c.move_to(-.97, -.42)
    c.curve_to(-.55, -.62 + .03 * s, .55, -.62 - .03 * s, .97, -.42)
    c.line_to(.93, -.24)
    c.curve_to(.55, -.44, -.55, -.44, -.93, -.24)
    c.close_path()
    I.fill_line(c, I.C(col), .03)
    c.move_to(-.95, -.33); c.curve_to(-.55, -.53, .55, -.53, .95, -.33)
    c.set_source_rgb(*I.C(stripe)); c.set_line_width(.05); c.stroke()


def head_details(c, who, yaw):
    if who == "OMAR":
        headband(c, yaw)
    elif who == "MAYA":             # teal scrunchie + small fringe so the long hair reads as a ponytail girl
        c.move_to(-.98, -.25)
        c.curve_to(-1.02, -.95, -.40, -1.16, .10, -1.10)
        c.curve_to(.62, -1.05, .98, -.78, .98, -.25)
        c.curve_to(.78, -.66, .30, -.80, -.05, -.74)
        c.curve_to(-.45, -.70, -.80, -.58, -.98, -.25)
        c.close_path()
        I.fill_line(c, I.C("9a5a32"), .035)
        I.rrect(c, -.70 - .2 * math.sin(yaw), -1.02, .30, .16, .07)
        I.fill_line(c, I.C("2fb3a6"), .03)
    elif who == "KANE":              # silver swept hair
        slick_hair(c, "c9ccd3")
    elif who == "GUARD":
        slick_hair(c, "1a1614")
    elif who == "TYLER":            # buzz cut = thin dark cap of stubble
        c.move_to(-.96, -.30); c.curve_to(-1.0, -1.08, 1.0, -1.08, .96, -.30)
        c.curve_to(.6, -.66, -.6, -.66, -.96, -.30); c.close_path()
        c.set_source_rgba(.23, .17, .13, .85); c.fill()
    elif who == "TEACHER":
        LC.glasses(c, yaw)
    else:
        _luck_details(c, who, yaw)


LC.head_details = head_details


def heart_shape(c, x, y, r, col="ff6fa8", edge="b83a72"):
    c.save(); c.translate(x, y); c.rotate(-.18)
    c.move_to(0, r * .9)
    c.curve_to(-r * 1.3, -r * .1, -r * .7, -r * 1.1, 0, -r * .45)
    c.curve_to(r * .7, -r * 1.1, r * 1.3, -r * .1, 0, r * .9)
    c.close_path()
    I.fill_line(c, I.C(col), max(1., r * .12), I.C(edge))
    c.restore()


def sleeve_point(rig, h):
    if "patch" in rig:
        return rig["patch"]
    cx, cy = rig["collar"]
    hx, hy = rig["hands"]["l"]
    sx = cx - .10 * h if hx < cx else cx + .10 * h
    sy = cy + .04 * h
    return sx + .38 * (hx - sx), sy + .38 * (hy - sy)


def sleeve_heart(c, rig, h, kind):
    x, y = sleeve_point(rig, h)
    if kind == "hole":                                        # torn patch = ragged dark hole
        c.save(); c.translate(x, y); c.new_path()
        for i in range(11):
            a = i / 11 * math.tau
            rr = h * .024 * (1 + .25 * math.sin(5 * a))
            (c.move_to if i == 0 else c.line_to)(rr * math.cos(a), rr * math.sin(a))
        c.close_path(); I.fill_line(c, I.C("1b2a44"), 1.2, I.C("5f8fd0")); c.restore()
    else:
        heart_shape(c, x, y, h * (.03 if kind == "new" else .022))
        for j in range(3):                                    # crooked stitches
            a = j * 2.1 + .4
            line(c, ((x + h * .03 * math.cos(a), y + h * .03 * math.sin(a)),
                     (x + h * .036 * math.cos(a + .2), y + h * .036 * math.sin(a + .2))), "f7f2ea", 1.2)


def draw(c, who, x, floor, pose, scale=1, shadow=True, jersey=None, heart="patch"):
    """jersey='7' etc. draws a number on the chest (game kit)."""
    h = HEIGHT[who] * scale
    p = dict(pose)
    yaw = p.get("face_yaw", p.get("motion_yaw", 0))
    ch = CAST[who]
    coat = p.pop("coat", None)
    hood = p.pop("hood", False)
    if coat == "rain":                                        # Mom's yellow raincoat (disguise)
        ch = I.Ch(who, "f2c94c", hair=ch.hair, hair_col="583727")

    def overlay(ctx):
        if who in TAILORED:
            LC.tailored_top(ctx, who, ch, p)
        head_details(ctx, who, yaw)
    p["head_overlay"] = overlay
    if shadow:
        person_shadow(c, x, floor, h * .28)
    c.push_group()
    rig = I.draw_char(c, ch, x, floor, h, p, .24)
    c.pop_group_to_source()
    c.paint()
    if jersey:
        cx, cy = rig["collar"]
        label(c, jersey, cx, cy + .14 * h, int(.075 * h), "ffffff")
    if hood:                                                  # hood up: ring of hoodie fabric around the head, face open
        hx, hy, r = rig["head"]
        col = "f2c94c" if coat == "rain" else "2879dc"
        c.save()
        c.translate(hx,hy)
        c.rotate(-1.6*(1-hood))
        c.new_path(); c.arc(0, 0, r * 1.16, math.pi * .92, math.pi * 2.08)
        c.arc_negative(0, 0, r * (.93+.23*(1-hood)), math.pi * 2.0, math.pi * 1.0); c.close_path()
        I.fill_line(c, I.C(col), r * .05*hood, I.C("1f2a44")); c.restore()
    if who == "BEN" and heart and coat != "rain":
        # Match draw_char's local shoulder and elbow before restoring torso lean.
        cx, cy = rig["collar"]
        angle = p.get("lean", 0)
        turn = math.cos(p.get("motion_yaw", 0))
        sh = (-.112*h*turn*(.62+.38*abs(turn)), (.05-p.get("shrug", 0))*h)
        if "l" in p.get("reach", {}) and "motion_yaw" in p:
            hx, hy = rig["hands"]["l"]
            hand = I._rotate_at((hx-cx, hy-cy), (0, 0), -angle)
            f = math.sin(p["motion_yaw"])
            if hand[1] < sh[1] - .22*h:
                el = max((I._joint(sh, hand, .157*h, s) for s in (-1, 1)),
                         key=lambda e: abs(e[0]) - f*e[0]*.5)
            else:
                el = I._natural_elbow(sh, hand, h, f, -1)
        else:
            up = p.get("la", (-.05, 0))[0]
            el = sh[0]+.16*h*math.sin(up), sh[1]+.16*h*math.cos(up)
        rig["patch"] = I._rotate_at((cx+.45*sh[0]+.55*el[0], cy+.45*sh[1]+.55*el[1]), (cx, cy), angle)
        sleeve_heart(c, rig, h, heart)
    if who in ("KANE", "GUARD"):                               # white shirt V + tie (black suits)
        cx, cy = rig["collar"]
        poly(c, ((cx - .035 * h, cy - .005 * h), (cx + .035 * h, cy - .005 * h), (cx, cy + .09 * h)), "f2f2f2")
        poly(c, ((cx - .009 * h, cy + .01 * h), (cx + .009 * h, cy + .01 * h), (cx + .012 * h, cy + .075 * h), (cx, cy + .09 * h), (cx - .012 * h, cy + .075 * h)),
             "9a1c2a" if who == "KANE" else "1a1a1e")
        if who == "KANE":                                     # small silver K pin
            oval(c, cx + .07 * h, cy + .05 * h, .014 * h, .014 * h, "d7dae0")
            label(c, "K", cx + .07 * h, cy + .052 * h, int(.02 * h), "3a3d45")
    if who == "TYLER":                                        # letterman jacket: white sleeves' cuffs + T patch
        cx, cy = rig["collar"]
        label(c, "T", cx - .07 * h, cy + .08 * h, int(.06 * h), "f3efe3")
    if who == "COACH":                                        # whistle on a cord
        cx, cy = rig["collar"]
        line(c, ((cx - .05 * h, cy + .01 * h), (cx, cy + .09 * h), (cx + .05 * h, cy + .01 * h)), "f2f2f2", .006 * h)
        box(c, cx - .018 * h, cy + .085 * h, .04 * h, .022 * h, "c9ccd2", .008 * h)
    return rig
