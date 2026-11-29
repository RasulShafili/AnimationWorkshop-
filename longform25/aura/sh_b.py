"""Chapters c05–c08: going viral, escalation, the rival, the aura duel."""
from shlib import *


# ============================================================ c05 the internet
@S("c05_n1")
def c05_film(F):
    c = F.set("school_gate", (1300, 840, 1.45), (1300, 840, 1.55))
    F.ch(MAX, 1150, 1120, dict(face=1, kneel=1, expr="neutral", look=(.3, .8), ra_to=(1235, 1105), la_to=(1210, 1110)))
    fan = extra(51)
    F.ch(fan, 1620, 1110, dict(face=-1, expr="shock", ra=(1.25, 1.0), hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.3, rec=True)}))
    c = F.screen(); tag(c, 1450, 220, "● REC", "ff5a5a", fade_in(F.u, .3))
    tag(c, 420, 140, "3:00 PM", "ffd24a", fade_in(F.u, .1))


def _video_screen(F, views):
    def fn(c, x, y, w, h):
        c.rectangle(x, y, w, h); fill(c, C("101014"))
        mini_scene(c, x, y + 120, w, w * 9 / 16, "school_gate", lambda c_: draw_char(c_, MAX, 1200, 1120, None, dict(face=1, kneel=1, ra_to=(1285, 1105), la_to=(1260, 1110)), F.t), (1200, 900, 1.8))
        font(c, 30); text(c, "guy ties shoe with insane aura", x + 24, y + 120 + w * 9 / 16 + 50, (1, 1, 1))
        font(c, 26); text(c, views + " views", x + 24, y + 120 + w * 9 / 16 + 92, (.7, .7, .75))
        for k in range(5):
            yy = y + 120 + w * 9 / 16 + 150 + k * 100; c.new_path(); c.arc(x + 50, yy, 26, 0, 7); fill(c, C(EXTRA_COLS[k]))
            c.new_path(); rrect(c, x + 90, yy - 22, 200 + (k % 3) * 40, 44, 12); fill(c, C("2a2a32"))
    return fn


@S("c05_n1", "by", 2)
def c05_views(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    v = counter_val(F.t, tw_("c05_n1", "four"), tw_("c05_n1", "views", end=True), 120, 10_000_000)
    phone_screen(c, F.t, _video_screen(F, v), scale=1.0)
    tag(c, 1450, 300, "10,000,000 VIEWS", "c6ff4a", fade_in(F.t, tw_("c05_n1", "views")), size=40)


@S("c05_n1", "the", 2)
def c05_comments(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    cm = ["aura", "AURA", "aura +∞", "the aura is crazy", "aura", "AURAAAA", "aura.", "+1000 aura", "aura", "unreal aura"]
    def fn(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("101014"))
        off = F.u * 160
        for k, s_ in enumerate(cm * 2):
            yy = y + 190 + k * 92 - off
            if yy < y + 100 or yy > y + h: continue
            c_.new_path(); c_.arc(x + 50, yy, 24, 0, 7); fill(c_, C(EXTRA_COLS[k % 12])); font(c_, 30); text(c_, s_, x + 92, yy + 10, (.95, .95, 1))
        c_.rectangle(x, y, w, 130); fill(c_, C("101014")); line(c_, [(x, y + 130), (x + w, y + 130)], (1, 1, 1, .15), 2)
        font(c_, 34); text(c_, "Comments  52K", x + 24, y + 100, (1, 1, 1))
    phone_screen(c, F.t, fn)
    big_word(c, 1480, 520, "AURA.", "c6ff4a", fade_in(F.t, tw_("c05_n1", "aura")), size=110)


@S("c05_n2")
def c05_world(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    def brazil(c_):
        from props import bush as b_
        draw_char(c_, extra(60), 1200, 1120, None, dict(face=1, kneel=1, ra_to=(1285, 1105), la_to=(1260, 1110), expr="smug"), F.t)
    def japan(c_):
        br = .5 + .5 * math.sin(F.t * 2.5)
        draw_char(c_, extra(61), 1200, 1120, None, dict(face=0, expr="smug" if br > .5 else "neutral", la=(.3 + .5 * br, .2), ra=(.3 + .5 * br, .2), mouth="o" if br > .6 else None), F.t)
    jp = F.t > tw_("c05_n2", "japan") - .2
    mini_scene(c, 40, 170, 900, 506, "street", brazil, (1200, 880, 1.6))
    if jp: mini_scene(c, 980, 170, 900, 506, "school_gate", japan, (1200, 880, 1.6))
    for x, lb, on in ((490, "BRAZIL", True), (1430, "JAPAN", jp)):
        if on: tag(c, x, 750, lb, "ffd24a", 1, size=44)
    F.capy = 960


@S("c05_lily1")
def c05_sorry(F):
    c = F.set("street", (1300, 840, 1.45))
    F.ch(LILY, 1480, 1060, dict(face=-1, expr="worried", la_to=(1450, 1060 - .52 * 345), ra_to=(1470, 1060 - .55 * 345), tilt=-.05))
    F.ch(MAX, 1120, 1070, dict(face=1, expr="happy"))
    if F.t > tw_("c05_lily1", "sun"):
        a = fade_in(F.t, tw_("c05_lily1", "sun"))
        c = F.screen(); c.push_group(); c.new_path(); c.arc(1500, 260, 110, 0, 7); fill(c, C("ffd24a"))
        for k in range(12): a_ = k * .52; line(c, [(1500 + math.cos(a_) * 125, 260 + math.sin(a_) * 125), (1500 + math.cos(a_) * 160, 260 + math.sin(a_) * 160)], C("ffd24a"), 8)
        if F.t > tw_("c05_lily1", "hoodie"): c.new_path(); c.arc(1500, 260, 118, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*C("3b6fd6")); c.set_line_width(40); c.stroke()
        c.new_path(); c.arc(1470, 250, 10, 0, 7); c.arc(1530, 250, 10, 0, 7); fill(c, INK); c.pop_group_to_source(); c.paint_with_alpha(a)


@S("c05_n2b")
def c05_calls(F):
    c = F.dark((.05, .05, .09)); c.restore(); c.save()
    n = counter_val(F.t, F.t - F.u, F.t - F.u + 1.2, 1, 900)
    def fn(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("1a1d2a")); font(c_, 90); text(c_, "9:41", x + 120, y + 200, (1, 1, 1))
        c_.new_path(); rrect(c_, x + 20, y + 280, w - 40, 120, 22); fill(c_, (1, 1, 1, .15)); font(c_, 34); text(c_, n + " missed calls", x + 50, y + 355, (1, 1, 1))
        for k, nm in enumerate(("Grandma", "Grandma", "Grandma")):
            if F.t > tw_("c05_n2b", "three") + k * .25:
                c_.new_path(); rrect(c_, x + 20, y + 430 + k * 130, w - 40, 110, 22); fill(c_, (1, 1, 1, .12)); font(c_, 32); text(c_, "Missed call: " + nm, x + 50, y + 495 + k * 130, C("ff8a8a"))
    phone_screen(c, F.t, fn, cx=W / 2 - 300)
    if F.t > tw_("c05_n2b", "she") - .1:
        g = Ch("GRANDMA", 330, "8a6ab0", "6a4a90", "3a3a48", "6a4a3a", "bun", "d8d8d8", extra={"glasses": 1, "cardigan": 1})
        c.save(); c.translate(1000, -560); c.scale(1.6, 1.6)
        draw_char(c, g, 300, 1000, None, dict(face=-1, expr="raised", ra_to=(250, 760), la=DOWN, hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.4)}), F.t); c.restore()
        callout(c, (1480, 560), [(1600, 250, "AURA = VITAMIN?")], fade_in(F.t, tw_("c05_n2b", "vitamin") - .4))


@S("c05_n3")
def c05_news(F):
    c = F.dark((.04, .04, .07)); c.restore(); c.save()
    def fn(c_, x, y, w, h):
        g = cairo.LinearGradient(x, y, x, y + h); g.add_color_stop_rgb(0, *C("1a3a7a")); g.add_color_stop_rgb(1, *C("0a1a3a")); c_.rectangle(x, y, w, h); c_.set_source(g); c_.fill()
        for k in range(8): line(c_, [(x + k * 180, y), (x + k * 180 - 200, y + h)], (1, 1, 1, .05), 30)
        anchor = Ch("ANCHOR", 360, "2a2a3a", "1a1a2a", "2a2a30", "2a2a2a", "slick" if False else "short", "3a2a1a", extra={"tie": "c83a3a"})
        c_.save(); c_.translate(x + w * .3, y + h * .98); c_.scale(1.4, 1.4)
        draw_char(c_, anchor, 0, 0, None, dict(face=0, expr="raised", talk=1, la=(.3, .4), ra=(.3, .4)), F.t); c_.restore()
        c_.rectangle(x, y + h * .74, w, h * .26); fill(c_, C("1a1a22"))
        c_.rectangle(x, y + h * .74, 300, 64); fill(c_, C("d82a2a")); font(c_, 34); text(c_, "BREAKING", x + 40, y + h * .74 + 46, (1, 1, 1))
        font(c_, 58); text(c_, "THE AURA EPIDEMIC", x + 40, y + h * .74 + 140, (1, 1, 1))
        c_.new_path(); rrect(c_, x + w * .58, y + 90, 420, 260, 10); fill(c_, C("dde4ee"))
        mini_scene(c_, x + w * .58 + 10, y + 100, 400, 240, "school_gate", lambda c2: draw_char(c2, MAX, 1200, 1120, None, dict(face=0, expr="smug"), F.t), (1200, 900, 1.6))
    tv_frame(c, fn)
    F.capy = 1040


@S("c05_n3", "scientists")
def c05_lab(F):
    c = F.set("classroom", (1200, 740, 1.12))
    c.new_path(); rrect(c, 700, 260, 1000, 420, 10); fill(c, C("f4f4f0"))
    line(c, [(760, 640), (1640, 640)], C("3a3a40"), 4); line(c, [(760, 640), (760, 300)], C("3a3a40"), 4)
    q = ramp(F.u, .3, 2.0); pts = [(760 + k * 40, 620 - (k * 6) ** 1.25 * q) for k in range(23)]
    line(c, pts, C("d83a3a"), 6)
    font(c, 40); text(c, "AURA", 790, 350, C("3a3a40"))
    for k, x in enumerate((520, 1850)):
        sci = Ch(f"SCI{k}", 380, "f4f4f4", "d8d8d8", "3a3a48", "2a2a2a", "bald" if k else "bun", "6a4a2a", extra={"glasses": 1})
        F.ch(sci, x, 1110, dict(face=1 if k == 0 else -1, expr="worried", la=(1.4, .2) if k == 0 else DOWN, ra=DOWN if k == 0 else (1.4, .2)))
    if F.t > tw_("c05_n3", "they"):
        c = F.screen(); tag(c, W / 2, 180, "YOU HAVE: ALL OF IT", "c6ff4a", fade_in(F.t, tw_("c05_n3", "all")))


# ============================================================ c06 escalation
@S("c06_n1")
def c06_week2(F):
    x, d = walk_x(F, 700, 1700); c = F.set("school_gate", (1250, 860, 1.25))
    F.ch(MAX, x, 1130, walk_pose(d, 1, HT, expr="neutral"))
    for k in range(14):
        fx = 380 + k * 120; ang = clamp((x - fx) / 260, -1, 1) * .55 if F.t > tw_("c06_n1", "flowers") else .3
        flower(c, fx, 1270, ang, ["e86a8a", "f0c040", "a06ad0", "ff8a5a"][k % 4], 1.9)
    c = F.screen(); big_word(c, W / 2, 200, "WEEK 2", "ffffff", 1 - ramp(F.u, 1.2, 1.6), size=110, rot=0)


@S("c06_n2")
def c06_sneeze(F):
    c = F.set("cafeteria", (1150, 730, 1.25))
    sn = tw_("c06_n2", "sneeze") - (F.t - F.u) + .1
    k_ = pulse(F.u, sn, .25)
    F.ch(MAX, 950, 1120, dict(face=1, expr="tired" if k_ > .3 else "neutral", tilt=.25 * k_, lean=.05 * k_))
    cr = ramp(F.u, sn, sn + .15)
    if cr > 0:
        cx, cy = 1250, 330
        r = random.Random(2)
        for j in range(9):
            a = j * .7 + r.random() * .3; L_ = r.uniform(60, 160) * cr; mx = cx + math.cos(a) * L_ * .5 + r.uniform(-14, 14); my = cy + math.sin(a) * L_ * .5
            line(c, [(cx, cy), (mx, my), (cx + math.cos(a) * L_, cy + math.sin(a) * L_)], (1, 1, 1, .9), 3)
    c = F.screen(); tag(c, 1400, 200, "WINDOW: CRACKED", "ff5a5a", fade_in(F.u, sn + .2))


@S("c06_n2", "you", 2)
def c06_phones(F):
    c = F.set("cafeteria", (1200, 820, 1.15))
    crowd_row(F, [450, 700, 1700, 1950], 1110, seed=3, phones=1., expr="happy")
    F.ch(MAX, 1200, 1130, dict(face=0, expr="happy", mouth="grin"))
    crowd_row(F, [300, 600, 1800, 2100], 1250, seed=4, phones=1., faces=(1, 1, -1, -1), h=380)


@S("c06_n3")
def c06_principal(F):
    c = F.set("hallway", (1350, 820, 1.35))
    F.ch(PRINCIPAL, 1600, 1110, dict(face=-1, expr="neutral", la=HIPS, ra=HIPS))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="worried" if F.t < tw_("c06_n3", "he") else "raised"))
    c = F.screen(); name_card(c, 80, 60, "THE PRINCIPAL", "28 years. zero fun.", a=fade_in(F.u, .2) * (1 - ramp(F.u, 2.6, 3.0)))
    if F.t > tw_("c06_n3", "sign"):
        tag(c, 1300, 280, "SIGN MY TIE?", "ffd24a", fade_in(F.t, tw_("c06_n3", "sign")))


@S("c06_pr1")
def c06_son(F):
    c = F.set("hallway", cu(1450, 1110, 2.1, 395))
    F.ch(PRINCIPAL, 1450, 1110, dict(face=-1, expr="happy", ra_to=(1420, 1110 - .62 * 395), la_to=(1415, 1110 - .5 * 395), hold={"la": lambda c_, hp, a_: line(c_, [hp, (hp[0] - 50, hp[1] - 20)], C("1a1a20"), 8)}), h=395)
    c = F.screen(); tag(c, 600, 300, "SON: 40 YEARS OLD", "c6ff4a", fade_in(F.t, tw_("c06_pr1", "forty")), size=36)


@S("c06_n3b")
def c06_mom_clean(F):
    c = F.set("bedroom", (1300, 860, 1.3))
    cl = ramp(F.t, tw_("c06_n3b", "cleans"), tw_("c06_n3b", "herself", end=True) + .4)
    r = random.Random(7)
    for k in range(9):                                     # mess on the floor disappears as she cleans
        if r.random() > 1 - cl: continue
        x = 900 + k * 110; c.save(); c.translate(x, 1150 + (k % 3) * 20); c.rotate(r.uniform(-.6, .6)); c.new_path(); rrect(c, -40, -18, 80, 36, 10); fill(c, C(EXTRA_COLS[k])); c.restore()
    sweep = math.sin(F.t * 8) * .4 * (cl > 0 and cl < 1)
    th = tw_("c06_n3b", "thanks")
    p = dict(face=1, expr="happy" if F.t > th else ("raised" if F.t < tw_("c06_n3b", "looks") else "shock"), la=(1.0 + sweep, .4), ra=(.9 + sweep, .3))
    if F.t < tw_("c06_n3b", "looks"): p.update(ra=(1.5, .2), la=HIPS, mouth="open")
    if F.t > th: p.update(la_to=(1650 - 10, 1110 - .58 * 385), ra_to=(1650 + 10, 1110 - .58 * 385))
    F.ch(MOM, 1650, 1110, p)
    F.ch(MAX, 1150, 1130, dict(face=1, expr="neutral"))


@S("c06_n4")
def c06_shoes(F):
    c = F.set("bedroom", (1300, 880, 1.3))
    n = int(1 + ramp(F.u, 0, 1.8) * 14)
    for k in range(n):
        col, row = k % 5, k // 5; x = 1350 + col * 120; y = 1150 - row * 80
        c.new_path(); rrect(c, x, y - 70, 110, 70, 6); fill(c, C(["e86a4a", "f4f4f4", "2a2a30", "4a9ae0", "f0c040"][k % 5])); c.rectangle(x + 10, y - 50, 90, 10); fill(c, (1, 1, 1, .6))
    F.ch(MAX, 1100, 1130, dict(face=1, expr="raised"))
    c = F.screen(); tag(c, 1450, 220, "FREE SHOES: " + str(n * 3), "c6ff4a", fade_in(F.u, .3))


@S("c06_n4", "a", 1)
def c06_coach(F):
    c = F.set("field", (1300, 760, 1.3))
    coach = Ch("COACH", 390, "c83a3a", "a82a2a", "2a2a3a", "f4f4f4", "short", "3a2a1a", extra={"cap": "1a3a6a"})
    F.ch(coach, 1550, 1060, dict(face=-1, expr="happy", ra=(1.35, .1), hold={"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 70, hp[1] - 60, 70, 90, 4), fill(c_, (1, 1, 1)))}))
    F.ch(MAX, 1150, 1070, dict(face=1, expr="raised"))
    c = F.screen(); tag(c, W / 2, 200, "FOOTBALLS TOUCHED: 0", "ff5a5a", fade_in(F.t, tw_("c06_n4", "never")))


@S("c06_n5")
def c06_kick(F):
    c = F.set("field", (1200, 700, 1.0))
    tk = tw_("c06_n5", "goes") - (F.t - F.u) - .4; q = ramp(F.u, tk, tk + 1.6)
    F.ch(MAX, 400, 900, dict(face=1, expr="neutral", rl=(.3 * pulse(F.u, tk, .3), 0)), h=250)
    bx = lerp(470, 2050, q); by = 890 - math.sin(q * math.pi) * 520 + 120 * q
    football(c, bx, by, 18, F.t * 8 * (q < 1))
    gk = Ch("GK", 300, "f0c040", "d8a830", "2a2a3a", "2a2a2a", "short", "1a1a1a")
    dive = ramp(F.u, tk + 1.1, tk + 1.6)
    F.ch(gk, 2050 - 80 * dive, 900, dict(face=-1, expr="shock", rot=(-1.2 * dive, (2050 - 80 * dive, 900)), la=(2.4, .2), ra=(2.4, .2)), h=250)
    if q >= 1: c = F.screen(); big_word(c, W / 2, 260, "GOAL", "c6ff4a", fade_in(F.u, tk + 1.6), size=130)


@S("c06_n5", "the", 2)
def c06_retire(F):
    c = F.set("field", (1300, 820, 1.6))
    gk = Ch("GK", 360, "f0c040", "d8a830", "2a2a3a", "2a2a2a", "short", "1a1a1a")
    hd = F.ch(gk, 1300, 1080, dict(face=1, floor=1, expr="sad", mouth="frown", look=(0, .6), la_to=(1380, 1010), ra_to=(1395, 1020)))
    tears(c, hd["head"], hd["R"], F.t)
    c = F.screen(); tag(c, W / 2, 220, "CAREER: OVER", "ff5a5a", fade_in(F.u, .4), size=44)


# ============================================================ c07 the rival
@S("c07_n1")
def c07_kai(F):
    c = F.set("hallway", (1350, 800, 1.3), (1350, 800, 1.38))
    leave = ramp(F.t, tw_("c07_n1", "or"), tw_("c07_n1", "monday", end=True))
    F.ch(KAI, 1350, 1110, dict(face=0, expr="smug", mouth="line", la=POCKET, ra=POCKET))
    for k, x0 in enumerate((1000, 1700, 1100, 1600)):
        x = x0 + (900 if x0 > 1350 else -900) * leave * (0 if k > 1 else 1) + (1300 * leave if k > 1 else 0)
        p = walk_pose(abs(x - x0), 1 if (k > 1 or x0 > 1350) else -1, 340, expr="happy") if leave > 0 else dict(face=1 if x0 < 1350 else -1, expr="happy")
        F.ch(extra(70 + k), x, 1100 + (k % 2) * 25, p)
    c = F.screen(); name_card(c, 80, 60, "KAI", "the coolest kid. until Monday.", "ff5a5a", fade_in(F.u, .2) * (1 - ramp(F.u, 2.8, 3.2)))


@S("c07_n2")
def c07_kai_cu(F):
    c = F.set("hallway", cu(1350, 1110, 2.3, 365), cu(1350, 1110, 2.45, 365))
    F.ch(KAI, 1350, 1110, dict(face=0, expr="smug", mouth="line", la=POCKET, ra=POCKET))
    c = F.screen()
    tag(c, 520, 380, "LEATHER JACKET ✓", "c6ff4a", fade_in(F.t, tw_("c07_n2", "leather")))
    tag(c, 1420, 300, "SUNGLASSES INDOORS ✓", "c6ff4a", fade_in(F.t, tw_("c07_n2", "sunglasses")))


@S("c07_n2", "and")
def c07_mirror(F):
    c = F.set("bedroom_night", (1300, 820, 1.35))
    x, d = walk_x(F, 1000, 1240)
    F.ch(KAI, x, 1130, walk_pose(d * .45, 1, 365, expr="smug", mouth="line", la=POCKET, ra=POCKET))
    c.new_path(); rrect(c, 1380, 560, 330, 600, 16); fill(c, C("8a6a4a")); c.new_path(); rrect(c, 1395, 575, 300, 570, 10); fill(c, C("b8ccd8"))
    c.save(); rrect(c, 1395, 575, 300, 570, 10); c.clip(); mx = 1380 + (1380 - x) * .6 + 160
    draw_char(c, KAI, mx, 1120, 330, walk_pose(d * .45, -1, 330, expr="smug", mouth="line", la=POCKET, ra=POCKET, noshadow=1), F.t, light=-1); c.restore()
    c = F.screen(); tag(c, W / 2, 200, "PRACTICE: DAY 1,095", "ffd24a", fade_in(F.u, .3))


@S("c07_kai1")
def c07_duel(F):
    c = F.set("hallway", (1350, 820, 1.4), (1350, 820, 1.5))
    crowd_row(F, [700, 880, 1820, 2000], 1080, seed=8, h=320, faces=(1, 1, -1, -1), expr="shock")
    F.ch(KAI, 1580, 1110, dict(face=-1, expr="angry", ra=(1.5, 0) if F.t > tw_("c07_kai1", "aura") else POCKET, la=POCKET))
    F.ch(MAX, 1150, 1130, dict(face=1, expr="neutral"))
    c = F.screen(); big_word(c, W / 2, 230, "AURA DUEL", "ff5a5a", fade_in(F.t, tw_("c07_kai1", "aura")), size=120)


@S("c07_n3")
def c07_poster(F):
    c = F.set("hallway", (1300, 600, 1.7))
    c.save(); c.translate(1300, 520); c.rotate(-.03); c.new_path(); rrect(c, -260, -200, 520, 380, 8); fill(c, C("f4ead0"))
    font(c, 60); text(c, "AURA DUEL", -180, -100, C("c82a2a")); font(c, 40); text(c, "FRIDAY · GYM", -140, -20, C("2a2a30"))
    font(c, 30); text(c, "RULES: ???", -100, 60, C("2a2a30")); c.restore()
    crowd_row(F, [900, 1100, 1500, 1700], 1150, seed=9, h=380, faces=(1, 1, -1, -1), look=(0, -1), expr="raised")


# ============================================================ c08 the duel
@S("c08_n1")
def c08_gym(F):
    c = F.set("gym", (1200, 700, 1.0), (1200, 700, 1.06))
    c = F.screen(); big_word(c, W / 2, 240, "FRIDAY", "ffffff", 1 - ramp(F.u, 1.0, 1.4), size=120, rot=0)


@S("c08_n1", "kai")
def c08_kai_in(F):
    x, d = walk_x(F, 300, 900); c = F.set("gym", (1000, 800, 1.25))
    smoke(c, 250, 1050, F.t, 1.0, 1.0)
    F.ch(KAI, x, 1150, walk_pose(d * .6, 1, 365, expr="smug", mouth="line", la=POCKET, ra=POCKET))


@S("c08_n1", "he")
def c08_machine(F):
    c = F.set("gym", (520, 1000, 2.2))
    smoke_machine(c, 480, 1160); smoke(c, 540, 1120, F.t, 1.2, .8)
    c = F.screen(); tag(c, W / 2 + 200, 300, "FROM HOME ✓", "c6ff4a", fade_in(F.u, .5))


@S("c08_n2")
def c08_shades(F):
    c = F.set("gym", cu(1000, 1150, 2.4, 365), cu(1000, 1150, 2.6, 365))
    q = ramp(F.u, .3, 1.6)
    p = dict(face=0, expr="smug", la=POCKET, ra_to=(1000 + 60 * q, 1150 - .9 * 365 + 120 * q), noshades=q > .3)
    if q > .3: p["hold"] = {"ra": lambda c_, hp, a_: (c_.new_path(), rrect(c_, hp[0] - 30, hp[1] - 12, 60, 18, 6), fill(c_, (.04, .04, .06)))}
    F.ch(KAI, 1000, 1150, p)
    smoke(c, 300, 1150, F.t, .6, .8)
    c = F.screen()
    big_word(c, 1450, 300, "OHHH", "ffffff", fade_in(F.t, tw_("c08_n2", "oh")), size=90)
    tag(c, 1450, 460, "+2,000 AURA", "ffd24a", fade_in(F.t, tw_("c08_n2", "plus")))


@S("c08_n3")
def c08_flip(F):
    c = F.set("gym", (1100, 760, 1.15))
    q = ramp(F.u, .1, 1.1); jump = math.sin(q * math.pi) * 230
    cx, cy = 1100, 1150 - jump - .5 * 365
    F.ch(KAI, 1100, 1150 - jump, dict(face=1, expr="smug", rot=(-q * 2 * math.pi, (cx, cy)) if 0 < q < 1 else None, la=(2.6, .2) if 0 < q < 1 else POCKET, ra=(2.6, .2) if 0 < q < 1 else POCKET,
                                       ll=(1.2 * math.sin(q * math.pi), 1.5 * math.sin(q * math.pi)), rl=(1.2 * math.sin(q * math.pi), 1.5 * math.sin(q * math.pi))))
    c = F.screen(); panel(c, 60, 40, [("KAI", counter_val(F.t, tw_("c08_n3", "plus"), tw_("c08_n3", "thousand", end=True), 2000, 7000), "ffd24a")], w=420)
    if q >= 1: tag(c, 1400, 300, "LANDED ✓", "c6ff4a", fade_in(F.u, 1.2))


@S("c08_n3", "people")
def c08_crowd(F):
    c = F.set("gym", (1200, 560, 1.5))
    crowd_row(F, [300 + k * 230 for k in range(9)], 950, seed=12, h=330, cheer=1., expr="happy")


@S("c08_n3b")
def c08_turn(F):
    c = F.set("gym", (1300, 860, 1.25))
    crowd_row(F, [450, 650, 850], 1280, seed=13, h=380, faces=(1,), expr="shock", look=(1, 0))
    F.ch(JAY, 1050, 1290, dict(face=1, expr="worried", la_to=(1110, 1290 - .82 * 350), ra=DOWN), h=380)
    F.ch(MAX, 1650, 1150, dict(face=-1, expr="neutral"))
    if F.t > tw_("c08_n3b", "bro"): bubble(c, 1200, 760, "do something...", 30, (-1, 1))


@S("c08_n4")
def c08_walk_mid(F):
    tm = tw_("c08_n4", "sit") - (F.t - F.u)
    x, d = walk_x(F, 1700, 1250, 0, tm)
    c = F.set("gym", (x, 860, 1.25))
    kn = ramp(F.u, tm, tm + .5)
    if kn <= 0: F.ch(MAX, x, 1150, walk_pose(d, -1, HT, expr="neutral"))
    else: F.ch(MAX, x, 1150, dict(face=-1, kneel=1, expr="neutral", look=(-.3, .8), ra_to=(x - 85, 1135), la_to=(x - 60, 1140)))
    F.ch(KAI, 750, 1150, dict(face=1, expr="smug", mouth="line", la=POCKET, ra=POCKET))


@S("c08_n5")
def c08_reverse(F):
    c = F.set("gym", (900, 900, 1.5))
    flick = 1 - .55 * (F.t > tw_("c08_n5", "lights")) * (math.sin(F.t * 40) > .3)
    smoke_machine(c, 600, 1160); smoke(c, 660, 1120, F.t, 1.2, .9, rev=True)
    F.ch(KAI, 1050, 1150, dict(face=-1, expr="shock", look=(-1, .4)))
    c = F.screen(); c.set_source_rgba(0, 0, 0, 1 - flick); c.paint()
    if F.t > tw_("c08_n5", "somebody"):
        c.save(); F.cam.apply(c); hd = draw_char(c, extra(77), 1330, 925, 250, dict(face=-1, expr="sad", mouth="frown", la_to=(1300, 925 - .72 * 250)), F.t); tears(c, hd["head"], hd["R"], F.t); c.restore()


@S("c08_n6")
def c08_zero(F):
    c = F.set("gym", cu(1100, 1150, 2.2, 365))
    hd = F.ch(KAI, 1100, 1150, dict(face=0, expr="shock", noshades=1, la=(.3, .2), ra=(.3, .2)))
    z = tw_("c08_n6", "zero")
    v = counter_val(F.t, F.t - F.u + .2, z, 7000, 0) if F.t < z + .1 else counter_val(F.t, tw_("c08_n6", "negative"), tw_("c08_n6", "million", end=True), 0, -1_000_000)
    c = F.screen(); panel(c, 1340, 40, [("KAI AURA", v, "ff5a5a" if F.t > tw_("c08_n6", "zero") else "ffd24a")], w=520)
    callout(c, (960, 320), [(700, 160, "ERROR"), (1180, 140, "?!")], fade_in(F.t, tw_("c08_n6", "negative")))


@S("c08_kai2")
def c08_unfair(F):
    c = F.set("gym", (1300, 860, 1.4))
    F.ch(KAI, 1050, 1150, dict(face=1, expr="angry", ra=(1.5, 0), la=(.6, .8)))
    F.ch(MAX, 1550, 1150, dict(face=-1, kneel=1, expr="neutral"))


@S("c08_n7")
def c08_problem(F):
    c = F.set("gym", cu(1300, 1150, 2.0), cu(1300, 1150, 2.4))
    F.ch(MAX, 1300, 1150, dict(face=0, expr="worried", look=(0, .9), la_to=(1275, 1150 - .6 * HT), ra_to=(1325, 1150 - .6 * HT)))
