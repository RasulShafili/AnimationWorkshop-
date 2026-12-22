"""No Look: festival (wide), from inside the crowd: backs of heads and lit phone screens, the small stage below, the church tower with the torn balloon."""
from nl_fest_parts import *
from nl_fest_parts import CR, Z


def _down(z):
    """the hill falls away from us to the flat ground round the stage (z = 34)"""
    return -.165 * (min(z, 34) - 6) if z > 6 else 0.


WID = HillCam(640, 2.75, 1150, g=_down)
ZS = 40.                                               # stage front


@view("nl_fest_wide", WID, dict(hero=(0, 4.2), left=(-1.6, 4.2), right=(1.6, 4.2)), floor=[R.box_floor(5, 3.4, 9)],
      framings=dict(stage=(1200, 720, 900), tower=(1640, 420, 1100), sky=(1300, 420, 1900), backs=(1200, 930, 1300)),
      info="from the crowd: backs, lit phones, stage, church tower, 40 balloons")
def wide(L, c, tod):
    """From the crowd down to the stage."""
    sky(L, tod, 760, seed=12, moon=(560, 200, 60), clouds=[(260, 560, 640, 170), (1080, 640, 480, 120), (2200, 520, 600, 180)])

    def back():
        town(c, 792, tod, seed=11, k=.85); treeline_px(c, 806, tod, seed=6, r=30)
    lit(L, back)
    y0 = WID.pt(0, 0, 34)[1]
    m = L.ctx["mid"]
    grad(m, -20, y0 - 70, W + 40, H - y0 + 90, "8abb60", "5f9a4c")
    g, p = -4.65, WID.pz(ZS)                                          # ---- the stage
    at_ = lambda x, h: WID.pt(x, h, ZS)
    a, b = at_(-8, 1.2), at_(8, 1.2)
    rect(m, a[0], a[1], b[0] - a[0], 1.3 * p, "6c4230")
    for i in range(17):
        line(m, (at_(-8 + i, 1.2), at_(-8 + i, 0)), "553324", 2)
    rect(m, a[0] - 6, a[1] - 5, b[0] - a[0] + 12, 9, "b9774c")
    for s in (-1, 1):
        for w in (-.35, .35):
            line(m, (at_(s * 7.4 + w, 1.2), at_(s * 7.4 + w, 8.4)), "8d94a6", 6)
        for i in range(10):
            line(m, (at_(s * 7.4 - .35 * (-1) ** i, 1.2 + .72 * i), at_(s * 7.4 + .35 * (-1) ** i, 1.2 + .72 * (i + 1))), "737b90", 3.5)
        x, y = at_(s * 6.0, 3.6); S.box(m, x - .7 * p, y, 1.4 * p, 2.4 * p, "35394c", 4, 2.5)
        for h in (.7, 1.8):
            oval(m, x, y + h * p, .42 * p, .42 * p, "4c5168", 2)
    for h in (7.7, 8.4):
        line(m, (at_(-7.8, h), at_(7.8, h)), "8d94a6", 6)
    for i in range(20):
        line(m, (at_(-7.8 + .78 * i, 7.7 if i % 2 else 8.4), at_(-7.8 + .78 * (i + 1), 8.4 if i % 2 else 7.7)), "737b90", 3)
    x, y = at_(0, 10.0)
    S.box(m, x - 5.2 * p, y - .3 * p, 10.4 * p, 1.7 * p, "f0a83c", 10, 3)

    def shine():
        label(m, "SKY FESTIVAL", x, y + .55 * p, 1.25 * p, "fff6dc")
        for i in range(27):
            u = x - 5.0 * p + 10.0 * p * i / 26
            for v in (y - .08 * p, y + 1.2 * p):
                oval(m, u, v, 2.6, 2.6, "fff6d0", 0, out=False)
        glow(m, x, y + .5 * p, 240, "ffc870", .45)
        for i, u in enumerate((-5.4, -2.7, 0, 2.7, 5.4)):
            q = at_(u, 7.5); S.box(m, q[0] - 9, q[1] - 6, 18, 15, "2f3446", 3, 1.5)
            col = ("ffe3a0", "ffb39a", "fff0c8", "9fe8dd", "ffe3a0")[i]; t0, t1 = at_(u * .55 - 1.5, 1.2), at_(u * .55 + 1.5, 1.2)
            m.save(); m.set_operator(cairo.OPERATOR_SCREEN); g_ = cairo.LinearGradient(0, q[1], 0, t0[1]); g_.add_color_stop_rgba(0, *I.C(col), .6); g_.add_color_stop_rgba(1, *I.C(col), .10)
            m.new_path(); m.move_to(q[0] - 6, q[1] + 8); m.line_to(q[0] + 6, q[1] + 8); m.line_to(*t1); m.line_to(*t0); m.close_path(); m.set_source(g_); m.fill(); m.restore()
        q = at_(0, 1.3); glow(m, q[0], q[1], 330, "ffd9a0", .5)
        mic_stand(m, *at_(0, 1.2), p)
    lit(L, shine)
    ground_strings(L, "strings", 20, [(-22, 22), (-8.6, 21), (8.6, 21), (22, 22)], tod, hm=6.8, sag=1.5, per=14, links=[(0, 1), (2, 3)])
    ground_strings(L, "near_strings", 8.5, [(-10.2, 9), (-4.4, 8.6), (4.4, 8.6), (10.2, 9)], tod, hm=5.0, sag=.7, per=10, seed=1, links=[(0, 1), (2, 3)])
    crane(L.front(WID.zy(30)), 10.6, 30, (5.0, 7.6, 30), tod)


Z.SEAS["nl_fest_wide"] = lambda: CR.Sea(WID, (3.7, 33.), seed=8, back=True, gap=.15, step=.56, focus=(8., 60.), dark=.25)
FLEET = [(150, 330, 15, 4), (420, 480, 9, 1), (790, 250, 17, 0), (980, 470, 8, 5), (1180, 180, 10, 2), (1330, 430, 7, 3), (2230, 300, 18, 6), (2060, 520, 8, 7), (2330, 590, 9, 8), (620, 590, 7, 9), (60, 600, 7, 3),
         (1010, 100, 6, 4), (330, 150, 7, 5), (1960, 130, 8, 9)]


@live("nl_fest_wide", "sky")
def balloons(c, t, o):
    fleet(c, t, FLEET, o["tod"], seed=1)


@live("nl_fest_wide", "under")
def tower(c, t, o):
    q = church(c, 1690, 860, 17.5, o["tod"], hm=39, clock=o.get("clock", (21, 8) if o["tod"] == "night" else (20, 10)))
    if o.get("torn", o["tod"] == "night"):
        b = caught(c, q["vane"][0] - 10, q["vane"][1] + 28, 16., t, o["tod"])
        if o.get("rosie", True):
            tiny_rosie(c, b["rim"], 1.15, t, o["tod"])


@live("nl_fest_wide", round(WID.zy(30)) + 1)
def lens(c, t, o):
    """crane camera: lens = angle, default at the sky; lens=1.35 = to the ground (red light off)"""
    a = o.get("lens", -.55); x, y = WID.pt(5.0, 7.6, 30); tv_camera(c, x, y, WID.pz(30) * 1.5, a, a < 1)
