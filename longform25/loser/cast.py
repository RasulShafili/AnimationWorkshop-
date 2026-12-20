"""Cast on the closed IFNation rig (ifnlib). HERO always wears the house blue; nobody else wears blue.
For the full rig with tailored extras (glasses, jerseys, coats) extend the luck cast like hidden/hd_cast.py."""
import ifnlib as I

PPM = 365 / 1.45                       # px per metre (same world scale as every film)
M = lambda m: round(m * PPM)

CAST = {                               # hair: None, "curly", "cap", "bun", "buns", "long"
    "HERO": I.Ch("HERO", "2879dc", hair="curly", hair_col="583727"),
    "FRIEND": I.Ch("FRIEND", "3fae6a", hair="cap", hair_col="2b1d14"),
}
HEIGHT = {"HERO": M(1.76), "FRIEND": M(1.74)}


def draw(c, who, x, floor, pose=None, t=0., scale=1.):
    """Draw at floor point (x, floor); returns the rig dict (head, hands, collar, ankles) for rigs[who]."""
    return I.draw_char(c, CAST[who], x, floor, HEIGHT[who] * scale, pose or {}, t)
