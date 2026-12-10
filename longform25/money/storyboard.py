"""Money storyboard v4. Run python3 storyboard.py to render the sheet."""
import os, sys, math, random, cairo
D = os.path.dirname(os.path.abspath(__file__)); O = f"{D}/out"; os.makedirs(O, exist_ok=True)
sys.path.insert(0, f"{D}/../ifn")
import ifnlib as I
import acting as A
import emotion as E
import sets_kit as K
from ifnlib import Ch, draw_char, bubble, C, rrect, fill_line, ell, LAP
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
    return draw_char(c, CAST[who], x, y, HT[who] * s, p, .3)


def box(c, x, y, w, h, col, r=8, lc="2a2630"):
    rrect(c, x, y, w, h, r); fill_line(c, C(col), 3, C(lc) if lc else None)


def txt(c, s, x, y, size=40, col="1a1a1f", anchor=.5):
    c.select_font_face("Nunito Heavy"); c.set_font_size(size)
    e = c.text_extents(s); c.move_to(x - e.x_advance * anchor, y); c.set_source_rgb(*C(col)); c.show_text(s)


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


def warmglow(c, x, y, r, a=.55, col=(1, .8, .45)):
    c.new_path()
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.arc(x, y, r, 0, 7); c.set_source(g); c.fill()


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
def bg(c, name, tod="day", **opts):
    image = K.bake(name, tod, **opts)
    c.set_source_surface(I.from_pil(image.convert("RGBA")))
    c.paint()
    return K.MARKS[name]


def standing(c, who, m, spot, s=1., **pose):
    x, y = m["stand"][spot]
    return ch(c, who, x, y, s, **pose)


def sitting(c, who, m, spot, **pose):
    point = m["seats"][spot]
    floor_y = m["seat_floors"][spot]
    ch(c, who, point[0], floor_y, **K.seated_pose(point, floor_y, HT[who], pose))


def k01(c):
    bg(c, "warehouse", "night", pile=1.)
    for x, y in ((810, 220), (1690, 240), (877, 380), (1530, 390)):
        crack(c, x, y, 160, x)
    crest = K.pile_crest(1.)
    K.piggy(c, 1290, crest, .78)
    ch(c, "OWEN", 1125, crest, .82, **A.cower(.3, 1))
    box(c, 1532, 225, 228, 76, "292535", 10, "a55562")
    txt(c, "23:58", 1646, 279, 54, "f58081")


def k02(c):
    m = bg(c, "kitchen", "night", table=False)
    sitting(c, "MOM", m, "chair", emo="sad", look=(.2, .7),
            reach={"l": (.10, -.54), "r": (.30, -.55)})
    K.kitchen_table(c, "night")
    rosie = standing(c, "ROSIE", m, "child", **A.offer(-1, -.5, .2))
    hx, hy = rosie["hands"]["l"]
    box(c, hx-6, hy-17, 12, 24, "ff5fa0", 4)
    ell(c, hx-13, hy+5, 8, 5); fill_line(c, C("d98c4a"), 2, C("7a4320"))
    standing(c, "OWEN", m, "right", **A.merge(A.hug_self(.2, -1), emo="sad", look=(-.9, .2)))
    sb(c, "We're fine, baby. Go to bed.", 1125, 695, (1170, 827), 34)


def k03(c):
    m = bg(c, "bedroom", "night")
    _, y = m["seats"]["bed"]
    c.move_to(848, y)
    c.curve_to(924, 696, 1332, 660, 1476, y)
    c.close_path()
    fill_line(c, C("516d9f"), 4, C("333f65"))
    warmglow(c, 1180, 965, 204, .57)
    for who, x, pose in (
        ("OWEN", 1050, A.merge(A.clap(.1, 1), emo="laugh", look=(.4, .6))),
        ("ROSIE", 1300, A.merge(A.hands_on_head(.2, -1, "laugh"), look=(-.5, .4))),
    ):
        ch(c, who, x, y+75, .80, **K.seated_pose((x, y), y+75, HT[who]*.80, pose))
    for i in range(6):
        ell(c, 1122+i*19, 971-i%2*7, 10, 5); fill_line(c, C("e4a060"), 2, C("7a4320"))
    ell(c, 1122, 970, 3, 2); fill_line(c, C("ff5a9b"), 1)
    sb(c, "Is it magic?", 1375, 683, (1300, 825), 40)


def k04(c):
    m = bg(c, "bakery", stand=False, bench=False)
    standing(c, "LILY", m, "seller", **A.merge(A.talk(.4, -1), look=(-.8, .1)))
    K.lemonade(c)
    ch(c, "OWEN", *m["stand"]["center"], **A.nervous(.3, 1))
    bike(c, 767, m["floor_y"]-4, 1.08, col="a95651", seat=False)
    sb(c, "Fifty pennies. Bold.", 1500, 680, (1480, 850), 34)


def k05(c):
    m = bg(c, "bank", counter=False)
    face = -.3
    pratt = standing(c, "PRATT", m, "teller", emo="neutral", look=(-.7, .5), face=face)
    hx, hy, r = pratt["head"]
    ey = hy + r*(-.093+abs(face)*.042)
    lenses = []
    for side in (-1, 1):
        angle = face*.93+side*.35
        x = hx+r*.95*math.sin(angle)
        rx = r*.29*math.cos(angle)
        lenses.append((x, rx))
        ell(c, x, ey, rx, r*.32)
        c.set_source_rgb(*C("ae9080")); c.set_line_width(2.4); c.stroke()
    (lx, lr), (rx, rr) = lenses
    K.line(c, ((lx+lr, ey), (rx-rr, ey)), "ae9080", 2.4)
    for edge, side in ((lx-lr, -1), (rx+rr, 1)):
        K.line(c, ((edge, ey-1), (hx+side*r*.94, ey-8)), "ae9080", 2.2)
    K.bank_counter(c)
    standing(c, "OWEN", m, "customer", **A.merge(A.hands_on_hips(1, "happy"), look=(.7, -.2)))
    y = m["tops"]["counter"]
    box(c, 1000, y-113, 165, 113, "e4e1dc", 13)
    coins(c, 1014, 1151, y-113, y-89, 32, 5, 8)
    for dy in (60, 35):
        for x in range(1022, 1150, 18):
            box(c, x, y-dy, 7, 16, "aea8af", 3)
    sb(c, "Next time, bring a wheelbarrow.", 1410, 622, (1500, 825), 34)


def k06(c):
    m = bg(c, "car_interior")
    seat = m["seats"]["driver"]
    floor = m["seat_floors"]["driver"]
    pose = K.seated_pose(seat, floor, HT["MOM"])
    pose.update(sit=False, root_y=pose["root_y"]+.127, motion_yaw=.24, lean=.53,
                emo="cry", look=(.63, .90),
                reach={"l": (.42, -.85), "r": (.45, -.67)})
    ch(c, "MOM", seat[0], floor, **pose)
    sitting(c, "OWEN", m, "passenger", emo="smile", look=(-.9, .35), **LAP)
    c.save()
    c.translate(*m["hands"]["letter"])
    c.rotate(-.17)
    box(c, 1, 0, 76, 38, "fff3dc", 3)
    txt(c, "RENT PAID", 39, 15, 11, "556c62")
    txt(c, "IN FULL", 39, 30, 11, "556c62")
    c.restore()


def k07a(c):
    m = bg(c, "kitchen", table=False, pendant=False)
    K.poly(c, [(0,0),(K.W,0),(K.W,245),(1610,300),(1460,260),(1240,250),
               (1070,277),(932,343),(0,266)], "d2b698")
    hole = [(850,279),(964,233),(1012,242),(1083,221),(1194,240),(1269,212),
            (1357,235),(1475,228),(1574,269),(1518,280),(1499,311),(1419,298),
            (1358,335),(1250,314),(1190,348),(1102,323),(1041,351),(963,335),(928,311)]
    K.poly(c, hole, "3f3543")
    K.line(c, ((852,277),(817,258),(781,268),(723,238)), "8d6a60", 4)
    K.line(c, ((1517,279),(1588,291),(1629,263),(1697,277)), "8d6a60", 4)
    # The slab still hinges on the right edge. The lighter band is its broken edge.
    K.poly(c, [(1365,271),(1462,246),(1549,263),(1499,311),(1451,357),
               (1383,406),(1316,389),(1285,363),(1318,333)], "b19884")
    K.poly(c, [(1285,363),(1316,389),(1383,406),(1451,357),(1432,390),
               (1385,425),(1302,413)], "907363")
    K.line(c, ((1462,246),(1444,281),(1477,296),(1408,333),(1383,406)), "795f59", 4)
    rng = random.Random(38)
    for _ in range(27):
        x, y, r = rng.uniform(880,1530), rng.uniform(350,625), rng.uniform(4,18)
        K.poly(c, [(x-r,y-r*.4),(x+r*.8,y-r),(x+r,y+r*.35),(x,y+r)],
               rng.choice(("d5b89c","a78c7d","bf9d84")))
    y = m["floor_y"]
    pile(c, 1210, y, 1050, 492, 7)
    c.save()
    c.translate(979, 651)
    c.rotate(-.18)
    box(c, -26, 78, 316, 33, "87664e", 7)
    box(c, -26, 0, 310, 91, "648ac2", 14)
    box(c, -20, -18, 89, 38, "fff1df", 10)
    c.restore()
    c.save(); c.translate(1334, 668); c.rotate(.26)
    K.table(c, 0, 0, 194, 149)
    c.restore()
    coins(c, 801, 1574, 332, 685, 90, 9, 10)
    ch(c, "MOM", 636, y, **A.recoil(1))
    ch(c, "ROSIE", 475, y, **A.cower(.1, 1))
    standing(c, "OWEN", m, "right", **A.hands_on_head(.1, -1, "scared"))
    sb(c, "Owen! Where did this come from?", 687, 565, (633, 811), 36)


def k07b(c):
    m = bg(c, "garage", pig=True)
    y = m["floor_y"]
    for i in range(26):
        a = -math.pi / 2 + (i - 13) * .1; r = 93 + (i * 37) % 223
        ell(c, 1649+math.cos(a)*r, y-322+math.sin(a)*r*.8, 11, 6)
        fill_line(c, C("e4a060"), 2, C("7a4320"))
    coins(c, 1410, 1900, y-12, y+33, 53, 3, 8)
    (mx, pm), (ox, po) = A.hug_pair(1020, 840, y, HT["MOM"], HT["OWEN"], 1.)
    ch(c, "MOM", mx, y, **pm); ch(c, "OWEN", ox, y, **po)
    ch(c, "ROSIE", 1200, y, **A.merge(A.cheer(.2, -1), emo="laughcry"))
    sb(c, "We're okay. We're really okay.", 1000, 610, (1000, 817), 42)


def k08(c):
    m = bg(c, "bakery", stand=False, bench=False)
    x, y = 1270, m["floor_y"]
    ch(c, "LILY", x, y, **A.refuse(0, -1))
    r = draw_char(c, CAST["OWEN"], 978, y, HT["OWEN"],
                  A.merge(A.offer(1, -.55, .3), emo="shock", mouth=.3), .3)
    hx, hy = r["hands"]["r"]
    poly = [(hx-10,hy-11),(hx,hy-22),(hx+12,hy-11),(hx,hy+2)]
    K.poly(c, poly, "bfefff")
    box(c, 1576, 687, 165, 107, "3c3a49", 6)
    txt(c, "PENNY BOY", 1658, 732, 24, "ffd24a")
    txt(c, "9.1M views", 1658, 769, 22, "ffffff")
    sb(c, "I liked the pennies better.", 1300, 645, (1270, 861), 42)


def k09(c):
    m = bg(c, "main_street")
    rnd = random.Random(8)
    for _ in range(99):
        x, y = rnd.uniform(0, K.W), rnd.uniform(245, m["floor_y"]-70)
        c.save(); c.translate(x, y); c.rotate(rnd.uniform(-1, 1))
        box(c, -15, -7, 30, 14, "8fd08a", 2, "3a7a3a"); c.restore()

    def rider(c, x, y, s):
        pose = A.throw_money(.2, 1)
        rig = ch(c, "OWEN", x, y, s, **pose)
        E.held(c, CAST["OWEN"], rig, "r", "cash", HT["OWEN"]*s, angle=-.28)
        hx, hy = rig["hands"]["l"]
        for dx, dy, angle in ((-42, -13, -.28), (-86, -2, .31), (-124, 26, -.52)):
            c.save(); c.translate(hx+dx, hy+dy); c.rotate(angle)
            box(c, -12, -5, 24, 10, "8fd08a", 2, "3a7a3a"); c.restore()

    K.helicopter(c, 680, 200, .25, rotor_t=.2, rider=rider)
    box(c, 1070, 653, 220, 61, "fff7e8", 7)
    txt(c, "TV  $499", 1180, 698, 35, "222222")
    K.line(c, ((1084, 674), (1273, 699)), "d45353", 5)
    txt(c, "$998", 1180, 753, 44, "bc454a")
    K.crowd_layers(c, 32, 2368, m["floor_y"]+112, seed=12, t=.2)


def k10(c):
    m = bg(c, "bakery", "dusk")
    box(c, 600, 685, 179, 58, "f9e6cf", 6)
    txt(c, "BREAD $40", 689, 725, 27, "a04e48")
    sitting(c, "LILY", m, "bench", emo="sad", look=(.7, -.2), **LAP)
    ch(c, "OWEN", 1258, m["floor_y"], **A.look_down_shame(-1))
    bike(c, 1453, m["floor_y"]-4, 1.1, col="a95651")
    sb(c, "People say it's because of you. Is it?", 918, 651, (1010, 891), 38, 520)


def k11(c):
    m = bg(c, "bike_shop")
    standing(c, "OWEN", m, "left", **A.shout(.3, 1))
    r = draw_char(c, CAST["KAI"], *m["stand"]["right"], HT["KAI"], A.shout(.1, -1, at=True), .3)
    x, y = r["hands"]["l"]
    ell(c, x-6, y-5, 12, 10); fill_line(c, C("d8d8e0"), 3, C("2a2630"))
    sb(c, "I don't want ten bikes! I wanted MY bike!", 1450, 616, (1460, 850), 40, 560)


def k12(c):
    m = bg(c, "bakery", stand=False, bench=False, sign="PENNY BREAD")
    y = m["floor_y"]
    ch(c, "GRANDMA", 1040, y, emo="sad", look=(-.6, .7), hold="box")
    ch(c, "LILY", 760, y, **A.fists_clenched(.2, 1))
    ch(c, "OWEN", 1500, y, .95, **A.arms_crossed(-1, "neutral"))
    ch(c, "GUARD", 1340, y-24, **A.arms_crossed(-1, "neutral"))
    ch(c, "GUARD", 1700, y-24, **A.arms_crossed(-1, "neutral"))
    sb(c, "That was hers. Fifty years. You didn't even ask.", 770, 622, (760, 852), 38, 520)


def k13(c):
    m = bg(c, "grocery_checkout")
    standing(c, "MOM", m, "left", emo="sad", look=(-.6, .5), motion_yaw=-.3, reach={"l": (-.46, -.62)})
    standing(c, "ROSIE", m, "center", **A.merge(A.recoil(1), look=(.9, -.4)))
    standing(c, "OWEN", m, "right", **A.shout(.2, -1, at=True))
    box(c, 761, m["tops"]["belt"]-12, 59, 10, "8fd08a", 3, "3a7a3a")
    sb(c, "You were the one who was always broke!", 1670, 598, (1740, 846), 40, 540)


def k14(c):
    m = bg(c, "main_street", "dusk")
    y = m["floor_y"]
    pile(c, 1230, y, 1650, 436, 11)
    ch(c, "OWEN", 1060, y, **A.dig(.1, 1))
    box(c, 1172, 920, 46, 30, "e574a4", 8)
    ell(c, 1222, 933, 9, 6); fill_line(c, C("d3865b"), 2, C("7a4320"))
    ell(c, 1222, 931, 3, 2); fill_line(c, C("fa6da3"), 1)
    ch(c, "FIRE", 1500, y, **A.dig(.45, -1))
    ch(c, "FIRE", 808, y, **A.dig(.7, 1))
    box(c, 1490, 546, 166, 61, "3e455a", 6)
    txt(c, "6:09 AM", 1573, 588, 35, "ffdeae")


def k15(c):
    bg(c, "warehouse", "night", pile=1., lamp_x=1320)
    crest = K.pile_crest(1.)
    x = 1175
    height = HT["OWEN"]
    cup_x, cup_y = x+43, crest-91
    reaches = {"l": ((cup_x-x-13)/height, (cup_y-13-crest)/height),
               "r": ((cup_x-x+13)/height, (cup_y-11-crest)/height)}
    pose = A.kneel(1, "cry", reaches)
    pose.update(motion_yaw=1.09, root_y=.176, lean=.14, look=(.55, .85),
                ankles={"l": (-.19, -.038), "r": (-.10, -.038)})
    ch(c, "OWEN", x, crest, **pose)
    K.cup(c, cup_x, cup_y, "fff1c4", .86)


def k16(c):
    amount = .82
    bg(c, "warehouse", "night", pile=amount, open_door=True, lamp_x=1690)
    for x, y, scale in ((399, 1006, .39), (485, 1008, .40), (580, 1009, .38),
                        (676, 1010, .4), (752, 1012, .39)):
        ch(c, "CROWD", x, y, scale, emo="shock", look=(.7, -.65))
    ch(c, "MOM", 470, 1150, .95, **A.merge(A.hands_on_head(0, 1, "scared"), look=(.9, -.7)))
    ch(c, "ROSIE", 640, 1165, 1., **A.reach_up(1, "sad", -.95))
    ch(c, "LILY", 800, 1150, .95, emo="sad", look=(.9, -.6))
    crest = K.pile_crest(amount)
    K.piggy(c, 1335, crest, .85)
    point = (1225, crest)
    hammer = A.hammer_overhead(0., 1)
    hammer["reach"] = {"l": (.15, -.87), "r": (.19, -.89)}
    hammer["emo"] = "cry"
    ch(c, "KAI", 1065, crest, **A.merge(A.reach_up(1, "angry", -.62), look=(.9, -.2), mouth=.7))
    r = draw_char(c, CAST["OWEN"], *point, HT["OWEN"], hammer, .3)
    hx, hy = r["hands"]["r"]
    box(c, hx-6, hy-62, 12, 58, "a37558", 3)
    box(c, hx-35, hy-75, 70, 28, "686775", 5)
    box(c, 1470, 394, 287, 92, "292535", 9, "a55562")
    txt(c, "23:59:50", 1614, 458, 54, "f58081")
    sb(c, "I don't want it.", 1640, 215, (1260, 345), 46)


def k17(c):
    m = bg(c, "bakery", stand=False, bench=False, spring=True)
    standing(c, "LILY", m, "seller", **A.merge(A.nervous(.6, -1), look=(-.7, .1)))
    K.lemonade(c)
    y = m["tops"]["stand"]
    coins(c, 1430, 1465, y-7, y-4, 2, 4, 8)
    standing(c, "OWEN", m, "center", **A.merge(A.offer(1, -.6, .36), emo="blush"))
    standing(c, "GRANDMA", m, "left", .9, **A.merge(A.clap(.3, 1), emo="smile"))
    sb(c, "Fifty pennies. Bold.", 1500, 677, (1480, 850), 34)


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


CAM = dict(c01=(1250, 493, 1.46), c02=(1150, 758, 1.23), c03=(1260, 803, 1.74),
           c04=(1125, 780, 1.35), c05=(1235, 796, 1.46), c06=(1230, 695, 1.32),
           c07a=(1170, 665, 1.12), c07b=(1260, 778, 1.40), c08=(1200, 796, 1.60),
           c09=(1200, 675, .80), c10=(1100, 797, 1.55), c11=(1130, 791, 1.45),
           c12=(1230, 790, 1.38), c13=(1200, 785, 1.32), c14=(1230, 788, 1.36),
           c15=(1200, 478, 1.66), c16=(1000, 690, 1.05), c17=(1100, 787, 1.39))


def render(fn, scale=1 / 3, sid=None):
    sf = I.surf(W, H); c = cairo.Context(sf); c.set_source_rgb(1, 1, 1); c.paint()
    cx, cy, z = CAM.get(sid, (K.W / 2, K.H / 2, .8))
    cx = min(max(cx, W / 2 / z), K.W - W / 2 / z); cy = min(max(cy, H / 2 / z), K.H - H / 2 / z)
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
    d.text((g, 18), "MONEY DOUBLED — storyboard v4 (set kit round 2)", fill="#ffffff", font=fb)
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
