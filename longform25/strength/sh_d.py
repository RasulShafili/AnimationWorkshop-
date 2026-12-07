"""strength c10–c12: day 25 earthquake → the jump → holding the dam until morning, Dante saves Mia → day 30 on the mountain → reset, first hug → Mia's wish, cliffhanger."""
from skit import *
from sets import _clock, _window

CRACK = [(1230, 300), (1190, 470), (1250, 640), (1180, 820), (1230, 1000), (1200, 1150)]


def night(F_, a=.35): tint(F_, (.04, .07, .18), a)


def alarm(F_, a=.22):
    if int(F_.t * 2.5) % 2: tint(F_, (.9, .1, .08), a)


def _sky_light(F_):
    """dam scenes: 4 AM dark → morning light, by story time"""
    t0 = tw_("c10_n2", "On"); t1 = tw_("c11_n5", "morning")
    return clamp(1 - (F_.t - t0) / max(t1 - t0, 1))


def dam_tint(F_):
    """story light at the dam: deep night → cold blue dawn → warm morning"""
    t0 = tw_("c10_n2", "On"); t1 = tw_("c11_n5", "morning"); u = (F_.t - t0) / max(t1 - t0, 1)
    if u < .42: tint(F_, (.02, .04, .14), .6)
    elif u < .9: tint(F_, (.25, .4, .7), .3)
    else: tint(F_, (1, .65, .35), .12)


def _jets_big(F_, c, power=1.):
    crack(c, CRACK, 16, 1)
    if power <= 0: return
    jets(c, [CRACK[1], CRACK[2], CRACK[3], CRACK[4]], F_.t, power)
    for k, (x, y) in enumerate(CRACK[1:5]):
        for j in range(5):
            q = ((F_.t * 1.8 + j * .2 + k * .13) % 1)
            c.new_path(); c.arc(x + 40 + q * 260 * power, y + q * q * 300, (18 + 30 * q) * power, 0, 7); c.set_source_rgba(.92, .96, 1, .7 * (1 - q)); c.fill()
    mist(c, 1220, 1100, 900, 220, F_.t, .35 * power)


def _contact(c, pts, t):
    """palms pressed into the concrete: little crater + radiating cracks + dust puffs"""
    for k, (x, y) in enumerate(pts):
        c.new_path(); ell(c, x + 6, y, 22, 30); fill(c, (0, 0, 0), .25)
        for j in range(6): a_ = j * 1.05 + k; line(c, [(x + 6, y), (x + 6 + 46 * math.cos(a_), y + 46 * math.sin(a_))], (0, 0, 0, .35), 3)
        for j in range(3): q = (t * 1.3 + j * .33 + k * .2) % 1; c.new_path(); c.arc(x + 20 + 40 * q, y - 20 * q, 8 + 10 * q, 0, 7); c.set_source_rgba(.85, .82, .78, .5 * (1 - q)); c.fill()


def _hold_pose(F_, x=1000, y=1150, h=250, strain=1., expr="determined"):
    _contact(F_.c, [(x + 105, y - 150), (x + 110, y - 110)], F_.t)
    return owen(F_, x, y, dict(face=1, expr=expr, la_to=(x + 100, y - 150), ra_to=(x + 105, y - 110), lean=.3, ll=(-.45, .25), rl=(.35, .15)), h, strain=strain)


def _carry(F_, carrier, x, y, f, kid=MIA, run_d=None, h=None):
    """carrier holding the kid at the chest (kid faces the carrier, arms round the neck)"""
    h = h or carrier.h
    p = walk_pose(run_d, f, h, run=True) if run_d is not None else dict(face=f)
    g = geo(carrier, x, y, p, h); hx, hy = g["head"]
    p.update(ra_to=(x + f * .16 * h, y - .5 * h), la_to=(x + f * .2 * h, y - .62 * h))
    r = F_.ch(carrier, x, y, p, h)
    kx, ky = x + f * .26 * h, y - .12 * h
    F_.ch(kid, kx, ky, dict(face=-f, expr="worried", la_to=(hx + f * 10, hy + .1 * h), ra_to=(hx + f * 20, hy + .12 * h),
                            ll=(.9, 1.4), rl=(.7, 1.2), noshadow=1), kid.h * .9)
    bunny(F_.c, kx - f * 30, ky - .45 * kid.h, .8)
    return r


# ================================================================ c10 day 25 — the earthquake
@S("c10_n1", "Day")
def i01_alarm(F):
    """4 AM in the bunker: every alarm goes off, red lights; DAY 25"""
    c = F.set("bunker", (1200, 760, 1.15)); shake(F, 5)
    owen(F, 1200, YF, dict(face=0, expr="shock", la=(.5, .6), ra=(.5, .6)))
    F.ch(SOLDIER, 600, YF, dict(face=1, expr="shock", la=DOWN, ra=DOWN)); F.ch(SOLDIER, 1800, YF, dict(face=-1, expr="shock", la=DOWN, ra=DOWN))
    tint(F, (.6, .05, .05), .18); alarm(F, .3)
    if int(F.t * 2.5) % 2: glow(F.c, 1200, 300, 500, "ff3a2a", .35)
    c = F.screen(); day_flip(F, 24, 25, .1); tag(c, 1560, 120, "4:00 AM", "ffd24a", 1, 48)


@S("c10_n1", "An")
def i02_quake(F):
    """the big screen: seismic map, red rings over CLEARWATER DAM"""
    c = F.set("bunker", (1200, 520, 1.6))
    def scr(c_, x, y, w, h):
        c_.set_source_rgb(*C("0e1a24")); c_.paint()
        for k in range(30): xx = x + k * w / 30; line(c_, [(xx, y + h * .8), (xx + w / 60, y + h * .8 - 120 * math.sin(k + F.t * 9) * (1 if 10 < k < 20 else .2))], C("6af0a8"), 3)
        for k in range(3):
            rr_ = ((F.t * 120 + k * 60) % 180); c_.new_path(); c_.arc(x + w * .55, y + h * .4, rr_, 0, 7); c_.set_source_rgba(1, .25, .2, 1 - rr_ / 180); c_.set_line_width(5); c_.stroke()
        font(c_, 34); text(c_, "EARTHQUAKE 7.8 · CLEARWATER DAM", x + 30, y + 50, C("ff6a6a"))
    big_screen(c, 1200, 500, 900, 480, scr)
    alarm(F, .2)


@S("c10_n1", "Right", 2)
def i03_profile(F):
    """the dam in profile: the lake held up high, the town right below it"""
    c = F.set("dam_side", (1200, 700, 1.0)); shake(F, 6)
    night(F, .35)
    c = F.screen(); tag(c, 300, 300, "40 MILLION TONS", "8ad8ff", 1, 40); tag(c, 1300, 760, "YOUR TOWN", "ffd24a", fade_in(F.u, .4), 44)


@S("c10_n2", "On")
def i04_crack(F):
    """the bunker screen: live camera — a crack runs down the face of the dam"""
    c = F.set("bunker", (1200, 520, 1.7))
    def scr(c_, x, y, w, h):
        def cast(cc):
            q = clamp(F.u / 2.0); n = 1 + int(q * (len(CRACK) - 1))
            crack(cc, CRACK[:n + 1], 16, 1)
            if q > .5: jets(cc, CRACK[1:n], F.t, .6)
        mini_scene(c_, x, y, w, h, "dam_face", cast, (1200, 700, 1.0))
        c_.rectangle(x, y, w, h); c_.set_source_rgba(.04, .07, .18, .35); c_.fill()
        font(c_, 28); text(c_, "● LIVE · DAM CAM 2", x + 24, y + 44, C("ff4a4a"))
    big_screen(c, 1200, 500, 900, 480, scr)
    alarm(F, .15)


@S("c10_n2", "And")
def i05_dad_top(F):
    """on top of the dam, in an orange hard hat: Dad, radio in hand"""
    c = F.set("dam_face", (1200, 420, 1.6)); shake(F, 4)
    crack(c, CRACK, 16, 1)
    F.ch(DAD, 1300, 270, dict(face=-1, expr="shock", ra=(1.2, 1.6), la_to=(1240, 175)), 150)
    dam_tint(F)
    c = F.screen(); tag(c, 1180, 300, "DAD · NIGHT SHIFT", "ffd24a", fade_in(F.u, .5), 40)


@S("c10_dad2")
def i06_dad_cu(F):
    """close: Dad shouting into the radio, the railing shaking"""
    c = F.set("dam_face", (1300, 200, 3.4)); shake(F, 3)
    g = geo(DAD, 1300, 270, dict(face=-1), 150); hx, hy = g["head"]
    r = F.ch(DAD, 1300, 270, dict(face=-1, expr="angry", ra_to=(hx - g["R"] * .9, hy + g["R"] * .6), la=(.3, .4)), 150)
    hp = r["hands"]["ra"]; c.new_path(); rrect(c, hp[0] - 8, hp[1] - 24, 16, 32, 4); fill(c, C("2a2a30")); line(c, [(hp[0], hp[1] - 24), (hp[0], hp[1] - 40)], C("2a2a30"), 3)
    dam_tint(F)


@S("c10_hale3")
def i07_hale(F):
    """Hale blocks the bunker door: nobody leaves"""
    c = F.set("bunker", cuq(1400, 2.2, 405))
    F.ch(HALE, 1400, YF, dict(face=-1, expr="angry", la=DOWN, ra=(1.6, .2)))
    alarm(F, .25)


@S("c10_n3", "You")
def i08_out(F):
    """night, outside the bunker: Owen walks past the soldiers into the desert"""
    c = F.set("base_ext", (1100, 860, 1.4))
    go(F, OWEN, 1000, 1500, 0, F.D)
    F.ch(SOLDIER, 760, YF, dict(face=1, expr="shock", la=DOWN, ra=DOWN))
    tint(F, (.02, .04, .14), .68)


@S("c10_n3", "bend")
def i09_crouch(F):
    """close: knees bend deep, sand starts to lift and swirl around his feet"""
    c = F.set("base_ext", (1500, 960, 2.4)); shake(F, 2 + 6 * F.p)
    q = ease(clamp(F.u / .8))
    owen(F, 1500, YF, dict(face=1, expr="determined", bob=70 * q, ll=(1.0 * q, 1.9 * q), rl=(.4 * q, 1.6 * q), lean=.35 * q, la=(-.6 * q, .3), ra=(-.5 * q, .3)))
    for k in range(20):
        rr = random.Random(k); a_ = rr.uniform(0, 6.28) + F.t * 2; d = 90 + rr.uniform(0, 120)
        c.new_path(); c.arc(1500 + d * math.cos(a_), YF - 20 + d * .3 * math.sin(a_) - F.p * 50, 5, 0, 7); fill(c, C("e8c894"), .8)
    tint(F, (.02, .04, .14), .65)


@S("c10_n3", "jump.")
def i10_launch(F):
    """BOOM: the jump — a crater, a ring of sand, Owen a streak into the night sky"""
    c = F.set("base_ext", (1300, 700, 1.0)); shake(F, 22, 0, .6)
    q = clamp(F.u / .5)
    c.new_path(); ell(c, 1500, YF + 30, 260 * q, 60 * q); fill(c, C("6a5434"))
    shock_ring(c, 1500, YF + 20, F.u, 0, .8, 1400, col=(.95, .85, .6), a=.9, sq=.25)
    y = lerp(YF, -300, ease(clamp((F.u - .2) / 1.2)))
    owen(F, 1500, y, dict(face=1, expr="determined", la=(2.9, .1), ra=(2.9, .1), ll=(.1, .3), rl=(-.1, .5)), 250)
    for k in range(10): line(c, [(1480 + k * 4, y + 40 + k * 30), (1480 + k * 4, y + 400 + k * 30)], (1, 1, 1, .4), 4)
    debris(c, 1500, YF, F.u, 0, 26, col=(.85, .72, .45))
    tint(F, (.02, .04, .14), .62)


# ================================================================ c11 — over the mountains, holding the dam
@S("c11_n1", "The")
def j01_cave(F):
    """behind him the ground caves in like a bowl; soldiers stagger"""
    c = F.set("base_ext", (1300, 800, 1.1)); shake(F, 8)
    q = ease(clamp(F.u / 1.5))
    c.new_path(); ell(c, 1500, YF + 40, 520 * q + 260, 120 * q + 60); fill(c, C("4a3a24"))
    c.new_path(); ell(c, 1500, YF + 50, 420 * q + 200, 90 * q + 40); fill(c, C("2a2014"))
    F.ch(SOLDIER, 600, YF, dict(face=1, expr="shock", lean=-.2, la=(1.5, .3), ra=(1.4, .3)))
    F.ch(HALE, 800, YF, dict(face=1, expr="shock", la=DOWN, ra=DOWN, look=(1, -.8)))
    tint(F, (.02, .04, .14), .62)


@S("c11_n1", "You")
def j02_fly(F):
    """above the clouds: Owen streaks past snowy peaks at dawn, speed lines everywhere"""
    c = F.set("sky_jump", (1200, 700, 1.0))
    x = lerp(300, 2100, F.p); y = 520 - 120 * math.sin(F.p * math.pi)
    owen(F, x, y, dict(face=1, expr="determined", lean=1.2, la=(2.2, .2), ra=(1.9, .3), ll=(-.2, .2), rl=(-.4, .5)), 200)
    for k in range(14):
        rr = random.Random(k); yy = rr.uniform(150, 1000); xx = (rr.uniform(0, 2400) - F.t * 2600) % 2600
        line(c, [(xx, yy), (xx + 300, yy)], (1, 1, 1, .5), 3)
    c = F.screen(); tag(c, 300, 300, "300 MILES", "ffd24a", fade_in(F.u, .3), 44); tag(c, 300, 380, "4 MINUTES", "c6ff4a", fade_in(F.u, .9), 44)


@S("c11_n1", "And")
def j03_land(F):
    """he lands on the canyon wall beside the dam — the mountain shakes"""
    c = F.set("dam_face", (700, 560, 1.3)); shake(F, 14, 0, .6)
    _jets_big(F, c, .9)
    q = clamp(F.u / .4)
    y = lerp(-100, 560, q)
    owen(F, 300, y, dict(face=1, expr="determined", ll=(.9 * q, 1.6 * q), rl=(-.5 * q, 1.2 * q), bob=30 * q, la=(.9, .4), ra=(.9, .4)), 170)
    if q >= 1: shock_ring(c, 300, 562, F.u, .4, .7, 500, a=.8); debris(c, 300, 560, F.u, .4, 20, col=(.6, .48, .35))
    dam_tint(F)


@S("c11_n2", "Water")
def j04_hose(F):
    """the crack: water shooting out like fire hoses, chunks of concrete falling"""
    c = F.set("dam_face", (1220, 760, 1.4)); shake(F, 6)
    _jets_big(F, c, 1.2)
    concrete_chunks(c, 1220, 640, F.u, .2)
    dam_tint(F)


@S("c11_n2", "dig")
def j05_feet(F):
    """close: his sneakers sink into the rock, cracks spreading out from them"""
    c = F.set("dam_face", (330, 470, 2.4))
    q = ease(clamp(F.u / .8))
    owen(F, 330, 560 + 20 * q, dict(face=1, expr="determined", ll=(.3, .3), rl=(-.3, .3), la=(.4, .3), ra=(.4, .3)), 170)
    c.rectangle(200, 562 + 20 * q - 4, 260, 60); fill(c, C("7a5e44"))
    for k in range(7): a_ = math.pi + k * math.pi / 6; line(c, [(330, 566), (330 + 110 * q * math.cos(a_), 566 + 8 * math.sin(k * 2.1)), (330 + 140 * q * math.cos(a_), 570 + 6 * math.cos(k))], C("2a2018"), 3)
    debris(c, 330, 562, F.u, .1, 12, col=(.55, .43, .32))
    dam_tint(F)


@S("c11_n2", "rip")
def j06_rip(F):
    """he rips a house-sized slab off the cliff and swings it into the crack"""
    c = F.set("dam_face", (900, 600, 1.0)); shake(F, 8)
    up = ease(clamp(F.u / 1.0)); fly = ease(clamp((F.u - 1.1) / .7))
    _jets_big(F, c, 1 - .5 * fly)
    c.new_path(); c.move_to(60, 250); c.line_to(300, 170); c.line_to(500, 230); c.line_to(470, 520); c.line_to(90, 520); fill(c, C("3a2e24"), .8)
    a_ = lerp(.2, 2.95, up) if fly <= 0 else lerp(2.95, 1.6, fly)
    r = owen(F, 330, 560, dict(face=1, expr="determined", la=(a_, .1), ra=(a_, .1)), 170, strain=1)
    hm = ((r["hands"]["la"][0] + r["hands"]["ra"][0]) / 2, min(r["hands"]["la"][1], r["hands"]["ra"][1]))
    sx, sy = (hm[0], hm[1] - 140) if fly <= 0 else (lerp(hm[0], 1215, fly), lerp(hm[1] - 150, 720, fly))
    rock_slab(c, sx, sy, 520 - 200 * fly, 300 - 80 * fly, fly * .6)
    if fly >= 1: splash(c, 1215, 720, F.u, 1.8, 1.4)
    dam_tint(F)


@S("c11_n2", "Then")
def j07_push(F):
    """at the foot of the dam: both palms on the concrete, pushing the two halves back together"""
    c = F.set("dam_face", (1120, 900, 1.5)); shake(F, 4)
    crack(c, CRACK, 16 * (1 - .5 * F.p), 1)
    rock_slab(c, 1215, 720, 320, 220, .6)
    jets(c, [(1180, 820), (1230, 1000)], F.t, .4 * (1 - F.p))
    c.new_path(); ell(c, 1060, 1160, 220, 40); fill(c, C("6a5a4a"))
    owen(F, 1060, 1150, dict(face=1, expr="determined", la_to=(1170, 960), ra_to=(1175, 1010), lean=.3, ll=(-.45, .25), rl=(.35, .15)), 250, strain=1)
    _contact(c, [(1180, 960), (1185, 1010)], F.t)
    dam_tint(F)
    c = F.screen()
    for sx in (-1, 1): line(c, [(W / 2 + sx * 520, 560), (W / 2 + sx * 380, 560)], C("ffd24a"), 10); line(c, [(W / 2 + sx * 380, 560), (W / 2 + sx * 420, 520)], C("ffd24a"), 10); line(c, [(W / 2 + sx * 380, 560), (W / 2 + sx * 420, 600)], C("ffd24a"), 10)


@S("c11_tess3")
def j08_tess(F):
    """Tess at home in pyjamas-jacket, pointing at the TV news, phone on speaker"""
    c = F.set("living_night", (1200, 800, 1.4))
    def scr(c_, x, y, w, h):
        mini_scene(c_, x, y, w, h, "dam_face", lambda cc: crack(cc, CRACK, 16, 1), (1200, 700, 1.0))
    big_screen(c, 680, 640, 640, 360, scr)
    r = F.ch(TESS, 1200, YF, dict(face=-1, expr="angry", la_to=(1085, 830), ra=(.3, .7)))
    phone_hand(c, r["hands"]["ra"], 1.3)


@S("c11_n3", "Down")
def j09_sirens(F):
    """the town below at dawn: police lights, people pouring out of houses"""
    c = F.set("town_dawn", (1200, 760, 1.1))
    police = lambda x: (car(c, x, YF + 140, 1.0, 1, "f4f4f4"), glow(c, x, YF + 10, 80, "3a6aff" if int(F.t * 5) % 2 else "ff3a3a", .8))
    police(500); police(1800)
    crowd_row(F, [800, 1000, 1350, 1550], YF + 120, seed=71, h=330, faces=[-1, -1, 1, -1], expr="shock")
    night(F, .3 * _sky_light(F))


@S("c11_n3", "someone")
def j10_dante_doors(F):
    """someone runs door to door banging on every house — carrying a little girl with a bunny"""
    c = F.set("street", (1250, 820, 1.2))
    x, d = walk_x(F, 650, 1800, 0, F.D)
    _carry(F, DANTE, x, YF + 40, 1, MIA, run_d=d)
    night(F, .3 * _sky_light(F))


@S("c11_n3", "It's")
def j11_dante(F):
    """close: it's Dante, Mia clinging to his neck, running up the hill"""
    c = F.set("hill_road", (1200, 800, 1.7))
    x, d = walk_x(F, 900, 1400, 0, F.D)
    _carry(F, DANTE, x, YF, 1, MIA, run_d=d)
    night(F, .25 * _sky_light(F))
    c = F.screen(); tag(c, 1250, 300, "DANTE", "ff6a4a", fade_in(F.u, .2), 48)


@S("c11_n4", "For")
def j12_forty(F):
    """forty minutes: Owen holds, shaking; a timer counts up 00:00 → 40:00"""
    c = F.set("dam_face", (1110, 980, 2.1)); shake(F, 3)
    crack(c, CRACK, 8, 1)
    c.new_path(); ell(c, 1060, 1160, 200, 40); fill(c, C("6a5a4a"))
    _hold_pose(F, 1000, 1150, 250)
    sweat(c, 1080, 900, F.t, 1.4)
    dam_tint(F)
    c = F.screen(); m = int(40 * clamp(F.u / F.D)); tag(c, 1300, 300, f"{m:02d}:00 HOLDING", "c6ff4a", 1, 54)


@S("c11_n4", "Until")
def j13_cars(F):
    """until the last car is out of the valley: a line of cars climbing the hill road"""
    c = F.set("hill_road", (1200, 700, 1.0))
    for k in range(5):
        x = lerp(-300 - k * 380, 2700 - k * 380, F.p)
        y = YF - 180 - (x - 1200) * .12
        c.save(); c.translate(x, y); c.rotate(-math.atan(.12)); car(c, 0, 0, .8, 1, ["4a6ad0", "e8b020", "3a8a4a", "c84a3a", "f4f4f4"][k], F.t, 3); c.restore()
    c.new_path(); rrect(c, 330, 380, 300, 150, 10); fill(c, C("3a8a4a")); font(c, 40); text(c, "SAFE ZONE ↑", 350, 470, C("f4f4f4"))
    c = F.screen(); tag(c, 1300, 140, "LAST CAR OUT", "ffd24a", fade_in(F.u, .4), 44)


@S("c11_n4", "Until", 2)
def j14_dad_off(F):
    """until Dad is off the dam: he runs along the walkway to the cliff path"""
    c = F.set("dam_face", (1500, 320, 1.6))
    crack(c, CRACK, 8, 1)
    go(F, DAD, 1500, 1950, 0, F.D, run=True, y=270, h=150)
    dam_tint(F)


@S("c11_n4", "Until", 3)
def j15_spill(F):
    """engineers open the spillway gates: white water pours out, the level gauge drops"""
    c = F.set("dam_face", (1160, 640, 1.2))
    crack(c, CRACK, 8, 1); rock_slab(c, 1215, 720, 320, 220, .6)
    q = ease(clamp(F.u / 1.5))
    for gx in (820, 1500):
        c.rectangle(gx - 70, 330 - 220 * q, 140, 220); fill(c, C("6a6e76"))
        if q > .2:
            for k in range(6):
                yy = 620 + ((F.t * 300 + k * 90) % 540); c.new_path(); ell(c, gx + 10 * math.sin(k), yy, 70, 40); fill(c, (.95, .97, 1), .7)
            c.rectangle(gx - 70, 590, 140, 560); c.set_source_rgba(.85, .92, 1, .55); c.fill()
    dam_tint(F)
    c = F.screen()
    c.new_path(); rrect(c, 1700, 300, 70, 420, 20); fill(c, C("1a1e2a")); lv = lerp(.95, .6, clamp((F.u - .8) / (F.D - .8)))
    c.new_path(); rrect(c, 1710, 310 + 400 * (1 - lv), 50, 400 * lv, 14); fill(c, C("4ab0e8")); font(c, 30); text(c, "LEVEL", 1690, 280, C("f4f4f4"))


@S("c11_dad3")
def j16_dad(F):
    """Dad beside Owen at the foot of the dam, a hand on his shoulder"""
    c = F.set("dam_face", (1060, 950, 2.0))
    crack(c, CRACK, 8, 1); rock_slab(c, 1215, 720, 320, 220, .6)
    c.new_path(); ell(c, 1000, 1160, 260, 40); fill(c, C("6a5a4a"))
    r = _hold_pose(F, 1030, 1150, 250, .4, "sad")
    F.ch(DAD, 880, 1150, dict(face=1, expr="sad", ra_to=(985, 1150 - .63 * 250), la=DOWN), 285)
    dam_tint(F)


@S("c11_n5", "You")
def j17_letgo(F):
    """he lets go and steps back; the dam holds — no water, only the scar"""
    c = F.set("dam_face", (1150, 800, 1.3))
    q = ease(clamp(F.u / 1.2))
    crack(c, CRACK, 8, 1); rock_slab(c, 1215, 720, 320, 220, .6)
    c.new_path(); ell(c, 1000, 1160, 260, 40); fill(c, C("6a5a4a"))
    owen(F, 1030 - 120 * q, 1150, dict(face=1, expr="tired", la=(.3, .3), ra=(.3, .3), look=(.6, -.8)), 250)
    F.ch(DAD, 820 - 60 * q, 1150, dict(face=1, expr="happy", la=DOWN, ra=DOWN), 285)
    dam_tint(F)
    c = F.screen(); big_word(c, W / 2, 105, "THE DAM HOLDS", "c6ff4a", fade_in(F.u, 1.3), 80)


@S("c11_n5", "And")
def j18_clap(F):
    """morning: the whole valley on the hill, clapping; Mia on Dante's shoulders… Mom waving"""
    c = F.set("valley_hill", (1200, 820, 1.0))
    crowd_row(F, [180, 360, 540, 1660, 1840, 2020, 2200], YF + 60, seed=81, h=330, expr="happy", cheer=1.)
    F.ch(MOM, 900, YF + 60, dict(face=1, expr="happy", la=(2.6, .3), ra=(2.4, .3), bob=-abs(math.sin(F.t * 6)) * 8))
    F.ch(TESS, 1080, YF + 60, dict(face=0, expr="happy", la=(2.5, .3), ra=(2.5, .3)))
    F.ch(MIA, 1300, YF + 60 - .87 * 400 - 50 + .2 * 220, dict(face=0, sit=1, expr="happy", la=(2.6, .3), ra=(2.6, .3), noshadow=1), 220)
    F.ch(DANTE, 1300, YF + 60, dict(face=0, expr="happy", la_to=(1250, YF + 60 - 330), ra_to=(1350, YF + 60 - 330)))


@S("c11_n5", "Even")
def j19_salute(F):
    """TV news: General Hale, live from the base, slowly salutes"""
    def cast(c_):
        draw_char(c_, HALE, 1200, YF, 480, dict(face=0, expr="neutral", ra_to=(1255, YF - .9 * 480), la=DOWN), F.t)
    news(F, "base_ext", cast, "DAM SAVED BY 13-YEAR-OLD", "General Hale: \"Thank you, son.\"", (1200, 800, 1.3))


# ================================================================ c12 day 30 → 31
def _seat(c):
    """a flat rock to sit on at the summit (top = seat height of a 250-px sitter)"""
    c.new_path(); c.move_to(1000, 985); c.line_to(1015, 935); c.line_to(1190, 932); c.line_to(1205, 985); c.close_path(); fill(c, C("4e4e60"))
    line(c, [(1015, 935), (1190, 932)], C("6a6a7c"), 4)
@S("c12_n1", "Day")
def k01_peak(F):
    """Day 30: Owen alone on a mountain top, stars, the town lights far away"""
    c = F.set("peak_night", (1100, 820, 1.3), (1100, 860, 1.45))
    _seat(c)
    owen(F, 1100, 985, dict(face=1, sit=1, expr="sad", la=(.4, .5), ra=(.4, .5), look=(1, .2)), 250)
    c = F.screen(); day_flip(F, 29, 30, .1)


@S("c12_n1", "Tonight,")
def k02_two(F):
    """x2,000,000,000? — the counter trembles, question mark"""
    c = F.dark((.04, .05, .1))
    big_word(c, W / 2, 380, "x1,073,741,824", "ffd24a", 1, 120, 0)
    big_word(c, W / 2, 640, "x2,147,483,648 ?", "ff5a3a", fade_in(F.u, .8), 120, 0)
    c.save(); c.translate(W / 2, 640); c.restore()


@S("c12_mia3")
def k03_mia(F):
    """phone video call: Mia in her pyjamas, bunny in her arms"""
    c = F.set("peak_night", (1100, 880, 2.6))
    _seat(c)
    r = owen(F, 1100, 985, dict(face=1, sit=1, expr="sad", ra_to=(1165, 905), la_to=(1150, 910)), 250)
    phone_hand(c, (1160, 912), 1.0, ang=.3)
    c = F.screen()
    ui_card(c, 1180, 160, 520, 760, "0e0e14", 1, 36)
    c.save(); c.rectangle(1200, 200, 480, 690); c.clip(); c.set_source_rgb(*C("8a6a9a")); c.paint()
    rr = draw_char(c, MIA, 1440, 1060, 700, dict(face=0, expr="sad", la=(1.1, 1.8), ra=(1.1, 1.8)), F.t)
    bunny(c, 1440, 760, 2.0)
    c.restore()


@S("c12_owen6")
def k04_promise(F):
    c = F.set("peak_night", (1100, 820, 2.6))
    _seat(c)
    owen(F, 1100, 985, dict(face=1, sit=1, expr="sad", la=(.4, .5), ra=(.4, .5)), 250)
    tears(c, (1100, 985 - .82 * 250), 30, F.t)


@S("c12_n2", "Midnight.")
def k05_midnight(F):
    """midnight: eyes shut, bracing; 11:59 → 12:00 on his watch"""
    c = F.set("peak_night", (1100, 780, 2.2))
    _seat(c)
    owen(F, 1100, 985, dict(face=0, sit=1, expr="determined", blink=1, la=(.5, 1.2), ra=(.5, 1.2)), 250)
    c = F.screen(); stamp(c, "11:59 PM" if F.u < 1.4 else "12:00 AM", col="ffd24a")


@S("c12_n2", "You", 2)
def k06_rock(F):
    """he squeezes a rock: it doesn't break. tries a boulder: it doesn't move"""
    c = F.set("peak_night", (1100, 840, 1.9))
    q = math.sin(F.t * 10) * .04
    if F.u < lt(F, "c12_n2", "try"):
        r = owen(F, 1100, 985, dict(face=0, expr="raised", la=DOWN, ra=(1.3, 1.6)), 250)
        hp = r["hands"]["ra"]; c.new_path(); ell(c, hp[0] + 6, hp[1] - 10, 34, 26); fill(c, C("6a6a7a"))
    else:
        r = owen(F, 1060, 985, dict(face=1, expr="determined", lean=.3 + q, la=(1.35, .15), ra=(1.25, .25), ll=(-.4, .2), rl=(.3, .1)), 250, strain=1)
        hx_ = max(r["hands"]["la"][0], r["hands"]["ra"][0]); c.new_path(); ell(c, hx_ + 100, 890, 105, 95); fill(c, C("5a5a6a"))
    c = F.screen(); tag(c, 1300, 300, "NOTHING.", "f4f4f4", fade_in(F.u, .8), 48)


@S("c12_n2", "You're")
def k07_normal(F):
    """'You're normal.' — he laughs and cries at once"""
    c = F.set("peak_night", (1100, 780, 2.4))
    owen(F, 1100, 985, dict(face=0, expr="happy", mouth="open", la=(2.5, .4), ra=(2.4, .4)), 250)
    tears(c, (1100, 985 - .82 * 250), 30, F.t)
    c = F.screen(); big_word(c, W / 2, 210, "x1. NORMAL.", "c6ff4a", fade_in(F.u, .2), 100)


@S("c12_n3", "By")
def k08_home(F):
    """sunrise, the street: Owen walks up to his house"""
    c = F.set("street", (1200, 820, 1.2))
    go(F, OWEN, 520, 1100, 0, F.D)
    glow(F.c, 2100, 400, 900, "ffb060", .35)
    tint(F, (1, .6, .3), .24)


@S("c12_n3", "Mia")
def k09_hug(F):
    """Mia runs down the driveway, he catches her and hugs her as hard as he wants"""
    c = F.set("street", (1250, 860, 1.6))
    q = clamp(F.u / 1.2)
    if q < 1:
        go(F, MIA, 1700, 1300, 0, 1.2, run=True)
        owen(F, 1100, YF, dict(face=1, expr="happy", la=(1.2, .4), ra=(1.1, .5)))
    else:
        _carry(F, OWEN, 1150, YF, 1, MIA)
        hearts(c, 1250, 760, F.t, 4, 1.0)
    tint(F, (1, .7, .4), .1)


@S("c12_n3", "And")
def k10_family(F):
    """then Mom, then Dad pile in — a family hug"""
    c = F.set("street", (1250, 840, 1.35))
    F.ch(MOM, 1070, YF, dict(face=1, expr="happy", la_to=(1165, 860), ra_to=(1175, 900)))
    _carry(F, OWEN, 1200, YF, 1, MIA)
    F.ch(DAD_HOME, 1390, YF, dict(face=-1, expr="happy", la_to=(1300, 860), ra_to=(1290, 900)))
    tint(F, (1, .7, .4), .1)


@S("c12_n3", "awkwardly,")
def k11_dante(F):
    """a little awkwardly, Dante joins, patting Owen's back"""
    c = F.set("street", (1350, 840, 1.3))
    F.ch(MOM, 1070, YF, dict(face=1, expr="happy", la_to=(1165, 860), ra_to=(1175, 900)))
    _carry(F, OWEN, 1200, YF, 1, MIA)
    F.ch(DAD_HOME, 1390, YF, dict(face=-1, expr="happy", la_to=(1300, 860), ra_to=(1290, 900)))
    k = int(F.t * 3) % 2
    F.ch(DANTE, 1560, YF, dict(face=-1, expr="happy", blush=1, ra_to=(1440, 840 + 10 * k), la=DOWN))
    tint(F, (1, .7, .4), .1)


@S("c12_n4", "Two")
def k12_bday(F):
    """two weeks later, Mia's birthday: seven candles"""
    c = F.set("kitchen", (1200, 800, 1.5))
    table_side(c, 900, 1500, YF, col="b08a5a"); cake13(c, 1150, YF - .34 * 360, .55, 1, n=7, t=F.t)
    F.ch(MIA, 1350, YF, dict(face=-1, expr="happy", la=DOWN, ra=DOWN))
    owen(F, 1650, YF, dict(face=-1, expr="happy", la=DOWN, ra=DOWN))
    F.ch(MOM, 750, YF, dict(face=1, expr="happy", ra=(1.3, 1.2), la=(1.2, 1.4), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))
    c = F.screen(); stamp(c, "2 WEEKS LATER", col="ffd24a")


@S("c12_n4", "She")
def k13_mia_wish(F):
    """Mia looks at Owen, closes her eyes: I wish I was strong. Just like Owen."""
    c = F.set("kitchen", cuq(1350, 2.6, 235))
    eyes = F.u > lt(F, "c12_n4", "closes")
    F.ch(MIA, 1350, YF, dict(face=-1 if eyes else 1, expr="happy", blink=1 if eyes else 0, la=DOWN, ra=DOWN))
    c = F.screen(); big_word(c, W / 2, 200, "\"I WISH I WAS STRONG…\"", "ffe08a", pop(F, "c12_n4", "wish"), 72, 0)


@S("c12_n5", "The")
def k14_lid(F):
    """next morning: two fingers on the lid… it shoots across the kitchen and sticks in the wall"""
    c = F.set("kitchen", (1200, 780, 1.6))
    q = clamp((F.u - 1.2) / .35)
    r = F.ch(MIA, 1000, YF, dict(face=1, expr="neutral" if q <= 0 else "shock", la_to=(1050, 1000), ra_to=(1085, 960)))
    jar(c, 1060, 1040, .45, 0 if q <= 0 else 0, 0, True) if q <= 0 else jar(c, 1060, 1040, .45, 4000, 0)
    if q > 0:
        lx = lerp(1060, 1900, q); ly = lerp(965, 640, q)
        c.save(); c.translate(lx, ly); c.rotate(q * 12 if q < 1 else .5); c.new_path(); rrect(c, -20, -6, 40, 12, 4); fill(c, C("d8a020")); c.restore()
        if q >= 1: debris(c, 1900, 640, F.u, 1.55, 10, col=(.85, .85, .8))
    owen(F, 1500, YF, dict(face=-1, expr="shock" if q > 0 else "happy", la=DOWN, ra=DOWN))
    if q > 0: shake(F, 6, 1.5, 1.7)


@S("c12_n5", "Day")
def k15_day1(F):
    """the lid stuck in the wall; DAY 1 — for Mia"""
    c = F.set("kitchen", (1700, 700, 2.6))
    c.save(); c.translate(1900, 640); c.rotate(.5); c.new_path(); rrect(c, -20, -6, 40, 12, 4); fill(c, C("d8a020")); c.restore()
    for k in range(6): line(c, [(1900, 640), (1900 + 50 * math.cos(k), 640 + 50 * math.sin(k))], (0, 0, 0, .3), 3)
    c = F.screen(); day_hud(c, 1, fade_in(F.u, .1), y=300); tag(c, 60, 230, "MIA", "f2c94c", fade_in(F.u, .1), 44)


@S("c12_n6", "So")
def k16_outro(F):
    """Owen and Mia in the living room, Mia holding the jar lid; WHAT WOULD YOU DO ON DAY 1?"""
    c = F.set("living_room", (1150, 800, 1.35))
    owen(F, 1000, YF, dict(face=1, expr="worried", la=DOWN, ra=DOWN))
    r = F.ch(MIA, 1280, YF, dict(face=-1, expr="smug", la=DOWN, ra=(1.4, 1.4)))
    hp = r["hands"]["ra"]; c.new_path(); c.arc(hp[0], hp[1] - 10, 16, 0, 7); fill(c, C("d8a020"))
    c = F.screen(); big_word(c, W / 2, 200, "WHAT WOULD YOU DO ON DAY 1?", "ffd24a", pop(F, "c12_n6", "What"), 76, 0)


@S("c12_n6", "subscribe,")
def k17_hour(F):
    """PART 2: the counter spins by HOURS — Mia grins, Owen's jaw drops"""
    c = F.set("living_room", (1150, 820, 1.6))
    owen(F, 980, YF, dict(face=1, expr="shock", mouth="open", la=DOWN, ra=DOWN))
    F.ch(MIA, 1280, YF, dict(face=-1, expr="smug", la=HIPS, ra=HIPS))
    c = F.screen()
    n = min(24, int(max(0, F.u - lt(F, "c12_n6", "hour.")) * 8))
    tag(c, 60, 140, f"HOUR {n}", "f4f4f4", fade_in(F.u, lt(F, "c12_n6", "hour.")), 54)
    big_word(c, W / 2, 230, "PART 2: EVERY HOUR", "ff5a3a", pop(F, "c12_n6", "hour."), 90)
