"""loB test strips: python3 tools_b/strips.py [name ...]  -> out/fx/<name>.png (<= 1600 px wide)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import cairo                                   # noqa: E402
import lo_fx as F                              # noqa: E402
import lo_cast as CA                           # noqa: E402
I = F.I
M = CA.PPM
OUT = HERE / "out" / "fx"
OUT.mkdir(parents=True, exist_ok=True)


def sheet(name, rows, cols, w, h, draw, bg=("fbe7c6", "f6d6a8")):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, w * cols, h * rows)
    c = cairo.Context(sf)
    for r in range(rows):
        for k in range(cols):
            c.save()
            c.translate(w * k, h * r)
            c.rectangle(0, 0, w, h)
            c.clip()
            c.rectangle(0, 0, w, h)
            F.grad_fill(c, 0, 0, 0, h, ((0, bg[0]), (1, bg[1])))
            c.new_path()
            draw(c, r, k, w, h)
            c.restore()
            c.rectangle(w * k + .5, h * r + .5, w - 1, h - 1)
            c.set_source_rgba(0, 0, 0, .25)
            c.set_line_width(1)
            c.stroke()
    sf.write_to_png(str(OUT / f"{name}.png"))
    print("wrote", name, w * cols, "x", h * rows)


def label(c, s, w=0):
    F.text(c, s, 6, 16, 13, "333333", "l", font="DejaVu Sans")


def floor(c, w, h, y, col="e2b98a"):
    c.rectangle(0, y, w, h - y)
    c.set_source_rgb(*F.C(col))
    c.fill()


# ---------------------------------------------------------------- strips
def s_watch():
    ages = [0, .35, .6, .9, 1.4, 1.7]
    pairs = [("x1,000,000", "x10,000,000"), ("x10,000,000", "x1")]
    def d(c, r, k, w, h):
        c.scale(w / 1920, h / 1080)
        F.watch_insert(c, 1920, 1080, ages[k + 3 * (r % 2)], *pairs[r // 2], t=k, bg=("arena", "kitchen")[r // 2])
        c.identity_matrix()
    sheet("watch_insert", 4, 3, 520, 292, d)

    def d2(c, r, k, w, h):
        label(c, "wrist sizes / values")
        vals = ["x10", "x100", "x1,000", "x10,000", "x100,000", "x1,000,000", "x10,000,000", "x1"]
        for i, v in enumerate(vals):
            F.wrist_watch(c, 90 + i * 185, 150, 120, v, ang=-.15 + .05 * i)
        F.wrist_watch_small(c, 90, 330, 46, "x10")
        F.wrist_watch_small(c, 190, 330, 30, "x1,000,000")
        # in context: Rosie with cast watch for size comparison
        rig = CA.draw(c, "ROSIE", 380, 530, dict(emo="smile", watch="x10"), 0, .84)
        F.lcd(c, 600, 300, 400, 90, "x1,000,000", "x10,000,000", 1.)
        F.lcd(c, 1050, 300, 400, 90, "x99", "x100", 1.)
    sheet("watch_wrist", 1, 1, 1500, 540, d2)


def s_thump():
    ages = [.0, .08, .2, .35, .55, .9]
    def d(c, r, k, w, h):
        a = ages[k]
        label(c, f"thump age {a}")
        floor(c, w, h, 420)
        c.rectangle(0, 330, w, 18); c.set_source_rgb(*F.C("c98a52")); c.fill()  # table top
        dx, dy = F.thump_cam(a)
        c.translate(dx, dy)
        rig = CA.draw(c, "BEN", 80, 420, dict(emo="shock"), 0, .8)
        ch = rig["collar"]
        for i, mx in enumerate((160, 205, 240)):
            off = F.thump_rattle(a, (mx, 330), (ch[0], ch[1] + 40), seed=i, amp=5, hop=6 if i == 1 else 0)
            F.mug(c, mx, 330, M * .8, ("f2a65a", "7ec5b5", "f6d06a")[i], off=off, slosh=F.cup_slosh(a, .05))
        F.thump(c, ch[0], ch[1] + 40, 344, a)
    sheet("thump", 1, 6, 260, 440, d)


def s_paste():
    ages = [-.01, .02, .1, .5, .9, 1.4]
    def d(c, r, k, w, h):
        a = ages[k]
        if r == 0:
            label(c, f"jet+hole {a}")
            c.rectangle(170, 0, w, h); c.set_source_rgb(*F.C("e9f3f2")); c.fill()
            for gx in range(170, w, 28): F.line(c, [(gx, 0), (gx, h)], "b9cdd0", 1)
            for gy in range(0, h, 28): F.line(c, [(170, gy), (w, gy)], "b9cdd0", 1)
            sq = F.clamp(a / .05) if a >= 0 else 0
            noz = F.toothpaste_tube(c, 70, 160, M * 1.6, 0., sq)
            hit = (230, 160)
            F.wall_hole(c, *hit, M * 1.6, a - .006, d=1)
            F.paste_jet(c, noz, hit, a, M * 1.6, speed=40, hold=.5)
        else:
            label(c, f"pool {a}")
            c.rectangle(0, 140, w, h); F.grad_fill(c, 0, 140, 0, h, ((0, "7fd6e6"), (1, "3fb3cf")))
            c.new_path()
            for i in range(5): F.line(c, [(20 + i * 50, 170 + i * 20), (60 + i * 50, 170 + i * 20)], "ffffff", 2, .4)
            F.paste_arc(c, (10, 20), (130, 200), 60, a + .9, M, dur=.9)
            F.pool_splash(c, 130, 200, M * 1.2, a)
    sheet("toothpaste", 2, 6, 260, 300, d)


def s_fridge():
    def d(c, r, k, w, h):
        k+=2*r
        label(c, ["closed", "gone + Ben holds door (out)", "door inner, swing", "hinge snap"][k])
        floor(c, w, h, 470)
        if k == 0:
            F.fridge(c, 60, 470, M * .9, "closed")
            CA.draw(c, "BEN", 290, 470, dict(emo="neutral"), 0, .9)
        elif k == 1:
            F.fridge(c, 30, 470, M * .9, "gone")
            grip=(.29,-.84)
            H=CA.height("BEN",.9)
            bottom=F.fridge_door(c,255+grip[0]*H,470+grip[1]*H,M*.9,d=-1)
            assert bottom<470
            CA.draw(c,"BEN",255,470,dict(emo="shock",reach={"r":grip}),scale=.9)
        elif k == 2:
            F.fridge(c, 30, 470, M * .9, "gone")
            bottom=F.fridge_door(c, 402, 202, M * .9, face="in", d=1, swing=.06)
            assert bottom<470
        else:
            F.fridge(c, 60, 470, M * .9, "gone")
            for i, a in enumerate((.05, .15, .3)):
                F.hinge_snap(c, 60, 470 - M * .9 * F.FRIDGE_H * (.94 - .82 * (i == 1)), M * .9, a)
    sheet("fridge", 2, 2, 565, 500, d)


def s_eggs():
    def d(c, r, k, w, h):
        floor(c, w, h, 470)
        c.rectangle(0, 0, w, 60); c.set_source_rgb(*F.C("fff4e2")); c.fill()
        F.line(c, [(0, 60), (w, 60)], "c9b59a", 2)
        a = [-.1, .04, .1, .2, .6, 3.0][k]
        label(c, f"egg {a}")
        rig = CA.draw(c, "BEN", 100, 470, dict(emo="shock", ra=(.4, -.2)), 0, .8)
        hx, hy = rig["hands"]["r"]
        if a < 0:
            F.egg(c, hx, hy - 12, M * .8, crack=.5)
        F.egg_burst(c, hx, hy - 10, M * .8, a, ceil_y=60)
        F.ceiling_egg(c, hx + 4, 60, M * .8, a - .15, floor_y=470)
    sheet("eggs", 1, 6, 250, 500, d)

    def d2(c, r, k, w, h):
        floor(c, w, h, 470)
        yaw = [0, .4, -.5, 0][k]
        label(c, f"dad glasses yaw {yaw} " + ("eyes" if k == 3 else "up"))
        rig = CA.draw(c, "DAD", 160, 470, dict(emo="neutral", face=math.sin(yaw),head_glasses=k!=3), 0, .94)
        hx, hy, R = rig["head"]
        F.egg_glasses(c, hx, hy, R, yaw, 1. if k else 0., age=k, on="eyes" if k == 3 else "up")
    sheet("egg_glasses", 1, 4, 320, 500, d2)


def s_small():
    def d(c, r, k, w, h):
        label(c, "handles / spoons / rail / glass bird")
        for i, b in enumerate((0, .4, 1)):
            F.door_handle(c, 60 + i * 120, 80, M * 2, b, .2)
        for i, f in enumerate((0, .5, 1)):
            F.spoon(c, 420 + i * 130, 80, M * 2.5, f, -.3)
        F.bent_rail(c, 680, 225, 910, 125, M, .5, .12)
        for i, st in enumerate(("intact", "cracked", "glued")):
            F.glass_bird(c, 120 + i * 260, 470, M * 3, st, 1., t=.3 * i)
        F.glass_bird(c, 900, 470, M * 3, "cracked", .4)
        F.crack_flash(c, 900, 420, M * 3, .1)
        # in a palm (size check)
        rig = CA.draw(c, "BEN", 1110, 1085, dict(emo="smile", reach={"r":(.292,-.619)},palms=("r",)), 0, 3.)
        hx, hy = rig["hands"]["r"]
        hr = .035 * rig["h"]
        F.glass_bird(c, hx, hy - hr * .44, M * 3, "glued")
    sheet("small_props", 1, 1, 1500, 520, d)


STRIPS = dict(watch=s_watch, thump=s_thump, paste=s_paste, fridge=s_fridge, eggs=s_eggs, small=s_small)


def s_frisbee():
    def d(c, r, k, w, h):
        floor(c, w, h, 440, "8fca6a")
        if r == 0:
            a = [0, .15, .3, .5, .75, 1.0][k]
            label(c, f"up {a}")
            rig = CA.draw(c, "BEN", 90, 440, dict(emo="smile", ra=(.2, -.9)), 0, .7)
            hx, hy = rig["hands"]["r"]
            if a == 0:
                F.frisbee(c, hx, hy - 6, M * .7)
            else:
                F.frisbee_up(c, hx, hy - 6, M * .7, a, top=0)
        else:
            a = [0, .4, .9, 1.4, 1.9, 2.3][k]
            label(c, f"down {a}")
            c.rectangle(0, 0, w, 440); F.grad_fill(c, 0, 0, 0, 440, ((0, "ffcf9a"), (1, "ffe9c6"))); c.new_path()
            F.frisbee_down(c, 160, 360, M * .7, a, dur=2.2, top=-20)
    sheet("frisbee", 2, 6, 260, 460, d)


def s_oak():
    def d(c, r, k, w, h):
        a = [-1, .2, .5, .9, 1.8][k]
        label(c, f"oak gust {a}")
        c.rectangle(0, 0, w, 470); F.grad_fill(c, 0, 0, 0, 470, ((0, "bfe6ff"), (1, "eaf7ff"))); c.new_path()
        floor(c, w, h, 470, "8fca6a")
        m = M * .12
        F.oak(c, 160, 470, m, t=k, gust=(a, -10, 1) if a >= 0 else None)
        if k < 3:
            F.sneeze_gust(c, 10, 420, m * 3, a)
    sheet("oak", 1, 5, 310, 500, d)

    def d2(c, r, k, w, h):
        label(c, "sneeze close")
        floor(c, w, h, 440)
        a = [.05, .2, .45][k]
        rig = CA.draw(c, "BEN", 80, 440, dict(emo="shock", face=.7), 0, .8)
        hx, hy, R = rig["head"]
        F.sneeze_gust(c, hx + R * .8, hy + R * .3, M * .8, a)
        F.leaf_burst(c, 300, 150, M * .8, a, 1, 2)
    sheet("sneeze", 1, 3, 500, 460, d2)


def s_stone():
    def d(c, r, k, w, h):
        if r == 0:
            a = [0, .3, .8, 1.6, 2.6, 3.8][k]
            c.rectangle(0, 0, w, 150); F.grad_fill(c, 0, 0, 0, 150, ((0, "ffcf8a"), (1, "ffe7c0"))); c.new_path()
            c.rectangle(0, 150, w, h); F.grad_fill(c, 0, 150, 0, h, ((0, "7fc6d8"), (1, "3c95b8"))); c.new_path()
            label(c, f"skip {a}")
            F.skip_stone(c, (60, 380), (230, 150), M, a)
        else:
            a = [-.3, -.1, 0, .12, .4, 1.2][k]
            label(c, f"tap {a}")
            floor(c, w, h, 420, "8fca6a")
            rig = CA.draw(c, "BEN", 150, 420, dict(emo="shock"), 0, .7)
            hx, hy, R = rig["head"]
            F.stone_tap(c, hx, hy, R, a, -1, ground=420, m=M * .7)
    sheet("stone", 2, 6, 260, 440, d)


def s_knit():
    def d(c, r, k, w, h):
        floor(c, w, h, 470, "8fca6a")
        label(c, f"knit t={k*.15:.2f}")
        # bench (seat) for the sitter
        c.rectangle(40, 407, 300, 16); c.set_source_rgb(*F.C("b07a4c")); c.fill()
        for bx in (60, 310): c.rectangle(bx, 423, 12, 47); c.fill()
        rig = CA.draw(c, "PIM", 200, 470, F.knitting_pose(k*.15), 0, 1.)
        hl, hr = rig["hands"]["l"], rig["hands"]["r"]
        F.steel_knitting(c, hl, hr, M, k * .15, rows=35)
        F.yarn_ball(c, 300, 407, M, thread_to=hr)
    sheet("knitting", 1, 4, 400, 500, d)


def s_bubbles():
    def d(c, r, k, w, h):
        c.rectangle(0, 0, w, h); F.grad_fill(c, 0, 0, 0, h, ((0, "ffb27a"), (1, "ffe0a6"))); c.new_path()
        if r == 0:
            label(c, f"field t={k}")
            rc = F.bubble_wand(c, 40, 380, M * 1.5, -.5, t=k)
            F.bubble_field(c, rc, M * 1.5, 3 + k * .5, warm=.7)
        else:
            label(c, ["single", "pop .03", "pop .12", "fingertip .8 / 3"][k])
            if k == 0:
                F.soap_bubble(c, 190, 200, 120, 1, 2, warm=.6)
            elif k in (1, 2):
                F.bubble_pop(c, 190, 200, 120, (.03, .12)[k - 1], .6)
            else:
                floor(c, w, h, 470)
                rig = CA.draw(c, "BEN", 190, 470, dict(emo="smile", ra=(.25, -.25)), 0, 1.)
                hx, hy = rig["hands"]["r"]
                hr = .035 * rig["h"]
                F.fingertip_bubble(c, hx, hy, hr, 22, 3, 5, .6)
                F.fingertip_bubble(c, hx - 60, hy, hr, 22, 3, .8, .6)
    sheet("bubbles", 2, 4, 390, 480, d)


def s_tent():
    def d(c, r, k, w, h):
        c.rectangle(0, 0, w, h); F.grad_fill(c, 0, 0, 0, h, ((0, "1b2347"), (1, "37406b"))); c.new_path()
        floor(c, w, h, 470, "2f5a3a")
        if k == 0:
            label(c, "tent all, lamp")
            F.steel_tent(c, 250, 470, M * .8, "all", 1)
        elif k == 1:
            label(c, "back + Ben sits on mat + front")
            mk = F.steel_tent(c, 250, 470, M * .8, "back", 1)
            rig=CA.draw(c, "BEN", 224, mk["mat_y"], F.mat_pose(), 0, .8)
            F.palm_feather(c,*rig["hands"]["r"],.035*rig["h"],M*.8,1.3)
            F.steel_tent(c, 250, 470, M * .8, "front")
        else:
            label(c, "feather in palm (x4)")
            rig = CA.draw(c, "BEN", 28, 893, dict(emo="sad", reach={"r":(.28,-.56)},palms=("r",)), 0, 3.)
            hx, hy = rig["hands"]["r"]
            hr = .035 * rig["h"]
            F.palm_feather(c, hx, hy, hr, M*3, 1.3, .3)
            F.feather(c, 380, 150, M * 4, -.3, 1)
    sheet("tent_feather", 1, 3, 500, 500, d)

    def d2(c, r, k, w, h):
        label(c, "bingo")
        F.bingo_card(c, 150, 200, M * 5, 1, [(0, 0), (1, 1), (2, 2), (3, 3), (4, 2)], -.05)
        F.bingo_card(c, 450, 200, M * 5, 2, [(1, 3)], .08, col="3f9a8c")
        F.dabber(c, 640, 330, M * 3)
    sheet("bingo", 1, 1, 720, 380, d2)


STRIPS.update(frisbee=s_frisbee, oak=s_oak, stone=s_stone, knit=s_knit, bubbles=s_bubbles, tent=s_tent)


def _street_surface(w, h):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(sf)
    c.rectangle(0, 0, w, 60); c.set_source_rgb(*F.C("e9d8bf")); c.fill()          # pavement
    for x in range(0, w, 40): F.line(c, [(x, 0), (x, 60)], "cdb99c", 2)
    c.rectangle(0, 60, w, 14); c.set_source_rgb(*F.C("bfb3a4")); c.fill()         # curb
    c.rectangle(0, 74, w, h - 74); c.set_source_rgb(*F.C("6f6a72")); c.fill()       # road
    for x in range(20, w, 120): c.rectangle(x, 120, 60, 8); c.set_source_rgb(1, 1, 1); c.fill()
    return sf


def s_ripple():
    m = M * .5
    src = _street_surface(1560, 170)
    def d(c, r, k, w, h):
        a = [-.1, .15, .4, .7, 1.1][r]
        c.rectangle(0, 0, w, 160); c.set_source_rgb(*F.C("f6d9b0")); c.fill()
        F.ripple_strip(c, src, 0, 0, 1560, 170, 0, 140, a, 300, m, 0)
        F.stamp_ring(c, 300, 200, m, a)
        F.ripple_dust(c, 200, 0, 1560, a, 300, m)
        # props standing on the pavement (y = 140 + 30)
        for i, px in enumerate((520, 760, 1000, 1240, 1450)):
            dy, rot = F.ripple_hop(px, a, 300, m, 0, seed=i)
            c.save(); c.translate(px, 170 + dy); c.rotate(rot)
            I.rrect(c, -18, -60, 36, 60, 5); F.paint(c, ("3f9a55", "e8574f", "f2a65a", "7ec5b5", "c66b8e")[i], 2)
            c.restore()
        CA.draw(c, "BEN", 300, 200, dict(emo="focused"), 0, .5)
        label(c, f"ripple age {a}")
    sheet("ripple", 5, 1, 1560, 310, d)


def s_cake():
    def d(c, r, k, w, h):
        floor(c, w, h, 470, "d8c6ae")
        if r == 0:
            a = [0, .3, .55, .8, 1.05][k]
            label(c, f"flight {a}")
            x, y, rot, kk = F.cake_path(a, (60, 470), (240, 300), 1.2, M * .6, 1.1)
            F.wedding_cake(c, x, y, M * .6, rot)
        else:
            a = [-.05, .03, .15, .6, 4.][k]
            label(c, f"on head {a}")
            rig = CA.draw(c, "ANCHOR_M", 150, 470, dict(emo="shock"), 0, .9)
            hx, hy, R = rig["head"]
            if a < 0:
                F.wedding_cake(c, hx, hy - R - 30, M * .9, .3)
            F.cake_on_head(c, hx, hy, R, M * .9, a, ground=470)
    sheet("cake", 2, 5, 310, 500, d)


def s_arena():
    def d(c, r, k, w, h):
        c.rectangle(0, 0, w, h); F.grad_fill(c, 0, 0, 0, h, ((0, "0c1230"), (1, "232b55"))); c.new_path()
        m = M * .1
        if k == 0:
            label(c, "cube hanging")
            F.cables(c, F.cube_tops(390, 360, m), 0, m)
            F.scoreboard(c, 390, 360, m, 1.)
        elif k == 1:
            label(c, "snap .1/.3, flicker")
            F.cables(c, F.cube_tops(390, 380, m, .05), 0, m, snap=[.1, .3, .05, .2])
            F.scoreboard(c, 390, 380, m, 1., rot=.05, flicker=1)
        else:
            label(c, "falling slowmo")
            F.fall_streaks(c, 120, 640, 0, 300, m, 1.)
            F.cables(c, F.cube_tops(390, 420, m, .12), 0, m, snap=[1.2, 1.1, 1.3, 1.0])
            F.scoreboard(c, 390, 420, m, 1., rot=.12)
            F.slowmo_debris(c, 390, 330, m, 1.)
    sheet("scoreboard", 1, 3, 520, 520, d)

    def d2(c, r, k, w, h):
        c.rectangle(0, 0, w, h); F.grad_fill(c, 0, 0, 0, h, ((0, "0c1230"), (1, "232b55"))); c.new_path()
        if k == 0:
            label(c, "flashes + dust + crack")
            for row in range(5):
                for i in range(20):
                    I.ell(c, 20 + i * 25 + row * 7, 60 + row * 40, 10, 10); c.set_source_rgb(*F.C("1b1820")); c.fill()
            F.crowd_flashes(c, 10, 40, 510, 230, 2.0, rate=40)
            floor(c,w,h,350,"837988")
            F.dust_burst(c, 260, 420, M * .5, .6)
            F.floor_crack(c,260,420,M*.5,1)
        elif k == 1:
            label(c, "tv promo + counter")
            F.tv_promo(c, 20, 40, 480, 270, 1.6)
            F.watching_counter(c, 30, 380, 46, 40_000_000, 39_999_000, 0., 1)
            F.watching_counter(c, 30, 450, 46, 40_000_000, 39_999_000, 1.)
        else:
            label(c, "lower third age .2 / 1.5")
            F.lower_third(c, 20, 120, 480, .2)
            F.lower_third(c, 20, 300, 480, 1.5)
    sheet("arena_fx", 1, 3, 520, 520, d2)


def s_car():
    def d(c, r, k, w, h):
        floor(c, w, h, 470, "9a9aa6")
        label(c, ["Krusher carries car (gym bag), swing +.08", "swing -.08, d=-1"][k])
        dd = (1, -1)[k]
        sc = .45
        m = M * sc
        pose=F.car_pose(dd)
        x=390-95*dd
        hand="r" if dd>0 else "l"
        gx,gy=pose["reach"][hand]
        H=CA.height("KRUSHER",sc)
        grip=(x+gx*H,470+gy*H)
        out=F.krusher_car(c,*grip,m,dd,(.08,-.08)[k],ground=470)
        rig=CA.draw(c,"KRUSHER",x,470,pose,scale=sc)
        assert math.dist(grip,rig["hands"][hand])<.01 and out["bottom"]<470-.30*m
    sheet("car", 1, 2, 780, 520, d)


def s_punch():
    def d(c, r, k, w, h):
        floor(c, w, h, 470, "c9c2b8")
        a=(.05,.19,.42)[k]
        d=1 if r==0 else -1
        label(c,f"punch {a}")
        rig=CA.draw(c,"BEN",95 if d>0 else w-95,470,F.punch_pose(d),scale=.86)
        sh,el,hand,_=rig["arms"][1-r]
        assert abs(sh[1]-hand[1])+abs(el[1]-hand[1])<.01
        for layer in ("behind","front"):
            F.punch_impact(c,*hand,M*.55,a,d=d,layer=layer)
    sheet("punch",2,3,520,500,d,bg=("26305f","566180"))


STRIPS.update(ripple=s_ripple, cake=s_cake, arena=s_arena, car=s_car, punch=s_punch)

if __name__ == "__main__":
    for n in sys.argv[1:] or STRIPS:
        STRIPS[n]()
