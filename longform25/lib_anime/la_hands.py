"""THE hand of our people (owner 2026-12-28): a plain round ball. Never draw fingers, nails, thumbs or knuckles: they always came out wrong.
    ball(c, x, y, r, "BEN" | hex colour)            grasp(c, who, rig, "l"|"r")  the round hand again, in FRONT of the thing it holds
"""
import math
import cairo
import ifnlib as I
import la_cast as K
SKIN = dict(BEN="f8d0aa", LBEN="f8d0aa", OMAR="b07450")


def _col(skin):
    return K.C(SKIN.get(skin) or (K.CAST[skin]["skin"] if skin in K.CAST else skin))


def ball(c, x, y, r, skin="BEN", lw=None):
    k = _col(skin)
    g = cairo.RadialGradient(x - r * .3, y - r * .35, r * .1, x, y, r * 1.05)
    g.add_color_stop_rgb(0, *I.mix(k, (1, 1, 1), .14)); g.add_color_stop_rgb(.55, *k); g.add_color_stop_rgb(1, *I.dark(k, .17))
    c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*I.mix(I.dark(k, .52), (.25, .1, .1), .25)); c.set_line_width(lw or max(1.1, r * .045)); c.stroke(); c.restore()


def grasp(c, who, r, lab, k=1.):
    x, y = r["hands"][lab][:2]
    ball(c, x, y, .0345 * r["h"] * (.92 if who in ("BEN", "LBEN") else K.hand_size(who)) * k, who)
