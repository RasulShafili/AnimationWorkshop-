"""c08 NORMAL — the gate is just a gate (it never glows); last in every race again, the egg still wins; the truth on
camera + mopping Leo's dojo; Leo's wrist heals, world champion, teaches Ben the slow way; Maya: "You're terrible at
this. I like it." (red ears); Rosie ties a new bracelet: R and H; breakfast — the cereal drops and every flake hits
the floor; "Morning, Rosie." "Morning, Ben."; the question. Ben = normal (stage 1 hoodie) throughout."""
import math
import random

import nv_kit as KT
from nv_kit import (A, I, CA, MQ, MV, B, act, ben, hb, H, idle, talk, walking, seg, ease, eout, lerp,
                    box, oval, poly, line, label, halo, gradient)

K, GNC, GDC, TR, LD, TV = ("kitchen", "garden_gate:night+closed", "garden_gate+closed", "running_track", "leo_dojo",
                           "tv_studio")
F = 1120
GF = 1180

CUTS = [
    ("c08_n1", [B(GNC, 1150, 820, 1.2, "gate_check", "full"),
                B(GNC, 1472, 880, 2.6, "gate_dark", "close")], [("it never", .7)]),
    ("c08_n2", [B(TR, 1200, 900, 1.0, "egg_race_again", "wide"),
                B(TR, 1700, 860, 1.6, "egg_wins_again", "full")], [("the egg", .55)]),
    ("c08_n3", [B(K, 1200, 675, 1.0, "truth_tv", "close"),
                B(LD, 1200, 760, 1.2, "mop_dojo", "full")], [("every saturday", .45)]),
    ("c08_n4", [B(K, 1200, 675, 1.0, "wrist_heals", "close"),
                B(TV, 1200, 700, 1.0, "leo_champion", "wide"),
                B(LD, 1200, 760, 1.25, "slow_karate", "full")], [("in spring", .22), ("then he", .58)]),
    ("c08_n6", [B(K, 1250, 760, 1.6, "new_bracelet", "medium"),
                B(K, 1200, 675, 1.0, "beads_rh", "close")], [("two beads", .42)]),
    ("c08_n7", [B(K, 1190, 760, 1.25, "cereal_drop_again", "full"),
                B(K, 1150, 1130, 3.4, "flakes_floor", "close")], [("every single", .62)]),
    ("c08_b1", [B(K, 1250, 820, 1.7, "morning_rosie", "medium", True)], None),
    ("c08_r1", [B(K, 1050, 760, 2.1, "morning_ben", "close", True)], None),
    ("c08_n8", [B(GDC, 1300, 760, 1.0, "the_question", "wide")], None),
]

ROSIE_X, BEN_X = 860, 1420


def nb(k, x, floor, pose, scale=1., **kw):
    return ben(k, "normal", x, floor, pose, scale, **kw)


# ------------------------------------------------------------------ c08_n1 the gate
def gate_check(k):
    """Night: Ben in his hoodie with a torch walks to the old gate, shines the light on it. Nothing."""
    c, p = k.c, k.p
    x0 = KT.walk_to(k, hb("normal") * .65, 1290, 1, .6)[0]
    y = 1100 - 60 * I.clamp((x0 - 1000) / 290)
    sc = KT.garden_scale("normal", y)                      # v3 E7: same garden depth scale as the gate
    h = hb("normal") * .65
    x, w_ = KT.walk_to(k, h, 1290, 1, .6)
    rig = nb(k, x, y, A.merge(walking(k, 1, .6, "neutral") if w_ else idle(k, 1, "neutral"), motion_yaw=.4,
                              look=(.8, -.1), reach={"r": (.30, -.62)}), sc)
    hx, hy = rig["hands"]["r"]
    box(c, hx - 8, hy - 12, 40, 22, "3a3d48", 6)                  # torch
    c.save(); c.new_path(); c.move_to(hx + 30, hy - 4)
    c.line_to(1520, 760); c.line_to(1520, 975); c.close_path()
    c.set_source_rgba(1, .97, .8, .22); c.fill(); c.restore()
    halo(c, 1480, 860, 130, 140, "fff6d0", .35)


def gate_dark(k):
    """Close: the plank gate shut, snow on its posts. It never glows."""
    c = k.c
    halo(c, 1472 + 30 * math.sin(k.t * .7), 840, 120, 130, "fff6d0", .25)   # the torch circle wandering over it


# ------------------------------------------------------------------ c08_n2 the race
def egg_race_again(k):
    import shots_c02 as C02
    C02.egg_race(k)


def egg_wins_again(k):
    import shots_c02 as C02
    C02.egg_rolls(k)


# ------------------------------------------------------------------ c08_n3 the truth, the mop
def truth_tv(k):
    """TV: Ben at a microphone, small and serious — the truth about the fight. Lower third."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "2a2238", "171320")
    x, y, w, h = 300, 190, 1800, 980
    c.save(); c.rectangle(x, y, w, h); c.clip()
    gradient(c, x, y, w, h, "e8eef8", "c8d4e8")
    for row in range(4):                                           # press wall (step-and-repeat logos)
        for j in range(8):
            lx, ly = x + 120 + j * 240 + (row % 2) * 120, y + 90 + row * 150
            label(c, "NEWS 7" if (j + row) % 2 else "PINEWOOD", lx, ly, 34, "9aa8c4")
    nb(k, 1200, y + h - 150, A.merge(talk(k, 1, "sad", .25), motion_yaw=.1, look=(.1, .1),
                                     reach={"l": (-.14, -.50), "r": (.14, -.50)}), 1.45)
    box(c, 1070, y + h - 380, 260, 380, "3a3d48", 10)              # lectern (waist high: hoodie + shoulders show)
    box(c, 1070, y + h - 392, 260, 22, "4a4e5a", 6)
    label(c, "NEWS 7", 1200, y + h - 300, 40, "d9e2f0")
    line(c, ((1200, y + h - 390), (1185, y + h - 480)), "2b2f38", 8); oval(c, 1182, y + h - 492, 26, 18, "1d1f26")
    for j in range(5):                                             # camera flashes
        rnd = random.Random(j + int(t * 3))
        if rnd.random() < .3:
            halo(c, x + rnd.uniform(0, w), y + rnd.uniform(0, 300), 50, 50, "ffffff", .7)
    c.restore()
    KT.tv_bezel(c, x, y, w, h, True, "DRAGON WARRIOR: \"IT WAS MY FAULT\"", "BEN APOLOGISES TO LEO GRANT ON LIVE TV", t)


def mop(c, hand, other, floor_x, floor):
    line(c, (hand, (floor_x, floor - 20)), "a88a5e", 10)
    for j in range(7):
        line(c, ((floor_x - 40 + j * 13, floor - 24), (floor_x - 50 + j * 16, floor + 4)), "e8e2d2", 8)


def mop_dojo(k):
    """Saturday at Leo's dojo: Ben mops the mats; Leo, wrist in a cast, nods at a missed spot."""
    c, t = k.c, k.t
    s = math.sin(t * 2.4)
    h = hb("normal")
    bx = 1000 + 30 * s
    fx = bx + .55 * h + 60 * s
    rig = nb(k, bx, F, A.merge(idle(k, 1, "neutral"), motion_yaw=.6, lean=.08, look=(.6, .8),
                               reach={"r": A.to_reach(bx, F, h, (bx + .30 * h + 30 * s, F - .55 * h)),
                                      "l": A.to_reach(bx, F, h, (bx + .14 * h + 20 * s, F - .72 * h))}))
    mop(c, rig["hands"]["l"], rig["hands"]["r"], fx, F)
    import shots_c05 as C05
    # C5: Leo inside the frame; the cast arm held in front of his chest in a sling (was hidden + cut at the edge)
    r = C05.leo(k, 1520, F, A.merge(idle(k, -1, "smile"), look=(-.6, .6), reach={"l": (-.16, -.60)}))
    hx, hy = k.rigs["LEO"]["hands"]["l"]
    hd = k.rigs["LEO"]["head"]
    line(c, ((hd[0] + hd[2] * .5, hd[1] + hd[2] * 1.1), (hx + 30, hy + 10)), "4a6fa5", 14)    # sling strap
    box(c, hx - 10, hy - 30, 90, 56, "fbfaf6", 20)                 # the white cast on the forearm
    line(c, ((hx + 10, hy - 28), (hx + 10, hy + 24)), "d9d4c8", 3)


# ------------------------------------------------------------------ c08_n4 Leo
def wrist_heals(k):
    """Insert: the cast comes off — Leo turns his wrist, slowly, both ways. Fine."""
    c, t, p = k.c, k.t, k.p
    gradient(c, 0, 0, 2400, 1350, "f1e6d8", "e2d2bc")
    off = ease(seg(p, .1, .5))
    rot = .35 * math.sin(t * 2.2) * seg(p, .5, .7)
    c.save(); c.translate(1200, 700); c.rotate(-.1)
    box(c, -1300, -150, 900, 300, "f5f2ea", 80)                    # white gi sleeve
    box(c, -480, -110, 560, 220, "2b1e18", 100)                    # forearm
    c.save(); c.translate(160, 0); c.rotate(rot)
    oval(c, 0, 0, 160, 150, "2b1e18"); oval(c, -40, -60, 40, 26, "4a3a30")
    c.restore()
    if off < 1:                                                    # C5: slides off over the hand, then drops away
        fall = seg(p, .3, .5)
        box(c, -400 + 700 * off, -140 + 900 * fall * fall, 560, 280, "fbfaf6", 60)
    c.restore()


def trophy(c, hx, hy, s=1.):
    """Big gold cup held up by its base: base, stem, bowl, two handles, shine."""
    box(c, hx - 46 * s, hy - 26 * s, 92 * s, 34 * s, "8a5a2a", 6 * s)              # wooden base in the hand
    box(c, hx - 14 * s, hy - 70 * s, 28 * s, 46 * s, "d9a830", 6 * s)              # stem
    poly(c, [(hx - 80 * s, hy - 210 * s), (hx + 80 * s, hy - 210 * s), (hx + 50 * s, hy - 90 * s),
             (hx + 18 * s, hy - 70 * s), (hx - 18 * s, hy - 70 * s), (hx - 50 * s, hy - 90 * s)], "f2c14e")
    for sd in (-1, 1):
        c.new_path(); c.arc(hx + sd * 82 * s, hy - 165 * s, 30 * s, 0, math.tau)
        c.set_source_rgb(*I.C("d9a830")); c.set_line_width(12 * s); c.stroke()
    box(c, hx - 84 * s, hy - 218 * s, 168 * s, 16 * s, "ffd96a", 6 * s)           # rim
    line(c, ((hx - 50 * s, hy - 195 * s), (hx - 30 * s, hy - 110 * s)), "fff1b8", 10 * s)   # shine
    halo(c, hx, hy - 150 * s, 200 * s, 200 * s, "ffe38a", .25)


def leo_champion(k):
    """Spring: confetti, Leo on the mat with a huge gold trophy, WORLD CHAMPION on the big screen."""
    c, t = k.c, k.t
    import shots_c05 as C05
    rig = C05.leo(k, 1480, 1160, A.merge(A.cheer(t, 1), emo="happy"))
    hx, hy = rig["hands"]["r"]
    trophy(c, hx, hy)
    rnd = random.Random(4)
    for j in range(90):
        x = rnd.uniform(0, 2400); y = (rnd.uniform(0, 1350) + 220 * t * rnd.uniform(.6, 1.2)) % 1350
        c.save(); c.translate(x, y); c.rotate(t * 4 + j)
        box(c, -9, -5, 18, 10, ("f2c14e", "e0283c", "3f86de", "4caf6a", "ec7fb0")[j % 5], 2)
        c.restore()
    box(c, 560, 560, 680, 110, "1d2a4a", 14); label(c, "WORLD CHAMPION", 900, 632, 60, "f2c14e")   # left of the trophy


def slow_karate(k):
    """Leo shows a stance slowly; Ben copies it — wobbly, a beat late, one foot the wrong way."""
    c, t = k.c, k.t
    import shots_c05 as C05
    kk = .5 + .5 * math.sin(t * 1.2)
    C05.leo(k, 1500, F, A.merge(MV.guard(-1, kk, 1), emo="focused"))
    g = A.merge(MV.guard(1, .5 + .5 * math.sin(t * 1.2 - .7), 1), emo="focused", lean=.03 * math.sin(t * 5))
    nb(k, 950, F, g)


def maya_terrible(k):
    """Maya (black belt) leans on the wall bars, grinning at Ben's stance."""
    act(k, "MAYA", 1350, F, A.merge(talk(k, -1, "happy", .4), motion_yaw=-.4, look=(-.7, 0),
                                    reach={"l": (-.12, -.55), "r": (.12, -.55)}))
    nb(k, 950, F, A.merge(MV.guard(1, .5, 1), emo="shock", look=(.7, -.1)))


def red_ears(k):
    """Close: Ben's ears go red (two red dots glow at the sides of his head); Maya laughs behind him."""
    c, p = k.c, k.p
    act(k, "MAYA", 1450, F, A.merge(A.clap(k.t, -1), emo="happy", look=(-.6, 0)), .95)
    rig = nb(k, 1050, F, A.merge(idle(k, 1, "blush"), motion_yaw=.3, look=(.5, .4)))
    hx, hy, R = rig["head"]
    a = ease(seg(p, .1, .5))
    for sg in (-1, 1):
        halo(c, hx + sg * R * 1.0, hy + R * .05, R * .35, R * .35, "ff3b3b", .7 * a)
        oval(c, hx + sg * R * .98, hy + R * .05, R * .14, R * .2, "e0283c")
    for j in range(3):                                            # little steam puffs
        u = (k.t * .8 + j / 3) % 1
        halo(c, hx + R * (.8 - .3 * j), hy - R * (1.1 + .6 * u), 18 + 18 * u, 14 + 10 * u, "ffffff", .5 * (1 - u) * a)


# ------------------------------------------------------------------ c08_n6 the new bracelet
def new_bracelet(k):
    """Kitchen, morning: Rosie ties a new red string on his left wrist; he holds the arm out, smiling."""
    c, t = k.c, k.t
    h = hb("normal")
    hr = H("ROSIE")
    bx, rx = 1380, 1170                                  # v2c: Rosie a step closer (arm was stretched)
    wrist = (bx - .36 * h, F - .58 * h)
    rig = nb(k, bx, F, A.merge(idle(k, -1, "smile"), motion_yaw=-.4, look=(-.4, .6),
                               reach={"l": A.to_reach(bx, F, h, wrist)}), bracelet_on=False)
    w = rig["hands"]["l"]
    pull = .5 + .5 * math.sin(t * 4)
    act(k, "ROSIE", rx, F, A.merge(idle(k, 1, "smile"), motion_yaw=.4, look=(.5, .6),
                                   reach={"r": A.to_reach(rx, F, hr, (w[0] + 14, w[1] - 10 - 6 * pull)),
                                          "l": A.to_reach(rx, F, hr, (w[0] + 34, w[1] + 8 + 6 * pull))}))
    line(c, ((w[0] + 14, w[1] - 10 - 6 * pull), (w[0] + 34, w[1] + 8 + 6 * pull)), "d6243a", 4)


def beads_rh(k):
    """Insert: his wrist, a new red string, two beads: R and J (for Master Jun)."""
    c, t = k.c, k.t
    gradient(c, 0, 0, 2400, 1350, "f3e6d6", "e8d6c0")
    halo(c, 1200, 700, 800, 500, "ffffff", .3)
    c.save(); c.translate(1100, 700); c.rotate(-.08 + .02 * math.sin(t * .8))
    box(c, -900, -125, 720, 250, "3f86de", 60)
    box(c, -260, -95, 760, 190, "1f1b25", 90)
    oval(c, 560, 0, 140, 130, "1b1820"); oval(c, 520, -40, 40, 26, "3a3542")
    c.new_path(); c.move_to(170, -96); c.curve_to(190, -30, 190, 30, 170, 96)
    c.set_source_rgb(*I.C("d6243a")); c.set_line_width(16); c.stroke()
    for j, ch in enumerate("RJ"):
        bx, by = 140 + 92 * j, 108 + 10 * j
        oval(c, bx, by + 14, 44, 44, "f5efe2"); label(c, ch, bx, by + 27, 50, "b8322a")
    c.restore()
    KT.sparkle_motes(c, t, 10, 5, (1000, 650, 500, 250), (1, .9, .8), .6)


# ------------------------------------------------------------------ c08_n7 – r1 breakfast
FLOOR_FLAKES = [(random.Random(j).uniform(980, 1500), random.Random(j + 99).uniform(-.5, .5)) for j in range(30)]


def cereal_drop_again(k):
    """Rosie tips the box, it slips; flakes burst; Ben lunges with both hands — and every flake falls past him."""
    import shots_c01 as C01
    c, p = k.c, k.p
    slip = .15
    pose = A.merge(A.offer(1), motion_yaw=.45, emo="shock" if p > slip else "neutral", look=(.9, -.2),
                   reach={"r": (.27, -.60), "l": (.2, -.50)})
    rig = act(k, "ROSIE", ROSIE_X, F, pose)
    hx, hy = rig["hands"]["r"]
    C01.table_props(k, 0, "fallen" if p > slip + .1 else "none")
    if p < slip:
        KT.cereal_box(c, hx + 10, hy + 70, .9, 1.6)
        MQ.prop(c, "box", (hx, hy), held_by=("ROSIE", "r"))
    else:
        tt = (p - slip) * k.dur * .9
        for j in range(len(C01.FLAKES)):
            x, y, a = C01.flake_pos(j, tt)
            if y < F - 8:
                KT.flake(c, x, y, 11, a)
            else:
                KT.flake(c, x, F - 6, 11, a)
    lunge = ease(seg(p, slip + .05, slip + .3))
    grab = .5 + .5 * math.sin(k.t * 14)
    nb(k, BEN_X - 60 * lunge, F + 22, A.merge(idle(k, -1, "shock"), motion_yaw=-.5, lean=-.12 * lunge, look=(-.6, -.1),
                                          reach={"l": (-.40 * lunge - .1, -.66 + .14 * grab * lunge),   # grabbing at the
                                                 "r": (-.30 * lunge - .05, -.52 - .12 * grab * lunge)},  # falling flakes, below the face
                                          hands={"l": "open", "r": "open"}))


def flakes_floor(k):
    """Close on the floor: flakes land one by one around his empty open hand."""
    c, p = k.c, k.p
    for j, (x, a) in enumerate(FLOOR_FLAKES):
        land = j / len(FLOOR_FLAKES) * .8
        if p > land:
            KT.flake(c, x, F - 6, 12, a)
        elif p > land - .1:
            q = seg(p, land - .1, land)
            KT.flake(c, x, lerp(F - 300, F - 6, q * q), 12, a + q * 3)
    nb(k, 1300, F, A.merge(A.crouch(-1, "sad"), look=(-.5, .9), reach={"l": (-.30, -.10)},
                           hands={"l": "open"}))


def morning_rosie(k):
    import shots_c01 as C01
    C01.table_props(k, 0, "fallen")
    act(k, "ROSIE", ROSIE_X + 100, F, A.merge(idle(k, 1, "smile"), look=(.7, .1), motion_yaw=.4))
    nb(k, BEN_X, F, A.merge(talk(k, -1, "happy", .3), motion_yaw=-.4, look=(-.7, .1)))


def morning_ben(k):
    act(k, "ROSIE", ROSIE_X + 100, F, A.merge(talk(k, 1, "happy", .3), look=(.7, .1), motion_yaw=.4))
    nb(k, BEN_X, F, A.merge(idle(k, -1, "happy"), motion_yaw=-.4, look=(-.7, .1)))


# ------------------------------------------------------------------ c08_n8 the question
def the_question(k):
    """Snowy morning garden, the old gate shut. Pull out slowly… and one single pink petal drifts out under it."""
    c, t, p = k.c, k.t, k.p
    q = seg(p, .35, 1)                                             # C5: bigger petal + glow (read as a dot)
    if q > 0:
        x = 1480 - 260 * q + 30 * math.sin(t * 2)
        y = 960 - 60 * math.sin(q * math.pi) + 120 * q
        halo(c, x, y, 70, 70, "ff9ccc", .55)
        KT._petal(c, x, y, 24, t * 2, KT.PETAL_COLS[0], 1.)


ACT = dict(gate_check=gate_check, gate_dark=gate_dark, egg_race_again=egg_race_again, egg_wins_again=egg_wins_again,
           truth_tv=truth_tv, mop_dojo=mop_dojo, wrist_heals=wrist_heals, leo_champion=leo_champion,
           slow_karate=slow_karate, maya_terrible=maya_terrible, red_ears=red_ears, new_bracelet=new_bracelet,
           beads_rh=beads_rh, cereal_drop_again=cereal_drop_again, flakes_floor=flakes_floor,
           morning_rosie=morning_rosie, morning_ben=morning_ben, the_question=the_question)


def overlay(c, shot, u, t, camera):
    if shot.stage.startswith("garden_gate"):
        KT.snow_screen(c, t, camera, 40, alpha=.75)


def move(cam, shot, u):
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    e = ease(p)
    if a in ("gate_dark", "truth_tv", "wrist_heals", "beads_rh", "red_ears", "morning_ben", "flakes_floor"):
        cam = dict(cam); cam["z"] *= 1 + .07 * e
    if a == "the_question":
        cam = dict(cam); cam["z"] = lerp(1.6, .95, e); cam["cx"] = lerp(1460, 1300, e); cam["cy"] = lerp(880, 720, e)
    if a == "leo_champion":
        cam = dict(cam); cam["z"] = lerp(1.25, 1.6, e); cam["cy"] = lerp(760, 820, e)
    return cam
