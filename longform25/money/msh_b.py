"""Line-relative blocking and animation for chapters 05–10."""
from functools import lru_cache
import math
import random

import acting as A
import ifnlib as I
import sets_kit as K
import storyboard as S
import mcast as C
import msets as Sets
from msh_a import actor, beat, face, penny

F = K.FLOOR
M = K.MARKS
B = Sets.MARKS
STAGES = {
    "bank": ("bank", "day", (("counter", False),)),
    "pig_room": ("bedroom", "day", ()),
    "new_bike": ("bike_shop", "day", (("price", "$655"),)),
    "elm": ("bakery", "day", (("bench", False), ("stand", False))),
    "lunch": ("money:cafeteria", "day", ()),
    "rent": ("money:hallway", "night", ()),
    "driver": ("money:driver", "day", ()),
    "watch": ("money:kitchen_view", "day", ()),
    "collapse": ("kitchen", "day", (("table", False), ("pendant", False))),
    "garage_family": ("garage", "day", (("pig", False),)),
    "cookies": ("grocery_checkout", "night", ()),
    "backpacks": ("warehouse", "day", ()),
    "show": ("studio", "day", ()),
    "audience": ("studio", "day", ()),
    "counter": ("studio", "day", ()),
    "airdrop": ("main_street", "day", ()),
    "prices": ("main_street", "day", ()),
    "germany": ("main_street", "day", ()),
    "oven": ("money:oven", "dusk", ()),
    "step": ("money:dusk_bakery", "dusk", ()),
}


def register(r):
    def cuts(line, *entries):
        r.cut(line, [beat(stage, camera, action, size, dialogue)
                     for stage, action, camera, size, dialogue in entries])

    def s(stage, action, x, y, zoom, size="medium", dialogue=False):
        return stage, action, (x, y, zoom), size, dialogue

    cuts("c05_n1", s("bank", "basket", 1180, 825, 1.27, "wide"),
         s("bank", "count", 1435, 755, 1.83))
    cuts("c05_pratt1", s("bank", "wheelbarrow", 1510, 765, 2.2, dialogue=True))
    cuts("c05_n2", s("bank", "bills", 1000, 840, 1.77),
         s("pig_room", "pennies", 1355, 874, 1.69))
    cuts("c05_n3", s("new_bike", "purchase", 1120, 838, 1.36),
         s("new_bike", "saddle", 1365, 885, 2.2, "wide"),
         s("elm", "ride", 1260, 871, 1.27, "wide"))
    cuts("c05_n4", s("lunch", "savings", 1180, 850, 1.52),
         s("lunch", "jar", 1290, 865, 2.05),
         s("lunch", "offer", 1155, 855, 1.82))
    cuts("c05_kai1", s("lunch", "nah", 1320, 817, 2.12, dialogue=True))
    cuts("c05_n5", s("lunch", "bully", 1180, 825, 1.47),
         s("lunch", "pay_dex", 1170, 845, 1.88),
         s("lunch", "dex_stare", 1315, 790, 2.3))
    cuts("c05_dex1", s("lunch", "thanks", 1320, 800, 2.15, dialogue=True))
    cuts("c05_n6", s("lunch", "lunch_back", 1150, 845, 1.78),
         s("lunch", "lunch_reaction", 1050, 817, 2.25))
    cuts("c06_n1", s("rent", "approach_gap", 1090, 839, 1.72),
         s("rent", "envelope", 1085, 843, 2.15, "wide"))
    cuts("c06_n2", s("driver", "opens_letter", 1080, 824, 1.76),
         s("driver", "paid", 1090, 840, 2.19),
         s("driver", "relief", 1100, 854, 2.07),
         s("watch", "window", 1210, 759, 1.53))
    cuts("c07_n1", s("pig_room", "weight", 1390, 861, 1.59),
         s("pig_room", "heap", 1180, 920, 1.65, "wide"))
    cuts("c07_n2", s("collapse", "crack", 1160, 677, 1.04, "wide"),
         s("collapse", "impact", 1130, 682, 1.08, "wide"),
         s("collapse", "splash", 920, 816, 1.46, "wide"))
    cuts("c07_mom2", s("collapse", "shout", 726, 789, 1.93, dialogue=True))
    cuts("c07_n3", s("collapse", "tremble", 737, 795, 2.05),
         s("collapse", "scared_owen", 1748, 824, 2.20),
         s("garage_family", "six", 1270, 821, 1.31, "wide"))
    cuts("c07_n4", s("garage_family", "fountain", 1260, 815, 1.29, "wide"),
         s("garage_family", "sit_laugh", 1010, 872, 1.77),
         s("garage_family", "laughcry", 1010, 904, 2.07),
         s("garage_family", "join", 993, 859, 1.73))
    cuts("c07_mom3", s("garage_family", "family_hug", 970, 865, 1.72, dialogue=True))
    cuts("c07_n5", s("cookies", "checkout", 1240, 823, 1.24, "wide"),
         s("cookies", "big_box", 1765, 919, 1.90),
         s("cookies", "coffee", 1280, 831, 1.98))
    cuts("c08_n1", s("backpacks", "warehouse", 1200, 874, 1.05, "wide"),
         s("backpacks", "twelve", 1180, 934, 1.24))
    cuts("c08_n2", s("lunch", "pizza", 1350, 822, 1.27, "wide"),
         s("lunch", "viral", 1418, 896, 2.61),
         s("show", "interview", 1130, 792, 1.20))
    cuts("c08_owen3", s("show", "one_penny", 1150, 789, 1.19, dialogue=True))
    cuts("c08_n3", s("audience", "laughs", 1210, 838, 1.11, "wide"),
         s("counter", "doublings", 1200, 675, 1.29, "wide"))
    cuts("c08_n5", s("elm", "diamond", 1255, 833, 1.75),
         s("elm", "long_look", 1440, 842, 2.09),
         s("elm", "return", 1240, 849, 1.89))
    cuts("c08_lily3", s("elm", "better", 1300, 824, 1.75, dialogue=True))
    cuts("c08_n6", s("elm", "confused", 1180, 846, 2.10),
         s("elm", "diamond_again", 1205, 864, 1.88))
    cuts("c09_n1", s("backpacks", "give_half", 1160, 838, 1.4),
         s("backpacks", "back_again", 1310, 839, 1.51),
         s("airdrop", "plan", 1130, 463, 1.08, "wide"))
    cuts("c09_n2", s("airdrop", "flight", 1210, 642, .88, "wide"),
         s("airdrop", "doorway", 1135, 390, 1.25, "wide"),
         s("airdrop", "street_party", 1150, 825, 1.14, "wide"),
         s("airdrop", "stuff", 1000, 850, 1.33, "wide"))
    cuts("c09_n3", s("prices", "tv", 874, 795, 1.71),
         s("prices", "gas", 1695, 794, 1.66))
    cuts("c09_n4", s("germany", "germany", 1200, 700, 1.13, "wide"),
         s("germany", "four_days", 1200, 700, 1.16, "wide"),
         s("germany", "wheelbarrow_cash", 1200, 724, 1.14, "wide"),
         s("germany", "tower", 1200, 730, 1.14, "wide"))
    cuts("c10_n1", s("oven", "baker", 1270, 800, 1.36),
         s("oven", "empty_shelves", 1125, 786, 1.26),
         s("oven", "forty", 1050, 845, 1.77))
    cuts("c10_n2", s("step", "full_jug", 1130, 917, 1.82),
         s("step", "waiting", 1070, 866, 2.05))
    cuts("c10_lily4", s("step", "hope", 1060, 809, 1.95, dialogue=True))
    cuts("c10_owen4", s("step", "no", 1270, 821, 2.16, dialogue=True))
    cuts("c10_n3", s("step", "nod", 1080, 862, 1.94),
         s("step", "inside", 1130, 836, 1.52),
         s("step", "lights", 1620, 825, 1.12, "wide"))


def settle(u, duration=1):
    return I.ease(I.clamp(u / duration))


def players(c, shot, u, t, rigs):
    def draw(name, mark, pose, start, end=None, *, seat=None, prop=None, change=.65, **params):
        keys = face(start, end, change, **params) if end else [(0, start, params)]
        return actor(c, shot, rigs, name, mark, pose, u, t, keys, seat=seat, prop=prop)
    return draw


def contact(pose, side, mark, name, target):
    return A.merge(pose, reach={side: A.to_reach(*mark, C.HT[name], target)})


def envelope(c, x, y, w=99, h=37, paid=False):
    S.box(c, x-w/2, y-h/2, w, h, "fff0cf", 4, "a18675")
    if paid:
        K.label(c, "RENT PAID", x, y-2, w*.14, "4e7165")
        K.label(c, "IN FULL", x, y+h*.35, w*.14, "4e7165")
    else:
        K.line(c, ((x-w*.46,y-h*.4),(x,y+h*.13),(x+w*.46,y-h*.4)), "c4a98a", 2)


def bill(c, x, y, scale=1, angle=0, sepia=False):
    c.save()
    c.translate(x, y)
    c.rotate(angle)
    c.scale(scale, scale)
    paper, ink = ("dfbd8c", "8c633f") if sepia else ("a6ce9c", "497458")
    S.box(c, -24, -11, 48, 22, paper, 3, ink)
    K.oval(c, 0, 0, 7, 7, ink)
    K.line(c, ((-18,-4),(-11,-4)), ink, 2)
    K.line(c, ((11,4),(18,4)), ink, 2)
    c.restore()


def cash_bundle(c, x, y):
    for layer in range(7):
        bill(c,x,y-6-layer*3,1.24,-.12)
    K.poly(c,[(x-8,y-35),(x+4,y-36),(x+7,y-6),(x-4,y-4)],"f3deae")


def clock(c, x, y, text):
    S.box(c, x-93, y-34, 186, 64, "373747", 8)
    K.label(c, text, x, y+14, 38, "ffe0ad")


@lru_cache(maxsize=40)
def particles(seed, count):
    rng = random.Random(seed)
    return [tuple(rng.random() for _ in range(4)) for _ in range(count)]


def spray(c, u, x, y, ground, spread=410, count=75):
    for age, drift, speed, size in particles(28, count):
        phase = (u * (1.0+speed*.32) + age) % 1
        px = x + (drift-.5)*2*spread*phase
        py = y - (100 + speed*235)*math.sin(math.pi*phase) + (ground-y)*phase**2
        penny(c, px, py, radius=5+size*5)
    for age, drift, _, size in particles(29, 43):
        px = x+(drift-.5)*spread*1.55
        py = ground + 29*age
        K.oval(c, px, py+3, 8, 3, "9b8675")
        penny(c, px, py, radius=5+size*3)


def bank(c, shot, u, t, draw):
    a = shot.action
    marks = M["bank"]
    top = marks["tops"]["counter"]
    point = marks["stand"]["teller"]
    count_x = 1435 + 33*math.sin(u*4)
    draw("PRATT", point, contact(A.offer(-1), "l", point, "PRATT", (count_x, top-12)),
         "neutral", "smile" if a == "wheelbarrow" else "neutral",
         look=(-.65, .32), mouth=0)
    K.bank_counter(c)
    x = 1135
    c.save()
    c.translate(x, top)
    c.scale(.67, .70)
    c.translate(-x, -top)
    K.oval(c, x, top+2, 148, 13, "a79786")
    K.oval(c, x, top-142, 150, 36, "b4a1a4")
    K.poly(c, [(985,top-140),(1285,top-140),(1251,top),(1019,top)], "ded6d8")
    for y in (top-102, top-76, top-47):
        for dx in range(-105, 106, 30):
            K.box(c, x+dx, y, 15, 13, "9c8b96", 5)
    K.oval(c, x, top-142, 151, 31, "b4a5ae")
    for px, py, size, _ in particles(2, 135):
        if ((px-.5)*2)**2+((py-.5)*2)**2 < .94:
            penny(c, x+(px-.5)*290, top-145+(py-.5)*49, radius=6+size*5)
    c.restore()
    for i in range(7):
        penny(c, 1360 + i*17, top-8-i%2*6, radius=8)
    if a in {"basket", "count"}:
        clock(c, 1221, 561, "9:20" if a == "basket" else "10:00")
    if a in {"basket", "bills"}:
        draw("OWEN", marks["stand"]["customer"], A.fist_pump(u) if a == "basket" else A.offer(1),
             "smile", "laugh", prop=("r","cash") if a == "bills" else None)
    if a == "bills":
        for i in range(4):
            bill(c, 1340+i*13, top-10, 1.1, i*.18)


def pig_room(c, shot, u, draw):
    a = shot.action
    point = M["bedroom"]["stand"]["right"]
    top = 974
    if a != "heap":
        K.piggy(c, 1265, top, 1.04)
    if a == "pennies":
        spray(c, u, 1256, top-107, top-4, 120, 35)
    elif a == "heap":
        S.pile(c, 1200, top+3, 470, 119, 19, n=400)
        K.piggy(c, 1200, top-113, .83)
    if a != "heap":
        draw("OWEN", point, A.recoil(-1) if a == "pennies" else A.offer(-1, -.58),
             "smile" if a == "pennies" else "neutral", "shock",
             prop=("l","coin") if a == "weight" else None)


def new_bike(c, shot, u, draw):
    point = M["bike_shop"]["stand"]["left"]
    S.bike(c, 1385, F, 1.65, "b95146")
    if shot.action == "purchase":
        draw("OWEN", point, A.offer(1), "smile", "laugh", prop=("r","cash"))


def jar(c, x, y):
    S.box(c, x-47, y-73, 94, 114, "b5ccb4", 16, "688e79")
    for px, py, _, _ in particles(4, 53):
        penny(c, x+(px-.5)*77, y+py*31, radius=6)
    S.box(c, x-47, y-79, 94, 19, "65844d", 4)
    K.box(c, x-43, y-43, 86, 42, "fbefc8", 4)
    K.label(c, "PICKLES", x, y-17, 15, "587049")
    K.label(c, "$212", x, y+27, 18, "372d2c")


def package(c, x, y, kind):
    w, h, color, label = {
        "lunch": (74, 95, "c19565", "LUNCH"),
        "cookies": (111, 102, "edbc74", "COOKIES"),
        "coffee": (79, 103, "946851", "COFFEE"),
        "pizza": (163, 41, "e3b68c", "PIZZA"),
    }[kind]
    S.box(c, x-w/2, y-h*.74, w, h, color, 5)
    K.line(c, ((x-w*.42,y-h*.56),(x+w*.42,y-h*.56)), "89614f", 3)
    K.label(c, label, x, y-h*.05, w*.17, "fff3d5" if kind=="coffee" else "76513c")
    if kind == "cookies":
        K.oval(c, x, y+12, 19, 13, "ad7851")
        for dx, dy in ((-8,9),(5,9),(-2,16),(9,15)):
            K.oval(c, x+dx, y+dy, 2.5, 2.5, "6b4939")


EXTRAS = tuple(I.Ch("EXTRA", color, hair=hair) for color, hair in
               (("ad8069","curly"), ("9a878d","bun"), ("8c8778","long"), ("b4a284","cap")))


def lunch(c, shot, u, t, draw):
    a = shot.action
    marks = B["cafeteria"]
    pizza = a in {"pizza", "viral"}
    for i, seat in enumerate(marks["seats"].values()):
        pose = K.seated_pose(seat, 1032, 292, A.clap(t+i))
        pose.update(emo="laugh" if pizza else "smile")
        I.draw_char(c, EXTRAS[i], seat[0], 1032, 292, pose, t)
    Sets.cafeteria_tables(c, pizza)
    o, other = (marks["stand"][key] for key in ("left","right"))
    if a == "viral":
        mark = (1360, F)
        phone_x, phone_y = 1450, 947
        scale = .71
        grip = (phone_x-48*scale, phone_y+31*scale)
        pose = contact(A.offer(1), "r", mark, "OWEN", grip)
        rig = draw("OWEN", mark, pose, "smile", look=(.7,.5))
        c.save()
        c.translate(phone_x, phone_y)
        c.scale(scale, scale)
        c.translate(-phone_x, -phone_y)
        S.box(c, phone_x-54, phone_y-83, 108, 166, "2c2633", 15)
        K.box(c, phone_x-47, phone_y-73, 94, 144, "fff0dd", 9)
        K.box(c, phone_x-14, phone_y-73, 28, 6, "2c2633", 3)
        K.gradient(c, phone_x-43, phone_y-56, 86, 61, "6e9fa8", "b6cbb7")
        I.glossy_ball(c, phone_x, phone_y-26, 23, I.C("282331"))
        K.oval(c, phone_x-7, phone_y-29, 3, 5, "fff6e9")
        K.oval(c, phone_x+7, phone_y-29, 3, 5, "fff6e9")
        K.poly(c, [(phone_x-4,phone_y-19),(phone_x-4,phone_y-10),
                   (phone_x+6,phone_y-15)], "fff6e9")
        K.line(c, ((phone_x-40,phone_y+1),(phone_x+40,phone_y+1)), "e56a62", 2)
        K.label(c, "PENNY BOY", phone_x, phone_y+22, 13, "393142")
        views = min(9, 1+int(8*settle(u,1.5)))
        K.label(c, f"{views}M views", phone_x, phone_y+40, 14, "594c61")
        c.restore()
        K.oval(c, *rig["hands"]["r"], 7, 9, "292431")
        return
    if pizza:
        mark = marks["stand"]["delivery"]
        rig = draw("OWEN",mark,A.offer(1, -.44, .42),"smile","laugh")
        x,y = rig["hands"]["r"]
        for i in range(4):
            package(c,x+44+2*i,y-i*27,"pizza")
        return
    if a in {"savings","jar","offer","nah"}:
        if a != "nah":
            draw("OWEN",o,A.offer(1) if a=="offer" else A.talk(u,1),
                 "smile","shock" if a=="offer" else "smile",
                 prop=("r","cash") if a=="offer" else None)
        jx, jy = other[0]-6, other[1]-156
        pose = A.offer(-1)
        pose.update(motion_yaw=-.22, lean=-.03,
                    reach={"l": A.to_reach(*other, C.HT["KAI"], (jx-36,jy+6)),
                           "r": A.to_reach(*other, C.HT["KAI"], (jx+32,jy+28))})
        rig = draw("KAI", other, pose, "smile", mouth=0, look=(-.55,.16))
        c.save()
        c.translate(jx, jy)
        c.scale(.85, .85)
        jar(c, 0, 0)
        c.restore()
        for x, y in rig["hands"].values():
            K.oval(c, x, y, 8, 10, "28212a")
        return
    exchange = a in {"lunch_back","pay_dex"}
    target = (1150,F-174)
    if a not in {"dex_stare","thanks"}:
        op = contact(A.offer(1),"r",o,"OWEN",target) if exchange else A.shrug(1)
        draw("OWEN",o,op,"smile","shock" if a=="lunch_reaction" else "smile")
    if a != "lunch_reaction":
        dp = contact(A.offer(-1),"l",other,"DEX",target) if exchange else A.shrug(-1)
        rig = draw("DEX",other,dp,"angry" if a=="bully" else "shock","neutral")
        if a in {"pay_dex","dex_stare","thanks"}:
            cash_bundle(c,*rig["hands"]["l"])
        if a in {"bully","lunch_back"}:
            side = "l" if exchange else "r"
            package(c,*rig["hands"][side],"lunch")


def rent(c, shot, u, draw):
    mark = B["hallway"]["stand"]["delivery"]
    gap_x, gap_y = B["hallway"]["hands"]["gap"]
    p = settle(u, 1.2) if shot.action == "envelope" else .08
    x = gap_x - 34 + p*17
    y = gap_y + 21 - p*16
    pose = A.kneel(1, "neutral")
    pose.update(lean=.09, root_y=.24,
                ankles={"l":(-.15,-.032), "r":(-.11,-.032)})
    pose = contact(pose, "r", mark, "OWEN", (x-31, y-7))
    pose["reach"]["l"] = (-.04, -.24)
    c.save()
    c.rectangle(950, 989, 210, 95)
    c.clip()
    envelope(c, x, y, 81, 17)
    c.restore()
    c.save()
    c.rectangle(1070, 978, 295, 13)
    c.clip()
    K.box(c, 1070, 978, 295, 13, "956c63", 0)
    c.restore()
    draw("OWEN", mark, pose, "neutral", look=(.66,.8))


def driver(c, shot, u, draw):
    seat = Sets.DRIVER_SEAT
    floor = Sets.DRIVER_FLOOR
    mark = (seat[0], floor)
    a = shot.action
    down = settle(u, 1.3) if a == "relief" else 0
    up = settle(u-(shot.duration-.87), .78) if a == "relief" else 0
    folded = down*(1-up*.67)
    shake = down*(1-up)*math.sin(u*30)
    read_x = 1036 + 8*settle(u, .6)
    read_y = 855 + 49*down
    points = {"l": (read_x-43, read_y+12), "r": (read_x+43, read_y+12)}
    pose = K.seated_pose(seat, floor, C.HT["MOM"])
    pose.update(motion_yaw=.60, face_yaw=.64+folded*.35,
                lean=.08+.70*folded+.013*shake, shrug=.016*shake,
                ankles={"l": (.29,-.038), "r": (.41,-.038)},
                reach={side: A.to_reach(*mark, C.HT["MOM"], xy)
                       for side, xy in points.items()})
    Sets.steering_wheel(c)
    rig = draw("MOM", mark, pose, "smile" if up>.88 else "sad",
               mouth=0, look=(.55,.69))
    envelope(c, read_x, read_y, 85, 53, paid=a!="opens_letter")
    for x, y in rig["hands"].values():
        K.oval(c, x, y+1, 7, 8, "30252c")
    if down > .38:
        hx, hy, r = rig["head"]
        for i in range(3):
            fall = (u*1.8+i/3)%1
            K.oval(c, hx+r*(.43+i*.09)+fall*10, hy+r*.26+37*fall,
                   3.3, 5.5, "addce8")

def watch(c, shot, u, draw):
    # The exterior is visible through the kitchen glass. The mullions stay in front.
    c.save()
    c.rectangle(843,511,834,376)
    c.clip()
    c.translate(467,278)
    c.scale(.53,.53)
    K.draw_set(c,"car_exterior","day")
    car_floor = M["car_exterior"]["floor_y"]
    c.save()
    K.poly(c, [(1197,car_floor-384),(1287,car_floor-382),
               (1450,car_floor-288),(1196,car_floor-284)], "a8c8cf")
    c.move_to(1197,car_floor-384)
    c.line_to(1287,car_floor-382)
    c.line_to(1450,car_floor-288)
    c.line_to(1196,car_floor-284)
    c.close_path()
    c.clip()
    # Side glass frames the shoulder, bowed head and circular wheel.
    K.line(c, ((1205,car_floor-286),(1246,car_floor-339),
               (1335,car_floor-316)), "793948", 49)
    K.oval(c, 1337,car_floor-331,37,33,"292539")
    K.oval(c, 1306,car_floor-347,17,15,"292539")
    c.save()
    c.translate(1385,car_floor-314)
    c.rotate(-.41)
    c.scale(.53,1)
    c.arc(0,0,27,0,math.tau)
    c.set_source_rgb(*I.C("333041"))
    c.set_line_width(10)
    c.stroke()
    c.restore()
    K.line(c, ((1385,car_floor-313),(1429,car_floor-278)), "333041", 9)
    K.line(c, ((1225,car_floor-372),(1368,car_floor-354)), "c0d9dd", 3)
    c.restore()
    c.restore()
    K.box(c, 1232, 500, 22, 406, "f2ddbc", 1)
    K.box(c, 830, 884, 870, 22, "f2ddbc", 4)
    mark = B["kitchen_view"]["stand"]["window"]
    draw("OWEN",mark,A.offer(1,-.58,.2),"neutral","smile",mouth=0,look=(.8,-.05))


def collapse(c, shot, u, draw):
    a = shot.action
    broken = a != "crack" or u > 2.65
    K.poly(c, [(0,0),(2400,0),(2400,239),(1500,273),(960,300),(0,267)], "d6b99b")
    S.crack(c, 884, 262, 200+min(300,u*130), 3)
    if broken:
        K.poly(c, [(790,266),(968,234),(1030,250),(1175,211),(1300,233),
                   (1455,213),(1590,254),(1490,302),(1402,283),(1260,337),
                   (1148,302),(1035,320),(923,287)], "403443")
        K.poly(c, [(1400,243),(1540,250),(1480,310),(1381,430),(1299,396),(1340,307)], "ac8b75")
        K.line(c, ((1483,253),(1438,299),(1451,333),(1381,430)), "785d57", 5)
    K.table(c, 795, 904, 322, ground=F)
    K.oval(c, 950, 906, 54, 10, "93725e")
    K.oval(c, 950, 891, 51, 20, "719e9c")
    K.poly(c, [(899,890),(1000,890),(979,922),(920,922)], "79b1ac")
    K.oval(c, 949, 889, 44, 10, "fff0cc")
    fall = settle(u-.24,1.45) if a=="impact" else float(broken and a!="crack")
    if fall or (a == "impact" and u > .22):
        S.pile(c, 1240, F+27, 310+fall*695, 52+fall*493, 17, n=480)
        for dx, rot, lower, furniture in ((-10,-.2,661,"bed"), (206,.27,692,"desk")):
            c.save()
            c.translate(1120+dx, 265+(lower-265)*fall)
            c.rotate(rot*fall)
            if furniture == "bed":
                S.box(c,-145,22,305,42,"856453",7)
                S.box(c,-145,-47,305,75,"7096be",12)
                S.box(c,-136,-61,105,31,"f9ecda",9)
            else:
                K.table(c,-93,-38,204,ground=99)
            c.restore()
    if a in {"impact","splash"}:
        for age, dx, spread, size in particles(34, 15):
            progress=settle(u+age*.25,.9)
            K.halo(c,1150+(dx-.5)*(120+410*progress),340+spread*262*progress,
                   22+size*47*progress,18+size*31*progress,"e6d0b7",.29*(1-settle(u,3.5)))
        for age, dx, spin, size in particles(7, 125):
            phase=(age+u*.7)%1
            remaining = max(0, 1-u/3.7)
            if size < remaining:
                x=1150+(dx-.5)*(420+260*phase)
                y=282+phase**1.65*607
                if spin>.19:
                    penny(c,x,y,radius=5+size*7)
                else:
                    K.poly(c,[(x-8,y),(x,y-9),(x+10,y+5)],"a98a76")
        k = (u*.78+.33)%1
        for _, dx, bounce, size in particles(6, 22):
            v = abs(dx-.5)*2
            K.oval(c,950+(dx-.5)*292*k,890-(40+102*bounce)*math.sin(math.pi*k)*v,
                   3+size*7,3+size*4,"fff0cc")
    marks = B["collapse"]["stand"]
    if a in {"shout","tremble"}:
        pose=A.shout(u,1) if a=="shout" else A.plead(u,1)
        pose["reach"]={side:(x+.016*math.sin(u*39+i),y+.014*math.cos(u*37+i))
                       for i,(side,(x,y)) in enumerate(pose["reach"].items())}
        draw("MOM",marks["mom"],pose,"angry","scared",change=1.4)
    elif a != "scared_owen":
        impact=math.sin(math.pi*settle(u, .85)) if a=="impact" else 0
        draw("MOM",marks["mom"],A.merge(A.recoil(1),root_y=-.065*impact),"neutral" if a=="crack" else "shock","scared")
        draw("ROSIE",marks["rosie"],A.merge(A.recoil(1),root_y=-.12*impact),"neutral" if a=="crack" else "shock","scared")
    if a in {"impact","scared_owen","crack"}:
        draw("OWEN",marks["owen"],A.hands_on_head(u,-1),"shock","scared")


def garage(c, shot, u, draw):
    a = shot.action
    marks=B["garage_family"]["stand"]
    pig_x = 1650
    bench_y = M["garage"]["tops"]["workbench"]
    pig_scale = .49
    K.oval(c, pig_x, bench_y, 43, 5, "9a7765")
    K.piggy(c, pig_x, bench_y, pig_scale)
    if a in {"six", "fountain"}:
        clock(c, 1345, 595, "5:59" if a=="six" and u<1 else "6:00")
    if a in {"fountain","sit_laugh","laughcry","join","family_hug"}:
        if a in {"fountain","sit_laugh"}:
            spray(c,u,pig_x-9*pig_scale,bench_y-103*pig_scale,F+8,370,86)
        else:
            for age, dx, _, size in particles(29, 43):
                x,y=pig_x+(dx-.5)*574,F+8+29*age
                K.oval(c,x,y+3,8,3,"9b8675")
                penny(c,x,y,radius=5+size*3)
    if a in {"join","family_hug"}:
        k=settle(u,.95) if a=="join" else 1
        ox, mx, rx = (marks[n][0] for n in ("owen","mom","rosie"))
        (ma, ml),(oa, op)=A.hug_pair(mx,ox,F,C.HT["MOM"],C.HT["OWEN"],k)
        (mb, mr),(ra, rp)=A.hug_pair(mx,rx,F,C.HT["MOM"],C.HT["ROSIE"],k)
        mom_x=(ma+mb)/2
        left_target=(oa-14,F-167)
        right_target=(ra+12,F-123)
        mom=A.merge(ml, motion_yaw=0, lean=0, root_y=.05,
                    reach={"l":A.to_reach(mom_x,F,C.HT["MOM"],left_target),
                           "r":A.to_reach(mom_x,F,C.HT["MOM"],right_target)})
        draw("OWEN",(oa,F),op,"smile","laughcry")
        draw("ROSIE",(ra,F),rp,"smile","laughcry")
        draw("MOM",(mom_x,F),mom,"laughcry")
        return
    if a in {"sit_laugh","laughcry"}:
        x, floor = marks["mom"]
        seat = (x, floor-103)
        K.seat(c, *seat, floor, w=110, color="a67759", back=False)
        poses = K.seated_pose(seat, floor, C.HT["MOM"], A.talk(u,1))
        if a=="sit_laugh":
            poses["root_y"] -= .13*(1-settle(u,.72))
        draw("MOM",marks["mom"],poses,"laugh","laughcry",change=1.1)
    else:
        draw("MOM",marks["mom"],A.recoil(1) if a=="fountain" else A.plead(u),
             "scared","shock")
    draw("OWEN",marks["owen"],A.offer(1),"smile","laugh",mouth=0)
    draw("ROSIE",marks["rosie"],A.cheer(u,1),"shock","laugh")


def cookies(c, shot, u, draw):
    m=M["grocery_checkout"]["stand"]
    a=shot.action
    if a!="big_box":
        r=draw("MOM",m["center"],A.offer(-1,-.57,.22),"smile","laugh",look=(.25,-.1))
        package(c,*r["hands"]["l"],"coffee")
    if a!="coffee":
        r=draw("ROSIE",m["right"],A.offer(1,-.43,.32),"smile","laugh", look=(.4,-.2))
        package(c,*r["hands"]["r"],"cookies")


def backpack(c, x, y, i):
    color = ("765878","947051","597d6e","ac685a")[i%4]
    K.oval(c, x, y, 53, 8, "ad9883")
    for sign in (-1, 1):
        K.line(c, ((x+sign*25,y-81),(x+sign*48,y-68),
                   (x+sign*48,y-24),(x+sign*32,y-6)), "4f414d", 8)
    K.line(c, ((x-11,y-85),(x-10,y-100),(x+10,y-100),(x+12,y-85)), "534352", 6)
    c.move_to(x-44,y-11)
    c.curve_to(x-48,y-25,x-47,y-64,x-35,y-77)
    c.curve_to(x-21,y-96,x+26,y-97,x+39,y-72)
    c.curve_to(x+48,y-56,x+47,y-22,x+43,y-10)
    c.curve_to(x+38,y+3,x-39,y+3,x-44,y-11)
    c.close_path()
    K.finish(c, color)
    K.oval(c, x, y-69, 32, 13, "392f3b")
    for k in range(4):
        bill(c,x-18+k*12,y-79-k%2*7,.69,(k-2)*.19)
    K.line(c, ((x-32,y-68),(x-22,y-58),(x+19,y-57),(x+33,y-67)), "cfad9e", 3)
    K.line(c, ((x+28,y-63),(x+31,y-54)), "e2bc85", 4)
    S.box(c,x-32,y-47,64,34,color,10,"4e4850")
    K.line(c, ((x-24,y-37),(x+24,y-37)), "d0b0a0", 3)
    K.line(c, ((x+20,y-37),(x+22,y-29)), "e2bc85", 3)


def backpacks(c, shot, u, draw):
    a=shot.action
    for i in range(12):
        backpack(c,910+(i%6)*98+(i//6)*23,1114+(i//6)*86,i)
    if a=="back_again":
        S.pile(c,1395,F+14,427,155,41,n=480)
        K.piggy(c,1395,F-141,.65)
    else:
        K.piggy(c,1540,F+56,.68)
    p=M["warehouse"]["stand"]["center"]
    draw("OWEN",p,A.offer(1) if a=="give_half" else A.hands_on_hips(1),
         "smile","laugh",prop=("r","cash") if a=="give_half" else None)


def studio(c, shot, u, draw):
    a=shot.action
    if a=="doublings":
        K.box(c, 574, 324, 1252, 656, "38334a", 23)
        K.gradient(c, 600, 350, 1200, 604, "343155", "625079")
        step=min(29,int(settle(u,3.05)*30))
        price=(2**step)/100
        K.label(c,"ONE PENNY DOUBLED DAILY",1200,466,67,"ffe4b1")
        K.label(c,f"${price:,.2f}",1200,758,164,"fff7e7")
        K.label(c,f"DAY {step+1}",1200,912,46,"ffe4b1")
        return
    seats=M["studio"]["seats"]
    x,y=seats["sofa_left"]
    if a=="laughs":
        K.room(c,"68617c","51495d","a29aaa")
        for row, floor in enumerate((891,1005,F)):
            x0=305+row*35
            K.box(c, x0, floor, 1760-row*55, max(12,F+12-floor), "504756", 4)
            K.box(c, x0, floor-8, 1760-row*55, 17, "b09195", 3)
            for i in range(7):
                px=x0+129+247*i
                if i==6 and row==2:
                    continue
                seat=(px,floor-91)
                K.seat(c,*seat,floor,w=122,color="935d77")
                p=K.seated_pose(seat,floor,244,A.clap(u+i*.2+row*.13))
                p.update(emo="laugh")
                I.draw_char(c,EXTRAS[(row+i)%4],px,floor,244,p,u)
        return
    for px in (480, 1090, 1740):
        c.move_to(px-19,386)
        c.line_to(px+19,386)
        c.line_to(px+147,587)
        c.line_to(px-147,587)
        c.close_path()
        c.set_source_rgba(*I.C("ffdfaf"), .16)
        c.fill()
        K.box(c, px-28, 366, 56, 28, "41374a", 8)
        K.oval(c, px, 390, 22, 7, "ffdc9d")
    draw("OWEN",(x,F),A.offer(1,-.56,.24),"smile",seat=(x,y),
         prop=("r","coin") if a=="one_penny" else None,look=(.6,0))
    # The sofa cushion occludes the seated guest at the hip.
    K.box(c, 517, y+15, 194, 29, "c78fa2", 9)
    x,y=seats["host"]
    draw("HOST",(x,F),A.merge(A.talk(u,-1,.55), lean=0), "smile",
         seat=(x,y),look=(-.55,0))
    desk = M["studio"]["tops"]["desk"]
    K.table(c, 1505, desk, 412, color="785262")
    K.box(c, 1510, desk+19, 400, 107, "724756", 7)
    K.cup(c, 1795, desk, "ead4ad", .78)


def elm(c, shot, u, draw):
    a=shot.action
    if a=="ride":
        x=914+u*113
        S.bike(c,x,F,1.78,"b95146")
        point=(x,F-74)
        p=A.offer(1,-.46,.36)
        p.update(lean=.44,ankles={"l":(-.11,.04*math.sin(u*7)),
                                   "r":(.12,-.04*math.sin(u*7))})
        draw("OWEN",point,p,"smile","laugh")
        draw("LILY",M["bakery"]["stand"]["seller"],A.hands_on_hips(-1),
             "neutral","smile",look=(-.8,0),mouth=0)
        return
    op, lp = B["diamond"]["stand"].values()
    returning = a == "return"
    meet = settle(u,.89) if returning else 0
    release = settle(u-1.25,.75) if returning else 0
    ox = 1255 + 20*meet - 25*release
    lx = 1306 - 31*meet + 34*release
    oy = F-176 + 10*release
    ly = F-201 + 25*meet - 18*release
    owner = "LILY" if a == "long_look" or (returning and u < .89) else "OWEN"
    rigs = {}
    if a != "long_look":
        pose = contact(A.offer(1), "r", op, "OWEN", (ox,oy))
        rigs["OWEN"] = draw("OWEN", op, pose, "smile" if a=="diamond" else "shock", "neutral")
    if a not in {"confused","diamond_again"}:
        pose = contact(A.offer(-1), "l", lp, "LILY", (lx,ly))
        rigs["LILY"] = draw("LILY", lp, pose, "neutral" if a=="diamond" else "sad",
                            look=(-.68,.36))
    hx, hy = rigs[owner]["hands"]["l" if owner=="LILY" else "r"]
    if owner == "OWEN":
        K.oval(c, hx+4, hy, 14, 6, "2d2933")
        K.line(c, ((hx-2,hy-3),(hx+12,hy-3)), "5d5260", 1.5)
    C.diamond(c, hx, hy, u, pinched=owner=="LILY")


def airdrop(c, shot, u, t):
    a=shot.action
    hx=915+55*u+12*math.sin(u*2) if a!="doorway" else 960+23*u

    def rider(ctx,x,y,s):
        rig=I.draw_char(ctx,C.CAST["OWEN"],x,y,C.HT["OWEN"]*s,
                        A.merge(A.throw_money(u),emo="laugh"),t)
        x_hand, y_hand = rig["hands"]["r"]
        bill(ctx,x_hand+4,y_hand-4,.78*s,-.38)

    K.helicopter(c,hx,(323 if a=="doorway" else 246)+8*math.sin(u*2.4),.44 if a=="doorway" else .31,
                 rotor_t=u,rider=rider if a in {"plan","flight","doorway"} else None)
    if a=="plan":
        return
    for phase, x, drift, spin in particles(10,134):
        v=(phase+u*(.26+drift*.16))%1
        px=K.W*x+math.sin(t*1.8+phase*17)*42
        py=285+v*845
        bill(c,px,py,.57+spin*.31,math.sin(u*3+spin*17)*1.55)
    if a!="doorway":
        K.crowd_layers(c,45,2355,F+123,rows=2,seed=12,t=t)
    if a in {"street_party","stuff"}:
        for i,x in enumerate((570,812,1060,1320,1560)):
            ground=F+174
            side=(-1)**i
            p=A.dance(u+i*.82,side) if a=="street_party" and i%2 else A.offer(side,-.59,.13)
            if a=="stuff" or i%2==0:
                p=A.merge(p,reach={"r":(.08+.06*math.sin(u*6+i),-.51-.04*math.cos(u*6+i)),
                                   "l":(-.18,-.48)})
            p["emo"]="laugh"
            rig=I.draw_char(c,EXTRAS[i%4],x,ground,357,p,t)
            if a=="stuff" or i%2==0:
                bill(c,*rig["hands"]["r"],.69,.3)


def prices(c, shot, u, draw):
    a=shot.action
    key="tv" if a=="tv" else "gas"
    point=B["prices"]["stand"][key]
    x=point[0]
    title="TV & APPLIANCE" if key=="tv" else "PINEWOOD GAS"
    values=("$499","$998","$1,996") if key=="tv" else ("$3.49","$6.98","$13.96")
    if key == "tv":
        K.box(c,x-254,838,522,17,"9f785a",4)
        K.box(c,x-251,855,516,57,"bd987b",4)
        for shelf_x in (x-241,x+122):
            K.box(c,shelf_x,724,122,78,"4d4d5c",6)
            K.gradient(c,shelf_x+7,731,108,62,"849ba4","52667a")
            K.box(c,shelf_x+43,801,35,36,"4d4d5c",3)
            K.box(c,shelf_x+8,833,107,7,"4d4d5c",3)
    else:
        K.box(c,x-199,692,26,304,"70727e",4)
        K.box(c,x+171,692,26,304,"70727e",4)
        K.box(c,x+260,824,112,171,"bd6e59",8)
        K.box(c,x+274,839,80,42,"f7dcc2",6)
        K.line(c,((x+369,852),(x+393,874),(x+393,945),(x+373,954)), "53505b", 8)
        K.box(c,x+247,986,145,19,"867780",4)
    K.box(c,x-232,506,464,190,"594a5c",12)
    K.label(c,title,x,564,36,"f0d8b9")
    index=0 if u<.7 else 1 if u<2.55 else 2
    blend=abs(math.sin(math.pi*settle((u-.7) if index==1 else (u-2.55), .26))) if index else 0
    K.box(c,x-174,589,348,82,"282836",6)
    c.save()
    c.translate(x,632)
    c.scale(1,max(.12,1-blend))
    K.label(c,values[index],0,22,60,"f8bb92")
    c.restore()
    draw("CROWD",point,A.recoil(1) if index else A.hands_on_hips(1),
         "neutral","scared",change=.7,look=(0,-.7))


def germany(c, shot, u, t):
    a=shot.action
    K.gradient(c,0,0,K.W,K.H,"cfae84","f0d7af")
    for i,x in enumerate(range(-160,2490,300)):
        wall=("b89a77","c7a27b","b08d6e")[i%3]
        top=440-(i%3)*77
        K.poly(c,[(x,top),(x+144,top-108),(x+289,top)],"93725e")
        K.box(c,x,top,290,553-top+363,wall,4)
        for dx in (30,176):
            K.box(c,x+dx,top+67,79,101,"846858",4)
            K.line(c,((x+dx+39,top+68),(x+dx+39,top+168)),"d7b28b",4)
    K.box(c,0,931,K.W,420,"b99c82",0)
    for y in (955,1031,1130,1249):
        K.line(c,((0,y),(K.W,y)),"a58b76",3)
    for x, title in ((470,"TAILOR"),(1160,"BAKERY"),(1830,"GROCER")):
        K.box(c, x-115, 627, 230, 234, "785f52", 4)
        K.box(c, x-105, 650, 210, 191, "a88c73", 2)
        K.line(c, ((x,650),(x,844)), "785f52", 6)
        K.box(c, x-137, 550, 274, 57, "745648", 3)
        K.label(c, title, x, 590, 32, "f7dfb8")
        for i in range(9):
            K.poly(c, [(x-144+i*32,608),(x-118+i*32,608),
                       (x-123+i*32,643),(x-151+i*32,643)],
                   ("9f7257","d2b08a")[i%2])
    for i, x in enumerate((454, 727, 1590, 1780, 2020)):
        mark_x = x+18*math.sin(u*1.4+i)
        h = 202+16*(i%2)
        person = I.Ch("PASSERBY", ("987357","a3886e","826c5b")[i%3],
                      hair=("cap","bun","long")[i%3], hair_col="665043")
        I.draw_char(c, person, mark_x, 971, h,
                    A.merge(I.walk(u+i,.53,facing=(-1)**i),emo="neutral",
                            reach={"l":(-.15,-.29-.06*math.sin(u*4+i)),
                                   "r":(.15,-.29+.06*math.sin(u*4+i))}), t)
    if a in {"germany","four_days"}:
        K.box(c, 1022, 482, 276, 39, "987054", 3)
        K.label(c, "GERMANY, 1923", 1160, 509, 23, "fff0d2")
        K.table(c, 939, 859, 441, ground=1085, color="9c7153")
        for x in (1051,1161,1265):
            loaf(c, x, 844)
        prices = ("1", "2") if a == "germany" else ("2", "4", "8", "16", "32", "64",
                                                       "128", "1,024", "1,000,000", "1,000,000,000")
        progress = u / shot.duration
        tick = min(len(prices)-1, int(progress*(len(prices)+2)))
        label = prices[tick]
        flip = (progress*(len(prices)+2))%1
        scale = .55+.45*min(1,flip*6) if 0<tick<len(prices)-1 else 1
        c.save()
        c.translate(1160, 931)
        c.scale(1, scale)
        K.box(c, -175, -49, 350, 95, "f6e0ba", 5)
        K.label(c, label, 0, -1, 42, "634335")
        K.label(c, "MARK" if label=="1" else "MARKS", 0, 31, 22, "634335")
        c.restore()
        return
    if a=="wheelbarrow_cash":
        dx=settle(u,4)*308
        floor=1088
        x=1100+dx
        K.oval(c,x+139,floor-34,34,34,"735745")
        K.oval(c,x+139,floor-34,14,14,"ae886a")
        K.line(c,((x-185,floor-149),(x+137,floor-62)), "76533d",12)
        K.poly(c,[(x-112,floor-156),(x+173,floor-156),(x+104,floor-78),
                  (x-54,floor-78)],"97734f")
        for i in range(6):
            for j in range(2+i%3):
                sepia_bundle(c,x-93+43*i,floor-159-j*20,46)
        point = (x-260,floor)
        worker = I.Ch("WORKER", "87654d", hair="cap", hair_col="645043")
        pose = A.merge(A.offer(1), I.walk(u,.67,facing=1), emo="sad")
        pose["reach"] = {side: A.to_reach(*point, 385, (x-186+15*i,floor-156+10*i))
                         for i, side in enumerate(("l","r"))}
        I.draw_char(c,worker,*point,385,pose,t)
    else:
        layers = 6+min(5,int(settle(u,3)*6))
        for i in range(layers):
            sepia_bundle(c,1200+11*math.sin(i),1096-i*23,142)
        for i,x in enumerate((1020,1375)):
            toward = (-1)**i
            child = I.Ch("CHILD", ("997259","aa896d")[i], hair=("cap","bun")[i],
                         hair_col="65483d")
            phase = (u*.8+i*.5)%1
            hand = (x+toward*(40+45*math.sin(math.pi*phase)),965-70*math.sin(math.pi*phase))
            pose = A.merge(A.offer(toward),emo="smile",
                           reach={"r" if toward>0 else "l": A.to_reach(x,1098,285,hand)})
            I.draw_char(c,child,x,1098,285,pose,t)
            sepia_bundle(c,hand[0],hand[1]+6,55)


def sepia_bundle(c, x, y, w):
    K.box(c,x-w/2,y-22,w,23,"c7a074",4)
    K.box(c,x-w*.087,y-22,w*.173,23,"ead3ae",2)
    for dy in (-5,-10,-15):
        K.line(c, ((x-w*.46,y+dy),(x-w*.10,y+dy)), "9c7759", 1.2)
        K.line(c, ((x+w*.10,y+dy),(x+w*.46,y+dy)), "9c7759", 1.2)


def loaf(c,x,y):
    K.oval(c,x,y,55,10,"997260")
    K.oval(c,x,y-19,55,25,"c68d58")
    for dx in (-23,0,23):
        K.line(c,((x+dx-6,y-33),(x+dx+4,y-22)),"f3c78d",4)


def oven(c, shot, u, draw):
    point=B["oven"]["stand"]["baker"]
    rig=draw("GRANDMA",point,A.slump(-1) if shot.action=="empty_shelves" else A.offer(-1,-.47,.22),
             "sad",look=(-.54,.47))
    hx,hy=rig["hands"]["l"]
    K.line(c,((hx-51,hy+7),(hx+40,hy-6)),"7c5448",11)
    K.line(c,((hx-34,hy+4),(hx+22,hy-3)),"ca986d",22)
    if shot.action!="empty_shelves":
        x,y=point
        K.poly(c,[(x-31,y-201),(x+26,y-201),(x+38,y-122),(x-38,y-122)],"e4c8ad")
        K.box(c,x-19,y-160,40,26,"d5ad92",4)
    loaf(c,962,869)
    K.box(c,893,905,141,47,"f4d6b2",6)
    K.label(c,"$40",964,938,31,"944b4b")


def step(c, shot, u, t, draw):
    a=shot.action
    m=B["bakery_step"]
    ox=m["stand"]["owen"]
    sx,sy=m["seats"]["step"]
    jx,jy=m["hands"]["jug"]
    Sets.pitcher(c, jx, jy)
    if a not in {"no","inside","lights"}:
        p=A.talk(u,1,.3) if a=="hope" else A.offer(1,-.48,.2)
        if a=="nod":
            p=A.merge(A.slump(1),head_y=.052*math.sin(math.pi*settle(u,.9)))
        draw("LILY",(sx,F-29),p,"sad" if a=="nod" else "neutral",
             "smile" if a=="hope" else "sad",seat=(sx,sy),mouth=0,look=(.66,-.2))
    if a not in {"full_jug","waiting","hope","nod"}:
        bx=m["stand"]["bike"][0]
        S.bike(c,bx,F,1.57,"ad6455")
        pose=contact(A.look_down_shame(-1),"r",ox,"OWEN",(bx-10,F-163))
        draw("OWEN",ox,pose,"sad" if a=="no" else "shame",look=(-.24,.75))
    if a=="inside":
        k=settle(u-.98,1.45)
        if k<.99:
            K.box(c,947,568,194,425,"6b4861",4)
            if u<1.63:
                rise=settle(u,.67)
                walk=settle(u-.6,1.1)
                p=A.merge(A.slump(-1),I.walk(max(0,u-.6),.65,facing=-1),
                          root_y=.16*(1-rise),face_yaw=-.56)
                draw("LILY",(1096-52*walk,F-30-76*walk),p,"sad",look=(-.5,.26))
            width=16+178*k
            K.box(c,947,568,width,425,"995e59",4)
            K.box(c,952,586,max(8,width-15),263,"9c95a1",3)
            K.oval(c,940+width,885,6,6,"d9ad78")
    if a=="lights":
        K.streetlamp(c,1718,F)
        amount=settle(u-.88,.34)
        K.halo(c,1780,F-499,233,253,"ffca81",.61*amount)
        K.oval(c,1780,F-493,33,5,"ffdb96" if amount else "626474")


def play(c, shot, u, t, rigs):
    draw=players(c,shot,u,t,rigs)
    stage=shot.stage
    if stage=="bank":
        bank(c,shot,u,t,draw)
    elif stage=="lunch":
        lunch(c,shot,u,t,draw)
    elif stage in {"show","audience","counter"}:
        studio(c,shot,u,draw)
    elif stage=="airdrop":
        airdrop(c,shot,u,t)
    elif stage=="germany":
        germany(c,shot,u,t)
    elif stage=="step":
        step(c,shot,u,t,draw)
    else:
        PLAYER = {"pig_room":pig_room,"new_bike":new_bike,"elm":elm,"rent":rent,
                  "driver":driver,"watch":watch,"collapse":collapse,"garage_family":garage,
                  "cookies":cookies,"backpacks":backpacks,"prices":prices,"oven":oven}
        PLAYER[stage](c,shot,u,draw)
