"""Never-Miss sets (world 2400x1350, floor 1120): arena (final/semi), student stands, gym, driveway (day/dusk/night),
locker room, hallway, hotel room (night), parking lot (night), VIP glass box. Reuses Luck/kit kitchen, bedroom,
classroom, soccer, studio. Film props: basketball, sock ball, paper plane, scoreboard, spider-cam."""
import math
import random
from functools import lru_cache

import cairo

from nm_cast import A, I, K, PPM, HEIGHT, draw
import lsets as LS
from sets_kit import box, oval, poly, line, label, gradient, halo
from longform25.assetlib.school import basketball_hoop as HOOP, bleachers as BLEACH, lockers as LOCK, \
    chalkboard as BOARD, class_desk as CDESK
from longform25.assetlib.home import bed as BED, desk as DESK, desk_chair as DCHAIR, window as WIN
from longform25.assetlib.street import lamp_post as LPOST, trash_bin as TBIN
from longform25.assetlib.nature import tree as TREE, bush as BUSH, grass_patch as GRASS

W, H, F = K.W, K.H, K.FLOOR
S = PPM
TOPS = ("b96554", "bd8a42", "688958", "a86582", "a78165", "795861", "c9c2b8", "e1b54f", "8a7fb0", "d27a5e")


def A_(mod, c, x, y, d=1, st=None, s=S):
    mod.draw(c, x, y, s, d, st or {})


def hoop_rim(x, d=-1, floor=F, s=S):
    """Screen point of the rim centre for a hoop drawn at x facing d."""
    rx, ry = HOOP.meta["contacts"]["rim"]
    return x + d * rx * s, floor - ry * s


# ------------------------------------------------------------------ film props
def basketball(c, x, y, r=26, spin=0.):
    oval(c, x, y, r, r, "e07a2c")
    c.save(); c.translate(x, y); c.rotate(spin)
    c.set_source_rgb(*I.C("5a2a14")); c.set_line_width(max(1.5, r * .09))
    c.new_path(); c.arc(0, 0, r, 0, math.tau); c.stroke()
    c.move_to(-r, 0); c.line_to(r, 0); c.stroke()
    c.move_to(0, -r); c.line_to(0, r); c.stroke()
    c.new_path(); c.arc(-r * 1.25, 0, r * .85, -.85, .85); c.stroke()
    c.new_path(); c.arc(r * 1.25, 0, r * .85, math.pi - .85, math.pi + .85); c.stroke()
    c.restore()
    oval(c, x - r * .35, y - r * .4, r * .28, r * .16, "f7b07a")


def sock_ball(c, x, y, r=24, spin=0.):
    """Rosie's heart object: lumpy ball from Dad's striped socks, crooked stitches."""
    c.save(); c.translate(x, y); c.rotate(spin)
    c.new_path()
    for i in range(13):
        a = i / 12 * math.tau
        rr = r * (1 + .08 * math.sin(3 * a) + .05 * math.cos(5 * a))
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(a), rr * math.sin(a))
    c.close_path()
    I.fill_line(c, I.C("d8d2c6"), r * .08, I.C("8a8172"))
    c.save(); c.new_path(); c.arc(0, 0, r * 1.05, 0, math.tau); c.clip()
    for k, col in enumerate(("c4453f", "2f5e9e", "c4453f")):
        c.save(); c.rotate(-.5); box(c, -r * 1.3, -r * .75 + k * r * .55, r * 2.6, r * .22, col, 0); c.restore()
    c.restore()
    c.set_source_rgb(*I.C("3a3230")); c.set_line_width(max(1, r * .06))
    for k in range(5):                                       # crooked stitches
        a = -1.2 + k * .5
        px, py = r * .55 * math.cos(a), r * .55 * math.sin(a) + r * .1
        c.move_to(px - r * .12, py - r * .1 + (k % 2) * r * .05); c.line_to(px + r * .12, py + r * .1); c.stroke()
    c.restore()


def paper_plane(c, x, y, s=1., ang=0., text=None):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    poly(c, ((-46, 0), (46, -4), (-30, 18)), "f4f2ea")
    poly(c, ((-46, 0), (46, -4), (-24, -16)), "ffffff")
    line(c, ((-46, 0), (46, -4)), "b9b4a6", 2)
    if text:
        label(c, text, -4, -4, 13, "2879dc")
    c.restore()


def scoreboard(c, x, y, home, away, clock, w=420, live=True, left="HAWKS", right="OWLS"):
    """Hanging jumbotron / LED scoreboard centred at x, top y."""
    line(c, ((x - w * .3, y - 200), (x - w * .3, y)), "5b6273", 5)
    line(c, ((x + w * .3, y - 200), (x + w * .3, y)), "5b6273", 5)
    box(c, x - w / 2 - 10, y - 10, w + 20, w * .5 + 20, "2a2e3a", 14)
    box(c, x - w / 2, y, w, w * .5, "0f1220", 10)
    halo(c, x, y + w * .25, w * .7, w * .4, "ff5a3c", .18)
    label(c, left, x - w * .3, y + w * .08, int(w * .055), "e9eef2")
    label(c, right, x + w * .3, y + w * .08, int(w * .055), "e9eef2")
    label(c, str(home), x - w * .3, y + w * .23, int(w * .14), "ffcf3f")
    label(c, str(away), x + w * .3, y + w * .23, int(w * .14), "ffcf3f")
    box(c, x - w * .13, y + w * .15, w * .26, w * .14, "3a0d10", 6)
    label(c, clock, x, y + w * .22, int(w * .085), "ff4b3a")
    if live:
        box(c, x - w * .1, y + w * .37, w * .2, w * .085, "d8343a", 6)
        label(c, "LIVE", x, y + w * .412, int(w * .05), "ffffff")


def spider_cam(c, x, y, s=1., anchors=((0, 0), (2400, 0), (60, 560), (2340, 560)), snapped=None, ang=0.):
    """TV camera pod on four steel cables. snapped = index of the broken cable (drawn as a loose whip)."""
    for i, (ax, ay) in enumerate(anchors):
        if i == snapped:
            line(c, ((ax, ay), (ax + (x - ax) * .35, ay + 120), (ax + (x - ax) * .45, ay + 260)), "c9d1dc", 3)
            continue
        line(c, ((ax, ay), (x, y - 40 * s)), "9aa3b3", 2)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    box(c, -46, -52, 92, 22, "3c4250", 6)                     # rig plate
    box(c, -40, -30, 80, 56, "22262f", 10)                    # camera body
    box(c, 36, -18, 40, 32, "15171d", 6)                      # lens barrel
    oval(c, 78, -2, 12, 16, "3d6fd8")
    oval(c, 80, -6, 4, 5, "cfe0ff")
    box(c, -30, -24, 18, 8, "d8343a", 3)                      # tally light
    c.restore()


def tiers(c, y0, y1, seed=1, density=1., tint="0f1630", lit=.0):
    """Stadium tiers full of tiny cheering people (20,000 read as texture)."""
    rnd = random.Random(seed)
    gradient(c, 0, y0, W, y1 - y0, "121a36", "1d2647")
    y = y0 + 10
    while y < y1:
        k = (y - y0) / max(1, (y1 - y0))
        r = 4 + 7 * k
        box(c, 0, y + r * 1.2, W, max(2, r * .5), "2a3358", 0)
        x = rnd.uniform(0, r * 2)
        while x < W:
            col = rnd.choice(TOPS)
            box(c, x - r * .9, y + r * .6, r * 1.8, r * 1.4, col, r * .3)
            oval(c, x, y, r * .85, r * .85, "1b1820")
            if rnd.random() < .18:
                line(c, ((x - r * .6, y + r * .4), (x - r * 1.1, y - r * 1.2)), col, max(1, r * .35))
            x += r * 2.3 / density * rnd.uniform(.85, 1.2)
        y += r * 2.4
    c.set_source_rgba(*I.C(tint), .25 - lit); c.rectangle(0, y0, W, y1 - y0); c.fill()


def court_floor(c, y0=770, key_x=1750):
    gradient(c, 0, y0, W, H - y0, "e6b479", "c98f52")
    for x in range(-2400, 4801, 110):
        line(c, ((1200 + (x - 1200) * .35, y0), (x, H)), "d29d62", 2)
    for y in (y0 + 40, y0 + 120, y0 + 240, y0 + 420):
        line(c, ((0, y), (W, y)), "d6a368", 2)
    # painted key + three-point arc + half-court line (white)
    poly(c, ((key_x - 260, y0 + 60), (W, y0 + 60), (W, H), (key_x - 420, H)), "b8553a")
    line(c, ((key_x - 260, y0 + 60), (key_x - 420, H)), "f6efe2", 6)
    c.new_path(); c.save(); c.translate(key_x + 300, y0 + 330); c.scale(1.5, .55)
    c.arc(0, 0, 560, math.pi * .55, math.pi * 1.45); c.restore()
    c.set_source_rgb(*I.C("f6efe2")); c.set_line_width(6); c.stroke()
    line(c, ((380, y0), (160, H)), "f6efe2", 6)
    c.new_path(); c.save(); c.translate(270, y0 + 330); c.scale(1.6, .5); c.arc(0, 0, 180, 0, math.tau); c.restore()
    c.set_source_rgb(*I.C("f6efe2")); c.set_line_width(5); c.stroke()
    line(c, ((0, y0 + 30), (W, y0 + 30)), "f6efe2", 6)


def ad_boards(c, y=690, h=80, text="STATE CHAMPIONSHIP  •  FINAL  •  LIVE ON EVERY CHANNEL  •  "):
    box(c, 0, y, W, h, "151826", 0)
    gradient(c, 0, y + 6, W, h - 12, "1e2b6a", "283a8c")
    for k, x in enumerate(range(-200, W, 900)):
        label(c, text.strip(" •"), x + 450, y + h / 2, int(h * .38), "ffd257" if k % 2 else "ffffff")


# ------------------------------------------------------------------ arena (wide, toward the right hoop)
def arena(c, kind="final"):
    gradient(c, 0, 0, W, 700, "0b1024", "18203f")
    tiers(c, 150, 690, seed=3 if kind == "final" else 9)
    for x in range(120, W, 300):                                 # roof light rig
        halo(c, x, 40, 140, 70, "fff1c8", .55)
        oval(c, x, 40, 34, 12, "fffbe8")
    line(c, ((0, 70), (W, 70)), "3d4560", 8)
    # VIP glass box (left upper stands)
    box(c, 140, 230, 520, 210, "c9a24a", 12)
    gradient(c, 152, 242, 496, 186, "6f8fb8", "3c5679")
    halo(c, 400, 335, 260, 110, "ffe8b0", .35)
    line(c, ((152, 300), (648, 300)), "a7c3e0", 2)
    label(c, "VIP", 400, 222, 26, "ffd257")
    ad_boards(c, text="STATE CHAMPIONSHIP  •  FINAL  •  LIVE" if kind == "final" else "GROUP GAME  •  LIVE ON TV")
    court_floor(c)
    A_(HOOP, c, 2230, F, -1)
    halo(c, 1200, 980, 1300, 360, "fff0cc", .18)


def stands(c):
    """Close angle on the student section: steep seat rows with rails, people drawn per shot."""
    gradient(c, 0, 0, W, H, "121a36", "222c52")
    tiers(c, 0, 560, seed=21, density=1.1)
    for k, y in enumerate((620, 760, 900, 1040)):
        box(c, 0, y, W, 140, ("2e3863", "34406e", "3a477a", "414f86")[k], 0)
        box(c, 0, y, W, 16, "56639a", 0)
        for x in range(30, W, 130):
            box(c, x, y - 34 + k * 0, 100, 36, "c4453f", 8)
    box(c, 0, 1130, W, 220, "151826", 0)
    gradient(c, 0, 1140, W, 70, "1e2b6a", "283a8c")
    label(c, "STUDENT SECTION", 1200, 1176, 34, "ffd257")
    line(c, ((0, 1120), (W, 1120)), "b9c2d6", 8)


def vip(c):
    """Inside Crane's glass box: dark wood, gold trim, the lit arena below through the glass."""
    gradient(c, 0, 0, W, H, "141a2e", "1f2740")
    box(c, 180, 140, 2040, 760, "c9a24a", 10)
    gradient(c, 192, 152, 2016, 736, "0d1328", "1b2448")
    c.save(); c.rectangle(192, 152, 2016, 736); c.clip()
    tiers(c, 330, 700, seed=5)
    gradient(c, 192, 700, 2016, 188, "e6b479", "c98f52")
    halo(c, 1200, 760, 900, 200, "fff0cc", .3)
    c.set_source_rgba(.75, .85, 1, .10); c.rectangle(192, 152, 2016, 736); c.fill()
    for x in (500, 1300):
        c.move_to(x, 152); c.line_to(x + 90, 152); c.line_to(x - 210, 888); c.line_to(x - 300, 888); c.close_path()
        c.set_source_rgba(1, 1, 1, .06); c.fill()
    c.restore()
    for x in (700, 1200, 1700):
        box(c, x - 6, 150, 12, 740, "c9a24a", 2)
    gradient(c, 0, 900, W, H - 900, "3a2a2a", "2a1d1f")
    for y in (960, 1040, 1160, 1300):
        line(c, ((0, y), (W, y)), "4a3434", 2)
    box(c, 140, 880, 2120, 30, "5a3f30", 6)                       # counter ledge under the glass
    for x, col in ((320, "e8e1cf"), (2080, "e8e1cf")):           # leather armchairs at the edges
        box(c, x - 120, 960, 240, 150, "4b2d2a", 26)
        box(c, x - 140, 900, 280, 90, "5b3632", 30)
    halo(c, 1200, 300, 900, 300, "ffd598", .12)


# ------------------------------------------------------------------ school gym
def gym(c):
    gradient(c, 0, 0, W, 820, "efe4cf", "e0d1b6")
    for x in range(160, W, 420):                                  # high windows
        box(c, x, 110, 300, 150, "d8c9ab", 10)
        K.sky(c, x + 10, 120, 280, 130, "day")
        line(c, ((x + 150, 120), (x + 150, 250)), "d8c9ab", 8)
    box(c, 0, 300, W, 22, "3f6fb2", 0)
    box(c, 860, 360, 680, 150, "2f5e9e", 12)
    label(c, "GO HAWKS!", 1200, 435, 72, "ffd257")
    for x in range(0, W, 60):
        line(c, ((x, 540), (x, 820)), "e6d6bb", 2)
    box(c, 0, 800, W, 24, "c9b593", 0)
    A_(BLEACH, c, 420, 1000, 1, {"view": "3/4"}, s=S * 1.05)
    gradient(c, 0, 820, W, H - 820, "ecc68f", "d6a565")
    for x in range(-2400, 4801, 110):
        line(c, ((1200 + (x - 1200) * .35, 820), (x, H)), "ddb47a", 2)
    line(c, ((0, 880), (W, 880)), "f6efe2", 6)
    line(c, ((1200, 820), (1200, H)), "f6efe2", 6)
    c.new_path(); c.save(); c.translate(1200, 1080); c.scale(1.6, .45); c.arc(0, 0, 200, 0, math.tau); c.restore()
    c.set_source_rgb(*I.C("f6efe2")); c.set_line_width(5); c.stroke()
    A_(HOOP, c, 2320, 1010, -1, s=S * .8)


# ------------------------------------------------------------------ driveway (neighbour left, Ben's garage right)
DRIVE_HOOP_X = 1530


def driveway(c, tod="day"):
    K.sky(c, 0, 0, W, 990, tod)
    for x in range(-60, W, 170):
        oval(c, x, 760, 140, 70, "8fae87" if tod == "day" else "7f8f7a")
    # neighbour house (Mr. Ortiz) with the kitchen window
    box(c, -20, 330, 860, 640, "d8c2a4", 10)
    poly(c, ((-60, 340), (410, 130), (880, 340)), "7d5a5a")
    for y in range(380, 960, 40):
        line(c, ((-20, y), (840, y)), "c6ad8e", 2)
    K.window(c, 470, 470, 250, 200, tod)
    K.door(c, 190, 970, "7b5b4f")                                   # door left of the kitchen window, no overlap
    # Ben's house + garage
    box(c, 1700, 300, 760, 680, "c9d3dc", 10)
    poly(c, ((1650, 312), (2080, 120), (2500, 312)), "4e5d78")
    for y in range(350, 970, 40):
        line(c, ((1700, y), (2460, y)), "b7c2cc", 2)
    box(c, 1760, 560, 560, 410, "eef1f4", 8)
    for y in range(590, 960, 60):
        line(c, ((1770, y), (2310, y)), "c9d1da", 4)
    K.window(c, 1830, 370, 170, 130, tod)
    K.window(c, 2120, 370, 170, 130, tod)
    # lawn + driveway concrete
    gradient(c, 0, 960, W, H - 960, "86ad6c", "6d955a")
    poly(c, ((1200, 970), (2400, 970), (2400, H), (900, H)), "c9c4bb")
    for k in range(1, 6):
        line(c, ((1200 - 60 * k, 970 + 76 * k), (2400, 970 + 76 * k)), "b5afa4", 3)
    for x in (880, 1080):
        BUSH.draw(c, x, 975, S, 1, {})
    A_(HOOP, c, DRIVE_HOOP_X, F + 40, -1)                           # pole behind (garage side), rim faces the players
    if tod == "night":
        c.set_source_rgba(*I.C("1c2654"), .55); c.paint()
        box(c, 1990, 520, 80, 30, "3b3f48", 6)                       # floodlight over the garage
        c.move_to(2000, 545); c.line_to(2060, 545); c.line_to(2400, H); c.line_to(1100, H); c.close_path()
        c.set_source_rgba(1, .95, .77, .16); c.fill()
        halo(c, 1700, 1100, 800, 380, "ffe2a0", .45)
        halo(c, 2030, 540, 120, 60, "fff7dc", .9)
        for x, y, w, h in ((470, 470, 250, 200), (2120, 370, 170, 130)):
            box(c, x, y, w, h, "ffd98c", 4)
    elif tod == "dusk":
        c.set_source_rgba(*I.C("aa645f"), .16); c.paint()
        halo(c, 1900, 300, 900, 500, "ffc58b", .35)


# ------------------------------------------------------------------ locker room + hallway
def locker_room(c):
    gradient(c, 0, 0, W, 1000, "cfd9df", "b8c6cf")
    for x in range(0, W, 80):
        line(c, ((x, 0), (x, 1000)), "c2ced5", 2)
    for y in range(0, 1000, 80):
        line(c, ((0, y), (W, y)), "c2ced5", 2)
    for x in (360, 1000, 1640, 2280):
        A_(LOCK, c, x, 1000, 1, {"open": 0}, s=S * 1.12)
    box(c, 0, 990, W, 18, "8d9aa4", 0)
    gradient(c, 0, 1000, W, H - 1000, "9aa7b1", "7d8a95")
    for x in range(-600, 3001, 200):
        line(c, ((1200 + (x - 1200) * .6, 1000), (x, H)), "8b97a1", 2)
    box(c, 840, 120, 720, 110, "2f5e9e", 10)
    label(c, "HAWKS — ONE TEAM", 1200, 175, 54, "ffffff")
    for x in (560, 1840):
        halo(c, x, 60, 260, 80, "fffbe8", .5)


def locker_bench(c, x, w=900, y=1040):
    for dx in (60, w - 90):
        box(c, x + dx, y + 20, 30, F + 60 - y - 20, "6b5240", 4)
    box(c, x, y, w, 30, "b98b5c", 8)
    line(c, ((x + 10, y + 8), (x + w - 10, y + 8)), "d9ac7a", 3)


def hallway(c):
    gradient(c, 0, 0, W, 1000, "f2e6cf", "e3d2b2")
    box(c, 0, 640, W, 360, "e0caa6", 0)
    for x in (300, 1300, 2300):
        A_(LOCK, c, x, 1000, 1, {"open": 0}, s=S * 1.05)
    K.door(c, 820, 1000, "a77b60", glass=True)
    K.poster(c, 1660, 260, 240, 170, "PROM?", "c4569a")
    K.poster(c, 1960, 300, 200, 140, "PAPER", "2fb3a6")
    K.clock(c, 1180, 230)
    box(c, 0, 990, W, 18, "b59a76", 0)
    gradient(c, 0, 1000, W, H - 1000, "d8c6a5", "c2ab86")
    for x in range(-600, 3001, 240):
        line(c, ((1200 + (x - 1200) * .6, 1000), (x, H)), "c8b593", 2)


# ------------------------------------------------------------------ hotel room 40th floor (night)
def hotel(c):
    gradient(c, 0, 0, W, H, "1a2142", "232b4e")
    box(c, 200, 110, 1500, 860, "3b4366", 8)
    K.sky(c, 214, 124, 1472, 832, "night")
    rnd = random.Random(40)
    for k in range(34):                                            # city 40 floors below: towers with lit windows
        bx = 214 + rnd.uniform(-40, 1440); bw = rnd.uniform(60, 150); bh = rnd.uniform(160, 560)
        box(c, bx, 956 - bh, bw, bh, rnd.choice(("1c2447", "222b52", "28325c")), 2)
        for wy in range(int(956 - bh + 14), 950, 22):
            for wx in range(int(bx + 8), int(bx + bw - 8), 16):
                if rnd.random() < .45:
                    box(c, wx, wy, 7, 9, rnd.choice(("ffd98c", "ffe9b8", "9fc3ff")), 1)
    halo(c, 1200, 950, 700, 120, "ff9a5a", .25)                     # far stadium glow
    for x in (950,):
        box(c, x - 8, 124, 16, 832, "3b4366", 2)
    for x, d in ((150, 1), (1650, -1)):                               # heavy curtains
        poly(c, ((x, 90), (x + 140 * d, 90), (x + 110 * d, 990), (x - 10 * d, 990)), "6a4e7a")
    gradient(c, 0, 990, W, H - 990, "4b3f5c", "3a3049")
    for y in (1040, 1120, 1230):
        line(c, ((0, y), (W, y)), "54476a", 2)
    halo(c, 1980, 760, 420, 380, "ffc37a", .55)                     # desk lamp pool
    A_(DESK, c, 1980, F, -1)
    top = F - DESK.meta["contacts"]["top"][1] * S
    box(c, 1960, top - 190, 14, 190, "c9a24a", 3)
    poly(c, ((1920, top - 230), (2014, top - 230), (2040, top - 180), (1894, top - 180)), "ffdf9e")
    halo(c, 1967, top - 160, 160, 90, "fff0c8", .8)


# ------------------------------------------------------------------ parking lot (night) outside the semifinal arena
def parking(c):
    K.sky(c, 0, 0, W, 800, "night")
    box(c, 0, 260, 1500, 540, "38405e", 8)                         # arena wall
    for x in range(40, 1500, 120):
        box(c, x, 300, 70, 420, "404a6c", 4)
    box(c, 260, 170, 980, 110, "2a3150", 10)
    label(c, "CITY ARENA", 750, 226, 70, "ff6b4a")
    halo(c, 750, 226, 500, 90, "ff6b4a", .25)
    gradient(c, 0, 800, W, H - 800, "3a3d4a", "2c2e38")
    for x in range(-400, 3000, 300):
        line(c, ((x, 820), (x - 220, H)), "d6d0a8", 5)
    for x in (300, 1650, 2250):
        A_(LPOST, c, x, 900, 1, {"on": 1}, s=S * .55)
        halo(c, x + 1.58 * S * .55, 900 - 4.96 * S * .55 + 20, 300, 420, "ffd08a", .35)


# ------------------------------------------------------------------ school roof (day) + night kitchen
def roof(c):
    K.sky(c, 0, 0, W, 1000, "day")
    rnd = random.Random(7)
    for k in range(26):                                          # far town
        bx = rnd.uniform(-40, W); bw = rnd.uniform(90, 200); bh = rnd.uniform(60, 220)
        box(c, bx, 760 - bh, bw, bh, rnd.choice(("c9b9a6", "b9a99a", "d6c7b4", "a9b4c0")), 4)
        poly(c, ((bx - 10, 760 - bh), (bx + bw / 2, 720 - bh), (bx + bw + 10, 760 - bh)), rnd.choice(("9a5a4a", "7d5a5a", "5d6a7d")))
    gradient(c, 0, 760, W, 260, "9cc386", "86ad6c")                 # school yard far below
    for x in range(-200, W, 260):
        TREE.draw(c, x, 800, S * .35, 1, {})
    oval(c, 1880, 905, 78, 22, "e8eef4"); oval(c, 1880, 903, 64, 15, "5cc3e8")   # kiddie pool
    halo(c, 1880, 900, 120, 40, "ffffff", .25)
    box(c, 0, 990, W, 40, "b8b2a8", 4)                               # parapet
    line(c, ((0, 992), (W, 992)), "d8d2c8", 4)
    gradient(c, 0, 1030, W, H - 1030, "a9a39a", "8f897f")            # gravel roof
    rnd = random.Random(3)
    for k in range(260):
        oval(c, rnd.uniform(0, W), rnd.uniform(1040, H), 3, 2, "7d776e")
    box(c, 140, 820, 230, 210, "8d939c", 8); box(c, 170, 850, 170, 60, "6e747d", 6)   # AC unit
    for x in range(180, 340, 22):
        line(c, ((x, 925), (x, 1010)), "6e747d", 3)


def kitchen_night(c):
    LS.kitchen(c)
    c.set_source_rgba(*I.C("1c2654"), .58); c.paint()
    halo(c, 1290, 640, 520, 420, "ffc37a", .55)                       # pendant lamp pool
    halo(c, 1290, 400, 90, 50, "fff0c8", .9)


@lru_cache(maxsize=32)
def bake(name):
    sf = I.surf(W, H)
    c = cairo.Context(sf)
    {"arena": arena, "arena_semi": lambda c: arena(c, "semi"), "stands": stands, "vip": vip, "gym": gym,
     "driveway": driveway, "driveway_dusk": lambda c: driveway(c, "dusk"), "driveway_night": lambda c: driveway(c, "night"),
     "locker": locker_room, "roof": roof, "kitchen_night": kitchen_night, "hallway": hallway, "hotel": hotel, "parking": parking,
     "kitchen": LS.kitchen, "bedroom": lambda c: LS.bedroom(c), "bedroom_night": lambda c: LS.bedroom(c, night=True),
     "classroom": LS.classroom, "soccer": LS.soccer, "studio": LS.studio}[name](c)
    return I.to_pil(sf).convert("RGB")


if __name__ == "__main__":
    import sys
    from PIL import Image
    names = sys.argv[1:] or ["arena", "stands", "vip", "gym", "driveway", "driveway_night", "locker", "hallway", "hotel", "parking"]
    w, h = 480, 270
    out = Image.new("RGB", (w * 4, h * math.ceil(len(names) / 4)))
    for i, n in enumerate(names):
        out.paste(bake(n).resize((w, h)), ((i % 4) * w, (i // 4) * h))
    out.save(sys.argv[0].replace("nm_sets.py", "out/sets_sheet.jpg"), quality=85)
    print("ok")
