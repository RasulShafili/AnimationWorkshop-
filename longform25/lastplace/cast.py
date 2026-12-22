"""People of this film, all from lib_anime (26 named people + extras "X7:adult:f:police", see README_CAST.md).
New clothes: outfit= / wear= in the shot. Only BEN and LBEN wear blue."""
from filmkit.lib import K

LEADS = ("BEN", "ROSIE", "OMAR", "MOM")
HEIGHT = {who: K.height(who) for who in K.CAST}

from lines import L

LEADS += ("DAD", "COACH", "DOT")
IDS = {name: name for name in K.CAST}
IDS.update(DOT="X321:elder:f", BOY="X322:kid:m", GIRL="X323:kid:f",
           CLEANER="X324:adult:m", HOTDOG="X325:adult:m")
for prefix, count, seed, age in (("ROBBER", 3, 330, "adult"), ("RELAY", 2, 340, "teen"),
                                 ("LANE", 7, 350, "teen")):
    IDS.update({prefix + str(i): f"X{seed+i}:{age}:m" for i in range(1, count+1)})
ARENA = tuple(K.crowd(200, 904, ("teen", "adult", "elder", "kid")))
HEIGHT.update({name: K.height(actor) for name, actor in IDS.items()})
SHOES = dict(normal="ebe6dd", smoking="bba699", melted="69534a", spare="f4dfbc",
             white="ffffff", burning="e09354")
TEAM = dict(outfit="track", top="be383c", pants="393341")
BASE = dict(DOT=dict(outfit="shirt", top="418578", hat="cap", hat_col="285c50"),
            COACH=dict(outfit="track", top="963636"), GIRL=dict(outfit="dress", top="cf3945"),
            BOY=dict(hat="cap", hat_col="ffba37"), CLEANER=dict(outfit="overalls"),
            ROSIE=dict(top="f076a4", shoes="ee799b"), BEN=dict(outfit="hoodie", top="2879dc"))
for i, colour in enumerate(("949042","d16a38","623c67","7f4941","40837b","c74854","785494"),1):
    BASE[f"LANE{i}"] = dict(outfit="track", top=colour)
for i in range(1,4):
    BASE[f"ROBBER{i}"] = dict(outfit="stripe", top="554553", pants="352e36")

# Changes persist within each chapter. Use explicit overrides on inserts / flashbacks.
START = {
    # shoes, medal, emergency kit, Dad's sling
    1: ("white","over","trolley",True), 2: ("normal","under","pack",False),
    3: ("normal","under","pack",False), 4: ("spare","under","pack",False),
    5: ("spare","under","pack",False), 6: ("smoking","under","ben_cart",False),
    7: ("white","over","trolley",True), 8: ("white","over","trolley",True)}
CHANGES = dict(c01_n7=dict(shoes="smoking",medal="under",kit="pack",sling=False),
    c02_n2=dict(shoes="smoking"), c02_n3=dict(shoes="normal"), c02_n9=dict(medal="over"),
    c02_r1=dict(medal="under"), c02_n10=dict(duty=True), c03_n4=dict(swim=True), c03_n5=dict(swim=False), c03_n10=dict(shoes="melted"), c03_n11=dict(shoes="spare"),
    c05_n3=dict(relay=True,kit="bench"), c05_o1=dict(relay=False), c05_n8=dict(kit="trolley"),
    c05_n9=dict(kit="ben_cart"), c06_n4=dict(shoes="melted"), c06_n6=dict(sling=True),
    c06_n8=dict(medal="off"), c06_n10=dict(medal="over",shoes="white",kit="trolley"),
    c07_n15=dict(shoes="burning"), c08_n4=dict(relay=True), c08_n5=dict(relay=False))
STATES = {}
for chapter, lid, _, _ in L:
    no = int(chapter[1:])
    if chapter not in STATES:
        STATES[chapter] = dict(zip(("shoes","medal","kit","sling"), START[no]), relay=False, swim=False, duty=False)
        current = STATES[chapter]
    current = STATES[lid] = {**current, **CHANGES.get(lid,{})}


def wardrobe(name, line, **changes):
    state = {**STATES[line], **changes}
    wear = BASE.get(name, {}).copy()
    if name.startswith("RELAY") or (name == "OMAR" and state["relay"]):
        wear.update(TEAM)
    if state["swim"] and (name == "BEN" or name.startswith("LANE")):
        wear.update(outfit="swim")
    if state["duty"]:
        if name == "DAD":
            wear.update(outfit="worker",top="70473c",hat="hardhat",hat_col="d94330")
        elif name == "MOM":
            wear.update(outfit="pyjama")
    if name == "BEN":
        wear.update(shoes=SHOES[state["shoes"]])
        if state["relay"]:
            wear.update(outfit="track")
    if name == "OMAR":
        wear.update(pack=state["kit"] == "pack")
    if name == "DAD" and state["sling"]:
        wear.update(outfit="shirt",top="a97850")
    return IDS.get(name,name), wear, state
