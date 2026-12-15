"""Never-Miss cast on the closed IFNation rig. Extends the Luck cast in place (like language/lcast_l.py) so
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

NEW_H = dict(BEN=M(1.76), ROSIE=M(1.58), OMAR=M(1.79), MAYA=M(1.66), TOMMY=M(1.82), MOM=M(1.68), DAD=M(1.85),
             CRANE=M(1.80), COACH=M(1.80), ORTIZ=M(1.72), TMOM=M(1.66), SCOUT=M(1.78), TEACHER=M(1.70),
             KID=M(1.70), HOST=M(1.78))
NEW_CAST = {
    "BEN": I.Ch("BEN", "2879dc", hair="curly", hair_col="583727"),
    "ROSIE": I.Ch("ROSIE", "ee7fb0", hair="buns", hair_col="4a2c22"),
    "OMAR": I.Ch("OMAR", "3f9a55", head="3a2a24"),
    "MAYA": I.Ch("MAYA", "2fb3a6", hair="long", hair_col="9a5a32"),
    "TOMMY": I.Ch("TOMMY", "e8792e"),
    "MOM": I.Ch("MOM", "a8668c", hair="bun", hair_col="855338"),
    "DAD": I.Ch("DAD", "77747d"),
    "CRANE": I.Ch("CRANE", "f3f1ec", pants="ecebe6", shoes="e8b84a"),
    "COACH": I.Ch("COACH", "c0453b", hair="cap", hair_col="22314f"),
    "ORTIZ": I.Ch("ORTIZ", "b88a5e", head="3a2a24"),
    "TMOM": I.Ch("TMOM", "9c7b6a", hair="long", hair_col="3a2a22", head="3a2a24"),
    "SCOUT": I.Ch("SCOUT", "5d6673", hair="cap", hair_col="b23a3a"),
    "TEACHER": I.Ch("TEACHER", "8b7a5c", hair="bun", hair_col="a8a3a6"),
    "KID": I.Ch("KID", "9a8f84"),
    "HOST": I.Ch("HOST", "c99337"),
}
LC.HEIGHT.update(NEW_H)
LC.CAST.update(NEW_CAST)
HEIGHT, CAST = LC.HEIGHT, LC.CAST
TAILORED = {"MOM", "DAD", "CRANE"}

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
    elif who == "CRANE":
        slick_hair(c, "d9d4c8")
    elif who == "TOMMY":            # buzz cut = thin dark cap of stubble
        c.move_to(-.96, -.30); c.curve_to(-1.0, -1.08, 1.0, -1.08, .96, -.30)
        c.curve_to(.6, -.66, -.6, -.66, -.96, -.30); c.close_path()
        c.set_source_rgba(.23, .17, .13, .85); c.fill()
    elif who == "TEACHER":
        LC.glasses(c, yaw)
    elif who == "ORTIZ":
        slick_hair(c, "2b211c")
    else:
        _luck_details(c, who, yaw)


LC.head_details = head_details


def draw(c, who, x, floor, pose, scale=1, shadow=True, jersey=None):
    """jersey='7' etc. draws a number on the chest (game kit)."""
    h = HEIGHT[who] * scale
    p = dict(pose)
    yaw = p.get("face_yaw", p.get("motion_yaw", 0))
    ch = CAST[who]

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
    if who == "COACH":                                        # whistle on a cord
        cx, cy = rig["collar"]
        line(c, ((cx - .05 * h, cy + .01 * h), (cx, cy + .09 * h), (cx + .05 * h, cy + .01 * h)), "f2f2f2", .006 * h)
        box(c, cx - .018 * h, cy + .085 * h, .04 * h, .022 * h, "c9ccd2", .008 * h)
    return rig
