"""c04 KAI + THE TURN (isC1 2026-12-21) — the green valley, Kai (22 years, white hair + beard) on his carved chair;
'I built a chair'; 8,000 scratched days; 'Don't take more than it gives' / 'Rules are for slow people'; the dam
(genius beat) and the rising lake; the ice cream machine runs all night while Kai's river goes quiet; morning: dust,
flapping fish, wilted tomatoes; Kai pockets one dry tomato; your genius just hurt someone.
The river is ALWAYS per-frame FX on kai+dry (F.river level 1 = full, 0 = dry)."""
import math

import is_kit as KT
import is_kit_c1 as K1
import is_fx as F
import is_moves as M
import is_action as AX
import cast as CA
from is_kit import B, act, mv, seg, lerp, eout, sc_at, cue
from is_kit_c1 import ease, clamp, place

KG, KA, KN, DM, BN, VO = "kai", "kai+dry", "kai:night", "dam", "bencity:night", "volcano"

INSERTS = {"c04_scratches"}
AIR = set()
WAIVE = {}
NO_NEAR = {"c04_beard_weather", "c04_chair_detail", "c04_kai_rule", "c04_ben_rules", "c04_wilt", "c04_kai_pocket",
           "c04_ben_guilt", "c04_scratches"}

CHAIR = (900, 1090)               # Kai's chair spot (kai marks seats.chair, floor)

CUTS = [
    ("c04_n1", [B(KG, 1100, 700, .9, "c04_valley_walk", "wide"),
                B(KG, 950, 830, 1.7, "c04_kai_chair", "full"),
                B(KG, 960, 900, 2.6, "c04_beard_weather", "close")], [("he", .25, -.1), ("beard", .68, -.35)]),
    ("c04_k1", [B(KG, 930, 820, 1.7, "c04_kai_talk", "medium", True)], None),
    ("c04_n2", [B(KG, 880, 860, 2.4, "c04_chair_detail", "close")], None),
    ("c04_n2b", [B(KG, 860, 900, 3.0, "c04_scratch_close", "close"),
                 B(KA, 1200, 675, .8, "c04_scratches", "close"),
                 B(KG, 1000, 820, 1.6, "c04_tally_genius", "full")], [("scratched", .3, -.1), ("eight", .7, -.15)]),
    ("c04_k2", [B(KG, 920, 840, 2.0, "c04_kai_rule", "close", True)], None),
    ("c04_b1", [B(KG, 1350, 800, 2.6, "c04_ben_rules", "close", True)], None),
    ("c04_n3", [B(DM, 1200, 760, 1.0, "c04_dam_carry", "wide"),
                B(DM, 900, 760, 1.8, "c04_dam_invent", "full"),
                B(DM, 1200, 640, .95, "c04_lake_rise", "wide")], [("so", .4, -.1), ("across", .65, -.1)]),
    ("c04_n4", [B(BN, 1250, 800, 1.3, "c04_ice_night", "full"),
                B(BN, 1300, 700, 2.6, "c04_ice_close", "close"),
                B("kai:night", 700, 760, 1.2, "c04_hut_night", "full"),
                B(KN, 1700, 900, 1.3, "c04_river_quiet", "full")], [("all", .2, -.1), ("on", .45, -.1), ("river", .72, -.1)]),
    ("c04_n5", [B(KA, 1300, 760, .95, "c04_garden_dust", "wide"),
                B(KA, 1900, 1080, 2.4, "c04_fish", "close"),
                B(KA, 1150, 1080, 2.6, "c04_wilt", "close")], [("garden", .25, -.1), ("twenty", .55, -.1)]),
    ("c04_n6", [B(KA, 1150, 820, 1.4, "c04_kai_quiet", "full"),
                B(KA, 1170, 860, 2.6, "c04_kai_pick", "close"),
                B(KA, 1150, 900, 2.2, "c04_kai_pocket", "medium")], [("he", .33, -.1), ("puts", .7, -.1)]),
    ("c04_n7", [B(KA, 1500, 900, 1.5, "c04_ben_guilt", "full"),
                B(KA, 1560, 860, 2.8, "c04_ben_guilt_close", "close"),
                B(VO, 1250, 432, 1.25, "c04_worse", "wide")], [("never", .35, -.1), ("and", .6, -.1)]),
]

K1.CAM.update({
    "c04_valley_walk": dict(z=(1., 1.08), x=(-150, 60), curve="lin"),
    "c04_kai_chair": dict(z=(1., 1.1), curve="lin"),
    "c04_beard_weather": dict(z=(1., 1.1), curve="lin"),
    "c04_kai_talk": dict(z=(1., 1.06), curve="lin"),
    "c04_chair_detail": dict(z=(1.1, 1.0), x=(-40, 40), curve="lin"),
    "c04_scratches": dict(z=(1., 1.0), x=(-300, 300), curve="lin"),
    "c04_tally_genius": dict(z=(1.1, .98), curve="whip"),
    "c04_kai_rule": dict(z=(1., 1.1), curve="lin"),
    "c04_ben_rules": dict(z=(1., 1.08), curve="lin"),
    "c04_dam_carry": dict(z=(1., 1.06), x=(-100, 100), curve="lin"),
    "c04_dam_invent": dict(z=(1.12, 1.0), curve="whip"),
    "c04_lake_rise": dict(z=(1., 1.08), y=(40, 0), curve="lin"),
    "c04_ice_night": dict(z=(1., 1.08), curve="lin"),
    "c04_river_quiet": dict(z=(1., 1.12), curve="lin"),
    "c04_garden_dust": dict(z=(1.1, 1.0), curve="ease"),
    "c04_fish": dict(z=(1., 1.1), curve="lin"),
    "c04_wilt": dict(z=(1., 1.12), curve="lin"),
    "c04_kai_quiet": dict(z=(1., 1.06), curve="lin"),
    "c04_kai_pocket": dict(z=(1., 1.1), curve="lin"),
    "c04_ben_guilt": dict(z=(1., 1.15), curve="lin"),
    "c04_worse": dict(z=(1., 1.2), curve="lin"),
})

AX.HITS.update({
    "c04_dam_invent": [(-.6, .9, "spray")],
    "c04_tally_genius": [(-.2, .5, "none")],
})
AX.THUMPS.update({"c04_ben_guilt": [.25], "c04_worse": [.6]})


def move(cam, shot, u):
    return K1.move(cam, shot, u, ("c04_",))


def overlay(c, shot, u, t, camera):
    pass


# ------------------------------------------------------------------ helpers
def river(k, level=1., stage=KA):
    """the river as per-frame FX: on the green plates the baked water is first covered by the dry bed of the same
    view (clip to marks water.river), then F.river at `level`."""
    if "+dry" not in stage:
        dry = stage.replace("kai", "kai+dry", 1) if ":" not in stage else stage + "+dry"
        c = k.c
        c.save()
        pts = KT.S.marks(KA)["water"]["river"]
        c.move_to(*pts[0])
        for p_ in pts[1:]:
            c.line_to(*p_)
        c.close_path(); c.clip()
        KT.full_plate(k, dry)
        c.restore()
    F.river(k.c, k.t, level)


def kai_sit(k, emo="smile", talk=False, stage=KA):
    fl = CHAIR[1]
    sc = sc_at(stage, fl)
    p = M.sit_chair(k.t, 1, "KAI")
    p["emo"] = emo
    if talk:
        p.pop("mouth", None)
    p["lean"] = p.get("lean", 0.) + .025 * math.sin(k.t * 1.4)         # never a frozen sitter (QA FROZEN)
    lx, ly = p.get("look", (0., 0.))
    p["look"] = (lx + .08 * math.sin(k.t * .9), ly + (.06 * math.sin(k.t * 3.1) if talk else 0.))
    r = mv(k, "sit_chair", "KAI", CHAIR[0], fl, 1, sc, over=p)
    return r


def ben_crown(k, x, fl, d=-1, emo="smile", talk=False, stage=KA, g=0.):
    p = M.crown_pose(k.t, d, "BEN")
    p["emo"] = emo
    p["lean"] = p.get("lean", 0.) + .02 * math.sin(k.t * 1.7)          # weight shift, never frozen
    if talk:
        p.update({k_: v for k_, v in M.talk(k.t, d, "BEN", emo).items() if k_ in ("reach",)})
    return mv(k, "crown", "BEN", x, fl, d, sc_at(stage, fl), over=p, genius=g)


# ------------------------------------------------------------------ c04_n1 – n2b
def c04_valley_walk(k):
    """the green valley, river full and singing; you (crowned) and Omar walk in toward the hut."""
    river(k, 1., KG)
    kai_sit(k, stage=KG)
    fl = 1180
    sc = sc_at(KA, fl)
    x, moving = KT.walk_to(k, "BEN", sc, 1350, -1, t_stop=k.dur * .9)
    KT.walker(k, "BEN", x, fl, -1, moving, sc, emo="smile", over={"_crown": True})
    xo, mo = KT.walk_to(k, "OMAR", sc_at(KA, 1210), 1560, -1, t_stop=k.dur * .9)
    KT.walker(k, "OMAR", xo, 1210, -1, mo, sc_at(KA, 1210), emo="happy")


def c04_kai_chair(k):
    """Kai on his carved chair: white hair, white beard, 22 years of island."""
    river(k, 1., KG)
    kai_sit(k, stage=KG, emo="neutral")


def c04_beard_weather(k):
    """close: his beard has its own weather — a tiny cloud drizzles over it, a butterfly lands."""
    river(k, 1., KG)
    r = kai_sit(k, stage=KG, emo="smile")
    hx, hy, R = r["head"]
    cx, cy = hx + .60 * R, hy + .67 * R
    for dx,dy,rr in ((0,0,.35),(.31,.06,.24),(-.32,.06,.25)):
        K1.oval(k.c,cx+dx*R,cy+dy*R,rr*R,rr*R*.64,"e9edf3",1.3)
    for j in range(5):
        u=(k.t*1.9+j*.41)%1
        xx=cx+(.136*j-.36)*R
        yy=cy+(.24+.36*u)*R
        K1.line(k.c,[(xx,yy),(xx,yy+.09*R)],"348ed2",3,.95)
        K1.oval(k.c,xx,yy+.09*R,.033*R,.038*R,"76d2ff",.6)


def c04_kai_talk(k):
    """'A city in three weeks? I built a chair.' (dialogue) — you in your crown at the edge of frame."""
    river(k, 1., KG)
    kai_sit(k, emo="smile", talk=True, stage=KG)
    mv(k, "idle", "OMAR", 1445, 1140, -1, sc_at(KG,1140), emo="smile")
    ben_crown(k, 1250, 1150, -1, stage=KG)


def c04_chair_detail(k):
    """'It's a very good chair.' — close on the carving, a little sparkle."""
    river(k, 1., KG)
    r = kai_sit(k, stage=KG, emo="smile")
    hx, hy, R = r["head"]
    KT.burst(k, hx - 1.2 * R, hy + 2.6 * R, 2 * R, kind="spark")
    if (k.u % .8) < .25:
        K1.halo(k.c, hx - 1.3 * R, hy + 2.8 * R, .3 * R, .3 * R, "fff7c0", .8)


def c04_scratches(k):
    """insert: the back of the chair, eight thousand scratched lines in fives (slow pan)."""
    c = k.c
    KT.gradient(c, 0, 0, 2400, 1350, "a5713f", "7d5128")
    for row in range(14):
        y = 120 + row * 85
        for g in range(22):
            x = 60 + g * 108 + (row % 2) * 30
            for j in range(4):
                K1.line(c, [(x + j * 16, y), (x + j * 16 + 3, y + 58)], "4a2c14", 4)
            K1.line(c, [(x - 6, y + 46), (x + 62, y + 12)], "4a2c14", 4)


def c04_tally_genius(k):
    """genius click: you count them in a blink — '8,030 DAYS' glows over the chair."""
    river(k, 1., KG)
    r = kai_sit(k, stage=KG, emo="neutral")
    b = ben_crown(k, 1250, 1150, -1, "focused", g=1., stage=KG)
    age = KT.hit_age(k)
    hx, hy, R = b["head"]
    KT.pulse(k, hx, hy, 3 * R, age)
    mv(k, "idle", "OMAR", 1445, 1140, -1, sc_at(KG,1140), emo="smile")
    K1.formula(k, "8,030 DAYS", 900, 615, 64, t0=k.lu - k.u + max(0., KT.hit_u(k)))


def c04_kai_rule(k):
    """'The island has one rule. Don't take more than it gives.' (dialogue) — Kai close, serious."""
    river(k, 1., KG)
    kai_sit(k, emo="neutral", talk=True, stage=KG)


def c04_ben_rules(k):
    """'Rules are for slow people.' (dialogue) — you, crowned, smirking."""
    river(k, 1., KG)
    ben_crown(k, 1350, 1150, -1, "smile", True, stage=KG)


# ------------------------------------------------------------------ c04_n3 – n4 (dam)
def dam_lake(k, level, flow, building=False):
    c = k.c
    crest = KT.S.marks(DM)["tops"]["crest"][2]
    KT.paint_layer(c, DM, "far")
    # The far bank sits behind the barrier. Water shows around its shoulders.
    top = crest + 9 + (1-level)*164
    rising = k.shot.action == "c04_lake_rise"
    width = 392 + level*226
    if rising:
        width += 217*ease(seg(level,.25,1))
    lip = [(1200+width*(i/40-1),top+2*math.sin(i*.72+k.t*3)) for i in range(81)]
    KT.poly(c,lip+[(1820,840),(580,840)],"459fbf",1)
    KT.line(c,lip,"c6faf5",3)
    for i in range(26):
        x = 1200 + (width-48)*math.cos(i*2.8) + 7*math.sin(i+k.t*3)
        y = top+8+(i*27)%int(828-top)
        KT.line(c,[(x-16,y),(x+16,y)],"b9efed",2)
    c.save()
    if building:
        # Two bottom courses, open gap for the last stack.
        c.rectangle(0,crest+144,2400,900)
        c.clip()
    KT.paint_layer(c,DM,"mid")
    c.restore()
    # Sloping banks frame the two visible ends of the impoundment.
    for d in (-1,1):
        shore = ([(880,551),(814,615),(730,658),(495,720),(530,839),(890,839)] if rising else
                 [(650,551),(568,592),(536,646),(495,733),(530,839),(660,839)])
        KT.poly(c,[(1200+d*x,y) for x,y in shore],"559b42",0)
        for i in range(4):
            F.City.N.bush(c,1200+d*((897-i*62 if rising else 683-i*9)),648+i*68,2.1,78,i+17)
        for i in range(6):
            x,y = (728-38*i,695+31*i) if rising else (565-6*i,665+37*i)
            F.City.N.rock(c,1200+d*x,y,110,53,"807868",i,1.5,moss=True)
        if not building:
            # Masonry abutments lap both the log ends and the bank.
            KT.poly(c,[(1200+d*x,y) for x,y in [(420,586),(530,570),(565,806),(411,806)]],"786e61",1)
            for j in range(6):
                F.City.N.rock(c,1200+d*(474-4*j+9*math.sin(4*j)),602+40*j,162+12*(j%3),65+j%2*9,("918879","81796c","9e9381")[j%3],30+j,1.6,moss=j in (0,4))
    # Cover the baked stream, keeping the rock apron over the source.
    KT.poly(c,[(1172,878),(1257,878),(1312,1000),(1355,1370),
               (1188,1370),(1158,1000)],"8a7a5a",0)
    for j in range(22):
        x,y = 1080+(j*113)%320,920+(j*71)%425
        KT.oval(c,x,y,6+j%8,4+j%5,"736550" if j%2 else "a6967a",1)
    if flow>.005:
        rows=[]
        for i in range(31):
            u=i/30
            mid=1210+61*u+(1-flow)*math.sin(u*13)*13
            w=(29+53*u)*flow
            rows.append((878+485*u,mid-w,mid+w))
        if flow < .12:
            for i,((y,a,b),(yy,aa,bb)) in enumerate(zip(rows,rows[1:])):
                q=.73+.29*math.cos(i*1.7-k.t*6)
                x=(a+b)/2+4*math.sin(i*1.2)
                xx=(aa+bb)/2+4*math.sin((i+1)*1.2)
                KT.line(c,[(x,y),(xx,yy)],"409daa",flow*126*q)
                if i%4==1:
                    KT.oval(c,x,y,flow*230,flow*88,"83c6c8",0)
            for j in range(22):
                x,y = 1080+(j*113)%320,920+(j*71)%425
                KT.oval(c,x,y,6+j%8,4+j%5,"736550" if j%2 else "a6967a",1)
        else:
            F._rush(c,k.t,rows,0)


def c04_dam_carry(k):
    """Ben City needs water: Tank and Rosie carry crates of stones toward the river."""
    dam_lake(k, .1, 1., True)
    fl = 1180
    x, mv_ = KT.walk_to(k, "TANK", sc_at(DM, fl), 1000, 1, t_stop=k.dur)
    mv(k, "carry", "TANK", x, fl, 1, sc_at(DM, fl), walking=mv_)
    x2, m2 = KT.walk_to(k, "ROSIE", sc_at(DM, 1240), 820, 1, t_stop=k.dur)
    mv(k, "carry", "ROSIE", x2, 1240, 1, sc_at(DM, 1240), walking=m2)


def c04_dam_invent(k):
    """genius beat: you on the crest hammer the last log home — spray burst, the river stops."""
    dam_lake(k, .25, 1-.974*ease(seg(k.p,.1,.66)))
    mk = KT.S.marks(DM)["stand"]
    x, fl = mk["crest_l"]
    place(k, "BEN", "hammer", x, fl, 1, DM, genius=1.)
    age = KT.hit_age(k)
    KT.burst(k, x + 120, fl - 20, 300)
    K1.formula(k, "Q = 0", x + 250, fl - 260, 46, t0=k.lu - k.u + KT.hit_u(k))


def c04_lake_rise(k):
    """the lake climbs up the logs behind the dam."""
    dam_lake(k, .25 + .75*ease(k.p), .026*(1-ease(seg(k.p,0,.18))))


def c04_ice_night(k):
    """night: the ice cream machine still cranking, lights on, kids with cones."""
    churn(k)
    for j, x in enumerate((1570, 1820)):
        p = M.idle(k.t, -1, "BEN", "happy")
        p["reach"]["l"]=(-.20,-.50+.025*math.sin(k.t*4+j))
        r=KT.extra(k,j+5,x,1180,p,sc_at("bencity",1180))
        hx,hy=r["hands"]["l"]
        KT.poly(k.c,[(hx-23,hy-39),(hx+23,hy-39),(hx,hy+21)],"e7a354",2)
        KT.oval(k.c,hx,hy-45,25,22,("ffc8da","fff5c8")[j],2)
        M._hand(k.c,CA.extra(j+5),r,"l")


def churn(k):
    c=k.c
    s=F.P(985,F.City.BC_HZ)/150
    x=1250+108*s
    c.save();c.rectangle(940,450,600,535-124*s);c.clip()
    F.ice(c,k.t,55)
    c.restore()
    y=985-124*s
    F.City.shadow(c,x,1086,84,.5)
    KT.box(c,x-34,y+46,68,1086-y-46,"955933",4)
    KT.box(c,x-44,1071,88,16,"714226",4)
    KT.box(c,x-46,y+43,92,14,"b97847",4)
    KT.box(c,x-37,y,74,46,"e69c52",7)
    KT.oval(c,x,y,38,10,"fff0c2",2)


def c04_river_quiet(k):
    """Kai's side, night: the river sinks into its bed, the last trickle stops."""
    river(k, .7*(1-ease(seg(k.p,0,.48))), KN)


# ------------------------------------------------------------------ c04_n5 – n7
def c04_garden_dust(k):
    """morning: the river bed cracked and dry, the garden brown."""
    for j, x in enumerate((1050, 1200, 1350, 1500)):
        F.wilt(k.c, x, 1150 + 20 * (j % 2), 1., 170)


def c04_fish(k):
    """close: a fish flapping on the dry stones."""
    F.fish(k.c, 1900, 1180, k.t, 220)


def c04_wilt(k):
    """close: a tomato plant collapsing, its fruit browning (twenty-two years)."""
    F.wilt(k.c, 1150, 1260, .4 + .6 * ease(seg(k.u, 0, k.dur)), 260)


def kai_stand(k, x, fl, p):
    return act(k, "KAI", x, fl, p, sc_at(KA, fl))


def c04_kai_quiet(k):
    """Kai stands in the dead garden. He doesn't shout."""
    for j, x in enumerate((1300, 1450)):
        F.wilt(k.c, x, 1160, 1., 170)
    p = M.idle(k.t, 1, "KAI", "sad")
    p["look"] = (.4, .6)
    kai_stand(k, 1150, 1200, p)


def c04_kai_pocket(k):
    """he picks one dry tomato and puts it in his pocket (the hand holds it the whole way)."""
    fl = 1200
    sc = sc_at(KA, fl)
    h = CA.height("KAI") * sc
    q = ease(seg(k.u, .1, 1.1)) if k.a == "c04_kai_pocket" else 0.
    a, b = M.lead(1)
    p = M.idle(k.t, 1, "KAI", "sad")
    hx, hy = lerp(.22, .12, q), lerp(-.62, -.42, q)
    p["reach"] = {a: (hx, hy), b: (-.06, -.38)}
    p["look"] = (.5, .5)
    r = kai_stand(k, 1150, fl, p)
    tx, ty = r["hands"][a]
    if q < .97:
        F.tomato(k.c, tx, ty - .02 * h, .5 * h, state=1.)


def c04_ben_guilt(k):
    """you on the dry river bank looking at Kai's dead garden; the genius rings flicker and fade."""
    fl = 1220
    g = max(0., .6 * (1 - seg(k.lu, 0, 4.)) * (.6 + .4 * math.sin(k.t * 11)))
    ben_crown(k, 1600, fl, -1, "sad", g=g, stage=KA)


def c04_ben_guilt_close(k):
    """close: the smile is gone."""
    c04_ben_guilt(k)


def c04_kai_pick(k):
    """he turns a dry tomato over in his fingers."""
    c04_kai_pocket(k)


def c04_ice_close(k):
    """close: the crank spinning, scoop after scoop under the fairy lights."""
    churn(k)


def c04_hut_night(k):
    """Kai's side at night: one lamp in the hut window, the river still talking — for now."""
    river(k, 1. - .3 * seg(k.u, 0, k.dur), "kai:night")


def c04_scratch_close(k):
    """close on the chair's back beside Kai: rows of scratched lines."""
    river(k, 1., KG)
    kai_sit(k, "neutral", stage=KG)
    c = k.c
    # Small groups of tally notches on the existing back post.
    h = KT.hp("KAI", KG, CHAIR[1])
    x = CHAIR[0]-.19*h
    for row in range(9):
        y = 830 + row*12
        for j in range(4):
            K1.line(c, [(x-3+j*2,y),(x-3+j*2,y+7)], "47230f", 1)
        K1.line(c, [(x-4,y+6),(x+4,y+1)], "ffe5ac", 1)


def c04_worse(k):
    """aerial, slow push: the dam, the dry valley — and the volcano breathing a dark wisp."""
    cx, cy = KT.S.marks("volcano:red")["props"]["crater"]
    F.smoke(k.c, cx, cy + 21, k.t, 34, 300, True)


ACT = {n: f for n, f in globals().items() if n.startswith("c04_") and callable(f)}
