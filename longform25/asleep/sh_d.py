"""asleep c10–c12: Nora alone feels the vibration → rips the red cable → silence but normal sleep → cold water wakes Leo → the alarm alert to
every phone → Dad wakes, turns to a runway; fans, Ivy; Crane wakes in handcuffs → island landing + call → heroes on the news →
twist in the police car → slowed hum: TEST ONE COMPLETE → CTA."""
from kit import *


def night(F_, a=.22): tint(F_, (.05, .08, .2), a)


def _nora_type(F_, x, y=YF, p=None, h=None, typing=True):
    """(copy of sh_c.nora_type) Nora holds the phone out at chest height and types with the other thumb"""
    h = h or NORA.h; p = dict(p or {}); p.setdefault("face", 1); f = p["face"]
    ty = y - .58 * h; jig = 5 * math.sin(F_.t * 22) if typing else 0
    p.setdefault("ra_to", (x + f * .2 * h, ty)); p.setdefault("la_to", (x + f * .17 * h, ty + 8 + jig)); p.setdefault("look", (.6 * f, .8))
    r = F_.ch(NORA, x, y, p, h)
    hd = r["hands"]["ra"]; phone_hand(F_.c, (hd[0], hd[1] + 8), 1.2 * h / 340, scr="b89aff", ang=.25 * f)
    return r, F_.c.user_to_device(hd[0] + f * 4, hd[1] - 40 * h / 340)


def _typed_bubble(F_, lid, tip, x=1060, y=70, s=.68, w=760, frac=1.):
    """(copy of sh_c.typed_bubble) typed message bubble with a tail down to her phone (tip, screen coords)"""
    txt = [t for c_, i, w_, t in __import__("lines").L if i == lid][0]
    n = int(len(txt) * clamp(frac)); shown = txt[:n] if n < len(txt) else txt
    c = F_.screen(); font(c, 44 * s); nl = len(__import__("kit")._wrap(c, shown or ".", w * s - 80 * s)); hh = (90 + 58 * nl) * s
    bx0, bx1 = x + 50, x + 190
    c.new_path(); c.move_to(bx0, y + hh + 20); c.line_to(tip[0], tip[1]); c.line_to(bx1, y + hh + 20); c.close_path(); fill(c, C("1a1a20"))
    c.new_path(); c.move_to(bx0 + 14, y + hh); c.line_to(tip[0], tip[1] - 12); c.line_to(bx1 - 14, y + hh); c.close_path(); fill(c, C("f4f4f8"))
    typed(c, x, y, shown + ("|" if n < len(txt) and int(F_.t * 4) % 2 else ""), 1., s, w)


def say_typed(F_, lid, x=1180, y=90, s=.75, w=760):
    txt = [t for c_, i, w_, t in __import__("lines").L if i == lid][0]
    c = F_.screen(); typed(c, x, y, txt, fade_in(F_.u, .1), s, w)


def cabinet(c, x, yf, w=300, h=560, shake_=0., t=0.):
    dx = shake_ * 5 * math.sin(t * 60)
    c.new_path(); rrect(c, x + dx, yf - h, w, h, 12); fill(c, C("3a3e48"))
    for k in range(6): c.rectangle(x + 30 + dx, yf - h + 40 + k * 80, w - 60, 50); fill(c, C("2a2e38"))
    for k in range(6): c.new_path(); c.arc(x + w - 50 + dx, yf - h + 65 + k * 80, 8, 0, 7); fill(c, C(["4ae88a", "ffcc3a"][k % 2]))
    if shake_:
        for k in range(3): line(c, [(x - 30 - k * 20, yf - h * .6 + k * 30), (x - 50 - k * 20, yf - h * .6 + k * 30 + 20)], (1, 1, 1, .5 * shake_), 4)


def rotpt(pt, a, piv):
    """rotate a point by a (cairo sense, clockwise on screen) around piv"""
    dx, dy = pt[0] - piv[0], pt[1] - piv[1]; ca, sa = math.cos(a), math.sin(a)
    return (piv[0] + dx * ca - dy * sa, piv[1] + dx * sa + dy * ca)


def phones_on(c, r, f=0, lean=0., tilt=0.):
    """headphones that follow lean (around the hip) + head tilt (around the neck) — draw_char returns the unrotated head"""
    hx, hy = r["head"]; R = r["R"]; c.save()
    if lean: hp = r["hip"]; c.translate(*hp); c.rotate(lean); c.translate(-hp[0], -hp[1])
    if tilt: c.translate(hx, hy + R); c.rotate(tilt); c.translate(-hx, -(hy + R))
    headphones(c, r, f); c.restore()


def leo_floor(F_, x, y=YF - 20, awake=0., z=True):
    """Leo lying on the floor (head right) with his headphones ON his head; awake 0..1 opens the eyes"""
    tilt = -1.35
    p = dict(blink=0 if awake > .5 else 1, expr="shock" if awake > .5 else "tired", tilt=tilt)
    r = lying_head_right(F_, LEO, x, y, p, LEO.h)
    hx, hy = r["head"]; R = r["R"]; xf = x - .88 * LEO.h
    nk = (hx, hy + R); cen = (nk[0] + R * math.sin(tilt), nk[1] - R * math.cos(tilt))
    wc = rotpt(cen, math.pi / 2, (xf, y)); ang = math.pi / 2 + tilt
    c = F_.c; c.save(); c.translate(*wc); c.rotate(ang); headphones(c, {"head": (0, 0), "R": R}, 0); c.restore()
    if awake < .5 and z: zz(c, wc[0] + 20, wc[1] - 80, F_.t)
    return dict(r, whead=wc, wang=ang)


# ================================================================ c10_n1 Nora alone, feeling the walls
@S("c10_n1")
def e01_alone(F):
    """Nora stands alone among the screens, Crane asleep on the desk, Leo asleep on the floor"""
    c = F.set("control_room", (1200, 760, 1.15), (1200, 760, 1.22))
    leo_floor(F, 900); pickle(c, 1090, YF, .55, -1, F.t)
    ty = table_top_y(YF, CRANE.h) + 4; chair_for(F, 1700, YF, 1, CRANE.h)                 # Crane asleep on his chair, face-down on the desk
    lean_char(F, CRANE, 1700, YF, dict(face=1, sit=1, lean=.76, tilt=1.0, expr="tired", blink=1), None, {"la": (1890, ty), "ra": (1930, ty)})
    table_between(F, 1770, 2300, YF, CRANE.h, "6a6e7a")
    zz(c, 1910, 840, F.t, 1.)
    F.ch(NORA, 1250, YF, dict(face=0, expr="worried"))
    c = F.screen(); tag(c, 1200, 220, "ALONE", "b89aff", fade_in(F.u, .3))


@S("c10_n1", "feel")
def e02_feel(F):
    """close: Nora's palm flat on a wall, then on a desk — vibration lines"""
    c = F.set("control_room", (1200, YF - 260, 2.2), (1260, YF - 260, 2.3))
    r = F.ch(NORA, 1150, YF, dict(face=1, expr="determined", ra=(1.6, .1), la=(1.4, .2)))
    hx, hy = r["hands"]["ra"]
    for k in range(3): line(c, [(hx + 20 + k * 16, hy - 30), (hx + 30 + k * 16, hy + 30)], (1, 1, 1, .4), 3)
    cabinet(c, hx + 30, YF, 300, 520)


@S("c10_n1", "shakes")
def e03_cabinet(F):
    """the one cabinet that shakes the most — buzzing, Nora's hands on it"""
    c = F.set("control_room", (1600, YF - 260, 1.9))
    cabinet(c, 1700, YF, 340, 600, 1., F.t)
    F.ch(NORA, 1560, YF, dict(face=1, expr="shock", ra=(1.5, .2), la=(1.3, .3)))
    c = F.screen(); tag(c, 1300, 220, "THIS ONE", "ff6a4a", fade_in(F.u, .2))


# ================================================================ c10_n2 the red cable
@S("c10_n2")
def e04_cable(F):
    """behind the cabinet: a fat red cable; Nora grabs it with both hands and pulls — nothing"""
    c = F.set("control_room", (1600, YF - 220, 1.8))
    c.new_path(); rrect(c, 1900, 380, 320, YF - 380, 0); fill(c, C("3a3e48")); c.rectangle(1900, 380, 14, YF - 380); fill(c, C("2a2e38"))
    for k in range(5): c.new_path(); c.arc(2120, 460 + k * 110, 9, 0, 7); fill(c, C(["4ae88a", "ffcc3a"][k % 2]))
    tug = .04 * math.sin(F.t * 9); ln = -.15 + tug
    pn = dict(face=1, expr="angry", lean=ln, ra=(1.45, .15), la=(1.35, .2))
    g = geo(NORA, 1620, YF, pn); h1 = rotpt(g["hands"]["ra"], ln, g["hip"]); h2 = rotpt(g["hands"]["la"], ln, g["hip"])
    red_cable(c, [h2, (h2[0] - 30, h2[1] + 120), (h2[0] - 120, YF - 8), (h2[0] - 300, YF - 8)], 30)      # slack behind her
    F.ch(NORA, 1620, YF, pn)
    c.new_path(); rrect(c, 1896, 740, 22, 60, 6); fill(c, C("14161a"))                     # gap: the cable comes out from behind the cabinet
    red_cable(c, [(1912, 770), (1860, 790), h1, h2], 30)
    for hp in (h1, h2): c.new_path(); c.arc(hp[0], hp[1], 11, 0, 7); fill(c, INK)


@S("c10_n2", "feet")
def e05_feet_wall(F):
    """Nora braces both feet on the cabinet wall, leans back on the red cable and heaves; RIP — sparks, she falls back"""
    c = F.set("control_room", (1600, YF - 220, 1.8))
    c.new_path(); rrect(c, 1900, 380, 320, YF - 380, 0); fill(c, C("3a3e48")); c.rectangle(1900, 380, 14, YF - 380); fill(c, C("2a2e38"))
    for k in range(5): c.new_path(); c.arc(2120, 460 + k * 110, 9, 0, 7); fill(c, C(["4ae88a", "ffcc3a"][k % 2]))
    sock = (1912, 690); c.new_path(); rrect(c, sock[0] - 6, sock[1] - 30, 40, 60, 8); fill(c, C("1a1c22"))
    tr = clamp(lt(F, "c10_n2", "rips"), .3, F.D * .7); q = ramp(F.u, tr, tr + .5); rip = F.u >= tr
    tug = 0 if rip else .05 * math.sin(F.t * 10)
    ang = lerp(-.95 + tug, -1.5, q); piv = (lerp(1884, 1640, q), lerp(1000, YF - 26, q))
    pn = dict(face=1, expr="angry", mouth="open", rot=(ang, piv), noshadow=1, la=(1.78, .05), ra=(1.66, .1))
    g = geo(NORA, piv[0], piv[1], pn); h1 = rotpt(g["hands"]["ra"], ang, piv); h2 = rotpt(g["hands"]["la"], ang, piv)
    red_cable(c, [h2, (h2[0] + 10, h2[1] + 150), (h2[0] - 60, YF - 8), (h2[0] - 260, YF - 8)], 30)       # slack tail BEHIND her body
    F.ch(NORA, piv[0], piv[1], pn)
    if not rip:
        red_cable(c, [sock, h1, h2], 30)
    else:
        end = (h1[0] + 70, h1[1] - 30); red_cable(c, [h2, h1, end], 30, ripped=1)
        a = 1 - ramp(F.u, tr, F.D); glow(c, sock[0] + 10, sock[1], 160, "ffcc3a", .7 * a)
        for k in range(8):
            ph = ((F.u - tr) * 2 + k / 8) % 1; aa = math.pi * (.6 + .8 * k / 8)
            line(c, [(sock[0] + math.cos(aa) * 80 * ph, sock[1] + math.sin(aa) * 80 * ph + 60 * ph * ph),
                     (sock[0] + math.cos(aa) * 80 * ph + 8, sock[1] + math.sin(aa) * 80 * ph + 60 * ph * ph + 8)], C("ffd84a"), 5)
        flash(F, tr, .15)
    for hp in (h1, h2): c.new_path(); c.arc(hp[0], hp[1], 11, 0, 7); fill(c, INK)       # fists ON the cable


@S("c10_n2", "silent.")
def e06_silence(F):
    """the screens go black one by one; the world map turns from grey to silent"""
    c = F.set("control_room", (1200, 760, 1.15))
    for k in range(5):
        if F.u < .2 + k * .15: grey_screen(c, 520 + k * 290, 400, 250, 150, F.t + k, "BROADCASTING")
        else: c.new_path(); rrect(c, 520 + k * 290, 400, 250, 150, 10); fill(c, C("0a0c10"))
    c = F.screen(); big_word(c, W / 2, 240, "SILENCE", "ffffff", fade_in(F.u, .9), 110)


# ================================================================ c10_n3 still asleep — 35 min
@S("c10_n3")
def e07_still_asleep(F):
    """the street — everyone still sleeping where they dropped: against the fence, on a bench, on the pavement"""
    c = F.set("street_night", (1200, 760, 1.15), (1200, 760, 1.22))
    trash_bin(c, 560, YF, 1.1); sleeper(F, extra(610, 330), 640, YF, "slump", 1, 330, p=dict(lean=-.32, tilt=.4), seed=1)
    bx = 1040; sy = YF - .2 * 330
    c.new_path(); rrect(c, bx - 110, sy - 10, 220, 16, 5); fill(c, C("8a5a3a")); c.new_path(); rrect(c, bx - 110, sy - 120, 220, 14, 5); fill(c, C("8a5a3a"))
    c.new_path(); rrect(c, bx - 110, sy - 80, 220, 14, 5); fill(c, C("8a5a3a"))
    for lx in (bx - 95, bx + 85): c.rectangle(lx, sy - 120, 10, YF - sy + 120); fill(c, C("3a3e48"))
    sleep_sit(F, extra(611, 330), bx + 10, YF, 1, h=330, chair=False, p=dict(tilt=.6, lean=.1, la=(.4, .3), ra=(.4, .3)), seed=2)
    sleeper(F, extra(612, 330), 1560, YF - 18, "lie", h=330, seed=3)
    trash_bin(c, 1930, YF, 1.1); sleeper(F, extra(613, 330), 1850, YF, "slump", -1, 330, p=dict(lean=.32, tilt=-.4), seed=4)
    night(F); c = F.screen(); stamp(c, "NOBODY WAKES UP", fade_in(F.u, .4), "ffcc3a", 160)


@S("c10_n3", "normal")
def e08_normal(F):
    """Mom and Ivy at the kitchen table, peacefully asleep, now with normal soft snoring z's"""
    c = F.set("kitchen_night", (1760, YF - 220, 1.55))
    table_between(F, 1500, 2050, YF)
    sleep_sit(F, IVY, 1450, YF, 1, h=IVY.h, p=dict(lean=.5, tilt=1.0), hands_on=1520)
    sleep_sit(F, MOM, 2100, YF, -1, h=MOM.h, p=dict(lean=-.62, tilt=-1.05), hands_on=2010, seed=3)


@S("c10_n3", "flight")
def e09_fuel35(F):
    """the plane over the ocean; fuel HUD 35 MIN, red, blinking"""
    c = F.set("sky_night", (1200, 700, 1.25))
    plane(c, lerp(900, 1500, F.p), 640, 1.0, 1, F.t)
    c = F.screen(); fuel(c, 720, 80, "0h 35m", .4 + .6 * (int(F.t * 3) % 2), 1.2)


# ================================================================ c10_n4 cold water
@S("c10_n4")
def e10_water(F):
    """Nora pours a bottle of cold water on Leo's face"""
    c = F.set("control_room", (1000, YF - 160, 2.0))
    c.new_path(); ell(c, 1010, YF - 12, 150 * (.5 + .5 * F.p), 12); fill(c, C("6ac0f0"), .4)          # puddle spreading under the head
    r0 = leo_floor(F, 1000, awake=0, z=False); fx, fy = r0["whead"]
    r = F.ch(NORA, 1170, YF, dict(face=-1, expr="determined", lean=-.25, la_to=(fx + 95, fy - 175)))
    hx, hy = r["hands"]["la"]; hx, hy = rotpt((hx, hy), -.25, r["hip"])
    ang = 1.05; mx, my = rotpt((hx, hy + 78), ang, (hx, hy))                  # bottle neck tipped down-left, mouth at (mx, my)
    c.save(); c.translate(hx, hy); c.rotate(ang)
    c.new_path(); rrect(c, -20, -70, 40, 120, 12); fill(c, C("8ad8ff"), .85); c.rectangle(-11, 48, 22, 26); fill(c, C("8ad8ff"), .9)
    c.rectangle(-20, -20, 40, 26); fill(c, C("f4f4f6"), .9); c.restore()
    c.new_path(); c.arc(hx, hy, 15, 0, 7); fill(c, INK)                          # fist over the bottle
    tx, ty = fx + 10, fy - r0["R"] * .05; wob = 6 * math.sin(F.t * 20)
    pts = [(lerp(mx, tx, k / 12) + wob * math.sin(k * .9 + F.t * 15) * (k / 12), lerp(my, ty, k / 12) + 30 * math.sin(math.pi * k / 12) * 0) for k in range(13)]
    line(c, pts, C("6ac0f0"), 16); line(c, pts, C("c8f0ff"), 6)
    for k in range(8):
        ph = (F.t * 2.5 + k / 8) % 1; a = -math.pi * (.15 + .7 * (k / 7))
        c.new_path(); c.arc(tx + math.cos(a) * 70 * ph, ty + math.sin(a) * 50 * ph + 40 * ph * ph, 6 * (1 - ph * .5), 0, 7); fill(c, C("8ad8ff"), .9 * (1 - ph))


@S("c10_n4", "screaming.")
def e11_wake_scream(F):
    """Leo bolts upright screaming, soaking wet, headphones dripping"""
    c = F.set("control_room", (1000, YF - 240, 2.1))
    r = leo(F, 1000, YF, dict(face=0, floor=1, expr="shock", mouth="open", la=WAVE, ra=WAVE))
    for k in range(6): c.new_path(); c.arc(r["head"][0] - 80 + k * 32, r["head"][1] - 70 - 20 * math.sin(F.t * 8 + k), 7, 0, 7); fill(c, C("8ad8ff"))
    F.ch(NORA, 1300, YF, dict(face=-1, expr="happy"))
    shake(F, 8, 0, .4); c = F.screen(); big_word(c, W / 2, 220, "AAAH!", "8ad8ff", fade_in(F.u, .05), 110)


# ================================================================ c10_nora3 one alert
@S("c10_nora3")
def e12_plan(F):
    """Nora types; Leo, dripping, reads"""
    c = F.set("control_room", (1150, YF - 230, 1.9))
    _, tip = _nora_type(F, 960, YF, dict(face=1, expr="smug"))
    leo(F, 1360, YF, dict(face=-1, expr="raised", look=(-.6, .5)))
    _typed_bubble(F, "c10_nora3", tip, 680, 30, .82, w=720, frac=ramp(F.u, 0, F.D * .75))


# ================================================================ c10_leo8 alarm clock
@S("c10_leo8")
def e13_alarm(F):
    """Leo grins: 'My alarm clock.' Insert: a phone alarm screen — MONDAY 6:30, the worst sound ever made"""
    c = F.dark((.06, .04, .04)); glow(c, W / 2, H / 2, 600, "6a2a2a", .4)
    shake_ = 6 * math.sin(F.t * 50)
    c.new_path(); rrect(c, 760 + shake_, 140, 400, 760, 50); fill(c, C("111318"))
    c.new_path(); rrect(c, 780 + shake_, 200, 360, 640, 30); fill(c, C("d83a3a"))
    font(c, 110); text(c, "6:30", 840 + shake_, 470, (1, 1, 1)); font(c, 40); text(c, "MONDAY", 880 + shake_, 560, (1, 1, 1))
    for k in range(3): c.new_path(); c.arc(960, 520, 300 + k * 60 + 20 * math.sin(F.t * 12), -.5, .5); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(8); c.stroke()
    big_word(c, W / 2, 1000, "WORST SOUND EVER", "fff27a", pop(F, "c10_leo8", "worst"), 80)


# ================================================================ c11_n1 send
@S("c11_n1")
def e14_plug_in(F):
    """Leo plugs his phone into the big machine's port; the machine screen: EVERY COUNTRY ✓ EVERY PHONE ✓ VOLUME MAX"""
    c = F.set("control_room", (1200, YF - 260, 1.7))
    mx0, mtop = 1260, YF - 470                                                   # the broadcast machine (port at chest height)
    c.new_path(); rrect(c, mx0, mtop, 420, YF - mtop, 14); fill(c, C("3a3e48")); c.rectangle(mx0, YF - 40, 420, 40); fill(c, C("2a2e38"))
    for k in range(6): c.new_path(); c.arc(mx0 + 300 + (k % 3) * 34, mtop + 300 + (k // 3) * 34, 9, 0, 7); fill(c, C(["4ae88a", "ffcc3a", "e84a3a"][k % 3]))
    port = (mx0 + 6, YF - 205); c.new_path(); rrect(c, port[0] - 4, port[1] - 22, 40, 44, 6); fill(c, C("1a1c22")); glow(c, port[0] + 16, port[1], 40, "4ae88a", .4 + .3 * math.sin(F.t * 6))
    r = leo(F, 1010, YF, dict(face=1, expr="determined", ra_to=(1110, YF - 225), la_to=(1100, YF - 205)))
    hx, hy = r["hands"]["ra"]; phone_hand(c, (hx, hy), .8)
    c.new_path(); c.move_to(hx + 2, hy + 30); c.curve_to(hx + 10, hy + 150, port[0] - 120, port[1] + 110, port[0] + 4, port[1])
    c.set_source_rgb(*C("f4f4f6")); c.set_line_width(7); c.stroke()
    c.new_path(); rrect(c, port[0], port[1] - 9, 26, 18, 4); fill(c, C("c8ccd4"))
    c = F.screen(); c.new_path(); rrect(c, 1180, 120, 620, 420, 20); fill(c, C("0e1424")); c.new_path(); rrect(c, 1180, 120, 620, 420, 20); c.set_source_rgb(*C("3a3e48")); c.set_line_width(10); c.stroke()
    for k, (w, item) in enumerate((("country.", "EVERY COUNTRY"), ("phone.", "EVERY PHONE"), ("tv.", "EVERY TV"), ("maximum.", "VOLUME: MAX"))):
        a = pop(F, "c11_n1", w); font(c, 40); text(c, item, 1260, 200 + k * 85, (1, 1, 1, a))
        if a > 0: line(c, [(1210, 186 + k * 85), (1225, 200 + k * 85), (1245, 170 + k * 85)], C("4ae88a"), 6)


def _finger(c, tip, ang, s=1.):
    """Leo's arm from off-screen: yellow hoodie sleeve, black mitten fist, pointing finger ending at tip"""
    c.save(); c.translate(*tip); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -40, 150, 80, 700, 40); fill(c, C("f2c230")); c.new_path(); rrect(c, -46, 150, 92, 40, 16); fill(c, C("d8a420"))
    c.new_path(); ell(c, 0, 120, 62, 58); fill(c, INK)
    c.new_path(); rrect(c, -19, -6, 38, 120, 19); fill(c, INK)
    c.new_path(); ell(c, 34, 95, 20, 30); fill(c, INK)                         # thumb
    line(c, [(-40, 110), (40, 110)], (1, 1, 1, .12), 4); c.restore()


@S("c11_n1", "send.")
def e15_send(F):
    """close: Leo's finger presses SEND"""
    c = F.dark((.04, .05, .1))
    press = F.u > F.D * .4; d = 10 if press else 0
    c.new_path(); rrect(c, 560, 280, 800, 400, 60); fill(c, C("8a1a1a"))
    c.new_path(); rrect(c, 560, 260 + d, 800, 400, 60); fill(c, C("d83a3a") if not press else C("ff5a4a"))
    font(c, 150); text(c, "SEND", W / 2 - tw(c, "SEND") / 2, 520 + d, (1, 1, 1))
    q = ramp(F.u, 0, F.D * .4); tip = (lerp(1300, 1170, q), lerp(1150, 590 + d, q))
    _finger(c, tip, -.45)
    if press: flash(F, F.D * .42, .2)


@S("c11_n1", "eight")
def e16_ring(F):
    """world map lights up: every city rings — phones buzzing in rings of gold"""
    c = F.dark((.03, .04, .08))
    world_map(c, 200, 90, 1520, 700, F.t, wake=ramp(F.u, 0, 1.2))
    r = random.Random(2)
    for k in range(30):
        x, y = 240 + r.uniform(0, 1440), 130 + r.uniform(0, 620); hum_waves(c, x, y, F.t + k * .1, .5, .5, "ffcc3a")
    big_word(c, W / 2, 880, "RIIIIING!", "ffcc3a", pop(F, "c11_n1", "ringing"), 90)


# ================================================================ c11_n2 Dad wakes
def pilot_seat(c, x, yf, h, col="4a3c34"):
    """captain's seat: back + cushion (kit.plane_seat) on a pedestal with floor rails"""
    c.new_path(); rrect(c, x - .1 * h, yf - .16 * h, .2 * h, .16 * h, .02 * h); fill(c, C("2a2c32"))
    c.new_path(); rrect(c, x - .28 * h, yf - .03 * h, .6 * h, .05 * h, .02 * h); fill(c, C("1e2026"))
    plane_seat(c, x, yf, h, col)
    c.new_path(); rrect(c, x - .26 * h, yf - .72 * h, .2 * h, .58 * h, .07 * h); c.set_source_rgba(1, 1, 1, .12); c.set_line_width(4); c.stroke()


def overhead(c, x0, x1, ytop, ybot):
    """cockpit overhead switch panel (the ceiling right above the pilot's head)"""
    c.new_path(); c.move_to(x0, ytop); c.line_to(x1, ytop); c.line_to(x1 - 40, ybot - 30); c.line_to(x0, ybot); c.close_path(); fill(c, C("2e323c"))
    line(c, [(x0, ybot), (x1 - 40, ybot - 30)], C("4a4e5a"), 10)
    r = random.Random(8)
    for k in range(36):
        sx = x0 + 60 + (k % 12) * (x1 - x0 - 140) / 11; sy = ytop + 50 + (k // 12) * 70
        if sy > ybot - 60: continue
        c.new_path(); rrect(c, sx - 10, sy - 16, 20, 32, 5); fill(c, C("1a1c22")); line(c, [(sx, sy), (sx, sy - 14)], C("c8ccd4"), 5)
        if r.random() < .3: c.new_path(); c.arc(sx + 22, sy - 10, 5, 0, 7); fill(c, C(r.choice(["4ae88a", "ffcc3a", "e84a3a"])))


@S("c11_n2")
def e17_dad_jumps(F):
    """the cockpit: Dad's phone rings in his pocket, he jumps — BONK — hits his head on the overhead panel"""
    c = F.set("cockpit", (1000, 820, 1.25))
    pilot_seat(c, 760, 1330, 640)
    jt = ramp(F.u, F.D * .3, F.D * .42); down = ramp(F.u, F.D * .78, F.D * .98)
    j = 44 * jt * (1 - down)
    r = F.ch(DAD, 760, 1330 - j, dict(face=1, sit=1, expr="shock", mouth="open", la=WAVE), 640)
    hum_waves(c, 830, 1180, F.t, .6, .6, "ffcc3a")
    overhead(c, 200, 1180, 380, 770)
    if jt > .95: stars_dizzy(c, r["head"], r["R"], F.t)
    if jt > .95 and down < .9: c_ = F.screen(); big_word(c_, 1180, 330, "BONK!", "fff27a", 1, 110)


@S("c11_n2", "sees")
def e18_fuel_light(F):
    """Dad sees the red fuel light, grips the yoke with both hands"""
    c = F.set("cockpit", (1100, 900, 1.6))
    glow(c, 1180, 760, 120, "ff3a3a", .7 * (int(F.t * 3) % 2))
    pilot_seat(c, 760, 1330, 640)
    g1, g2 = (962, 1050), (968, 1100)                                            # yoke grips (within .335 h of the shoulder)
    line(c, [(1010, 1400), (1000, 1150), (985, 1075)], C("5a5e6a"), 34)            # yoke column from the floor
    c.new_path(); rrect(c, 948, 1015, 36, 120, 16); fill(c, C("6a6e7a")); line(c, [(984, 1040), (1010, 1060), (1010, 1100), (984, 1115)], C("6a6e7a"), 16)
    F.ch(DAD, 760, 1330, dict(face=1, sit=1, expr="determined", la_to=g1, ra_to=g2), 640)
    c = F.screen(); fuel(c, 1340, 80, "0h 32m", 1, 1.)


@S("c11_n2", "turns")
def e19_plane_turns(F):
    """outside: the airliner banks and turns toward a runway's lights far away"""
    c = F.set("sky_night", (1200, 700, 1.15))
    c.save(); c.translate(1200, 640); c.rotate(-.18 * ramp(F.u, 0, 1.0)); plane(c, 0, 0, 1.0, 1, F.t); c.restore()
    for k in range(8): glow(c, 1900 + k * 40, 1180, 18, "ffd890", .8)


# ================================================================ c11_n3 fans + Ivy
@S("c11_n3")
def e20_fans(F):
    """the stadium wakes in confusion; the scoreboard: 1 : 0 — '???'"""
    c = F.set("stadium_lit", (1200, 620, 1.3))
    r = random.Random(5)
    for j in range(2):
        for k in range(10):
            x = 120 + k * 230 + (j % 2) * 100; y = 560 + j * 120
            F.ch(extra(200 + j * 10 + k, 220), x, y, dict(face=0, sit=1, expr=r.choice(["shock", "raised"]), la=(2.5, 1.0) if k % 3 == 0 else (.1, .1)), 220)
    c = F.screen(); c.new_path(); rrect(c, 760, 70, 400, 90, 16); fill(c, (0, 0, 0), .6); font(c, 46); text(c, "FINAL  1 : 0", 790, 132, C("ffffff"))
    tag(c, 1200, 220, "FOR NOBODY", "fff27a", pop(F, "c11_n3", "nobody."))


@S("c11_n3", "ivy")
def e21_ivy(F):
    """Ivy lifts her face out of the mashed potatoes, a blob on her nose"""
    c = F.set("kitchen_night", (1720, YF - 200, 2.3))
    table_between(F, 1580, 2100, YF)
    q = ramp(F.u, 0, .8)
    r = sit_side(F, IVY, 1560, YF, 1, h=IVY.h, p=dict(expr="raised", lean=.5 * (1 - q), tilt=1.0 * (1 - q)), hands_on=1620)
    c.new_path(); ell(c, 1650, table_top_y(YF) - 4, 70, 12); fill(c, C("f4f4f8")); c.new_path(); ell(c, 1650, table_top_y(YF) - 14, 46, 16); fill(c, C("f4ecd0"))
    hx, hy = r["head"]; c.new_path(); c.arc(hx + r["R"] * .7, hy + r["R"] * .2, 12, 0, 7); fill(c, C("f4ecd0"))


# ================================================================ c11_n4 Crane wakes in handcuffs
@S("c11_n4")
def cuffs(c, h1, h2, s=1.):
    """steel handcuffs: a ring on each wrist + short chain"""
    for hp in (h1, h2): c.new_path(); c.arc(hp[0], hp[1] - 4 * s, 13 * s, 0, 7); c.set_source_rgb(.82, .84, .9); c.set_line_width(6 * s); c.stroke()
    line(c, [(h1[0], h1[1] - 4 * s), ((h1[0] + h2[0]) / 2, max(h1[1], h2[1]) + 8 * s), (h2[0], h2[1] - 4 * s)], (.7, .72, .78), 3 * s)


def lean_char(F_, ch, x, y, p, h=None, hands=None):
    """draw a leaning character whose IK hand targets are given in WORLD coords; returns world hands"""
    p = dict(p); lean = p.get("lean", 0.); g = geo(ch, x, y, p, h); hip = g["hip"]
    for k, tg in (hands or {}).items(): p[k + "_to"] = rotpt(tg, -lean, hip)
    r = F_.ch(ch, x, y, p, h)
    return r, {k: rotpt(v, lean, hip) for k, v in r["hands"].items()}


@S("c11_n4")
def e22_crane_cuffs(F):
    """Crane lifts his face off his desk — a policeman on each side, cuffs on his wrists"""
    c = F.set("control_room", (1400, YF - 250, 1.6))
    F.ch(POLICE, 1010, YF, dict(face=1, expr="smug", ra=(.5, .9)))
    F.ch(POLICE, 1860, YF, dict(face=-1, expr="smug", ra=(.5, .9)))
    q = ramp(F.u, F.D * .2, F.D * .6); ty = table_top_y(YF, CRANE.h) + 4
    chair_for(F, 1230, YF, 1, CRANE.h)
    hs = {"la": (lerp(1420, 1330, q), lerp(ty, 930, q)), "ra": (lerp(1460, 1345, q), lerp(ty, 950, q))}
    r, wh = lean_char(F, CRANE, 1230, YF, dict(face=1, sit=1, lean=lerp(.76, .05, q), tilt=lerp(1.0, 0, q), expr="shock" if q > .6 else "tired",
                                                blink=0 if q > .4 else 1), None, hs)
    table_between(F, 1300, 1760, YF, CRANE.h, "6a6e7a")
    for k in range(6): c.new_path(); c.arc(1560 + k * 30, table_top_y(YF, CRANE.h) - 4, 7, 0, 7); fill(c, C(["e84a3a", "4ae88a", "ffcc3a"][k % 3]))
    cuffs(c, wh["la"], wh["ra"])
    if q < .2: zz(c, 1440, 840, F.t, 1.)


@S("c11_n4", "six")
def e23_men_cuffed(F):
    """outside: six men in handcuffs lined up next to the open armored truck full of gold; two police, lights flashing"""
    c = F.set("main_street", (1210, 780, 1.2), (1180, 780, 1.24))
    police_car(c, 600, YF - 60, .8, 1, F.t)
    tx = 1820; armored_truck(c, tx, YF + 40, .95, 1, F.t)
    s_ = .95; ox0, ox1, oy0, oy1 = tx - 330 * s_, tx - 130 * s_, YF + 40 - 310 * s_, YF + 40 - 60 * s_      # side cargo door, open
    c.rectangle(ox0, oy0, ox1 - ox0, oy1 - oy0); fill(c, C("14181a"))
    for row in range(3):
        for k in range(4 - row): gold_bars(c, ox0 + 50 + k * 44 + row * 22, oy1 - 4 - row * 30, 1, .62)
    glow(c, (ox0 + ox1) / 2, oy1 - 40, 120, "ffcc3a", .25)
    c.new_path(); c.move_to(ox0, oy0); c.line_to(ox0 - 110, oy0 + 30); c.line_to(ox0 - 110, oy1 + 20); c.line_to(ox0, oy1); fill(c, C("4a5a4a"))   # door swung open
    line(c, [(ox0 - 90, (oy0 + oy1) / 2), (ox0 - 60, (oy0 + oy1) / 2)], C("2a2e2a"), 8)
    for k in range(6):
        x = 680 + k * 118; sw = 6 * math.sin(F.t * 2.2 + k * 1.3)
        g = geo(MEN[k % 2], x, YF, dict(face=0), 360); sy = g["hip"][1] - 10
        r = crane_man(F, MEN[k % 2], x, YF, dict(face=0, expr="sad", lean=sw * .01, la_to=(x - 8, sy), ra_to=(x + 8, sy)), 360)
        cuffs(c, r["hands"]["la"], r["hands"]["ra"], .8)
    F.ch(POLICE, 545, YF, dict(face=1, expr="smug", la=(.2, .2), ra=(1.5, .3)))
    any_go(F, POLICE, 1440, 1360, 0, F.D, y=YF, expr="smug")
    tint(F, (1, .1, .1) if int(F.t * 4) % 2 else (.1, .2, 1), .07)


# ================================================================ c12_n1 the landing + the call
@S("c12_n1")
def e24_landing(F):
    """dawn on a tiny island: the airliner touches down on the short runway"""
    c = F.set("island_dawn", (1200, 760, 1.0), (1200, 780, 1.05))
    x = lerp(400, 1700, ease(F.p)); y = lerp(760, 1000, ramp(F.u, 0, F.D * .6))
    plane(c, x, y, .7, 1, F.t)
    c = F.screen(); fuel(c, 1340, 80, "0h 02m", 1, 1., "ffcc3a")


@S("c12_n1", "dad")
def big_tears(c, r, t):
    """clearly visible tears: wet streaks down both cheeks + falling drops"""
    hx, hy = r["head"]; R = r["R"]
    for sd in (-1, 1):
        x = hx + sd * R * .36; line(c, [(x, hy + R * .1), (x + sd * R * .04, hy + R * .55), (x + sd * R * .02, hy + R * .85)], (.6, .85, 1, .85), R * .1)
        ph = (t * 1.4 + (sd > 0) * .5) % 1; c.new_path(); ell(c, x, hy + R * (.9 + ph * 1.2), R * .09, R * .13); c.set_source_rgba(.6, .85, 1, 1 - ph * .6); c.fill()


@S("c12_n1", "dad")
def e25_call(F):
    """split screen: Dad on the runway crying with his phone / Leo crying, Pickle barking at the phone"""
    t = F.t
    def left(c2):
        r = draw_char(c2, DAD, 1600, 1100, 400, dict(face=0, expr="sad", ra=(1.6, 2.0)), t); phone_hand(c2, r["hands"]["ra"], .8); big_tears(c2, r, t)
    def right(c2):
        r = draw_char(c2, LEO, 1060, YF, 350, dict(face=0, expr="sad", ra=(1.6, 2.0)), t); headphones(c2, r, 0); phone_hand(c2, r["hands"]["ra"], .8); big_tears(c2, r, t)
        pickle(c2, 1240, YF, .55, -1, t, bark=1 if int(t * 4) % 2 else 0)
    split(F, ("island_dawn", (1600, 860, 1.9), left), ("bedroom_night", (1150, YF - 230, 1.9), right))


# ================================================================ c12_n2 heroes on the news
@S("c12_n2")
def e26_news(F):
    """morning news: photo of Leo and Nora — 'THE KIDS WHO WOKE THE WORLD'"""
    c = F.set("tv_studio", (1200, 700, 1.2))
    c = F.screen()
    c.new_path(); rrect(c, 460, 160, 1000, 560, 20); fill(c, C("f4ecd8"))
    c.save(); c.rectangle(480, 180, 960, 520); c.clip(); c.rectangle(480, 180, 960, 520); fill(c, C("3a6ad8"))
    r = draw_char(c, LEO, 860, 960, 620, dict(face=0, expr="happy"), F.t); headphones(c, r, 0)
    draw_char(c, NORA, 1100, 960, 600, dict(face=0, expr="happy"), F.t); c.restore()
    c.new_path(); rrect(c, 0, 860, W, 120, 0); fill(c, C("d83a3a")); font(c, 54); text(c, "THE KIDS WHO WOKE THE WORLD", 120, 940, (1, 1, 1))


@S("c12_n2", "pickle")
def e27_medal(F):
    """Pickle gets a gold medal on a ribbon round his neck… and chews it"""
    c = F.set("plaza", (1200, YF - 120, 2.2))
    x, y = 1200, YF + 20; pickle(c, x, y, 1.0, 1, F.t)
    eat = ramp(F.u, lt(F, "c12_n2", "eats"), lt(F, "c12_n2", "eats") + .3)
    cx, cy = x + 88, y - 122                                                  # neck (between body and head)
    c.save(); c.translate(cx, cy); c.rotate(-.5); c.new_path(); ell(c, 0, 0, 9, 24); c.set_source_rgb(*C("d83a3a")); c.set_line_width(10); c.stroke(); c.restore()
    mx, my = lerp(cx + 8, x + 150, eat), lerp(cy + 62, y - 118, eat)                # hangs on the chest → up into the mouth
    line(c, [(cx - 4, cy + 22), (mx - 6, my - 20)], C("d83a3a"), 7); line(c, [(cx + 12, cy + 18), (mx + 6, my - 20)], C("b8201a"), 7)
    c.new_path(); c.arc(mx, my, 22, 0, 7); fill(c, C("ffcc3a")); c.new_path(); c.arc(mx, my, 13, 0, 7); fill(c, C("f0a820"))
    if eat > 0: c_ = F.screen(); big_word(c_, W / 2, 220, "CHOMP", "ffcc3a", eat, 100)


# ================================================================ c12_nora4
@S("c12_nora4")
def e28_charge(F):
    """sunny morning at Leo's house: Nora hands him a charger, smirking"""
    c = F.set("street_night", (1200, YF - 230, 1.8))
    r = F.ch(NORA, 1060, YF, dict(face=1, expr="smug", ra=(1.3, .3)))
    hx, hy = r["hands"]["ra"]; c.new_path(); rrect(c, hx, hy - 20, 50, 40, 8); fill(c, C("f4f4f6")); line(c, [(hx + 50, hy), (hx + 120, hy + 60)], C("f4f4f6"), 5)
    leo(F, 1330, YF, dict(face=-1, expr="happy"))
    say_typed(F, "c12_nora4")


# ================================================================ c12_n3 + crane4 the twist
WIN = [(560, 560, 1110, 1000), (1185, 560, 1850, 1000)]                     # police-car side windows (front | back)


def police_cabin(F_, crane_p, cop_p=None, cuffs_up=1.):
    """seen from outside through the side windows: officer in the front seat turned back, cage, Crane cuffed on the back seat"""
    c = F_.c; seat = C("2a2c34")
    if cop_p is not None:
        c.new_path(); rrect(c, 700, 640, 110, 420, 40); fill(c, seat); c.new_path(); rrect(c, 705, 580, 100, 80, 26); fill(c, seat)   # front seat back + headrest
        F_.ch(POLICE, 880, 1150, dict(dict(face=1, sit=1), **cop_p), 520)
    c.new_path(); rrect(c, 1560, 650, 150, 420, 40); fill(c, seat); c.new_path(); rrect(c, 1570, 590, 120, 80, 26); fill(c, seat)     # back bench back
    tg = {"la": (1295, 935), "ra": (1305, 955)}
    p = dict(face=-1, sit=1); p.update(crane_p)
    r, wh = lean_char(F_, CRANE, 1440, 1150, p, 520, tg)
    cuffs(c, wh["la"], wh["ra"], 1.2)
    for k in range(9): line(c, [(1196 + k * 12, 560), (1196 + k * 12, 1000)], (.6, .62, .68, .55), 3)        # cage partition
    for k in range(12): line(c, [(1190, 580 + k * 36), (1300, 580 + k * 36)], (.6, .62, .68, .35), 2)
    c.push_group()
    c.new_path(); c.move_to(0, 520); c.curve_to(500, 470, 1900, 470, 2400, 520); c.line_to(2400, 1350); c.line_to(0, 1350); c.close_path(); fill(c, C("eef0f4"))
    c.rectangle(0, 1012, 2400, 50); fill(c, C("1e2a48")); font(c, 40); text(c, "POLICE", 760, 1052, (1, 1, 1))
    line(c, [(1150, 1000), (1150, 1012)], C("b8bcc6"), 6);
    for x0, y0, x1, y1 in WIN:
        c.new_path(); rrect(c, x0 - 16, y0 - 16, x1 - x0 + 32, y1 - y0 + 32, 46); fill(c, C("1a1c22"))
    c.set_operator(cairo.OPERATOR_CLEAR)
    for x0, y0, x1, y1 in WIN: c.new_path(); rrect(c, x0, y0, x1 - x0, y1 - y0, 36); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
    for x0, y0, x1, y1 in WIN: line(c, [(x0 + 40, y0 + 30), (x0 + 140, y0 + 10)], (1, 1, 1, .12), 10)        # glass glint
    on = int(F_.t * 3) % 2; c.new_path(); rrect(c, 1080, 440, 240, 40, 12); fill(c, C("2a2e38"))
    c.new_path(); rrect(c, 1090, 446, 105, 28, 8); fill(c, C("ff3a3a") if on else C("6a2a2a")); c.new_path(); rrect(c, 1205, 446, 105, 28, 8); fill(c, C("3a6aff") if not on else C("2a2a6a"))
    glow(c, 1200, 480, 160, "ff3a3a" if int(F_.t * 3) % 2 else "3a6aff", .25)
    return r


@S("c12_n3")
def e29_police_car(F):
    """night: Crane in the back of a police car, cuffed, an officer turned round asking questions"""
    c = F.set("car_night", (1200, 790, 1.3), (1200, 790, 1.4))
    police_cabin(F, dict(expr="smug"), dict(expr="angry", la=(1.2, .6)))


@S("c12_n3", "laughs.")
def e30_laugh(F):
    """close: Crane laughs, head back"""
    c = F.set("car_night", (1420, 800, 2.2))
    police_cabin(F, dict(expr="happy", mouth="open", tilt=.2 + .05 * math.sin(F.t * 12)))


@S("c12_crane4")
def e31_didnt_build(F):
    """Crane leans toward the officer: 'I didn't build it.'"""
    c = F.set("car_night", (1180, 820, 1.75))
    police_cabin(F, dict(expr="smug", lean=-.15), dict(expr="shock"))


@S("c12_crane4", "somebody")
def e32_again(F):
    """dark: the world map pulses grey once — 'THEY'LL SEND IT AGAIN'"""
    c = F.dark((.02, .02, .04))
    world_map(c, 310, 100, 1300, 680, F.t, asleep=.5 + .5 * math.sin(F.t * 2), label=False)
    big_word(c, W / 2, 870, "AGAIN", "c8d0ff", pop(F, "c12_crane4", "again."), 100)


# ================================================================ c12_n4 slowed recording
@S("c12_n4")
def e33_waveform(F):
    """Nora's laptop in her room: the hum waveform, speed slider dragged to 0.01x"""
    c = F.dark((.05, .04, .1))
    c.new_path(); rrect(c, 300, 140, 1320, 760, 30); fill(c, C("1a1a22")); c.new_path(); rrect(c, 330, 170, 1260, 700, 18); fill(c, C("0e1018"))
    sp = lerp(1., .01, ramp(F.u, .4, 2.0))
    pts = [(360 + k * 6, 520 + math.sin(k * .4 * sp * 20 + F.t * 2 * sp) * 120 * (.4 + .6 * math.sin(k * .03))) for k in range(200)]
    line(c, pts, C("9aa4c8"), 4)
    c.rectangle(400, 780, 1100, 10); fill(c, C("3a3e48")); c.new_path(); c.arc(lerp(1500, 400, ramp(F.u, .4, 2.0)), 785, 22, 0, 7); fill(c, C("b89aff"))
    font(c, 40); text(c, f"SPEED {sp:.2f}x", 400, 250, (1, 1, 1))


@S("c12_n4", "voice.")
def e34_voice(F):
    """Nora and Leo lean in to the laptop, eyes wide; a hidden voice shape appears in the waveform"""
    c = F.set("bedroom_night", (1400, YF - 250, 2.0), (1400, YF - 250, 2.2))
    F.ch(NORA, 1250, YF, dict(face=1, expr="shock", lean=.2))
    r = leo(F, 1480, YF, dict(face=-1, expr="shock", lean=-.2), phones=0); phones_on(c, r, -1, lean=-.2)
    for lx in (1272, 1516): c.rectangle(lx, 985, 14, YF - 985); fill(c, C("6a4a30"))                     # table legs to the floor
    c.new_path(); rrect(c, 1250, 960, 300, 30, 6); fill(c, C("8a6a4a"))
    c.new_path(); rrect(c, 1330, 862, 140, 92, 8); fill(c, C("1a1a22")); c.new_path(); rrect(c, 1340, 872, 120, 72, 4); fill(c, C("2a2240"))
    line(c, [(1345 + k * 8, 908 + 22 * math.sin(k * .7 + F.t * 3) * (1 if 5 < k < 10 else .3)) for k in range(14)], C("b89aff"), 3)
    c.new_path(); rrect(c, 1316, 952, 168, 10, 4); fill(c, C("c8ccd4")); glow(c, 1400, 905, 120, "b89aff", .4)


@S("c12_n4", "test")
def e35_test(F):
    """black: the words type out — TEST ONE COMPLETE."""
    c = F.dark((0, 0, 0))
    txt = "TEST ONE COMPLETE."; n = int(len(txt) * ramp(F.u, 0, 1.6))
    font(c, 110); text(c, txt[:n], W / 2 - tw(c, txt[:n]) / 2, 580, C("c8d0ff"))
    hum_waves(c, W / 2, 540, F.t, .3, 3)


# ================================================================ c12_n5 CTA
@S("c12_n5")
def e36_cta(F):
    """Leo, headphones on, looks out of his window at the night city; Pickle beside him; the comment question"""
    c = F.set("bedroom_night", (1300, YF - 260, 1.7), (1300, YF - 260, 1.8))
    leo(F, 1300, YF, dict(face=-1, expr="determined")); pickle(c, 1120, YF, .6, 1, F.t)
    c = F.screen(); c.new_path(); rrect(c, 260, 120, 1400, 150, 30); fill(c, (0, 0, 0), .6)
    font(c, 48); text(c, "WHAT WOULD YOU DO FIRST?", W / 2 - tw(c, "WHAT WOULD YOU DO FIRST?") / 2, 215, C("ffe08a"))


@S("c12_n5", "subscribe,")
def e37_end(F):
    """end: the dark world map, one city pulses grey again — 'TEST TWO?' + subscribe"""
    c = F.dark((.02, .02, .05))
    world_map(c, 410, 80, 1100, 550, F.t, asleep=0., label=False)
    hum_waves(c, 410 + .47 * 1100, 80 + .26 * 550, F.t, .9, 1.2)
    big_word(c, W / 2, 735, "TEST TWO?", "c8d0ff", fade_in(F.u, .5), 110)
    c.new_path(); rrect(c, 760, 820, 400, 70, 35); fill(c, C("d83a3a")); font(c, 36); text(c, "SUBSCRIBE", W / 2 - tw(c, "SUBSCRIBE") / 2, 868, (1, 1, 1))
