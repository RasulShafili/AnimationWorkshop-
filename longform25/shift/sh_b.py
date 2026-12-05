"""shift c02–c05: zoo + Mimic → first shift (cat) → shape chaos (dog/parrot/goldfish/lamp) → Lily's deal → Tank + skunk → gym
→ Maya finds out → horse + eagle flight → the two rules.  Interior scale: kids ≈ 320 px, animals s ≈ .92 (beasts are 240 px/m)."""
from kit import *

YF = 1120
AS = .92                       # animal scale indoors / field


def hall_kids(F_, xs, seed=30, h=360, walk=True, f=1):
    for k, x in enumerate(xs):
        ch = extra(seed + k, h * random.Random(seed + k).uniform(.96, 1.08))
        if walk: F_.ch(ch, x + 60 * F_.u * f, YF - 6 + (k % 2) * 8, walk_pose(60 * F_.u + k * 40, f, ch.h))
        else: F_.ch(ch, x, YF - 6 + (k % 2) * 8, idle(F_, seed + k, ("chat", "phone", "look")[k % 3]))


# ================================================================ c02_n1 who you are
@S("c02_n1")
def b01_hall(F):
    """school hallway: kids rush past, Finn is a head shorter than everyone, shoved by a backpack"""
    c = F.set("hallway", (1150, 820, 1.25), (1250, 820, 1.35))
    hall_kids(F, [500, 760, 1500, 1760], seed=31)
    x = 1100 + 40 * F.u; F.ch(FINN, x, YF, walk_pose(40 * F.u, 1, FINN.h, expr="sad", look=(.5, -.4)))
    hall_kids(F, [900, 1300], seed=36, f=-1)
    c = F.screen(); name_card(c, 80, 140, "FINN", "12 · smallest in class", "c6ff4a", fade_in(F.u, .4))


@S("c02_n1", "smallest")
def b02_locker(F):
    """Finn jumps for the top locker and can't reach; a tall kid pops it open for him without looking"""
    c = F.set("hallway", (620, 800, 1.7), (640, 800, 1.8))
    jump = abs(math.sin(F.u * 4.2)) * 40 * (F.u < 2.4)
    F.ch(FINN, 600, YF - jump, dict(face=-1, expr="determined", la=(3.0, .1), ra=(2.9, .2), ll=(.1, .3) if jump > 5 else (0, 0), rl=(-.1, .3) if jump > 5 else (0, 0)))
    if F.u > 2.4: F.ch(extra(40, 420), 420, YF, dict(face=1, expr="bored", ra_to=(470, 700), la=DOWN))
    hx = 470; c.new_path(); c.rectangle(hx - 40, 640, 80, 14); fill(c, C("c8ccd4"))
    c = F.screen(); ltag(c, 80, 220, "TOO SHORT", "ffd24a", fade_in(F.u, .3))


@S("c02_n1", "wish")
def b03_wish(F):
    """Finn by the window watching a hawk glide over the school yard — thought: anything but me"""
    c = F.set("classroom", (1700, 760, 1.5), (1720, 740, 1.7))
    r = F.ch(FINN, 1600, YF, dict(face=1, expr="sad", look=(.6, -.7), la=(.2, 1.2), ra=DOWN))
    think(c, 1900, 520, lambda c_, x, y: (wing_bird(c_, x - 30, y + 10, .45, 1, F.t, col="7a5a3a", kind="hawk", eye=None),), fade_in(F.u, .5), 130)
    c = F.screen(); big_word(c, 560, 300, "ANYTHING BUT ME", "ffffff", fade_in(F.t, tw_("c02_n1", "anything")), size=70)


# ================================================================ c02_n2 zoo, lost in the reptile house
@S("c02_n2")
def b04_zoo_in(F):
    """dark reptile house: Finn wanders in alone, looking around, the class's voices fading"""
    c = F.set("reptile_house", (1000, 760, 1.15), (1300, 760, 1.25))
    walker(F, FINN, 600, 1400, YF, expr="worried", look=(.5, -.5))
    c = F.screen(); stamp(c, "ZOO TRIP", fade_in(F.u, .3), "c6ff4a"); ltag(c, 80, 240, "LOST", "ffd24a", fade_in(F.u, 2.))


@S("c02_n2", "last")
def b05_mimic(F):
    """the last glass box: a grey wrinkled old chameleon, one eye swivels to Finn"""
    c = F.set("reptile_house", (1840, 780, 1.8), (1860, 760, 2.15))
    glass_box(c, 1950, YF, F.t, 0., look=(-.6 + .6 * math.sin(F.u * .8), 0))
    F.ch(FINN, 1660, YF, dict(face=1, expr="raised", look=(.6, -.2), la=DOWN, ra=(.6, 1.0)))
    c = F.screen(); ltag(c, 80, 220, "200 YEARS OLD?", "ffd24a", fade_in(F.t, tw_("c02_n2", "old.")))


# ================================================================ c02_keeper1 the keeper warns
@S("c02_keeper1")
def b06_keeper(F):
    """the old keeper with a mop shuffles in and points at the box; Finn jumps and pulls his hand back"""
    c = F.set("reptile_house", (1700, 760, 1.4), (1760, 760, 1.45))
    glass_box(c, 1950, YF, F.t, 0.)
    F.ch(FINN, 1720, YF, dict(face=-1, expr="shock" if F.u < 1.2 else "worried", la=DOWN, ra=(.3, 1.6) if F.u < 1.2 else DOWN))
    mx = 1280 + 30 * min(F.u, 1.5)
    r = F.ch(KEEPER, mx, YF, dict(face=1, expr="raised", ra=(1.5, .1) if F.u > .8 else DOWN, la_to=(mx - 77, 880)))
    line(c, [(mx - 70, 760), (mx - 90, YF - 4)], C("8a6a4a"), 9); c.new_path(); rrect(c, mx - 140, YF - 30, 100, 30, 8); fill(c, C("d8d0b0"))
    c = F.screen(); name_card(c, 80, 140, "KEEPER", "zoo · 40 years", "ffd24a", fade_in(F.u, .3))


# ================================================================ c02_n3 lid open, lick, colour change
@S("c02_n3")
def b07_lid(F):
    """close: the mesh lid is pushed aside — it's open. Mimic climbs up the branch toward the gap"""
    c = F.set("reptile_house", (1950, 650, 3.2), (1950, 650, 3.4))
    glass_box(c, 1950, YF, F.t, .1 + .65 * ease(clamp(F.u / 1.0)), look=(0, -.8))
    c = F.screen(); ltag(c, 80, 220, "OPEN", "ff5a5a", fade_in(F.u, .3))


@S("c02_n3", "climbs")
def b08_hand(F):
    """insert: Finn's hand, Mimic steps onto the fingers and walks up to the wrist, eye locked on Finn"""
    c = F.dark((.08, .13, .1)); glow(c, 960, 500, 700, "8ac8a0", .25)
    big_hand(c, 1100, 760, 1.4, 0, -math.pi / 2)                               # flat hand, fingers to the left
    q = ease(clamp(F.u / 2.4)); x = 640 + 420 * q; y = 760 - (152 if x < 900 else 180) + 4 * math.sin(F.u * 9) * (q < 1)
    chameleon(c, x, y, 2.4, 1, F.t, "8a9078", look=(.6, -.5))


@S("c02_n3", "licks")
def b09_lick(F):
    """extreme close: a sticky tongue flicks onto Finn's finger — a lime spark jumps"""
    c = F.dark((.08, .13, .1))
    big_hand(c, 1280, 820, 1.5, 0, .3)
    tg = clamp(math.sin(clamp(F.u / .8) * math.pi)); chameleon(c, 480, 620, 3.4, 1, F.t, "8a9078", tongue=tg * 1.4)
    if F.u > .35:
        q = clamp((F.u - .35) / 1.2); glow(c, 1120, 560, 260 * (1 - q * .4), "c6ff4a", .7 * (1 - q))
        r = random.Random(3)
        for k in range(18): a = r.random() * 6.28; d = 40 + 260 * q; c.new_path(); c.arc(1120 + math.cos(a) * d, 560 + math.sin(a) * d, 5, 0, 7); fill(c, LIME, 1 - q)


@S("c02_n3", "changes")
def b10_color(F):
    """Mimic turns from grey to Finn's hoodie green; Finn stares, mouth open"""
    c = F.set("reptile_house", (1830, 760, 2.0), (1840, 770, 2.2))
    q = ease(clamp((F.u - .2) / 1.4)); col = mix(C("8a9078"), C("4caf50"), q)
    r = F.ch(FINN, 1760, YF, dict(face=1, expr="shock", mouth="open", ra=(.9, .8), la=DOWN))
    hx, hy = r["hands"]["ra"]; chameleon(c, hx - 10, hy - 6, 1.0, -1, F.t, "%02x%02x%02x" % tuple(int(v * 255) for v in col), look=(-1, -.4))
    c = F.screen()
    if F.t > tw_("c02_n3", "your", 2): big_word(c, W / 2, 260, "YOUR COLOR", "4caf50", fade_in(F.t, tw_("c02_n3", "your", 2)), size=90)


# ================================================================ c02_n4 the man in the white coat
@S("c02_n4")
def b11_watcher(F):
    """wide: Finn with Mimic in the light on the right — far left in the dark behind the snake tanks, a white coat"""
    c = F.set("reptile_house", (1150, 700, 1.0), (900, 700, 1.15))
    glass_box(c, 1950, YF, F.t, .3)
    r = F.ch(FINN, 1760, YF, dict(face=1, expr="happy", ra=(.9, .8), la=DOWN))
    hx, hy = r["hands"]["ra"]; chameleon(c, hx - 10, hy - 6, 1.0, -1, F.t, "4caf50")
    r = F.ch(CRANE, 300, YF - 10, dict(face=1, expr="smug", la=CROSS, ra=CROSS), alpha=.75)
    c.new_path(); c.rectangle(0, 0, 620, H); c.set_source_rgba(0, 0, 0, .35); c.fill()
    hx, hy = r["head"]; glow(c, hx + 14, hy - 4, 50, "ffffff", .5 + .4 * math.sin(F.t * 3))
    c = F.screen(); ltag(c, 80, 220, "WHO IS THAT?", "ff5a5a", fade_in(F.u, 1.2))


@S("c02_n4", "smiling.")
def b12_smile(F):
    """close: the man smiles, glasses flash, writes one word in a little black notebook"""
    c = F.set("reptile_house", (380, 760, 2.6), (380, 750, 2.8))
    hp = (420, 900); r = F.ch(CRANE, 320, YF - 10, dict(face=1, expr="smug", ra_to=hp, la_to=(400, 930)))
    c.new_path(); rrect(c, 380, 880, 90, 60, 6); fill(c, C("1a1a1e")); line(c, [(400 + 40 * ((F.u * 2) % 1), 900), (420 + 40 * ((F.u * 2) % 1), 896)], (1, 1, 1), 3)
    hx, hy = r["head"]; glow(c, hx + 16, hy - 4, 60, "ffffff", .6 * abs(math.sin(F.t * 2.5)))
    c.new_path(); c.rectangle(0, 0, 2400, 1350); c.set_source_rgba(.0, .05, .02, .2); c.fill()


# ================================================================ c02_n5 night, tingling, the cat
@S("c02_n5")
def b13_tingle(F):
    """night bedroom: Finn in pyjamas sits on the bed scratching his arms — lime sparkles crawl over his skin"""
    c = F.set("bedroom_night", (420, 860, 1.7), (440, 860, 1.8))
    r = F.ch(FINN_PJ, 270, 1000 + .2 * FINN.h, dict(face=-1, sit=1, expr="worried", look=(-.2, .4), la_to=(235 + 20 * math.sin(F.t * 14), 930), ra_to=(255, 905 + 14 * math.sin(F.t * 12))))
    tingle(c, r, F.t)


@S("c02_n5", "cat")
def b14_cat(F):
    """the orange cat sleeps curled on the bed, tail flicking; Finn watches her — thought: easy life"""
    c = F.set("bedroom_night", (700, 880, 1.9), (720, 880, 2.0))
    quad(c, 560, 1004, AS * .9, 1, F.t, 0, sp=PET, eye="shut", pose=dict(dy=16, front_a=1.45, back_a=-1.45, head_dy=26))
    r = F.ch(FINN_PJ, 820, YF, dict(face=-1, lean=-.42, expr="sad", look=(-.8, .4), la_to=(700, 998), ra_to=(680, 996)))
    font(c, 40); text(c, "z z z", 600 + 10 * math.sin(F.t * 2), 900 - 10 * (F.t % 1), (1, 1, 1, .7))
    think(c, 1010, 700, lambda c_, x, y: quad(c_, x, y + 50, .7, 1, F.t, 0, sp=PET, eye="shut", pose=dict(dy=12, front_a=1.45, back_a=-1.45, head_dy=22)), fade_in(F.u, 1.0), 110)


@S("c02_n5", "clench")
def b15_fist(F):
    """close: Finn's hand closes into a fist and glows lime from inside"""
    c = F.dark((.16, .18, .3)); glow(c, 960, 560, 700, "6a7ad0", .35)
    q = ease(clamp(F.u / .8))
    if q < .5: big_hand(c, 960, 640, 1.6, 0, -.1)
    else: big_fist(c, 960, 600, 1.6)
    glow(c, 960, 600, 300 + 60 * math.sin(F.t * 8), "c6ff4a", .25 + .3 * q)
    tingle(c, {"head": (960, 300), "R": 120}, F.t, q, 30)


# ================================================================ c02_n6 the first shift → cat
@S("c02_n6")
def b16_shift_cat(F):
    """Finn stands up by the bed — he shrinks, ears slide up, green swirl — the pyjamas drop in a heap"""
    c = F.set("bedroom_night", (1150, 900, 1.6), (1150, 920, 1.75))
    q = morph_q(F.u, .5, 2.2); x = 1180
    morph(c, q, x, YF, 320, lambda c_: F.ch(FINN_PJ, x, YF, dict(face=0, expr="shock", la=(.6, 1.4), ra=(.6, 1.4))),
          lambda c_: None, t=F.t)
    if q > .5: pj_pile(c, x, YF, ease(clamp((q - .5) * 3)))
    c = F.screen()
    if F.t > tw_("c02_n6", "shrink."): ltag(c, 80, 220, "HANDS SHRINK", "c6ff4a", fade_in(F.t, tw_("c02_n6", "shrink.")))
    if F.t > tw_("c02_n6", "ears"): ltag(c, 80, 300, "EARS SLIDE UP", "c6ff4a", fade_in(F.t, tw_("c02_n6", "ears")))


def pj_pile(c, x, yf, q=1.):
    c.new_path(); ell(c, x, yf - 22 * q, 120, 30 * q + 4); fill(c, C("5a7ad0"))
    c.new_path(); ell(c, x - 50, yf - 34 * q, 60, 24 * q + 2, .3); fill(c, C("4a62b0"))
    c.new_path(); ell(c, x + 60, yf - 20 * q, 50, 16 * q + 2, -.2); fill(c, C("6a8ae0"))


@S("c02_n6", "crawls")
def b17_cat_out(F):
    """low on the floor: the heap wriggles, a little grey cat with lime eyes crawls out and blinks"""
    c = F.set("bedroom_night", (1180, 1000, 2.6), (1210, 1000, 2.8))
    q = clamp((F.u - .3) / 1.6); x = 1180 + 160 * ease(q)
    quad(c, x, YF, AS * .8, 1, F.t, .4 * (0 < q < 1), dist=160 * q, sp=FCAT, look=(.2, -.3))
    pj_pile(c, 1150, YF, 1.)
    c = F.screen(); ltag(c, 80, 220, "CAT", "c6ff4a", fade_in(F.u, .6))


# ================================================================ c03_n1 the real cat hisses
@S("c03_n1")
def b18_hiss(F):
    """the orange cat arches, hisses at the grey cat and leaps out of the open window"""
    c = F.set("bedroom_night", (1200, 900, 1.3), (1250, 880, 1.35))
    quad(c, 1150, YF, AS * .8, 1, F.t, 0, sp=FCAT, look=(-.4, -.6))
    if F.u < 1.4:
        quad(c, 900, 1004, AS * .9, 1, F.t, 0, sp=PET, eye=None, pose=dict(dy=-10 - 10 * math.sin(F.t * 30), rot=-.05))
        c.new_path(); c.arc(900, 900, 60, 0, 7); fill(c, (1, 1, 1), 0)
        if F.u > .4: big_word(c, 990, 800, "HSSS!", "ffffff", fade_in(F.u, .4), size=46)
    else:
        q = clamp((F.u - 1.4) / .8); bx, by = bez((900, 1004), (1100, 600), (1450, 500), (1600, 560), q)
        quad(c, bx, by, AS * .9, 1, F.t, 1, dist=q * 400, sp=PET, eye=None, pose=dict(rot=-.4 + .6 * q))


@S("c03_n1", "scream.")
def b19_meow(F):
    """close on the grey cat: Finn tries to scream — a tiny 'meow' bubble"""
    c = F.set("bedroom_night", (1170, 1020, 3.2), (1170, 1020, 3.4))
    quad(c, 1150, YF, AS * .8, 1, F.t, 0, sp=FCAT, look=(.3, -.5), pose=dict(head_dy=-6 * abs(math.sin(F.u * 6))))
    if F.t > tw_("c03_n1", "meow."): bubble(c, 1250, 960, "meow.", 30, (-.6, 1), fade_in(F.t, tw_("c03_n1", "meow.")))


# ================================================================ c03_n2 an hour → can't stop: dog, parrot, goldfish
@S("c03_n2")
def b20_hour(F):
    """the cat strains, eyes squeezed shut; a clock spins a whole hour — pop, Finn is back in his pyjamas"""
    c = F.set("bedroom_night", (1150, 900, 1.55))
    q = morph_q(F.u, 2.0, .7); x = 1150
    morph(c, q, x, YF, 320, lambda c_: quad(c_, x, YF, AS * .8, 1, F.t, 0, sp=FCAT, look=(0, 0), pose=dict(dy=3 * math.sin(F.t * 30))),
          lambda c_: F.ch(FINN_PJ, x, YF, dict(face=0, expr="happy", la=(2.6, .3), ra=(2.6, .3))), t=F.t)
    c = F.screen(); cx, cy = 1650, 260; c.new_path(); c.arc(cx, cy, 110, 0, 7); fill(c, (1, 1, 1), .9)
    a = clamp(F.u / 2.) * 6.283 * 4; line(c, [(cx, cy), (cx + 80 * math.sin(a), cy - 80 * math.cos(a))], INK, 8)
    line(c, [(cx, cy), (cx + 50 * math.sin(a / 12), cy - 50 * math.cos(a / 12))], INK, 10); ltag(c, 1500, 430, "1 HOUR", "ffd24a", 1)


@S("c03_n2", "dog.")
def b21_dog(F):
    """ZAP — a dog, wagging, spinning in place"""
    c = F.set("bedroom", (1300, 900, 1.5))
    q = morph_q(F.u, 0, .45); x = 1300
    morph(c, q, x, YF, 320, lambda c_: F.ch(FINN_PJ, x, YF, dict(face=0, expr="happy")),
          lambda c_: quad(c_, x, YF, AS * .9, -1 if (F.u * 2) % 2 > 1 else 1, F.t, 0, sp=DOG), t=F.t)
    c = F.screen(); ltag(c, 80, 220, "DOG", "c6ff4a", fade_in(F.u, .3))


@S("c03_n2", "parrot.")
def b22_parrot(F):
    """ZAP — a parrot flapping laps around the ceiling lamp"""
    c = F.set("bedroom", (1300, 760, 1.4))
    q = morph_q(F.u, 0, .45)
    a = F.u * 3.2; px, py = 1300 + 380 * math.cos(a), 640 + 120 * math.sin(a)
    morph(c, q, 1300, YF, 300, lambda c_: quad(c_, 1300, YF, AS * .9, 1, F.t, 0, sp=DOG),
          lambda c_: wing_bird(c_, px if q >= 1 else 1300, py if q >= 1 else 900, .9, -1 if math.sin(a) > 0 else 1, F.t, flap=1.6, col="d83a3a", head_col="d83a3a", beak="f0e8d0", span=.7, kind="hawk"), t=F.t)
    c = F.screen(); ltag(c, 80, 220, "PARROT", "c6ff4a", fade_in(F.u, .3))


@S("c03_n2", "goldfish,")
def b23_goldfish(F):
    """ZAP — a goldfish, flopping on the carpet, gasping"""
    c = F.set("bedroom", (1400, 1000, 2.0), (1420, 1010, 2.3))
    q = morph_q(F.u, 0, .45)
    morph(c, q, 1400, YF, 200, lambda c_: parrot(c_, 1400, 900, 1.5, 1, F.t),
          lambda c_: goldfish(c_, 1400, YF - 30 - 30 * abs(math.sin(F.u * 6)), 1.4, 1, F.t, flop=1), t=F.t)
    c = F.screen(); ltag(c, 80, 220, "GOLDFISH", "c6ff4a", fade_in(F.u, .3))
    if F.t > tw_("c03_n2", "terrible"): big_word(c, W / 2, 300, "TERRIBLE IDEA", "ff5a5a", fade_in(F.t, tw_("c03_n2", "terrible")), size=90)


# ================================================================ c03_n3 flop to the bath → back
@S("c03_n3")
def b24_flop(F):
    """bathroom floor: the goldfish flops across the tiles toward the tub, one jump at a time"""
    c = F.set("bathroom", (900, 960, 1.45), (760, 960, 1.5))
    bathtub(c, 280, 860, YF, front=False); bathtub(c, 280, 860, YF, front=True)
    k = F.u * 1.6; x = 1500 - 160 * k; y = YF - 20 - 120 * abs(math.sin(k * math.pi))
    goldfish(c, x, y, 1.3, -1, F.t, flop=1)
    c = F.screen(); ltag(c, 80, 220, "THINK OF YOURSELF", "c6ff4a", fade_in(F.t, tw_("c03_n3", "think")))


@S("c03_n3", "back,")
def b25_tub(F):
    """in the tub: a green flash in the water — Finn sits up soaking wet, hair dripping, spitting water"""
    c = F.set("bathroom", (600, 900, 1.9), (600, 900, 2.0))
    bathtub(c, 280, 860, YF, front=False)
    q = morph_q(F.u, 0, .5)
    if q >= .5: F.ch(FINN_PJ, 560, YF - 30, dict(face=0, sit=1, expr="shock", mouth="open", la_to=(330, YF - 178), ra_to=(800, YF - 178), noshadow=1, look=(0, -.2)))
    bathtub(c, 280, 860, YF, front=True)
    if q < 1: glow(c, 570, YF - 200, 260, "c6ff4a", .6 * math.sin(q * math.pi))
    if q >= .5: drips(c, 560, 830, 120, F.t); splash(c, 570, YF - 190, F.t, F.t - F.u + .2, 1.2, (.7, .85, 1))


# ================================================================ c03_n4 morning: Mom → lamp
@S("c03_n4")
def b26_morning(F):
    """morning sun: Finn asleep in bed — the door opens, Mom's shadow; Finn's eyes fly open"""
    c = F.set("bedroom", (800, 880, 1.4), (820, 880, 1.5))
    in_bed(F, FINN_PJ, 900, 1000, FINN.h, dict(expr="tired" if F.u < 1.6 else "shock"))
    c = F.screen(); stamp(c, "7:45 AM", fade_in(F.u, .2), "ffd24a")
    if F.u > 1.6: big_word(c, 1300, 300, "MOM!", "ff5a5a", fade_in(F.u, 1.6), size=90)


@S("c03_n4", "lamp.")
def b27_lamp(F):
    """Finn leaps up and ZAPS into a floor lamp, right next to the real floor lamp"""
    c = F.set("bedroom", (1500, 820, 1.4))
    lamp(c, 1360, YF, .85, 1.)
    q = morph_q(F.u, .1, .5)
    morph(c, q, 1600, YF, 340, lambda c_: F.ch(FINN_PJ, 1600, YF, dict(face=0, expr="shock", la=(.5, 1.3), ra=(.5, 1.3))),
          lambda c_: lamp(c_, 1600, YF, .85, 1., eye="finn" if F.u < 1.2 else None, t=F.t, wobble=1 - clamp(F.u - 1)), t=F.t)
    c = F.screen(); ltag(c, 80, 220, "LAMP", "c6ff4a", fade_in(F.u, .5))


# ================================================================ c03_mom1 two lamps?
@S("c03_mom1")
def b28_mom(F):
    """Mom in the doorway in her work cardigan looks from lamp to lamp; the second lamp wobbles a hair"""
    c = F.set("bedroom", (1450, 800, 1.2), (1480, 800, 1.25))
    lamp(c, 1360, YF, .85, 1.); lamp(c, 1600, YF, .85, 1., t=F.t, wobble=.5 if F.t > tw_("c03_mom1", "two") else 0)
    look = (1, 0) if (F.u % 1.6) < .8 else (.4, 0)
    F.ch(MOM2, 2000, YF, dict(face=-1, expr="raised", look=look, la=HIPS, ra=(1.1, 1.4) if F.t > tw_("c03_mom1", "why") else HIPS))
    c = F.screen()
    if F.t > tw_("c03_mom1", "two"): ltag(c, 80, 220, "2 LAMPS?", "ffd24a", fade_in(F.t, tw_("c03_mom1", "two")))


# ================================================================ c03_lily1 Lily's deal
@S("c03_lily1")
def b29_lily(F):
    """little sister Lily slides in under Mom's arm, smirks at the lamp, holds up one finger: a month of dessert"""
    c = F.set("bedroom", (1700, 860, 1.7), (1720, 870, 1.85))
    lamp(c, 1600, YF, .85, 1., eye="finn" if F.u > 2.5 else None, t=F.t, wobble=.3)
    F.ch(LILY, 1850, YF, dict(face=-1, expr="smug", ra=(2.4, .4) if F.t > tw_("c03_lily1", "month.") else HIPS, la=HIPS))
    c = F.screen(); name_card(c, 80, 140, "LILY", "6 · little sister", "f07aa8", fade_in(F.u, .3))
    if F.t > tw_("c03_lily1", "dessert."): ltag(c, 80, 300, "DESSERT × 30 DAYS", "ff5a5a", fade_in(F.t, tw_("c03_lily1", "dessert.")))


# ================================================================ c04_n1 Tank
@S("c04_n1")
def b30_tank(F):
    """school gate: the biggest kid leans on the fence, cracking his knuckles as Finn walks in"""
    c = F.set("school_gate", (1300, 780, 1.2), (1250, 780, 1.3))
    walker(F, FINN, 700, 1050, 1180, expr="worried")
    F.ch(TANK, 1500, 1180, dict(face=-1, expr="smug", la_to=(1450, 1000 + 8 * math.sin(F.t * 8)), ra_to=(1470, 1004 - 8 * math.sin(F.t * 8))))
    c = F.screen(); name_card(c, 80, 140, "TANK", "biggest kid · 7th grade", "ff5a5a", fade_in(F.u, .4))


@S("c04_n1", "lunch")
def b31_lunch(F):
    """hallway: Tank plucks Finn's lunch bag out of his hands and takes a bite of the sandwich"""
    c = F.set("hallway", (1200, 800, 1.6), (1220, 790, 1.7))
    q = ease(clamp(F.u / .8)); bx = lerp(1110, 1300, q); by = lerp(940, 820, q)
    F.ch(FINN, 1050, YF, dict(face=1, expr="sad", ra_to=(1110, 940) if q < .5 else DOWN, la=DOWN))
    F.ch(TANK, 1380, YF, dict(face=-1, expr="smug", la_to=(bx, by), ra=DOWN))
    c.new_path(); rrect(c, bx - 36, by - 30, 72, 56, 8); fill(c, C("c8a070"))
    c = F.screen(); ltag(c, 80, 220, "LUNCH: GONE (EVERY DAY)", "ffd24a", fade_in(F.u, .4))


@S("c04_tank1")
def b32_trash(F):
    """Tank looms over Finn by the trash can, hand out for the phone"""
    c = F.set("hallway", (1250, 790, 1.55), (1260, 780, 1.7))
    trash_can(c, 980, YF, 1.)
    F.ch(FINN, 1120, YF, dict(face=1, expr="worried", la=CROSS, ra=DOWN, look=(.5, -.8)))
    F.ch(TANK, 1350, YF, dict(face=-1, expr="angry", la=(1.5, .1), ra=(1.2, 1.0) if F.t > tw_("c04_tank1", "trash") else HIPS))


# ================================================================ c04_n2 skunk
@S("c04_n2")
def b33_think(F):
    """Finn shuts his eyes — a thought bubble: a black-and-white tail"""
    c = F.set("hallway", (1200, 820, 1.7), (1200, 810, 1.85))
    F.ch(FINN, 1120, YF, dict(face=1, expr="determined", blink=1, la=DOWN, ra=DOWN))
    think(c, 1360, 600, lambda c_, x, y: quad(c_, x + 10, y + 50, .8, 1, F.t, 0, sp=SKUNK), fade_in(F.u, .6), 110)


@S("c04_n2", "grabs")
def b34_skunk(F):
    """Tank grabs Finn by the shirt and lifts him — ZAP — he is holding a skunk with its tail straight up"""
    c = F.set("hallway", (1250, 780, 1.5))
    trash_can(c, 980, YF, 1.)
    q = morph_q(F.u, 1.0, .5)
    lift = 60 * ease(clamp(F.u / .6))
    collar = (1205, YF - lift - .72 * FINN.h)
    grip = (collar, (collar[0] + 30, collar[1] + 10)) if q < .5 else ((1215, 948), (1275, 948))
    F.ch(TANK, 1380, YF, dict(face=-1, expr="angry" if q < .6 else "shock", la_to=grip[0], ra_to=grip[1]))
    morph(c, q, 1190, YF - lift, 300, lambda c_: F.ch(FINN, 1190, YF - lift, dict(face=1, expr="worried", noshadow=1, la=DOWN, ra=DOWN, ll=(.1, .2), rl=(-.1, .3))),
          lambda c_: skunk_held(c_, 1245, 975, 1.3, F.t, -1), t=F.t)
    if q >= 1: stink(c, 1250, 880, F.t, clamp(F.u - 1.4), 200)


# ================================================================ c04_n3 smell
@S("c04_n3")
def b35_stink(F):
    """Tank in a green cloud, kids fleeing holding their noses, the principal points him out the door"""
    c = F.set("hallway", (1200, 760, 1.15), (1230, 760, 1.2))
    F.ch(TANK, 1200, YF, dict(face=0, expr="sad", la=(.5, 1.0), ra=(.5, 1.0)))
    stink(c, 1200, 820, F.t, 1, 260)
    for k, x0 in enumerate((900, 1500, 700, 1700)):
        f = -1 if x0 < 1200 else 1; ch = extra(50 + k)
        F.ch(ch, x0 + f * 200 * F.u, YF + 4, walk_pose(200 * F.u, f, ch.h, run=True, expr="shock", la_to=None))
    F.ch(PRINCIPAL, 1900, YF, dict(face=-1, expr="angry", ra=(1.6, .1), la=(.4, 1.6)))
    c = F.screen(); ltag(c, 80, 220, "SENT HOME: 3 DAYS", "ff5a5a", fade_in(F.t, tw_("c04_n3", "three")))


@S("c04_n3", "whole")
def b36_week(F):
    """the school from outside, a green haze over the roof; a counter ticks DAY 1 → DAY 7"""
    c = F.set("school_gate", (1200, 650, 1.0), (1200, 660, 1.06))
    stink(c, 1200, 420, F.t, .8, 500, 9)
    for k in range(3): F.ch(extra(60 + k), 600 + k * 120 + 40 * F.u, 1190, walk_pose(40 * F.u + k * 30, 1, 330, la_to=None, ra=(2.2, 1.6)))
    c = F.screen(); d = counter_val(F.u, .2, 2.4, 1, 7); stamp(c, f"DAY {d}", 1, "9ad84a")


# ================================================================ c04_n4 gym: monkey arms, kangaroo legs
@S("c04_n4")
def b37_rope(F):
    """gym: Finn races up the rope hand over hand on long furry monkey arms; the coach drops his whistle"""
    cl = clamp(F.u / 2.8); y = YF - 40 - 520 * cl; sw = math.sin(F.u * 9)
    c = F.set("gym_class", (1300, y - 200, 1.5), (1300, y - 200, 1.5), e=lambda q: q)
    rx = 1200; line(c, [(rx, 0), (rx, YF)], C("c8a870"), 14)
    hl, hr = (rx, y - 380 - 30 * sw), (rx, y - 380 + 30 * sw)
    r = hang(F, FINN, hl, hr, dict(expr="happy", ll=(.5, 1.2), rl=(-.2, .9)))
    hx, hy = r["head"]; R = r["R"]
    monkey_arm(c, (hx - R * .9, hy + R * 1.4), hl, 30); monkey_arm(c, (hx + R * .9, hy + R * 1.4), hr, 30)
    F.ch(TEACHER, 1560, YF, dict(face=-1, expr="shock", mouth="open", la=(.6, 1.4), ra=DOWN))
    c = F.screen(); ltag(c, 80, 220, "MONKEY ARMS", "c6ff4a", fade_in(F.u, .5))


@S("c04_n4", "jump")
def b38_bar(F):
    """the high-jump bar: Finn bounds over it on big kangaroo legs, way too high, lands soft on the mat"""
    c = F.set("gym_class", (1250, 760, 1.25))
    c.new_path(); rrect(c, 1320, YF - 70, 520, 70, 14); fill(c, C("3a5ab0"))
    for x in (1300, 1640): line(c, [(x, YF), (x, YF - 380)], C("c8ccd4"), 10)
    line(c, [(1300, YF - 300), (1640, YF - 300)], C("e8c040"), 8)
    q = clamp((F.u - .4) / 1.4); x = lerp(900, 1650, q); y = YF - 430 * math.sin(q * math.pi) - (70 * q if q > .8 else 0)
    if F.u < .4: x, y = 900, YF
    tuck = math.sin(q * math.pi)
    F.ch(FINN, x, y, dict(face=1, expr="happy", la=(2.6, .3), ra=(2.6, .3), noshadow=1, ll=(.9, 2.4), rl=(.9, 2.4)))
    kangaroo_legs(c, x, y, FINN.h, 1, tuck)
    c = F.screen(); ltag(c, 80, 220, "KANGAROO LEGS", "c6ff4a", fade_in(F.u, .4))


@S("c04_n4", "except")
def b39_maya_sees(F):
    """push in on one girl on the bleachers: teal top, yellow clip — she lowers her book and narrows her eyes"""
    c = F.set("gym_class", (900, 780, 1.6), (900, 760, 2.1))
    F.ch(MAYA, 900, YF, dict(face=1, expr="raised", look=(.8, -.2), la_to=(950, 900), ra_to=(990, 910)))
    c.new_path(); rrect(c, 930, 870, 90, 70, 6); fill(c, C("e85a5a"))
    c = F.screen(); name_card(c, 80, 140, "MAYA", "best friend · knows every animal", "1ea0a0", fade_in(F.u, .5))


# ================================================================ c05_maya1 Maya confronts him
@S("c05_maya1")
def b40_confront(F):
    """by the lockers: Maya pins Finn with a pointing finger; Finn backs into a locker, sweating"""
    c = F.set("hallway", (1200, 790, 1.6), (1220, 790, 1.7))
    F.ch(FINN, 1080 - 30 * ease(clamp(F.u / .8)), YF, dict(face=1, expr="worried", la=DOWN, ra=(.4, 1.4)))
    sweat(c, 1100, 790, F.t)
    F.ch(MAYA, 1340, YF, dict(face=-1, expr="raised", ra=(1.55, .05), la=HIPS))
    c = F.screen()
    if F.t > tw_("c05_maya1", "furry"): ltag(c, 80, 220, "FURRY EARS?", "ffd24a", fade_in(F.t, tw_("c05_maya1", "furry")))


# ================================================================ c05_n1 best friends since kindergarten
@S("c05_n1")
def b41_kinder(F):
    """old photo look: two tiny kids in kindergarten sharing crayons — Finn and Maya"""
    c = F.set("kindergarten", (1200, 820, 1.3), (1220, 820, 1.4))
    F.ch(Ch("FINN", 200, "4caf50", "3a8a3e", "2c3550", "f2f2f2", "messy", "6a4024", kind="boy", headk=1.3), 1100, YF, dict(face=1, expr="happy", ra=(1.3, .5)))
    F.ch(Ch("MAYA", 205, "1ea0a0", "168080", "2b2440", "f4f4f4", "pony", "1e1410", kind="girl", headk=1.3, extra={"clip": "ffd34a"}), 1300, YF, dict(face=-1, expr="happy", la=(1.3, .5)))
    c = F.screen(); c.new_path(); c.rectangle(0, 0, W, H); c.set_source_rgba(.6, .45, .2, .22); c.fill()
    ltag(c, 80, 220, "SINCE KINDERGARTEN", "ffd24a", fade_in(F.u, .3))


@S("c05_n1", "vet,")
def b42_vet(F):
    """Maya's bedroom wall: animal posters, a toy stethoscope; she flips an animal encyclopedia, eyes shining"""
    c = F.set("bedroom", (1600, 760, 1.5), (1620, 760, 1.6))
    F.ch(MAYA, 1600, YF, dict(face=1, expr="happy", la_to=(1680, 880), ra_to=(1740, 890)))
    c.new_path(); rrect(c, 1660, 830, 140, 100, 8); fill(c, C("3a8a5a")); font(c, 18); text(c, "ANIMALS", 1676, 890, (1, 1, 1))
    c = F.screen(); ltag(c, 80, 220, "FUTURE VET", "1ea0a0", fade_in(F.u, .3))
    if F.t > tw_("c05_n1", "show"): ltag(c, 80, 300, "SO YOU SHOW HER", "c6ff4a", fade_in(F.t, tw_("c05_n1", "show")))


# ================================================================ c05_n2 horse
FY = 1180


@S("c05_n2")
def b43_horse(F):
    """empty field behind the gym: Finn spreads his arms — ZAP — a brown horse; Maya's jaw drops"""
    c = F.set("field", (1200, 820, 1.25), (1220, 800, 1.3))
    q = morph_q(F.u, 1.4, .8)
    morph(c, q, 1150, FY, 400, lambda c_: F.ch(FINN, 1150, FY, dict(face=0, expr="happy", la=(2.0, .1), ra=(2.0, .1))),
          lambda c_: quad(c_, 1150, FY, AS, 1, F.t, 0, sp=HORSE, look=(-.3, 0)), t=F.t)
    F.ch(MAYA, 1650, FY, dict(face=-1, expr="shock" if q > .5 else "raised", mouth="open" if q > .5 else None, la=(.4, 1.5) if q > .5 else DOWN, ra=DOWN))
    c = F.screen()
    if q >= 1: ltag(c, 80, 220, "HORSE", "c6ff4a", fade_in(F.u, 2.2))


@S("c05_n2", "climbs")
def b44_climb(F):
    """Maya swings up onto the horse's back, grinning, grabs the mane"""
    c = F.set("field", (1150, 760, 1.6))
    x = 1150; quad(c, x, FY, AS, 1, F.t, 0, sp=HORSE, look=(-.5, -.2), pose=dict(head_dy=6 * math.sin(F.t * 3)))
    q = ease(clamp(F.u / 1.0)); hb = horse_back(x, FY, AS)
    if q < 1:
        F.ch(MAYA, lerp(x - 260, hb[0], q), lerp(FY, hb[1] + .2 * MAYA.h, q) - 80 * math.sin(q * math.pi), dict(face=1, expr="happy", la=(2.4, .3), ra=(2.4, .3), ll=(.4, 1.0)))
    else:
        rider_on(F, MAYA, hb, 1, MAYA.h, "happy", la_to=(hb[0] + 150, hb[1] - 20), ra_to=(hb[0] + 160, hb[1] - 10))


# ================================================================ c05_n3 gallop → eagle → over the city
@S("c05_n3")
def b45_gallop(F):
    """galloping across the field, Maya whooping, grass and dust flying"""
    x = 700 + 900 * F.p
    c = F.set("field", (x + 100, 820, 1.3), (x + 100, 820, 1.3), e=lambda q: q)
    quad(c, x, FY, AS, 1, F.t, 1, dist=F.u * 1100, sp=HORSE)
    hb = horse_back(x, FY, AS); hb = (hb[0], hb[1] - abs(math.sin(F.u * 1100 / HORSE["stride"] * 2 * math.pi)) * .07 * HORSE["H"] * AS)
    rider_on(F, MAYA, hb, 1, MAYA.h, "happy", la=(2.6, .3), ra_to=(hb[0] + 160, hb[1] - 10))
    speed_lines(c, x - 900, x + 300, FY - 600, FY, F.t, f=1, a=.3)
    dust_puff(c, x - 200, FY, F.t, F.t - (F.u % .9), .5)


@S("c05_n3", "legs")
def b46_wings(F):
    """mid-gallop the horse's legs fold up into huge wings — a car-sized eagle lifts off with Maya on its back"""
    q = morph_q(F.u, .2, 1.0); x = 1300 + 300 * F.p; up = 380 * ease(clamp((F.u - 1.2) / 1.6))
    c = F.set("field", (x, 760 - up * .9, 1.25), (x + 80, 760 - up * .9, 1.25), e=lambda q_: q_)
    hb = horse_back(x, FY, AS)
    def hrs(c_):
        quad(c_, x, FY, AS, 1, F.t, 1, dist=F.u * 1100, sp=HORSE); rider_on(F, MAYA, hb, 1, MAYA.h, "happy", ra_to=(hb[0] + 160, hb[1] - 10), la_to=(hb[0] + 150, hb[1] - 20))
    def egl(c_):
        wing_bird(c_, x, FY - 300 - up, 3.6, 1, F.t, col="6a4a30", kind="eagle", span=1.0,
                  rider=lambda cc, sx, sy: draw_char(cc, MAYA, sx, sy + 26, 92, dict(face=1, sit=1, expr="happy", la=(2.6, .2), ra=(1.4, .8), ll=(1.2, 1.4), rl=(1.2, 1.4), noshadow=1), F.t))
    morph(c, q, x, FY, 420, hrs, egl, t=F.t)
    c = F.screen()
    if q >= 1: ltag(c, 80, 220, "EAGLE · SIZE OF A CAR", "c6ff4a", fade_in(F.u, 1.3))


def city_below(c, t, scroll):
    """aerial city far below (dark mode): blocks, roads, park, river scrolling left"""
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *C("8cc4ea")); g.add_color_stop_rgb(.45, *C("d8e8f0")); g.add_color_stop_rgb(1, *C("b8c8b0"))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    r = random.Random(5)
    for k in range(40):
        x = ((k * 140 - scroll * 300) % 2400) - 200; y = 640 + (k % 5) * 90; w_ = 100 + r.random() * 60; hh = 40 + r.random() * 160
        c.rectangle(x, y - hh * .4, w_, hh * .4 + 70); fill(c, mix(C("a8b4c0"), C("d8c4a8"), r.random()))
        c.rectangle(x, y - hh * .4, w_, 8); fill(c, (1, 1, 1), .4)
    c.rectangle(0, 1020, W, 40); fill(c, C("6aa8c8"))


@S("c05_n3", "fly")
def b47_city(F):
    """over the whole city: the eagle sweeps across the frame, Maya's hair streaming, tiny cars below"""
    c = F.dark(); city_below(c, F.t, F.u)
    x = 500 + 900 * F.p; y = 380 + 40 * math.sin(F.u * 2)
    wing_bird(c, x, y, 3.0, 1, F.t, col="6a4a30", kind="eagle", span=1.1, glide=.4,
              rider=lambda cc, sx, sy: draw_char(cc, MAYA, sx, sy + 26, 92, dict(face=1, sit=1, expr="happy", mouth="open", la=(2.8, .2), ra=(2.6, .4), ll=(1.2, 1.4), rl=(1.2, 1.4), noshadow=1), F.t))
    for k in range(6): line(c, [(x - 300 - k * 90, y - 60 + k * 20), (x - 520 - k * 90, y - 60 + k * 20)], (1, 1, 1, .5), 3)


# ================================================================ c05_maya2 best day
@S("c05_maya2")
def b48_maya_ride(F):
    """close on Maya on the eagle's back above the clouds: thrilled, then scared, then thrilled again"""
    c = F.dark(); city_below(c, F.t, 2 + F.u * .5)
    sc = 4.2; x, y = 900, 620 + 20 * math.sin(F.u * 2.4)
    ex = "happy" if F.t < tw_("c05_maya2", "no,") or F.t > tw_("c05_maya2", "okay,") else "shock"
    wing_bird(c, x, y, sc, 1, F.t, col="6a4a30", kind="eagle", span=1.2, glide=.5,
              rider=lambda cc, sx, sy: draw_char(cc, MAYA, sx, sy + 26, 92, dict(face=1, sit=1, expr=ex, mouth="open", la=(2.8, .2) if ex == "happy" else (1.6, 1.0), ra=(2.6, .4) if ex == "happy" else (1.5, 1.1), ll=(1.2, 1.4), rl=(1.2, 1.4), noshadow=1), F.t))


# ================================================================ c05_n4 the rules
@S("c05_n4")
def b49_desk(F):
    """night, Maya at her desk, writing fast in a notebook under the lamp, tongue out in concentration"""
    c = F.set("bedroom_night", (2000, 820, 1.6), (2020, 820, 1.75))
    sit_desk(F, MAYA, 2000, YF, p=dict(expr="determined", look=(.4, .5)))
    glow(c, 2150, 800, 300, "ffcf80", .25)


@S("c05_n4", "rule")
def b50_rules(F):
    """notebook insert: RULE 1 · NOBODY CAN KNOW … RULE 2 · NEVER STAY IN ONE SHAPE TOO LONG"""
    c = F.dark((.08, .07, .1)); glow(c, 960, 540, 900, "ffcf80", .2)
    notebook(c, 960, 560, 1400, 760, [("RULE 1: NOBODY CAN KNOW", "2a3a8a", 54), ("RULE 2: NEVER STAY IN", "c83a3a", 54), ("ONE SHAPE TOO LONG", "c83a3a", 54), ("WHY? ...nobody knows", "4a4a4a", 40)],
             F.t, [tw_("c05_n4", "one."), tw_("c05_n4", "two."), tw_("c05_n4", "shape"), tw_("c05_n4", "nobody", 2)], 1, -.02 + .01 * math.sin(F.u))


@S("c05_n5")
def b51_break(F):
    """the two rules get two red X's — the notebook shakes"""
    c = F.dark((.08, .07, .1)); glow(c, 960, 540, 900, "ffcf80", .2)
    notebook(c, 960, 560, 1400, 760, [("RULE 1: NOBODY CAN KNOW", "2a3a8a", 54), ("RULE 2: NEVER STAY IN", "c83a3a", 54), ("ONE SHAPE TOO LONG", "c83a3a", 54)], F.t, [0, 0, 0], 1, -.02)
    for k, t0 in enumerate((.3, .9)):
        q = clamp((F.u - t0) / .25)
        if q > 0:
            cx, cy = 1500, (300, 470)[k]; line(c, [(cx - 90, cy - 70), (cx - 90 + 180 * q, cy - 70 + 140 * q)], C("e83a3a"), 22)
            if q >= 1: line(c, [(cx + 90, cy - 70), (cx - 90, cy + 70)], C("e83a3a"), 22)
    shake(F, 6, .3)
