"""Chapter 1–4 shot list and blocking."""
from functools import lru_cache
import math

import cairo

import storyboard as S
import mcast as C
import msets as B
import acting as A
import emotion as E
import ifnlib as I
import sets_kit as K

STAGES = {
    "crest": ("warehouse", "night", (("pile", 1.), ("lamp_x", 585))),
    "outside": ("warehouse", "night", (("open_door", True),)),
    "kitchen": ("kitchen", "night", (("table", False),)),
    "bedroom": ("bedroom", "night", ()),
    "bakery": ("bakery", "day", (("bench", False), ("stand", False))),
}
M = K.MARKS


def beat(stage, camera, action, size="medium", dialogue=False):
    return stage, camera, size, action, dialogue


def register(r):
    def cuts(lid, stage, *entries):
        r.cut(lid, [beat(stage, *entry) for entry in entries])

    cuts("c01_n1", "crest",
         ((1200, 560, 1.05), "establish", "wide"),
         ((1240, 379, 1.63), "coins", "full"),
         ((1135, 278, 2.40), "crack", "mcu"))
    r.cut("c01_n2", [
        beat("crest", (1345, 318, 1.50), "clock", "full"),
        beat("outside", (1200, 900, 1.14), "town", "wide"),
        beat("outside", (1195, 873, 1.48), "family", "medium"),
    ])
    cuts("c01_n3", "outside",
         ((1200, 900, 1.37), "rosie", "full"),
         ((1615, 933, 3.42), "penny", "mcu"),
         ((1592, 922, 4.10), "penny", "cu"))

    cuts("c02_n1", "kitchen",
         ((1170, 805, 1.04), "table", "wide"),
         ((1240, 847, 2.02), "calculator", "medium"),
         ((1210, 840, 2.46), "calculator", "mcu"))
    cuts("c02_n2", "kitchen",
         ((1640, 844, 1.22), "arrive", "full"),
         ((600, 760, 2.18), "notice", "wide"),
         ((1220, 830, 2.32), "hide", "mcu"))
    cuts("c02_mom1", "kitchen", ((1430, 829, 1.93), "reassure", "medium", True))
    cuts("c02_n3", "kitchen",
         ((1625, 918, 2.15), "listen", "medium"),
         ((1515, 929, 2.83), "paint", "mcu"),
         ((1520, 934, 2.56), "deposit", "medium"))
    cuts("c02_rosie1", "kitchen", ((1630, 925, 2.48), "luck", "mcu", True))

    cuts("c03_n1", "bedroom",
         ((1430, 846, 1.43), "clink", "full"),
         ((1435, 893, 2.09), "shake", "medium"),
         ((1130, 927, 2.55), "two", "medium"))
    cuts("c03_n2", "bedroom",
         ((1150, 912, 2.55), "four", "medium"),
         ((1165, 840, 1.53), "blanket", "full"),
         ((1170, 875, 2.04), "eight", "medium"))
    cuts("c03_rosie2", "bedroom", ((1210, 879, 2.52), "magic", "mcu", True))
    cuts("c03_owen1", "bedroom", ((1125, 864, 2.52), "ours", "mcu", True))
    cuts("c03_n3", "bedroom",
         ((1180, 884, 2.20), "double", "medium"),
         ((1165, 847, 1.61), "wonder", "full"))

    cuts("c04_n1", "bakery",
         ((1110, 816, 1.27), "bakery", "full"),
         ((1480, 871, 1.75), "seller", "medium"),
         ((1230, 876, 1.65), "approach", "full"))
    cuts("c04_n2", "bakery",
         ((1250, 875, 1.81), "pay", "medium"),
         ((1450, 871, 2.19), "count", "mcu"))
    cuts("c04_lily1", "bakery", ((1410, 841, 1.91), "bold", "medium", True))
    cuts("c04_n3", "bakery",
         ((1040, 884, 2.62), "blush", "mcu"),
         ((971, 908, 1.57), "seat", "full"))
    cuts("c04_lily2", "bakery", ((1370, 849, 1.97), "question", "medium", True))
    cuts("c04_owen2", "bakery", ((1130, 853, 2.12), "answer", "medium", True))
    cuts("c04_n4", "bakery",
         ((1430, 862, 2.38), "tease", "mcu"),
         ((1090, 888, 2.38), "keep", "mcu"),
         ((1160, 881, 1.63), "ride", "full"))


def actor(c, shot, rigs, name, point, pose, u, t, keys, *, seat=None, prop=None):
    from mcore import speaking

    x, y = point
    face = E.arc(u, keys)
    p = A.merge(pose, face)
    if shot.line["who"] == name:
        mouth = speaking(shot, t)
        if mouth and p["emo"] in {"smile", "blush"} and face.get("mouth") != 0:
            p["emo"] = "neutral"
        p["mouth"] = mouth if p["emo"] in {"sad", "neutral", "scared"} else face.get("mouth", 0)
    p["blink"] = max(p.get("blink", 0), E.blink_track(t, sum(map(ord, name))))
    if seat:
        motion_yaw = p["motion_yaw"]
        p = K.seated_pose(seat, y, C.HT[name], p)
        p["face_yaw"] = motion_yaw
    rig = C.draw(c, name, x, y, p, t)
    rigs[name] = rig
    if prop:
        C.held(c, name, rig, *prop)
    return rig


def face(start, end, change=.7, **params):
    return [(0, start), (change, end, params)]


def penny(c, x, y, marked=False, radius=10):
    I.ell(c, x, y, radius, radius * .72)
    I.fill_line(c, I.C("d48a4a"), 2, I.C("81482a"))
    if marked:
        C.heart(c, x, y, radius * .50)


def dawn_sky(c, x, y, w, h):
    sky = cairo.LinearGradient(0, y, 0, y + h)
    for stop, color in ((0, "131e3e"), (.76, "26365d"), (.91, "505075"),
                        (.98, "a87877"), (1, "d79f7d")):
        sky.add_color_stop_rgb(stop, *I.C(color))
    c.rectangle(x, y, w, h)
    c.set_source(sky)
    c.fill()


def dawn_window(c, x, y, w, h):
    dawn_sky(c, x, y, w, h)
    K.box(c, x + w/2 - 6, y, 12, h, "3d465d", 2)
    K.box(c, x, y + h*.57, w, 12, "3d465d", 2)


@lru_cache(maxsize=1)
def loading_yard():
    """Reverse angle on the outside of the kit's loading door."""
    layer = I.surf(K.W, K.H)
    c = cairo.Context(layer)
    K.pavement(c, "night")
    door = M["warehouse"]["door_x"]
    dawn_sky(c, 0, 0, K.W, 871)
    K.gradient(c, 1280, 871, K.W - 1280, 117, "3a435d", "656a7d")
    K.box(c, 0, 302, 1280, 686, "68727e", 3)
    for x in range(0, 1280, 56):
        K.line(c, ((x, 310), (x, 984)), "505965", 2)
    K.box(c, 0, 297, 1290, 26, "3e4657", 4)
    K.box(c, door - 246, 506, 492, 482, "3c4353", 5)
    for y in range(518, 974, 25):
        K.box(c, door - 232, y, 464, 24, "717b87", 2)
    S.box(c, door - 132, 406, 264, 65, "414c5b", 4)
    S.txt(c, "LOADING BAY", door, 450, 31, "d4c9aa")
    K.box(c, 775, 510, 74, 21, "b89a70", 5)
    c.set_source_rgba(*I.C("202950"), .54)
    c.paint()
    K.halo(c, 811, 592, 398, 470, "f9bb72", .47)
    K.box(c, 1738, 750, 566, 251, "75839a", 18)
    K.box(c, 1781, 781, 334, 178, "596982", 5)
    S.txt(c, "LIVE  •  CHANNEL 8", 1949, 883, 24, "e5e9f4")
    for wheel in (1835, 2195):
        K.oval(c, wheel, 997, 37, 41, "252b41")
        K.oval(c, wheel, 997, 17, 19, "6a7790")
    K.line(c, ((1851, 752), (1851, 666)), "4c566b", 8)
    K.box(c, 1816, 650, 67, 30, "424e6a", 6)
    K.oval(c, 1826, 664, 13, 9, "fff3da")
    K.halo(c, 1815, 673, 250, 197, "fff1d3", .54)
    K.box(c, 1730, 800, 39, 29, "414b61", 5)
    K.oval(c, 1737, 814, 7, 10, "fff0cc")
    K.halo(c, 1714, 827, 161, 103, "ffe2b4", .31)
    return layer


def waiting_crowd(c, t, close=False):
    marks = M["warehouse"]["stand"]
    floor = M["warehouse"]["floor_y"]
    xs = [point[0] for point in marks.values()]
    # Perspective rows share the loading-yard axis defined by the stand marks.
    for row, (y, scale) in enumerate(((floor - 111, .42), (floor - 75, .56))):
        for index in range(10):
            x = xs[0] - 392 + index * 179 + row * 65
            if close and (abs(x - 1620) < 70 or abs(x - 1470) < 90):
                continue
            pose = A.merge(A.hug_self(t + index * .22, 1 if x < xs[1] else -1),
                           E.arc(t % 5, [(0, "sad"), (2.6, "scared", {"mouth": .35})]))
            pose["blink"] = max(pose.get("blink", 0), E.blink_track(t, row * 20 + index))
            I.draw_char(c, C.CAST["CROWD"], x, y, C.HT["CROWD"] * scale, pose, t)


@lru_cache(maxsize=1)
def yard_close_background():
    """Light optical softness behind Rosie, including the distant extras."""
    layer = I.surf(K.W // 2, K.H // 2)
    c = cairo.Context(layer)
    c.scale(.5, .5)
    c.set_source_surface(loading_yard())
    c.paint()
    waiting_crowd(c, 0, close=True)
    return layer


def warehouse(c, shot, u, t, rigs):
    mark = M["warehouse"]
    action = shot.action
    if shot.stage == "crest":
        dawn_window(c, 1740, 356, 386, 229)
        for x, y in ((810, 220), (1690, 240), (877, 380), (1530, 390)):
            S.crack(c, x, y, 127 + 38 * I.ease(u / 1.3), x)
        x = mark["stand"]["center"][0]
        crest = K.pile_crest(1)
        K.piggy(c, x + 96, crest, .78)
        S.box(c, 1510, 225, 228, 76, "292535", 10, "a55562")
        S.txt(c, "05:58", 1624, 279, 54, "f58081")
        for j in range(5):
            a = (u * .83 + j / 5) % 1
            penny(c, 1350 + 117 * a + j * 6, crest + 24 + 118 * a * a, radius=5)
        sway = math.sin(3.7 * u)
        hands = {"l": (-.29, -.55 + .045*sway), "r": (.33, -.59 - .04*sway)}
        if action == "crack":
            hands = {"l": (-.30, -.72), "r": (.25, -.50 + .04*sway)}
        elif action == "clock":
            hands = {"l": (-.24, -.43), "r": (.33, -.65 + .03*sway)}
        pose = A.merge(A.talk(u, 1), reach=hands, root_x=.012*sway,
                       lean=.075*sway, look=(.52, -.35) if action == "clock" else (-.40, .83))
        actor(c, shot, rigs, "OWEN", (x, crest), pose, u, t,
              face("sad", "scared", .96, mouth=.65))
        return

    if action == "penny":
        c.save()
        c.scale(2, 2)
        c.set_source_surface(yard_close_background())
        c.paint()
        c.restore()
    else:
        c.set_source_surface(loading_yard())
        c.paint()
        waiting_crowd(c, t)
    if action in {"town", "family"}:
        actor(c, shot, rigs, "KAI", mark["stand"]["left" if action == "town" else "right"], A.hug_self(u), u, t,
              face("sad", "scared"))
    if action in {"town", "family", "rosie"}:
        actor(c, shot, rigs, "MOM", mark["stand"]["center"], A.hug_self(u, -1), u, t,
              face("sad", "scared", 1.1))
    if action == "penny":
        c.save()
        c.translate(1470, 1074)
        c.scale(.57, .57)
        C.draw(c, "MOM", 0, 0, A.merge(A.talk(u, 1, .1), look=(.63, .35),
                                       emo="sad", mouth=.12), t)
        c.restore()
    if action == "family":
        actor(c, shot, rigs, "LILY", mark["stand"]["left"], A.plead(u), u, t,
              face("sad", "scared", .9))
    if action not in {"town", "family"}:
        actor(c, shot, rigs, "ROSIE", mark["stand"]["right"], A.offer(-1, -.72, .26),
              u, t, face("sad", "scared" if action == "family" else "smile", 1.05),
              prop=("l", "penny"))


def kitchen(c, shot, u, t, rigs):
    m = M["kitchen"]
    a = shot.action
    seat = m["seats"]["chair"]
    floor = m["seat_floors"]["chair"]
    if a in {"table", "calculator", "hide", "reassure", "arrive"}:
        mom = A.slump(1) if a in {"table", "calculator"} else A.talk(u, 1, .2)
        if a in {"table", "calculator"}:
            cx, ky = m["hands"]["calculator"]
            mom["reach"] = {"r": A.to_reach(seat[0], floor, C.HT["MOM"],
                                           (cx - 9 + 11 * math.sin(u * 6), ky + 22 - 5 * abs(math.sin(u * 8))))}
        if a == "hide":
            mom["reach"] = {"r": A.to_reach(seat[0], floor, C.HT["MOM"],
                                           (1248 + 15 * I.ease(u), m["tops"]["table"] - 12))}
        actor(c, shot, rigs, "MOM", (seat[0], floor), mom, u, t,
              face("sad", "smile" if a == "reassure" else "sad", .75, mouth=0), seat=seat)
    K.kitchen_table(c, "night")
    if a in {"arrive", "reassure", "listen", "luck"}:
        ox, oy = m["stand"]["right"]
        if a == "arrive":
            ox = m["door_x"] + 47
            pose = A.merge(A.talk(u, -1, .1),
                           reach={"r": A.to_reach(ox, oy, C.HT["OWEN"], (m["door_x"] + 115, 921))},
                           look=(-.84, .16))
        elif a == "reassure":
            step = I.ease(u / .85)
            ox -= 62 * step
            pose = A.merge(A.talk(u, -1, .15), shrug=.034 * math.sin(math.pi * step),
                           reach={"l": (-.22, -.48), "r": (.19, -.48)})
            pose["ankles"] = {"l": (-.12 - .06 * math.sin(step * math.pi), -.033 - .08 * math.sin(step * math.pi)),
                              "r": (.07, -.033)}
        else:
            ox = 1735
            pose = A.crouch(-1, "smile", {"l": (-.24, -.37), "r": (.10, -.39)})
            pose["look"] = (-.83, .13)
        actor(c, shot, rigs, "OWEN", (ox, oy), pose, u, t,
              face("sad", "smile" if a in {"luck", "listen"} else "scared", 1.0, mouth=0))
    if a in {"listen", "paint", "deposit", "luck"}:
        x, y = m["stand"]["child"]
        pose = A.offer(-1, -.60, .26)
        pig_x = x - 73
        pig_y = y - 100
        slot = (pig_x - 6, pig_y - 103 * .46)
        if a in {"deposit", "luck"}:
            K.seat(c, pig_x, pig_y, y, w=82, color="9b7369", back=False)
            K.piggy(c, pig_x, pig_y, .46)
        if a == "luck":
            pose = A.talk(u, 1, .24)
        if a == "deposit":
            pose["reach"]["l"] = A.to_reach(x, y, C.HT["ROSIE"], (slot[0], slot[1] - 17))
        if a in {"paint", "deposit"}:
            pose["reach"]["r"] = (-.14 + .045 * math.sin(5*u), -.68)
        rig = actor(c, shot, rigs, "ROSIE", (x, y), pose, u, t,
                    face("sad", "smile", .76), prop=("l", "penny") if a != "luck" and (a != "deposit" or u < 1.45) else None)
        hx, hy = rig["hands"]["l"]
        if a == "paint":
            rx, ry = rig["hands"]["r"]
            S.box(c, rx - 3, ry - 11, 6, 19, "da5988", 2)
            K.line(c, ((rx - 1, ry - 8), (hx, hy - 14)), "e06d9d", 2)
        if a == "deposit" and 1.45 <= u <= 1.82:
            k = ((u - 1.45) / .37) ** 2
            penny(c, hx, hy - 8 + (slot[1] - hy + 8) * k, True, 7)


def mattress(c):
    """Expose the quilt's top plane and the seam above its hanging edge."""
    K.poly(c, [(889, 921), (1442, 921), (1480, 995), (845, 995)], "8f9cbe")
    for x in range(905, 1450, 57):
        K.line(c, ((x, 922), (x + (x - 1165) * .12, 992)), "a7b0ca", 2)
    K.line(c, ((848, 994), (1478, 994)), "b9bfd1", 4)


def blanket_fort(c):
    """A quilt stretched between two pillow-backed supports on the bed."""
    K.box(c, 858, 725, 78, 212, "67536a", 17)
    K.box(c, 1394, 722, 74, 215, "67536a", 17)
    for x, y, slant in ((884, 835, -.13), (1435, 833, .13)):
        c.save()
        c.translate(x, y)
        c.rotate(slant)
        K.box(c, -53, -93, 106, 174, "b1a1b9", 25)
        K.box(c, -46, -85, 92, 158, "c9b9cd", 22)
        K.line(c, ((-30, 64), (3, 58), (34, 65)), "ad99b4", 2)
        c.restore()

    shade = cairo.LinearGradient(0, 666, 0, 938)
    shade.add_color_stop_rgb(0, *I.C("687c9f"))
    shade.add_color_stop_rgb(.32, *I.C("384767"))
    shade.add_color_stop_rgb(1, *I.C("515d78"))
    c.move_to(854, 928)
    c.curve_to(870, 841, 861, 767, 911, 724)
    c.curve_to(1022, 647, 1306, 647, 1416, 715)
    c.curve_to(1469, 747, 1469, 860, 1480, 928)
    c.close_path()
    c.set_source(shade)
    c.fill()

    fabric = cairo.LinearGradient(0, 645, 0, 925)
    for stop, color in ((0, "a1acc8"), (.27, "7385a9"), (.61, "4e6188"), (1, "7687ab")):
        fabric.add_color_stop_rgb(stop, *I.C(color))
    c.move_to(844, 936)
    c.curve_to(855, 805, 844, 744, 897, 709)
    c.curve_to(1008, 637, 1302, 627, 1428, 702)
    c.curve_to(1492, 733, 1484, 825, 1491, 936)
    c.line_to(1451, 933)
    c.curve_to(1451, 830, 1445, 763, 1407, 742)
    c.curve_to(1288, 684, 1044, 686, 925, 748)
    c.curve_to(888, 778, 890, 855, 884, 934)
    c.close_path()
    c.set_source(fabric)
    c.fill_preserve()
    c.set_source_rgb(*I.C("36445f"))
    c.set_line_width(4)
    c.stroke()
    K.line(c, ((861, 927), (869, 807), (881, 755), (908, 727)), "9aabcb", 3)
    K.line(c, ((1441, 730), (1462, 776), (1469, 862), (1473, 928)), "a3b0cb", 3)
    # Binding stitches along the lip and the two hanging folds.
    c.move_to(879, 921)
    c.curve_to(885, 806, 873, 759, 918, 735)
    c.curve_to(1038, 667, 1308, 667, 1415, 730)
    c.curve_to(1460, 752, 1460, 823, 1459, 921)
    c.set_source_rgba(*I.C("c3cee0"), .54)
    c.set_line_width(2)
    c.set_dash([4, 6])
    c.stroke()
    c.set_dash([])


def flashlight(c, x, y):
    """A torch lying on its side, throwing a pool of light along the quilt."""
    beam = cairo.LinearGradient(x + 25, 0, x + 178, 0)
    beam.add_color_stop_rgba(0, 1, .89, .60, .59)
    beam.add_color_stop_rgba(1, 1, .89, .60, 0)
    c.move_to(x + 23, y - 19)
    c.line_to(x + 178, y - 8)
    c.line_to(x + 149, y + 21)
    c.line_to(x + 23, y - 4)
    c.close_path()
    c.set_source(beam)
    c.fill()
    K.oval(c, x - 4, y, 29, 5, "555f78")
    K.box(c, x - 27, y - 16, 47, 16, "263448", 6)
    K.box(c, x - 23, y - 15, 36, 5, "71829a", 2)
    K.box(c, x - 19, y - 18, 10, 5, "cf8655", 2)
    K.box(c, x + 11, y - 21, 15, 21, "526580", 4)
    K.oval(c, x + 25, y - 10, 4, 9, "fff3bb")


def bedroom(c, shot, u, t, rigs):
    m = M["bedroom"]
    a = shot.action
    if a in {"clink", "shake"}:
        point = m["stand"]["right"]
        pose = A.offer(-1, -.56, .23)
        pose["reach"]["l"] = (-.23, -.58 + .025 * math.sin(u * 15))
        rig = actor(c, shot, rigs, "OWEN", point, pose, u, t,
                    face("sad", "shock", .4, mouth=.58))
        px, py = rig["hands"]["l"]
        K.piggy(c, px - 13, py + 12, .51)
        I._mitten(c, C.CAST["OWEN"], px, py, C.HT["OWEN"], 0, True)
        return
    early = a in {"two", "four"}
    if not early:
        blanket_fort(c)
    mattress(c)
    if not early:
        flashlight(c, 1113, 951)
    K.piggy(c, 1390 if early else 1410, 963, .51 if early else .42)

    number = {"two": 2, "four": 4, "blanket": 4, "double": 16, "wonder": 16}.get(a, 8)
    if a in {"two", "four", "double"} and u < .52:
        number //= 2
    for i in range(number):
        px, py = 1152 + (i % 8) * 19, 959 + (i // 8) * 17
        K.oval(c, px + 1, py + 4, 9, 4, "696078")
        penny(c, px, py, i == 0, 9 if i == 0 else 8)

    if early:
        floor = m["seat_floors"]["bed"]
        pose = K.seated_pose((1048, 952), floor, C.HT["OWEN"], A.offer(1, -.51, .25))
        pose.update(motion_yaw=.44, look=(.67, .58), seat_contact=.88,
                    ankles={"l": (.015, -.451), "r": (.17, -.447)})
        actor(c, shot, rigs, "OWEN", (1048, floor), pose, u, t,
              face("shock", "smile", .68, mouth=0))
        return

    for name, sx, direction in (("OWEN", 1020, 1), ("ROSIE", 1336, -1)):
        bob = .035 * math.sin(u * 4)
        toward = "r" if direction > 0 else "l"
        away = "l" if direction > 0 else "r"
        hands = {toward: (.21 * direction, -.42 + bob), away: (-.11 * direction, -.34 - bob)}
        pose = A.kneel(direction, "smile", hands)
        pose.update(motion_yaw=.95*direction, root_y=.21,
                    ankles={toward: (-.19*direction, -.039), away: (-.26*direction, -.044)})
        pose["look"] = (.65 * direction, .48 if a in {"double", "eight"} else .12)
        final = "laugh" if a in {"wonder", "eight", "blanket"} else "smile"
        actor(c, shot, rigs, name, (sx, 966), pose, u, t,
              face("smile", final, .68, mouth=.75 if final == "laugh" else 0))


def bakery(c, shot, u, t, rigs):
    m = M["bakery"]
    a = shot.action
    lx, ly = m["stand"]["seller"]
    ox, oy = m["stand"]["center"]
    table = m["tops"]["stand"]
    bike_x = m["stand"]["left"][0] + 82
    if a not in {"blush", "keep", "ride", "seat"}:
        lily = A.talk(u, -1, .4) if a in {"bold", "question", "tease"} else A.offer(-1, -.60, .29)
        if a == "count":
            lily["reach"] = {"l": A.to_reach(lx, ly, C.HT["LILY"],
                                            (lx - 82 + 12 * math.sin(u * 9), table - 5))}
            lily["look"] = (-.92, -.03)
        if a == "question":
            lily["look"] = (-.86, .62)
        if a == "seller":
            lily["reach"]["l"] = (-.22, -.76)
        rig = actor(c, shot, rigs, "LILY", (lx, ly), lily, u, t,
                    face("neutral" if a in {"seller", "count"} else "smile",
                         "laugh" if a == "tease" else "smile", .66,
                         **({"mouth": .84} if a == "tease" else {})),
                    prop=("l", "lemonade") if a == "seller" else None)
    B.lemonade_stand(c)
    if a in {"pay", "count", "bold"}:
        for i in range(12):
            penny(c, 1370 + 8 * (i % 6), table - 3 - 7 * (i // 6), radius=5)
    if a not in {"seller", "count", "bold", "tease"}:
        if a == "ride":
            # Stage the exit along the pavement at the bakery's stand-mark depth.
            bike_x = ox + 170 - 106 * u
            bx = bike_x
            floor = oy
            pose = A.offer(-1, -.48, .29)
            pose["lean"] = -.16
            pose["root_y"] = -.12
            phase = math.tau * 1.7 * u
            pose["ankles"] = {}
            for side, offset in (("l", math.pi), ("r", 0)):
                pedal = phase + offset
                pose["ankles"][side] = (-.04 + .057 * math.cos(pedal),
                                        -.19 + .05 * math.sin(pedal))
            pose["reach"]["l"] = (-84 / C.HT["OWEN"], -173 / C.HT["OWEN"])
            pose["reach"]["r"] = (.28, -.65)
            c.save()
            c.translate(bike_x, 0)
            c.scale(-1, 1)
            S.bike(c, 0, floor, 1.28, col="a95651", seat=False)
            c.restore()
            for dx, dy in pose["ankles"].values():
                pedal_x = bx + dx * C.HT["OWEN"]
                pedal_y = floor + (dy + .039) * C.HT["OWEN"]
                K.line(c, ((bx, floor - 52), (pedal_x, pedal_y)), "48404c", 4)
                K.line(c, ((pedal_x-9, pedal_y), (pedal_x+10, pedal_y)), "24232b", 5)
            K.line(c, ((bike_x - 72, floor - 148), (bike_x - 84, floor - 173),
                       (bike_x - 103, floor - 173)), "34323b", 6)
            actor(c, shot, rigs, "OWEN", (bx, floor), pose, u, t,
                  face("smile", "laugh", .65, mouth=.80), prop=("r", "lemonade"))
            return
        S.bike(c, bike_x, oy, 1.08, col="a95651", seat=False)
        pose = A.nervous(u, 1)
        prop = None
        if a == "pay":
            ox += (lx - ox) * .43
            put_down = I.ease((u - .6) / .8)
            pose = A.offer(1, -.62, .31)
            pose["reach"]["r"] = A.to_reach(ox, oy, C.HT["OWEN"],
                                            (1306 + 24 * put_down, table - 19 + 25 * put_down))
            prop = ("r", "coin") if u < 1.4 else None
            if u >= 1.4:
                penny(c, 1330, table - 2, radius=6)
        if a == "keep":
            pose = A.offer(1, -.62, .31)
            prop = ("r", "lemonade")
        if a == "answer":
            pose = A.talk(u, 1, .35)
        if a == "seat":
            pose = A.offer(-1, -.54, .25)
            pose["look"] = (-.9, .62)
        actor(c, shot, rigs, "OWEN", (ox, oy), pose, u, t,
              face("neutral" if a in {"bakery", "approach"} else "blush",
                   "laugh" if a == "keep" else "blush", .76), prop=prop)


def play(c, shot, u, t, rigs):
    if shot.stage in {"crest", "outside"}:
        warehouse(c, shot, u, t, rigs)
    elif shot.stage == "kitchen":
        kitchen(c, shot, u, t, rigs)
    elif shot.stage == "bedroom":
        bedroom(c, shot, u, t, rigs)
    else:
        bakery(c, shot, u, t, rigs)
