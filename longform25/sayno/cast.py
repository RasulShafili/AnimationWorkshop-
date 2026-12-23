"""Say No: people, clothes and continuity (data of storyboard.md, "Continuity per chapter"). Import before drawing.

    cast.state("c07_n6")        water, boxes, armbands, book ... at that line
    cast.clothes("BEN", line)   dict(outfit=..., wear=...) for M.draw / s.on
    cast.smiles(who, line)      does the town's order hold this person's mouth?"""
from filmkit.lib import K
from lines import L

LEADS = ("BEN", "ROSIE", "OMAR", "MIA", "MOM", "BAKER", "PIZZA", "PIKE")
ORDER = {lid: i for i, (_, lid, _, _) in enumerate(L)}
RAIN_YELLOW, BAND = "f6c62d", "ff8a2a"


def _body(who, **kw):
    K.CAST[who]["body"] = dict(K.CAST[who]["body"], **kw)
    K._spec.cache_clear()


# --------------------------------------------------------------- the people (hair, skin and clothes never change by accident)
K.CAST["MIA"].update(top="f2b53a", costume="cardigan", pants="6b4a3e", skirt="7d4a63", shoes="f4ede2")     # honey yellow, never pink
K._spec.cache_clear()
K.add("BAKER", "GRANNY", dict(costume="apron"), top="d98f6a", hair_col="b9a796", glasses=False, pants="6b5147", shoes="7a5a48", skirt=None)
_body("BAKER", height=1.50, posture=.34, belly=.45, shoulder_w=.215, hip_w=.27)
K.add("PIKE", "COACH", top="2f8f83", hat=None, skin="e6b98e", hair_col="5a3c28", pants="37404a")
K.add("PIZZA", "X43:adult:m", dict(costume="jacket"), top="cf3a34", hair="slick", hair_col="7a4526", skin="eebd92", hat="cap", hat_col="cf3a34",
      pants="4a4550", shoes="f0ede6", glasses=False)
_body("PIZZA", height=1.66, belly=.05, shoulder_w=.25, arm_thick=.078, hip_w=.2)
K.add("HOST", "X68:adult:m", dict(costume="suit"), top="6f3d74", pants="4a2a50", hair="slick", hair_col="2a1c18", skin="d9a57c", hat=None, glasses=False)
K.add("CAMERAMAN", "X710:adult:m", dict(costume="jacket"), top="6a6456", hair="crew", hat="cap", hat_col="504a42", glasses=False)
K.add("MASTER", "X57:elder:m", dict(costume="coat"), top="6b6f63", pants="3c3e42", hair="teacher", hat="police", hat_col="3f4a46", glasses=False)     # harbour master
K.add("DRIVER", "X22:adult:m", dict(costume="vest"), top="e9e2d0", hair="crew", hat="cap", hat_col="5f6b4e", glasses=False)                             # bus
K.add("KEEPER", "X31:adult:f", dict(costume="overalls"), top="c9d0a0", pants="5f7a4a", hat="cap", hat_col="5f7a4a", glasses=False)                     # zoo
K.add("WOMAN", "X90:adult:f", dict(costume="coat"), top="a9927c", skin="f3cfae", hair="wavybob", hair_col="8a4a2c", hat=None, glasses=False,
      scarf="8a4fc0", skirt=None, pants="4a4038")                                                          # the woman of c01, violet scarf
K.add("OWNER", "X84:adult:m", dict(costume="apron"), top="8c9a58", hair="sidep", skin="d9a57c", hat=None, glasses=False)                                # burning shop
K.add("CHESS1", "X13:teen:m", dict(costume="vest"), top="efe6cf", hair="sidep", hair_col="30241e", skin="f3cfae", hat=None, glasses=True)
K.add("CHESS2", "X20:teen:f", dict(costume="sweater"), top="9b5a6e", hair="park", hair_col="6a3e28", skin="b57c56", hat=None, glasses=False)
K.add("LOSTBOY", "X772:kid:m", dict(costume="puffer"), top="8fa04e", hat="beanie", hat_col="c9a05a", glasses=False)
K.add("LOSTMUM", "X73:adult:f", dict(costume="coat"), top="b0746a", hat=None, glasses=False)
SILENT = ("HOST", "CAMERAMAN", "MASTER", "DRIVER", "KEEPER", "WOMAN", "OWNER", "CHESS1", "CHESS2", "LOSTBOY", "LOSTMUM")


def _folk(prefix, n, first, ages, outfit=None, tops=("c57048", "89599a", "588554", "cd515f", "c68b38", "734756", "a07a52", "8f9a4a"), **wear):
    """n people of fixed looks, no beards (a beard hides the mouth: the smile is the story), nobody in blue"""
    out, i = [], first
    while len(out) < n:
        base = K.extra(i, age=ages[len(out) % len(ages)]); i += 1
        s = K.CAST[base]
        if "beard" in s["hair"] or s["hair"] == "hijab":
            continue
        k = len(out)
        out.append(K.add(f"{prefix}{k}", base, outfit, **{**({} if outfit else {"top": tops[k % len(tops)]}), **wear}))
    return tuple(out)


TOWN = _folk("TOWN", 18, 370, ("adult", "teen", "elder", "adult", "kid", "adult"))
TEAM = _folk("TEAM", 11, 500, ("teen",), dict(costume="jersey", top="3f9a78", pants="f4f2ee", shoes="3a3234"), hat=None, glasses=False)     # mint shirts, never blue
CLASS = _folk("PUPIL", 8, 560, ("teen",))
NURSES = _folk("NURSE", 11, 620, ("adult",), "scrubs", hat=None)
FIREMEN = _folk("FIRE", 5, 680, ("adult",), dict(costume="hiviz", top="b0573a", pants="4a4038"), hat=None)
HEIGHT = {who: K.height(who) for who in K.CAST}

# --------------------------------------------------------------- clothes
def dark(col, k=.62):
    v = [int(col[i:i + 2], 16) for i in (0, 2, 4)]
    return "%02x%02x%02x" % tuple(round(a * k + b) for a, b in zip(v, (4, 6, 12)))


def wet(who, base=None):
    """the same clothes soaked: everything darker, hair nearly black. Use as outfit="""
    s = K.spec(who, base)
    keys = {k: s[k] for k in ("top", "pants", "hair_col", "shoes", "skirt") if s.get(k) and isinstance(s[k], str)}
    o = {k: dark(v, .74 if k == "top" else .60) for k, v in keys.items()}
    o["brow_col"] = dark(s["hair_col"], .8)
    if base:
        o = {**dict(base), **o}
    return o


RAINCOAT = dict(costume="coat", top=RAIN_YELLOW, pants="2b2b41", shoes="e9b52a")
BELL_COAT = dict(costume="coat", top="8c5a50", pants="6b5147", hat="beanie", hat_col="b98a5a")
SUNDAY = dict(costume="blazer", top="7b6a48", pants="45403c")
WET = {}


def soaked(who):
    if who not in WET:
        WET[who] = wet(who)
    return WET[who]


# --------------------------------------------------------------- what is true at a line
BOXES = {"c03_b2": 0, "c03_n4": 1, "c03_n8": 11, "c03_n9": 18, "c03_n10": 26, "c04_n6": 60, "c06_n3": 200, "c06_n9": 400, "c06_n10": 400, "c06_r1": 400,
         "c06_n11": 400, "c08_n4": 11}
WATER = {"c01": "chest", "c02": "dry", "c03": "dry", "c05": .05, "c05_n10": "shoes", "c06": "belt", "c07": "chest"}
STORY = ("c01", "c02", "c03", "c04", "c05", "c06", "c07", "c08")
SEA_SETS = ("sn_harbour",)
FIRST_SMILE, LAST_SMILE = "c06_n3", "c07_r2"               # from the first tok of c06_n3 until ROSIE's "No!"
TIRED = ("c04_n3", "c04_n4", "c04_w1", "c04_n5")          # Mrs. Bell after two days: red eyes, flour, lids that sink (sn_kit.marks)
FREE = ("BEN", "LBEN", "OMAR", "KEVIN")                    # the order never reached them


def after(line, other):
    return ORDER[line] >= ORDER[other]


FUN = ("c01_n1", "c01_n2", "c01_n3")                       # the cold open starts with the power at work, by day, long before the storm


def town_smiles(line):
    """True while the order holds the town. c01 is the same night, told first."""
    return (line[:3] == "c01" and line not in FUN) or ORDER[FIRST_SMILE] <= ORDER[line] <= ORDER[LAST_SMILE]


def smiles(who, line):
    return town_smiles(line) and who not in FREE and not (who == "ROSIE" and line == LAST_SMILE)


def state(line):
    """continuity of one line. Every value can be overruled in the shot (Frame(s, water=..., boxes=...))."""
    ch = line[:3]
    water = WATER.get(line, WATER.get(ch, "dry"))
    if ch == "c07" and after(line, "c07_n6"):
        water = "chin"
    boxes = BOXES.get(line, 0)
    if ch == "c08" and after(line, "c08_n5"):
        boxes = 1
    return dict(chapter=ch, line=line, water=water, boxes=boxes, frame=ch == "c08" and after(line, "c08_n5"),
                bands=1 if ch == "c07" and after(line, "c07_n6") else 2,
                whistle=ch in ("c01", "c02", "c05", "c06", "c07"),
                book="wavy" if after(line, "c04_n9") else "flat",
                captain=ch in ("c03", "c04", "c05") and after(line, "c03_n5"),
                town=town_smiles(line), storm=ch == "c07" or (ch == "c01" and line not in FUN),
                coat=ch == "c04" and not after(line, "c04_n2"),
                poster="SUMMER DANCE" if ch == "c08" else "DANCE, SATURDAY")


def clothes(who, line, stage=""):
    """dict(outfit=, wear=) for this line; "stage" = set key (Omar's armbands only at the harbour, wet clothes only in the storm)"""
    st, sea = state(line), "harbour" in stage
    if st["storm"] and who in ("BEN", "OMAR"):
        return dict(outfit=soaked(who))
    if who == "ROSIE" and st["chapter"] == "c07":
        return dict(outfit=RAINCOAT)
    if who == "BAKER" and st["coat"]:
        return dict(outfit=BELL_COAT)
    if who == "OMAR" and "zoo" in stage and st["chapter"] == "c08":
        return dict(outfit=SUNDAY)
    if who == "OMAR" and line in ("c02_n8", "c02_n9"):
        return dict(wear=dict(hat="party", hat_col="e58b97"))
    return {}
