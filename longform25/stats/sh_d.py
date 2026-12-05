"""stats c10–c13: bridge festival (3,000 red panels, nobody believes), deep look (bridge panel, cable 9), evacuation + collapse,
hospital payoff, cliffhanger: Nova with no panel."""
from slib import *
from slib import _wrap_
from sh_b import ZIAI, sandwich, KAI as _K, medal
from sh_c import robot, phone_screen
from fcast import MAYOR
from sets import hospital_bed

DECK = 1100                       # walking line on the bridge deck
POLICE = Ch("POLICE", 392, "2a3a6a", "1e2a50", "2a2e3a", "1a1a1e", "short", "1e1410", kind="man", extra={"cap": "1e2a50"})
CAB9 = 1430                       # x of cable number nine (a hanger)


def cable_y(x):
    q = (x - 1200) / 680; return 250 + 520 * (1 - q * q)


def bridge_crowd(F_, xs_from=150, xs_to=2300, n=16, seed=300, run=0., red=0., huds=True, glowsticks=True, hud_s=.7):
    ppl = []
    for k in range(n):
        x0 = xs_from + (xs_to - xs_from) * k / max(n - 1, 1); y = DECK - 20 + (k % 3) * 22
        i = seed + k
        if run > 0:
            d = run * (900 + (k % 5) * 80); x = x0 - d; p = walk_pose(d, -1, 340, run=True, expr="shock")
        else:
            x = x0; ph = F_.t * 2 + k
            p = dict(face=[1, 0, -1][k % 3], expr="happy", la=(2.5 + .2 * math.sin(ph * 2), .4) if (glowsticks and k % 2) else DOWN, ra=DOWN,
                     bob=-abs(math.sin(ph * 2)) * 6)
            if glowsticks and k % 2: p["hold"] = {"la": lambda c_, hp, a_, k=k: line(c_, [hp, (hp[0] + 6, hp[1] - 40)], C(["8aff7a", "ff6aa8", "7ad8ff"][k % 3]), 8)}
        ppl.append((i, x, y, p))
    rf = (lambda i: red(i) if callable(red) else red)
    return crowd_people(F_, ppl, red_fn=rf, huds=huds, hud_s=hud_s)


def red_sky(F_, a):
    if a <= 0: return
    F_.post.append(lambda c: (c.rectangle(0, 0, W, H), c.set_source_rgba(1, .1, .1, .1 * a * (.6 + .4 * math.sin(F_.t * 10))), c.fill()))


def bridge_panel(c, x, y, t, rows=5, a=1., pop=1.):
    """the giant panel above the bridge itself"""
    if a <= 0: return
    d = info("Old City Bridge", 120, 4, 31, None, None)
    k = .6 + .4 * pop; c.save(); c.translate(x, y); c.scale(k, k)
    w, h = 820, 120 + 70 * max(0, rows - 2) + (90 if rows >= 5 else 0)
    c.push_group()
    rrect(c, -w / 2, -h, w, h, 26); c.set_source_rgba(.25, .03, .05, .85); c.fill_preserve(); c.set_source_rgba(1, .3, .3, .95); c.set_line_width(5); c.stroke()
    font(c, 50); text(c, "OLD CITY BRIDGE", -w / 2 + 40, -h + 70, (1, 1, 1))
    if rows >= 2: font(c, 36); lv = "LV 120"; c.new_path(); rrect(c, w / 2 - 210, -h + 26, 170, 56, 12); fill(c, C("7ad8ff")); text(c, lv, w / 2 - 190, -h + 68, (.03, .05, .12))
    if rows >= 3:
        font(c, 34); text(c, "HP", -w / 2 + 40, -h + 160, (1, .85, .85))
        c.new_path(); rrect(c, -w / 2 + 110, -h + 130, w - 300, 36, 18); c.set_source_rgba(1, 1, 1, .12); c.fill()
        c.new_path(); rrect(c, -w / 2 + 110, -h + 130, (w - 300) * .04 + 18, 36, 18); fill(c, RED)
        if math.sin(t * 10) > -.3: font(c, 40); text(c, "4%", w / 2 - 150, -h + 162, RED)
    if rows >= 5:
        font(c, 30); text(c, "WEAK POINT", -w / 2 + 40, -h + 240, YELLOW); font(c, 44); text(c, "CABLE #9", -w / 2 + 40, -h + 295, (1, 1, 1))
    c.pop_group_to_source(); c.paint_with_alpha(a); glow(c, 0, -h / 2, w * .7, "ff3a3a", .15 * a); c.restore()


def snapped_bridge(c, t, t0, fall=1.):
    """the middle span breaks at cable 9: two halves hinge down from the towers' side (820 / 1580) into the river, splash + spray"""
    if fall <= 0: return
    g = cairo.LinearGradient(0, 760, 0, 1350); g.add_color_stop_rgb(0, *C("3a4a7a")); g.add_color_stop_rgb(1, *C("1e2a48"))
    c.rectangle(820, 1000, 760, 400); c.set_source(g); c.fill()                                 # river seen through the missing span
    for k in range(14): rr = random.Random(k + 50); x = rr.uniform(830, 1560); y = rr.uniform(1060, 1340); line(c, [(x, y), (x + rr.uniform(30, 80), y)], (1, .8, .6, .25), 3)
    d = max(0., t - t0); ang = min(1.05, 1.6 * d * d + .15 * d)
    for side, px in ((-1, 820), (1, 1580)):
        c.save(); c.translate(px, 1010); c.rotate(ang if side < 0 else -ang)
        L = 380; s_ = -side                                            # the half extends toward the middle
        c.save(); c.scale(s_, 1)
        c.rectangle(0, 0, L, 30); fill(c, C("6a5a52")); c.rectangle(0, 30, L, 90); fill(c, C("8a8078")); c.rectangle(0, 120, L, 46); fill(c, C("5a4a44"))
        for xx in range(0, L, 60): c.rectangle(xx, -50, 8, 50); fill(c, C("4a3a3a"))
        c.rectangle(0, -55, L, 8); fill(c, C("4a3a3a"))
        c.new_path(); c.move_to(L, 0)
        for k in range(7): c.line_to(L + (14 if k % 2 else -6), 24 * k)               # jagged broken end
        c.line_to(L - 30, 166); c.line_to(L - 30, 0); c.close_path(); fill(c, C("5a4a44"))
        for k in range(4): line(c, [(L - 10, 20 + k * 40), (L + 30, 10 + k * 40 + 20)], C("2a2a2a"), 4)   # rebar sticking out
        c.restore(); c.restore()
    if ang >= 1.0:
        dd = d - math.sqrt(1.0 / 1.6) * .95
        r = random.Random(4)
        for sx in (1150, 1250):
            for k in range(26):
                a = r.uniform(math.pi * 1.15, math.pi * 1.85); v = r.uniform(400, 1100)
                x = sx + math.cos(a) * v * dd; y = 1320 + math.sin(a) * v * dd + 1100 * dd * dd
                if y < 1350 and dd > 0: c.new_path(); c.arc(x, y, r.uniform(6, 18), 0, 7); fill(c, (.85, .92, 1, .85))
        if dd > 0:
            g = cairo.RadialGradient(1200, 1300, 10, 1200, 1300, 700); g.add_color_stop_rgba(0, 1, 1, 1, .45 * clamp(1.5 - dd)); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.set_source(g); c.new_path(); c.arc(1200, 1300, 700, 0, 7); c.fill()


def cable9(c, t, red=0., snap=None):
    """highlight hanger #9 (sharp), frayed strands; snap = time since snap (whip up)"""
    top = cable_y(CAB9)
    if snap is None:
        line(c, [(CAB9, top), (CAB9, 1010)], mix(C("4a3a3a"), RED, red), 6 + 4 * red)
        if red: glow(c, CAB9, 720, 200, "ff3a3a", .35 * red * (.6 + .4 * math.sin(t * 10)))
    else:
        L = 1010 - top; up = min(1, snap * 4)
        line(c, [(CAB9, top), (CAB9 + 30 * up, top + 80), (CAB9 + 90 * up, top + L * .4 * (1 - up) + 60)], RED, 10)
        line(c, [(CAB9, 1010), (CAB9 - 30 * up, 940), (CAB9 - 80 * up, 1010 - L * .35 * (1 - up) - 50)], RED, 10)
        rs = random.Random(int(t * 25))
        for k in range(16 if snap < .8 else 0):
            a = rs.uniform(0, 6.3); Lk = rs.uniform(30, 110)
            line(c, [(CAB9, 720), (CAB9 + math.cos(a) * Lk, 720 + math.sin(a) * Lk)], (1, .85, .4, 1 - snap), 4)
        if snap < .4: glow(c, CAB9, 700, 260, "fff2c0", .9 * (1 - snap / .4))


def nosebleed(c, r, a=1.):
    hx, hy = r["head"]; R = r["R"]
    line(c, [(hx + R * .1, hy + R * .3), (hx + R * .12, hy + R * .55)], (.9, .1, .15, a), R * .07)


# ================================================================ c10 festival
@S("c10_n1")
def j01_bridge(F):
    c = F.set("bridge", (1200, 720, 1.05), (1200, 760, 1.15))
    bridge_crowd(F, huds=False, n=18)
    c = F.screen(); stamp(c, "SUMMER FESTIVAL · 8:52 PM", fade_in(F.u, .1), "ffd24a")
    big_word(c, W - 360, 300, "3,000 PEOPLE", "ffffff", fade_in(F.u, .8), 64)


@S("c10_n1", "waiting")
def j02_wait(F):
    c = F.set("bridge", (1100, 860, 1.6))
    bridge_crowd(F, 500, 1800, 8, seed=320, hud_s=.75)
    c = F.screen(); tag(c, 1500, 150, "FIREWORKS · 9:00 PM", "ff6aa8", fade_in(F.u, .3), 40)


@S("c10_n2")
def j03_trio(F):
    """Jay, Zia and Brock walk together across the bridge, friends again, Brock with cotton candy"""
    c = F.set("bridge", (lerp(900, 1300, F.p), 860, 1.5))
    walker(F, ZIA, 700, 1150, DECK - 6, expr="happy")
    walker(F, JAY, 850, 1300, DECK + 8, expr="happy", look=(1, -.2))
    rb, x = walker(F, BROCK, 1000, 1450, DECK + 16, expr="happy")
    c.new_path(); c.arc(rb["hands"]["ra"][0] + 10, rb["hands"]["ra"][1] - 60, 34, 0, 7); fill(c, C("ffb0d8")); line(c, [rb["hands"]["ra"], (rb["hands"]["ra"][0] + 10, rb["hands"]["ra"][1] - 30)], C("e8e4da"), 4)


@S("c10_n2", "one")
def j04_one(F):
    c = F.set("bridge", (1250, 820, 1.75))
    bridge_crowd(F, 900, 1600, 5, seed=330, red=lambda i: 1. if i == 332 and F.u > .2 else 0., hud_s=.85)


@S("c10_n2", "ten")
def j05_ten(F):
    c = F.set("bridge", (1250, 820, 1.4))
    order = {330 + k: abs(k - 4) for k in range(9)}
    bridge_crowd(F, 650, 1850, 9, seed=330, red=lambda i: clamp((F.u - order[i] * .12) / .15), hud_s=.75)


@S("c10_n2", "hundreds")
def j06_all(F):
    """wide: the whole bridge — hundreds of tiny red panels flash on, left and right from the middle"""
    c = F.set("bridge", (1200, 700, 1.0), (1200, 700, 1.04))
    bridge_crowd(F, 100, 2300, 20, seed=340, huds=False)
    r = random.Random(5)
    for k in range(160):
        x = r.uniform(60, 2340); y = r.uniform(640, 720); dl = abs(x - 1200) / 1200 * 1.2
        if F.u > dl:
            fl = .6 + .4 * (math.sin(F.t * 12 + k) > 0)
            c.new_path(); rrect(c, x - 26, y - 14, 52, 26, 6); c.set_source_rgba(.5, .05, .08, .85 * fl); c.fill_preserve(); c.set_source_rgba(1, .3, .3, fl); c.set_line_width(2); c.stroke()
    red_sky(F, ramp(F.u, .3, 1.2))


@S("c10_n2", "danger")
def j07_jay(F):
    c = F.set("bridge", cu(1200, DECK, 2.2), cu(1200, DECK, 2.35))
    r = F.ch(JAY, 1200, DECK, dict(face=0, expr="shock", la=(.3, .4), ra=(.3, .4), look=(math.sin(F.t * 4) * .8, -.5)))
    eye_glow(F, r, 1, "ff4a4a")
    red_sky(F, 1)
    c = F.screen(); big_word(c, W / 2, 200, "3,000 × DANGER", "ff5a5a", fade_in(F.u, .1), 100, scale=1 + .06 * math.sin(F.t * 10))


@S("c10_jay7")
def j08_grab(F):
    c = F.set("bridge", (1250, 840, 1.6))
    F.ch(ZIA, 1050, DECK, dict(face=1, expr="worried", look=(1, -.2), la=DOWN, ra_to=(1130, DECK - 175)))
    F.ch(JAY, 1250, DECK, dict(face=1, expr="angry", mouth="open", la_to=(1140, DECK - 178), ra=(2.4 + .1 * math.sin(F.t * 9), .3), look=(1, -.3)))
    F.ch(BROCK, 1470, DECK, dict(face=-1, expr="shock", la=DOWN, ra=DOWN, look=(-1, 0)))
    red_sky(F, .7)


@S("c10_engineer1")
def j09_engineer(F):
    c = F.set("bridge", (1300, 770, 1.5))
    r = F.ch(ENGINEER, 1420, DECK, dict(face=-1, expr="smug", ra_to=(1450, DECK - 220), la=(1.3 + .4 * math.sin(F.t * 3), 1.4), look=(-1, 0)))
    c.new_path(); rrect(c, r["hands"]["ra"][0] - 10, r["hands"]["ra"][1] - 70, 70, 90, 6); fill(c, C("c8a070")); c.rectangle(r["hands"]["ra"][0] - 4, r["hands"]["ra"][1] - 60, 58, 70); fill(c, (1, 1, 1))
    F.ch(JAY, 1150, DECK, dict(face=1, expr="angry", ra=(1.55, .1), la=DOWN, look=(1, -.3)))
    hud_on(F, r, info("Mr. Hale", 52, 90, 45, 112, 40, "Hasn't climbed the cables in 3 years."), s=.8, rows=6, pop=clamp((F.u - .5) / .3))


@S("c10_n4")
def j10_police(F):
    c = F.set("bridge", (1250, 830, 1.6))
    lg = abs(math.sin(F.t * 6))
    F.ch(POLICE, 1400, DECK, dict(face=-1, expr="happy", mouth="open", la=(.4, .4), ra_to=(1410, DECK - 200), bob=-4 * lg, look=(-1, 0)))
    F.ch(JAY, 1170, DECK, dict(face=1, expr="worried", ra_to=(1240, DECK - 230), la=(1.3, .9), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.2, scr="ff6a6a")}))


@S("c10_n4", "mayor")
def j11_mayor(F):
    c = F.set("bridge", (1300, 800, 1.55))
    c.rectangle(1150, DECK - 90, 500, 90); fill(c, C("3a3a44")); c.rectangle(1150, DECK - 96, 500, 12); fill(c, C("c83a3a"))
    lg = abs(math.sin(F.t * 6))
    r = F.ch(MAYOR, 1400, DECK - 90, dict(face=-1, expr="happy", mouth="open", ra_to=(1430, DECK - 90 - 250), la=(.3, .3), bob=-4 * lg))
    line(c, [r["hands"]["ra"], (r["hands"]["ra"][0] - 4, r["hands"]["ra"][1] - 50)], C("2a2a30"), 8)
    F.ch(JAY, 1000, DECK, dict(face=1, expr="angry", ra=(2.4, .3), la=DOWN, look=(1, -.6)))
    for k in range(2): F.ch(extra(350 + k, 340), 1750 + k * 150, DECK, dict(face=-1, expr="happy", la=DOWN, ra=DOWN, bob=-3 * lg))


@S("c10_n3")
def j12_clock(F):
    c = F.dark((.05, .03, .08)); r = random.Random(1)
    mm = 8 * 60 - int(F.u * 10)
    font(c, 260); s = f"{mm // 60:02d}:{mm % 60:02d}"; text(c, s, W / 2 - tw(c, s) / 2, H / 2 + 80, C("ff5a5a"))
    tag(c, W / 2, H / 2 - 220, "FIREWORKS START IN", "ffd24a", 1, 44)
    glow(c, W / 2, H / 2, 600, "ff3a3a", .15 + .05 * math.sin(F.t * 8))


@S("c10_n3", "idea")
def j13_search(F):
    """Jay spins around looking at the towers, the deck, the cables — what will break?"""
    c = F.set("bridge", (lerp(700, 1700, F.p), 700, 1.5))
    lk = math.sin(F.t * 3)
    F.ch(JAY, lerp(800, 1600, F.p), DECK, dict(face=1 if lk > 0 else -1, expr="worried", look=(lk, -1), la=DOWN, ra=DOWN))
    for k in range(4): c = F.c; tag(c, 700 + k * 380, 520 + (k % 2) * 80, "?", "ffd24a", .8, 60)
    red_sky(F, .6)


# ================================================================ c11 deep look
@S("c11_n1")
def k01_close(F):
    c = F.set("bridge", cu(1200, DECK, 2.6), cu(1200, DECK, 2.8))
    shut = F.u < F.D * .55
    r = F.ch(JAY, 1200, DECK, dict(face=0, expr="determined" if not shut else "neutral", blink=1 if shut else 0, la=(.3, .4), ra=(.3, .4), look=(0, -1)))
    if not shut: eye_glow(F, r, 1.5, "7ad8ff"); glow(c, r["head"][0], r["head"][1], 200, "7ad8ff", .25)


@S("c11_n1", "bridge")
def k02_tilt(F):
    """camera tilts up from the deck to the tower and the cables, a blue scan line sweeps"""
    c = F.set("bridge", (1750, lerp(820, 480, F.p), 1.45))
    y = lerp(1100, 260, ramp(F.u, .1, F.D)); line(c, [(500, y), (2400, y)], (.5, .9, 1, .8), 6); glow(c, 1500, y, 300, "7ad8ff", .25)


@S("c11_n2")
def k03_burn(F):
    """Jay straining, red heat around his head, his own HP bar overlay drops 70 → 60 → 50 on the words"""
    c = F.set("bridge", cu(1200, DECK, 2.4), cu(1200, DECK, 2.5))
    shake(F, 5, 0, F.D)
    r = F.ch(JAY, 1200, DECK, dict(face=0, expr="angry", la=(.4, .8), ra=(.4, .8), look=(0, -1)))
    eye_glow(F, r, 1.5); glow(c, r["head"][0], r["head"][1], 240, "ff6a3a", .3 + .1 * math.sin(F.t * 9))
    hp = 70
    for w, v in (("seventy", 70), ("sixty", 60), ("fifty", 50)):
        if F.t >= tw_("c11_n2", w): hp = v
    hp = hp if F.t >= tw_("c11_n2", "seventy") else lerp(100, 70, ramp(F.u, 0, 1.5))
    c = F.screen(); hud(c, 1500, 420, info("Jay", 14, hp, 20, 118, 40), s=1.3, t=F.t, rows=2)


@S("c11_n2", "giant")
def k04_giant(F):
    c = F.set("bridge", (1200, 640, 1.0), (1200, 620, 1.04))
    bridge_crowd(F, 100, 2300, 18, seed=360, huds=False)
    bridge_panel(c, 1200, 560, F.t, rows=1, a=ramp(F.u, .3, 1.6), pop=ramp(F.u, .3, 1.6))
    red_sky(F, .5)


@S("c11_n3")
def k05_rows(F):
    c = F.set("bridge", (1200, 560, 1.1))
    rows = 1
    for w, rv in (("level", 2), ("health", 3), ("weak", 5)):
        if F.t >= tw_("c11_n3", w): rows = rv
    bridge_panel(c, 1200, 600, F.t, rows=rows)
    red_sky(F, .5)


@S("c11_n3", "weak")
def k06_cable(F):
    """zoom to hanger #9: red, frayed, a strand pops"""
    c = F.set("bridge", (CAB9, 700, 2.2), (CAB9, 690, 2.4))
    cable9(c, F.t, red=1)
    for k in range(5):
        a = -1 + k * .5; line(c, [(CAB9, 740), (CAB9 + math.cos(a) * 26, 740 + math.sin(a) * 26 - 10)], C("c8a080"), 3)
    c = F.screen(); tag(c, 1250, 300, "CABLE #9 · 2 OF 7 STRANDS LEFT", "ff5a5a", fade_in(F.u, .3), 40)


@S("c11_zia4")
def k07_blood(F):
    c = F.set("bridge", (1150, 800, 2.0))
    r = F.ch(JAY, 1200, DECK, dict(face=0, expr="angry", la=(.3, .4), ra=(.3, .4), look=(0, -1)))
    nosebleed(c, r)
    F.ch(ZIA, 1050, DECK, dict(face=1, expr="worried", mouth="open", ra_to=(1160, DECK - 260), la=(.4, .6), look=(1, -.1)))


@S("c11_jay8")
def k08_orders(F):
    c = F.set("bridge", (1250, 820, 1.6))
    F.ch(ZIA, 1000, DECK, dict(face=1, expr="determined", la=DOWN, ra=DOWN, look=(1, 0)))
    r = F.ch(JAY, 1220, DECK, dict(face=1, expr="angry", mouth="open", ra=(2.3, .2), la=(.9 + .3 * math.sin(F.t * 6), 1.2)))
    nosebleed(c, r)
    F.ch(BROCK, 1480, DECK, dict(face=-1, expr="determined", la=DOWN, ra=DOWN, look=(-1, 0)))


@S("c11_brock3")
def k09_brock(F):
    c = F.set("bridge", (1250, 780, 1.55))
    c.rectangle(1050, DECK - 90, 450, 90); fill(c, C("3a3a44")); c.rectangle(1050, DECK - 96, 450, 12); fill(c, C("c83a3a"))
    r = F.ch(BROCK, 1250, DECK - 90, dict(face=0, expr="angry", mouth="open", la=(2.3 + .2 * math.sin(F.t * 10), .3), ra=(2.3 - .2 * math.sin(F.t * 10), .3), look=(-.8, 0)))
    for k in range(3): c.new_path(); c.arc(r["head"][0] - 80, r["head"][1] + 10, 50 + k * 40 + (F.t * 120) % 40, 2.4, 3.9); c.set_source_rgba(1, 1, 1, .5 - k * .12); c.set_line_width(5); c.stroke()
    crowd_row(F, [500, 650, 800, 1700, 1850], DECK + 20, seed=370, faces=[1, 1, 1, -1, -1], expr="shock")


@S("c11_zia6")
def k10_zia_mic(F):
    c = F.set("bridge", (1250, 790, 1.7))
    c.rectangle(1050, DECK - 90, 450, 90); fill(c, C("3a3a44")); c.rectangle(1050, DECK - 96, 450, 12); fill(c, C("c83a3a"))
    r = F.ch(ZIA, 1250, DECK - 90, dict(face=0, expr="angry", mouth="open", ra_to=(1300, DECK - 90 - 215), la=(2.3 + .2 * math.sin(F.t * 8), .4), look=(-.6, 0)))
    line(c, [r["hands"]["ra"], (r["hands"]["ra"][0] + 4, r["hands"]["ra"][1] - 50)], C("2a2a30"), 8); c.new_path(); c.arc(r["hands"]["ra"][0] + 5, r["hands"]["ra"][1] - 62, 14, 0, 7); fill(c, C("8a8e96"))


@S("c11_n4")
def k11_run(F):
    """everyone runs left off the bridge; ON BRIDGE counter drops"""
    c = F.set("bridge", (lerp(1500, 1000, F.p), 760, 1.15))
    bridge_crowd(F, 700, 2300, 16, seed=380, run=ramp(F.u, 0, F.D), huds=False)
    c = F.screen()
    v = 3000
    for w, val in (("two", 2000), ("five", 2500)):
        pass
    n = int(3000 * (1 - ramp(F.u, 0, F.D * .95)))
    tag(c, 1550, 160, f"ON THE BRIDGE: {n:,}", "ffd24a", 1, 46)


@S("c11_n4", "last")
def k12_family(F):
    c = F.set("bridge", (420, 820, 1.6))
    q = ramp(F.u, 0, F.D * .8); x = lerp(700, 260, q)
    F.ch(extra(390, 380), x, DECK, walk_pose(440 * q, -1, 380, run=True, expr="worried", ra_to=(x + 40, DECK - 180)))
    F.ch(extra(391, 230), x + 70, DECK, walk_pose(440 * q, -1, 230, run=True, expr="shock", la_to=(x + 40, DECK - 178)), 230)
    c = F.screen(); tag(c, 1450, 160, "ON THE BRIDGE: 0", "8aff7a", fade_in(F.u, F.D * .7), 46)


@S("c11_n5")
def k13_snap(F):
    c = F.set("bridge", (CAB9, 720, 2.0))
    t0 = .5
    if F.u < t0: cable9(c, F.t, red=1)
    else: cable9(c, F.t, red=1, snap=F.u - t0); shake(F, 16, t0, t0 + .5)
    flash(F, t0, .15)


@S("c11_n5", "middle")
def k14_fall(F):
    c = F.set("bridge", (1200, 760, 1.0), (1200, 800, 1.05))
    snapped_bridge(c, F.u, .1)
    shake(F, 14, .1, 1.4)
    for k in range(6): F.ch(extra(400 + k, 340), 150 + k * 90, DECK, dict(face=1, expr="shock", la=(2.6, .5) if k % 2 else DOWN, ra=DOWN))
    for k in range(4): F.ch(extra(410 + k, 340), 1980 + k * 100, DECK, dict(face=-1, expr="shock", la=DOWN, ra=(2.5, .5) if k % 2 else DOWN))


@S("c11_n5", "empty")
def k15_empty(F):
    c = F.set("bridge", (1200, 800, 1.2))
    snapped_bridge(c, 3., 0)
    c = F.screen(); big_word(c, W / 2, 200, "0 PEOPLE ON IT", "8aff7a", fade_in(F.u, .2), 100)


@S("c11_n6")
def k16_green(F):
    """the crowd on the shore, panels flip green; fireworks go up after all"""
    c = F.set("bridge", (420, 800, 1.5))
    for k in range(3): firework(c, 200 + k * 250, 300 + (k % 2) * 80, F.u, .3 + k * .4, ["ffd24a", "8aff7a", "7ad8ff"][k], 160, seed=k)
    ppl = [(420 + k, 120 + k * 120, DECK - 10 + (k % 2) * 30, dict(face=1, expr="happy", la=(2.5, .4) if k % 2 else DOWN, ra=DOWN)) for k in range(7)]
    crowd_people(F, ppl, red_fn=lambda i: 1 - clamp((F.u - .2 - (i - 420) * .1) / .2), hud_s=.8)


@S("c11_n6", "yours")
def k17_gray(F):
    """Jay collapses; Zia catches him; his panel turns gray"""
    c = F.set("bridge", (1250, 860, 1.7))
    q = ramp(F.u, 0, .8)
    r = F.ch(JAY, 1250, DECK, dict(face=1, expr="tired", blink=1, rot=(-1.1 * q, (1250, DECK)), la=(.6, .3), ra=(.4, .3), noshadow=1))
    F.ch(ZIA, 1050, DECK, dict(face=1, expr="worried", mouth="open", la_to=(r["head"][0] - 20, r["head"][1] + 60), ra_to=(r["head"][0] - 40, r["head"][1] + 120), lean=.2 * q))
    hud(c, 1250, DECK - 420, info("Jay", 14, 0, 20, 118, 40), s=.85, t=F.t, rows=2, gray=1)


# ================================================================ c12 payoff
def hosp_jay(F, expr="tired", blink=0):
    c = F.c; c.save(); c.translate(2240, 0); c.scale(-1, 1); hospital_bed(c, 820, 1420, YF); c.restore()
    in_bed(F, JAY, 1330, YF - 146, p=dict(expr=expr, blink=blink), col="dce6f0", h=350)


@S("c12_n1")
def l01_wake(F):
    c = F.set("hospital", (1250, 830, 1.5))
    hosp_jay(F, "tired" if F.u > F.D * .3 else "neutral", blink=1 if F.u < F.D * .3 else 0)
    sit_side(F, MOM, 1560, YF, -1, p=dict(expr="happy", la_to=(1420, YF - 160), ra=DOWN))
    c = F.screen(); stamp(c, "CITY HOSPITAL · NEXT DAY", fade_in(F.u, .1), "8ad8ff")


@S("c12_n1", "brock")
def l02_brock(F):
    c = F.set("hospital", (1100, 820, 1.45))
    hosp_jay(F, "happy")
    r = F.ch(BROCK, 750, YF, dict(face=1, expr="happy", ra_to=(860, YF - 220), la=DOWN))
    sandwich(c, r["hands"]["ra"][0] + 20, r["hands"]["ra"][1] - 16, .9)


@S("c12_n1", "zia")
def l03_robot(F):
    c = F.set("hospital", (1500, 820, 1.45))
    hosp_jay(F, "happy")
    robot(c, 1900, YF, .8, F.t)
    F.ch(ZIA, 1700, YF, dict(face=-1, expr="happy", la=(1.3, .6), ra=DOWN, look=(-1, 0)))


@S("c12_n1b")
def l04_drawing(F):
    """crayon drawing: Jay with panels, 'MY HERO' + Brock's sister's name"""
    c = F.dark((.1, .08, .06)); c.rectangle(0, 0, W, H); fill(c, C("8a6a4a"))
    c.save(); c.translate(W / 2, H / 2 - 30); c.rotate(-.03 + .01 * math.sin(F.t)); c.new_path(); rrect(c, -480, -330, 960, 640, 8); fill(c, C("fbf8ee"))
    def crayon(pts, col, w=10): line(c, pts, C(col), w)
    crayon([(-60, 60), (-60, -60)], "f08a2c", 40); c.new_path(); c.arc(-60, -110, 50, 0, 7); fill(c, C("2a2a2a"))
    crayon([(-60, 60), (-90, 180)], "2a3a6a"); crayon([(-60, 60), (-30, 180)], "2a3a6a")
    crayon([(-60, -30), (-140, -100)], "f08a2c", 14); crayon([(-60, -30), (20, -100)], "f08a2c", 14)
    crayon([(140, 60), (140, -40)], "2a2a2a", 46); c.new_path(); c.arc(140, -90, 52, 0, 7); fill(c, C("2a2a2a")); crayon([(80, 90), (200, 90)], "c83a3a", 12)
    crayon([(300, 120), (300, 20)], "e86a9a", 30); c.new_path(); c.arc(300, -20, 36, 0, 7); fill(c, C("2a2a2a"))
    for k in range(3): c.new_path(); rrect(c, -150 + k * 160, -250, 120, 60, 10); c.set_source_rgb(*C("3ab0e8")); c.set_line_width(6); c.stroke()
    font(c, 70); text(c, "MY HERO", -170, 270, C("e83a3a")); font(c, 34); text(c, "love, Mia (6)", 180, 280, C("3a6ad8"))
    hearts(c, 380, -220, F.t, 3, 1.4)
    c.restore()


@S("c12_n1b", "mister")
def l05_kai(F):
    """phone video: Kai at the stadium track waving his gold medal"""
    c = F.dark((.04, .04, .07))
    def scr(c_, x, y, w, h):
        def cast(c2):
            r = draw_char(c2, _K, 1200, 1100, 372, dict(face=0, expr="happy", mouth="open", ra=(2.6 + .2 * math.sin(F.t * 5), .5), la=(.3, .3)), F.t)
            medal(c2, r["hands"]["ra"][0], r["hands"]["ra"][1] + 10, 1.4)
        mini_scene(c_, x, y + 100, w, h - 200, "field", cast, (1200, 900, 3.6))
        font(c_, 24); text(c_, "Mister Kai · video message", x + 24, y + h - 60, (1, 1, 1))
    phone_screen(c, F.t, scr)


@S("c12_zia5")
def l06_zia(F):
    c = F.set("hospital", cu(1700, YF, 2.1, 342), cu(1700, YF, 2.2, 342))
    F.ch(ZIA, 1700, YF, dict(face=-1, expr="angry" if F.u < F.D * .5 else "happy", ra=(1.5 + .2 * math.sin(F.t * 8), .3) if F.u < F.D * .5 else DOWN, la=DOWN, look=(-1, 0)))


@S("c12_n2")
def l07_proud(F):
    c = F.set("hospital", (1650, 790, 1.6))
    r = F.ch(ZIA, 1700, YF, dict(face=-1, expr="happy", la=DOWN, ra=DOWN, look=(-1, .2)))
    sec = "Proud of her best friend." if F.t >= tw_("c12_n2", "proud") else "Thinks Jay forgot about her."
    hud_on(F, r, ZIAI | dict(secret=sec, hp=100, luck=12), s=.85, rows=6)
    if F.t >= tw_("c12_n2", "proud"): hearts(c, r["head"][0] + 160, r["head"][1] - 100, F.t, 2)


@S("c12_n3")
def l08_levelup(F):
    c = F.set("hospital", (1250, 790, 1.55))
    hosp_jay(F, "happy")
    sit_side(F, MOM, 1560, YF, -1, p=dict(expr="happy", la_to=(1420, YF - 160), ra=DOWN))
    lu = F.t >= tw_("c12_n3", "fifteen")
    hud(c, 1060, YF - 330, info("Jay", 15 if lu else 14, 100 if F.t >= tw_("c12_n3", "health") else 50, 20, 118, 40,
                                "Not lonely anymore." if F.t >= tw_("c12_n3", "secret") else None), s=.85, t=F.t, rows=6 if F.t >= tw_("c12_n3", "secret") else 2)
    if lu:
        q = fade_in(F.t, tw_("c12_n3", "fifteen"), .5)
        c = F.screen(); big_word(c, W / 2, 180, "LEVEL UP!", "ffd24a", q, 120, scale=1 + .2 * (1 - q))


# ================================================================ c13 cliffhanger
@S("c13_n1")
def m01_door(F):
    c = F.set("classroom", (1250, 830, 1.45))
    for k, x in enumerate((750, 1000)): sit_desk(F, extra(430 + k, 330), x, YF, p=dict(expr="neutral", look=(1, 0)))
    sit_desk(F, JAY, 1250, YF, p=dict(expr="neutral", look=(1, 0)))
    rn, x = walker(F, NOVA, 1950, 1600, YF, t1=F.D * .8, expr="neutral")
    c = F.screen(); stamp(c, "ONE WEEK LATER", fade_in(F.u, .1), "ffd24a")


@S("c13_n1", "look")
def m02_empty(F):
    """above Nova's head: an empty, glitching panel — no name, no level"""
    c = F.set("classroom", (1600, 760, 1.8))
    r = F.ch(NOVA, 1600, YF, dict(face=-1, expr="neutral", la=DOWN, ra=DOWN, look=(-1, 0)))
    hx, ty = r["head"][0], r["top"] - 30; rr = random.Random(int(F.t * 15))
    c.save(); c.translate(rr.uniform(-6, 6) * (rr.random() < .3), 0)
    c.new_path(); rrect(c, hx - 150, ty - 160, 300, 140, 14); c.set_source_rgba(.04, .07, .16, .8); c.fill_preserve(); c.set_source_rgba(.6, .5, 1, .9); c.set_line_width(3); c.stroke()
    for k in range(6): y = ty - 150 + rr.uniform(0, 120); c.rectangle(hx - 145, y, 290, rr.uniform(2, 8)); c.set_source_rgba(.7, .6, 1, .3); c.fill()
    font(c, 40); text(c, "? ? ?", hx - 55, ty - 75, (.85, .8, 1)); c.restore()


@S("c13_n1", "nothing", n=2)
def m03_nothing(F):
    c = F.set("classroom", cu(1250, YF, 2.2, 350), cu(1250, YF, 2.35, 350))
    sit_desk(F, JAY, 1250, YF, p=dict(expr="shock", look=(1, -.6)))


@S("c13_n2")
def m04_sit(F):
    c = F.set("classroom", (1380, 830, 1.65))
    sit_desk(F, JAY, 1250, YF, p=dict(expr="worried", look=(1, 0)))
    lean = ramp(F.u, F.D * .5, F.D)
    sit_desk(F, NOVA, 1520, YF, p=dict(expr="smug", lean=-.18 * lean, look=(-1, 0)))


@S("c13_nova1")
def m05_nova(F):
    c = F.set("classroom", cu(1520, YF, 2.3, 345), cu(1520, YF, 2.45, 345))
    r = sit_desk(F, NOVA, 1520, YF, p=dict(face=0, expr="smug", lean=-.1, look=(-1, 0)))
    eye_glow(F, r, 1.3, "b07aff")


@S("c13_nova1", "level")
def m06_two(F):
    """Nova's panel flickers for one frame: LEVEL 2 — then gone; Jay's own panel appears above him"""
    c = F.set("classroom", (1380, 800, 1.6))
    rj = sit_desk(F, JAY, 1250, YF, p=dict(expr="shock", look=(1, 0)))
    rn = sit_desk(F, NOVA, 1520, YF, p=dict(expr="smug", lean=-.12, look=(-1, 0)))
    eye_glow(F, rn, 1.3, "b07aff")
    hud(c, rj["head"][0], rj["top"] - 6, info("Jay", 15, 100, 20, 118, 40), s=.7, t=F.t, rows=2)
    if int(F.t * 6) % 5 == 0: tag(c, rn["head"][0], rn["top"] - 60, "LEVEL 2 · LOCKED", "b07aff", .9, 28)


@S("c13_n4")
def m07_q(F):
    c = F.set("classroom", (1380, 800, 1.5))
    sit_desk(F, JAY, 1250, YF, p=dict(expr="worried", look=(1, 0)))
    rn = sit_desk(F, NOVA, 1520, YF, p=dict(expr="smug", look=(-1, 0)))
    for k, w in enumerate(("who", "level", "panel")):
        if F.t >= tw_("c13_n4", w): big_word(F.screen(), 420 + k * 540, 180, "?", ["b07aff", "7ad8ff", "ffd24a"][k], fade_in(F.t, tw_("c13_n4", w)), 160)


@S("c13_n4", "tell")
def m08_end(F):
    c = F.dark((.04, .05, .1))
    hud(c, W / 2, 760, info("YOU", "?", 100, None, None, None, "?"), s=2.2, t=F.t, rows=2, pop=fade_in(F.u, .1, .4))
    big_word(c, W / 2, 170, "WHAT WOULD YOUR PANEL SAY?", "ffd24a", fade_in(F.u, .2), 84, rot=0)
    tag(c, W / 2, 860, "COMMENT BELOW ↓", "8aff7a", fade_in(F.u, .6), 40)
    tag(c, W / 2, 940, "PART 2 · SUBSCRIBE", "ff5a8a", fade_in(F.t, tw_("c13_n4", "subscribe")), 40)
    F.capy = 1040
