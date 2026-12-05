"""shift c01 cold open: runaway bus on the hill → Finn the pigeon dives → cheetah → elephant stops the bus → fly → flash-forward → title.
Scene scale 136 px/m (people h≈230, kids ≈150, bus s=1 ≈ 3 m tall); animals scaled by SC."""
from kit import *

SC = .57                     # animal scale for the hill scene (136 px/m vs beasts' 240 px/m)
GX = 2080                    # girl's crossing point
KID = 150; ADULT = 232


def gy(x): return road_y(x) + 70          # lane feet line (middle of the asphalt band)


def drv(scared=1.):
    def d(c, x, y):
        draw_char(c, DRIVER, x - 10, y + 50, 200, dict(face=1, sit=1, expr="shock", mouth="open", la_to=(x + 55, y - 40), ra_to=(x + 70, y - 34),
                                                  bob=3 * math.sin(time_now[0] * 30) * scared), time_now[0])
    return d


time_now = [0.]


def girl(F_, x=GX, q=0., scared=0., h=KID):
    """the little girl + dog on the crossing; q = how far across (walks toward camera)"""
    y = gy(x) - 40 + 90 * q; p = walk_pose(q * 260, 1, h) if scared == 0 else dict(face=-1, expr="shock", la=(.6, 1.4), ra=(.6, 1.4))
    if scared == 0: p.update(face=0, expr="happy", ra=(.3, .3), la=(.2, .6))
    r = F_.ch(GIRL6, x, y, p, h)
    quad(F_.c, x + 80, y + 4, .55 * SC * 1.6, 1 if scared == 0 else -1, F_.t, 0, sp=DOG, eye=None)
    return r


def hill_bg_people(F_, x0=2150):
    for k in range(3):
        p = idle(F_, 70 + k, ("phone", "chat", "look")[k]); F_.ch(extra(70 + k, ADULT), x0 + k * 90, road_y(x0) - 50 + k * 4, p, ADULT)


# ================================================================ c01_n1 the bus flies down the hill
@shot(None, 0, 0.)
def a01_bus_hill(F):
    """hook frame 0: the bus is already flying down the slope, sparks, camera tracks"""
    time_now[0] = F.t
    xb = -150 + 250 * F.u
    c = F.set("hill_city", (xb + 260, road_y(xb) - 60, 1.0), (xb + 300, road_y(xb) - 60, 1.0), e=lambda q: q)
    bus_on_road(c, xb, F.t, 520, 1., sparks=1., driver=drv())
    speed_lines(c, xb - 900, xb + 900, road_y(xb) - 520, road_y(xb) + 100, F.t, f=1, a=.35)
    shake(F, 6)
    c = F.screen(); stamp(c, "NO BRAKES", fade_in(F.u, .4), "ff4a3a", y=1000 - 60)


@S("c01_n1", "brakes")
def a02_driver(F):
    """inside: the driver screams, hands locked on the wheel, the brake pedal goes all the way down — nothing"""
    time_now[0] = F.t
    c = F.dark((.12, .14, .18))
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("8cc4ea")); g.add_color_stop_rgb(1, *C("c8d4dc"))
    c.new_path(); rrect(c, 120, 80, 1680, 560, 30); c.set_source(g); c.fill()                      # windshield, road rushing
    for k in range(9):
        q = (F.u * 1.6 + k / 9) % 1; y = 380 + 300 * q * q; w_ = 20 + 280 * q
        c.new_path(); c.rectangle(W / 2 - w_ / 2 + 300 * (q - .5) * 0, y, w_, 8 + 16 * q); fill(c, C("f0e0a0"))
    for k in range(5):                                                          # buildings streaming past
        q = (F.u * 1.1 + k / 5) % 1; x = W / 2 + (q * q) * 1200 * (1 if k % 2 else -1); hh = 120 + 500 * q
        c.new_path(); c.rectangle(x - 60 - 200 * q, 380 - hh, 120 + 400 * q, hh); fill(c, mix(C("a8b8c8"), C("d8a888"), k / 5))
    c.new_path(); rrect(c, 120, 80, 1680, 560, 30); c.set_source_rgb(*C("2a2a30")); c.set_line_width(28); c.stroke()
    c.rectangle(0, 640, W, 440); fill(c, C("2a2e36"))                           # dashboard
    r = F.ch(DRIVER, 820, 1300, dict(face=0, expr="shock", mouth="open", la_to=(690, 905), ra_to=(970, 905), bob=6 * math.sin(F.t * 28)), 640)
    c.new_path(); ell(c, 830, 960, 180, 70); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(30); c.stroke()   # steering wheel (below the face)
    line(c, [(830, 960), (830, 1080)], C("1a1a1e"), 22)
    # brake pedal insert (right): pedal stamped flat
    c.new_path(); rrect(c, 1380, 700, 420, 330, 24); fill(c, C("15171c")); font(c, 30); text(c, "BRAKE", 1530, 750, C("ff4a3a"))
    st = abs(math.sin(F.u * 9)); c.save(); c.translate(1590, 900); c.rotate(-.5 + .45 * st)
    c.new_path(); rrect(c, -80, -24, 160, 48, 10); fill(c, C("8a8e96")); c.restore()
    c.new_path(); rrect(c, 1530, 830 + 40 * st, 140, 60, 20); fill(c, C("1e1e22"))                           # shoe stamping
    big_word(c, 1590, 1000, "NOTHING", "ff4a3a", fade_in(F.u, .6), size=46)
    shake(F, 9)


@S("c01_n1", "bottom")
def a03_girl(F):
    """down at the crossing: a little girl and her dog, she has no idea; the bus thunders far up the hill"""
    c = F.set("hill_city", (1850, gy(1900) - 160, 1.7), (1880, gy(1900) - 150, 1.85))
    lamp_post(c, 1560, road_y(1560) - 52, 680)
    hill_bg_people(F)
    girl(F, GX, clamp(F.u / 6) * .35)
    c = F.screen()
    ltag(c, 80, 200, "SHE DOESN'T SEE IT", "ffd24a", fade_in(F.u, .8))


# ================================================================ c01_n2 the pigeon on the lamp post is you
@S("c01_n2", "lamp")
def a04_pigeon(F):
    """push in on the lamp post: a pigeon, head bobbing"""
    c = F.set("hill_city", (1650, road_y(1560) - 690, 1.6), (1650, road_y(1560) - 700, 2.6))
    lamp_post(c, 1560, road_y(1560) - 52, 680)
    px, py = 1665, road_y(1560) - 52 - 680 - 26
    pigeon(c, px, py, .9, -1, F.t, eye="finn" if F.t > tw_("c01_n2", "you") - .2 else None)
    sx, sy = to_screen(c, px, py - 70)
    girl(F, GX, .4)
    c = F.screen()
    if F.t > tw_("c01_n2", "you"): you_tag(c, sx, sy, fade_in(F.t, tw_("c01_n2", "you")))


# ================================================================ c01_n3 dive → cheetah → pass the bus
@S("c01_n3", "dive")
def a05_dive(F):
    """wide: the pigeon swoops off the lamp, over the bus roof, and drops onto the road BEHIND the bus"""
    q = ease(clamp(F.u / max(F.D, .1)))
    xb = 820 + 120 * F.p
    p0, p1, p2, p3 = (1665, road_y(1560) - 760), (1300, road_y(1300) - 900), (500, road_y(500) - 700), (230, gy(230) - 20)
    x, y = bez(p0, p1, p2, p3, q); x2, y2 = bez(p0, p1, p2, p3, min(1, q + .02))
    c = F.set("hill_city", (1100, 620, 1.0), (900, 640, 1.05))
    lamp_post(c, 1560, road_y(1560) - 52, 680)
    bus_on_road(c, xb, F.t, 450, 1., sparks=1., driver=drv())
    ang = math.atan2(y2 - y, x2 - x)
    c.save(); c.translate(x, y); c.rotate(ang - math.pi); c.translate(-x, -y)                  # flying left: mirrored bird, nose along the path
    wing_bird(c, x, y, .5, -1, F.t, col="8a90a0", kind="pigeon", head_col="6a7a8a", beak="e8b060", tuck=clamp(q * 1.6 - .4), eye="finn"); c.restore()
    for k in range(8):
        qq = max(0, q - k * .03); tx, ty = bez(p0, p1, p2, p3, qq); c.new_path(); c.arc(tx, ty, 4, 0, 7); fill(c, LIME, .4 - k * .045)


@S("c01_n3", "wings")
def a06_morph_cheetah(F):
    """behind the bus: mid-air the wings stretch into legs — it lands as a cheetah and launches downhill"""
    x0 = 230; yl = gy(x0) + 100
    run = clamp((F.u - 1.0) / .4); x = x0 + 110 * max(0, F.u - 1.0)            # starts the chase, still behind the bus
    c = F.set("hill_city", (max(520, x + 250), gy(x) - 120, 1.6), (max(520, x + 250), gy(x) - 120, 1.6), e=lambda q_: q_)
    xb = 1000 + 140 * F.p; bus_on_road(c, xb, F.t, 450, 1., sparks=1., driver=drv())
    q = morph_q(F.u, .2, .8); yb = lerp(yl - 150, yl, clamp(F.u / 1.0))
    def chee(c_):
        yy = gy(x) + 100 if q >= 1 else yb
        c_.save(); c_.translate(x, yy); c_.rotate(road_ang(x)); c_.translate(-x, -yy)
        quad(c_, x, yy, SC, 1, F.t, run, dist=900 * max(0, F.u - 1), sp=CHEETAH); c_.restore()
    morph(c, q, x0, yb, 120,
          lambda c_: wing_bird(c_, x0, yb - 50, .32, 1, F.t, col="8a90a0", kind="pigeon", head_col="6a7a8a", beak="e8b060", tuck=.3),
          chee, t=F.t)
    if F.u > 1.0: dust_puff(c, x0, yl, F.t, F.t - F.u + 1.0, .6)
    c = F.screen()
    if F.u > .9: ltag(c, 80, 220, "CHEETAH", "c6ff4a", fade_in(F.u, .9))


def chee_lane(c, x, F_, run=1., f=1, dist=None):
    """cheetah in the NEAR lane (in front of the bus), body tilted to the slope"""
    y = gy(x) + 100
    c.save(); c.translate(x, y); c.rotate(f * road_ang(x) if f > 0 else -road_ang(x)); c.translate(-x, -y)
    quad(c, x, y, SC, f, F_.t, run, dist=dist if dist is not None else F_.u * 1500, sp=CHEETAH); c.restore()


@S("c01_n3", "seventy")
def a07_run(F):
    """the cheetah sprints DOWN the hill after the bus, closing the gap — 70 MPH"""
    x = 420 + 520 * F.p; xb = x + 900 - 380 * F.p
    c = F.set("hill_city", (x + 380, gy(x) - 150, 1.05), (x + 380, gy(x) - 150, 1.05), e=lambda q: q)
    bus_on_road(c, xb, F.t, 450, 1., sparks=1., driver=drv())
    chee_lane(c, x, F)
    speed_lines(c, x - 900, x + 300, gy(x) - 260, gy(x) + 90, F.t, f=1)
    c = F.screen(); speed_meter(c, 1700, 210, 70, "MPH", "", "c6ff4a", fade_in(F.u, .1))


@S("c01_n3", "pass")
def a08_pass(F):
    """the cheetah draws level with the wheels and overtakes the bus in the near lane"""
    q = F.p; xb = 980 + 140 * q; x = lerp(xb - 520, xb + 820, ease(q))
    c = F.set("hill_city", (xb + 150, road_y(xb) - 120, 1.0), (xb + 280, road_y(xb) - 100, 1.0), e=lambda q_: q_)
    bus_on_road(c, xb, F.t, 450, 1., sparks=1., driver=drv())
    chee_lane(c, x, F)
    speed_lines(c, xb - 900, xb + 900, road_y(xb) - 500, road_y(xb) + 120, F.t, f=1, a=.35)


# ================================================================ c01_n4 stop, turn, grow into an elephant
EX = 1720                     # where Finn plants himself (between the bus and the girl)


@S("c01_n4", "ten")
def a09_skid(F):
    """cheetah skids to a stop on the flat crossing, sparks of grit, turns to face the bus"""
    q = ease(clamp(F.u / 1.1)); x = lerp(1300, EX, q)
    c = F.set("hill_city", (1700, gy(1700) - 180, 1.45))
    lamp_post(c, 1560, road_y(1560) - 52, 680)
    girl(F, GX, .45, scared=clamp(F.u - 1.5))
    f = 1 if F.u < 1.2 else -1
    quad(c, x, gy(x), SC, f, F.t, 1 - q, dist=600 * q, sp=CHEETAH, pose=dict(rot=-.1 * (1 - q) if F.u < 1.2 else 0, front_a=.35 * (1 - q) if F.u < 1.2 else 0))
    if F.u < 1.3: dust_puff(c, x - 40, gy(x), F.t, F.t - F.u + .2, .5)
    c = F.screen(); ltag(c, 80, 220, "10 METERS", "ffd24a", fade_in(F.u, .2))


@S("c01_n4", "grow")
def a10_grow(F):
    """the cheetah swells — bigger, heavier — into a six-ton elephant; a weight counter rolls up"""
    c = F.set("hill_city", (1760, gy(EX) - 260, 1.35), (1760, gy(EX) - 300, 1.15))
    lamp_post(c, 1560, road_y(1560) - 52, 680)
    girl(F, GX + 90, .5, scared=1)
    q = morph_q(F.u, .15, 1.6)
    morph(c, q, EX, gy(EX), 420,
          lambda c_: quad(c_, EX, gy(EX), SC, -1, F.t, 0, sp=CHEETAH),
          lambda c_: quad(c_, EX, gy(EX), SC, -1, F.t, 0, sp=ELEPHANT), t=F.t)
    if q >= 1: dust_puff(c, EX, gy(EX), F.t, F.t - F.u + 1.75, 1.)
    c = F.screen()
    w_ = counter_val(F.u, .2, 1.8, 50, 6000)
    c.new_path(); rrect(c, 1340, 130, 480, 150, 24); c.set_source_rgba(.04, .05, .1, .75); c.fill()
    font(c, 30); text(c, "WEIGHT", 1380, 180, (.8, .85, .95)); font(c, 76); text(c, f"{w_} KG", 1380, 258, LIME)
    if F.t > tw_("c01_n4", "elephant"): big_word(c, 520, 260, "ELEPHANT", "c6ff4a", fade_in(F.t, tw_("c01_n4", "elephant")))


# ================================================================ c01_n5 the bus slams into him, slides, stops at her nose
def ele(c, x, F_, push=0.):
    quad(c, x, gy(x), SC, -1, F_.t, 0, sp=ELEPHANT, pose=dict(front_a=.22 * push, back_a=-.18 * push, head_kw=dict(trunk_up=.55 * push)))     # braced: front legs planted forward, hind legs pushing back


@S("c01_n5", "slams")
def a11_impact(F):
    """impact: white flash, the bus front crumples against the elephant's head, everyone shakes"""
    c = F.set("hill_city", (1500, gy(1500) - 260, 1.2))
    girl(F, GX + 120, .5, scared=1)
    xe = EX + 30 * ease(clamp(F.u / .4))
    xb = xe - 1000; bus_on_road(c, xb, F.t, 200, 1., sparks=1., crumple=ease(clamp(F.u / .3)), driver=drv())
    ele(c, xe, F, 1)                                                     # elephant in front: its raised trunk presses on the windscreen
    concrete_chunks(c, xe - 230, gy(xe) - 300, F.t, F.t - F.u, n=10)
    flash(F, F.t - F.u, .3); shake(F, 22, 0, .8)
    c = F.screen(); big_word(c, W / 2, 300, "BOOM", "ffd24a", fade_in(F.u, .02), size=150, scale=1 + .3 * (1 - clamp(F.u / .3)))


@S("c01_n5", "back,", 1)
def a12_slide(F):
    """low close: huge elephant feet ploughing backwards, sparks and asphalt crumbs — back, back, back"""
    sl = 240 * ease(F.p); xe = EX + 30 + sl
    c = F.set("hill_city", (xe - 250, gy(xe) - 170, 1.6), (xe - 250, gy(xe) - 170, 1.6), e=lambda q: q)
    bus_on_road(c, xe - 1000, F.t, 120 * (1 - F.p), 1., sparks=1 - F.p, crumple=1, driver=drv()); ele(c, xe, F, 1)
    for k in range(3):
        dust_puff(c, xe - 120 + k * 150, gy(xe), F.t, F.t - F.u + k * .5, .4)
    for k in range(int(30 * (1 - F.p))):
        r = random.Random(k + int(F.t * 20)); line(c, [(xe - 140 + r.uniform(-30, 30), gy(xe)), (xe - 220 - r.uniform(0, 200), gy(xe) - r.uniform(0, 60))], C("ffd24a"), 3)
    shake(F, 10 * (1 - F.p))
    c = F.screen()
    for k, w_ in enumerate(("BACK", "BACK", "BACK")):
        t0 = tw_("c01_n5", "back,", 1) + k * .45
        if F.t > t0: big_word(c, 380 + k * 560, 260 + k * 40, w_ + ("…" if k == 2 else ""), "ffffff", fade_in(F.t, t0), size=90)


@S("c01_n5", "stops,")
def a13_nose(F):
    """close: the elephant's back leg stops one step from the girl's nose; she stares up, dog hides behind her legs"""
    c = F.set("hill_city", (GX - 40, gy(GX) - 140, 2.7), (GX - 30, gy(GX) - 130, 2.9))
    xe = EX + 270; ele(c, xe, F, .2)
    r = F.ch(GIRL6, GX + 120, gy(GX + 120) - 10, dict(face=-1, expr="shock", la=(.3, 1.6), ra=(.2, .2), look=(-.5, -.8)), KID)
    quad(c, GX + 200, gy(GX + 200) - 6, .55 * SC * 1.6, -1, F.t, 0, sp=DOG, eye=None, pose=dict(dy=8))
    c = F.screen(); ltag(c, 80, 220, "ONE STEP", "ffd24a", fade_in(F.u, .3))


# ================================================================ c01_n6 fifty phones → fly → gone
@S("c01_n6", "fifty")
def a14_phones(F):
    """sidewalk crowd rushes in filming; the elephant turns its head to the phones"""
    c = F.set("hill_city", (1800, gy(1800) - 230, 1.3), (1830, gy(1800) - 240, 1.42))
    crowd_film(F, [2140 + k * 95 for k in range(3)], road_y(1500) - 52, h=ADULT, f=-1)
    bus_on_road(c, EX + 270 - 1000, F.t, 0, 1., crumple=1, driver=drv(.2))
    ele(c, EX + 270, F, 0)
    F.ch(GIRL6, GX + 170, gy(GX) - 10, dict(face=-1, expr="happy", la=WAVE, ra=DOWN), KID)
    crowd_film(F, [2080 + k * 90 for k in range(4)], road_y(2100) + 175, seed=9, h=ADULT, f=-1)
    c = F.screen(); counter = counter_val(F.u, 0, 1.6, 3, 50)
    ltag(c, 80, 220, f"{counter} PHONES", "ff5a5a", 1)


@S("c01_n6", "fly,")
def a15_fly(F):
    """the elephant shrinks to a fly in a green flash and zips off over the phones"""
    c = F.set("hill_city", (2000, gy(2000) - 320, 1.5))
    crowd_film(F, [1480 + k * 95 for k in range(10)], road_y(1500) - 52, h=ADULT, f=0, look=(1, -.6))
    q = morph_q(F.u, .1, .7); xe = EX + 270
    morph(c, q, xe, gy(xe), 420, lambda c_: ele(c_, xe, F, 0), lambda c_: fly_insect(c_, xe, gy(xe) - 200, 2.4, F.t), t=F.t)
    if q >= 1:
        k = F.u - .8; fx = xe + 900 * k + 40 * math.sin(k * 12); fy = gy(xe) - 200 - 300 * k + 60 * math.cos(k * 9)
        fly_insect(c, fx, fy, 2.4, F.t)
        for j in range(8): c.new_path(); c.arc(fx - j * 30 * (1 + k), fy + 12 * math.sin(k * 12 - j), 3, 0, 7); fill(c, LIME, .5 - j * .06)
    c = F.screen()
    if F.u > 1.0: big_word(c, W / 2, 300, "GONE.", "c6ff4a", fade_in(F.u, 1.0), size=120)


# ================================================================ c01_n7 flash-forward montage
@S("c01_n7", "save")
def a16_ff_condor(F):
    """flash-forward 1: a giant condor carries a family out of a burning building"""
    c = F.dark((.15, .06, .04))
    for k in range(6): c.rectangle(200 + k * 280, 300 - (k % 3) * 60, 240, 900); fill(c, mix(C("3a2a24"), C("5a3a2a"), k / 6))
    fire_line(c, 100, 1800, 1080, 380, F.t, a=.9)
    x = 600 + 500 * F.p; wing_bird(c, x, 420, 1.8, 1, F.t, col="1e1e22", kind="condor", span=1.4, talons=1)
    for k in range(3): draw_char(c, extra(80 + k, 180), x - 20 + k * 52, 790 + 6 * math.sin(F.t * 8 + k), 180, dict(face=0, expr="shock", la=(2.8, .2), ra=(2.8, .2)), F.t)
    c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(1, .6, .3, .08); c.fill()
    ltag(c, 80, 200, "HUNDREDS OF LIVES", "ffd24a", fade_in(F.u, .1))


@S("c01_n7", "friend")
def a17_ff_maya(F):
    """flash-forward 2: Maya at a lake shouting with a megaphone-cardboard sign; kids running behind her"""
    c = F.set("valley_lake", (1200, 760, 1.3), (1200, 760, 1.4))
    bob = 8 * math.sin(F.t * 7); c_ = F.c
    c_.new_path(); rrect(c_, 930, 560 + bob, 380, 220, 10); fill(c_, C("c8a070")); font(c_, 40); text(c_, "COME BACK!", 960, 685 + bob, C("2a2a2e"))
    F.ch(MAYA, 1120, 1120, dict(face=0, expr="determined", mouth="open", la_to=(990, 770 + bob), ra_to=(1250, 770 + bob)))
    c = F.screen(); ltag(c, 80, 200, "BEST FRIEND → HERO", "c6ff4a", fade_in(F.u, .1))


@S("c01_n7", "monster")
def a18_ff_fire(F):
    """flash-forward 3: a man made of fire roars over a burning forest"""
    c = F.dark((.08, .03, .02)); fire_line(c, -100, 2100, 1080, 300, F.t)
    fire_man(c, 960, 1000, 1.5 + .2 * F.p, F.t, 1.0)
    ltag(c, 80, 200, "ENEMY → MONSTER", "ff4a3a", fade_in(F.u, .1)); shake(F, 6)


@S("c01_n7", "erase")
def a19_ff_cloud(F):
    """flash-forward 4: a vast storm cloud drifting away; its lime eyes dim and go out"""
    c = F.dark((.2, .24, .3))
    storm_cloud(c, 960 + 140 * F.p, 420, 1700, F.t, 1., eye="finn" if F.p < .7 else None, rain=.4)
    c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .3 * F.p); c.fill()
    big_word(c, W / 2, 900, "FOREVER?", "ffffff", fade_in(F.u, .5), size=110)


# ================================================================ c01_n8 thirty days ago — can't win tag → title
@S("c01_n8", "thirty")
def a20_rewind_tag(F):
    """rewind → playground: tiny Finn chases kids at tag, trips flat on his face while they laugh"""
    c = F.set("playground", (1200, 760, 1.15), (1200, 770, 1.25))
    q = F.u
    for k in range(3):
        x = 900 + k * 260 + 500 * min(q, 2.2) / 2.2; F.ch(extra(90 + k), x, 1100 + k * 10, walk_pose(500 * q, 1, 340, run=True, expr="happy", mouth="open"))
    if q < 1.6:
        fx = 600 + 420 * q / 1.6; F.ch(FINN, fx, 1110, walk_pose(420 * q, 1, FINN.h, run=True, expr="determined"))
    else:
        k = clamp((q - 1.6) / .3); F.ch(FINN, 1020, 1110, dict(face=1, rot=(1.45 * ease(k), (1020, 1110)), expr="shock", la=(2.2, .2), ra=(2.2, .2)))
        if k >= 1: dust_puff(c, 1150, 1110, F.t, F.t - q + 1.9, .5)
    c = F.screen(); rewind_fx(c, F.t, 1 - clamp(F.u / .5)); stamp(c, "30 DAYS EARLIER", fade_in(F.u, .3), "c6ff4a")


@S("c01_n8", "how")
def a21_title(F):
    """title: slow push on fallen Finn looking up; title question slams in"""
    c = F.set("playground", (1100, 900, 1.6), (1100, 890, 1.75))
    F.ch(FINN, 1020, 1110, dict(face=1, rot=(1.45, (1020, 1110)), expr="sad", look=(.4, -.6), la=(2.2, .2), ra=(2.2, .2)))
    c = F.screen(); title_card(c, "WHAT IF YOU COULD", "SHAPESHIFT INTO ANYTHING?", fade_in(F.u, .3))
