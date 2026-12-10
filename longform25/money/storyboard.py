"""money — storyboard: one keyframe per scene (c07 has two), rough sets + real ifnlib cast, one sheet out/storyboard.jpg.
Sets are placeholders for composition/emotion only; Codex builds the real sets later. Run: python3 storyboard.py"""
import os, sys, math, random, cairo
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/out"; os.makedirs(O, exist_ok=True)
sys.path.insert(0, f"{D}/../ifn")
import ifnlib as I
import acting as A
from ifnlib import Ch, draw_char, bubble, C, rrect, fill_line, ell, mix, LAP
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
CAST = {
    "OWEN": Ch("OWEN", "2f7de1", hair_col="69452f"),
    "KAI": Ch("KAI", "e8842f", head="3a2a24", hair="curly", hair_col="34221b"),
    "ROSIE": Ch("ROSIE", "e574a4", hair="buns", hair_col="785039"),
    "MOM": Ch("MOM", "cf474d", hair="long", hair_col="4d3129"),
    "LILY": Ch("LILY", "a9cf3c", hair="braids", hair_col="2e1d16"),
    "GRANDMA": Ch("GRANDMA", "f2efe8", hair="bun", hair_col="c9c2b8"),
    "PRATT": Ch("PRATT", "7d7a8a", hair="bun", hair_col="9a948c"),
    "DEX": Ch("DEX", "8a888e"),
    "HOST": Ch("HOST", "68646b", hair="curly", hair_col="412921"),
    "GUARD": Ch("GUARD", "26262c"),
    "FIRE": Ch("FIRE", "c9a02a"),
    "CROWD": Ch("CROWD", "77716b"),
}
HT = dict(OWEN=329, KAI=331, ROSIE=242, MOM=390, LILY=325, GRANDMA=345, PRATT=370, DEX=395, HOST=407, GUARD=420,
          FIRE=409, CROWD=385)


def ch(c, who, x, y, s=1., **p):
    draw_char(c, CAST[who], x, y, HT[who] * s, p, .3)


def box(c, x, y, w, h, col, r=8, lc="2a2630"):
    rrect(c, x, y, w, h, r); fill_line(c, C(col), 3, C(lc) if lc else None)


def txt(c, s, x, y, size=40, col="1a1a1f", anchor=.5):
    c.select_font_face("Nunito Heavy"); c.set_font_size(size)
    e = c.text_extents(s); c.move_to(x - e.x_advance * anchor, y); c.set_source_rgb(*C(col)); c.show_text(s)


def grad(c, x, y, w, h, top, bot):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot))
    c.rectangle(x, y, w, h); c.set_source(g); c.fill()


def room(c, wall, floor, fy=880, night=False):
    grad(c, 0, 0, W, fy, wall, mix_hex(wall, "000000", .12))
    grad(c, 0, fy, W, H - fy, floor, mix_hex(floor, "000000", .2))
    c.rectangle(0, fy - 6, W, 12); c.set_source_rgb(*C(mix_hex(floor, "000000", .35))); c.fill()


def mix_hex(a, b, t):
    r = mix(C(a), C(b), t); return "".join(f"{int(v * 255):02x}" for v in r)


def coins(c, x0, x1, ytop, ybot, n, seed=1, r=11):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(ytop, ybot)
        col = rnd.choice(["c8783c", "d98c4a", "b56a32", "e4a060"])
        ell(c, x, y, r, r * .55); fill_line(c, C(col), 1.2, C("7a4320"))


def pile(c, cx, base, w, h, seed=2, n=900, night=False):
    """Penny mountain: copper hill + coin texture."""
    c.new_path(); c.move_to(cx - w / 2, base)
    c.curve_to(cx - w * .25, base - h * .35, cx - w * .12, base - h, cx, base - h)
    c.curve_to(cx + w * .12, base - h, cx + w * .25, base - h * .35, cx + w / 2, base); c.close_path()
    g = cairo.LinearGradient(0, base - h, 0, base)
    g.add_color_stop_rgb(0, *C("e9a868" if not night else "b0703e")); g.add_color_stop_rgb(1, *C("9c5426" if not night else "5e3018"))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(cx - w / 2, cx + w / 2); y = rnd.uniform(base - h, base)
        ell(c, x, y, 9 * (y - base + h) / h + 4, 3 + 3 * (y - base + h) / h)
        c.set_source_rgba(*C(rnd.choice(["f2bc80", "c8783c", "8a4a22"])), .8); c.fill()
    c.restore()


def pig(c, x, y, s=1., glow=False, broken=False):
    if glow:
        g = cairo.RadialGradient(x, y, 0, x, y, 160 * s); g.add_color_stop_rgba(0, 1, .85, .5, .7); g.add_color_stop_rgba(1, 1, .8, .4, 0)
        c.arc(x, y, 160 * s, 0, 7); c.set_source(g); c.fill()
    for lx in (-35, 30):
        box(c, x + lx * s, y + 25 * s, 16 * s, 30 * s, "f08fb0", 4)
    ell(c, x, y, 62 * s, 46 * s); fill_line(c, C("f6a2c0"), 3, C("2a2630"))
    ell(c, x + 58 * s, y - 2 * s, 16 * s, 13 * s); fill_line(c, C("f08fb0"), 3, C("2a2630"))
    for k in (-5, 5): ell(c, x + 58 * s + k * s, y - 2 * s, 2.5 * s, 4 * s); c.set_source_rgb(*C("2a2630")); c.fill()
    c.move_to(x + 15 * s, y - 40 * s); c.line_to(x + 30 * s, y - 62 * s); c.line_to(x + 38 * s, y - 36 * s); c.close_path(); fill_line(c, C("f08fb0"), 3, C("2a2630"))
    ell(c, x + 30 * s, y - 15 * s, 4 * s, 4 * s); c.set_source_rgb(*C("2a2630")); c.fill()
    box(c, x - 15 * s, y - 47 * s, 28 * s, 6 * s, "6a2a40", 2, None)
    if broken:
        c.move_to(x - 20 * s, y - 40 * s); c.line_to(x, y - 5 * s); c.line_to(x - 15 * s, y + 15 * s); c.line_to(x + 5 * s, y + 40 * s)
        c.set_source_rgb(*C("2a2630")); c.set_line_width(4); c.stroke()


def warmglow(c, x, y, r, a=.55, col=(1, .8, .45)):
    c.new_path()
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.arc(x, y, r, 0, 7); c.set_source(g); c.fill()


def darken(c, a=.45, col=(.05, .06, .16)):
    c.rectangle(0, 0, W, H); c.set_source_rgba(*col, a); c.fill()


def sb(c, text, x, y, tail, size=40, maxw=620):
    """Bubble placed in screen space so the camera zoom never crops it."""
    x, y = c.user_to_device(x, y); tail = c.user_to_device(*tail)
    c.save(); c.identity_matrix()
    x = min(max(x, maxw / 2 + 40), W - maxw / 2 - 40); y = min(max(y, 110), tail[1] - 90)
    bubble(c, text, 99, x, y, tail, 5, size=size * 1.1, maxw=maxw); c.restore()


def crack(c, x, y, l=160, seed=3):
    rnd = random.Random(seed); c.move_to(x, y)
    for i in range(6): x += rnd.uniform(-30, 30); y += l / 6; c.line_to(x, y)
    c.set_source_rgb(*C("1a1414")); c.set_line_width(5); c.stroke()


def bike(c, x, y, s=1., col="3c7be0", seat=True):
    for wx in (-70, 70):
        c.arc(x + wx * s, y - 40 * s, 40 * s, 0, 7); c.set_source_rgb(*C("222222")); c.set_line_width(7 * s); c.stroke()
    c.move_to(x - 70 * s, y - 40 * s); c.line_to(x - 10 * s, y - 95 * s); c.line_to(x + 50 * s, y - 95 * s); c.line_to(x + 70 * s, y - 40 * s)
    c.move_to(x - 10 * s, y - 95 * s); c.line_to(x, y - 40 * s); c.line_to(x - 70 * s, y - 40 * s)
    c.move_to(x + 50 * s, y - 95 * s); c.line_to(x + 60 * s, y - 120 * s)
    c.set_source_rgb(*C(col)); c.set_line_width(8 * s); c.stroke()
    if seat: box(c, x - 30 * s, y - 108 * s, 40 * s, 12 * s, "222222", 5, None)


def crowd(c, x0, x1, y, rows=3, s=.55, seed=4, cheer=False, night=False):
    rnd = random.Random(seed)
    for r in range(rows):
        for x in range(int(x0), int(x1), int(95 * s + 10)):
            cols = ["77716b", "5d6b85", "8a5f5a", "6d8a6a", "a38b62", "6b5d80"]
            ch_ = Ch("X", rnd.choice(cols), hair=rnd.choice([None, "long", "bun", "curly", "cap"]), hair_col=rnd.choice(["3a2a20", "5a3a24", "9a948c"]))
            p = {"emo": "happy" if cheer else "neutral", "look": (rnd.uniform(-.3, .3), -.2 if cheer else 0)}
            if cheer and rnd.random() < .6: p["ra"] = (2.4, .4); p["la"] = (-2.4, -.4)
            draw_char(c, ch_, x + rnd.uniform(-12, 12) + r * 40, y - r * 26, 330 * s * rnd.uniform(.9, 1.1), p, rnd.random())
        if night: c.rectangle(0, 0, W, H); c.set_source_rgba(.05, .06, .16, .08); c.fill()


# ---------------------------------------------------------------- the 18 keyframes
def k01(c):   # HOOK: night warehouse, pile, cracking walls
    room(c, "3a4a6a", "2c3446", 900); darken(c, .2)
    for x in range(0, W, 240): box(c, x, 0, 18, 900, "2a3550", 0, None)
    for x, y in ((230, 120), (1690, 200), (420, 380), (1520, 520)): crack(c, x, y, 260, x)
    pile(c, 960, 960, 1700, 700, night=True)
    warmglow(c, 960, 260, 520, .45)
    pig(c, 1010, 250, .9, glow=True)
    ch(c, "OWEN", 900, 292, .62, **A.cower(.3, 1))
    box(c, 1560, 60, 300, 90, "141414", 10, "ff4040"); txt(c, "23:58", 1710, 128, 66, "ff5050")


def k02(c):   # HOME: night kitchen, Mom calculator, Final Notice, Rosie + polish penny
    room(c, "e9d9b8", "b88a5a", 860); darken(c, .32)
    box(c, 120, 260, 260, 600, "eef0f2", 14)                                       # fridge
    box(c, 170, 360, 150, 110, "ff9ec4", 4); txt(c, "FINAL", 245, 405, 30, "8a0030"); txt(c, "NOTICE", 245, 440, 30, "8a0030")
    box(c, 1520, 150, 260, 220, "1d2a4a", 6); c.arc(1700, 210, 30, 0, 7); c.set_source_rgb(*C("f3eecf")); c.fill()  # window moon
    warmglow(c, 960, 300, 600, .55)
    c.move_to(960, 0); c.line_to(960, 170); c.set_source_rgb(.1, .1, .1); c.set_line_width(4); c.stroke()
    ell(c, 960, 190, 70, 30); fill_line(c, C("ffe7a0"), 3, C("2a2630"))
    ch(c, "MOM", 900, 1000, emo="sad", sit=True, look=(.2, .7), reach={"l": (.05, -.66), "r": (.16, -.66)})
    box(c, 640, 790, 640, 26, "9c6a3e", 6); box(c, 670, 816, 20, 120, "6a4a2e", 3); box(c, 1230, 816, 20, 120, "6a4a2e", 3)
    box(c, 930, 755, 70, 40, "3a3a40", 6); box(c, 720, 765, 120, 26, "ffffff", 2); box(c, 1020, 768, 110, 22, "ffd0d0", 2)
    ch(c, "ROSIE", 1360, 960, **A.offer(-1, -.5, .2))
    box(c, 1318, 820, 14, 26, "ff5fa0", 4); ell(c, 1352, 832, 12, 12); fill_line(c, C("d98c4a"), 2, C("7a4320"))
    ch(c, "OWEN", 1650, 960, **A.merge(A.hug_self(.2, -1), emo="sad", look=(-.9, .2)))
    sb(c, "We're fine, baby. Go to bed.", 900, 400, (900, 560), 34)


def k03(c):   # DISCOVERY: blanket tent + flashlight, whisper-giggle
    room(c, "2c3557", "3a3048", 900)
    box(c, 300, 760, 1320, 160, "5a6aa8", 20)                                       # bed
    c.move_to(420, 900); c.curve_to(700, 300, 1220, 300, 1500, 900); c.close_path(); fill_line(c, C("4f7fd0"), 4, C("1f2a55"))
    c.save(); c.move_to(420, 900); c.curve_to(700, 300, 1220, 300, 1500, 900); c.close_path(); c.clip()
    warmglow(c, 960, 700, 520, .85)
    ch(c, "OWEN", 820, 980, **A.merge(A.clap(.1, 1), emo="laugh", look=(.4, .6)))
    ch(c, "ROSIE", 1110, 980, **A.merge(A.hands_on_head(.2, -1, "laugh"), look=(-.5, .4)))
    ell(c, 960, 815, 120, 22); c.set_source_rgba(1, .9, .5, .5); c.fill()
    for i, x in enumerate((910, 945, 980, 1015, 1050)): ell(c, x - 10, 800 - (i % 2) * 6, 16, 9); fill_line(c, C("e4a060"), 2, C("7a4320"))
    ell(c, 890, 802, 16, 9); fill_line(c, C("e4a060"), 2, C("7a4320")); c.arc(890, 802, 5, 0, 7); c.set_source_rgb(*C("ff4f9a")); c.fill()
    c.restore()
    box(c, 1500, 200, 200, 120, "1d2a4a", 6); txt(c, "6:00", 1600, 280, 64, "7cf0a0")
    sb(c, "Is it magic?", 1300, 330, (1130, 620), 40)


def k04(c):   # LILY: sunny bakery + lemonade stand, blush
    grad(c, 0, 0, W, 520, "8fd0ff", "d6f0ff"); grad(c, 0, 520, W, 560, "d8cfc0", "b8ac98")
    box(c, 300, 120, 1320, 640, "f3c9a8", 10); box(c, 300, 120, 1320, 120, "c25a4a", 10); txt(c, "ALVAREZ BAKERY", 960, 205, 72, "fff4e0")
    box(c, 420, 300, 420, 300, "cfe8ff", 8); box(c, 1080, 300, 420, 300, "cfe8ff", 8)
    for x in (470, 560, 650, 740): ell(c, x, 560, 36, 18); fill_line(c, C("d99a4a"), 2, C("7a4320"))
    box(c, 880, 330, 160, 430, "8a5a3a", 6)
    ch(c, "LILY", 1190, 880, **A.merge(A.talk(.4, -1), look=(-.8, .1)))
    box(c, 980, 790, 420, 200, "fff2a0", 8); box(c, 1000, 880, 380, 60, "ffe24a", 8); txt(c, "LEMONADE 50¢", 1190, 924, 40, "c05a00")
    box(c, 1060, 740, 0, 0, "ffffff", 0, None)
    for x in (1290, 1340): box(c, x, 740, 36, 50, "fff59a", 6)
    ch(c, "OWEN", 700, 1000, **A.nervous(.3, 1))
    bike(c, 380, 1010, 1.1, seat=False)
    sb(c, "Fifty pennies. Bold.", 1290, 470, (1210, 560), 34)


def k05(c):   # BANK: basket of pennies, Mrs Pratt
    room(c, "dfe6ea", "c7c0b4", 860)
    txt(c, "PINEWOOD BANK", 960, 135, 54, "2f5d8a")
    ch(c, "PRATT", 1280, 790, emo="neutral", look=(-.7, .5), face=-.3)
    box(c, 900, 620, 900, 300, "a07a52", 8); box(c, 880, 600, 940, 30, "7a5638", 6)
    box(c, 1340, 520, 40, 80, "ffffff", 3)
    ch(c, "OWEN", 640, 990, **A.merge(A.hands_on_hips(1, "happy"), look=(.7, -.2)))
    box(c, 690, 770, 260, 170, "eaeaea", 20); coins(c, 700, 940, 700, 800, 160, 5, 14)
    sb(c, "Next time, bring a wheelbarrow.", 1250, 420, (1280, 560), 34)


def k06(c):   # RENT: Mom crying with relief on the steering wheel, Owen at the window
    grad(c, 0, 0, W, 700, "ffd9a8", "fff0d6"); grad(c, 0, 700, W, 380, "9aa0a6", "7a8088")
    box(c, 1380, 120, 420, 560, "e8d2b0", 8); box(c, 1460, 220, 260, 200, "bfe0ff", 6)
    ch(c, "OWEN", 1590, 460, .55, emo="smile", look=(-.8, .3))
    box(c, 1460, 330, 260, 90, "e8d2b0", 0, None)
    box(c, 160, 520, 1150, 340, "cf8b3a", 60); box(c, 300, 360, 760, 220, "cf8b3a", 60)
    box(c, 360, 395, 640, 180, "cfe8f2", 30)
    c.save(); rrect(c, 360, 395, 640, 180, 30); c.clip()
    ch(c, "MOM", 640, 760, emo="cry", sit=True, look=(.4, .8), reach={"l": (.12, -.58), "r": (.28, -.58)}, lean=.12)
    c.arc(820, 560, 70, 0, 7); c.set_source_rgb(*C("333333")); c.set_line_width(14); c.stroke()
    box(c, 730, 520, 70, 45, "ffffff", 3); c.restore()
    for x in (380, 1090): c.arc(x, 860, 85, 0, 7); fill_line(c, C("26262a"), 3)
    txt(c, "RENT PAID IN FULL", 680, 300, 44, "2a6a3a")


def k07a(c):  # FLOOR: bedroom crashes into the kitchen
    room(c, "e9d9b8", "b88a5a", 880)
    c.move_to(500, 0); c.line_to(1400, 0); c.line_to(1300, 160); c.line_to(560, 140); c.close_path(); c.set_source_rgb(*C("3a2a20")); c.fill()
    pile(c, 960, 960, 1100, 520, 7)
    box(c, 660, 480, 330, 120, "4f7fd0", 14); box(c, 660, 440, 90, 60, "ffffff", 10)                   # bed sliding in
    box(c, 1080, 430, 220, 160, "a0784e", 6)                                                           # desk
    coins(c, 400, 1500, 120, 560, 90, 9, 12)
    ch(c, "MOM", 330, 1000, **A.recoil(1))
    ch(c, "ROSIE", 180, 1000, **A.cower(.1, 1))
    ch(c, "OWEN", 1650, 1000, **A.hands_on_head(.1, -1, "scared"))
    sb(c, "Owen! Where did this come from?", 560, 300, (380, 620), 36)


def k07b(c):  # GARAGE: pig fountain, Mom laughing-crying hug
    room(c, "b9c0c8", "8e9298", 860)
    box(c, 80, 60, 700, 520, "9aa3ad", 6)
    for y in range(90, 560, 60): box(c, 80, y, 700, 6, "7a838d", 0, None)
    box(c, 1400, 600, 300, 260, "8a6a4a", 6)
    pig(c, 1550, 560, 1.3, glow=True)
    for i in range(26):
        a = -math.pi / 2 + (i - 13) * .1; r = 120 + (i * 37) % 200
        ell(c, 1550 + math.cos(a) * r, 470 + math.sin(a) * r * .8, 13, 8); fill_line(c, C("e4a060"), 2, C("7a4320"))
    coins(c, 1050, 1800, 880, 1000, 120, 3, 13)
    (mx, pm), (ox, po) = A.hug_pair(820, 640, 1000, HT["MOM"], HT["OWEN"], 1.)
    ch(c, "MOM", mx, 1000, **pm); ch(c, "OWEN", ox, 1000, **po)
    ch(c, "ROSIE", 960, 1000, **A.merge(A.cheer(.2, -1), emo="laughcry"))
    sb(c, "We're okay. We're really okay.", 760, 300, (760, 560), 42)


def k08(c):   # FAME → Lily hands back the diamond
    grad(c, 0, 0, W, 640, "ffcf9a", "ffe9cc"); grad(c, 0, 640, W, 440, "c9b8a0", "a8987e")
    box(c, 300, 80, 1320, 640, "f3c9a8", 10); box(c, 300, 80, 1320, 110, "c25a4a", 10); txt(c, "ALVAREZ BAKERY", 960, 158, 64, "fff4e0")
    box(c, 860, 260, 200, 460, "8a5a3a", 6); box(c, 700, 720, 520, 60, "b8a890", 4)
    ch(c, "LILY", 1060, 990, **A.refuse(0, -1))
    c.arc(890, 828, 16, 0, 7); fill_line(c, C("bfefff"), 3, C("2a6a8a"))
    ch(c, "OWEN", 760, 1000, **A.merge(A.offer(1, -.55, .3), emo="shock", mouth=.3))
    box(c, 1500, 820, 220, 140, "222222", 12); txt(c, "PENNY BOY", 1610, 880, 30, "ffd24a"); txt(c, "9.1M views", 1610, 925, 28, "ffffff")
    sb(c, "I liked the pennies better.", 1180, 400, (1080, 620), 42)


def k09(c):   # HELICOPTER: money snow, dancing crowd, price tags flip
    grad(c, 0, 0, W, 700, "7fc8ff", "e0f4ff")
    for i, x in enumerate(range(0, W, 230)): box(c, x, 330 - (i % 3) * 50, 220, 500, ["f2c6a0", "cfe0b0", "e6b8c8", "b8d0e8"][i % 4], 6)
    box(c, 1150, 380, 260, 70, "ffffff", 8); txt(c, "TV  $499", 1280, 430, 40, "222222")
    c.move_to(1170, 400); c.line_to(1390, 440); c.set_source_rgb(*C("e02a2a")); c.set_line_width(6); c.stroke(); txt(c, "$998", 1280, 500, 48, "e02a2a")
    grad(c, 0, 820, W, 260, "b0aaa0", "8e887e")
    ell(c, 520, 140, 200, 75); fill_line(c, C("e8e8f0"), 4, C("2a2630")); box(c, 360, 60, 330, 12, "333333", 4, None); box(c, 700, 130, 230, 20, "e8e8f0", 6)
    box(c, 430, 115, 120, 60, "9fd8ff", 20)
    ch(c, "OWEN", 480, 230, .35, **A.throw_money(.2, 1))
    rnd = random.Random(8)
    for _ in range(130):
        x, y = rnd.uniform(0, W), rnd.uniform(150, 950); c.save(); c.translate(x, y); c.rotate(rnd.uniform(-1, 1))
        box(c, -22, -10, 44, 20, "8fd08a", 2, "3a7a3a"); c.restore()
    crowd(c, 60, 1880, 1080, rows=2, s=.62, seed=12, cheer=True)


def k10(c):   # THE LIE: dusk bakery step, full jug, Owen with bike
    grad(c, 0, 0, W, 640, "c98aa8", "f0b890"); grad(c, 0, 640, W, 440, "9a8a90", "7a6a72")
    box(c, 300, 80, 1320, 640, "d9a890", 10); box(c, 300, 80, 1320, 110, "9a4a40", 10); txt(c, "ALVAREZ BAKERY", 960, 158, 64, "f0e0d0")
    box(c, 420, 280, 380, 280, "8aa0b8", 8); txt(c, "BREAD $40", 610, 440, 44, "c02a2a")
    box(c, 860, 260, 200, 460, "6a4a3a", 6); box(c, 760, 720, 420, 60, "a8988a", 4)
    ch(c, "LILY", 960, 1000, emo="sad", sit=True, look=(.7, -.2), **LAP)
    box(c, 1080, 640, 70, 100, "fff59a", 10)
    bike(c, 1500, 1030, 1.1)
    ch(c, "OWEN", 1340, 1030, **A.look_down_shame(-1))
    sb(c, "People say it's because of you. Is it?", 720, 380, (900, 620), 38, 520)
    c.new_path(); c.arc(1700, 300, 14, 0, 7); c.set_source_rgb(1, .95, .7); c.fill()


def k11(c):   # FIGHT: bike shop, $2,000 tag, both shouting
    room(c, "d9e4ec", "9a9488", 870)
    box(c, 140, 120, 760, 520, "bfe0ff", 8); bike(c, 520, 560, 1.6, "e02a2a"); box(c, 600, 330, 200, 80, "ffffff", 8); txt(c, "$2,000", 700, 385, 52, "e02a2a")
    txt(c, "PINEWOOD BIKES", 1380, 150, 60, "2a2a40")
    ch(c, "KAI", 1300, 1000, **A.shout(.1, -1, at=True))
    c.arc(1205, 815, 16, 0, 7); fill_line(c, C("d8d8e0"), 3, C("2a2630"))
    ch(c, "OWEN", 900, 1000, **A.shout(.3, 1))
    sb(c, "I don't want ten bikes! I wanted MY bike!", 1340, 330, (1300, 600), 40, 560)


def k12(c):   # VILLAIN: Penny Bread sign, Grandma's box, Lily's fury, bodyguards
    grad(c, 0, 0, W, 640, "bfe0ff", "eaf6ff"); grad(c, 0, 640, W, 440, "c9c4b8", "a8a296")
    box(c, 300, 80, 1320, 640, "f3c9a8", 10); box(c, 300, 80, 1320, 110, "3a3a48", 10); txt(c, "PENNY BREAD", 960, 158, 70, "ffd24a")
    box(c, 860, 260, 200, 460, "8a5a3a", 6)
    ch(c, "GRANDMA", 1040, 1010, emo="sad", look=(-.6, .7), hold="box")
    ch(c, "LILY", 760, 1000, **A.fists_clenched(.2, 1))
    ch(c, "OWEN", 1500, 990, .95, **A.arms_crossed(-1, "neutral"))
    ch(c, "GUARD", 1340, 980, **A.arms_crossed(-1, "neutral")); ch(c, "GUARD", 1700, 980, **A.arms_crossed(-1, "neutral"))
    sb(c, "That was hers. Fifty years. You didn't even ask.", 640, 360, (740, 640), 38, 520)


def k13(c):   # CRUEL LINE: checkout, Mom puts back the milk, Owen shouts
    room(c, "f0f2ea", "c8cfc8", 860)
    for x in range(80, 1880, 300): box(c, x, 140, 240, 440, "e8e0d0", 4); [box(c, x + 10, y, 220, 14, "b0a898", 2, None) for y in (240, 360, 480)]
    box(c, 120, 700, 920, 160, "4a5a6a", 8); box(c, 200, 600, 120, 100, "ffffff", 6); txt(c, "MILK", 260, 660, 30, "2a6ad0")
    ch(c, "MOM", 520, 1000, emo="sad", look=(-.6, .5), face=-.3, reach={"l": (-.46, -.62)})
    ch(c, "ROSIE", 820, 1000, **A.merge(A.recoil(1), look=(.9, -.4)))
    ch(c, "OWEN", 1350, 1000, **A.shout(.2, -1, at=True))
    box(c, 1110, 640, 90, 40, "8fd08a", 3, "3a7a3a")
    sb(c, "You were the one who was always broke!", 1300, 330, (1330, 600), 40, 540)


def k14(c):   # AVALANCHE: penny wave on Main Street, digging, pink sleeve
    grad(c, 0, 0, W, 600, "ffc890", "ffe8c8"); grad(c, 0, 600, W, 480, "a09a90", "807a70")
    box(c, 900, 100, 960, 560, "8a8e98", 6); txt(c, "BOWLING", 1600, 170, 40, "ffffff")
    box(c, 1100, 300, 420, 360, "2a2a30", 4)
    pile(c, 1000, 1020, 1900, 520, 11)
    for x in (260, 560): box(c, x, 760, 220, 90, "e05a4a", 20)
    ch(c, "OWEN", 840, 1010, **A.dig(.1, 1))
    box(c, 990, 800, 46, 30, "e574a4", 8); c.arc(1040, 815, 14, 0, 7); c.set_source_rgb(*C("1b1820")); c.fill()
    ch(c, "FIRE", 1300, 1020, **A.dig(.45, -1))
    ch(c, "FIRE", 600, 1030, **A.dig(.7, 1))
    txt(c, "6:09 AM", 200, 120, 60, "7a2a10")


def k15(c):   # ALONE: night, top of the pile, one lamp, crying with the paper cup
    grad(c, 0, 0, W, H, "0e1430", "1a2040")
    pile(c, 960, 1100, 2400, 700, 13, night=True)
    warmglow(c, 1060, 330, 420, .55)
    box(c, 1140, 230, 8, 180, "222222", 2, None); ell(c, 1144, 220, 40, 22); fill_line(c, C("ffe7a0"), 3)
    ch(c, "OWEN", 960, 520, **A.kneel_cry(.2, 1))
    box(c, 900, 505, 40, 50, "fff59a", 6)
    for x, y in ((200, 140), (500, 80), (1500, 120), (1780, 220), (1300, 60)): c.arc(x, y, 3, 0, 7); c.set_source_rgb(1, 1, 1); c.fill()


def k16(c):   # CLIMAX: hammer over pig, Kai holds the hoodie, crowd at the doors, countdown
    grad(c, 0, 0, W, H, "1a2040", "2a3050")
    box(c, 60, 360, 420, 600, "ffe7b0", 4); crowd(c, 70, 470, 960, rows=3, s=.45, seed=31)
    ch(c, "MOM", 140, 960, .85, **A.merge(A.hands_on_head(0, 1, "scared"), look=(.9, -.6))); ch(c, "ROSIE", 300, 960, .9, **A.reach_up(1, "sad", -.95))
    ch(c, "LILY", 420, 960, .85, emo="sad", look=(.9, -.5))
    pile(c, 1150, 1120, 1600, 900, 17, night=True)
    warmglow(c, 1150, 230, 400, .5)
    pig(c, 1250, 230, .9, glow=True)
    r = draw_char(c, CAST["OWEN"], 1120, 300, HT["OWEN"] * .7, A.hammer_overhead(0., 1), .3)
    hx_, hy_ = r["hands"]["r"]; box(c, hx_ - 8, hy_ - 90, 16, 110, "6a4a2e", 3); box(c, hx_ - 40, hy_ - 120, 80, 36, "444444", 6)
    ch(c, "KAI", 1000, 380, .7, **A.grab_collar(1000, 1120, 380, HT["KAI"] * .7, HT["OWEN"] * .7))
    box(c, 1520, 40, 360, 100, "141414", 10, "ff4040"); txt(c, "23:59:50", 1700, 115, 60, "ff5050")
    sb(c, "I don't want it.", 760, 160, (1060, 220), 46)


def k17(c):   # AFTER: spring lemonade stand, real pennies, blush both
    grad(c, 0, 0, W, 560, "9fe0ff", "e6f8ff"); grad(c, 0, 560, W, 520, "d8cfc0", "b8ac98")
    box(c, 300, 120, 1320, 640, "f3c9a8", 10); box(c, 300, 120, 1320, 120, "c25a4a", 10); txt(c, "ALVAREZ BAKERY", 960, 205, 72, "fff4e0")
    for x, y in ((180, 120), (1760, 160), (240, 400), (1700, 420)): c.new_path(); c.arc(x, y, 60, 0, 7); c.set_source_rgba(1, .75, .85, .9); c.fill()
    box(c, 860, 330, 180, 430, "8a5a3a", 6)
    ch(c, "LILY", 1190, 880, **A.merge(A.nervous(.6, -1), look=(-.7, .1)))
    box(c, 980, 790, 420, 200, "fff2a0", 8); box(c, 1000, 880, 380, 60, "ffe24a", 8); txt(c, "LEMONADE 50¢", 1190, 924, 40, "c05a00")
    coins(c, 1040, 1160, 770, 790, 14, 4, 10)
    ch(c, "OWEN", 760, 1000, **A.merge(A.offer(1, -.6, .36), emo="blush"))
    ch(c, "GRANDMA", 560, 980, .9, **A.merge(A.clap(.3, 1), emo="smile"))
    sb(c, "Fifty pennies. Bold.", 1290, 470, (1210, 560), 34)


PANELS = [
    ("c01", "Hook — 23:58, penny mountain cracks the walls", "qorxu, gərginlik", k01),
    ("c02", "Night kitchen — Mom hides the Final Notice", "sakit narahatlıq, sevgi", k02),
    ("c03", "6:00 — counting under the blanket", "heyrət, pıçıltılı gülüş", k03),
    ("c04", "Lily's lemonade — 'Bold.'", "crush, qızarma", k04),
    ("c05", "Bank — 40 min of counting pennies", "zəfər, komediya", k05),
    ("c06", "Rent paid — Mom cries on the wheel", "incə qürur, sevinc göz yaşı", k06),
    ("c07a", "Day 24 — bedroom falls into the kitchen", "şok, Mom-un qorxusu", k07a),
    ("c07b", "Garage — pig fountain, family hug", "gülə-gülə ağlamaq, xoşbəxtlik zirvəsi", k07b),
    ("c08", "Lily gives the diamond back", "qürur → incik, çaşqın", k08),
    ("c09", "Helicopter — money snow, prices flip", "eyforiya → gizli qorxu", k09),
    ("c10", "Dusk bakery — 'Is it?' 'No.'", "yalan, günah hissi", k10),
    ("c11", "Bike shop — Kai shouts, rings the bell", "hirs, qışqırıq", k11),
    ("c12", "Penny Bread — Grandma carries her box", "soyuq Owen, Lily-nin qəzəbi", k12),
    ("c13", "Checkout — the cruel line", "yorğun sevgi → hirs → utanc", k13),
    ("c14", "Avalanche — digging for Rosie", "dəhşət, çılğın qazma", k14),
    ("c15", "Alone on a billion — the paper cup", "tənhalıq, ağlamaq", k15),
    ("c16", "11:59:50 — 'I don't want it.'", "suspens, Kai-nin sədaqəti", k16),
    ("c17", "Spring — real pennies, 'Bold.'", "isti, şirin-acı, romantik son", k17),
]


CAM = dict(c01=(960, 470, 1.25), c02=(1080, 640, 1.55), c03=(960, 700, 1.7), c04=(980, 760, 1.6), c05=(960, 680, 1.45),
           c06=(760, 560, 1.55), c07a=(900, 600, 1.2), c07b=(760, 760, 1.75), c08=(930, 780, 1.75), c10=(1120, 760, 1.5),
           c11=(1080, 760, 1.6), c12=(1120, 770, 1.4), c13=(940, 760, 1.4), c14=(950, 790, 1.45), c15=(960, 470, 1.9),
           c17=(960, 790, 1.65))


def render(fn, scale=1 / 3, sid=None):
    sf = I.surf(W, H); c = cairo.Context(sf); c.set_source_rgb(1, 1, 1); c.paint()
    cx, cy, z = CAM.get(sid, (W / 2, H / 2, 1.))
    cx = min(max(cx, W / 2 / z), W - W / 2 / z); cy = min(max(cy, H / 2 / z), H - H / 2 / z)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    fn(c)
    im = I.to_pil(sf).convert("RGB")
    return im.resize((int(W * scale), int(H * scale)), Image.LANCZOS)


def sheet(cols=3):
    pw, ph, cap, g = 640, 360, 62, 14
    rows = math.ceil(len(PANELS) / cols)
    S = Image.new("RGB", (cols * pw + (cols + 1) * g, 70 + rows * (ph + cap + g) + g), "#1c1c22")
    d = ImageDraw.Draw(S)
    fb = ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/NunitoHeavy.ttf"), 22)
    fs = ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/Nunito.ttf"), 19)
    d.text((g, 18), "MONEY DOUBLED — storyboard v2 (acting library) (one keyframe per scene; rough sets, final cast look)", fill="#ffffff", font=fb)
    for i, (sid, title, emo, fn) in enumerate(PANELS):
        r, col = divmod(i, cols); x = g + col * (pw + g); y = 70 + r * (ph + cap + g)
        S.paste(render(fn, sid=sid), (x, y))
        d.text((x + 4, y + ph + 6), f"{sid}  {title}", fill="#ffffff", font=fb)
        d.text((x + 4, y + ph + 34), f"EMO: {emo}".replace("→", "->"), fill="#ffcf6a", font=fs)
    S.save(f"{O}/storyboard.jpg", quality=90)
    return S.size


if __name__ == "__main__":
    only = sys.argv[1:]
    if only:
        for sid, _, _, fn in PANELS:
            if sid in only: render(fn, .5, sid).save(f"{O}/sb_{sid}.jpg", quality=90)
    else:
        print(sheet())
