"""Chapter 1–4 shot list and blocking."""
from functools import lru_cache
import math

import cairo

import storyboard as S
import mcast as C
import acting as A
import emotion as E
import ifnlib as I
import sets_kit as K

STAGES = {
    "crest": ("warehouse", "night", (("pile", 1.),)),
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
        beat("outside", (1250, 873, 1.75), "family", "medium"),
    ])
    cuts("c01_n3", "outside",
         ((1200, 900, 1.37), "rosie", "full"),
         ((1570, 925, 2.63), "penny", "mcu"),
         ((1585, 930, 3.12), "penny", "cu"))

    cuts("c02_n1", "kitchen",
         ((1170, 805, 1.04), "table", "wide"),
         ((1240, 847, 2.02), "calculator", "medium"),
         ((1210, 840, 2.46), "calculator", "mcu"))
    cuts("c02_n2", "kitchen",
         ((1600, 844, 1.69), "arrive", "full"),
         ((600, 760, 2.18), "notice", "wide"),
         ((1220, 830, 2.32), "hide", "mcu"))
    cuts("c02_mom1", "kitchen", ((1430, 829, 1.93), "reassure", "medium", True))
    cuts("c02_n3", "kitchen",
         ((1520, 904, 1.85), "listen", "medium"),
         ((1515, 929, 2.83), "paint", "mcu"),
         ((1520, 934, 2.56), "deposit", "medium"))
    cuts("c02_rosie1", "kitchen", ((1630, 908, 2.58), "luck", "mcu", True))

    cuts("c03_n1", "bedroom",
         ((1430, 846, 1.43), "clink", "full"),
         ((1435, 893, 2.09), "shake", "medium"),
         ((1220, 937, 2.55), "two", "medium"))
    cuts("c03_n2", "bedroom",
         ((1215, 937, 2.55), "four", "medium"),
         ((1210, 888, 1.60), "blanket", "full"),
         ((1220, 897, 2.06), "eight", "medium"))
    cuts("c03_rosie2", "bedroom", ((1265, 896, 2.30), "magic", "mcu", True))
    cuts("c03_owen1", "bedroom", ((1065, 886, 2.66), "ours", "mcu", True))
    cuts("c03_n3", "bedroom",
         ((1210, 921, 2.30), "double", "medium"),
         ((1200, 874, 1.66), "wonder", "full"))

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
         ((1010, 908, 1.57), "seat", "full"))
    cuts("c04_lily2", "bakery", ((1415, 849, 2.07), "question", "medium", True))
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


@lru_cache(maxsize=1)
def backdrop_people():
    """Outside silhouettes at distant ground marks projected into the loading door."""
    layer = I.surf(475, 550)
    ctx = cairo.Context(layer)
    # The projection only shows silhouettes through the open doorway.
    for row, scale in enumerate((.39, .49, .62)):
        ctx.save()
        ctx.translate(-15 + row * 25, 93 + row * 60)
        ctx.scale(scale, scale)
        for index, (x, _) in enumerate(M["warehouse"]["stand"].values()):
            pose = A.merge(A.hug_self(index * .2, (-1) ** index, "sad"),
                           E.arc(row * .28, [(0, "sad"), (.35, "scared")]),
                           blink=E.blink_track(row * .28, index))
            I.draw_char(ctx, C.CAST["CROWD"], x - 440, 790 - row * 75, 385, pose)
        ctx.restore()
    return layer


def warehouse(c, shot, u, t, rigs):
    mark = M["warehouse"]
    action = shot.action
    if shot.stage == "crest":
        for x, y in ((810, 220), (1690, 240), (877, 380), (1530, 390)):
            S.crack(c, x, y, 127 + 38 * I.ease(u / 1.3), x)
        x = mark["stand"]["center"][0]
        crest = K.pile_crest(1)
        K.piggy(c, x + 96, crest, .78)
        S.box(c, 1510, 225, 228, 76, "292535", 10, "a55562")
        S.txt(c, "23:58", 1624, 279, 54, "f58081")
        for j in range(5):
            a = (u * .83 + j / 5) % 1
            penny(c, 1350 + 117 * a + j * 6, crest + 24 + 118 * a * a, radius=5)
        pose = A.cower(u, 1) if action == "crack" else A.hug_self(u, 1)
        if action == "crack":
            pose["arms_back"] = True
        actor(c, shot, rigs, "OWEN", (x, crest), pose, u, t,
              face("sad", "scared", .96, mouth=.65))
        return

    c.save()
    c.rectangle(320, 453, 461, 546)
    c.clip()
    c.set_source_surface(backdrop_people(), 320, 453)
    c.paint_with_alpha(.63)
    c.restore()
    if action == "town":
        actor(c, shot, rigs, "KAI", mark["stand"]["left"], A.hug_self(u), u, t,
              face("sad", "scared"))
    if action in {"town", "family", "rosie"}:
        actor(c, shot, rigs, "MOM", mark["stand"]["center"], A.hug_self(u, -1), u, t,
              face("sad", "scared", 1.1))
    if action == "family":
        actor(c, shot, rigs, "LILY", mark["stand"]["left"], A.plead(u), u, t,
              face("sad", "scared", .9))
    if action != "town":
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
            mom = A.offer(1, -.55, .29)
        actor(c, shot, rigs, "MOM", (seat[0], floor), mom, u, t,
              face("sad", "smile" if a == "reassure" else "sad", .75, mouth=0), seat=seat)
    K.kitchen_table(c, "night")
    if a == "notice":
        x, y = m["hands"]["notice"]
        S.box(c, x - 11, y - 15, 101, 77, "ce91a6", 3)
        S.txt(c, "FINAL", x + 39, y + 14, 20, "613a54")
        S.txt(c, "NOTICE", x + 39, y + 40, 20, "613a54")
    if a == "hide":
        progress = I.ease(u / 1.05)
        x, y = seat[0] + 110, m["tops"]["table"] - 13
        S.box(c, x - 42 * max(.06, abs(math.cos(math.pi * progress))), y - 7,
              84 * max(.06, abs(math.cos(math.pi * progress))), 22, "e2abbc" if progress < .5 else "ece2db", 3)
    if a in {"arrive", "reassure", "luck"}:
        actor(c, shot, rigs, "OWEN", m["stand"]["right"], A.hug_self(u, -1), u, t,
              face("sad", "smile" if a == "luck" else "scared", 1.0, mouth=0))
    if a in {"listen", "paint", "deposit", "luck"}:
        x, y = m["stand"]["child"]
        pose = A.offer(-1, -.60, .26)
        if a in {"paint", "deposit"}:
            pose["reach"]["r"] = (-.14 + .045 * math.sin(5*u), -.68)
        rig = actor(c, shot, rigs, "ROSIE", (x, y), pose, u, t,
                    face("sad", "smile", .76), prop=("l", "penny") if a != "deposit" or u < 1.45 else None)
        hx, hy = rig["hands"]["l"]
        if a == "paint":
            rx, ry = rig["hands"]["r"]
            S.box(c, rx - 3, ry - 11, 6, 19, "da5988", 2)
            K.line(c, ((rx - 1, ry - 8), (hx, hy - 14)), "e06d9d", 2)
        if a in {"deposit", "luck"}:
            # Pig sits on the kitchen table, with its slot directly below the offer.
            py = m["tops"]["table"]
            K.piggy(c, hx, py, .61)
            if a == "deposit" and 1.45 <= u <= 1.82:
                k = ((u - 1.45) / .37) ** 2
                penny(c, hx, hy - 8 + (py - 42 - hy + 8) * k, True, 7)


def bedroom(c, shot, u, t, rigs):
    m = M["bedroom"]
    x, y = m["seats"]["bed"]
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
    if a in {"blanket", "eight", "magic", "ours", "wonder", "double"}:
        c.move_to(x - 267, y)
        c.curve_to(x - 183, y - 302, x + 219, y - 314, x + 366, y)
        c.close_path()
        I.fill_line(c, I.C("465a87"), 4, I.C("343e64"))
        S.warmglow(c, x + 85, y - 8, 205, .51)
    number = {"two": 2, "four": 4, "blanket": 4, "double": 16, "wonder": 16}.get(a, 8)
    if a in {"two", "four", "double"}:
        number = max(1, math.ceil(number * I.ease((u + .22) / 1.0)))
    for i in range(number):
        penny(c, x + 16 + (i % 8) * 18, y + 2 + (i // 8) * 15, i == 0, 8)
    if a in {"blanket", "eight", "magic", "ours", "wonder", "double"}:
        S.box(c, x + 73, y + 25, 38, 12, "56596c", 4)
        K.oval(c, x + 110, y + 31, 3, 5, "ffe5a0")
    for name, sx, direction in (("OWEN", x - 61, 1), ("ROSIE", x + 222, -1)):
        if name == "ROSIE" and a in {"two", "four", "ours"}:
            continue
        feet = m["seat_floors"]["bed"]
        pose = A.clap(u, direction) if a in {"wonder", "eight"} else A.talk(u, direction, .27)
        pose["look"] = (.60 * direction, .50 if a in {"two", "four", "double", "eight"} else .07)
        final = "laugh" if a in {"wonder", "eight", "blanket"} else "smile"
        actor(c, shot, rigs, name, (sx, feet), pose, u, t,
              face("shock" if a in {"two", "four"} else "smile", final, .68, mouth=.75 if final == "laugh" else 0),
              seat=(sx, y))


def bakery(c, shot, u, t, rigs):
    m = M["bakery"]
    a = shot.action
    lx, ly = m["stand"]["seller"]
    ox, oy = m["stand"]["center"]
    table = m["tops"]["stand"]
    bike_x = m["stand"]["left"][0] + 82
    if a not in {"blush", "keep", "ride"}:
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
    K.lemonade(c)
    if a in {"pay", "count", "bold"}:
        for i in range(12):
            penny(c, 1370 + 8 * (i % 6), table - 3 - 7 * (i // 6), radius=5)
    if a not in {"seller", "count", "bold", "tease"}:
        if a == "ride":
            # Stage the exit along the pavement at the bakery's stand-mark depth.
            bike_x = ox - 26 + 90 * u
            bx = bike_x
            floor = oy
            pose = A.offer(1, -.48, .29)
            pose["lean"] = .20
            pose["root_y"] = -.12
            phase = math.tau * 1.7 * u
            pose["ankles"] = {}
            for side, offset in (("l", math.pi), ("r", 0)):
                pedal = phase + offset
                pose["ankles"][side] = (.064 + .057 * math.cos(pedal),
                                        -.19 + .05 * math.sin(pedal))
            pose["reach"]["r"] = (84 / C.HT["OWEN"], -173 / C.HT["OWEN"])
            S.bike(c, bike_x, floor, 1.28, col="a95651", seat=False)
            K.line(c, ((bike_x + 72, floor - 148), (bike_x + 84, floor - 173),
                       (bike_x + 103, floor - 173)), "34323b", 6)
            actor(c, shot, rigs, "OWEN", (bx, floor), pose, u, t,
                  face("smile", "laugh", .65, mouth=.80), prop=("l", "lemonade"))
            return
        S.bike(c, bike_x, oy, 1.08, col="a95651", seat=False)
        pose = A.nervous(u, 1)
        prop = None
        if a in {"pay", "keep"}:
            pose = A.offer(1, -.62, .31)
            prop = ("r", "coin" if a == "pay" else "lemonade")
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
