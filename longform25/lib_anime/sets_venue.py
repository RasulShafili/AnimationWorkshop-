"""lib_anime VENUE sets (new, sets helper 2026-12-22): hospital_room, news_studio. World metres, see sets_engine."""
import math
import random

import sets_engine as R
from sets_engine import (K, S, I, Cam, W, H, WHITE, GOLD, GOLD2, VIO, VIO2, LAV, LAV2, NAVY, CRIM, ROSE, MINT, TABLE_M, SEAT_M, BED_M, COUNTER_M,
                         box_floor, register, stage, rect, poly, oval, line, grad, lt, dk, fin)
from sets_home import night_window

NAMES = ["hospital_room", "hospital_room:night", "hospital_room:dusk", "hospital_room+p5", "news_studio", "news_studio+p2", "news_studio:red"]
LAYERS = dict(hospital_room=dict(quilt="blanket over a lying patient: depth-sorted in front of them (ON)", curtain="green privacy curtain drawn half (ON)"),
              news_studio=dict(cameras="two studio cameras in the foreground (ON)", crew="camera operators seen from behind (off)"))
for _n in ("hospital_room", "news_studio"):
    S.NATIVE.add(_n)

# ================================================================== HOSPITAL ROOM
HP = Cam(560, 1.85, 1080)
HP_Z, HP_HW = 5.6, 4.3
HP_B = (-.75, 4.1, 2.15, 1.0)                                             # bed centre x, z, length (x), width (z); head at the left
HP_M = .56                                                                # mattress top


@stage("hospital_room")
def _hospital(L, o):
    """Hospital room: patient bed with raised back, monitor with heart line, drip stand, window, curtain, visitor chair, locker, sink, door."""
    tod = o["tod"]
    L.interior = True
    f, c = L.ctx["far"], L.ctx["mid"]
    zw = HP_Z
    with HP.on():
        K.room(L, zw, HP_HW * 2, 2.8, "eef4f2", "e0eae8", ("dfe6e4", "cdd8d6"), "lino", .7, "f8fbfa", "panel", (2, 2), "b8c8c6", wains=(1.0, LAV2), light_col="f4fbff")
        K.quad(f, -HP_HW, HP_HW, 1.0, 1.07, zw - .01, VIO, 1.3)
        q = K.pz(zw)
        night_window(L, 1.15, 1.2, 1.7, 1.25, zw - .012, tod, 52)
        for k in range(5):                                                # half raised blind
            K.quad(c, .28, 2.02, 2.38 - k * .05, 2.42 - k * .05, zw - .06, "f7f3e6", 1.1)
        # bed-head panel: rail, sockets, oxygen, lamp, call button
        K.quad(f, -2.75, -.55, 1.18, 1.5, zw - .03, "fbfdfc", 1.8); K.quad(f, -2.75, -.55, 1.44, 1.5, zw - .035, VIO, 1.2)
        for k, cc in enumerate((MINT, "f2b733", CRIM, "c9d4d8", "c9d4d8")):
            x, y = K.pt(-2.5 + k * .36, 1.3, zw - .04); S.box(f, x - .06 * q, y - .06 * q, .12 * q, .12 * q, "e6ecec", 4, 1.4); oval(f, x, y, .03 * q, .03 * q, cc, 1.2)
        K.quad(f, -2.2, -1.1, 1.95, 2.06, zw - .06, "dfe6ea", 1.6); K.quad(f, -2.15, -1.15, 1.93, 1.96, zw - .07, "fffbe0", 0, out=False)
        if tod != "day":
            L.light("far", *K.pt(-1.65, 1.8, zw), 420, "fff0c8", .4)
        x, y = K.pt(-.15, 2.0, zw - .02)                                  # clock-free side: health poster (heart)
        R.poster_art(f, 2.62, 1.35, zw - .01, .6, .85, "GET WELL", "SOON", ROSE, "star")
        # wall monitor on an arm
        mx = -.28
        line(f, (K.pt(mx, 1.62, zw), K.pt(mx, 1.62, zw - .4)), "8a969c", 12)
        K.quad(c, mx - .36, mx + .36, 1.38, 1.9, zw - .4, "dfe6ea", 2.2)
        x0, y0 = K.pt(mx - .31, 1.86, zw - .41); x1, y1 = K.pt(mx + .31, 1.43, zw - .41)

        def monitor(L_):
            rect(c, x0, y0, x1 - x0, y1 - y0, "10242c"); w_, h_ = x1 - x0, y1 - y0
            pts = []
            for k in range(61):
                u = k / 60; b = (u * 3) % 1
                v = -.62 if .30 < b < .34 else (.32 if .34 <= b < .38 else (-.1 if .5 < b < .58 else 0))
                pts.append((x0 + 5 + u * w_ * .68, y0 + h_ * (.34 + v * .4)))
            line(c, pts, "5cf08a", 3)
            line(c, [(x0 + 5 + u / 30 * w_ * .68, y0 + h_ * (.76 + .09 * math.sin(u * 1.1))) for u in range(31)], "5ac8f0", 2.6)
            S.label(c, "72", x1 - w_ * .15, y0 + h_ * .42, h_ * .3, "5cf08a"); S.label(c, "98", x1 - w_ * .15, y0 + h_ * .84, h_ * .24, "5ac8f0")
        monitor(L) if tod == "day" else L.post.append(monitor)
        # door on the right wall, hand sink + mirror, wardrobe locker back right
        K.sidequad(f, HP_HW * .999, 2.6, 3.9, 0, 2.2, WHITE, 2); K.sidequad(f, HP_HW * .998, 2.68, 3.82, 0, 2.12, lt(VIO, .35), 2); K.sidequad(f, HP_HW * .997, 3.05, 3.4, 1.1, 1.9, "d6eef6", 1.8)
        x, y = K.pt(HP_HW * .996, 1.0, 3.72); oval(f, x, y, 8, 11, "aab4ba", 1.4)
        K.box3(c, 3.15, 4.1, zw - .5, zw - .02, 0, 1.95, "f4efe2", top="fffaf0"); K.quad(c, 3.2, 3.61, .08, 1.88, zw - .51, "fffaf0", 1.4); K.quad(c, 3.64, 4.05, .08, 1.88, zw - .51, "fffaf0", 1.4)
        for xm in (3.55, 3.7):
            line(c, (K.pt(xm, .9, zw - .52), K.pt(xm, 1.1, zw - .52)), "8a969c", 6)
        # privacy curtain on a ceiling rail (left)
        cu = L.layer("curtain"); R.LAYER_Z.setdefault("hospital_room", {})["curtain"] = HP.fl(4.9)
        line(c, (K.pt(-4.2, 2.6, 4.9), K.pt(-1.9, 2.6, 4.9)), "b4bec2", 6)
        for k in range(9):
            x = -4.15 + k * .125; u0, v0 = K.pt(x, 2.58, 4.9); u1, v1 = K.pt(x + .14, .3, 4.9)
            S.box(cu, u0, v0, u1 - u0, v1 - v0, MINT if k % 2 else lt(MINT, .22), 7, 1.8)
        # drip stand behind the bed head
        x, y = K.pt(-2.25, 0, 4.85); p = K.pz(4.85)
        for a in (-.22, 0, .22):
            line(c, ((x, y - .1 * p), (x + a * p, y)), "98a4aa", 6); oval(c, x + a * p, y, 6, 6, "4a5258", 1)
        line(c, ((x, y - .1 * p), (x, y - 2.0 * p)), "98a4aa", 7); line(c, ((x - .14 * p, y - 1.95 * p), (x + .14 * p, y - 1.95 * p)), "98a4aa", 6)
        S.box(c, x + .06 * p, y - 1.93 * p, .17 * p, .3 * p, "d8f0f8", 9, 2, .92); rect(c, x + .075 * p, y - 1.8 * p, .14 * p, .15 * p, "8fd0e8", .8)
        pts = [(x + .145 * p, y - 1.63 * p), (x + .16 * p, y - 1.3 * p), (x + .3 * p, y - 1.0 * p), (x + .42 * p, y - .86 * p)]
        line(c, pts, "a8d4e4", 3)
        # the bed: frame, wheels, raised back, mattress, pillow, rails
        bx, bz, bl, bw = HP_B
        x0b, x1b, z0, z1 = bx - bl / 2, bx + bl / 2, bz - bw / 2, bz + bw / 2
        K.fshadow(c, bx, bz, bl + .2, .26)
        for xm in (x0b + .25, x1b - .25):
            for z in (z1 - .1, z0 + .08):
                x, y = K.pt(xm, .07, z); p = K.pz(z); oval(c, x, y, .07 * p, .07 * p, "4a5258", 1.8); line(c, ((x, y - .07 * p), (x, y - .2 * p)), "98a4aa", .06 * p)
        K.box3(c, x0b, x1b, z0, z1, .24, .36, "c4ced4", top="d6dfe4")
        K.box3(c, x0b - .06, x0b, z0, z1, .22, 1.12, lt(VIO, .3), top=lt(VIO, .45)); K.box3(c, x0b + .02, x1b - .02, z0 + .02, z1 - .02, .36, HP_M, "f6f8f8", top="ffffff")
        xa, ha = x0b + .68, .98                                            # raised back rest
        A, B = (xa, HP_M), (x0b + .04, ha)
        poly(c, [K.pt(A[0], A[1], z0 + .02), K.pt(A[0], A[1], z1 - .02), K.pt(B[0], B[1], z1 - .02), K.pt(B[0], B[1], z0 + .02)], "ffffff", 2)
        poly(c, [K.pt(A[0], A[1] - .14, z0 + .02), K.pt(A[0], A[1], z0 + .02), K.pt(B[0], B[1], z0 + .02), K.pt(B[0], B[1] - .16, z0 + .02)], "e6ecec", 2)
        poly(c, [K.pt(x0b + .5, .70, z0 + .14), K.pt(x0b + .5, .70, z1 - .14), K.pt(x0b + .1, .99, z1 - .14), K.pt(x0b + .1, .99, z0 + .14)], "eaf4fa", 2)      # pillow
        qz = L.front(HP.zy(z0 + .01))
        for z, g in ((z0 - .005, qz),):                                    # near rail over the sitter's / patient's side
            for xm in (x0b + .8, x0b + 1.15):
                line(g, (K.pt(xm, .34, z), K.pt(xm, .78, z)), "aeb9bf", 8)
            line(g, (K.pt(x0b + .74, .78, z), K.pt(x0b + 1.21, .78, z)), "aeb9bf", 11)
        ql = L.layer("quilt"); R.LAYER_Z.setdefault("hospital_room", {})["quilt"] = HP.fl(bz - .2)
        K.box3(ql, xa + .14, x1b - .03, z0 - .02, z1 - .02, .40, HP_M + .05, lt(VIO, .25), top=lt(VIO, .42))
        K.hquad(ql, xa + .14, xa + .38, z0 - .02, z1 - .02, HP_M + .055, WHITE, 1.6); K.quad(ql, xa + .14, xa + .38, .40, HP_M + .05, z0 - .025, WHITE, 1.6)
        for k in range(5):
            line(ql, (K.pt(xa + .55 + k * .2, HP_M + .06, z0), K.pt(xa + .55 + k * .2, HP_M + .06, z1 - .05)), lt(VIO, .2), 3)
        # foot board with chart
        K.box3(c, x1b, x1b + .06, z0, z1, .22, .86, lt(VIO, .3), top=lt(VIO, .45))
        # bedside cabinet right of the bed foot, flowers, card, water
        K.box3(c, .75, 1.3, 4.75, 5.2, 0, .66, "f4efe2", top="fffaf0"); K.quad(c, .8, 1.25, .36, .6, 4.74, "fffaf0", 1.3); K.quad(c, .8, 1.25, .07, .32, 4.74, "fffaf0", 1.3)
        p = K.pz(4.9); x, y = K.pt(1.12, .66, 4.95)
        if not o["empty"]:
            for k, cc in enumerate((ROSE, "f7d77a", CRIM, WHITE, ROSE)):
                a = -.9 + k * .45; u, v = x + math.sin(a) * .2 * p, y - .15 * p - math.cos(a) * .24 * p
                line(c, ((x, y - .14 * p), (u, v)), "5a9a5e", 4)
                for j in range(5):
                    oval(c, u + math.cos(j * 1.257) * .035 * p, v + math.sin(j * 1.257) * .035 * p, .03 * p, .03 * p, cc, 1)
                oval(c, u, v, .02 * p, .02 * p, GOLD, 1)
            S.box(c, x - .055 * p, y - .19 * p, .11 * p, .19 * p, "9fd4e8", 7, 1.7, .95)
            x, y = K.pt(.88, .66, 4.85); S.box(c, x - .035 * p, y - .12 * p, .07 * p, .12 * p, "d8f0f8", 3, 1.5, .9)
        # visitor chairs, bin, heart balloon tied to the cabinet
        K.chair(c, 1.95, 4.35, VIO, "left", "98a4aa", wd=.46); K.chair(c, 2.98, 4.75, VIO, "front", "98a4aa", wd=.46); K.bin_(c, 3.72, 4.45, "e6ecec", .5, .32)
        if not o["empty"]:
            x, y = K.pt(1.28, .7, 4.8); u, v = K.pt(1.62, 1.95, 4.8); p = K.pz(4.8)
            line(c, ((x, y), (x + 14, (y + v) / 2), (u, v + .2 * p)), "8a969c", 2.5)
            c.new_path(); c.move_to(u, v + .22 * p); c.curve_to(u - .34 * p, v - .02 * p, u - .2 * p, v - .3 * p, u, v - .12 * p); c.curve_to(u + .2 * p, v - .3 * p, u + .34 * p, v - .02 * p, u, v + .22 * p); fin(c, CRIM, 2.2)
            oval(c, u - .1 * p, v - .08 * p, .04 * p, .06 * p, "ffffff", 1, .5, out=False)
    if tod != "day":
        R.tame_lights(L, .22)
        R.warm_night(L, (.60, .68, .80), (4, 6, 12)) if tod in ("night", "storm") else R.home_grade(L, tod)


register("hospital_room", HP, dict(center=(.55, 3.3), visitor=(-1.6, 3.15), foot=(.85, 4.0), window=(1.75, 5.05), door=(3.2, 3.2), nurse=(-2.9, 4.0), front=(-.2, 2.5)),
         [box_floor(4.1, 1.2, 5.3)], [("bed", -1.9, .4, 3.6, 4.6), ("cabinet", .75, 1.3, 4.75, 5.2), ("chair1", 1.72, 2.18, 4.12, 4.58), ("chair2", 2.75, 3.21, 4.52, 4.98), ("locker", 3.15, 4.1, 5.1, 5.6), ("bin", 3.56, 3.88, 4.45, 4.77), ("drip", -2.5, -2.0, 4.75, 4.95)],
         seats=dict(chair=(1.95, 4.35, "left"), chair2=(2.98, 4.75, "front"), bed_edge=(-.3, 3.62, "front", HP_M)),
         lying=dict(head=HP.P2(-1.6, .98, 4.1), hips=HP.P2(-.82, HP_M + .10, 4.1), feet=HP.P2(.15, HP_M + .08, 4.1), floor=HP.fl(4.1), hs=round(1.71 * HP.pz(4.1))),
         rects=dict(monitor=HP.rect(-.59, .03, 1.43, 1.86, HP_Z - .41)), framings=dict(bed=(960, 700, 1200), visitor=(1500, 780, 1000)), z_main=3.3,
         note="Patient: draw at marks.lying (head on the raised pillow, feet to the right) with feet_y = lying.floor; the quilt layer covers them afterwards. rects.monitor = live heart line. Bed is .56 m high: bed_edge feet dangle for children.")

# ================================================================== NEWS STUDIO
NS = Cam(560, 1.7, 1080)
NS_Z = 7.2
NS_D = (0, 4.3)                                                           # desk centre
NS_F = .16                                                                # riser height


@stage("news_studio")
def _news(L, o):
    """TV news studio: anchor desk on a round riser, big live wall with a city view, side screens, light grid, studio cameras in front."""
    tod = o["tod"]
    L.interior = True
    f, c, n = L.ctx["far"], L.ctx["mid"], L.ctx["near"]
    zw = NS_Z
    with NS.on():
        K.room(L, zw, 13, 4.2, "26394c", "1f3040", ("3b4d5e", "334454"), "lino", 1.0, "1c2a38", None, (0, 0), "18242f", wains=None)
        # wall panels with light strips
        for k in range(9):
            x0 = -6.4 + k * 1.44
            K.quad(f, x0, x0 + 1.36, .1, 4.1, zw - .02, "2c4258" if k % 2 else "31495f", 1.8)
        for k in range(10):
            xm = -6.44 + k * 1.44
            K.quad(f, xm - .02, xm + .02, .1, 4.1, zw - .03, lt(VIO, .45), 0, out=False)
        # centre wall: city picture; side screens
        def wall(L_):
            x0, y0 = K.pt(-3.1, 3.75, zw - .1); x1, y1 = K.pt(3.1, 1.0, zw - .1)
            f.save(); f.rectangle(x0, y0, x1 - x0, y1 - y0); f.clip()
            grad(f, x0, y0, x1 - x0, y1 - y0, "12305c", "4a86b8")
            rng = random.Random(5)
            for lay, cc, wc in ((0, "2a527e", "7fb4d8"), (1, "18365a", "ffd98a")):
                x = x0 - 10
                while x < x1:
                    w_ = rng.uniform(46, 92); h_ = rng.uniform(.25, .7 - lay * .2) * (y1 - y0)
                    rect(f, x, y1 - h_, w_, h_, cc)
                    for j in range(int(h_ / 20)):
                        for i in range(int(w_ / 17)):
                            if rng.random() < .5:
                                rect(f, x + 6 + i * 17, y1 - h_ + 8 + j * 20, 8, 10, wc, .8)
                    x += w_ + rng.uniform(-4, 10)
            for k in range(5):
                line(f, ((x0 + k * 260 - 120, y1), (x0 + k * 260 + 220, y0)), "ffffff", 60, .035)
            S.box(f, x0 + 34, y0 + 28, 250, 92, CRIM, 8, 2); S.label(f, "LIVE", x0 + 175, y0 + 92, 56, "ffffff"); oval(f, x0 + 74, y0 + 73, 13, 13, "ffffff", 1, out=False)
            f.restore()
            for (a, b, t, s_) in ((-5.5, -3.55, "NEWS", "24"), (3.55, 5.5, "CITY", "NEWS")):
                u0, v0 = K.pt(a, 3.3, zw - .12); u1, v1 = K.pt(b, 1.5, zw - .12)
                grad(f, u0, v0, u1 - u0, v1 - v0, lt(VIO, .1), dk(VIO, .35)); S.label(f, t, (u0 + u1) / 2, v0 + (v1 - v0) * .48, 76, "fff6dc"); S.label(f, s_, (u0 + u1) / 2, v0 + (v1 - v0) * .82, 76, "f7d048")
        for a, b, h0, h1 in ((-3.1, 3.1, 1.0, 3.75), (-5.5, -3.55, 1.5, 3.3), (3.55, 5.5, 1.5, 3.3)):
            K.quad(f, a - .1, b + .1, h0 - .1, h1 + .1, zw - .08, "0f1820", 2.4); K.quad(f, a - .05, b + .05, h0 - .05, h1 + .05, zw - .09, "5a6c7e", 1.4)
        wall(L) if tod == "day" else L.post.append(on(wall))
        # light grid under the ceiling with lamps
        for z in (6.2, 4.6, 3.3):
            K.quad(c, -6.4, 6.4, 3.72, 3.8, z, "10181f", 1.4)
            for k in range(6):
                xm = -4.5 + k * 1.8; x, y = K.pt(xm, 3.7, z); p = K.pz(z)
                line(c, ((x, y), (x, y + .12 * p)), "10181f", 7); poly(c, [(x - .13 * p, y + .1 * p), (x + .13 * p, y + .1 * p), (x + .2 * p, y + .38 * p), (x - .2 * p, y + .38 * p)], "2c3640", 2); oval(c, x, y + .38 * p, .2 * p, .06 * p, "fff6d8", 1.4)
                L.light("mid", x, y + .42 * p, .7 * p, "fff2cc", .5)
        for xm in (-1.6, 0, 1.6):                                         # soft beams
            a, b = K.pt(xm - .15, 3.3, 4.6), K.pt(xm + .15, 3.3, 4.6); d, e = K.pt(xm + .9, 0, 4.3), K.pt(xm - .9, 0, 4.3)
            poly(c, [a, b, d, e], "fff6dc", 0, .05, out=False)
        # round riser
        dx, dz = NS_D
        for r, h0, h1, cc, tc in ((2.75, 0, .08, "24323e", "46596b"), (2.45, .08, NS_F, lt(VIO, .1), "5a6f82")):
            ring = lambda hh: [K.pt(dx + math.cos(a * math.tau / 60) * r, hh, dz + .1 + math.sin(a * math.tau / 60) * r * .62) for a in range(60)]
            lo, hi = ring(h0), ring(h1)
            poly(c, lo, cc, 2); poly(c, [q for q in lo[30:]] + [q for q in hi[30:]][::-1], cc, 1.5); poly(c, hi, tc, 2)
        # anchor chairs behind the desk (on the riser)
        for xm in (-.75, .75):
            x, y = K.pt(xm, NS_F, dz + .55); p = K.pz(dz + .55)
            line(c, ((x, y - .02 * p), (x, y - .28 * p)), "8a96a4", .06 * p); oval(c, x, y - .02 * p, .22 * p, .05 * p, "3a4652", 1.6)
            S.box(c, x - .25 * p, y - .92 * p, .5 * p, .58 * p, "e8edf2", .1 * p, 2.2); S.box(c, x - .25 * p, y - (SEAT_M + .02) * p, .5 * p, .09 * p, "c8d2dc", .04 * p, 2)
        # curved desk = front layer
        fr = L.front(NS.zy(dz - .3))
        hd = NS_F + .70
        arc = lambda r, hh, k0=-1.05, k1=1.05: [K.pt(dx + math.sin(k0 + (k1 - k0) * i / 24) * r, hh, dz + .75 - math.cos(k0 + (k1 - k0) * i / 24) * r * .72) for i in range(25)]
        out_t, in_t, out_b = arc(1.72, hd), arc(1.22, hd), arc(1.6, NS_F)
        poly(fr, out_b + arc(1.72, hd - .02)[::-1], "f0f4f7", 2.4)
        a1, a2 = arc(1.66, NS_F + .16), arc(1.69, NS_F + .34); poly(fr, a1 + a2[::-1], VIO, 1.6)
        poly(fr, out_t + in_t[::-1], "dfe8ee", 2.4); b1 = arc(1.725, hd - .07); poly(fr, out_t + b1[::-1], "c2ced8", 1.6)
        x, y = K.pt(dx, NS_F + .43, dz - .5); R.fit(fr, "CITY NEWS", x, y, 330, 54, NAVY)
        if not o["empty"]:
            p = K.pz(dz - .1)
            for xm in (-.8, .8):
                x, y = K.pt(xm, hd + .005, dz - .12); poly(fr, [(x - .15 * p, y + .03 * p), (x + .13 * p, y + .03 * p), (x + .16 * p, y - .03 * p), (x - .11 * p, y - .03 * p)], WHITE, 1.4)
                S.box(fr, x + (.24 if xm > 0 else -.32) * p, y - .11 * p, .08 * p, .11 * p, CRIM, 4, 1.6)
            x, y = K.pt(0, hd + .005, dz - .25); poly(fr, [(x - .2 * p, y), (x + .2 * p, y), (x + .17 * p, y - .2 * p), (x - .17 * p, y - .2 * p)], "4a5866", 1.8); oval(fr, x, y - .1 * p, .03 * p, .03 * p, "9fb0be", 1)
        # floor cables, plant, side stool; cameras in front
        line(c, [(K.pt(-3.4 + k * .1, 0, 2.6 + .5 * math.sin(k * .35))) for k in range(18)], "18222b", 9)
        R.planter(c, -4.6, 6.3, 1.5, 3); R.planter(c, 4.6, 6.3, 1.5, 7)
        cam = L.layer("cameras"); R.LAYER_Z.setdefault("news_studio", {})["cameras"] = NS.fl(2.35)
        for s in (-1, 1):
            studio_camera(cam, s * 2.3, 2.35, -s)
        cw = L.layer("crew", off=True); R.LAYER_Z["news_studio"]["crew"] = NS.fl(2.2)
        r2 = random.Random(8)
        for s in (-1, 1):
            R.kid(cw, s * 2.62, 2.2, r2, "stand", 1.72, -s * .4, 0., "3a4652", back=True)
    if tod != "day":
        R.tame_lights(L, .5)
    if tod in ("red", "night", "storm"):
        R.warm_night(L, (.86, .5, .52), (16, 0, 4)) if tod == "red" else R.warm_night(L, (.6, .66, .8), (2, 4, 10))


def on(fn):
    def go(L_):
        with NS.on():
            fn(L_)
    return go


def studio_camera(c, xm, z, d):
    """Broadcast camera on a pedestal, lens toward the desk (turned by d)."""
    x, y = K.pt(xm, 0, z); p = K.pz(z)
    S.shadow(c, x, y, .4 * p, .3)
    for a in (-.3, 0, .3):
        line(c, ((x, y - .22 * p), (x + a * p, y - .05 * p)), "2a343e", .06 * p); oval(c, x + a * p, y - .045 * p, .05 * p, .045 * p, "11181e", 1.6)
    S.box(c, x - .08 * p, y - .95 * p, .16 * p, .78 * p, "3c4854", 5, 2.2); S.box(c, x - .055 * p, y - 1.12 * p, .11 * p, .2 * p, "6a7886", 3, 1.8)
    S.box(c, x - .25 * p, y - 1.42 * p, .5 * p, .32 * p, "2c3742", .04 * p, 2.6); S.box(c, x - .2 * p, y - 1.37 * p, .2 * p, .15 * p, "7fb8d4", 3, 1.8)
    S.box(c, x + (.2 if d > 0 else -.42) * p, y - 1.37 * p, .22 * p, .2 * p, "1a232b", 6, 2.2); oval(c, x + d * .1 * p, y - 1.47 * p, .035 * p, .035 * p, "e0402a", 1.4)
    line(c, ((x - d * .22 * p, y - 1.18 * p), (x - d * .44 * p, y - 1.04 * p)), "4a5866", .04 * p); S.box(c, x - .13 * p, y - 1.52 * p, .26 * p, .11 * p, "3c4854", 4, 2)
    R.fit(c, "TV", x + .11 * p, y - 1.17 * p, .18 * p, .1 * p, "f7d048")


register("news_studio", NS, dict(center=(-.2, 2.7), guest=(2.35, 3.7), host=(-2.35, 3.7), left=(-1.1, 3.05), right=(1.1, 3.05), side_l=(-3.7, 5.4), side_r=(3.7, 5.4), front=(0, 2.35)),
         [box_floor(6.2, 1.3, 6.9)], [("desk", -1.75, 1.75, 3.25, 4.9), ("cam_l", -2.65, -1.95, 2.2, 2.5), ("cam_r", 1.95, 2.65, 2.2, 2.5), ("plant_l", -4.9, -4.3, 6.0, 6.6), ("plant_r", 4.3, 4.9, 6.0, 6.6)],
         seats=dict(anchor_l=(-.75, NS_D[1] + .55, "front", NS_F + SEAT_M), anchor_r=(.75, NS_D[1] + .55, "front", NS_F + SEAT_M)),
         rects=dict(wall=NS.rect(-3.1, 3.1, 1.0, 3.75, NS_Z - .1), screen_l=NS.rect(-5.5, -3.55, 1.5, 3.3, NS_Z - .12), screen_r=NS.rect(3.55, 5.5, 1.5, 3.3, NS_Z - .12)),
         framings=dict(desk=(1200, 640, 1250), anchor=(1000, 620, 820)), z_main=3.0,
         note="Anchors sit behind the desk front on the .16 m riser. rects.wall / screen_l / screen_r take live pictures (2.25:1 and 1.08:1). hide=('cameras',) for on-air shots.")
