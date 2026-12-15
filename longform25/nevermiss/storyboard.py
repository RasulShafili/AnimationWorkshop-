"""One keyframe per beat of the Never-Miss film → out/storyboard.jpg (+ big panels in out/sb/)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from PIL import Image, ImageDraw, ImageFont

from nm_cast import A, I, K, PPM, HEIGHT, draw
import nm_sets as S
from sets_kit import box, oval, poly, line, label, halo
import camera as CM
import autoqa as QA
from longform25.assetlib import interact as IT
from longform25.assetlib.home import bed as BED
from longform25.assetlib.school import class_desk as CDESK
from longform25.assetlib.home import chair as CHAIR
from longform25.assetlib.vehicles import sedan as SEDAN, school_bus as BUS
import importlib.util as _u
_sp = _u.spec_from_file_location('nm_lines', HERE / 'lines.py'); _m = _u.module_from_spec(_sp); _sp.loader.exec_module(_m)
L = _m.L

F = K.FLOOR
WORDS = {key: words for _, key, speaker, words in L if speaker != "N"}
OUT = HERE / "out"
(OUT / "sb").mkdir(parents=True, exist_ok=True)
R = A.to_reach


def speak(c, key, target, x, y, size=44):
    if isinstance(target, dict):
        hx, hy, r = target["head"]
        sx, sy = c.user_to_device(hx, hy)
        radius = math.dist((sx, sy), c.user_to_device(hx + r, hy))
        dx, dy = x - sx, y - sy
        n = math.hypot(dx, dy) or 1
        tail = (sx + dx / n * radius * 1.07, sy + dy / n * radius * 1.07)
    else:
        tail = c.user_to_device(*target)
    c.save(); c.identity_matrix()
    words = WORDS[key]
    I.bubble(c, words, len(words.split()), x, y, tail, 5, size=size, maxw=640)
    c.restore()


def relaxed(d=0, emo="neutral", **over):
    return A.merge(A.merge(A.offer(d), emo=emo, reach={}, mouth=0, lean=0), **over)


def hm(who):
    return HEIGHT[who] / PPM


def sit(asset, c, x, who, d, ground=F, pose=None, **kw):
    IT.sit_on(asset, c, x, ground, PPM, who, d, height=hm(who), pose=pose, **kw)


def hands(who, x, floor, **pts):
    """reach dict from world points: hands('BEN', x, F, r=(wx, wy))."""
    return {k: R(x, floor, HEIGHT[who], v) for k, v in pts.items()}


def shooter(who, x, floor, d, emo="smile", up=1.12, **over):
    """Ball held above the head, both hands, ready to release."""
    h = HEIGHT[who]
    return A.merge(relaxed(d, emo), look=(.7 * d, -.5), arms_back=True,
                   reach={"l": (-.20 + .06 * d, -up), "r": (.20 + .06 * d, -up)}, **over)


def thrower(who, x, floor, d, emo="happy", **over):
    """Follow-through: throwing arm up and forward, other arm back."""
    near, far = ("r", "l") if d > 0 else ("l", "r")
    return A.merge(relaxed(d, emo), look=(.8 * d, -.3),
                   reach={near: (.42 * d, -1.02), far: (-.30 * d, -.62)}, **over)


def arc(c, a, b, lift, col="ffffff", dash=True, w=5):
    (x0, y0), (x1, y1) = a, b
    mx, my = (x0 + x1) / 2, min(y0, y1) - lift
    c.save()
    if dash:
        c.set_dash([18, 14])
    c.move_to(x0, y0); c.curve_to(mx - (x1 - x0) * .1, my, mx + (x1 - x0) * .1, my, x1, y1)
    c.set_source_rgba(*I.C(col), .85); c.set_line_width(w); c.stroke()
    c.restore()


def impact(c, x, y, r=40, col="ffd257"):
    for k in range(8):
        a = k / 8 * math.tau
        line(c, ((x + r * .6 * math.cos(a), y + r * .6 * math.sin(a)), (x + r * 1.3 * math.cos(a), y + r * 1.3 * math.sin(a))), col, 5)


def zzz(c, x, y):
    for k, s in enumerate((26, 34, 44)):
        label(c, "z", x + k * 34, y - k * 42, s, "e9eef2")


def paper(c, x, y, w, h, lines_, ang=0., size=22, col="fbfbf6"):
    c.save(); c.translate(x, y); c.rotate(ang)
    box(c, -w / 2, -h / 2, w, h, col, 4)
    for i, t in enumerate(lines_):
        label(c, t, 0, -h / 2 + size * 1.2 + i * size * 1.35, size, "2b2b41")
    c.restore()


def heart(c, x, y, s=12, col="e8506e"):
    c.move_to(x, y + s)
    c.curve_to(x - s * 1.6, y - s * .2, x - s * .7, y - s * 1.4, x, y - s * .5)
    c.curve_to(x + s * .7, y - s * 1.4, x + s * 1.6, y - s * .2, x, y + s)
    c.set_source_rgb(*I.C(col)); c.fill()


def phone_in(c, rig, side, w=46, text=None):
    x, y = rig["hands"][side]
    box(c, x - w / 2, y - w * 1.9, w, w * 1.9, "22252f", 8)
    box(c, x - w / 2 + 5, y - w * 1.9 + 7, w - 10, w * 1.9 - 14, "7fb6ff", 4)
    oval(c, x - w * .2, y - w * 1.6, 5, 5, "d8343a")


def window_person(c, who, rect, x, floor, pose, scale=1):
    c.save(); c.rectangle(*rect); c.clip()
    rig = draw(c, who, x, floor, pose, scale=scale, shadow=False)
    c.restore()
    return rig


def limo(c, x, y, s=1.):
    """White stretch limo, side view, centred at x, wheels on y."""
    c.save(); c.translate(x, y); c.scale(s, s)
    halo(c, 0, 0, 760, 40, "554050", .3)
    box(c, -700, -230, 1400, 170, "f4f4f0", 40)
    poly(c, ((-560, -230), (-470, -330), (480, -330), (590, -230)), "eeeee8")
    for k in range(6):
        box(c, -450 + k * 160, -315, 140, 80, "2d3445", 10)
    line(c, ((-690, -140), (690, -140)), "d8c48a", 5)
    for wx in (-480, 480):
        oval(c, wx, -45, 70, 70, "22252f"); oval(c, wx, -45, 34, 34, "c9ccd2")
    oval(c, 690, -170, 18, 12, "fff3c4")
    c.restore()


def lawn_chair(c, x, y=F):
    for dx in (-70, 70):
        line(c, ((x + dx, y), (x - dx * .7, y - 150)), "c9ccd2", 8)
    box(c, x - 90, y - 165, 180, 26, "3f9a55", 8)
    poly(c, ((x - 90, y - 160), (x - 140, y - 380), (x - 80, y - 390), (x - 40, y - 160)), "3f9a55")
    return (x, y - 150)


def laundry_basket(c, x, y=F, s=1.):
    poly(c, ((x - 80 * s, y - 130 * s), (x + 80 * s, y - 130 * s), (x + 64 * s, y), (x - 64 * s, y)), "e9e2d2")
    for k in range(4):
        line(c, ((x - 70 * s, y - 100 * s + k * 28 * s), (x + 70 * s, y - 100 * s + k * 28 * s)), "c9bfa8", 3)
    oval(c, x, y - 130 * s, 80 * s, 12 * s, "cdbfa2")


def bin_(c, x, y=F, s=1.):
    poly(c, ((x - 44 * s, y - 110 * s), (x + 44 * s, y - 110 * s), (x + 34 * s, y), (x - 34 * s, y)), "8e9aa6")
    oval(c, x, y - 110 * s, 44 * s, 9 * s, "5d6673")


def stands_crowd(c, x0, x1, seed=3, mood="cheer"):
    K.crowd_layers(c, x0, x1, 900, rows=2, seed=seed, tod="night", mood=mood)


# ------------------------------------------------------------------ c01 cold open: final, 0:03, Ben holding the ball
def c01(c):
    S.scoreboard(c, 1200, 70, 58, 58, "0:03", w=440)
    crane = window_person(c, "CRANE", (152, 242, 496, 186), 400, 520, A.merge(A.shout(.2, 1, True), look=(.8, .3)), scale=.55)
    draw(c, "TOMMY", 1530, F, A.merge(A.reach_up(-1, "angry", -1.1), look=(-.8, -.4)), jersey="4")
    ben = draw(c, "BEN", 1180, F, shooter("BEN", 1180, F, 1, emo="neutral"), jersey="23")
    hx = (ben["hands"]["l"][0] + ben["hands"]["r"][0]) / 2
    S.basketball(c, hx, min(ben["hands"]["l"][1], ben["hands"]["r"][1]) - 30, 34)
    speak(c, "c01_c1", (520, 420), 560, 150)


# ------------------------------------------------------------------ c02 origin
def c02a(c):
    bin_(c, 1380, F, 1.2)
    mom = draw(c, "MOM", 1660, F, A.merge(A.hands_on_hips(-1, "angry"), look=(-.9, .1)))
    hx, hy, r = mom["head"]
    oval(c, hx + 30, hy - r - 30, 22, 20, "f4f2ea"); impact(c, hx + 10, hy - r, 34)
    for k in range(3):
        oval(c, 1300 + k * 70, F - 60 - k * 20, 18, 16, "f4f2ea")             # earlier misses on the floor
    draw(c, "BEN", 1000, F, A.merge(A.cower(.1, 1), look=(.9, -.3)))


def c02b(c):
    rect = (470, 470, 250, 200)
    ortiz = window_person(c, "ORTIZ", rect, 600, 900, A.merge(A.shout(.3, 1, True), emo="angry", look=(.8, .2)), scale=.9)
    for k, (dx, dy) in enumerate(((-60, -40), (40, 30), (80, -70), (-30, 60), (10, -10))):   # glass hole + shards
        line(c, ((620, 560), (620 + dx * 1.6, 560 + dy * 1.4)), "ffffff", 3)
    oval(c, 620, 560, 30, 30, "2a2e3a"); S.basketball(c, 640, 575, 22)
    ben = draw(c, "BEN", 1250, F, A.merge(A.hands_on_head(.1, -1, "shock"), look=(-.9, -.3)))
    arc(c, (1180, F - 470), (650, 570), 260)


def c02c(c):
    rosie = draw(c, "ROSIE", 1700, F, A.merge(A.offer(-1, -.58, .36), emo="smile", look=(-.8, -.2)))
    x, y = rosie["hands"]["r"] if rosie["hands"]["r"][0] < rosie["hands"]["l"][0] else rosie["hands"]["l"]
    S.sock_ball(c, x - 10, y - 26, 30)
    draw(c, "BEN", 1320, F, A.merge(relaxed(1, "shock"), look=(.9, .2)))
    speak(c, "c02_r1", rosie, 1250, 200)


def c02d(c):
    ben = draw(c, "BEN", 1500, F, A.merge(thrower("BEN", 1500, F, -1, "happy"), look=(.9, -.1)))   # looks AWAY
    laundry_basket(c, 520, F, 1.2)
    S.sock_ball(c, 522, F - 170, 22)
    arc(c, ben["hands"]["l"], (522, F - 175), 220)
    rosie = draw(c, "ROSIE", 1950, F, A.merge(A.cheer(.2, -1), look=(-.8, -.2)))
    speak(c, "c02_r2", rosie, 1350, 200)


# ------------------------------------------------------------------ c03 fun + crush
def c03a(c):
    xs = (1550, 1730, 1910, 2090)
    for k, x in enumerate(xs):
        kid = draw(c, "KID", x, F, A.merge(A.recoil(-1), emo="shock", look=(-.8, -.2)), scale=.96)
        hx, hy, r = kid["head"]; impact(c, hx - r, hy + r * 1.6, 26)
    pts = [(860, F - 470), (1300, 300), (2050, 520), (1600, 760), (1980, 860)]
    c.save(); c.set_dash([18, 14]); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.set_source_rgba(1, 1, 1, .85); c.set_line_width(5); c.stroke(); c.restore()
    oval(c, 1980, 860, 30, 30, "d8343a")
    draw(c, "BEN", 820, F, thrower("BEN", 820, F, 1))
    maya = draw(c, "MAYA", 420, F, A.merge(relaxed(1, "smile"), look=(.8, -.1), reach={"r": (.26, -.70)}))
    phone_in(c, maya, "r")


def c03b(c):
    sit(CDESK, c, 820, "BEN", 1, pose=A.merge(relaxed(1, "smile"), look=(.8, -.2)))
    sit(CDESK, c, 1560, "MAYA", -1, pose=A.merge(relaxed(-1, "blush"), look=(-.8, -.1)))
    S.paper_plane(c, 1360, F - 250, 1.1, .1, "Hi")
    arc(c, (1000, F - 330), (1330, F - 250), 140)
    paper(c, 1400, F - 330, 150, 80, ["Show off."], ang=-.08, size=24)
    heart(c, 1450, F - 310, 9)


def c03c(c):
    omar = draw(c, "OMAR", 960, F, A.merge(A.refuse(.1, 1), look=(.8, -.1)))
    ben = draw(c, "BEN", 1350, F, A.merge(A.offer(-1), emo="smile", look=(-.8, -.1)))
    S.basketball(c, 1180, F - 20, 30)
    speak(c, "c03_o2", omar, 720, 240)


# ------------------------------------------------------------------ c04 bigger
def c04a(c):
    sit(CHAIR, c, 760, "OMAR", 1, pose=A.merge(relaxed(1, "neutral"), blink=1, look=(0, .3)))
    paper(c, 905, F - 420, 110, 80, ["5,222"], ang=.35, size=26)
    zzz(c, 880, F - 640)
    ben = draw(c, "BEN", 1450, F, thrower("BEN", 1450, F, 1, "smile"))
    rim = S.hoop_rim(S.DRIVE_HOOP_X, 1, F + 40)
    S.basketball(c, rim[0], rim[1] + 30, 26)


def c04b(c):
    limo(c, 640, 1250, .75)
    crane = draw(c, "CRANE", 1250, F, A.merge(A.offer(1, -.55, .38), emo="smile", look=(.8, -.1)))
    x, y = crane["hands"]["r"]
    paper(c, x + 40, y - 30, 120, 160, ["CONTRACT", "$10,000,000"], size=14)
    draw(c, "BEN", 1760, F, A.merge(relaxed(-1, "shock"), look=(-.8, -.2)))
    draw(c, "DAD", 2020, F, A.merge(relaxed(-1, "shock"), look=(-.8, -.2)))
    speak(c, "c04_c1", crane, 900, 200)


def c04c(c):
    S.LS.kitchen_table(c)
    seat = K.MARKS["kitchen"]["seats"]["chair"]
    mom = draw(c, "MOM", seat[0], F, K.seated_pose(seat, F, HEIGHT["MOM"],
         A.merge(relaxed(1, "shock"), look=(.4, .4), reach={"l": (-.02, -.78), "r": (.26, -.78)})))
    (lx, ly), (rx, ry) = mom["hands"]["l"], mom["hands"]["r"]
    paper(c, (lx + rx) / 2, min(ly, ry) - 40, 150, 110, ["CONTRACT", "$10,000,000"], size=16)
    ben = draw(c, "BEN", 1560, F, A.merge(relaxed(-1, "neutral"), look=(-.8, -.1)))
    dad = draw(c, "DAD", 1900, F, A.merge(A.hand_on_shoulder(1900, 1560, F, HEIGHT["DAD"], HEIGHT["BEN"]),
                                          emo="sad", look=(-.8, -.1)))
    speak(c, "c04_d1", dad, 1350, 200)


# ------------------------------------------------------------------ c05 the turn
def c05a(c):
    S.scoreboard(c, 1200, 70, 112, 6, "4:12", w=440)
    draw(c, "OMAR", 1850, F, A.merge(A.reach_up(-1, "sad", -1.1), look=(-.8, -.2)), jersey="7")
    ben = draw(c, "BEN", 900, F, A.merge(A.talk(.2, -1, .4), emo="smile", look=(-.9, -.2),
                                        reach={"l": (-.38, -1.0), "r": (.30, -.90)}), jersey="23")
    arc(c, (ben["hands"]["r"][0], ben["hands"]["r"][1]), S.hoop_rim(2230, -1), 260)
    S.basketball(c, *S.hoop_rim(2230, -1), 26)
    draw(c, "TOMMY", 1450, F, A.merge(A.slump(-1), look=(-.6, .2)), jersey="4")


def c05b(c):
    SEDAN.draw(c, 1150, 1080, PPM, 1, {})
    BUS.draw(c, 2450, 1000, PPM * .8, -1, {})
    window_person(c, "BEN", (1960, 560, 200, 150), 2060, 900, A.merge(relaxed(-1, "sad"), look=(-.8, .1)), .8)
    tmom = draw(c, "TMOM", 820, 1180, A.merge(A.hand_on_shoulder(820, 620, 1180, HEIGHT["TMOM"], HEIGHT["TOMMY"]),
                                              emo="sad", look=(-.8, .1)))
    tommy = draw(c, "TOMMY", 620, 1180, A.wipe_tears(.2, 1), jersey="4")
    speak(c, "c05_t1", tommy, 560, 260)


# ------------------------------------------------------------------ c06 the cost
def c06a(c):
    S.locker_bench(c, 600, 1200)
    paper(c, 1150, 1040, 160, 60, ["7"], size=34, col="3f9a55")              # Omar's jersey on the bench
    omar = draw(c, "OMAR", 900, F + 60, A.merge(A.shout(.2, 1, True), look=(.9, -.1)))
    ben = draw(c, "BEN", 1450, F + 60, A.merge(A.arms_crossed(-1, "angry"), look=(-.9, .0)))
    speak(c, "c06_b1", ben, 1350, 200)


def c06b(c):
    maya = draw(c, "MAYA", 900, F, A.merge(A.look_down_shame(-1), emo="sad", look=(-.6, .3),
                                           reach={"l": (-.18, -.55), "r": (.05, -.55)}))
    x, y = maya["hands"]["l"]
    box(c, x - 10, y - 50, 70, 90, "2fb3a6", 6)
    ben = draw(c, "BEN", 1500, F, A.merge(relaxed(-1, "neutral"), look=(.4, .3), reach={"l": (-.22, -.66)}))
    phone_in(c, ben, "l")
    speak(c, "c06_y1", maya, 620, 260)


def c06c(c):
    for k, x in enumerate((1700, 1900, 2150)):
        draw(c, "KID", x, 1100, A.merge(A.cheer(.3 + k, -1), look=(-.5, -.2)), scale=.55)
    rosie = draw(c, "ROSIE", 1400, F + 40, A.merge(relaxed(-1, "sad"), look=(-.9, .1),
                 reach={"l": (-.18, -.45), "r": (.18, -.45)}), jersey="9")
    halo(c, 1000, 975, 220, 60, "ffffff", .15)


# ------------------------------------------------------------------ c07 low point
def c07(c):
    BED.draw(c, 760, F, PPM, 1, {})
    seat = (900, F - BED.meta["contacts"]["mattress"][1] * PPM)
    p = K.seated_pose(seat, F, HEIGHT["BEN"], A.merge(relaxed(1, "sad"), look=(.8, .2),
                      reach={"r": (.40, -.78), "l": (-.05, -.42)}))
    ben = draw(c, "BEN", seat[0], F, p)
    bin_(c, 1500, F, 1.1)
    S.sock_ball(c, 1500, F - 112, 22)
    arc(c, ben["hands"]["r"], (1500, F - 130), 160)
    top = F - S.DESK.meta["contacts"]["top"][1] * PPM
    paper(c, 1900, top - 12, 200, 24, [""], size=10)
    line(c, ((1990, top - 30), (2050, top - 10)), "e8b84a", 6)
    box(c, 640, seat[1] - 30, 46, 80, "22252f", 6); box(c, 645, seat[1] - 24, 36, 66, "7fb6ff", 3)


# ------------------------------------------------------------------ c08 climax
def c08a(c):
    stands_crowd(c, 0, 2400, seed=12, mood="shock")
    rosie = draw(c, "ROSIE", 1050, 1120, A.merge(A.cower(.1, 1), look=(.6, -.7)))
    maya = draw(c, "MAYA", 1380, 1120, A.merge(A.recoil(-1), emo="scared", look=(-.4, -.8)))
    paper(c, 880, 980, 220, 100, ["BEN = MY", "BROTHER"], ang=-.25, size=26)
    S.spider_cam(c, 1250, 470, 2.4, anchors=((0, 0), (2400, 0), (2400, 300), (0, 300)), snapped=0, ang=.5)
    for k in range(3):
        c.new_path(); c.arc(1250, 470, 230 + 40 * k, 3.6, 4.4)
        c.set_source_rgba(1, 1, 1, .6 - .15 * k); c.set_line_width(5); c.stroke()


def c08b(c):
    S.scoreboard(c, 1200, 70, 58, 58, "0:03", w=440)
    S.spider_cam(c, 520, 560, 1.2, anchors=((0, 0), (2400, 0), (2400, 700), (0, 700)), snapped=0, ang=.4)
    impact(c, 520, 560, 70)
    window_person(c, "CRANE", (152, 242, 496, 186), 400, 520, A.merge(A.hands_on_head(.2, 1, "shock"), look=(.8, .3)), scale=.55)
    ben = draw(c, "BEN", 1250, F, thrower("BEN", 1250, F, -1, "angry"), jersey="23")
    arc(c, ben["hands"]["l"], (560, 560), 200, "ffd257")
    draw(c, "OMAR", 1800, F, A.merge(relaxed(-1, "shock"), look=(-.8, -.3)), jersey="7")
    speak(c, "c08_b1", ben, 1550, 260)


def c08c(c):
    # big screen above shows the kiss (kiss-cam frame + hearts)
    box(c, 860, 40, 680, 380, "2a2e3a", 14); box(c, 875, 55, 650, 350, "182040", 8)
    for k, (x, y) in enumerate(((960, 120), (1440, 130), (1000, 330), (1420, 320))):
        heart(c, x, y, 22)
    label(c, "BEST MISS EVER", 1200, 380, 34, "ffd257")
    c.save(); c.rectangle(875, 55, 650, 350); c.clip()
    draw(c, "MAYA", 1150, 560, A.merge(A.nervous(.1, 1), emo="blush", lean=.1, look=(.8, -.2)), scale=.75, shadow=False)
    draw(c, "BEN", 1290, 560, A.merge(relaxed(-1, "blush"), look=(-.6, .1)), scale=.75, shadow=False)
    c.restore()
    draw(c, "ROSIE", 1750, F, A.merge(A.laugh_bounce(.2, -1) if hasattr(A, "laugh_bounce") else A.cheer(.2, -1),
                                      emo="laughcry", look=(-.8, -.2)))
    S.sock_ball(c, 1500, F - 20, 24)
    ben = draw(c, "BEN", 1260, F, A.merge(relaxed(-1, "blush"), look=(-.6, .1)), jersey="23")
    maya = draw(c, "MAYA", 1095, F, A.merge(A.nervous(.1, 1), emo="blush", lean=.10, look=(.8, -.2)))
    for k in range(3):
        heart(c, 1180 + k * 26, F - 520 - k * 30, 9 + k * 2)
    speak(c, "c08_y1", maya, 720, 520)


# ------------------------------------------------------------------ c09 resolution + mirror
def c09a(c):
    crane = draw(c, "CRANE", 780, F, A.merge(A.pull(.1, 1, "angry"), look=(.8, -.1)))
    for side, ang in (("l", -.3), ("r", .3)):
        x, y = crane["hands"][side]
        paper(c, x, y - 40, 80, 130, ["CON" if side == "l" else "TRACT"], ang=ang, size=14)
    dad = draw(c, "DAD", 1250, F, A.merge(A.refuse(.1, -1), emo="angry", look=(-.8, -.1)))
    draw(c, "BEN", 1620, F, A.merge(relaxed(-1, "smile"), look=(-.8, -.2)), jersey="23")
    speak(c, "c09_d1", dad, 1400, 240)


def c09b(c):
    ben = draw(c, "BEN", 1400, F, A.merge(thrower("BEN", 1400, F, -1, "happy"), blink=1))   # eyes closed
    laundry_basket(c, 520, F, 1.2)
    S.sock_ball(c, 330, 700, 22)                                       # way off: hits the wall
    arc(c, ben["hands"]["l"], (340, 700), 180)
    impact(c, 330, 700, 30, "ffffff")
    draw(c, "ROSIE", 1800, F, A.merge(A.cheer(.4, -1), emo="laughcry", look=(-.8, -.1)))


PANELS = [
    ("c01", "Cold open: final, 58–58, 0:03. Crane: 'Shoot, kid!'", "arena", c01, CM.cam(1250, 640, 1.10), "full"),
    ("c02a", "Paper ball misses the bin, hits Mom.", "kitchen", c02a, CM.cam(1330, 760, 1.30), "full"),
    ("c02b", "Driveway ball through Mr. Ortiz's window. Again.", "driveway", c02b, CM.cam(950, 700, 1.15), "full"),
    ("c02c", "Rosie's sock ball: 'So you stop breaking windows.'", "bedroom_night", c02c, CM.cam(1500, 760, 1.40), "full"),
    ("c02d", "Bed → basket without looking. 'Again!'", "bedroom", c02d, CM.cam(1250, 760, 1.25), "full"),
    ("c03a", "One dodgeball, three walls, fifteen kids. Maya films.", "gym", c03a, CM.cam(1250, 700, 1.05), "wide"),
    ("c03b", "Paper plane 'Hi' → 'Show off.' + tiny heart.", "classroom", c03b, CM.cam(1200, 760, 1.25), "full"),
    ("c03c", "Omar refuses the power: 'I'll do it my way.'", "driveway_dusk", c03c, CM.cam(1150, 760, 1.45), "full"),
    ("c04a", "Night record: Omar asleep at '5,222'.", "driveway_night", c04a, CM.cam(1200, 720, 1.15), "full"),
    ("c04b", "White limo. Mr. Crane: 'Win the State Championship…'", "driveway", c04b, CM.cam(1500, 720, 1.15), "full"),
    ("c04c", "Dad: 'This is the chance I never got.'", "kitchen", c04c, CM.cam(1550, 760, 1.30), "full"),
    ("c05a", "Group game 112–6. Trick shots; Omar open, never passed.", "arena_semi", c05a, CM.cam(1350, 640, 1.10), "full"),
    ("c05b", "Parking lot: Tommy cries, Ben on the bus.", "parking", c05b, CM.cam(1300, 720, 1.05), "full"),
    ("c06a", "Locker room: 'Nobody comes to watch you.'", "locker", c06a, CM.cam(1200, 740, 1.25), "full"),
    ("c06b", "Maya: 'I liked you better before.'", "hallway", c06b, CM.cam(1150, 760, 1.35), "full"),
    ("c06c", "Rosie's first game, the empty bench.", "soccer", c06c, CM.cam(1250, 780, 1.30), "full"),
    ("c07", "Hotel, 40th floor: the shot goes in. He doesn't smile.", "hotel", c07, CM.cam(1250, 720, 1.10), "full"),
    ("c08a", "Spider-cam cable snaps → Rosie and Maya.", "stands", c08a, CM.cam(1200, 760, 1.45), "full"),
    ("c08b", "'Not the hoop.' Ben throws at the camera.", "arena", c08b, CM.cam(1150, 640, 1.05), "full"),
    ("c08c", "'Best miss ever.' Kiss on the big screen.", "arena", c08c, CM.cam(1250, 640, 1.15), "full"),
    ("c09a", "VIP box: Crane tears it. Dad: 'He's not for sale.'", "vip", c09a, CM.cam(1200, 760, 1.30), "full"),
    ("c09b", "Mirror: eyes closed, misses by a mile, Rosie laughs.", "bedroom_night", c09b, CM.cam(1150, 760, 1.25), "full"),
]


def panel(p):
    sid, caption, set_name, scene, camera, size = p
    QA.begin(sid, wide=size == "wide")
    image = CM.render_shot(S.bake(set_name), camera, scene, size=size)
    return image, QA.end()


def sheet(only=None):
    QA.watch(I, heights=HEIGHT)
    panels = [p for p in PANELS if not only or p[0] in only]
    width, height, gap, cols = 512, 288, 12, 3
    rows = math.ceil(len(panels) / cols)
    out = Image.new("RGB", (gap + cols * (width + gap), 44 + rows * 334), "#211d2b")
    dr = ImageDraw.Draw(out)
    hf = ImageFont.truetype("DejaVuSans-Bold.ttf", 17)
    cf = ImageFont.truetype("DejaVuSans-Bold.ttf", 13)
    dr.text((gap, 12), "WHAT IF YOU NEVER MISSED?  — storyboard v1.1", font=hf, fill="#fff3ea")
    issues = []
    for i, p in enumerate(panels):
        sid, caption, *_ = p
        try:
            image, hits = panel(p)
        except Exception as e:
            import traceback; traceback.print_exc()
            image, hits = Image.new("RGB", (1920, 1080), "#552222"), [("ERROR", str(e))]
        issues.extend((sid, *h) for h in hits)
        image.save(OUT / "sb" / f"{sid}.jpg", quality=92)
        r, col = divmod(i, cols)
        x, y = gap + col * (width + gap), 44 + r * 334
        out.paste(image.resize((width, height), Image.Resampling.LANCZOS), (x, y))
        dr.text((x + 3, y + height + 8), f"{sid}  {caption}", font=cf, fill="#fff3ea")
    out.save(OUT / ("storyboard.jpg" if not only else "storyboard_part.jpg"), quality=93)
    for h in issues:
        print(*h)
    print(f"{len(panels)} panels, {len(issues)} autoqa issues")


if __name__ == "__main__":
    sheet(sys.argv[1:] or None)
