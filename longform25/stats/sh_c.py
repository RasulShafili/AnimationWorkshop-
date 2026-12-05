"""stats c06–c09: talent scout (singer, bridge engineer), world tour (Brazil, Tokyo, desert, India, president, airport smuggler),
the cost (Zia forgotten, mirror: lonely) and Mom's HP 38 → hospital in time."""
from slib import *
from slib import _cup, _wrap_
from sh_b import ZIAI, sandwich, notebook
from fcast import TEACHER
from sets import hospital_bed

SINGER = Ch("SINGER", 362, "e8a03a", "c8802a", "3a5a4a", "3a2a20", "bun", "1e1410", kind="woman", extra={"skirt": "3a6a5a"})
BRIDGEMAN = Ch("BRIDGEMAN", 385, "7a6a5a", "5a4a3a", "3a3a44", "3a2a20", "short", "8a8a90", kind="man")
BRIDGEMAN_SUIT = Ch("BRIDGEMAN", 385, "2a3a5a", "1e2a44", "2a2e3a", "1a1a1e", "short", "8a8a90", kind="man", extra={"tie": "c83a3a", "cap": "f2c63a"})
GIRLBR = Ch("GIRLBR", 255, "f2c63a", "3a8a4a", "3a8a4a", "c8784a", "pigtails", "1e1410", sleeves="short", kind="girl", headk=1.25)
NOODLE = Ch("NOODLE", 300, "f2f2f2", "d8d8d8", "2a2e3a", "1a1a1e", "short", "1e1410", sleeves="short", kind="boy", headk=1.15)
FARMER = Ch("FARMER", 380, "e8dcc0", "c8bca0", "8a7a5a", "6a4a2a", "short", "e8e8e8", kind="man", extra={"cap": "e8e4d8"})
TEALADY = Ch("TEALADY", 330, "c83a6a", "a82a5a", "e8a03a", "6a4a2a", "bun", "d8d8d8", kind="woman", extra={"skirt": "e8a03a"})
PRES = Ch("PRES", 395, "2a2e3a", "1e222c", "2a2e3a", "1a1a1e", "short", "c8c8c8", kind="man", extra={"tie": "3a6ad8", "jacket": 1})
SMUG = Ch("SMUG", 390, "3a3a3a", "2a2a2a", "2a2a30", "1a1a1e", "short", "1e1410", kind="man", extra={"jacket": 1, "shades": 1})
GUARD = lambda i: Ch(f"GUARD{i}", 390, "2a3a6a", "1e2a50", "2a2e3a", "1a1a1e", "short", "1e1410", kind="man", extra={"cap": "2a3a6a"})
EXEC = lambda i: Ch(f"EXEC{i}", 385, "3a3e4e", "2a2e3a", "2a2e3a", "1a1a1e", ["short", "bun", "quiff"][i % 3], "3a2a20", kind="man" if i % 3 != 1 else "woman", extra={"tie": "8a2a3a"} if i % 3 != 1 else {})
DOCTOR2 = Ch("DOCTOR2", 388, "f4f6f8", "dde2e8", "3a5a8a", "f4f4f4", "short", "3a2416", kind="woman", extra={"cardigan": 1, "glasses": 1})


# ---------------------------------------------------------------- props
def broom(c, hand, ang, s=1.):
    x, y = hand; ex, ey = x + math.sin(ang) * 250 * s, y + math.cos(ang) * 250 * s
    line(c, [(x - math.sin(ang) * 50, y - math.cos(ang) * 50), (ex, ey)], C("a8804a"), 7 * s)
    c.save(); c.translate(ex, ey); c.rotate(-ang); c.new_path(); c.move_to(-30 * s, 0); c.line_to(30 * s, 0); c.line_to(45 * s, 50 * s); c.line_to(-45 * s, 50 * s); c.close_path(); fill(c, C("d8b860")); c.restore()


def mic_in(c, hand, s=1.):
    x, y = hand; line(c, [(x, y + 10), (x + 4, y - 50)], C("2a2a30"), 10 * s); c.new_path(); c.arc(x + 5, y - 62, 16 * s, 0, 7); fill(c, C("8a8e96"))


def laptop(c, x, y, s=1., scr=None, t=0.):
    """open laptop on a surface at y (bottom)"""
    c.new_path(); rrect(c, x - 110 * s, y - 14 * s, 220 * s, 14 * s, 4); fill(c, C("b8bcc4"))
    c.save(); c.translate(x - 100 * s, y - 14 * s); c.new_path(); rrect(c, 0, -150 * s, 200 * s, 150 * s, 8); fill(c, C("8a8e96"))
    c.rectangle(10 * s, -140 * s, 180 * s, 128 * s); fill(c, C("e8f0fa"))
    for k in range(5): line(c, [(22 * s, -120 * s + k * 22 * s), ((160 - (k * 37 % 60)) * s * min(1, t * .6 + .2), -120 * s + k * 22 * s)], (.4, .45, .6), 4 * s)
    c.restore()


def scooter(c, x, y, s=1., ang=0., f=1):
    """small motor scooter, (x, y) = point between the wheels on the ground; ang tilts it (lifted)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(f * s, s)
    for wx in (-110, 110): c.new_path(); c.arc(wx, -38, 38, 0, 7); fill(c, C("1a1a1e")); c.new_path(); c.arc(wx, -38, 16, 0, 7); fill(c, C("b8bcc4"))
    c.new_path(); c.move_to(-150, -60); c.curve_to(-140, -120, -40, -120, -10, -70); c.line_to(80, -70); c.line_to(110, -60); c.line_to(-150, -60); fill(c, C("3a8ad8"))
    c.new_path(); rrect(c, -130, -110, 110, 24, 10); fill(c, C("2a2a30"))
    line(c, [(80, -70), (120, -180)], C("3a8ad8"), 14); line(c, [(100, -185), (150, -185)], C("2a2a30"), 8)
    c.new_path(); c.arc(130, -150, 12, 0, 7); fill(c, C("fff2a0")); c.restore()


def big_check(c, x, y, amount="$5,000,000", s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); c.new_path(); rrect(c, -170, -70, 340, 140, 8); fill(c, C("f4fff4")); c.new_path(); rrect(c, -170, -70, 340, 140, 8)
    c.set_source_rgb(*C("3a8a4a")); c.set_line_width(5); c.stroke(); font(c, 18); text(c, "DESERT STAR LOTTERY", -150, -38, C("3a8a4a"))
    font(c, 44); text(c, amount, -tw(c, amount) / 2, 24, C("1a3a1a")); c.restore()


def suitcase(c, x, y, s=1., opn=0., t=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_path(); rrect(c, -90, -120, 180, 120, 10); fill(c, C("3a3a44")); c.rectangle(-90, -66, 180, 8); fill(c, C("2a2a30"))
    c.new_path(); rrect(c, -30, -140, 60, 24, 8); c.set_source_rgb(*C("2a2a30")); c.set_line_width(7); c.stroke()
    if opn > 0:
        c.new_path(); rrect(c, -90, -120 - 120 * opn, 180, 120 * opn, 10); fill(c, C("4a4a54"))
        for k in range(5): c.new_path(); c.move_to(-70 + k * 30, -40); c.line_to(-40 + k * 30, -40); c.line_to(-46 + k * 30, -60); c.line_to(-64 + k * 30, -60); c.close_path(); fill(c, C("f2c63a"))
        glow(c, 0, -60, 160, "ffd24a", .4 * opn)
    c.restore()


def heart_scan(c, x, y, w, h, t, blocked=1.):
    """medical screen: a heart with arteries, one artery blocked (red ring), ECG line"""
    c.new_path(); rrect(c, x, y, w, h, 14); fill(c, C("0e1820"))
    cx, cy = x + w * .38, y + h * .5; R = h * .28
    c.new_path(); c.move_to(cx, cy + R); c.curve_to(cx - R * 1.6, cy - R * .2, cx - R * .6, cy - R * 1.3, cx, cy - R * .4); c.curve_to(cx + R * .6, cy - R * 1.3, cx + R * 1.6, cy - R * .2, cx, cy + R)
    fill(c, C("e85a6a", .85))
    for k, (dx, dy) in enumerate(((-.5, -.2), (.3, -.5), (.6, .1))):
        line(c, [(cx + dx * R, cy + dy * R), (cx + dx * R * 1.6, cy + dy * R * 1.8)], C("ff8a8a"), 6)
    bx, by = cx + .3 * R * 1.3, cy - .5 * R * 1.4
    c.new_path(); c.arc(bx, by, 26 + 6 * math.sin(t * 6), 0, 7); c.set_source_rgba(1, .9, .2, blocked); c.set_line_width(5); c.stroke()
    font(c, 22); text(c, "BLOCKED 90%", bx + 36, by - 10, C("ffd24a", blocked))
    pts = [(x + w * .62 + k * 6, y + h * .6 - (50 if (k + int(t * 20)) % 18 == 6 else 0) + (20 if (k + int(t * 20)) % 18 == 7 else 0)) for k in range(int(w * .34 / 6))]
    line(c, pts, C("5aff8a"), 3)


def robot(c, x, yf, s=1., t=0., ribbon=False):
    """Zia's robot B0-T: box body, screen face, servo arms waving, wheels"""
    c.save(); c.translate(x, yf); c.scale(s, s)
    for wx in (-30, 30): c.new_path(); c.arc(wx, -18, 18, 0, 7); fill(c, C("2a2a30"))
    c.new_path(); rrect(c, -55, -150, 110, 120, 12); fill(c, C("c8ccd4")); c.new_path(); rrect(c, -30, -120, 60, 50, 6); fill(c, C("3a8a4a"))
    line(c, [(0, -150), (0, -170)], C("8a8e96"), 6)
    c.new_path(); rrect(c, -45, -250, 90, 80, 14); fill(c, C("e8ecf0")); c.new_path(); rrect(c, -36, -240, 72, 58, 8); fill(c, C("1a2a3a"))
    for sd in (-1, 1): c.new_path(); c.arc(sd * 16, -216, 7, 0, 7); fill(c, C("7ad8ff"))
    c.new_path(); c.arc(0, -198, 10, .3, math.pi - .3); c.set_source_rgb(*C("7ad8ff")); c.set_line_width(3); c.stroke()
    a = .6 * math.sin(t * 4)
    for sd in (-1, 1): line(c, [(sd * 55, -130), (sd * 95, -150 + sd * 30 * a), (sd * 110, -190 + sd * 40 * a)], C("8a8e96"), 10)
    line(c, [(0, -250), (0, -275)], C("8a8e96"), 4); c.new_path(); c.arc(0, -280, 7, 0, 7); fill(c, C("ff5a5a"))
    if ribbon:
        c.new_path(); c.arc(40, -110, 22, 0, 7); fill(c, C("3a6ad8")); font(c, 14); text(c, "1ST", 28, -105, (1, 1, 1))
        line(c, [(32, -90), (26, -60)], C("3a6ad8"), 8); line(c, [(48, -90), (54, -60)], C("3a6ad8"), 8)
    c.restore()


def counter_insert(F_, title, v0, v1, label, col="ff3a5a", t1=None):
    """full-frame phone insert: a video / channel page with a fast counter"""
    c = F_.dark((.04, .04, .07)); t1 = t1 or F_.D * .8
    def scr(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("15151c"))
        c_.rectangle(x, y + 120, w, 260); fill(c_, C("2a3a5a")); glow(c_, x + w / 2, y + 250, 160, "ffd24a", .3)
        c_.new_path(); c_.move_to(x + w / 2 - 30, y + 210); c_.line_to(x + w / 2 + 40, y + 250); c_.line_to(x + w / 2 - 30, y + 290); c_.close_path(); fill(c_, (1, 1, 1, .9))
        font(c_, 26); text(c_, title, x + 24, y + 430, (1, 1, 1))
        v = counter_val(F_.u, 0, t1, v0, v1); font(c_, 54); text(c_, v, x + 24, y + 520, C(col)); font(c_, 24); text(c_, label, x + 24, y + 560, (.8, .8, .9))
        for k in range(6):
            ph = (F_.u * 1.3 + k / 6) % 1; hx = x + w - 60 + 12 * math.sin(k + F_.u * 3); hy = y + h - 120 - ph * 380
            hearts(c_, hx, hy, F_.t, 1, .8, seed=k)
    phone_screen(c, F_.t, scr); return c


def flight_map(F_, frm, to, label):
    """insert: world map, dashed route grows, plane icon travels"""
    c = F_.dark((.06, .1, .16)); r = random.Random(3)
    blobs = [(330, 380, 260, 150), (520, 650, 120, 200), (980, 360, 180, 120), (1060, 600, 150, 220), (1420, 400, 330, 180), (1640, 700, 120, 80)]
    for (x, y, rx, ry) in blobs: c.new_path(); ell(c, x, y, rx, ry); fill(c, C("2a5a4a"))
    q = ramp(F_.u, .2, F_.D * .85)
    p0, p2 = frm, to; p1 = ((p0[0] + p2[0]) / 2, min(p0[1], p2[1]) - 220)
    pts = [(lerp(lerp(p0[0], p1[0], u), lerp(p1[0], p2[0], u), u), lerp(lerp(p0[1], p1[1], u), lerp(p1[1], p2[1], u), u)) for u in [k / 40 * q for k in range(41)]]
    c.save(); c.set_dash([16, 12]); line(c, pts, C("ffd24a"), 5); c.restore()
    for p in (p0, p2): c.new_path(); c.arc(*p, 12, 0, 7); fill(c, C("ff5a5a"))
    px, py = pts[-1]; a = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0]) if q > .01 else 0
    c.save(); c.translate(px, py); c.rotate(a); c.new_path(); c.move_to(30, 0); c.line_to(-20, -8); c.line_to(-30, 0); c.line_to(-20, 8); c.close_path(); fill(c, (1, 1, 1))
    c.new_path(); c.move_to(0, 0); c.line_to(-12, -28); c.line_to(-4, -28); c.line_to(10, 0); c.line_to(-4, 28); c.line_to(-12, 28); c.close_path(); fill(c, (1, 1, 1)); c.restore()
    tag(c, W / 2, 140, label, "ffd24a", fade_in(F_.u, .1), 44)


# ================================================================ c06 talent scout
@S("c06_n1")
def f01_city(F):
    """city street: Jay watches passers-by; tiny talent tags pop over them"""
    c = F.set("city_street", (lerp(1000, 1300, F.p), 800, 1.3))
    tal = ["CHESS 94", "DRAWING 97", "COOKING 91", "DANCE 96", "MATH 98", "JOKES 99"]
    for k in range(6):
        f = 1 if k % 2 else -1; x = 300 + k * 360 + f * 160 * F.u
        r = F.ch(extra(200 + k, 345), x, 1066 + (k % 2) * 30, walk_pose(160 * F.u + k * 30, f, 345))
        if F.u > .3 + k * .15: tag(c, r["head"][0], r["top"] - 40, tal[k], "ffd24a", fade_in(F.u, .3 + k * .15), 24)
    rj = F.ch(JAY, 1200, 1112, dict(face=0, expr="happy", la=(.3, .4), ra=(.3, .4), look=(math.sin(F.t * .9), -.3)))
    eye_glow(F, rj, 1)


@S("c06_n1", "even")
def f02_painter(F):
    c = F.set("city_street", (1300, 760, 1.8))
    r = F.ch(extra(210, 360), 1300, 1080, dict(face=-1, expr="tired", ra=(.3, .4), la=(.6 + .1 * math.sin(F.t * 2), 1.2), hold={"la": lambda c_, hp, a_: _cup(c_, hp)}))
    hud_on(F, r, info("Lena", 38, 80, 40, 104, 30, "Has never painted. Painting talent: 99."), s=.85, rows=6, pop=clamp((F.u - .2) / .3))


@S("c06_n2")
def f03_sweeper(F):
    c = F.set("city_street", (1250, 800, 1.5))
    sw = math.sin(F.t * 3.5)
    r = F.ch(SINGER, 1250, 1080, dict(face=-1, expr="happy", la_to=(1190 + 40 * sw, 1080 - 220), ra_to=(1215 + 40 * sw, 1080 - 160), mouth="small" if int(F.t * 3) % 2 else None))
    broom(c, r["hands"]["ra"], -.45 + .3 * sw)
    notes(c, r["head"][0] - 40, r["head"][1] - 60, F.t, 4)
    d = info("Maria", 44, 85, 35, 101, 50, singing=99)
    hud_on(F, r, d, s=.85, rows=6 if F.t >= tw_("c06_n2", "singing") else 2)


@S("c06_n2", "film")
def f04_film(F):
    """Jay films her singing on a bench with his phone (REC); passers-by stop"""
    c = F.set("park", (1250, 840, 1.45))
    c.rectangle(1150, YF - 80, 260, 16); fill(c, C("8a5a3a")); c.rectangle(1150, YF - 120, 260, 14); fill(c, C("8a5a3a"))
    for lx in (1165, 1385): c.rectangle(lx, YF - 64, 12, 64); fill(c, C("3a3a44"))
    r = sit_side(F, SINGER, 1280, YF, -1, chair=False, p=dict(expr="happy", mouth="open" if int(F.t * 4) % 2 else "small", la=(.6, 1.2), ra=(1.2 + .2 * math.sin(F.t * 2), 1.0)))
    notes(c, r["head"][0] - 60, r["head"][1] - 80, F.t, 6)
    F.ch(JAY, 900, YF, dict(face=1, expr="happy", ra_to=(990, YF - 240), la_to=(980, YF - 230), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))
    crowd_row(F, [1600, 1750], YF, seed=21, faces=[-1, -1], expr="happy", phones=.5)


@S("c06_n2", "ten")
def f05_views(F):
    counter_insert(F, "Street cleaner sings like an angel", 0, 10000000, "views · 2 days")


@S("c06_n2", "week")
def f06_stage(F):
    c = F.set("stage", (1200, 780, 1.3), (1200, 760, 1.38))
    for k in range(3): glow(c, 700 + k * 500, 300, 380, ["ff6aa8", "6ad8ff", "ffd24a"][k], .25 + .1 * math.sin(F.t * 3 + k))
    r = F.ch(SINGER, 1200, 1000, dict(face=0, expr="happy", mouth="open", ra_to=(1230, 1000 - 300), la=(1.8 + .3 * math.sin(F.t * 2), .4)))
    mic_in(c, r["hands"]["ra"])
    notes(c, 1200, 600, F.t, 8, spread=300)
    crowd_row(F, [300, 480, 660, 1740, 1920, 2100], 1250, seed=22, faces=[1, 1, 1, -1, -1, -1], expr="happy", cheer=1)


@S("c06_n3")
def f07_station(F):
    """the man asleep on a station bench (feet on the floor), his panel IQ 156"""
    c = F.set("subway", (1300, 820, 1.55))
    c.rectangle(1060, 1000, 450, 18); fill(c, C("c86a3a")); c.rectangle(1060, 966, 450, 14); fill(c, C("c86a3a"))
    for lx in (1075, 1490): c.rectangle(lx, 1018, 14, 82); fill(c, C("3a3e46"))
    lying_head_right(F, BRIDGEMAN, 1460, 990, dict(expr="tired", blink=1), h=385)
    hud(c, 1330, 820, info("Victor", 58, 61, 30, 156, 20, "Used to design bridges."), s=.85, t=F.t, rows=6 if F.t >= tw_("c06_n3", "secret") else 4)
    for k in range(2):
        x = 500 + 800 * F.p + k * 150; F.ch(extra(220 + k, 345), x, 1130, walk_pose(800 * F.p, 1, 345))


@S("c06_n3", "help")
def f08_email(F):
    """Jay and Victor on the bench with a laptop; the email types itself"""
    c = F.set("subway", (1300, 840, 1.7))
    c.rectangle(1080, 1000, 460, 18); fill(c, C("c86a3a"))
    for lx in (1095, 1520): c.rectangle(lx, 1018, 14, 82); fill(c, C("3a3e46"))
    sit_side(F, BRIDGEMAN, 1180, 1100, 1, chair=False, h=385, p=dict(expr="happy", la_to=(1290, 960 + 4 * math.sin(F.t * 12)), ra_to=(1320, 960 + 4 * math.cos(F.t * 13)), look=(1, .5)))
    laptop(c, 1330, 975, .9, t=F.u)
    sit_side(F, JAY, 1460, 1100, -1, chair=False, p=dict(expr="happy", la=(.3, .4), ra_to=(1400, 940), look=(-1, .5)))
    c = F.screen(); c.new_path(); rrect(c, 1240, 120, 620, 260, 16); fill(c, (1, 1, 1, .95))
    font(c, 24); text(c, "To: City Bridge Department", 1270, 170, (.3, .3, .4))
    msg = "Dear Sir, I designed the Harbor Bridge in 2009. I am ready to work again."
    n = int(len(msg) * ramp(F.u, .3, F.D * .9)); font(c, 22)
    for k, ln in enumerate(_wrap_(c, msg[:n], 560)): text(c, ln, 1270, 220 + k * 34, (.1, .1, .15))


@S("c06_n3", "gets")
def f09_job(F):
    """Victor in a suit + hard hat at a building site, blueprint, shakes Jay's hand (hands meet)"""
    c = F.set("city_street", (1250, 800, 1.55))
    mx = 1250; my = YF - 40 - 180
    F.ch(BRIDGEMAN_SUIT, 1360, 1080, dict(face=-1, expr="happy", la_to=(mx + 8, 1080 - 190 + 6 * math.sin(F.t * 8)), ra=(.4, 1.6), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 50, hp[1] - 20, 100, 30, 6), fill(c_, C("4a7ad8")))}), 385)
    F.ch(JAY, 1150, 1080, dict(face=1, expr="happy", ra_to=(mx - 8, 1080 - 190 + 6 * math.sin(F.t * 8)), la=DOWN))
    hud(c, 1360, 1080 - 385 - 30, info("Victor", 58, 95, 30, 156, 70), s=.8, t=F.t, rows=2)


@S("c06_n4")
def f10_subs(F):
    counter_insert(F, "JAY · TALENT SCOUT", 1200, 2400000, "subscribers", col="ffd24a")


@S("c06_n4", "line")
def f11_queue(F):
    """a long line of people with umbrellas in the rain outside Jay's house"""
    c = F.set("street_rain", (1250, 800, 1.2), (1300, 800, 1.25))
    house_front(c, 1900, 1060, lit=.2, col="6a5a7a", night=False)
    for k in range(10):
        x = 150 + k * 165; r = F.ch(extra(230 + k, 340), x, SW + (k % 2) * 12, dict(face=1, expr=["neutral", "happy", "worried"][k % 3], ra_to=(x + 20, SW - 240), la=DOWN, bob=2 * math.sin(F.t * 2 + k)))
        hp = r["hands"]["ra"]; line(c, [hp, (hp[0], hp[1] - 130)], C("2a2a30"), 4)
        c.new_path(); c.arc(hp[0], hp[1] - 120, 90, math.pi, 0); fill(c, C(["e84a3a", "3a6ad8", "f2c63a", "6ac84a", "a06ad0"][k % 5]))
    c = F.screen(); rain_fx(c, F.t, 260)


@S("c06_n4", "what")
def f12_ask(F):
    c = F.set("street_rain", cu(1100, SW, 2.3), cu(1100, SW, 2.4))
    r = F.ch(extra(235, 340), 1100, SW, dict(face=0, expr="worried", la_to=(1075, SW - 190), ra_to=(1125, SW - 192)))
    c = F.screen(); rain_fx(c, F.t, 200); big_word(c, W / 2, 210, "WHAT AM I GOOD AT?", "ffd24a", fade_in(F.u, .1), 96)


@S("c06_news1")
def f13_news(F):
    def cast(c_):
        draw_char(c_, JAY, 1200, 1112, 350, dict(face=0, expr="happy", la=(.3, .4), ra=(.6 + .2 * math.sin(F.t * 3), 1.0)), F.t)
    news(F, "city_street", cast, "THE BOY WHO SEES TALENT", "13-year-old Jay has changed 100+ lives", cam=(1200, 860, 1.8))


@S("c06_jay5")
def f14_door(F):
    c = F.set("street_rain", (1900, 820, 1.8))
    house_front(c, 1900, 1060, lit=.2, col="6a5a7a", night=False)
    F.ch(JAY, 1900, 1060, dict(face=-1, expr="happy", la=(1.4 + .15 * math.sin(F.t * 4), .8), ra=DOWN, look=(-1, 0)))
    for k in range(3): F.ch(extra(240 + k, 340), 1500 - k * 160, SW + 10, dict(face=1, expr="happy", la=DOWN, ra=DOWN))
    c = F.screen(); rain_fx(c, F.t, 200)


# ================================================================ c07 world
@S("c07_n1")
def g01_flight(F):
    flight_map(F, (420, 380), (560, 680), "CITY → BRAZIL")


@S("c07_n1", "tiny")
def g02_village(F):
    """a 9-year-old girl dribbling barefoot past two bigger boys, dust; panel SPEED 98"""
    c = F.set("village", (lerp(900, 1400, F.p), 820, 1.45))
    x = 700 + 700 * F.p; bx = x + 70 + 20 * math.sin(F.t * 10)
    r = F.ch(GIRLBR, x, YF, walk_pose(700 * F.p, 1, 255, run=True, expr="determined"), 255)
    football(c, bx, YF - 20, 20, F.t * 12)
    for k, ox in enumerate((350, 520)):
        F.ch(extra(250 + k, 330), x - ox + 100 * k, YF - 6, walk_pose(600 * F.p, 1, 330, run=True, expr="shock"))
    for k in range(6): c.new_path(); c.arc(x - 60 - k * 30, YF - 10 - k * 4, 14 + k * 4, 0, 7); fill(c, (.8, .55, .35, .3 - k * .04))
    hud(c, r["head"][0], r["top"] - 6, info("Ana", 9, 100, 30, 99, 60, speed=98), s=.8, t=F.t, rows=6)


@S("c07_n1", "barefoot")
def g03_feet(F):
    c = F.set("village", (1200, 1010, 2.6), (1300, 1010, 2.7))
    x = 1100 + 300 * F.p
    F.ch(GIRLBR, x, YF, walk_pose(300 * F.p + 40, 1, 255, run=True), 255)
    football(c, x + 60 + 15 * math.sin(F.t * 10), YF - 20, 20, F.t * 12)
    c = F.screen(); tag(c, 1500, 180, "NO SHOES · SPEED 98", "ffd24a", fade_in(F.u, .2), 40)


@S("c07_n2")
def g04_noodle(F):
    c = F.set("noodle_shop", (1200, 860, 1.5))
    c.new_path(); rrect(c, 1250, YF - 130, 500, 20, 4); fill(c, C("c8a070")); c.rectangle(1270, YF - 110, 18, 110); fill(c, C("6a4a2a")); c.rectangle(1712, YF - 110, 18, 110); fill(c, C("6a4a2a"))
    sw = math.sin(F.t * 4)
    r = F.ch(NOODLE, 1150, YF, dict(face=1, expr="happy", ra_to=(1330 + 60 * sw, YF - 140), la=(.3, .4)), 300)
    c.new_path(); rrect(c, r["hands"]["ra"][0] - 20, r["hands"]["ra"][1] - 6, 40, 14, 4); fill(c, C("e8e8f0"))
    for k in range(3): c.new_path(); ell(c, 1480 + k * 90, YF - 140, 34, 10); fill(c, C("f4f4f4"))
    orders = ["TABLE 4: 2 RAMEN, 1 TEA", "TABLE 9: MISO, NO ONIONS", "TABLE 2: 3 GYOZA, SPICY"]
    for k, o in enumerate(orders):
        if F.u > .5 + k * .4: tag(c, 1550, 470 + k * 60, o, "7ad8ff", fade_in(F.u, .5 + k * .4), 22)
    hud(c, r["head"][0], r["top"] - 6, info("Ren", 12, 95, 20, 120, 40, memory=100), s=.75, t=F.t, rows=6)


@S("c07_n2", "desert")
def g05_farmer(F):
    c = F.set("desert", (1100, 830, 1.45))
    r = F.ch(FARMER, 1100, YF, dict(face=1, expr="neutral", ra_to=(1180, YF - 230), la=(.3, .4), look=(1, .2)))
    c.new_path(); rrect(c, r["hands"]["ra"][0] - 6, r["hands"]["ra"][1] - 40, 70, 40, 4); fill(c, C("f4f0e0")); font(c, 10); text(c, "LOTTO", r["hands"]["ra"][0] + 6, r["hands"]["ra"][1] - 16, C("c83a3a"))
    hud(c, r["head"][0], r["top"] - 6, info("Omar", 61, 80, 55, 98, 100), s=.8, t=F.t, rows=5, pop=clamp((F.u - .2) / .3))


@S("c07_n2", "really")
def g06_win(F):
    c = F.set("desert", (1150, 820, 1.5))
    j = abs(math.sin(F.t * 5))
    r = F.ch(FARMER, 1150, YF, dict(face=0, expr="happy", mouth="open", la_to=(1000, YF - 380 - 60 * j), ra_to=(1300, YF - 380 - 60 * j), bob=-80 * j))
    big_check(c, 1150, YF - 380 - 60 * j - 80 * j - 30, s=1.0)
    for k in range(40):
        rr = random.Random(k); ph = (F.u * .6 + rr.random()) % 1; c.rectangle(rr.uniform(500, 1800), 300 + ph * 800, 12, 7); fill(c, C(["ffd24a", "ff5a8a", "7ad8ff", "8aff7a"][k % 4]))


@S("c07_n2b")
def g07_tea(F):
    c = F.set("india_street", (1450, 820, 1.55))
    c.new_path(); rrect(c, 1450, YF - 150, 300, 150, 6); fill(c, C("8a5a3a")); c.rectangle(1450, YF - 160, 300, 14); fill(c, C("c8a070"))
    pour = math.sin(F.t * 2) * .5 + .5
    r = F.ch(TEALADY, 1350, YF, dict(face=1, expr="happy", ra_to=(1470, YF - 300 - 40 * pour), la_to=(1460, YF - 175)), 330)
    hp = r["hands"]["ra"]; c.new_path(); rrect(c, hp[0] - 20, hp[1] - 10, 50, 40, 8); fill(c, C("b8bcc4"))
    line(c, [(hp[0] + 20, hp[1] + 20), (1462, YF - 180)], C("c8803a", .9), 5)
    c.new_path(); rrect(c, 1450, YF - 200, 26, 30, 4); fill(c, (1, 1, 1, .8))
    hud(c, r["head"][0], r["top"] - 6, info("Priya", 71, 88, 95, 104, 50), s=.8, t=F.t, rows=6 if F.t >= tw_("c07_n2b", "strength") else 2)


@S("c07_n2b", "motorbike")
def g08_lift(F):
    """a scooter has fallen on a boy's legs; she lifts it off with both hands above her head"""
    c = F.set("india_street", (1250, 840, 1.5))
    lift = ramp(F.u, F.D * .3, F.D * .7)
    F.ch(extra(260, 300), 1150, YF, dict(face=1, floor=1, expr="shock" if lift < 1 else "happy", la=(2.0, .5), ra=(1.4, .4)), 300)
    sx, sy = 1330, YF - 260 * lift
    r = F.ch(TEALADY, 1330, YF, dict(face=-1, expr="determined", la_to=(sx - 90, sy - 120 - 160 * lift), ra_to=(sx + 70, sy - 120 - 160 * lift)), 330)
    scooter(c, sx, YF - 40 * (1 - lift) - (330 * .9) * lift, .85, -.2 * (1 - lift), -1)
    for k in range(5): F.ch(extra(265 + k, 340), 400 + k * 140 if k < 3 else 1700 + (k - 3) * 150, YF - 10, dict(face=1 if k < 3 else -1, expr="shock", la=(2.6, .5) if k % 2 else DOWN, ra=DOWN))
    if lift > .9: big_word(F.screen(), W / 2, 200, "LIKE PAPER", "ffd24a", fade_in(F.u, F.D * .7), 100)


@S("c07_n3")
def g09_president(F):
    c = F.set("mayor_office", (1200, 820, 1.45))
    mx, my = 1200, YF - 190
    F.ch(PRES, 1320, YF, dict(face=-1, expr="happy", la_to=(mx + 10, my + 6 * math.sin(F.t * 7)), ra=DOWN), 395)
    F.ch(JAY, 1090, YF, dict(face=1, expr="happy", ra_to=(mx - 10, my + 6 * math.sin(F.t * 7)), la=DOWN))
    for k in range(6):
        r_ = random.Random(k + int(F.t * 4)); x = 300 + k * 350; F.ch(extra(270 + k, 340), x if abs(x - 1200) > 300 else x + 600, 1200, dict(face=0, ra=(1.2, 1.0), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2)}), alpha=1)
        if r_.random() < .3: glow(c, x, 900, 120, "ffffff", .7)


@S("c07_n3", "companies")
def g10_offer(F):
    c = F.set("mayor_office", (1200, 860, 1.5))
    ty = table_top_y(YF); table_between(F, 950, 1600, YF)
    for k, x in enumerate((1450, 1650)): sit_side(F, EXEC(k), x, YF, -1, p=dict(expr="happy", la_to=(1500 - k * 0, ty)))
    sit_side(F, JAY, 820, YF, 1, p=dict(expr="shock", la_to=(960, ty), ra_to=(990, ty)))
    cx = lerp(1420, 1060, ramp(F.u, .2, 1.2)); c.new_path(); rrect(c, cx - 90, ty - 10, 180, 10, 2); fill(c, C("f4fff4"))
    c = F.screen(); tag(c, 1200, 160, "$1,000,000 / YEAR", "8aff7a", fade_in(F.u, .6), 46)


@S("c07_n3", "airports")
def g11_airport(F):
    c = F.set("airport", (1200, 860, 1.3), (1250, 860, 1.36))
    rj = F.ch(JAY, 1150, YF, dict(face=1, expr="neutral", look=(1, 0), la=DOWN, ra=DOWN))
    eye_glow(F, rj, 1, f=1)
    ppl = []
    for k in range(5):
        x = 1350 + k * 220 - 300 * F.u; ppl.append((280 + k, x, YF + 6, walk_pose(300 * F.u + k * 40, -1, 340)))
    crowd_people(F, ppl, hud_s=.8)
    for k, x in enumerate((1000, 1300)): F.ch(GUARD(k), x, YF - 10, dict(face=1, expr="neutral", la=DOWN, ra=DOWN))


@S("c07_n4")
def g12_smuggler(F):
    c = F.set("airport", (1300, 820, 1.5))
    x = 1700 - 300 * F.p
    r = F.ch(SMUG, x, YF, walk_pose(300 * F.p, -1, 390, ra_to=(x + 10, YF - 150)))
    suitcase(c, x + 20, YF - 20, .8)
    line(c, [r["hands"]["ra"], (x + 20, YF - 20 - 120 * .8 - 10)], C("2a2a30"), 4)
    F.ch(JAY, 1000, YF, dict(face=1, expr="angry", look=(1, -.5), ra=(1.55, .1), la=DOWN))
    d = info("Mr. X", 40, 90, 70, 110, 10, "There's something in the suitcase that shouldn't be there.", danger=70)
    hud_on(F, r, d, s=.8, rows=6, red=.6 + .4 * math.sin(F.t * 6) ** 2)


@S("c07_n4", "security")
def g13_open(F):
    c = F.set("airport", (1250, 850, 1.55))
    ty = table_top_y(YF, 380); table_between(F, 1080, 1420, YF, 380, col="9aa0aa")
    suitcase(c, 1250, ty, .9, opn=ramp(F.u, .2, .8), t=F.t)
    F.ch(GUARD(0), 1020, YF, dict(face=1, expr="angry", ra_to=(1160, ty - 60), la=DOWN))
    F.ch(SMUG, 1560, YF, dict(face=-1, expr="shock", noshades=1, la=(2.6, .5), ra=(2.5, .5)))
    F.ch(GUARD(1), 1700, YF, dict(face=-1, expr="neutral", la_to=(1590, YF - 300), ra=DOWN))
    c = F.screen(); tag(c, 1250, 160, "STOLEN GOLD · FOUND IN 10 SECONDS", "ffd24a", fade_in(F.u, .6), 38)


# ================================================================ c08 cost
@S("c08_n1")
def h01_msgs(F):
    phone_chat(F, [(.0, "Jay? Are you there?", False), (.3, "Science fair is on Friday!!", False), (.6, "You said you'd come...", False),
                   (.9, "Ok.", False), (1.2, "Seen 5 weeks ago", False)], top="Zia 🔒" if False else "Zia")
    c = F.screen(); tag(c, 1550, 200, "5 WEEKS · NO REPLY", "ff5a5a", fade_in(F.u, 1.0), 38)


@S("c08_n1", "zia's")
def h02_alone(F):
    """Zia alone at the science fair table, fixing her robot; the chair next to her empty"""
    c = F.set("gym_empty", (1250, 860, 1.5))
    ty = table_top_y(YF); table_between(F, 1100, 1500, YF, col="e8e4da")
    robot(c, 1300, ty, .6, F.t)
    sit_side(F, ZIA, 1000, YF, 1, p=dict(expr="sad", la_to=(1200, ty - 30), ra_to=(1240 + 10 * math.sin(F.t * 3), ty - 50), look=(1, .3)))
    chair_side(c, 1650, YF, -1, seat=.2 * 350)
    font(c, 22); c.new_path(); rrect(c, 1560, ty - 100, 160, 50, 6); fill(c, (1, 1, 1)); text(c, "JAY (helper)", 1572, ty - 66, (.3, .3, .4))


@S("c08_n2")
def h03_home(F):
    c = F.set("street", (1250, 820, 1.45))
    rj, x = walker(F, JAY, 800, 1080, SW, t1=F.D * .5, expr="happy", ra_to=None) if False else (None, 0)
    q = clamp(F.u / (F.D * .5)); x = lerp(800, 1080, q)
    F.ch(JAY, x, SW, walk_pose(280 * q, 1, 350, expr="happy", ra_to=(x + 30, SW - 150)) if q < 1 else dict(face=1, expr="happy", ra_to=(x + 30, SW - 150), la=(1.3, .8)))
    suitcase(c, x + 50, SW, .6)
    r = F.ch(ZIA, 1420, SW, dict(face=-1, expr="sad", la=DOWN, ra=DOWN, look=(-1, .2)))
    sec = "Thinks Jay forgot about her." if F.t >= tw_("c08_n2", "thinks") else "Wants to build a robot, but thinks everyone will laugh."
    hud_on(F, r, ZIAI | dict(secret=sec, hp=70), s=.8, rows=6)


@S("c08_n2b")
def h04_realize(F):
    """Jay close-up; the panels around him fade one by one, leaving just faces"""
    c = F.set("street", (1100, 780, 1.6))
    ppl = [(290 + k, 500 + k * 230 + (300 if k > 1 else 0), SW + (k % 2) * 16, dict(face=-1 if k > 1 else 1, expr="happy", la=DOWN, ra=DOWN)) for k in range(5)]
    crowd_people(F, ppl, pop_fn=lambda i: 1 - clamp((F.u - .4 - (i - 290) * .25) / .3), hud_s=.8)
    rj = F.ch(JAY, 1100, SW + 40, dict(face=0, expr="sad", la=DOWN, ra=DOWN))
    c = F.screen(); tag(c, W / 2, 170, "READ THE PEOPLE, NOT THE PANELS", "ffd24a", fade_in(F.u, F.D * .6), 38)


@S("c08_zia3")
def h05_zia(F):
    c = F.set("street", cu(1420, SW, 2.0), cu(1420, SW, 2.1))
    robot(c, 1620, SW, .75, F.t, ribbon=True)
    F.ch(ZIA, 1420, SW, dict(face=0, expr="sad", mouth=None, la_to=(1460, SW - 180), ra_to=(1380, SW - 170), look=(-.4, 0)))


@S("c08_jay5")
def h06_sorry(F):
    c = F.set("street", cu(1080, SW, 2.0), cu(1080, SW, 2.1))
    F.ch(JAY, 1080, SW, dict(face=1, expr="sad", la=(2.6, 1.8 + .1 * math.sin(F.t * 3)), ra=DOWN, look=(1, .2), tilt=-.06))


@S("c08_n3")
def h07_mirror(F):
    """bathroom: Jay faces the mirror; in the reflection his own panel builds row by row"""
    c = F.set("bathroom", (1200, 400, 2.3), (1200, 395, 2.4))
    c.save(); c.new_path(); rrect(c, 965, 195, 470, 350, 14); c.clip()
    c.rectangle(965, 195, 470, 350); fill(c, C("b8ccd8"))
    for k in range(6): c.rectangle(965 + k * 80, 195, 40, 350); fill(c, C("c8dae4"))          # reflected wall tiles
    draw_char(c, JAY, 1110, 790, 350, dict(face=0, expr="sad", la=DOWN, ra=DOWN, look=(.1, 0)), F.t)
    c.new_path(); c.move_to(980, 230); c.line_to(1060, 300); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(10); c.stroke()
    c.restore()
    rows = 0
    for w, rv in (("level", 1), ("health", 2), ("secret", 6)):
        if F.t >= tw_("c08_n3", w): rows = rv
    if rows: hud(c, 1320, 520, info("Jay", 14, 71, 20, 118, 40, "Lonely."), s=.7, t=F.t, rows=rows, pop=clamp((F.t - tw_("c08_n3", "level")) / .3))


# ================================================================ c09 mom
@S("c09_n1")
def i01_dinner(F):
    c = F.set("bedroom_night", (1250, 860, 1.5))
    table_between(F, 1200, 1600, YF); ty = table_top_y(YF)
    q = clamp(F.u / (F.D * .6)); x = lerp(1900, 1560, q)
    r = F.ch(MOM, x, YF, walk_pose(340 * q, -1, 385, expr="happy", ra_to=(x - 80, YF - 200), la_to=(x - 120, YF - 205)) if q < 1 else dict(face=-1, expr="happy", ra_to=(x - 80, YF - 200), la_to=(x - 120, YF - 205)))
    c.new_path(); rrect(c, x - 170, YF - 210, 120, 12, 4); fill(c, C("c8a070")); sandwich(c, x - 110, YF - 228, .6)
    sit_side(F, JAY, 1080, YF, 1, p=dict(expr="happy", look=(1, -.3), la_to=(1230, ty - 10), ra_to=(1260, ty - 10)))


@S("c09_n1", "freeze")
def i02_hp(F):
    c = F.set("bedroom_night", (1400, 800, 1.65))
    r = F.ch(MOM, 1560, YF, dict(face=-1, expr="happy", ra_to=(1480, YF - 200), la_to=(1440, YF - 205)))
    c.new_path(); rrect(c, 1390, YF - 210, 120, 12, 4); fill(c, C("c8a070")); sandwich(c, 1450, YF - 228, .6)
    hp = 92 - 54 * ramp(F.u, .3, 1.6); blink = (math.sin(F.t * 9) > 0) if hp < 40 else 1
    hud_on(F, r, info("Mom", 41, hp, 30, 118, 60), s=.9, rows=2, red=0, a=1 if blink else .45)
    sit_side(F, JAY, 1150, YF, 1, p=dict(expr="shock", look=(1, -.8), la=DOWN, ra=DOWN))


@S("c09_n2")
def i03_secret(F):
    c = F.set("bedroom_night", (1560, 790, 1.65), (1560, 785, 1.72))
    r = F.ch(MOM, 1560, YF, dict(face=0, expr="happy", la_to=(1585, YF - 385 * .62), ra=DOWN, tilt=.04))
    hud_on(F, r, info("Mom", 41, 38, 30, 118, 60, "Has chest pain every day. Didn't want to worry you."), s=.9, rows=6, a=1 if math.sin(F.t * 9) > -.6 else .5)


@S("c09_jay6")
def i04_go(F):
    """Jay stands, takes Mom's hand and pulls her toward the door"""
    c = F.set("bedroom_night", (1300, 820, 1.5))
    q = ramp(F.u, F.D * .4, F.D)
    jx = lerp(1380, 1650, q); mx = lerp(1570, 1840, q)
    mid = ((jx + mx) / 2, YF - 190)
    F.ch(JAY, jx, YF, dict(face=1, expr="determined", ra_to=mid, la=(.5, .6), look=(1, -.4)) if q < .05 else walk_pose(250 * q, 1, 350, expr="determined", la_to=mid))
    F.ch(MOM, mx, YF, dict(face=-1, expr="worried", la_to=mid, ra=DOWN) if q < .05 else walk_pose(140 * q, 1, 385, expr="worried", la_to=mid))


@S("c09_n3")
def i05_scan(F):
    c = F.set("hospital", (1250, 780, 1.4))
    heart_scan(c, 1100, 380, 560, 340, F.t, blocked=1)
    F.ch(DOCTOR2, 980, YF, dict(face=1, expr="neutral", ra_to=(1240, 560), la=DOWN, look=(1, -.3)))
    F.ch(JAY, 1800, YF, dict(face=-1, expr="worried", la=DOWN, ra=DOWN, look=(-1, -.4)))


@S("c09_n3", "two")
def i06_bed(F):
    c = F.set("hospital", (1250, 830, 1.5))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, MOM, 1330, YF - 146, p=dict(expr="happy"), col="dce6f0", h=385)
    hp = 38 + 52 * ramp(F.u, .3, 1.8)
    hud(c, 1080, YF - 360, info("Mom", 41, hp, 30, 118, 60), s=.85, t=F.t, rows=2)
    F.ch(JAY, 1475, YF, dict(face=-1, expr="happy", la_to=(1385, YF - 165), ra=DOWN))
    c = F.screen(); stamp(c, "2 DAYS AFTER SURGERY", fade_in(F.u, .1), "8aff7a")


@S("c09_mom2")
def i07_thanks(F):
    c = F.set("hospital", (1380, 800, 1.9))
    c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, MOM, 1330, YF - 146, p=dict(expr="happy", mouth="smile"), col="dce6f0", h=385)
    F.ch(JAY, 1475, YF, dict(face=-1, expr="happy", la_to=(1385, YF - 165), ra=DOWN))
    hearts(c, 1440, YF - 330, F.t, 3)
