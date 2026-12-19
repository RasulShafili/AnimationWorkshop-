"""c07 CLIMAX — the storm, the bus, the overload, no powers 6:41–8:31. BREAKING news; the bus over the broken rail,
Rosie in the third window; "Rosie!"; FINAL FORM (every bar burns), he holds the bus (2.1 MILLION live); the bars
crack → OVERLOAD (they shatter), the bus slides a metre; on his knees, still scared of heights; he calls Dad: "Dad. I
need you." / "I'm on the bridge."; the tow truck through the rain, the hook in his hands, "Together. Like the kite.";
the roof crawl, the cable too short — Kyle, Omar, Maya push it; Rosie clips the hook: "Got it! Pull!"; the winch, the
bus rolls back, everybody off; the hug; the grey bar gets its name — DAD 1 %; you can only build it.
Bridge scale is true (100 px/m: Ben 172 px at y 929), so close shots zoom in hard on the plate."""
import math
import random

import cairo

import la_kit as KT
import la_sets_city as LC
from la_kit import (rect, A, I, CA, FX, MV, B, act, extra, idle, talk, walking, seg, lerp, ease, eout, play_move, mv,
                    box, oval, poly, line, label, halo, gradient, text, sit_at, walk_to, walk_from)

BR, LRN, RD = "river_bridge:storm+empty", "living_room:night", "river_bridge+empty"
INSERTS = {"news_breaking", "rosie_window_close", "live_counter", "call_dad_insert", "hook_clip", "got_it"}
AIR = {"streak_out", "land_bridge", "roof_crawl", "cable_short", "bars_crack", "final_form", "hold_bus"}
WAIVE = {"FLOATING": {"roof_crawl", "cable_short", "helpers_push", "maya_one_hand"}}   # on the tilted bus roof

FL = 929                      # road line (people on the carriageway behind the rail)
FN = 985                      # nearer lane (people in front of the bus)
TRUCK_X = 150                 # tow truck parked position (boom tip (TRUCK_X+279, 686))

CUTS = [
    ("c07_nw1", [B(BR, 1200, 675, .8, "news_breaking", "close", True)], None),
    ("c07_n1", [B(BR, 1250, 640, .9, "bus_wide", "wide"),
                B(BR, 1640, 760, 2.6, "pink_sleeve", "medium")], [("in the third", .5)]),
    ("c07_n2", [B(BR, 1200, 675, .8, "rosie_window_close", "close")], None),
    ("c07_b1", [B(LRN, 1150, 720, 1.5, "ben_rosie_shout", "medium", True)], None),
    ("c07_n3", [B(LRN, 1800, 760, 1.1, "streak_out", "full"),
                B(BR, 900, 800, 2.2, "land_bridge", "full"),
                B(BR, 900, 780, 2.6, "final_form", "medium")], [("speed", .3), ("every bar", .74)]),
    ("c07_n4", [B(BR, 1000, 820, 2.4, "hold_bus", "full"),
                B(BR, 1200, 675, .8, "live_counter", "close")], [("two million", .5)]),
    ("c07_n5", [B(BR, 940, 700, 3.4, "bars_crack", "close"),
                B(BR, 1000, 820, 2.6, "straining", "medium")], [("nine powers", .42)]),
    ("c07_n6", [B(BR, 960, 800, 2.6, "overload_shatter", "medium"),
                B(BR, 1250, 700, 1.15, "bus_slides", "full")], [("the bus", .64)]),
    ("c07_n7", [B(BR, 980, 860, 2.6, "on_knees", "medium")], None),
    ("c07_n8", [B(BR, 900, 860, 2.6, "phone_out", "medium"),
                B(BR, 1200, 675, .8, "call_dad_insert", "close")], [("so he does", .45)]),
    ("c07_b2", [B(BR, 900, 850, 2.8, "ben_need_you", "medium", True)], None),
    ("c07_d1", [B(BR, 330, 800, 2.6, "dad_on_bridge", "medium", True)], None),
    ("c07_n9", [B(BR, 700, 720, 1.4, "truck_arrives", "full"),
                B(BR, 760, 840, 2.4, "hook_to_ben", "medium")], [("he pulls", .45)]),
    ("c07_d2", [B(BR, 760, 840, 2.6, "dad_together", "medium", True)], None),
    ("c07_n10", [B(BR, 1350, 640, 1.5, "roof_crawl", "full"),
                 B(BR, 1700, 640, 2.2, "cant_reach", "medium")], [("he can't", .7)]),
    ("c07_n10b", [B(BR, 1550, 700, 1.9, "cable_short", "full"),
                  B(BR, 900, 840, 1.9, "helpers_push", "medium"),
                  B(BR, 880, 830, 1.8, "maya_one_hand", "medium")], [("kyle", .4), ("then maya", .72)]),
    ("c07_n11", [B(BR, 1200, 675, .8, "hook_clip", "close")], None),
    ("c07_r1", [B(BR, 1200, 675, .8, "got_it", "close", True)], None),
    ("c07_n12", [B(BR, 520, 800, 2.0, "winch", "medium"),
                 B(BR, 1150, 640, .9, "bus_rolls_back", "wide"),
                 B(BR, 1000, 820, 1.6, "everybody_off", "full")], [("the bus rolls", .25), ("everybody gets", .62)]),
    ("c07_n13", [B(BR, 900, 830, 2.6, "dad_hug_rain", "medium"),
                 B(BR, 880, 770, 3.6, "dad_bar_reveal", "close"),
                 B(BR, 900, 790, 3.0, "dad_one_percent", "medium")], [("the grey", .3), ("dad one", .74)]),
    ("c07_n14", [B(RD, 1100, 700, 1.0, "after_rain", "wide"),
                 B(RD, 900, 850, 2.6, "build_it", "medium")], [("you can only", .5)]),
]


# ------------------------------------------------------------------ the bus state across the climax
def bus_state(shot_id, p):
    """(rear x, angle) of the bus for a shot id at progress p — one continuous story of the bus."""
    lid = shot_id[:shot_id.rfind("_")]
    order = ["c07_nw1", "c07_n1", "c07_n2", "c07_b1", "c07_n3", "c07_n4", "c07_n5", "c07_n6", "c07_n7", "c07_n8",
             "c07_b2", "c07_d1", "c07_n9", "c07_d2", "c07_n10", "c07_n10b", "c07_n11", "c07_r1", "c07_n12", "c07_n13",
             "c07_n14"]
    i = order.index(lid) if lid in order else 0
    if i < order.index("c07_n6"):
        return 1290, .146
    if lid == "c07_n6":
        return 1290 + 100 * ease(seg(p, .62, .8)), .146 + .05 * ease(seg(p, .62, .8))
    if i < order.index("c07_n12"):
        return 1390, .196
    if lid == "c07_n12":
        e = ease(seg(p, .3, .62)) if shot_id.endswith("_02") else (0 if shot_id.endswith("_01") else 1)
        return lerp(1390, 620, e), lerp(.196, 0, e)
    return 620, 0.


def bus(k, kids=True, rosie_lean=0., hazard=None):
    rear, ang = bus_state(k.shot.id, k.p)
    hz = (1 if int(k.t * 2.4) % 2 else .25) if hazard is None else hazard
    LC.bridge_bus(k.c, rear, 929, ang, hazard=hz, shade=0)
    if kids:
        KT.bus_kids(k, rear, 929, ang, k.t, rosie=True, rosie_lean=rosie_lean)
    return rear, ang


def bus_pt(rear, ang, lx, ly):
    return rear + lx * math.cos(ang) - ly * math.sin(ang), 929 + lx * math.sin(ang) + ly * math.cos(ang)


ATTACH = (360, -172)          # bus-local tow point under Rosie's window (the sill eye)


def truck(k, x=TRUCK_X, hook=False, flash=None):
    fl = (.5 + .5 * math.sin(k.t * 7)) if flash is None else flash
    return LC.tow_truck(k.c, x, 929, flash=fl, hook=hook, shade=0)


def line_to(c, k, tip, hp, sag=30, taut=0.):
    """the tow line from the boom tip to Ben's hand, running OVER the bus's rear roof edge once he is up there."""
    rear, ang = bus_state(k.shot.id, k.p)
    ex, ey = bus_pt(rear, ang, 6, -328)
    if hp[0] > ex + 20:
        cable(c, tip, (ex, ey), sag * .6, taut)
        cable(c, (ex, ey), hp, 4, 1)
    else:
        cable(c, tip, hp, sag, taut)


def cable(c, a, b, sag=40, taut=0.):
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag * (1 - taut))
    pts = [(lerp(lerp(a[0], mid[0], q), lerp(mid[0], b[0], q), q), lerp(lerp(a[1], mid[1], q), lerp(mid[1], b[1], q), q))
           for q in [i / 16 for i in range(17)]]
    line(c, pts, "1d1f26", 6); line(c, pts, "9aa3b4", 3)


def hook(c, x, y, s=1.):
    line(c, [(x, y - 14 * s), (x, y)], "c9ced8", 5 * s)
    line(c, [(x, y), (x + 10 * s, y + 14 * s), (x + 22 * s, y + 8 * s), (x + 22 * s, y - 2 * s)], "e4ebed", 5 * s)


def hb_(y=FL):
    return KT.hs(BR, y)


def ben_br(k, x, y, pose, key="BEN"):
    return act(k, "BEN", x, y, pose, hb_(y) / CA.height("BEN"))


# ------------------------------------------------------------------ news / the bus / Rosie
def news_breaking(k):
    c = k.c
    x, y, w, h = 160, 110, 2080, 1130
    KT.set_picture(c, "river_bridge:storm+notow", x, y, w, h, (300, 250, 2000, 1086))
    KT.rain_screen(c, k.t, 140, .25)
    n = 300 + 120 * k.p
    KT.tv_frame(c, x, y, w, h, True, k.t, "SCHOOL BUS ON THE RIVER BRIDGE", ticker="BREAKING  •  STORM WARNING",
                viewers=f"{int(n)}K WATCHING", breaking=True)


def bus_wide(k):
    """Wide: the yellow bus nose-down over the torn rail, back wheels on the road, hazards blinking in the rain."""
    bus(k)


def pink_sleeve(k):
    """Push-in on the third window from the front: a pink sleeve against the glass."""
    bus(k)


def rosie_window_close(k):
    """Close: Rosie's face at the rain-streaked window — scared, buns, hands on the glass."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "1c2235", "0f1424")
    with KT.no_rec():
        CA.draw(c, "ROSIE", 1200, 1500, dict(emo="scared", face=.3, look=(.4, .1), blink=0,
                                              reach={"l": (-.25, -.78 - .03 * abs(math.sin(k.t * 5))),
                                                     "r": (.25, -.78 - .03 * abs(math.sin(k.t * 5 + 1.5)))},
                                              motion_yaw=.1 + .05 * math.sin(k.t * 1.7)), k.t, 3.3)
    rect(c, 0, 0, 2400, 1350, "9fc4ff", .10)
    for x in (0, 1950):
        rect(c, x, 0, 450, 1350, "ffbd29")
        rect(c, x + (430 if x == 0 else 0), 0, 26, 1350, "1d1f26")
    KT.rain_screen(c, k.t, 160, .45, seed=8, wind=.05)


def ben_rosie_shout(k):
    """Home, black storm morning: the news on TV shows the bus — Ben jumps up, the bowl falls: "Rosie!" """
    c = k.c
    x, y, w, h = 722, 610, 436, 245
    KT.set_picture(c, "river_bridge:storm", x, y, w, h, (800, 450, 1200, 675))
    box(c, x + 8, y + h - 40, w - 16, 32, "ffffff", 3); text(c, "BREAKING", x + w / 2, y + h - 24, 18, "e0283c")
    k.post.append(lambda: halo(c, 940, 730, 480, 280, "9fc4ff", .25))
    rig = act(k, "BEN", 1250, 1120, A.merge(talk(k, -1, "shock", .9), look=(-.9, -.1), lean=-.05))
    e = seg(k.p, .1, .45)
    bx, by = 1180, lerp(980, 1110, e * e)
    c.save(); c.translate(bx, by); c.rotate(3 * e); KT.cereal_bowl(c, 0, 0, KT.hb(), 1 - e); c.restore()
    if e > .9:
        KT.flakes(c, bx, 1110, KT.hb() * .6, (k.p - .45) * k.dur)


# ------------------------------------------------------------------ FINAL FORM
def streak_out(k):
    """A gold streak bursts out through the front door into the rain (speed)."""
    c = k.c
    e = ease(seg(k.p, .1, .6))
    x = lerp(1300, 2500, e)
    for j in range(6):
        line(c, [(x - 500 - j * 50, 900 - j * 36), (x, 900 - j * 36)], "ffd23f", 18 - 2 * j, .85)
    if k.p < .15:
        act(k, "BEN", 1300, 1120, A.merge(idle(k, 1, "focused"), form="speed", blend=1))


def land_bridge(k):
    """He drops out of the rain onto the bridge road, wings flaring, behind the tipping bus."""
    bus(k)
    land = ease(seg(k.p, 0, .5))
    import shots_c01 as C1
    h = hb_()
    if land < 1:
        play_move(k, C1.glide_move(lerp(400, 900, land), FL - 160 * (1 - land), h, 1, math.cos(k.t * 10) * .6))
    else:
        ben_br(k, 900, FL, A.merge(idle(k, 1, "focused"), form="wings", blend=1, flap=.4 * math.sin(k.t * 8),
                                   look=(.7, -.2)))


def final_form(k):
    """FINAL FORM: every bar lights at once — wings, blue sparks, stone arms, gold legs, fire at the mouth."""
    bus(k)
    tt = KT.copy_t(k, .3)
    play_move(k, mv("transform_final", tt, 900, FL, hb_(), 1))


def hold_bus(k):
    """He grabs the back of the bus, palms ON the bumper, wings beating — the bus stops tipping."""
    rear, ang = bus(k)
    rig, h = hold_pose(k, rear, ang)
    KT.bars(k, rig, 9)
    k.post.append(lambda: FX.feathers(k.c, rig, h, 1, k.t, .8))


def hold_pose(k, rear, ang):
    bx, by = bus_pt(rear, ang, -304, -46)
    h = hb_()
    x = bx - .29 * h
    p = A.merge(dict(form="final", blend=1, flap=math.sin(k.t * 11), emo="focused", motion_yaw=.88, lean=.18,
                     hands=dict(l="palm", r="palm")),
                reach={"l": A.to_reach(x, FL, h, (bx - 2, by - 8)), "r": A.to_reach(x, FL, h, (bx - 2, by - 40))})
    p["ankles"] = {"l": (-.19, -.04), "r": (.15, -.04)}
    return ben_br(k, x, FL, p), h


def live_counter(k):
    """Insert: the live broadcast — 2.1 MILLION WATCHING ticks up, the boy holding the bus."""
    c = k.c
    x, y, w, h = 160, 110, 2080, 1130
    KT.set_picture(c, "river_bridge:storm+notow", x, y, w, h, (500, 350, 1400, 788))
    s = w / 1400                                       # Ben holding the bus, inside the broadcast picture
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x - 500 * s, y - 350 * s); c.scale(s, s)
    with KT.no_rec():
        hold_pose(k, 1290, .146)
    c.restore()
    n = 1.4 + .7 * ease(k.p)
    KT.tv_frame(c, x, y, w, h, True, k.t, "COPY KID HOLDS THE BUS", ticker="LIVE FROM THE RIVER BRIDGE",
                viewers=f"{n:.1f} MILLION WATCHING")


def bars_crack(k):
    """Close on the halo: cracks run through the bars, one by one; the light stutters."""
    rear, ang = bus(k, kids=False)
    bx, by = bus_pt(rear, ang, -304, -46)
    h = hb_()
    x = bx - .29 * h
    p = A.merge(dict(form="final", blend=1, flap=math.sin(k.t * 11), emo="scared", motion_yaw=.6, lean=.18),
                reach={"l": A.to_reach(x, FL, h, (bx - 2, by - 8)), "r": A.to_reach(x, FL, h, (bx - 2, by - 40))})
    rig = ben_br(k, x, FL, p)
    KT.bars(k, rig, 9, shatter=.02 + .2 * seg(k.p, .05, .95))


def straining(k):
    """Medium: he shakes, the form flickers on and off, rain hissing off the wings."""
    rear, ang = bus(k)
    bx, by = bus_pt(rear, ang, -304, -46)
    h = hb_()
    x = bx - .29 * h + 2 * math.sin(k.t * 40)
    fl = .55 + .45 * abs(math.sin(k.t * 13))
    p = A.merge(dict(form="final", blend=fl, flap=math.sin(k.t * 11), emo="scared", motion_yaw=.88, lean=.2,
                     hands=dict(l="palm", r="palm")),
                reach={"l": A.to_reach(x, FL, h, (bx - 2, by - 8)), "r": A.to_reach(x, FL, h, (bx - 2, by - 40))})
    p["ankles"] = {"l": (-.19, -.04), "r": (.15, -.04)}
    rig = ben_br(k, x, FL, p)
    KT.bars(k, rig, 9, shatter=.2)


def overload_shatter(k):
    """OVERLOAD: the bars shatter like glass; the wings vanish; just a boy in a blue hoodie, holding a bus he can't hold."""
    rear, ang = bus(k)
    h = hb_()
    bx, by = bus_pt(rear, ang, -304, -46)
    play_move(k, mv("overload", k.u * .9, bx - .29 * h - 28, FL, h, 1))
    KT.impact(k, bx - .29 * h - 28, FL - .6 * h, h, kind="glass")


def bus_slides(k):
    """The bus lurches another metre toward the river — screech, sparks under the rear wheel; Ben thrown back."""
    c = k.c
    rear, ang = bus(k)
    h = hb_()
    fall = ease(seg(k.p, .62, .85))
    ben_br(k, 880 - 40 * fall, FN, A.merge(idle(k, 1, "shock"), lean=-.2 * fall, look=(.7, -.2)))
    if .6 < k.p < .85:
        for j in range(8):
            line(c, [(rear - 20, 929), (rear - 60 - 20 * j, 900 - 10 * j)], "ffe08a", 3, .8)
    KT.impact(k, rear, 920, 300, kind="spark")


def on_knees(k):
    """On his knees on the wet road, staring through the broken rail at the river far below."""
    bus(k)
    play_move(k, mv("kneel_phone", .75 + .12 * math.sin(k.t * 1.4), 900, FN, hb_(FN), 1), drop_under=True, over=False,
              pose_add={"BEN": {"emo": "scared", "look": (.8, .6)}})


def phone_out(k):
    """He pulls out his phone; rain on the glass; DAD · 11 missed."""
    bus(k)
    play_move(k, mv("kneel_phone", min(k.u, 2.2), 900, FN, hb_(FN), 1), drop_under=True)


def call_dad_insert(k):
    """Insert: his thumb on DAD — CALL; rain drops on the screen."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "1c2235", "0f1424")
    r = KT.phone_body(c, 1200, 690, 560, 1040)
    sx, sy, sw, sh = r
    gradient(c, sx, sy, sw, sh, "2a3b5e", "141a2b")
    oval(c, sx + sw / 2, sy + sh * .3, sw * .17, sw * .17, "8a6a4a", 3)
    text(c, "D", sx + sw / 2, sy + sh * .3, sw * .15, "ffffff")
    text(c, "DAD", sx + sw / 2, sy + sh * .47, sw * .12, "ffffff")
    text(c, "11 missed calls", sx + sw / 2, sy + sh * .55, sw * .06, "ff8a8a", bold=False)
    press = seg(k.p, .5, .7)
    oval(c, sx + sw / 2, sy + sh * .8, sw * .15 * (1 - .1 * press), sw * .15 * (1 - .1 * press), "2fb36a", 3)
    text(c, "CALL", sx + sw / 2, sy + sh * .92, sw * .07, "ffffff")
    e = ease(seg(k.p, .2, .5))                         # his thumb comes in and presses CALL
    tx, ty = lerp(sx + sw * 1.2, sx + sw / 2 + 20, e), lerp(sy + sh * 1.15, sy + sh * .83, e)
    line(c, [(sx + sw * 1.1, sy + sh * 1.05), (tx, ty)], "1b1820", 64)
    oval(c, tx, ty, 34, 38, "1b1820", 0, 1, out=False)
    rnd = random.Random(2)
    for j in range(14):
        oval(c, sx + rnd.uniform(0, sw), sy + rnd.uniform(0, sh), rnd.uniform(6, 14), rnd.uniform(8, 16), "cfe6ff", 0, .35, out=False)


def ben_need_you(k):
    """Kneeling in the rain, the phone up in both hands: "Dad. I need you." """
    bus(k)
    play_move(k, mv("kneel_phone", 1.3 + .08 * math.sin(k.t * 1.7), 900, FN, hb_(FN), 1), drop_under=True,
              pose_add={"BEN": {"emo": "cry"}})


def dad_on_bridge(k):
    """Dad in his tow-truck cab, wipers going, phone at his ear — he is already on the bridge."""
    c = k.c
    X, WX, WY, WW, WH = 420, -85, -200, 140, 70            # truck origin; the cab side window (truck-local)
    truck(k, X)
    pose = KT.finish(k, "DAD", dict(emo="sad", face=-.5, motion_yaw=-.4, reach={"r": (-.08, -.84)}))
    with KT.no_rec():                                      # dry run: where is his head?
        r0 = CA.draw(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 2, 2)), "DAD", 0, 0, pose, k.t, .72)
    hx, hy, hr = r0["head"]
    ox, oy = WX + WW * .45 - hx, WY + WH * .58 - hy        # head centre a little low in the window
    c.save(); c.translate(X, 929); c.rectangle(WX, WY, WW, WH); c.clip()
    rect(c, WX, WY, WW, WH, "2b3c58")
    with KT.no_rec():
        rig = CA.draw(c, "DAD", ox, oy, pose, k.t, .72)
    wipe = math.sin(k.t * 4)
    line(c, [(WX + 10, WY + WH), (WX + 10 + 60 * math.cos(1.2 + wipe), WY + WH - 40 * abs(math.sin(1.2 + wipe)))],
         "1d1f26", 4)
    c.restore()
    k.rigs["DAD"] = {kk: v for kk, v in rig.items()}
    k.rigs["DAD"]["head"] = (rig["head"][0] + X, rig["head"][1] + 929, rig["head"][2])


def truck_arrives(k):
    """The orange tow truck pushes through the rain, beacons flashing, and stops behind the bus."""
    bus(k)
    x = lerp(-450, TRUCK_X, ease(seg(k.p, 0, .7)))
    truck(k, x)


def hook_to_ben(k):
    """Dad jumps out, pulls the cable off the winch and puts the hook in Ben's hands."""
    c = k.c
    bus(k)
    tip = truck(k)
    h = hb_(FN)
    dx = lerp(560, 690, ease(seg(k.p, 0, .4)))
    rd = act(k, "DAD", dx, FN, A.merge(walking(k, 1, .7, "focused") if k.p < .4 else idle(k, 1, "focused"),
                                       reach={"l": (.3, -.55)}, look=(.6, 0)), hb_(FN) / CA.height("BEN"))
    rb = ben_br(k, 880, FN, A.merge(idle(k, -1, "sad"), reach={"r": (-.28, -.52 - .05 * seg(k.p, .5, .8))}, look=(-.6, 0)))
    e = ease(seg(k.p, .45, .85))
    hp = (lerp(rd["hands"]["l"][0], rb["hands"]["r"][0], e), lerp(rd["hands"]["l"][1], rb["hands"]["r"][1], e))
    cable(c, tip, hp, 60)
    hook(c, hp[0], hp[1], 1.2)
    KT.on_hands(k, "BEN")


def dad_together(k):
    """Dad's hands over Ben's around the hook: "Together. Like the kite." """
    c = k.c
    bus(k)
    tip = truck(k)
    rb = ben_br(k, 880, FN, A.merge(idle(k, -1, "sad"), reach={"r": (-.28, -.56)}, look=(-.6, -.1)))
    act(k, "DAD", 690, FN, A.merge(talk(k, 1, "focused", .3), reach={"l": (.32, -.56)}, look=(.6, 0)),
        hb_(FN) / CA.height("BEN"))
    hp = rb["hands"]["r"]
    cable(c, tip, hp, 60)
    hook(c, hp[0], hp[1], 1.2)
    KT.on_hands(k, "BEN")


# ------------------------------------------------------------------ the roof, the cable, Rosie
def roof_ben(k, lx, t_move):
    """Ben crawling on the tilted bus roof (la_moves.bus_roof in bus-local coordinates, rotated with the bus)."""
    c = k.c
    rear, ang = bus_state(k.shot.id, k.p)
    c.save(); c.translate(rear, 929); c.rotate(ang)
    m = mv("bus_roof", t_move, lx, -325, hb_(), 1, draw_bus=False)
    with KT.no_rec():
        play_move(k, m)
    c.restore()
    rig = k.rigs["BEN"]
    hl = rig["hands"]["l"]
    return bus_pt(rear, ang, *hl)


def roof_crawl(k):
    """No wings: shaking, Ben crawls up onto the roof and forward along it, the hook in one hand; the river below."""
    c = k.c
    bus(k)
    tip = truck(k)
    hp = roof_ben(k, lerp(-250, 150, ease(k.p)), k.u)
    line_to(c, k, tip, hp, 30)
    hook(c, hp[0], hp[1], .8)


def cant_reach(k):
    """At the front third of the roof he stretches down toward the tow eye under Rosie's window — too far."""
    c = k.c
    bus(k, rosie_lean=.3)
    tip = truck(k)
    hp = roof_ben(k, 250, 2.0 + .3 * math.sin(k.t * 3))
    line_to(c, k, tip, hp, 5, taut=1)
    hook(c, hp[0], hp[1], .8)
    rear, ang = bus_state(k.shot.id, k.p)
    ex, ey = bus_pt(rear, ang, *ATTACH)
    halo(c, ex, ey, 26, 18, "ffd27a", .5 * (.5 + .5 * math.sin(k.t * 6)))


HELPERS = (("KYLE", 560), ("OMAR", 640), ("MAYA", 720))


def helpers(k, n, film=False, enter=None):
    """Kyle, then Omar, then Maya run in and haul the cable off the winch drum to give him slack."""
    c = k.c
    s = hb_(FN) / CA.height("BEN")
    hs_ = []
    for j, (who, x) in enumerate(HELPERS[:n]):
        e = (enter or {}).get(who, 1.)
        if e < 1:                                          # runs in from the left (no pop)
            rig = act(k, who, lerp(x - 700, x, ease(e)), FN, walking(k, 1, 1.1, "focused", run=True), s)
            continue
        pose = A.merge(A.pull(k.t + j, 1, "focused"), look=(.7, -.2))
        if who == "MAYA" and film:
            pose = A.merge(A.pull(k.t, 1, "focused"), reach={"r": (.06, -.9)}, look=(.6, -.3))
        rig = act(k, who, x, FN, pose, s)
        hs_.append(rig["hands"]["l"])
        if who == "MAYA" and film:
            hx, hy = rig["hands"]["r"]
            box(c, hx - 8, hy - 26, 16, 26, "1d1f26", 3, 1.5)
            if int(k.t * 2.5) % 2 == 0:
                oval(c, hx + 4, hy - 22, 3, 3, "ff3b3b", 0, 1, out=False)
    return hs_


def hauled(c, tip, hands, roof):
    """the line runs from the boom down through the helpers' hands, then up to the bus roof edge."""
    pts = [tip] + sorted(hands, key=lambda q: q[0]) + [roof]
    for a, b in zip(pts, pts[1:]):
        cable(c, a, b, 10, .5)


def cable_short(k):
    """The cable snaps taut — the hook stops a metre short of the eye; behind him, someone grabs the line: Kyle."""
    c = k.c
    bus(k, rosie_lean=.3)
    tip = truck(k)
    hp = roof_ben(k, 250, 2.0)
    line_to(c, k, tip, hp, 0, taut=1)
    hook(c, hp[0], hp[1], .8)
    rear, ang = bus_state(k.shot.id, k.p)
    ex, ey = bus_pt(rear, ang, *ATTACH)                    # THE GAP: hook → eye, a metre short
    n = 9
    for j in range(n):
        if j % 2 == 0:
            line(c, [(lerp(hp[0], ex, j / n), lerp(hp[1] + 14, ey, j / n)),
                     (lerp(hp[0], ex, (j + 1) / n), lerp(hp[1] + 14, ey, (j + 1) / n))], "ffd27a", 4, .9)
    halo(c, ex, ey, 34, 24, "ffd27a", .5 * (.5 + .5 * math.sin(k.t * 6)))
    if k.p > .6:
        helpers(k, 1)


def helpers_push(k):
    """Kyle, then Omar: hands on the cable, feeding it forward."""
    c = k.c
    bus(k)
    tip = truck(k)
    hands = helpers(k, 2, enter={"OMAR": seg(k.p, .15, .45)})
    rear, ang = bus_state(k.shot.id, k.p)
    hauled(c, tip, hands, bus_pt(rear, ang, 6, -328))


def maya_one_hand(k):
    """Then Maya, pulling with one hand and filming with the other."""
    c = k.c
    bus(k)
    tip = truck(k)
    hands = helpers(k, 3, film=True)
    rear, ang = bus_state(k.shot.id, k.p)
    hauled(c, tip, hands, bus_pt(rear, ang, 6, -328))


def hook_clip(k):
    """Insert: Rosie leans out of the third window, takes the hook from Ben's hand and clips it onto the eye herself."""
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "1c2235", "0f1424")
    play_move(k, mv("rosie_hook", min(k.u, 2.3), 1200, 1100, 560, 1))
    KT.rain_screen(c, k.t, 140, .35)


def got_it(k):
    """She shouts up at him, hook clipped: "Got it! Pull!" """
    c = k.c
    gradient(c, 0, 0, 2400, 1350, "1c2235", "0f1424")
    play_move(k, mv("rosie_hook", 2.4, 1200, 1100, 560, 1), pose_add={"ROSIE": {"emo": "happy"}})
    KT.rain_screen(c, k.t, 140, .35)


# ------------------------------------------------------------------ the winch, everybody off, DAD 1 %
def winch(k):
    """Dad hauls the winch lever; the drum turns, the cable bites."""
    c = k.c
    bus(k)
    truck(k)
    play_move(k, mv("winch_pull", k.u, 470, FN, CA.height("DAD") * hb_(FN) / CA.height("BEN"), 1))


def bus_rolls_back(k):
    """Wide: slowly, the bus tips back level and rolls onto the bridge; the winch line tight; kids cheer inside."""
    c = k.c
    rear, ang = bus(k, rosie_lean=0)
    tip = truck(k)
    cable(c, tip, bus_pt(rear, ang, *ATTACH), 0, taut=1)


def everybody_off(k):
    """The door opens: kid after kid jumps down into the rain — everybody. Rosie last, running."""
    c = k.c
    rear, ang = bus(k, kids=False)
    truck(k)
    s = hb_(FN) / CA.height("BEN")
    door_x = rear + 700
    for j in range(7):
        e = seg(k.p, .08 * j, .08 * j + .5)
        if e <= 0:
            continue
        x = lerp(door_x, 300 + 110 * j, ease(e))
        with KT.no_rec():
            I.draw_char(c, CA.extra(j + 2), x, FN + 10, CA.M(1.5) * s, A.merge(walking(k, -1, 1.0, "happy", run=True)), k.t)
    e = seg(k.p, .6, 1)
    if e > 0:
        act(k, "ROSIE", lerp(door_x, 1050, ease(e)), FN, A.merge(walking(k, -1, 1.0, "happy", run=True)), s)


def dad_hug_rain(k):
    """In the rain, Ben falls into Dad's hug."""
    bus(k, kids=False)
    truck(k)
    play_move(k, mv("dad_hug", min(k.u, 2.2), 880, FN, hb_(FN), 1))


def dad_bar_reveal(k):
    """Close: over Ben's head ONE bar glows back — the grey one. Letters write themselves: DAD. It fills to 1 %."""
    bus(k, kids=False)
    truck(k)
    m = mv("dad_hug", 2.2, 880, FN, hb_(FN), 1)
    sw = .03 * math.sin(k.t * 1.6)                       # they sway together (no frozen hold)
    play_move(k, m, pose_add={"BEN": {"lean": sw}, "DAD": {"lean": -sw}})
    rig = k.rigs["BEN"]
    dd = round(ease(min(1, max(0, k.u - .4) * 2.2 / 4)))
    k.post.append(lambda: FX.halo(k.c, rig, 0, dad=dd, h=rig["h"] * 1.6))


def dad_one_percent(k):
    bus(k, kids=False)
    truck(k)
    play_move(k, mv("dad_hug", 2.2, 880, FN, hb_(FN), 1))
    rig = k.rigs["BEN"]
    k.post.append(lambda: FX.halo(k.c, rig, 0, dad=1, h=rig["h"] * 1.6))


def after_rain(k):
    """Wide: the rain thins, a crack of morning light; the bus level on the bridge, the kids with blankets; Ben,
    Dad, Rosie, Omar, Maya, even Kyle together by the tow truck."""
    bus(k, kids=False)
    truck(k)
    s = hb_(FN) / CA.height("BEN")
    for j, (who, x, d) in enumerate((("KYLE", 520, 1), ("OMAR", 620, 1), ("MAYA", 710, 1), ("DAD", 900, -1),
                                     ("BEN", 800, 1), ("ROSIE", 1010, -1))):
        act(k, who, x, FN, A.merge(idle(k, d, "happy" if who != "BEN" else "smile"), look=(.5 * d, 0)), s)
    KT.crowd(k, (1200, 1330, 1460, 1590), FN + 20, s * .8, seed=170, phones=.3, cheer=.4)


def build_it(k):
    """Ben, Dad's arm on his shoulder; over his head the one bar: DAD 1 %."""
    s = hb_(FN) / CA.height("BEN")
    rb = act(k, "BEN", 880, FN, A.merge(idle(k, 1, "smile"), look=(.6, -.2)), s)
    act(k, "DAD", 1010, FN, A.merge(idle(k, -1, "smile"), reach={"l": (-.3, -.75)}, look=(-.6, 0)), s)
    act(k, "ROSIE", 760, FN, A.merge(idle(k, 1, "happy"), look=(.6, -.2)), s)
    k.post.append(lambda: FX.practice(k.c, rb, 9, end=1))


# ------------------------------------------------------------------ weather + camera
DRY = {"news_breaking", "rosie_window_close", "live_counter", "call_dad_insert", "hook_clip", "got_it",
       "ben_rosie_shout", "streak_out"}


def overlay(c, shot, u, t, camera):
    a = shot.action
    if shot.stage == BR and a not in DRY:
        thin = 1. if a not in ("after_rain", "build_it") else .3
        KT.rain_screen(c, t, int(240 * thin), .34)
        if a in ("bus_wide", "land_bridge", "overload_shatter", "bus_rolls_back"):
            KT.lightning_flash(c, u, (.5,), .45)
    if a == "after_rain":
        g = cairo.LinearGradient(0, 0, 0, 600)
        g.add_color_stop_rgba(0, 1, .8, .55, .28); g.add_color_stop_rgba(1, 1, .8, .55, 0)
        c.rectangle(0, 0, 1920, 600); c.set_source(g); c.fill()


def move(cam, shot, u):
    import camera as CM
    a = shot.action
    p = u / max(shot.duration, 1e-3)
    if a in ("hold_bus", "straining", "bars_crack", "cant_reach", "cable_short"):
        cam = CM.handheld(cam, u, 4)
    if a == "roof_crawl":
        cam = dict(cam); cam["cx"] = lerp(1150, 1500, ease(p))
    if a == "truck_arrives":
        cam = dict(cam); cam["cx"] = lerp(450, 750, ease(p))
    if a == "bus_rolls_back":
        cam = dict(cam); cam["cx"] = lerp(1250, 1050, ease(p))
    return cam


ACT = dict(news_breaking=news_breaking, bus_wide=bus_wide, pink_sleeve=pink_sleeve,
           rosie_window_close=rosie_window_close, ben_rosie_shout=ben_rosie_shout, streak_out=streak_out,
           land_bridge=land_bridge, final_form=final_form, hold_bus=hold_bus, live_counter=live_counter,
           bars_crack=bars_crack, straining=straining, overload_shatter=overload_shatter, bus_slides=bus_slides,
           on_knees=on_knees, phone_out=phone_out, call_dad_insert=call_dad_insert, ben_need_you=ben_need_you,
           dad_on_bridge=dad_on_bridge, truck_arrives=truck_arrives, hook_to_ben=hook_to_ben,
           dad_together=dad_together, roof_crawl=roof_crawl, cant_reach=cant_reach, cable_short=cable_short,
           helpers_push=helpers_push, maya_one_hand=maya_one_hand, hook_clip=hook_clip, got_it=got_it, winch=winch,
           bus_rolls_back=bus_rolls_back, everybody_off=everybody_off, dad_hug_rain=dad_hug_rain,
           dad_bar_reveal=dad_bar_reveal, dad_one_percent=dad_one_percent, after_rain=after_rain, build_it=build_it)
