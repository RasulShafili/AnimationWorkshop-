"""shift c10–c14: forest duel (bear/wolf, lion/rhino, snake, hawk/falcon) → Crane becomes fire, forgets himself → fire races to the camp
→ Finn becomes a storm cloud → rain beats the fire, Crane falls out of it nameless → the cloud drifts → drawing + whistle bring Finn back
→ Crane arrested, home → Mimic licks Lily → two cats → CTA.   Finn's shapes LIME eyes, Crane's shapes RED eyes."""
from kit import *
from kit import _eye

YF = 1120
AS = .92
CR = "crane"                  # red eyes


def fake_finn(F_, x, y=YF, p=None, h=None):
    q = dict(face=-1, expr="smug"); q.update(p or {}); r = F_.ch(FINN, x, y, q, h)
    hx, hy = r["head"]; glow(F_.c, hx - r["R"] * .3, hy, 22, "ff3030", .9); return r


# ================================================================ c10_n1 Crane wearing your face → bear
@S("c10_n1")
def d01_clearing(F):
    """deep forest clearing: the three step out of the trees — across from them stands 'Finn', smiling, a red glint in his eye"""
    c = F.set("forest", (1200, 780, 1.15), (1250, 780, 1.22))
    walker(F, TANK, 380, 560, YF, expr="determined", t1=1.6)
    walker(F, FINN, 520, 700, YF, expr="angry", t1=1.6)
    walker(F, MAYA, 650, 830, YF, expr="worried", t1=1.6)
    fake_finn(F, 1750, p=dict(la=CROSS, ra=CROSS))
    c = F.screen(); ltag(c, 80, 220, "THE FAKE YOU", "ff5a5a", fade_in(F.u, 1.0))


@S("c10_n1", "grizzly")
def d02_bear(F):
    """the fake Finn swells, red flash — a grizzly bear rears up and roars"""
    c = F.set("forest", (1550, 760, 1.35))
    q = morph_q(F.u, .1, .7)
    morph(c, q, 1700, YF, 420, lambda c_: fake_finn(F, 1700), lambda c_: quad(c_, 1700, YF, 1.0, -1, F.t, 0, sp=BEAR, eye=CR, pose=dict(head_kw={}, rot=-.08 * math.sin(F.u * 6))), t=F.t, col="ff4a3a")
    F.ch(FINN, 1150, YF, dict(face=1, expr="determined", la=DOWN, ra=DOWN))
    c = F.screen()
    if q >= 1: big_word(c, 1500, 260, "ROAR", "ff5a5a", fade_in(F.u, .9), size=110); shake(F, 8, .9, 1.6)


# ================================================================ c10_n2 wolf / lion / rhino / snake
@S("c10_n2")
def d03_wolf(F):
    """Finn drops to all fours — a grey wolf, lime eyes, hackles up, snarling at the bear"""
    c = F.set("forest", (1400, 800, 1.3))
    q = morph_q(F.u, 0, .5)
    morph(c, q, 1100, YF, 320, lambda c_: F.ch(FINN, 1100, YF, dict(face=1, expr="angry")),
          lambda c_: quad(c_, 1100, YF, AS, 1, F.t, 0, sp=WOLF, pose=dict(dy=8, head_dy=14, head_kw=dict(snarl=1))), t=F.t)
    quad(c, 1700, YF, 1.0, -1, F.t, 0, sp=BEAR, eye=CR)
    c = F.screen(); ltag(c, 80, 220, "WOLF", "c6ff4a", fade_in(F.u, .4)); ltag(c, 1620, 220, "BEAR", "ff5a5a", 1)


@S("c10_n2", "lion.")
def d04_lion(F):
    """the bear melts into a lion and pounces; the wolf skids backwards"""
    c = F.set("forest", (1400, 800, 1.3))
    q = morph_q(F.u, 0, .5); lx = 1700 - 260 * ease(clamp((F.u - .6) / .8))
    morph(c, q, 1700, YF, 320, lambda c_: quad(c_, 1700, YF, 1.0, -1, F.t, 0, sp=BEAR, eye=CR),
          lambda c_: quad(c_, lx, YF - 120 * math.sin(clamp((F.u - .6) / .8) * math.pi), 1.0, -1, F.t, 0, sp=LION, eye=CR, pose=dict(front_a=-.6, back_a=.4)), t=F.t, col="ff4a3a")
    quad(c, 1100 - 60 * ease(clamp((F.u - .9) / .5)), YF, AS, 1, F.t, 0, sp=WOLF, pose=dict(head_kw=dict(snarl=1)))
    c = F.screen(); ltag(c, 1620, 220, "LION", "ff5a5a", fade_in(F.u, .4))


@S("c10_n2", "rhino,")
def d05_rhino(F):
    """the wolf becomes a rhino and charges — the lion is knocked back through three trees, snap, snap, snap"""
    q = morph_q(F.u, 0, .45); x = 900 + 600 * ease(clamp((F.u - .5) / 1.2))
    c = F.set("forest", (x + 300, 780, 1.1), (x + 300, 780, 1.1), e=lambda q_: q_)
    hit = clamp((F.u - 1.4) / 1.2); lx = 1650 + 700 * ease(hit)
    for k, tx in enumerate((1900, 2100, 2300)): tree_trunk(c, tx, YF, 800, broken=clamp((lx - tx + 60) / 60), ang=1.2)
    quad(c, lx, YF - 80 * math.sin(hit * math.pi), 1.0, -1, F.t, 0, sp=LION, eye=CR, pose=dict(rot=1.2 * hit))
    morph(c, q, 900, YF, 360, lambda c_: quad(c_, 900, YF, AS, 1, F.t, 0, sp=WOLF),
          lambda c_: quad(c_, x, YF, .85, 1, F.t, 1, dist=x * 1.2, sp=RHINO), t=F.t)
    if hit > 0: shake(F, 10, 1.4, 2.4)
    c = F.screen(); ltag(c, 80, 220, "RHINO · 2,300 KG", "c6ff4a", fade_in(F.u, .4)); n = sum(1 for tx in (1900, 2100, 2300) if lx > tx)
    if n: ltag(c, 80, 290, f"{n} TREES", "ffd24a", 1)


@S("c10_n2", "snake")
def d06_snake(F):
    """the lion slithers out as a huge snake and wraps around the rhino's legs, red eyes, the rhino stumbles"""
    c = F.set("forest", (1300, 860, 1.6))
    quad(c, 1250, YF, .85, 1, F.t, 0, sp=RHINO, pose=dict(rot=.05 * math.sin(F.t * 9), front_a=.1 * math.sin(F.t * 7)))
    lx = 1250 + RHINO["L"] * .3 * .85 - 6                                         # the rhino's near front leg
    snake_wrap(c, lx, YF - (RHINO["H"] - RHINO["bh"] * .62) * .85 + 30, YF, F.t, ease(clamp(F.u / 1.4)))
    c = F.screen(); ltag(c, 80, 220, "SNAKE", "ff5a5a", fade_in(F.u, .3))


# ================================================================ c10_n3 hawk vs falcon → crash
@S("c10_n3")
def d07_up(F):
    """the rhino bursts into a hawk and shoots up out of the coils; the snake folds into a falcon behind it"""
    c = F.set("forest", (1250, 640, 1.2), (1250, 520, 1.25))
    up = 520 * ease(clamp((F.u - .4) / 1.6)); q = morph_q(F.u, 0, .45)
    morph(c, q, 1250, YF, 360, lambda c_: quad(c_, 1250, YF, .85, 1, F.t, 0, sp=RHINO),
          lambda c_: wing_bird(c_, 1250, YF - 200 - up, .9, 1, F.t, col="7a5a3a", kind="hawk", flap=1.4), t=F.t)
    q2 = morph_q(F.u, .9, .45); u2 = 400 * ease(clamp((F.u - 1.4) / 1.2))
    morph(c, q2, 1150, YF, 200, lambda c_: snake(c_, 1150, YF - 10, 1.2, -1, F.t, eye=CR),
          lambda c_: wing_bird(c_, 1100, YF - 150 - u2, .75, 1, F.t, col="4a4a5a", kind="falcon", flap=1.8, eye=CR), t=F.t, col="ff4a3a")
    c = F.screen(); ltag(c, 80, 220, "HAWK", "c6ff4a", fade_in(F.u, .5)); ltag(c, 80, 290, "FALCON", "ff5a5a", fade_in(F.u, 1.4))


@S("c10_n3", "faster")
def d08_chase(F):
    """above the treetops: the falcon tucks and dives, catching the hawk easily — FALCON 390 KM/H"""
    c = F.dark((.55, .7, .82))
    for k in range(12): r = random.Random(k); tx = (r.uniform(0, 2200) - F.u * 900) % 2300 - 100; c.new_path(); c.move_to(tx - 90, H); c.line_to(tx, 700 + r.uniform(0, 120)); c.line_to(tx + 90, H); fill(c, C("2e4a34"))
    hx, hy = 1250 + 60 * math.sin(F.u * 3), 420 + 30 * math.sin(F.u * 5); wing_bird(c, hx, hy, 1.3, 1, F.t, col="7a5a3a", kind="hawk", flap=1.6)
    q = ease(clamp(F.u / 2.2)); wing_bird(c, lerp(300, hx - 260, q), lerp(200, hy - 60, q), 1.1, 1, F.t, col="4a4a5a", kind="falcon", eye=CR, tuck=.6)
    speed_lines(c, 0, W, 100, 800, F.t, f=1, a=.45)
    speed_meter(c, 1700, 210, 390, "KM/H", "", "ff5a5a", 1)


@S("c10_n3", "crash")
def d09_crash(F):
    """the hawk smashes into the branches and tumbles — Finn lands on the forest floor, human, scratched, gasping"""
    c = F.set("forest", (1150, 860, 1.5))
    q = clamp(F.u / .9)
    if q < 1:
        wing_bird(c, 1100 + 100 * q, 500 + 500 * q * q, .9, 1, F.t, col="7a5a3a", kind="hawk", tuck=q); debris(c, 1150, 520, F.t, F.t - F.u, n=14, col=(.3, .45, .25))
    else:
        r = F.ch(FINN, 1150, YF, dict(face=1, floor=1, expr="sad", la=(.6, .4), ra=(.3, .3), bob=2 * math.sin(F.t * 12))); scratches(c, r)
        dust_puff(c, 1150, YF, F.t, F.t - F.u + .9, .8)
    c = F.screen()
    if F.t > tw_("c10_n3", "tricks."): ltag(c, 80, 220, "OUT OF TRICKS", "ff5a5a", fade_in(F.t, tw_("c10_n3", "tricks.")))


# ================================================================ c10_crane4 the speech
@S("c10_crane4")
def d10_speech(F):
    """Crane walks up in his white coat, arms wide, looming over Finn on the ground"""
    c = F.set("forest", (1300, 830, 1.45), (1320, 830, 1.55))
    r = F.ch(FINN, 1100, YF, dict(face=1, floor=1, expr="worried", la=(.6, .4), ra=(.3, .3), look=(.6, -.8))); scratches(c, r)
    walker(F, CRANE, 1700, 1460, YF, t1=1.2, expr="smug", la=(1.9, .3), ra=(1.9, .3))
    c = F.screen(); name_card(c, 80, 140, "DR. CRANE", "200 years of power", "ff5a5a", fade_in(F.u, .3))


# ================================================================ c10_n4 → fire
@S("c10_n4")
def d11_fire(F):
    """Crane throws his head back — and bursts into a man made of fire; leaves around him curl and ignite"""
    c = F.set("forest", (1300, 790, 1.25), (1300, 790, 1.3))
    q = morph_q(F.u, .8, 1.0)
    morph(c, q, 1460, YF, 520, lambda c_: F.ch(CRANE, 1460, YF, dict(face=0, expr="smug", la=(2.6, .4), ra=(2.6, .4))),
          lambda c_: fire_man(c_, 1460, YF, 1.0, F.t, 1.0), t=F.t, col="ff8a3a")
    F.ch(FINN, 1050, YF, dict(face=1, floor=1, expr="shock", la=(.6, .4), ra=(.3, .3)))
    if q > .5: fire_line(c, 1250, 1700, YF + 20, 120 * q, F.t, a=.9); c.new_path(); c.rectangle(0, 0, 2400, 1350); c.set_source_rgba(1, .5, .1, .12 * q); c.fill()
    c = F.screen()
    if q > .6: big_word(c, W / 2, 260, "FIRE", "ff7a2a", fade_in(F.u, 1.4), size=140)


# ================================================================ c10_n5 laugh → roar → no Crane left
@S("c10_n5")
def d12_laugh(F):
    """the fire-man laughs; HA HA turns into a roar of flame pouring out of his mouth"""
    c = F.set("forest_fire", (1300, 700, 1.35), (1300, 690, 1.4))
    fire_line(c, 0, 2400, YF + 20, 220, F.t, a=.8)
    fire_man(c, 1300, YF, 1.1, F.t, 1.0 + .2 * F.p); shake(F, 6)
    c = F.screen()
    for k in range(3):
        if F.u > .3 + k * .5: big_word(c, 500 + k * 450, 300 - k * 30, "HA", "ffb03a", fade_in(F.u, .3 + k * .5), size=90 + k * 30)


@S("c10_n5", "think.")
def d13_forget(F):
    """his face flickers and smears away into raw flame; a meter drains CRANE 100% → 0%"""
    c = F.set("forest_fire", (1300, 680, 1.4))
    fire_line(c, 0, 2400, YF + 20, 240, F.t, a=.85)
    q = ease(clamp(F.u / 4.0)); fire_man(c, 1300, YF, 1.15, F.t, 1.0 + q, face=q < .6)
    c = F.screen(); v = int(100 * (1 - q)); c.new_path(); rrect(c, 1320, 130, 520, 140, 22); c.set_source_rgba(.04, .05, .1, .78); c.fill()
    font(c, 30); text(c, "CRANE LEFT INSIDE", 1360, 180, (.85, .88, .95)); c.rectangle(1360, 205, 440 * v / 100, 34); fill(c, C("ff5a3a")); font(c, 34); text(c, f"{v}%", 1360 + 440 * v / 100 + 10, 236, (1, 1, 1))


@S("c10_n5", "hunger.")
def d14_hunger(F):
    """only hunger: a wall of flame with no shape at all rolls through the trees"""
    c = F.set("forest_fire", (1200, 640, 1.0), (1300, 650, 1.05))
    fire_line(c, -100, 2500, YF + 20, 520, F.t); fire_man(c, 1200, YF, 1.6, F.t, 2.0, face=False); embers(c, 1200, 600, 2400, 900, F.t)
    big_word(F.screen(), W / 2, 260, "ONLY HUNGER", "ff7a2a", fade_in(F.t, tw_("c10_n5", "hunger.")), size=100)


# ================================================================ c10_n6 toward the camp, Lily asleep
@S("c10_n6")
def d15_race(F):
    """the fire line races right through the forest, an arrow: CAMP PINE LAKE · 3 KM"""
    c = F.set("forest_fire", (1200, 680, 1.0))
    fx = -300 + 1500 * F.p; fire_line(c, -200, fx, YF + 20, 480, F.t); embers(c, fx - 200, 500, 600, 700, F.t)
    c = F.screen(); line(c, [(1300, 300), (1750, 300)], C("ffd24a"), 14); c.new_path(); c.move_to(1790, 300); c.line_to(1730, 260); c.line_to(1730, 340); fill(c, C("ffd24a"))
    ltag(c, 1300, 380, "CAMP PINE LAKE · 3 KM", "ffd24a", 1)


@S("c10_n6", "lily")
def d16_lily_tent(F):
    """the camp at night: tents by the lake, an orange glow over the hills; inside one tent Lily sleeps hugging a bunny"""
    c = F.set("camp_lake", (1200, 820, 1.6), (1210, 830, 1.9))
    glow(c, 1200, 560, 900, "ff7a2a", .25 + .1 * math.sin(F.t * 2))
    tent(c, 1200, 980, 520, "e8604a")
    c.save(); c.new_path(); c.move_to(1200 - 73, 980); c.line_to(1200, 980 - 234); c.line_to(1200 + 73, 980); c.close_path(); c.clip()
    c.new_path(); ell(c, 1190, 966, 70, 16); fill(c, C("4a6ab0"))                  # sleeping bag
    c.new_path(); c.arc(1240, 952, 15, 0, 7); fill(c, INK); _eye(c, 1236, 950, 4, "shut"); c.new_path(); c.arc(1228, 940, 9, 0, 7); fill(c, C("6a4024"))
    c.restore()
    c = F.screen(); name_card(c, 80, 140, "LILY", "asleep at camp", "f07aa8", fade_in(F.u, .3))


@S("c11_lily2")
def d17_lily_call(F):
    """Lily by the lake in her pyjamas, phone to her ear, the sky behind her orange"""
    c = F.set("camp_lake", (1200, 760, 1.7), (1210, 760, 1.85))
    glow(c, 1200, 560, 900, "ff7a2a", .35)
    F.ch(LILY, 1200, 1060, dict(face=0, expr="sad", ra_to=(1240, 1060 - .8 * LILY.h), la=CROSS, hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.0)}))


# ================================================================ c11_n1 300 kids, road gone
@S("c11_n1")
def d18_kids(F):
    """three hundred kids wade into the lake shallows in pyjamas, counsellors waving flashlights"""
    c = F.set("camp_lake", (1200, 820, 1.1), (1200, 820, 1.15))
    glow(c, 1200, 560, 900, "ff7a2a", .35)
    crowd_row(F, [300 + k * 110 for k in range(17)], 1000, seed=51, h=230, expr="worried")
    crowd_row(F, [250 + k * 120 for k in range(17)], 1060, seed=61, h=240, expr="shock")
    water_surface(c, 0, 2400, 990, 1400, F.t, top="3a3a5a", bot="10142a")
    c = F.screen(); counter = counter_val(F.u, 0, 1.5, 20, 300); ltag(c, 80, 220, f"{counter} KIDS", "ffd24a", 1)


@S("c11_n1", "road")
def d19_odds(F):
    """the three on a ridge watch the flames come; three red cards: ROAD GONE · PLANES 60 MIN · FIRE 10 MIN"""
    c = F.set("forest_fire", (1200, 760, 1.2), (1220, 760, 1.25))
    fire_line(c, -200, 1500, YF - 80, 360, F.t, a=.9)
    for k, (ch, x) in enumerate(((TANK, 1560), (FINN, 1720), (MAYA, 1860))): F.ch(ch, x, YF, dict(face=-1, expr="shock", la=DOWN, ra=DOWN))
    c = F.screen()
    for k, (w_, lab) in enumerate((("road", "ROAD: GONE"), ("planes", "FIRE PLANES: 60 MIN"), ("ten", "FIRE: 10 MIN"))):
        if F.t > tw_("c11_n1", w_): ltag(c, 80, 220 + k * 70, lab, "ff5a5a", fade_in(F.t, tw_("c11_n1", w_)))
    if F.t > tw_("c11_n1", "bigger"): big_word(c, W / 2, 700, "SOMETHING BIGGER", "c6ff4a", fade_in(F.t, tw_("c11_n1", "bigger")), size=80)


# ================================================================ c11_maya5 / finn1 the promise
@S("c11_maya5")
def d20_maya_no(F):
    """Maya grabs Finn's sleeve, eyes wet, shaking her head"""
    c = F.set("forest_fire", (1900, 760, 2.0), (1910, 760, 2.15))
    F.ch(FINN, 1860, YF, dict(face=1, expr="determined", la=DOWN, ra=DOWN))
    F.ch(MAYA, 2010, YF, dict(face=-1, expr="worried", la_to=(1890, 920), ra=(.4, 1.5)))


@S("c11_finn1")
def d21_promise(F):
    """close on Finn, firelight on his face: promise me"""
    c = F.set("forest_fire", (1860, 760, 2.6), (1860, 750, 2.8))
    F.ch(FINN, 1860, YF, dict(face=1, expr="determined", la=DOWN, ra_to=(1960, 900)))


# ================================================================ c11_n2 jump → eagle → keeps growing
@S("c11_n2")
def d22_jump(F):
    """Finn runs to the edge of the ridge and leaps into the orange sky — an eagle in mid-air"""
    q = morph_q(F.u, 1.4, .5)
    c = F.set("forest_fire", (1500, 700, 1.15), (1300, 600, 1.15))
    c.new_path(); c.move_to(1200, YF); c.line_to(1260, YF - 30); c.line_to(2500, YF - 30); c.line_to(2500, H); c.line_to(1200, H); fill(c, C("2a1e14"))
    x = 2000 - 600 * ease(clamp(F.u / 1.4)); y = YF - 30 - (0 if F.u < 1.4 else 200 * (F.u - 1.4))
    morph(c, q, x, y, 320, lambda c_: F.ch(FINN, x, y, walk_pose(600 * F.u, -1, FINN.h, run=True, expr="determined")),
          lambda c_: wing_bird(c_, x - 100 * (F.u - 1.4), y - 160, 1.4, -1, F.t, col="6a4a30", kind="eagle", flap=1.2), t=F.t)
    F.ch(MAYA, 2150, YF - 30, dict(face=-1, expr="shock", la=(1.7, .2), ra=DOWN))


@S("c11_n2", "growing,")
def d23_grow(F):
    """the eagle spreads wider and wider, its feathers turning to grey mist, until it is not an eagle any more"""
    c = F.dark((.45, .22, .12)); fire_line(c, -100, 2100, H + 40, 220, F.t, a=.8)
    q = ease(clamp(F.u / 3.6))
    wing_bird(c, 960, 460, 1.4 + 2.6 * q, 1, F.t, col="6a4a30", kind="eagle", span=1 + 1.5 * q, flap=.4 * (1 - q), glide=q)
    storm_cloud(c, 960, 420, 2400 * q, F.t, q, eye="finn")


# ================================================================ c11_n3 the storm cloud
@S("c11_n3")
def d24_cloud(F):
    """wide: a storm cloud two kilometres wide hangs over the burning forest, lime eyes deep inside"""
    c = F.dark((.3, .2, .16)); fire_line(c, -100, 2100, H, 300, F.t)
    storm_cloud(c, 960, 330, 2600, F.t, 1, eye="finn", light_a=.3 * (int(F.t * 3) % 5 == 0))
    c = F.screen(); ltag(c, 80, 600, "STORM CLOUD · 2 KM WIDE", "c6ff4a", fade_in(F.u, .3))
    if F.t > tw_("c11_n3", "fire"): big_word(c, W / 2, 820, "FIRE vs RAIN", "ffffff", fade_in(F.t, tw_("c11_n3", "fire")), size=110)


# ================================================================ c11_n4 thunder + rain
@S("c11_n4")
def d25_thunder(F):
    """thunder: a bolt cracks out of the cloud and the rain comes down in sheets over the flames"""
    c = F.dark((.22, .2, .24)); fire_line(c, -100, 2100, H, 300 * (1 - .4 * F.p), F.t)
    storm_cloud(c, 960, 300, 2600, F.t, 1, eye="finn", rain=clamp(F.u - .3), light_a=1 if F.u < .25 else 0)
    if F.u < .4: lightning(c, 900, 420, 820, 1000, seed=3, a=1 - F.u / .4, w=12); flash(F, F.t - F.u, .3)
    steam(c, 960, 1000, 1800, F.t, clamp(F.u - .8))


@S("c11_n4", "three")
def d26_kids_rain(F):
    """down at the lake: the kids tip their faces up into the rain, laughing, hands out"""
    c = F.set("camp_lake", (1200, 820, 1.25))
    crowd_row(F, [400 + k * 120 for k in range(14)], 1060, seed=61, h=240, cheer=1., expr="happy")
    F.ch(LILY, 1250, 1075, dict(face=0, expr="happy", la=(2.6, .4), ra=(2.6, .4)))
    water_surface(c, 0, 2400, 990, 1400, F.t, top="3a3a5a", bot="10142a")
    rain_band(c, 0, 2400, 0, 1350, F.t, 360, a=.5)


@S("c11_n4", "hisses.")
def d27_hiss(F):
    """the flames shrink under the downpour, hissing up in white steam — the fire screams"""
    c = F.set("forest_fire", (1200, 700, 1.1))
    h = 420 * (1 - .8 * ease(clamp(F.u / 3.0))); fire_line(c, -100, 2500, YF + 20, h, F.t)
    fire_man(c, 1200, YF, 1.4 * (1 - .5 * F.p), F.t, 2.0, face=False)
    steam(c, 1200, YF, 2200, F.t, 1); rain_band(c, 0, 2400, 0, 1350, F.t, 340, a=.5)
    c = F.screen(); big_word(c, W / 2, 260, "HSSSSS", "ffffff", fade_in(F.u, .3), size=110)


# ================================================================ c11_n5 Crane falls out, nameless
@S("c11_n5")
def d28_last_tree(F):
    """the last burning tree: the flames pull together into the shape of a man, who drops into the mud"""
    c = F.set("forest_fire", (1250, 820, 1.4))
    rain_band(c, 0, 2400, 0, 1350, F.t, 300, a=.45)
    tree_trunk(c, 1250, YF, 760, col="2a1e14")
    q = clamp((F.u - .8) / 1.2)
    if q < 1: flame_lick(c, 1250, YF - 520 + 400 * ease(q), 220, 300 * (1 - q * .5), F.t, a=1)
    if q > .4: F.ch(CRANE, 1250 + 80 * ease(clamp((q - .4) / .6)), YF, dict(face=0, kneel=1 if q >= 1 else 0, expr="shock", la=(.5, .6), ra=(.5, .6)), alpha=clamp((q - .4) * 3))
    steam(c, 1250, YF - 300, 400, F.t, .6)


@S("c11_n5", "staring")
def d29_nameless(F):
    """Crane on his knees in the mud, coat soaked grey, staring at his own hands; '...who?'"""
    c = F.set("forest_fire", (1330, 820, 2.2), (1330, 820, 2.35))
    rain_band(c, 0, 2400, 0, 1350, F.t, 240, a=.4)
    F.ch(CRANE, 1330, YF, dict(face=0, kneel=1, expr="worried", la_to=(1290, 990), ra_to=(1370, 990), look=(0, .8)))
    c.new_path(); ell(c, 1330, YF + 10, 260, 30); fill(c, C("3a2a1a"), .8)
    if F.t > tw_("c11_n5", "name."): bubble(c, 1500, 640, "...who am I?", 30, (-.6, 1), fade_in(F.t, tw_("c11_n5", "name.")))


# ================================================================ c11_n6 the cloud drifts away
@S("c11_n6")
def d30_drift(F):
    """the cloud's lime eyes go dark; slowly the wind drags it off toward the hills"""
    c = F.dark((.3, .34, .42))
    storm_cloud(c, 960, 340, 2400, F.t, 1, eye="finn" if F.u < 1.8 else None, rain=.25, drift=420 * F.p)
    c.rectangle(0, 1000, W, 80); fill(c, C("1e2a22"))
    c = F.screen(); big_word(c, W / 2, 820, "A CLOUD DOESN'T REMEMBER", "ffffff", fade_in(F.u, .6), size=70)


# ================================================================ c12_n1 the drawing
@S("c12_n1")
def d31_sign(F):
    """dawn at the lake: Maya, Lily and Tank hold up a huge piece of cardboard toward the sky"""
    c = F.set("camp_lake", (1200, 700, 1.25), (1220, 700, 1.3))
    rain_band(c, 0, 2400, 0, 1350, F.t, 120, a=.3)
    cy = 360 + 8 * math.sin(F.t * 2)                                              # held up ABOVE their heads
    F.ch(MAYA, 1000, 1060, dict(face=0, expr="determined", la_to=(960, cy + 200), ra_to=(1040, cy + 205), look=(0, -.8)))
    F.ch(TANK, 1420, 1060, dict(face=0, expr="determined", la_to=(1380, cy + 205), ra_to=(1460, cy + 200), look=(0, -.8)))
    F.ch(LILY, 1210, 1070, dict(face=0, expr="happy", la=(2.8, .2), ra=(2.6, .5), look=(0, -.8)))
    cardboard_drawing(c, 1210, cy, 620, 400, F.t)
    for hx_ in (960, 1040, 1380, 1460): c.new_path(); c.arc(hx_, cy + 202, 12, 0, 7); fill(c, INK)


@S("c12_n1", "drawing.")
def d32_close(F):
    """close on the drawing: a boy with messy hair, a crooked smile, a pigeon on his shoulder"""
    c = F.dark((.2, .22, .3))
    cardboard_drawing(c, W / 2, H / 2 - 40, 1300, 860, F.t, ang=-.02 + .01 * math.sin(F.u * 2))
    rain_band(c, 0, W, 0, H, F.t, 80, a=.25)


@S("c12_lily3")
def d33_lily_shout(F):
    """Lily on Tank's shoulders, both fists up, shouting at the sky"""
    c = F.set("camp_lake", (1300, 620, 1.8), (1300, 610, 1.95))
    F.ch(LILY, 1300, 1060 - TANK.h + 10 + .2 * LILY.h, dict(face=0, sit=1, expr="determined", mouth="open", la=(2.7, .3), ra=(2.7, .3), noshadow=1))   # sits on his shoulders, behind his head
    F.ch(TANK, 1300, 1060, dict(face=0, expr="happy", la_to=(1230, 1060 - .86 * TANK.h), ra_to=(1370, 1060 - .86 * TANK.h)))
    c = F.screen()
    if F.t > tw_("c12_lily3", "dessert!"): ltag(c, 80, 220, "STILL OWES: 30 DESSERTS", "f07aa8", fade_in(F.t, tw_("c12_lily3", "dessert!")))


# ================================================================ c12_n2 Tank whistles → inside the cloud
@S("c12_n2")
def d34_tank_whistle(F):
    """Tank puts two fingers in his mouth and whistles the kindergarten whistle; notes spiral up"""
    c = F.set("camp_lake", (1300, 760, 1.6))
    F.ch(TANK, 1300, 1060, dict(face=0, expr="determined", ra_to=(1300, 1060 - .86 * TANK.h), la=HIPS))
    F.ch(MAYA, 1080, 1060, dict(face=1, expr="worried", la=CROSS, ra=CROSS, look=(.4, -.8)))
    notes(c, 1300, 640, F.t, n=7, col=(1, 1, 1), spread=260)
    c = F.screen(); ltag(c, 80, 220, "LEARNED FROM MAYA", "1ea0a0", fade_in(F.t, tw_("c12_n2", "learned")))


@S("c12_n2", "inside")
def d35_inside(F):
    """inside the grey cloud: the faint drawing floats past — two lime eyes snap open: THAT'S ME"""
    c = F.dark((.32, .34, .4))
    r = random.Random(4)
    for k in range(30): c.new_path(); c.arc(r.uniform(0, W) + 20 * math.sin(F.t + k), r.uniform(0, H), r.uniform(80, 240), 0, 7); fill(c, (.5, .52, .58), .25)
    cardboard_drawing(c, 960 - 80 * F.p, 560, 700, 460, F.t, a=.45)
    if F.t > tw_("c12_n2", "me."):
        a = fade_in(F.t, tw_("c12_n2", "me.")); [_eye(c, 960 + sd * 120, 300, 40, "finn") for sd in (-1, 1)] if a > 0 else None
        big_word(c, W / 2, 900, "I'M FINN.", "c6ff4a", fade_in(F.t, tw_("c12_n2", "finn.")), size=110)


# ================================================================ c12_n3 the rain pulls together → splash
@S("c12_n3")
def d36_funnel(F):
    """over the lake the rain thickens into one twisting column"""
    c = F.set("camp_lake", (1200, 640, 1.0), (1200, 650, 1.08))
    storm_cloud(c, 1200, 140, 2000, F.t, 1, eye=None, rain=.2)
    q = ease(clamp(F.u / 2.6)); w_ = 600 * (1 - q) + 60
    rain_band(c, 1200 - w_ / 2, 1200 + w_ / 2, 200, 990, F.t, int(120 + 300 * q), a=.7)
    crowd_row(F, [500 + k * 120 for k in range(4)] + [1500 + k * 120 for k in range(4)], 1060, seed=71, h=240, expr="shock", look=(0, -.8))


@S("c12_n3", "falls")
def d37_splash(F):
    """a soaking-wet boy drops out of the column into the lake — a giant SPLASH"""
    c = F.set("camp_lake", (1200, 820, 1.3))
    q = clamp(F.u / .7); y = lerp(300, 1040, q * q)
    if q < 1: F.ch(FINN, 1200, y, dict(face=0, expr="shock", la=(2.6, .4), ra=(2.6, .4), ll=(.2, .3), rl=(-.2, .4), noshadow=1))
    water_surface(c, 0, 2400, 990, 1400, F.t, top="4a5a7a", bot="1a2440")
    if q >= 1: splash(c, 1200, 1000, F.t, F.t - F.u + .7, 3.0, (.85, .92, 1)); shake(F, 10, .7, 1.1)
    c = F.screen()
    if q >= 1: big_word(c, W / 2, 280, "SPLASH!", "8ad8ff", fade_in(F.u, .7), size=130)


# ================================================================ c12_maya6 you came back
@S("c12_maya6")
def d38_back(F):
    """Finn sits up waist-deep, spitting water; Maya splashes over and punches his arm; Lily jumps on his back"""
    c = F.set("camp_lake", (1200, 800, 1.7), (1210, 800, 1.8))
    F.ch(FINN, 1180, 1140, dict(face=1, sit=1, expr="happy", la=DOWN, ra=DOWN, noshadow=1))
    F.ch(MAYA, 1360, 1150, dict(face=-1, expr="happy", la_to=(1250, 1150 - .6 * MAYA.h) if (F.u % 1.6) < .4 else None, ra=HIPS, noshadow=1))
    F.ch(LILY, 1060, 1100, dict(face=1, expr="happy", la_to=(1140, 920), ra_to=(1160, 930), noshadow=1))
    water_surface(c, 0, 2400, 1040, 1400, F.t, top="4a6a8a", bot="1e3048")
    drips(c, 1180, 860, 120, F.t)


# ================================================================ c13 payoff
@S("c13_n1")
def d39_arrest(F):
    """daylight street: police walk a blank-eyed Crane to a car in handcuffs"""
    c = F.set("city_street", (1200, 860, 1.25), (1250, 860, 1.3))
    police_car(c, 1700, 1250, 1.0, -1, F.t)
    x = 1000 + 300 * clamp(F.u / 2.6)
    F.ch(CRANE, x, 1060, walk_pose(300 * clamp(F.u / 2.6), 1, CRANE.h, expr="tired", la=CROSS, ra=CROSS))
    for k, dx in enumerate((-110, 110)): F.ch(Ch(f"COP{k}", 400, "1e2a5a", "16204a", "1e2a5a", "1a1a1a", "short", "1a1a1a", kind="man", extra={"cap": "1e2a5a"}), x + dx, 1060, walk_pose(300 * clamp(F.u / 2.6) + k * 60, 1, 400, la_to=(x + dx * .4, 870)))
    c = F.screen(); ltag(c, 80, 220, "ARRESTED", "c6ff4a", fade_in(F.u, .4))


@S("c13_n1", "filmed")
def d40_news(F):
    """TV: Tank's shaky phone video of the fire-man — headline: REAL BANK ROBBER: DR. CRANE"""
    def cast(c_):
        draw_char(c_, NEWSW, 900, YF, None, dict(face=0, expr="happy", la=DOWN, ra=(1.0, 1.2)), F.t)
        c_.new_path(); rrect(c_, 1200, 300, 600, 380, 10); fill(c_, C("2a1a14")); fire_man(c_, 1500, 660, .5, F.t, 1.0)
    news(F, "tv_studio", cast, "REAL ROBBER: DR. CRANE", "Filmed by a seventh grader. Finn is cleared.", cam=(1250, 700, 1.15), col="2a9a4a")


@S("c13_n1", "hugs")
def d41_hug(F):
    """home: Mom squeezes Finn so hard he squashes flat for a second — a cartoon pancake"""
    c = F.set("living_room", (1150, 820, 1.7), (1160, 820, 1.8))
    sq = 1 - .35 * abs(math.sin(clamp((F.u - .6) / .8) * math.pi))
    c.save(); c.translate(1120, YF); c.scale(1 / sq ** .5, sq); c.translate(-1120, -YF)
    F.ch(FINN, 1120, YF, dict(face=1, expr="happy", la=DOWN, ra=DOWN)); c.restore()
    F.ch(MOM2, 1200, YF, dict(face=-1, expr="happy", la_to=(1080, 950), ra_to=(1100, 980)))
    c = F.screen()
    if sq < .8: ltag(c, 80, 220, "PANCAKE", "ffd24a", 1)


@S("c13_n2")
def d42_own(F):
    """Finn in front of his bedroom mirror: just himself, and he grins"""
    c = F.set("bedroom", (1600, 780, 1.6), (1620, 780, 1.7))
    c.new_path(); rrect(c, 1745, 560, 250, 560, 20); fill(c, C("8a6a4a")); c.rectangle(1765, 580, 210, 520); fill(c, C("b8d0dc"))   # standing mirror
    c.save(); c.rectangle(1765, 580, 210, 520); c.clip(); draw_char(c, FINN, 1880, YF - 20, FINN.h * .9, dict(face=-1, expr="happy", la=HIPS, ra=HIPS), F.t); c.restore()
    line(c, [(1790, 600), (1850, 700)], (1, 1, 1, .5), 8)
    F.ch(FINN, 1600, YF, dict(face=1, expr="happy", la=HIPS, ra=HIPS))
    c = F.screen()
    if F.t > tw_("c13_n2", "own."): big_word(c, W / 2, 260, "MY OWN SHAPE", "c6ff4a", fade_in(F.t, tw_("c13_n2", "own.")), size=90)


@S("c13_n2", "drawing")
def d43_wall(F):
    """the cardboard drawing pinned above the bed — just in case"""
    c = F.set("bedroom", (700, 600, 1.8), (700, 610, 2.0))
    cardboard_drawing(c, 650, 640, 420, 280, F.t, ang=.03)
    for px in (450, 850): c.new_path(); c.arc(px, 510, 8, 0, 7); fill(c, C("e83a3a"))
    c = F.screen(); ltag(c, 80, 220, "JUST IN CASE", "ffd24a", fade_in(F.t, tw_("c13_n2", "case.")))


@S("c13_n3")
def d44_rescue(F):
    """Crane's empty lab: Finn opens a tank and old Mimic walks onto his hand"""
    c = F.set("crane_lab", (1200, 760, 1.7))
    r = F.ch(FINN, 1150, YF, dict(face=1, expr="happy", ra=(.9, .8), la=DOWN))
    hx, hy = r["hands"]["ra"]; chameleon(c, hx - 10, hy - 6, 1.0, -1, F.t, "8a9078", look=(-1, -.3))
    c = F.screen(); ltag(c, 80, 220, "BACK TO THE ZOO · TOMORROW", "c6ff4a", fade_in(F.u, .4))


@S("c13_n3", "tonight,")
def d45_box_night(F):
    """night: a box with air holes on the desk; Mimic's eye peeks through a hole; Finn asleep in bed"""
    c = F.set("bedroom_night", (1250, 860, 1.2), (1270, 860, 1.25))
    in_bed(F, FINN_PJ, 900, 1000, FINN.h, dict(expr="tired", blink=1))
    air_box(c, 1520, YF, 1.0, 0)
    _eye(c, 1485, YF - 70, 5, None, (math.sin(F.t), 0))


# ================================================================ c14 sting + CTA
@S("c14_n1")
def d46_open_box(F):
    """morning: the box flaps are open; Lily sits on the floor giggling with Mimic on her hand"""
    c = F.set("bedroom", (1700, 860, 1.5), (1720, 860, 1.6))
    air_box(c, 1520, YF, 1.0, 1)
    r = F.ch(LILY, 1750, YF, dict(face=1, floor=1, expr="happy", ra=(.9, .8), la=DOWN))
    hx, hy = r["hands"]["ra"]; chameleon(c, hx, hy - 4, .7, -1, F.t, "8a9078", look=(-1, -.3))


@S("c14_lily4")
def d47_licked(F):
    """close: Lily holds up her hand to show Finn — Mimic's tongue flicks her finger"""
    c = F.set("bedroom", (1760, 900, 2.6), (1760, 900, 2.8))
    r = F.ch(LILY, 1750, YF, dict(face=1, floor=1, expr="happy", ra=(1.3, .9), la=DOWN))
    hx, hy = r["hands"]["ra"]; tg = clamp(math.sin(clamp((F.u - .4) / .6) * math.pi))
    chameleon(c, hx + 60, hy - 4, .7, -1, F.t, "8a9078", tongue=tg * .5, look=(-1, 0))


@S("c14_n2")
def d48_sneeze(F):
    """Lily sneezes — ACHOO — a pink-and-green flash..."""
    c = F.set("bedroom", (1000, 860, 1.4))
    q = morph_q(F.u, .5, .5)
    morph(c, q, 900, 1004, 200, lambda c_: F.ch(LILY, 900, 1000 + .2 * LILY.h, dict(face=-1, sit=1, ll=(1.5, 0), rl=(1.5, 0), expr="shock", la=(.4, 1.4), ra=(.4, 1.4))),
          lambda c_: quad(c_, 900, 1004, AS * .8, 1, F.t, 0, sp=LCAT, eye=None, look=(.4, 0)), t=F.t, col="ff8ac8")
    sneeze_fx(c, 940, 900, F.t, F.t - F.u + .45)
    quad(c, 560, 1004, AS * .9, 1, F.t, 0, sp=PET, eye=None, look=(1, 0))
    c = F.screen()
    if .4 < F.u < 1.2: big_word(c, 1300, 300, "ACHOO!", "ffffff", fade_in(F.u, .4), size=110)


@S("c14_n2", "two")
def d49_two_cats(F):
    """...and there are two cats on the bed: the orange one and a little cream one wearing Lily's pink hair-tie; Finn in the doorway, jaw on the floor"""
    c = F.set("bedroom", (1000, 860, 1.25))
    quad(c, 560, 1004, AS * .9, 1, F.t, 0, sp=PET, eye=None, look=(1, 0))
    quad(c, 860, 1004, AS * .8, -1, F.t, 0, sp=LCAT, eye=None, look=(-1, 0), pose=dict(head_dy=-4 * abs(math.sin(F.t * 4))))
    c.new_path(); c.arc(860 - 62 * .74, 1004 - 82 * .74 - 30, 9, 0, 7); fill(c, C("f07aa8"))
    F.ch(FINN, 1600, YF, dict(face=-1, expr="shock", mouth="open", la=(.4, 1.5), ra=(.4, 1.5)))
    c = F.screen(); big_word(c, W / 2, 260, "UH-OH.", "ffd24a", fade_in(F.u, .4), size=120)


@S("c14_n3")
def d50_cta(F):
    """end card: a ring of shapes — cheetah, elephant, eagle, whale, cloud — 'WHAT WOULD YOU TURN INTO FIRST?' + subscribe"""
    c = F.dark((.05, .06, .1)); glow(c, W / 2, H / 2, 900, "c6ff4a", .12)
    t = F.t; pos = [(360, 420), (760, 300), (1160, 300), (1560, 420)]
    quad(c, 380, 590, .5, 1, t, 1, dist=t * 500, sp=CHEETAH)
    quad(c, 780, 590, .27, 1, t, 0, sp=ELEPHANT)
    wing_bird(c, 1180, 450, .9, 1, t, col="6a4a30", kind="eagle")
    whale(c, 1580, 560, .18, -1, t)
    storm_cloud(c, 960, 150, 460, t, 1, eye="finn")
    font(c, 70); s1 = "WHAT WOULD YOU"; text(c, s1, W / 2 - tw(c, s1) / 2, 720, (1, 1, 1))
    font(c, 90); s2 = "TURN INTO FIRST?"; text(c, s2, W / 2 - tw(c, s2) / 2, 820, LIME)
    if F.t > tw_("c14_n3", "subscribe,"):
        a = fade_in(F.t, tw_("c14_n3", "subscribe,")); c.push_group(); c.new_path(); rrect(c, W / 2 - 230, 880, 460, 90, 45); fill(c, C("e8302a"))
        font(c, 44); text(c, "SUBSCRIBE", W / 2 - 140, 942, (1, 1, 1)); c.pop_group_to_source(); c.paint_with_alpha(a)
        font(c, 34); s3 = "PART 2 IS COMING"; text(c, s3, W / 2 - tw(c, s3) / 2, 1020, (.8, .85, .95, a))
