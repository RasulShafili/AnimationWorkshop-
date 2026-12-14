"""One keyframe per beat of the Language film → out/storyboard.jpg (+ big panels in out/sb/)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cairo
from PIL import Image, ImageDraw, ImageFont

from lcast_l import A, I, K, PPM, HEIGHT, CAST, draw, LC
import lsets_l as S
from sets_kit import box, oval, poly, line, label, halo, gradient
import camera as CM
import autoqa as QA
from longform25.assetlib import interact as IT
from longform25.assetlib.animals import dog as DOG, whale as WHALE
from longform25.assetlib.vehicles import fishing_boat as BOAT
from longform25.assetlib.street import harbor as HARBOR
from longform25.assetlib.home import sofa as SOFA, chair as CHAIR, bed as BED, dining_table as DTABLE
from longform25.assetlib.school import class_desk as CDESK, teacher_desk as TDESK, cafeteria_table as CAF
from longform25.assetlib.props import phone as PHONE, cup as CUP, backpack as BACKPACK
import importlib.util as _u
_sp = _u.spec_from_file_location('lang_lines', HERE / 'lines.py'); _m = _u.module_from_spec(_sp); _sp.loader.exec_module(_m)
L = _m.L

F = K.FLOOR
WORDS = {key: words for _, key, speaker, words in L if speaker != "N"}
OUT = HERE / "out"
(OUT / "sb").mkdir(parents=True, exist_ok=True)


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


def grip(pose, **hands):
    return A.merge(pose, reach={**pose.get("reach", {}), **hands})


def hm(who):
    return HEIGHT[who] / PPM


def sit(asset, c, x, who, d, ground=F, pose=None, **kw):
    IT.sit_on(asset, c, x, ground, PPM, who, d, height=hm(who), pose=pose, **kw)


def walker(c, x, ground, who, d, t, emo="neutral", scale=1):
    p = A.merge(relaxed(d, emo), look=(d * .8, 0))
    return draw(c, who, x, ground, p, scale=scale)


def dog(c, x, y, d=1, pose="standing", s=1, wag=.6, mouth=False):
    DOG.draw(c, x, y, PPM * .62 * s, d, {"pose": pose, "wag": wag})   # beagle-size: .62 of the 1.26 m model


def wave_lines(c, x, y, d, r=40):
    for k in range(3):
        c.new_path(); c.arc(x, y, r + k * 18, -0.6 if d > 0 else math.pi - .6, .6 if d > 0 else math.pi + .6)
        c.set_source_rgba(1, 1, 1, .8 - k * .2); c.set_line_width(5); c.stroke()


# ------------------------------------------------------------------ c01 airport hook
def c01(c):
    S.LS.neutral_crowd(c, 150, 2300, 905, rows=2, seed=3, near=250)
    S.suitcase(c, 1780, F, "2f6db0")
    tan = draw(c, "TANAKA", 1530, F, A.merge(A.plead(.2, -1), emo="scared", mouth=.7, look=(-.9, -.1)))
    ben = draw(c, "BEN", 1130, F, A.merge(A.talk(.3, 1, .6), emo="smile", look=(.8, -.05),
                                          reach={"r": (.42, -.80)}))          # points toward gate 12
    leo = draw(c, "LEO", 800, F, A.merge(A.recoil(1), emo="shock", look=(.8, -.2)))
    # slushie falling + blue splash on the floor
    lx, ly = leo["hands"]["l"]
    c.save(); c.translate(lx + 40, ly + 70); c.rotate(.9)
    box(c, -22, -60, 44, 70, "e9eef3", 6); box(c, -20, -56, 40, 30, "4fa3e8", 4)
    line(c, ((6, -60), (14, -92)), "e05555", 4)
    c.restore()
    for k, (dx, r) in enumerate(((-40, 40), (10, 26), (55, 18), (-80, 14))):
        oval(c, lx + 60 + dx, F + 4, r * 1.8, r * .35, "4fa3e8")
    speak(c, "c01_b1", ben, 820, 170)


# ------------------------------------------------------------------ c02 baby flashback
def high_chair(c, x, y=F):
    for dx in (-75, 75):
        line(c, ((x + dx, y), (x + dx * .5, y - 190)), "e2c08f", 14)
    line(c, ((x - 60, y - 70), (x + 60, y - 70)), "e2c08f", 8)          # foot rest bar
    box(c, x - 80, y - 210, 160, 24, "f2d4a6", 6)                       # seat
    box(c, x - 86, y - 400, 26, 210, "e2c08f", 8)                       # back post
    return (x + 5, y - 210)


def c02(c):
    seat = high_chair(c, 1000)
    baby = draw(c, "BABY", seat[0], seat[1], K.seated_pose(seat, seat[1], HEIGHT["BABY"],
                A.merge(A.talk(.4, 1, .7), emo="smile", look=(.8, -.4))), shadow=False)
    box(c, 1020, F - 290, 140, 18, "f6e1bd", 6)                        # tray in front of the baby
    oval(c, 1110, F - 296, 26, 8, "f4ead6")
    mom = draw(c, "MOM", 1330, F, A.merge(A.hands_on_head(.2, -1, "shock"), look=(-.8, .2)))
    for k, (dx, dy) in enumerate(((-150, 210), (-110, 150), (-190, 120), (-140, 60))):   # dumplings falling
        oval(c, 1330 + dx, F - dy, 24, 17, "f4ead6"); line(c, ((1316 + dx, F - dy - 8), (1344 + dx, F - dy - 8)), "d8c8aa", 3)
    c.save(); c.translate(1160, F - 250); c.rotate(-.6); oval(c, 0, 0, 60, 12, "e8e8f0"); c.restore()   # falling plate
    dl = draw(c, "DELIVERY", 1720, F, A.merge(A.recoil(-1), emo="shock", look=(-.9, .2)))
    hx, hy = dl["hands"]["r"]
    box(c, hx - 40, hy - 10, 80, 90, "f5f0e8", 6)                      # takeout bag
    for k in range(3):
        oval(c, hx - 22 + k * 22, hy + 40, 13, 9, "f4ead6"); line(c, ((hx - 30 + k * 22, hy + 36), (hx - 14 + k * 22, hy + 36)), "c9b48c", 2)


# ------------------------------------------------------------------ c03 French test
def c03a(c):
    sit(CDESK, c, 900, "BEN", 1, pose=A.merge(relaxed(1, "smile"), look=(.6, -.2)))
    poly(c, ((990, F - 190), (1110, F - 196), (1124, F - 172), (1000, F - 166)), "fbfbf6")   # finished test lying on the desk
    label(c, "20/20", 1060, F - 182, 20, "2f8a4b")
    TDESK.draw(c, 1600, F, PPM, -1, {})
    dub = draw(c, "DUBOIS", 1600, F - 0, A.merge(A.hands_on_head(.1, -1, "shock"), look=(-.7, .1)))
    for k in range(2):                                                    # her own answer key + Ben's test on the desk
        poly(c, ((1420 + k * 120, F - 196), (1520 + k * 120, F - 198), (1526 + k * 120, F - 186), (1416 + k * 120, F - 184)), "fbfbf6")


def c03b(c):
    sx, sy = 880, F
    SOFA.draw(c, sx, sy, PPM, 1, {})
    dog(c, 1260, F, -1, "standing", 1.1)
    hx, hy = 1260 - .54 * PPM * .62 * 1.1, F - .64 * PPM * .62 * 1.1
    wave_lines(c, hx - 20, hy, -1, 30)
    ben = draw(c, "BEN", 1720, F, A.merge(relaxed(-1, "laugh"), look=(-.8, .2), reach={"r": (-.22, -.55)}))
    speak(c, "c03_d1", (hx - 10, hy - 30), 900, 230)


def c03c(c):
    # far side girls (legs hidden by the table drawn after)
    for who, x, d, pose in (("AMELIE", 1260, 1, A.merge(A.nervous(.2, 1), emo="blush", look=(.8, .2),
                                                         reach={"r": (.25, -.86)})),
                            ("FRIEND", 1560, -1, A.merge(relaxed(-1, "smile"), look=(-.8, .1)))):
        seat = (x, F - 40 - .44 * PPM)
        rig = draw(c, who, x, F - 40, K.seated_pose(seat, F - 40, HEIGHT[who], pose), shadow=False)
        if who == "AMELIE":
            ame = rig
    CAF.draw(c, 1400, F + 20, PPM, 1, {})
    CUP.draw(c, 1420, F + 20 - .76 * PPM, PPM, 1, {})
    ben = draw(c, "BEN", 640, F, A.merge(A.recoil(1), emo="shock", look=(.8, 0)))
    hx, hy, r = ben["head"]
    for k in range(5):                                                   # milk out of the nose
        oval(c, hx + r * .9 + k * 18, hy + 10 + k * 6, 10 - k, 6, "ffffff")
    box(c, hx + r * .6, hy + 60, 50, 70, "e8f1fb", 4)
    speak(c, "c03_a1", ame, 1320, 160)


def c03d(c):
    ben = draw(c, "BEN", 980, F, A.merge(A.offer(1), emo="smile", look=(.8, -.1)))
    leo = draw(c, "LEO", 1380, F, A.merge(A.refuse(.1, -1), emo="neutral", mouth=.4, look=(-.8, -.05),
                                          reach={"r": (.30, -.60)}))
    x, y = leo["hands"]["r"]
    S.letter(c, x + 40, y - 20, 1.1, ang=-.2)
    BACKPACK.draw(c, 1620, F, PPM, -1, {})
    speak(c, "c03_l1", leo, 1440, 200)


# ------------------------------------------------------------------ c04
def c04a(c):
    for x, call in ((1250, 1), (1430, 0), (1700, 0)):
        S.prairie_dog(c, x, 1000 - 40, 1.25, -1, call)
    S.zoo_fence(c)
    ben = draw(c, "BEN", 760, 1250, A.merge(A.cheer(.2, 1), emo="happy", look=(.8, .2)), scale=1.0)
    draw(c, "MIA", 470, 1250, A.merge(A.clap(.1, 1), emo="laugh", look=(.8, .2)))
    speak(c, "c04_d1", (1250 + 20, 1000 - 40 - 150), 1420, 240)


def c04b(c):
    S.iv_stand(c, 500, F)
    IT.lie_in_bed(BED, c, 820, F, PPM, "FARMER", 1, height=hm("FARMER"))
    nurse = draw(c, "NURSE", 1360, F, A.merge(A.recoil(-1), emo="shock", look=(-.8, .1),
                                               reach={"r": (-.35, -.62)}))
    x, y = nurse["hands"]["r"]
    box(c, x - 70, y - 8, 64, 14, "e8f4f8", 4); line(c, ((x - 70, y - 1), (x - 100, y - 1)), "9aa6a8", 3)
    ben = draw(c, "BEN", 1780, F, A.merge(A.talk(.2, -1, .6), emo="neutral", look=(-.8, -.05),
                                           reach={"l": (-.40, -.78)}))
    bx, by = ben["hands"]["r"]
    box(c, bx - 6, by - 26, 18, 34, "f4f4f4", 6)                          # bandaged thumb
    speak(c, "c04_b1", ben, 1380, 200)


# ------------------------------------------------------------------ c05 restaurant livestream
def c05(c):
    S.round_table(c, 1650, F, 1)
    sit(CHAIR, c, 1420, "MARCO", 1, pose=A.merge(A.hands_on_head(.1, 1, "shock"), look=(.7, -.2)))
    S.tiramisu(c, 1620, F - 186, 1.2)
    giu = draw(c, "GIULIA", 1960, F, A.merge(A.refuse(.2, -1), emo="angry", mouth=.5, look=(-.8, -.05),
                                              reach={"l": (.30, -.62)}))
    gx, gy = giu["hands"]["l"]
    PHONE.draw(c, gx, gy + 20, PPM * 1.3, 1, {"screen": "on"})
    ben = draw(c, "BEN", 700, F, A.merge(A.talk(.3, 1, .7), emo="laugh", look=(.6, -.2),
                                          reach={"l": (.42, -.95)}))
    x, y = ben["hands"]["l"]
    line(c, ((x, y), (x + 60, y - 120)), "3a3a3a", 6)                      # selfie stick
    box(c, x + 30, y - 220, 80, 120, "1c1c22", 10)
    box(c, x + 22, y - 260, 60, 30, "e53b3b", 6); label(c, "LIVE", x + 52, y - 245, 20, "ffffff")
    for k, (dx, dy) in enumerate(((-90, -330), (-20, -420), (60, -380), (140, -470), (-60, -520))):
        oval(c, x + dx, y + dy, 28, 28, "ffd74a"); line(c, ((x + dx - 12, y + dy + 6), (x + dx + 12, y + dy + 6)), "8a5a00", 4)
    label(c, "2.0M watching", x + 70, y - 175, 22, "ffffff")
    speak(c, "c05_b1", ben, 900, 150)


# ------------------------------------------------------------------ c06
def c06a(c):
    for x in (420, 700, 980):
        sit(CDESK, c, x, "FRIEND", 1, pose=A.merge(relaxed(1, "shock"), look=(.9, -.1)))
    ben = draw(c, "BEN", 1440, F, A.merge(relaxed(1, "scared"), look=(.8, -.1), reach={"l": (.30, -.62)}))
    x, y = ben["hands"]["l"]
    PHONE.draw(c, x, y + 20, PPM * 1.3, 1, {"screen": "on"})
    leo = draw(c, "LEO", 2050, F, A.merge(A.shout(.2, -1, at=True), emo="angry", look=(-.9, -.05)))
    lx, ly = leo["hands"]["l"]
    S.letter(c, 2030, F - 150, 1.1, ang=.7)                                # the letter falling out
    speak(c, "c06_l1", leo, 1500, 170)


def c06b(c):
    # left half: embassy dinner. right half: school stage, one empty seat. Drawn into two clips.
    emb = S.bake("embassy"); stg = S.bake("stage")
    c.save(); c.rectangle(0, 0, 1196, 1350); c.clip()
    paint_img(c, emb, -600, 0)
    draw(c, "MINISTER", 460, F, A.merge(A.talk(.3, 1), emo="smile", look=(.8, -.1)))
    draw(c, "MINISTER", 1000, F, A.merge(A.talk(.6, -1), emo="smile", look=(-.8, -.1)))
    ben = draw(c, "BEN", 730, F, A.merge(A.talk(.4, 1, .4), emo="smile", look=(.2, -.1)))
    DTABLE.draw(c, 730, F + 60, PPM, 1, {})
    for k, x in enumerate((600, 860)):
        oval(c, x, F + 60 - .75 * PPM - 4, 44, 9, "f4f0e6")
    c.restore()
    c.save(); c.rectangle(1204, 0, 1196, 1350); c.clip()
    paint_img(c, stg, 600, 0)
    mia = draw(c, "MIA", 1680, 900, A.merge(relaxed(1, "sad"), look=(-.1, .3),
                                            reach={"l": (.18, -.55), "r": (-.05, -.55)}))
    S.moon_costume(c, mia, HEIGHT["MIA"])
    # front row: Mom, Dad, empty seat with paper
    for k, x in enumerate((1380, 1590, 1800, 2010)):
        K.seat(c, x, 1220, 1350, w=170, color="9c2b3a")
    for who, x in (("MOM", 1380), ("DAD", 1590)):
        draw(c, who, x, 1350, K.seated_pose((x, 1220), 1350, HEIGHT[who], A.merge(relaxed(1, "sad"), look=(.3, -.6))),
             shadow=False)
    box(c, 1755, 1100, 90, 60, "f6f2e8", 3); label(c, "BEN", 1800, 1132, 26, "4a4a4a")
    c.restore()
    box(c, 1196, 0, 8, 1350, "ffffff", 0)
    speak(c, "c06_m1", mia, 1500, 230)


def paint_img(c, img, dx, dy):
    sf = I.from_pil(img) if hasattr(I, "from_pil") else _pil_surface(img)
    c.set_source_surface(sf, dx, dy); c.paint()


def _pil_surface(img):
    import numpy as np
    a = np.array(img.convert("RGBA"))
    b = a[:, :, [2, 1, 0, 3]].copy()
    return cairo.ImageSurface.create_for_data(memoryview(b), cairo.FORMAT_ARGB32, img.width, img.height)


# ------------------------------------------------------------------ c07 porch birthday
def c07(c):
    step_y = 1000
    ben = draw(c, "BEN", 960, 1100, K.seated_pose((960, step_y + 50), 1100, HEIGHT["BEN"],
               A.merge(relaxed(1, "sad"), look=(.6, .5), reach={"l": (.30, -.40), "r": (.18, -.40)})), shadow=False)
    S.cake(c, 1135, 1098, 1.0)
    DOG.draw(c, 1330, 1098, PPM * .62, -1, {"pose": "sitting", "wag": .3})
    speak(c, "c07_d1", (1330 - 60, 1098 - 120), 1520, 260)


# ------------------------------------------------------------------ c08 harbor
def c08a(c):
    wy = S.HARBOR_WATER
    WHALE.draw(c, 1500, wy + 40, PPM * .17, 1, {"size": "adult", "pose": "surface"})
    WHALE.draw(c, 1990, wy + 30, PPM * .17, -1, {"size": "calf", "pose": "surface"})
    HARBOR.draw_net(c, 1830, wy + 20, PPM * .17, 4)
    HARBOR.draw_pier(c, 420, 1020, PPM, 7, 1)
    S.LS.neutral_crowd(c, 0, 900, 1000, rows=3, seed=8, near=220)
    rep = draw(c, "REPORTER", 820, 1020, A.merge(relaxed(1, "smile"), look=(.8, -.1), reach={"l": (.42, -.72)}))
    x, y = rep["hands"]["l"]
    box(c, x, y - 18, 60, 22, "2b2b2b", 6); oval(c, x + 64, y - 7, 16, 16, "555555")
    ben = draw(c, "BEN", 1080, 1020, A.merge(A.hands_on_head(.1, -1, "shock"), look=(.9, .2)))
    # live news bar
    box(c, 60, 60, 760, 70, "c63c3c", 8); label(c, "LIVE • LOW TIDE IN 1:58", 440, 97, 36, "ffffff")
    speak(c, "c08_w1", (1500 + 300, wy - 40), 1450, 230)


def c08b(c):
    wy = 980
    WHALE.draw(c, 380, wy - 60, PPM * .12, 1, {"size": "adult", "pose": "surface"})
    WHALE.draw(c, 1950, wy + 20, PPM * .3, -1, {"size": "calf", "pose": "swim"})
    BOAT.draw(c, 1300, wy, PPM * .8, 1, {"rock": .2})
    deck = wy - BOAT.meta["contacts"]["deck"] * PPM * .8
    gx, gy = BOAT.meta["contacts"]["grip"]
    bx, by = BOAT.meta["contacts"]["bell_grip"]
    leo = draw(c, "LEO", 1300 + 1.05 * PPM * .8, deck, A.merge(relaxed(1, "fists"), emo="angry", look=(.9, 0),
               reach={"l": (((gx - 1.05) * PPM * .8) / (HEIGHT["LEO"] * .8), -(gy - BOAT.meta["contacts"]["deck"]) * PPM * .8 / (HEIGHT["LEO"] * .8))}),
               scale=.8)
    ben = draw(c, "BEN", 1300 - 1.1 * PPM * .8, deck, A.merge(relaxed(1, "happy"), look=(.6, -.3),
               reach={"l": (((bx + 1.1) * PPM * .8) / (HEIGHT["BEN"] * .8), -(by - BOAT.meta["contacts"]["deck"]) * PPM * .8 / (HEIGHT["BEN"] * .8))}),
               scale=.8)
    for k in range(3):                                                       # bell rings
        c.new_path(); c.arc(1300 + bx * PPM * .8, wy - by * PPM * .8, 40 + k * 22, -1.2, 1.2)
        c.set_source_rgba(1, .9, .5, .8 - .2 * k); c.set_line_width(5); c.stroke()
    box(c, 60, 60, 620, 70, "c63c3c", 8); label(c, "LOW TIDE IN 0:30", 370, 97, 36, "ffffff")


# ------------------------------------------------------------------ c09
def c09a(c):
    SOFA.draw(c, 1900, F, PPM, -1, {})
    sit(CHAIR, c, 1240, "BEN", -1, pose=A.merge(A.clap(.1, -1), emo="laugh", look=(-.8, -.3)))
    mia = draw(c, "MIA", 760, F, A.merge(A.cheer(.1, 1), emo="happy", look=(.8, -.1)))
    S.moon_costume(c, mia, HEIGHT["MIA"])
    dog(c, 1550, F, -1, "sitting", 1)
    speak(c, "c09_m1", mia, 760, 250)


def c09b(c):
    eleni = draw(c, "ELENI", 1460, F, A.merge(A.wipe_tears(.1, -1), emo="laughcry", look=(-.8, .2)))
    leo = draw(c, "LEO", 1100, F, A.merge(relaxed(1, "smile"), look=(.3, .6), reach={"l": (.30, -.62), "r": (.20, -.62)}))
    x, y = leo["hands"]["l"]
    S.letter(c, x - 10, y - 40, 1.7, open_=True)
    draw(c, "BEN", 640, F, A.merge(relaxed(1, "smile"), look=(.8, -.1)))
    speak(c, "c09_l1", leo, 1200, 180)


# ------------------------------------------------------------------ c10 airport mirror
def c10(c):
    S.LS.neutral_crowd(c, 150, 2300, 905, rows=2, seed=5, near=250)
    girl = draw(c, "GIRL", 1560, F, A.merge(A.wipe_tears(.2, -1), look=(-.8, .3)))
    leo = draw(c, "LEO", 1260, F, A.merge(A.crouch(1, "smile"), look=(.8, .2)))
    draw(c, "BEN", 900, F, A.merge(relaxed(1, "smile"), mouth=.3, look=(.8, .3)))
    S.suitcase(c, 1800, F, "7a4ea0")


PANELS = [
    ("c01", "Hook: Ben answers in Japanese, Leo drops his slushie.", "airport", c01, CM.cam(1220, 660, 1.0), "wide"),
    ("c02", "Baby Ben corrects the delivery man's Chinese.", "kitchen", c02, CM.cam(1330, 760, 1.30), "full"),
    ("c03a", "French test done in 4 minutes. Madame Dubois checks twice.", "classroom_fr", c03a, CM.cam(1260, 760, 1.30), "full"),
    ("c03b", "Biscuit: 'Mailman. Mailman. MAILMAN.'", "living", c03b, CM.cam(1250, 760, 1.30), "full"),
    ("c03c", "Amélie whispers in French. Milk out of Ben's nose.", "cafeteria", c03c, CM.cam(1100, 740, 1.30), "full"),
    ("c03d", "Leo: 'I want to read it myself.' (letter plant)", "schoolyard", c03d, CM.cam(1200, 780, 1.55), "medium"),
    ("c04a", "Prairie dogs: 'Blue hoodie!'", "zoo", c04a, CM.cam(1150, 820, 1.20), "full"),
    ("c04b", "ER: 'He's allergic to penicillin.'", "hospital", c04b, CM.cam(1250, 760, 1.25), "full"),
    ("c05", "Live from the mall: 'Ring's in the tiramisu.'", "mall", c05, CM.cam(1300, 720, 1.20), "full"),
    ("c06a", "Leo at the door: 'You told everyone…?'", "classroom", c06a, CM.cam(1300, 720, 1.15), "wide"),
    ("c06b", "Embassy dinner vs. Mia's empty seat.", None, c06b, CM.cam(1200, 675, 1.0), "wide"),
    ("c07", "Birthday alone on the porch with Biscuit.", "porch", c07, CM.cam(1200, 820, 1.40), "full"),
    ("c08a", "12,000 on the pier, the whale asks Ben for help.", "harbor", c08a, CM.cam(1200, 675, 1.0), "wide"),
    ("c08b", "Leo steers, Ben rings the bell, the calf follows.", "harbor", c08b, CM.cam(1250, 700, 1.05), "wide"),
    ("c09a", "Mia's living-room show, Ben in the front row.", "living", c09a, CM.cam(1200, 760, 1.25), "full"),
    ("c09b", "Leo reads Grandma's letter himself.", "living_dusk", c09b, CM.cam(1100, 760, 1.40), "full"),
    ("c10", "A year later: Leo answers the Greek girl first.", "airport", c10, CM.cam(1230, 760, 1.30), "full"),
]


def panel(p):
    sid, caption, set_name, scene, camera, size = p
    QA.begin(sid, wide=size == "wide")
    bg = S.bake(set_name) if set_name else Image.new("RGB", (K.W, K.H), "black")
    image = CM.render_shot(bg, camera, scene, size=size)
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
    dr.text((gap, 12), "WHAT IF YOU UNDERSTOOD EVERY LANGUAGE… EVEN ANIMALS?  — storyboard v1", font=hf, fill="#fff3ea")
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
        print(f"{sid}: {len(hits)} autoqa hits", flush=True)
    out.save(OUT / ("storyboard.jpg" if not only else "storyboard_part.jpg"), quality=93)
    for h in issues:
        print(*h)
    print(f"{len(panels)} panels, {len(issues)} autoqa issues")


if __name__ == "__main__":
    sheet(sys.argv[1:] or None)
