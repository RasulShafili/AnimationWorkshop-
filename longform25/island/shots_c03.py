"""c03 BEN CITY (isC1 2026-12-21) — fast escalation, a new invention image every ~2 s, Ben's genius mode on every
invention beat: fire from Omar's glasses → solar still → crab-doorbell treehouse → ferry-seat windmill (+ parrot) →
zipline (Tank, kettle scream) → Ben City (showers, cinema, ice cream by Omar-power) → the steering-wheel crown →
Mia, unimpressed: 'Where's the way home?' → night: smoke on the other side of the island."""
import math

import is_kit as KT
import is_kit_c1 as K1
import is_fx as F
import is_moves as M
import is_action as AX
import is_sets_jungle as J
import cast as CA
from is_kit import B, act, mv, seg, lerp, eout, sc_at, cue
from is_kit_c1 import ease, clamp, place

CP, TH, WM, ZP, BC, BE, TV = "camp", "treehouse", "windmill", "zipline", "bencity", "beach", "treehouse_view:night"
PPM = CA.PPM

INSERTS = {"c03_mia_map"}
AIR = {"c03_zip_ride", "c03_zip_scream", "c03_zip_hill", "c03_omar_pedal", "c03_ice"}
WAIVE = {}
NO_NEAR = {"c03_fire_focus", "c03_still_drops", "c03_crab_bell", "c03_parrot", "c03_zip_scream", "c03_omar_pedal",
           "c03_mia_unimpressed", "c03_ben_crown_close", "c03_omar_blind", "c03_mia_talk", "c03_ice", "c03_drink"}

CUTS = [
    ("c03_n1", [B(CP, 1200, 760, .95, "c03_amazing", "wide"),
                B(CP, 950, 900, 1.9, "c03_fire_kneel", "medium"),
                B(CP, 1080, 960, 3.0, "c03_fire_focus_genius", "close")], [("before", .4, -.1), ("glasses", .8, -.2)]),
    ("c03_o1", [B(CP, 1180, 860, 2.6, "c03_omar_blind", "close", True)], None),
    ("c03_n2", [B(CP, 1080, 900, 1.6, "c03_omar_fire", "medium"),
                B(CP, 950, 880, 2.6, "c03_fire_warm", "close")], [("but", .5, -.1)]),
    ("c03_n3", [B(CP, 1200, 820, 1.2, "c03_thirst", "wide"),
                B(CP, 1650, 900, 2.2, "c03_still_genius", "medium")], [("you", .55, -.1)]),
    ("c03_n4", [B(CP, 1750, 1000, 1.7, "c03_still_build", "medium"),
                B(CP, 1820, 1120, 4.2, "c03_still_drops", "close"),
                B(CP, 1600, 880, 2.6, "c03_drink", "close")], [("the", .45, -.1), ("leaves", .75, -.1)]),
    ("c03_n5", [B(TH, 1200, 640, .85, "c03_treehouse_invent", "wide"),
                B(TH, 770, 720, 2.2, "c03_crab_bell", "close")], [("the", .6, -.1)]),
    ("c03_n6", [B(WM, 1500, 960, 1.6, "c03_windmill_build", "full"),
                B(WM, 1850, 800, 2.2, "c03_windmill_seat", "medium"),
                B(WM, 1250, 560, .9, "c03_windmill_invent", "wide"),
                B(WM, 1880, 600, 3.4, "c03_parrot_bulb", "close")], [("made", .27, -.1), ("now", .5, -.15), ("and", .75, -.1)]),
    ("c03_n7", [B(ZP, 1200, 600, .85, "c03_zip_hill", "wide"),
                B(ZP, 520, 330, 2.6, "c03_zip_tank_ready", "close"),
                B(ZP, 1200, 600, .85, "c03_zip_ride", "wide"),
                B(ZP, 1300, 700, 2.4, "c03_zip_scream", "close")], [("beach", .35, -.15), ("goes", .65, -.15), ("he", .8, -.15)]),
    ("c03_t1", [B(ZP, 1980, 820, 1.8, "c03_tank_again", "medium", True)], None),
    ("c03_n8", [B(BC, 1200, 640, .85, "c03_city_invent", "wide"),
                B(BC, 1900, 640, 1.5, "c03_cinema_shower", "full"),
                B(BC, 1120, 860, 2.0, "c03_ice", "medium"),
                B(BC, 900, 820, 2.6, "c03_omar_pedal", "close")], [("a", .3, -.1), ("ice", .45, -.15), ("omar", .8, -.15)]),
    ("c03_n9", [B(BC, 420, 920, 1.7, "c03_city_sign", "medium"),
                B(BC, 1050, 760, 1.6, "c03_crown", "full")], [("they", .45, -.1)]),
    ("c03_n10", [B(BE, 1600, 820, 1.3, "c03_mia_rock", "full"),
                 B(BE, 1200, 675, .8, "c03_mia_map", "close"),
                 B(BE, 1960, 900, 2.8, "c03_mia_unimpressed", "close")], [("draws", .4, -.15), ("she", .65, -.1)]),
    ("c03_m1", [B(BE, 1900, 800, 2.2, "c03_mia_talk", "medium", True)], None),
    ("c03_n11", [B(BE, 1500, 820, 1.25, "c03_silence", "wide"),
                 B(BE, 1220, 840, 3.0, "c03_ben_crown_close", "close")], [("not", .6, -.1)]),
    ("c03_n12", [B(TV, 1300, 760, 1.0, "c03_night_view", "wide"),
                 B(TV, 1500, 800, 1.6, "c03_smoke_mid", "full"),
                 B(TV, 1720, 700, 3.0, "c03_smoke_zoom", "close")], [("other", .35, -.1), ("somebody", .65, -.1)]),
]

K1.CAM.update({
    "c03_amazing": dict(z=(1., 1.07), x=(-150, 150), curve="lin"),
    "c03_fire_kneel": dict(z=(1., 1.1), curve="lin"),
    "c03_fire_focus_genius": dict(z=(1., 1.2), curve="lin"),
    "c03_omar_blind": dict(z=(1., 1.08), curve="lin"),
    "c03_omar_fire": dict(z=(1., 1.08), x=(-40, 40), curve="lin"),
    "c03_thirst": dict(z=(1., 1.06), y=(0, 30), curve="lin"),
    "c03_still_genius": dict(z=(1.15, 1.0), curve="whip"),
    "c03_still_build": dict(z=(1., 1.08), curve="lin"),
    "c03_still_drops": dict(z=(1., 1.15), curve="lin"),
    "c03_drink": dict(z=(1., 1.08), curve="lin"),
    "c03_treehouse_invent": dict(z=(.92, 1.05), y=(250, 0), curve="ease"),
    "c03_crab_bell": dict(z=(1., 1.12), curve="lin"),
    "c03_windmill_build": dict(z=(1., 1.04), x=(0, -40), curve="lin"),
    "c03_windmill_invent": dict(z=(1.15, .97), curve="whip"),
    "c03_parrot_bulb": dict(z=(1., 1.12), curve="lin"),
    "c03_zip_hill": dict(z=(1.6, 1.1), x=(-700, -400), y=(-250, -150), curve="ease"),
    "c03_zip_ride": dict(z=(1.0, 1.0), curve="lin"),
    "c03_zip_scream": dict(z=(1., 1.1), curve="lin", shake=8, shake_flat=True),
    "c03_tank_again": dict(z=(1.1, 1.0), curve="whip"),
    "c03_city_invent": dict(z=(1.3, .97), curve="whip"),
    "c03_cinema_shower": dict(z=(1., 1.05), x=(-250, 150), curve="lin"),
    "c03_ice": dict(z=(1., 1.1), curve="lin"),
    "c03_omar_pedal": dict(z=(1., 1.1), curve="lin"),
    "c03_city_sign": dict(z=(1., 1.12), x=(-60, 60), curve="lin"),
    "c03_crown": dict(z=(1., 1.1), curve="lin"),
    "c03_mia_rock": dict(z=(1., 1.08), x=(-120, 80), curve="lin"),
    "c03_mia_map": dict(z=(1., 1.08), curve="lin"),
    "c03_mia_unimpressed": dict(z=(1., 1.1), curve="lin"),
    "c03_mia_talk": dict(z=(1., 1.05), curve="lin"),
    "c03_silence": dict(z=(1., 1.03), curve="lin"),
    "c03_ben_crown_close": dict(z=(1., 1.15), curve="lin"),
    "c03_night_view": dict(z=(1., 1.08), x=(-80, 120), curve="lin"),
    "c03_smoke_zoom": dict(z=(1., 1.25), curve="lin"),
})

AX.HITS.update({
    "c03_fire_focus_genius": [(-.75, .9, "spark")],
    "c03_still_genius": [(-.2, .5, "none")],
    "c03_treehouse_invent": [(-.9, .6, "none")],
    "c03_crab_bell": [(-.55, .6, "none")],
    "c03_windmill_invent": [(-.45, .9, "spark")],
    "c03_city_invent": [(-.12, 1.0, "none")],
    "c03_crown": [(.62, .8, "spark")],
    "c03_tank_again": [(-.1, .6, "sand")],
})
AX.THUMPS.update({"c03_ben_crown_close": [.4]})


def move(cam, shot, u):
    return K1.move(cam, shot, u, ("c03_",))


def overlay(c, shot, u, t, camera):
    if shot.action == "c03_thirst":                       # heat shimmer bands
        for j in range(6):
            y = (j * 190 + t * 60) % 1100
            c.set_source_rgba(1, .9, .6, .06); c.rectangle(0, y, 1920, 50); c.fill()


# ------------------------------------------------------------------ helpers
def kids(k, stage, spots, mood="idle", look_at=None, seed=0, vest=False):
    j = seed
    for x, fl in spots:
        d = (1 if look_at > x else -1) if look_at is not None else (1 if x < 1200 else -1)
        md = mood(j) if callable(mood) else mood
        if md == "cheer":
            p = K1.cheer_pose(k, CA.extra(j), d, j)
        else:
            p = KT.kid_pose(k, j, d, md)
        KT.extra(k, j, x, fl, p, sc_at(stage, fl))
        j += 1


def genius_click(k, r, t0=0.):
    """genius ON: pulse ring + spark burst at Ben's head (line time t0)."""
    hx, hy, R = r["head"]
    KT.pulse(k, hx, hy, 3 * R, k.lu - t0)


# ------------------------------------------------------------------ c03_n1 – n2 (fire)
def c03_amazing(k):
    """camp in the sun: kids splash, Tank juggles coconuts, Rosie waves — it's amazing."""
    k.c.save()
    k.c.rectangle(910, 0, 900, 900)
    k.c.clip()
    K1.shore(k, CP)
    k.c.restore()
    kids(k, CP, [(450, 900), (700, 880), (1500, 860), (1750, 900), (2050, 880)], mood="cheer")
    act(k, "ROSIE", 1300, 1180, K1.cheer_pose(k, "ROSIE", -1), sc_at(CP, 1180))
    act(k, "OMAR", 900, 1200, M.talk(k.t, 1, "OMAR", "happy"), sc_at(CP, 1200))


def c03_fire_kneel(k):
    """you kneel with Omar's glasses held over a tinder pile, genius rings on; Omar squints beside you."""
    fl = 1180
    with K1.no_glasses():
        p = M.idle(k.t, 1, "OMAR", "neutral")
        p["fx"] = {"sweat"}
        p["blink"] = .6
        act(k, "OMAR", 720, fl, p, sc_at(CP, fl))
    place(k, "BEN", "fire", 900, fl, 1, CP, genius=1.)


def c03_fire_focus_genius(k):
    """insert: the sunbeam through the lenses → smoke → FLAME (spark burst, white flash)."""
    x, y = KT.S.marks(CP)["props"]["fire"]
    tt = k.u + .8
    F.focus(k.c, x, y, tt, 170)
    age = KT.hit_age(k)
    KT.burst(k, x, y - 40, 300)
    K1.flash(k, age, .15, (1, .9, .6), .5)
    K1.formula(k, "f = 4 cm", x - 260, y - 300, 38, t0=k.lu - k.u + .1)


def c03_omar_blind(k):
    """'I can't see the fire.' — Omar without glasses, squinting at the wrong spot (dialogue); fire behind."""
    x, y = KT.S.marks(CP)["props"]["fire"]
    F.campfire(k.c, x, y, k.t, 150)
    fl = 1180
    with K1.no_glasses():
        p = M.talk(k.t, -1, "OMAR", "neutral")
        p["blink"] = .55
        p["look"] = (.6, .1)
        act(k, "OMAR", 1180, fl, p, sc_at(CP, fl))


def c03_omar_fire(k):
    """warm anyway: Omar holds his palms to the fire, beaming; you hand his glasses back."""
    x, y = KT.S.marks(CP)["props"]["fire"]
    F.campfire(k.c, x, y, k.t, 150)
    fl = 1180
    with K1.no_glasses():
        o = M.idle(k.t, 1, "OMAR", "happy")
        a, b = M.lead(1)
        o["reach"] = {a: (.28, -.5), b: (.2, -.52)}
        o["blink"] = .5
        act(k, "OMAR", 840, fl, o, sc_at(CP, fl))
    act(k, "BEN", 1450, fl, M.idle(k.t, -1, "BEN", "smile"), sc_at(CP, fl))


# ------------------------------------------------------------------ c03_n3 – n4 (water)
def c03_thirst(k):
    """noon heat: kids drooping and sweating, a coconut shell empty."""
    k.c.save()
    k.c.rectangle(910, 0, 900, 900)
    k.c.clip()
    K1.shore(k, CP)
    k.c.restore()
    kids(k, CP, [(500, 1000), (720, 1050), (1450, 1060), (1700, 1010), (1300, 1200)], mood="sad")
    p = M.idle(k.t, 1, "TANK", "sad")
    p["fx"] = {"sweat"}
    act(k, "TANK", 900, 1180, p, sc_at(CP, 1180))


def c03_still_genius(k):
    """genius click: you see the still before it exists — a cyan sheet and drops over the empty pit."""
    fl = 1170
    r = place(k, "BEN", "genius", 1450, fl, 1, CP)
    genius_click(k, r, k.lu - k.u + .1)
    x, y = KT.S.marks(CP)["props"]["still"]
    q = eout(seg(k.u, .2, 1.))
    K1.glow_arc(k.c, [(x - 200, y - 30), (x, y + 10 * q), (x + 200, y - 30)], a=q, w=3)
    K1.formula(k, "H₂O ↑  NaCl ↓", x, y - 170, 40, t0=k.lu - k.u + .3)


def c03_still_build(k):
    """you and Omar peg the plastic sheet over the pit."""
    fl = 1170
    place(k, "BEN", "point", 1560, fl, 1, CP, over=M.point(k.t, 1, "BEN", "focused"))
    act(k, "OMAR", 2080, 1180, M.talk(k.t, -1, "OMAR", "happy"), sc_at(CP, 1180))
    F.still(k.c, k.t)


def c03_still_drops(k):
    """macro: drops crawl down the sheet and fall into the coconut cup (plink)."""
    F.still(k.c, k.t)


def c03_drink(k):
    """Rosie drinks from the coconut cup, both hands on it — first water."""
    fl = 1180
    p = M.idle(k.t, 1, "ROSIE", "happy")
    a, b = M.lead(1)
    h = CA.height("ROSIE") * sc_at(CP, fl)
    cy = -.72 + .02 * math.sin(k.t * 3)
    p["reach"] = {a: (.15, cy)}                             # one hand tips the cup to the mouth
    p["look"] = (.2, -.3)
    p["blink"] = .8
    r = act(k, "ROSIE", 1600, fl, p, sc_at(CP, fl))
    hx, hy = r["hands"][a]
    K1.oval(k.c, hx, hy - .015 * h, .05 * h, .035 * h, "7a4a26", max(1.5, .004 * h))


# ------------------------------------------------------------------ c03_n5 (treehouse)
def c03_treehouse_invent(k):
    """tilt up from cheering kids to the treehouse: you on the platform (3 m up, true scale), genius on."""
    mk = KT.S.marks(TH)["platform"]
    sc = mk["px_per_m"] / PPM
    r = mv(k, "wave", "BEN", 1520, mk["floor_y"], -1, sc, genius=.8)
    genius_click(k, r, cue(k, "treehouse", .3))
    kids(k, TH, [(400, 1100), (620, 1150), (1150, 1180), (1800, 1120), (2050, 1200)], mood="cheer", look_at=1500)


def c03_fire_warm(k):
    """close: Omar's palms to the flames, eyes shut, happy."""
    c03_omar_fire(k)


def c03_windmill_seat(k):
    """Tank has arrived with the ferry seat (same spot as the end of c03_windmill_build), you keep hammering."""
    fl = 1120
    place(k, "BEN", "hammer", 1560, fl, 1, WM, genius=.6)
    mv(k, "carry", "TANK", TANK_SEAT_X, 1150, -1, sc_at(WM, 1150), walking=False)


def c03_zip_tank_ready(k):
    """close on the tower: Tank grips the bar, takes a breath (anticipation)."""
    rider(k, 0., 0, scream=False)


def c03_smoke_mid(k):
    """closer: the smoke rises from a tiny orange glow beyond the jungle."""
    c03_night_view(k)


def c03_crab_bell(k):
    """the doorbell: a crab clamps the string — the shell rings (impact + ring)."""
    age = KT.hit_age(k)
    F.doorbell(k.c, max(0., age + .25))
    x, g = J.TH_BELL
    KT.burst(k, x, J.TH_PLAT + 60, 200, kind="none")
    if age > 0:
        KT.pulse(k, x, J.TH_PLAT + 50, 140, age % .5, "ffffff", .5)


# ------------------------------------------------------------------ c03_n6 (windmill)
def c03_windmill_build(k):
    """day 7: you hammer the tower while Tank carries the ferry seat."""
    fl = 1120
    place(k, "BEN", "hammer", 1560, fl, 1, WM, genius=.6)
    x, moving = KT.walk_to(k, "TANK", sc_at(WM, 1150), TANK_SEAT_X, -1, t_stop=k.dur * .5, speed=.8)
    mv(k, "carry", "TANK", x, 1150, -1, sc_at(WM, 1150), walking=moving)


TANK_SEAT_X = 1790


def c03_windmill_invent(k):
    """the blades bite the wind, the bulbs light one by one along the strings (spark + flash)."""
    age = KT.hit_age(k)
    F.windmill(k.c, max(0., age + .05), 23 * eout(seg(age, -.3, .4)) if age > -.3 else 0)
    hx, hy = J.WM_HUB
    KT.burst(k, hx, hy, 400)
    kids(k, WM, [(500, 1150), (800, 1180), (1800, 1170), (2050, 1150)], mood="cheer", look_at=1250)


def c03_parrot_bulb(k):
    """one very confused parrot on the wire, staring at the glowing bulb next to it."""
    F.windmill(k.c, k.t + 2, 23)


# ------------------------------------------------------------------ c03_n7 (zipline)
def rider(k, u, speed, who="TANK", scream=True):
    x, gy, s = F.trolley(k.c, u, k.t, speed)
    sc = s / PPM
    h = CA.height(who) * sc
    p = M.zipline(k.t, 1, who, 1., scream)
    return mv(k, "zipline", who, x, gy + M.ZIP_DROP * h, 1, sc, over=p, props=False)


def c03_zip_hill(k):
    """the zipline from the hill tower down to the beach; Tank on the platform, holding the handle bar."""
    rider(k, 0., 0, scream=False)


def c03_zip_ride(k):
    """Tank rockets down the cable, speed lines (camera holds wide so the slope reads)."""
    rider(k, ease(seg(k.u, 0, k.dur * .95)), .6)


def c03_zip_scream(k):
    """close on Tank screaming like a kettle, steam puffs from the top of his head."""
    r = rider(k, .55, .9)
    hx, hy, R = r["head"]
    F.smoke(k.c, hx, hy - R, k.t, 10, 120, False)
    KT.speed(k, hx, hy, .8, 2.5 * R)


def c03_tank_again(k):
    """'Again!' — Tank on the beach under the cable end, both fists up (dialogue)."""
    fl = 1120
    p = K1.cheer_pose(k, "TANK", -1)
    p["emo"] = "happy"
    act(k, "TANK", 1980, fl, p, sc_at(ZP, fl))
    KT.burst(k, 1980, fl, 300)


# ------------------------------------------------------------------ c03_n8 – n9 (Ben City)
def showers(k):
    x, y = KT.S.marks(BC)["props"]["shower_head"]
    for j in range(14):
        u = (k.t * 1.8 + j / 14) % 1
        xx = x - 40 + (j * 37) % 80
        K1.line(k.c, [(xx, y + 20 + u * 300), (xx, y + 40 + u * 300)], "bfe9ff", 3, .8)
    F.smoke(k.c, x, y + 60, k.t, 30, 180, False)


def city_crowd(k, mood="cheer", look_at=None):
    kids(k, BC, [(560, 1180), (760, 1220), (1580, 1120), (1760, 1160), (1960, 1190), (2200, 1210), (360, 1240)],
         mood=mood, look_at=look_at)


def movie(k, projector=True):
    """the sail cinema plays: sky + sea and a dolphin leaping across the screen (per frame), projector beam on top."""
    c = k.c
    l, a, r, b = KT.S.marks(BC)["screen_rect"]
    w, h = r - l, b - a
    c.save()
    c.rectangle(l, a, w, h)
    c.clip()
    KT.gradient(c, l, a, w, h, "8fd3f4", "3a8fc8")
    KT.rect(c, l, a + .62 * h, w, .38 * h, "2a6fa8")
    if not projector:
        for j in range(18):
            xx=l+w*((j*.382+.028*k.t)%1)
            yy=a+h*(.66+.061*(j%6))
            KT.line(c,[(xx-10,yy),(xx+12,yy)],"8aceed",2,.6)
    ph = (k.t * .55) % 1.
    dx, dy = l + w * (-.1 + 1.2 * ph), a + h * (.62 - .42 * math.sin(math.pi * ph))
    ang = math.atan2(-.42 * math.pi * math.cos(math.pi * ph) * h, 1.2 * w)
    F.Sea.dolphin(c, dx, dy, .24 * w, ang, 1, "4d6f8f")
    c.restore()
    if projector: F.cinema(c, k.t, (1330, 850))


def c03_city_invent(k):
    """BEN CITY — crash zoom out of a flash: bamboo houses, cinema, showers, ice cream; kids everywhere."""
    age = KT.hit_age(k)
    K1.flash(k, age + .03, .3)
    movie(k)
    showers(k)
    F.ice(k.c, k.t, 55)
    city_crowd(k)
    r = act(k, "BEN", 1180, 1130, M.idle(k.t, 1, "BEN", "happy"), sc_at(BC, 1130), genius=.7)


def c03_cinema_shower(k):
    """pan: hot showers steaming, the sail cinema, kids on the benches."""
    movie(k)
    showers(k)
    for j, key in enumerate(("bench2l", "bench2r", "bench3l")):
        who = CA.extra(j + 3)
        mk = KT.S.marks(BC)
        sx, sy = mk["seats"][key]
        fl = mk["seat_floors"][key]
        sc = sc_at(BC, fl)
        h = CA.height(who) * sc
        p = M.sit(k.t, 1, who, emo="happy")
        KT._mq_seat(k.c, sx - .19 * h, sx + .19 * h, sy)
        KT.extra(k, j + 3, sx + .07 * h, sy + M.seat_top(who) * h, p, sc)


def omar_bike(k):
    sc = 320 / CA.height("OMAR")
    # Face left to put the rear sprocket beside the churn.
    p = M.pedal(k.t, -1, "OMAR", 55)
    ax,ay = M.bike_geom("OMAR")["rear"]
    rear = (894-320*ax,985+320*ay)
    hub = KT.S.marks(BC)["props"]["crank"]
    a = math.atan2(hub[1]-rear[1],hub[0]-rear[0])
    for d in (-1,1):
        dx,dy = -d*math.sin(a),d*math.cos(a)
        start = rear[0]+dx*14,rear[1]+dy*14
        end = hub[0]+dx*42,hub[1]+dy*42
        KT.line(k.c,[start,end],"382d39",7)
        for i in range(16):
            u = ((i+d*k.t*12)%16)/16
            KT.oval(k.c,*lerp(start,end,u),2,2,"dfba79",0)

    p["emo"] = "happy"
    p["fx"] = {"sweat"}
    r = mv(k, "pedal", "OMAR", 894, 985, -1, sc, over=p)
    KT.oval(k.c,*rear,15,15,"514957",2)
    KT.oval(k.c,*rear,6,6,"d6b879",1)
    return r


def c03_ice(k):
    """the ice cream machine: crank turning, a scoop dropping into a cup; Omar's pedals drive it."""
    from shots_c04 import churn
    churn(k)
    omar_bike(k)
    act(k, "ROSIE", 1500, 1200, M.idle(k.t, -1, "ROSIE", "happy"), sc_at(BC, 1200))


def c03_omar_pedal(k):
    """close: Omar pedalling, sweating, delighted — the engine of Ben City."""
    from shots_c04 import churn
    churn(k)
    omar_bike(k)


def c03_city_sign(k):
    """the carved BEN CITY sign, kids pointing at it."""
    kids(k, BC, [(554, 1150), (790, 1170)], mood="point", look_at=300)


def c03_crown(k):
    """Tank lowers the steering-wheel crown onto your head — sparkle impact as it lands, kids cheer."""
    fl = 1130
    sc = sc_at(BC, fl)
    bx, tx = 1050, 1190
    city_crowd(k)
    hit = KT.hit_u(k)
    landed = k.u >= hit
    hb = CA.height("BEN") * sc
    p = M.crown_pose(k.t, 1, "BEN") if landed else M.idle(k.t, 1, "BEN", "smile")
    if not landed:
        p["_crown"] = False
    with KT.no_rec():                                     # dry run: where Ben's head will be
        k.c.push_group()
        r0 = mv(k, "idle", "BEN", bx, fl, 1, sc, over=dict(p, _crown=False))
        k.c.pop_group()
    hx, hy, R = r0["head"]
    tfl = fl - 40
    sct = sc_at(BC, tfl)
    ht = CA.height("TANK") * sct
    a, b = M.lead(-1)
    pt = M.idle(k.t, -1, "TANK", "happy")
    if not landed:
        q = ease(seg(k.u, 0, hit))
        cy = lerp(hy - 2.6 * R, hy - .84 * R, q)
        pt["reach"] = {a: K1.reach(tx, tfl, ht, hx + .95 * R, cy), b: K1.reach(tx, tfl, ht, hx + .7 * R, cy + .05 * R)}
    act(k, "TANK", tx, tfl, pt, sct)
    r = mv(k, "crown" if landed else "idle", "BEN", bx, fl, 1, sc, over=p, genius=.5)
    if not landed:
        F.crown(k.c, hx + .03 * R, cy + .145 * 2.3 * R, 2.3 * R)
    KT.burst(k, hx, hy - R, 3 * R)


# ------------------------------------------------------------------ c03_n10 – n11 (Mia)
def mia(k, emo="neutral", talk=False, x=1980, fl=1130):
    p = (M.talk if talk else M.idle)(k.t, -1, "MIA", emo)
    p["look"] = (-.5, .2)
    return act(k, "MIA", x, fl, p, sc_at(BE, fl))


def c03_mia_rock(k):
    """Mia by the rocks, sketchbook open, the only one not clapping; the crowd behind cheers you."""
    K1.shore(k, BE)
    kids(k, BE, [(900, 950), (1080, 970), (1250, 960), (1400, 990)], mood="clap", look_at=1150)
    mv(k, "crown", "BEN", 1150, 920, 1, sc_at(BE, 920))
    mia(k)


def c03_mia_map(k):
    """insert: her map — the island, every bay and ridge, no city on it."""
    c = k.c
    KT.gradient(c, 0, 0, 2400, 1350, "efe4cc", "dccaa4")
    F.mia_map(c, 1200, 230, 1300, route=0)


def c03_mia_unimpressed(k):
    """close: Mia glances up, flat face."""
    K1.shore(k, BE)
    mia(k, "neutral")


def c03_mia_talk(k):
    """'It's very nice. Where's the way home?' (dialogue)"""
    K1.shore(k, BE)
    mia(k, "neutral", True)


def c03_silence(k):
    """the clapping stops: every kid frozen mid-clap, looking at Mia, then at you."""
    K1.shore(k, BE)
    kids(k, BE, [(1010, 980), (1290, 995), (1405, 960), (1690, 1040), (790, 1025)], mood="idle", look_at=1980)
    mv(k, "crown", "BEN", 1150, 920, 1, sc_at(BE, 920), over=M.crown_pose(k.t, 1, "BEN") | {"emo": "surprised"})
    mia(k)


def c03_ben_crown_close(k):
    """close: you under the crown, the smile gone; the crown tilts."""
    K1.shore(k, BE)
    fl = 1150
    p = M.crown_pose(k.t, 1, "BEN")
    p["emo"] = "sad"
    p["fx"] = {"sweat"}
    p["look"] = (.4, .3)
    r = mv(k, "crown", "BEN", 1220, fl, 1, sc_at(BE, fl), over=p)


# ------------------------------------------------------------------ c03_n12 (smoke)
def c03_night_view(k):
    """night from the treehouse: you at the rail (back view), the island dark — a thin line of smoke far away."""
    # Fill gaps underneath the lower canopy and repaint the bamboo balustrade.
    KT.rect(k.c,-20,824,2440,265,"102b29")
    for j in range(38):
        KT.oval(k.c,j*66,831+4*math.sin(j),59,33+5*math.cos(j),"17303e" if j%2 else "15303e",1)
    J.N.canopy(k.c,-80,2480,1095,873,13,("0c1a28","112634","17303e"),palms=0,s=34)
    KT.paint_layer(k.c, TV, "mid")
    x, y = KT.S.marks(TV)["props"]["smoke"]
    F.smoke(k.c, x, y, k.t, 10, 240, False)
    KT.halo(k.c, x, y + 5, 30, 14, "ffa040", .8 + .2 * math.sin(k.t * 9))
    fl = 1240
    act(k, "BEN", 1200, fl, M.idle(k.t, 1, "BEN", "focused") | {"look": (.6, -.1)}, sc_at(TV, fl), view="back")


def c03_smoke_zoom(k):
    """push on the smoke: genius readout 'FIRE — 4.2 km — SOMEBODY'."""
    x, y = KT.S.marks(TV)["props"]["smoke"]
    F.smoke(k.c, x, y, k.t, 10, 240, False)
    KT.halo(k.c, x, y + 5, 30, 14, "ffa040", .8 + .2 * math.sin(k.t * 9))
    K1.glow_arc(k.c, [(x - 60, y - 60), (x + 60, y - 60), (x + 60, y + 30), (x - 60, y + 30), (x - 60, y - 60)], a=.9, w=2)
    K1.formula(k, "FIRE · 4.2 km", x, y - 110, 30, t0=cue(k, "somebody") + .2)


ACT = {n: f for n, f in globals().items() if n.startswith("c03_") and callable(f)}
