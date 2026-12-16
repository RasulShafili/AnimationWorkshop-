"""Wall shelf (pine plank on two steel brackets) that sags under heavy gravity. Side elevation, units mm.
Anchor: floor point under the shelf centre. state: sag 0..1 (plank bends, brackets pull out of the wall,
items slide to the middle), length (m, default 1.2), mount_h (plank top, m, default 1.45), items True/False."""
from math import atan2, cos, sin
from ..core import _save, _box, _grad, _line, _shape, _oval
from .kitchen_counter import _local

meta = dict(name="sagging_shelf", size_m=(1.2, .45), depth_m=.25, views=("side",),
            contacts={"plank_top": (0, 1.45), "brackets": ((-.42, 1.45), (.42, 1.45))},
            animatable={"sag": (0, 1), "length": "metres", "items": (False, True)})


def _curve(L, sag):
    """Plank top line y(u) relative to the mount, u in -L/2..L/2."""
    d = 170*sag

    def y(u):
        t = u/(L/2)
        return d*(1-t*t)
    return y


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = state or {}
    sag = max(0., min(1., float(st.get("sag", 0))))
    L = 1000*float(st.get("length", 1.2))
    top = -1000*float(st.get("mount_h", 1.45))
    y = _curve(L, sag)
    with _local(c, x, ground_y, px_per_m, facing):
        # wall plugs pulled out + crumbs when sag is big
        bx = L*.35
        for s in (-1, 1):
            bxx = s*bx
            pull = 30*max(0, sag-.5)/.5
            # bracket: wall plate + arm, rotated with the plank slope
            yy = top+y(bxx)
            slope = atan2(y(bxx+5)-y(bxx-5), 10)
            with _save(c):
                c.translate(bxx, yy)
                c.rotate(slope*.6)
                _box(c, -12, 0, 24, 230, 4, _grad(0, 230, "8a93a3", "596274"), "3f4656", 3)
                _line(c, [(0, 20), (0, 215)], "c9d0da", 3)
                for sy in (60, 170):
                    _oval(c, 0, sy+pull*(.5 if sy > 100 else 1), 7, 7, _grad(sy-7, sy+7, "e8ecf0", "7d8594"), "3f4656", 2)
            if pull > 1:
                for k in range(4):
                    _oval(c, bxx+(k-1.5)*9, yy+250+k*12, 4, 3, "d8cfc2")
                _oval(c, bxx, yy+60, 12, 9, "6e675e")
        # plank (bent): top line then thickness
        n = 24
        pts_top = [(-L/2+L*i/n, top+y(-L/2+L*i/n)) for i in range(n+1)]
        pts_bot = [(u, v+38) for u, v in reversed(pts_top)]
        _shape(c, pts_top+pts_bot, _grad(top, top+220, "f2c58b", "d59a5c", "b47640"), "8a5530", 4)
        _line(c, [(u, v+6) for u, v in pts_top], "ffe2b388", 5)
        for i in range(1, 5):
            gx = -L/2+L*i/5
            _line(c, [(gx-40, top+y(gx-40)+16), (gx+60, top+y(gx+60)+22)], "b4764066", 3)
        if sag > .55:                                     # splinter crack at the centre
            k = (sag-.55)/.45
            _line(c, [(-30, top+y(-30)+38), (-8, top+y(0)+38-18*k), (6, top+y(0)+38-8*k), (28, top+y(28)+38-22*k)],
                  "5a341c", 4)
        if not st.get("items", True):
            return
        # items slide toward the middle with sag
        def place(u0, w):
            u = u0*(1-.45*sag)
            return u, top+y(u), atan2(y(u+w/2)-y(u-w/2), w)
        # books
        u, v, a = place(-L*.36, 220)
        with _save(c):
            c.translate(u, v)
            c.rotate(a)
            for i, (bw, bh, col, dk) in enumerate(((40, 240, "d65c4d", "a63f34"), (34, 210, "4f8fd0", "336aa3"),
                                                   (46, 250, "f0b04a", "c48428"), (30, 200, "6db07a", "4b8758"))):
                bxp = -90+sum((40, 34, 46, 30)[:i])+i*3
                _box(c, bxp, -bh, bw, bh, 4, _grad(-bh, 0, col, dk), dk, 2.5)
                _line(c, [(bxp+6, -bh+30), (bxp+bw-6, -bh+30)], "ffffff88", 3)
                _line(c, [(bxp+6, -40), (bxp+bw-6, -40)], "ffffff88", 3)
        # jar
        u, v, a = place(-L*.06, 120)
        with _save(c):
            c.translate(u, v)
            c.rotate(a)
            _box(c, -55, -150, 110, 150, 18, _grad(-150, 0, "e8f6ff", "a9cde0"), "6f97ad", 3)
            _box(c, -58, -172, 116, 30, 6, _grad(-172, -142, "e05a4a", "a53e33"), "7f2e26", 3)
            for i in range(5):
                _oval(c, -30+i*15, -40-(i % 2)*30, 14, 14, "f29b38", "c46f1e", 2)
        # plant pot
        u, v, a = place(L*.2, 140)
        with _save(c):
            c.translate(u, v)
            c.rotate(a)
            _shape(c, [(-60, -130), (60, -130), (45, 0), (-45, 0)], _grad(-130, 0, "e98b5b", "bf5f37"), "8f4226", 3)
            _box(c, -66, -142, 132, 22, 5, "e98b5b", "8f4226", 3)
            for lx, ly, rot in ((-40, -230, -.6), (0, -260, 0), (40, -225, .6), (-15, -200, -.2), (20, -205, .3)):
                with _save(c):
                    c.translate(lx*.6, -140)
                    c.rotate(rot)
                    _shape(c, [(0, 0), (-22, (ly+140)*.5), (0, ly+140), (22, (ly+140)*.5)], _grad(ly+140, 0, "8fd16b", "4f9a45"),
                           "3f7a3a", 2.5)
        # photo frame
        u, v, a = place(L*.4, 150)
        with _save(c):
            c.translate(u, v)
            c.rotate(a-.12)
            _box(c, -70, -190, 140, 190, 6, _grad(-190, 0, "8b5a3c", "6a4128"), "4e2e1c", 3)
            _box(c, -54, -174, 108, 150, 3, _grad(-174, -24, "bfe0f0", "f3e6c4"))
            _oval(c, 0, -110, 26, 26, "1d1b22")
            _box(c, -30, -84, 60, 60, 12, "7a7f8c")
