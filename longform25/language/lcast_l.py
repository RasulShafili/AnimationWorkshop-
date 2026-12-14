"""Language cast on the closed IFNation rig. Extends the Luck cast in place so the
asset library's interact.py (which imports luck.lcast) sees the same characters."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
for p in (str(ROOT.parent), str(ROOT / "luck"), str(ROOT / "ifn")):
    if p not in sys.path:
        sys.path.append(p)

import longform25.luck.lcast as LC   # same module assetlib.interact imports
sys.modules["lcast"] = LC  # lsets does `from lcast import ...` -> same module
A, I, K, person_shadow = LC.A, LC.I, LC.K, LC.person_shadow
from sets_kit import box, oval, poly, line, label

PPM = 365 / 1.45                 # px per metre (kid 1.45 m = 365 px)

NEW_H = dict(BEN=365, MIA=292, LEO=368, AMELIE=360, MOM=423, DAD=473, ELENI=405, TANAKA=418,
             KENJI=250, MARCO=462, GIULIA=425, REPORTER=440, DUBOIS=430, NURSE=430, FARMER=455,
             FRIEND=350, MINISTER=465, GIRL=255, BABY=170, DELIVERY=460, SCIENTIST=450, OLDMAN=430, WAITER=455)
NEW_CAST = {
    "MIA": I.Ch("MIA", "efc33d", hair="braids", hair_col="9a6a3c"),
    "LEO": I.Ch("LEO", "4f9a4c", hair="cap", hair_col="e2733a"),
    "AMELIE": I.Ch("AMELIE", "b59ad9", hair="long", hair_col="d9b06a"),
    "ELENI": I.Ch("ELENI", "38323a", hair="bun", hair_col="d8d3d0"),
    "TANAKA": I.Ch("TANAKA", "d9737f", hair="bun", hair_col="7a5440"),
    "KENJI": I.Ch("KENJI", "c94b46", hair="cap", hair_col="3f6fb2"),
    "MARCO": I.Ch("MARCO", "3e5179"),
    "GIULIA": I.Ch("GIULIA", "c4464e", hair="long", hair_col="6b3c2c"),
    "REPORTER": I.Ch("REPORTER", "c73b32", hair="bun", hair_col="e2c070"),
    "DUBOIS": I.Ch("DUBOIS", "8b5c86", hair="bun", hair_col="a8a3a6"),
    "NURSE": I.Ch("NURSE", "6db8b0"),
    "FARMER": I.Ch("FARMER", "b5663b"),
    "FRIEND": I.Ch("FRIEND", "e48d6f", hair="buns", hair_col="5b3a2a"),
    "MINISTER": I.Ch("MINISTER", "34343d"),
    "GIRL": I.Ch("GIRL", "e98fb0", hair="braids", hair_col="d9b36b"),
    "BABY": I.Ch("BABY", "2879dc"),
    "DELIVERY": I.Ch("DELIVERY", "c98a43", hair="cap", hair_col="8d5a2b"),
    "SCIENTIST": I.Ch("SCIENTIST", "eeeae6", hair="bun", hair_col="9b9597"),
    "OLDMAN": I.Ch("OLDMAN", "8a6d4f", hair="beanie", hair_col="c94b46"),
    "WAITER": I.Ch("WAITER", "f4f1ea"),
}
LC.HEIGHT.update(NEW_H)
LC.CAST.update(NEW_CAST)
HEIGHT, CAST = LC.HEIGHT, LC.CAST
TAILORED = {"MOM", "DAD", "MARCO", "REPORTER", "MINISTER", "DUBOIS"}

_luck_details = LC.head_details


def head_details(c, who, yaw):
    s = math.sin(yaw)
    if who == "AMELIE":          # pink hair clip above the near temple + short bob fringe
        c.move_to(-.98, -.25)
        c.curve_to(-1.02, -.95, -.40, -1.16, .10, -1.10)
        c.curve_to(.62, -1.05, .98, -.78, .98, -.25)
        c.curve_to(.80, -.62, .30, -.74, -.05, -.70)
        c.curve_to(-.45, -.66, -.80, -.55, -.98, -.25)
        c.close_path()
        I.fill_line(c, I.C("d9b06a"), .035)
        I.rrect(c, .30 + .25 * s, -.93, .38, .14, .06)
        I.fill_line(c, I.C("f07aa8"), .03)
    elif who == "ELENI":         # black head scarf over the grey bun
        c.move_to(-1.05, -.10)
        c.curve_to(-1.12, -1.05, 1.12, -1.05, 1.05, -.10)
        c.curve_to(.85, -.55, -.85, -.55, -1.05, -.10)
        c.close_path()
        I.fill_line(c, I.C("2b262c"), .035)
    elif who == "DUBOIS":        # thin round glasses
        LC.glasses(c, yaw)
    elif who == "SCIENTIST":
        LC.glasses(c, yaw)
    else:
        _luck_details(c, who, yaw)


LC.head_details = head_details


def tailored(c, who, ch, p):
    if who in ("MOM", "DAD"):
        LC.tailored_top(c, who, ch, p)


def draw(c, who, x, floor, pose, scale=1, shadow=True):
    h = HEIGHT[who] * scale
    p = dict(pose)
    yaw = p.get("face_yaw", p.get("motion_yaw", 0))
    ch = CAST[who]
    def overlay(ctx):
        tailored(ctx, who, ch, p)
        head_details(ctx, who, yaw)
    p["head_overlay"] = overlay
    if shadow:
        person_shadow(c, x, floor, h * .28)
    c.push_group()
    rig = I.draw_char(c, ch, x, floor, h, p, .24)
    c.pop_group_to_source()
    c.paint()
    return rig
