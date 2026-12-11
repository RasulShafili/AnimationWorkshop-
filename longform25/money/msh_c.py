"""Line-relative staging for the fight, avalanche, climax and resolution."""
from dataclasses import replace
from functools import lru_cache
import math
import random

import cairo

import acting as A
import emotion as E
import ifnlib as I
import sets_kit as K
import mcast as C
import msets as B
import storyboard as S
from msh_a import beat, dawn_sky, dawn_window, penny, warehouse as hook
from msh_b import EXTRAS, bill, contact, envelope, package, players, settle

M = K.MARKS
F = K.FLOOR
STAGES = {
    "fight": ("bike_shop", "day", (("price", ""),)),
    "apart": ("money:cafeteria", "day", ()),
    "sale": ("bakery", "day", (("stand", False), ("bench", False))),
    "penny_bread": ("bakery", "day", (("stand", False), ("bench", False), ("sign", "PENNY BREAD"))),
    "checkout": ("grocery_checkout", "day", ()),
    "parking": ("car_exterior", "day", ()),
    "flood": ("main_street", "dusk", ()),
    "rescue": ("main_street", "dusk", ()),
    "alone": ("warehouse", "night", (("pile", 1.), ("lamp_x", 1320))),
    "forecast": ("warehouse", "night", (("pile", 1.), ("lamp_x", 1320))),
    "summit": ("warehouse", "night", (("open_door", True), ("lamp_x", 585))),
    "broadcast": ("main_street", "night", ()),
    "witness": ("warehouse", "night", (("open_door", True),)),
    "ledger": ("kitchen", "night", (("table", False),)),
    "fridge": ("money:fridge_night", "night", ()),
    "sink": ("money:oven", "dusk", ()),
    "spring_ride": ("main_street", "day", ()),
    "spring_stand": ("bakery", "day", (("stand", False), ("bench", False), ("spring", True))),
    "cat": ("money:rosie_night", "night", ()),
    "two_coins": ("bedroom", "day", ()),
}


def register(r):
    def s(stage, action, x, y, z=1.25, size="wide", talk=False):
        return beat(stage, (x, y, z), action, size, talk)

    def cuts(lid, *shots):
        r.cut(lid, shots)

    cuts("c11_n1", s("fight", "savings", 1270, 795),
         s("fight", "price", 656, 825, 2.35), s("fight", "buy_bell", 1690, 845, 1.6))
    cuts("c11_owen5", s("fight", "owen_shouts", 1200, 810, 1.62, "medium", True))
    cuts("c11_kai2", s("fight", "kai_shouts", 1340, 805, 1.72, talk=True),
         s("fight", "owen_reacts", 1215, 850, 1.90, talk=True))
    cuts("c11_n2", s("fight", "ring", 1230, 836, 1.61),
         s("fight", "exit", 1730, 850, 1.15), s("apart", "separate", 1210, 843, .88))
    cuts("c12_n1", s("sale", "cold", 1410, 783, 1.72),
         s("sale", "check", 1230, 826, 1.58), s("sale", "sign_check", 1230, 896, 2.2))
    cuts("c12_n2", s("penny_bread", "new_sign", 1040, 637, 1.3),
         s("penny_bread", "box_exit", 910, 824, 1.45),
         s("penny_bread", "box_detail", 875, 893, 1.9))
    cuts("c12_lily5", s("penny_bread", "lily_fury", 1030, 799, 1.56, talk=True))
    cuts("c12_n3", s("penny_bread", "lily_close", 687, 853, 2.48),
         s("penny_bread", "guards", 1175, 815, 1.22),
         s("penny_bread", "guard_detail", 1250, 788, 2.12))
    cuts("c13_n1", s("checkout", "bread", 709, 748, 1.72),
         s("checkout", "milk", 842, 854, 1.71), s("checkout", "cereal", 900, 854, 1.64),
         s("checkout", "cookie", 1030, 854, 1.59))
    cuts("c13_n2", s("checkout", "hundreds", 1562, 839, 1.68))
    cuts("c13_mom4", s("checkout", "tired", 1005, 793, 1.76, talk=True))
    cuts("c13_owen6", s("checkout", "cruel", 1600, 796, 1.6, talk=True))
    cuts("c13_n3", s("checkout", "shame", 1745, 851, 2.22),
         s("parking", "bags", 1200, 840, 1.08), s("parking", "stare", 1485, 883, 1.68))
    cuts("c14_n1", s("summit", "eruption", 1350, 465, 1.15),
         s("flood", "door", 820, 745, 1.12), s("flood", "cars", 1220, 782, .96))
    cuts("c14_n2", s("rescue", "voice", 1220, 866, 1.21),
         s("rescue", "memory", 1200, 730, 1.18), s("rescue", "buried", 1220, 917, 1.52))
    cuts("c14_n3", s("rescue", "dig", 1210, 821, 1.23),
         s("rescue", "sleeve", 1220, 890, 1.58), s("rescue", "cough", 1230, 862, 1.49))
    cuts("c14_rosie3", s("rescue", "mine", 1290, 837, 1.6, talk=True))
    cuts("c14_n4", s("rescue", "carry", 1305, 834, 1.39))
    cuts("c15_n1", s("alone", "alone", 1230, 495, 1.29),
         s("alone", "quiet_phone", 1200, 467, 1.75), s("alone", "paper_cup", 1190, 457, 1.93))
    cuts("c15_n2", s("alone", "wipe", 1205, 450, 1.96),
         s("alone", "kneel_cry", 1205, 386, 1.72))
    cuts("c15_n3", s("forecast", "draw_map", 1270, 463, 1.49),
         s("forecast", "forty_feet", 1410, 410, 1.75), s("alone", "resolve", 1205, 342, 2.04))
    cuts("c16_n1", s("alone", "call", 1210, 457, 1.71),
         s("broadcast", "trucks", 1200, 705, .82), s("broadcast", "helicopter", 1200, 635, .92))
    cuts("c16_anchor1", s("broadcast", "anchor", 745, 795, 1.62, talk=True),
         s("broadcast", "anchor_reaction", 1005, 800, 1.27, talk=True))
    cuts("c16_n2", s("summit", "guess", 1260, 433, 1.42),
         s("summit", "pig", 1365, 490, 2.42))
    cuts("c16_n3", s("summit", "climb", 905, 523, 1.18),
         s("summit", "slip", 910, 526, 1.26), s("summit", "catch", 980, 458, 1.38),
         s("summit", "hold", 1010, 448, 1.37))
    cuts("c16_kai3", s("summit", "loyal", 1000, 436, 1.33, talk=True))
    cuts("c16_n4", s("summit", "top", 1280, 408, 1.37),
         s("broadcast", "silent", 1200, 747, .91),
         s("witness", "witnesses", 1195, 873, 1.48), s("witness", "heart", 1615, 933, 3.42))
    cuts("c16_n5", s("summit", "lift", 1265, 337, 1.16))
    cuts("c16_owen7", s("summit", "choice", 1260, 333, 1.21, talk=True))
    cuts("c16_n6", s("summit", "break", 1268, 334, 1.88, "medium"),
         s("broadcast", "street_fade", 1200, 800, .9), s("broadcast", "dex_fade", 1550, 870, 1.84))
    cuts("c16_n7", s("summit", "sink", 1110, 710, .88),
         s("summit", "silence", 1130, 836, 1.22),
         s("summit", "run_in", 1125, 838, 1.22), s("summit", "reunion", 1223, 889, 2.55, "medium"))
    cuts("c17_n1", s("sale", "restored", 1040, 638, 1.18),
         s("fridge", "notice_back", 480, 675, 1.79), s("ledger", "calculate", 1270, 850, 1.56))
    cuts("c17_n2", s("sink", "sorry", 1230, 829, 1.42),
         s("sink", "wash", 1260, 844, 1.52), s("sink", "suds", 1245, 865, 2.30, "medium"),
         s("sink", "burnt", 1280, 837, 1.58))
    cuts("c17_n3", s("spring_ride", "cans", 805, 842, 1.22),
         s("spring_ride", "rides", 1190, 849, 1.15), s("spring_ride", "doorbell", 1490, 845, 1.45))
    cuts("c17_n4", s("spring_stand", "open_stand", 1150, 804, 1.38),
         s("spring_stand", "real_pennies", 1300, 826, 1.62))
    cuts("c17_lily6", s("spring_stand", "bold", 1290, 784, 1.59, talk=True))
    cuts("c17_n5", s("spring_stand", "trust", 1360, 833, 1.68))
    cuts("c17_n6", s("cat", "cat_bank", 1780, 837, 1.55), s("cat", "drop", 1760, 852, 1.9))
    cuts("c17_rosie4", s("cat", "luck", 1715, 811, 1.73, talk=True))
    cuts("c17_n7", s("two_coins", "two", 1785, 874, 3.2))
    cuts("c17_n8", s("two_coins", "viewer", 1510, 845, 2.21))


def at(name, key):
    return M[name]["stand"][key]


def clock(c, x, y, label, width=228):
    S.box(c, x-width/2, y, width, 76, "292535", 10, "a55562")
    S.txt(c, label, x, y+54, 54, "f58081")


def tag(c, x, y, label, width=186):
    S.box(c, x-width/2, y-53, width, 54, "fff0ce", 6, "a78367")
    S.txt(c, label, x, y-13, 34, "943d35")


def tear(c, rig, t):
    x, y, r = rig["head"]
    fall = (t*.83) % 1
    K.oval(c, x-r*.36, y+r*(.22+.42*fall), r*.055, r*.105, "b6e6fb")


def ring(c, hand, u, hits):
    x, y = hand
    for hit in hits:
        p = (u-hit)/.36
        if 0 <= p < 1:
            for i in range(3):
                c.arc(x, y-10, 20+12*i+19*p, math.pi*1.03, math.pi*1.60)
                c.set_source_rgba(*I.C("fff0a1"), 1-p)
                c.set_line_width(3)
                c.stroke()


def fight(c, a, u, t, draw):
    left, right = at("bike_shop", "left"), at("bike_shop", "right")
    flip = settle(u-.82, .67) if a == "price" else int(a != "savings")
    c.save()
    c.translate(778, 807)
    c.scale(max(.05, abs(math.cos(math.pi*flip))), 1)
    K.line(c, ((0,0),(-124,86)), "8e7257", 2)
    tag(c, 0, 0, "$212" if flip < .5 else "$2,000")
    c.restore()
    if a == "price":
        return
    if a == "savings":
        draw("KAI", right, A.offer(-1, -.62, .24), "smile", "sad",
             change=1.2, prop=("l", "cash"), look=(-.9, -.18))
        return
    if a == "buy_bell":
        x = M["bike_shop"]["tops"]["workbench"]
        mark = (M["bike_shop"]["hands"]["bell"][0]-144, F)
        draw("KAI", mark, A.offer(1, -.68, .36), "sad", prop=("r", "bell"))
        bill(c, mark[0]+90, x-5, .44)
        return
    if a == "exit":
        x = right[0]+550*settle(u, 3)
        draw("KAI", (x,F), A.merge(I.walk(u,.87,facing=1), A.stomp_off(u),
                                reach={"l":(-.21,-.35),"r":(.21,-.38)}), "sad")
        draw("OWEN", left, A.slump(1), "sad")
        return
    if a != "kai_shouts":
        pose = A.shout(u,1,at=True) if a == "owen_shouts" else A.recoil(1)
        draw("OWEN", left, pose, "angry" if a == "owen_shouts" else "shock",
             mouth=.92 if a == "owen_shouts" else .23,
             prop=("r","cash") if a == "owen_shouts" else None)
    if a != "exit":
        mark = (right[0]-190*settle(u,.55), F) if a == "ring" else right
        pose = A.offer(-1,-.78,.47) if a == "ring" else A.shout(u,-1,at=True)
        r = draw("KAI", mark, pose, "angry", mouth=.93 if a in {"kai_shouts","owen_reacts"} else .16)
        tear(c,r,u)
        if a == "ring":
            C.held(c,"KAI",r,"l","bell",-.26)
            ring(c,r["hands"]["l"],u,(.58,))


def apart(c, u, t, draw):
    m=B.MARKS["cafeteria"]
    for name,key,d in (("OWEN","kid2",1),("KAI","kid3",-1)):
        seat=m["seats"][key]
        K.seat(c,*seat,F,w=182,color="929d79")
        draw(name,(seat[0],F),A.slump(d),"sad",seat=seat,look=(d*.34,.65))
    B.cafeteria_tables(c)


def briefcase(c, x, y):
    K.line(c, ((x-17,y+10),(x-17,y),(x+17,y),(x+17,y+10)), "302730", 7)
    S.box(c, x-45,y+9,90,60,"4b3540",7)
    K.box(c,x-4,y+33,8,11,"c59d64",2)


def carry_box(c, draw, mark, u):
    x,y=mark[0]+4,F-152
    pose=A.merge(I.walk(u,.6,facing=-1), A.offer(-1,-.50,.25))
    pose["reach"]={side:A.to_reach(*mark,C.HT["GRANDMA"],(x+dx,y+46))
                   for side,dx in (("l",-63),("r",63))}
    rig=draw("GRANDMA",mark,pose,"sad",look=(-.51,.43))
    K.poly(c,[(x-63,y),(x-43,y-15),(x+65,y-15),(x+63,y)],"936447")
    K.line(c,((x-44,y+1),(x+59,y-30)),"a5643b",20)
    K.line(c,((x-57,y+4),(x-45,y)), "73412c", 8)
    K.line(c,((x+57,y-29),(x+75,y-34)), "73412c", 8)
    S.box(c,x-65,y,130,62,"bd895e",3,"704e3c")
    K.box(c,x-13,y,26,29,"ead1a9",1)
    for hx,hy in rig["hands"].values():
        K.oval(c,hx,hy,10,12,"26232c")


def guard(c, draw, mark, u, side):
    pose=A.arms_crossed(-1,"neutral") if side > 0 else A.refuse(u,-1)
    r=draw("GUARD",mark,pose,"neutral",look=(-.44,0))
    C.suit(c,r)
    hx,hy,radius=r["head"]
    turn=math.sin(pose["motion_yaw"])*1.28
    ey=-.093+abs(turn)*.042
    c.save()
    c.translate(hx,hy)
    c.rotate(pose.get("lean",0))
    c.scale(radius,radius)
    I.ell(c,0,0,.97,.97)
    c.clip()
    lenses=[]
    for side in (-1,1):
        angle=.93*turn+side*.35
        lenses.append((.95*math.sin(angle),.34*math.cos(angle)))
    K.line(c,((-.95,ey-.10),(.95,ey-.10)),"302c37",.065)
    for lx,rx in lenses:
        I.ell(c,lx,ey,rx,.305)
        c.set_source_rgba(*I.C("17141e"),.75)
        c.fill_preserve()
        c.set_source_rgb(*I.C("3e3946"))
        c.set_line_width(.035)
        c.stroke()
        K.line(c,((lx-rx*.57,ey-.1),(lx+rx*.53,ey-.20)),"726b7c",.026)
    c.restore()


def sale(c, a, u, draw):
    lily, grandma, owen, lawyer = (at("bakery", key) for key in ("left","center","seller","right"))
    if a in {"restored","new_sign"}:
        if a == "restored":
            draw("GRANDMA",grandma,A.talk(u,1,.27),"smile",mouth=0)
        else:
            tag(c,1040,707,"PENNY BREAD",256)
        return
    if a == "cold":
        draw("OWEN",owen,A.arms_crossed(-1,"neutral"),"neutral",look=(-.7,-.08))
    elif a in {"check","sign_check"}:
        author=(owen[0]-32,F)
        transfer=settle(u-.56,1.22) if a=="check" else 1
        point=(1308-79*transfer,F-232+12*transfer)
        lawyer_hand=(point[0]+59+transfer*30,point[1]+27*transfer)
        lawyer_rig=draw("LAWYER",author,contact(A.offer(-1),"l",author,"LAWYER",lawyer_hand),
                        "neutral")
        C.suit(c,lawyer_rig)
        draw("GRANDMA",grandma,contact(A.offer(1),"r",grandma,"GRANDMA",(point[0]-59-28*(1-transfer),point[1]+16*(1-transfer))),
               "shock","sad")
        envelope(c,*point,123,48)
        K.label(c,"CHECK",point[0],point[1]+7,17,"46516a")
        briefcase(c,*lawyer_rig["hands"]["r"])
    elif a in {"box_exit","box_detail"}:
        carry_box(c,draw,(grandma[0]-265*settle(u,3.8),F),u)
    else:
        draw("LILY",lily,A.fists_clenched(u,1),"angry",mouth=.36 if a=="lily_fury" else 0)
        if a != "lily_close":
            if a=="lily_fury":
                carry_box(c,draw,grandma,u*.3)
            draw("OWEN",owen,A.arms_crossed(-1,"neutral"),"neutral",look=(-.64,.23))
        if a in {"guards","guard_detail"}:
            guard(c,draw,(owen[0]-225+25*settle(u),F),u,-1)
            guard(c,draw,(owen[0]+230,F),u,1)


def food(c,x,y,kind):
    if kind=="cookie":
        package(c,x,y-24,"cookies")
    elif kind=="milk":
        K.poly(c,[(x-34,y),(x-34,y-63),(x-20,y-88),(x+18,y-88),
                  (x+34,y-63),(x+34,y)],"fcf1d9")
        K.box(c,x-34,y-56,68,27,"8fb8b9",2)
        K.label(c,"MILK",x,y-36,19,"354c50")
    else:
        S.box(c,x-34,y-88,68,88,"ca8a56",4)
        K.oval(c,x,y-28,24,12,"f6db9a")
        K.label(c,"CEREAL",x,y-60,15,"fff0cc")


def checkout(c,a,u,draw):
    mom,rosie,owen=(at("grocery_checkout",k) for k in ("left","center","right"))
    y=M["grocery_checkout"]["tops"]["belt"]
    tag(c,709,700,"BREAD $100",228)
    if a=="bread":
        return
    if a in {"milk","cereal","cookie"}:
        index=("milk","cereal","cookie").index(a)
        x=mom[0]-91-(138-52*index)*settle(u,1.0)
        lift=23*math.sin(math.pi*settle(u,.9))
        K.box(c,689,y-104,82,95,"e4c9a9",3)
        K.box(c,689,y-21,82,15,"8c7163",2)
        p=contact(A.offer(-1),"l",mom,"MOM",(x+28,y-51-lift))
        draw("MOM",mom,p,"sad",look=(-.75,.6))
        for j,kind in enumerate(("milk","cereal","cookie")[:index]):
            food(c,721+j*65,y,kind)
        food(c,x,y-lift,a)
        if a=="cookie":
            draw("ROSIE",rosie,A.plead(u,-1),"sad",look=(-.7,.64))
        return
    if a in {"hundreds","tired","cruel"}:
        draw("MOM",mom,A.slump(1),"sad",look=(.66,.02))
        draw("ROSIE",rosie,A.hug_self(u,1),"sad","shock" if a=="cruel" else None)
    pose=(A.shout(u,-1,at=True) if a=="cruel" else A.look_down_shame(-1)
          if a=="shame" else A.offer(-1,-.61,.42))
    rig=draw("OWEN",owen,pose,{"cruel":"angry","shame":"shame"}.get(a,"neutral"),
             mouth=.97 if a=="cruel" else .02)
    if a in {"hundreds","tired"}:
        x,y=rig["hands"]["l"]
        for i in range(5):
            bill(c,x-22+i*4,y-11,.66,-.78+i*.28)
        K.oval(c,x,y,11,9,"282433")


def paper_bag(c,x,y):
    K.line(c,((x-14,y+18),(x-14,y),(x+14,y),(x+14,y+20)),"804f39",6)
    K.poly(c,[(x-36,y+15),(x+36,y+15),(x+30,y+95),(x-27,y+95)],"bb845b")
    K.line(c,((x+22,y+22),(x+18,y+88)),"986744",4)


def parking(c,a,u,draw):
    if a=="bags":
        x=590+405*settle(u,4)
        r=draw("MOM",(x,F),A.merge(I.walk(u,.68,facing=1),A.offer(1,-.43,.20)),
               "sad",look=(.66,.42))
        for hand in r["hands"].values():
            paper_bag(c,*hand)
        draw("ROSIE",(x-181,F),A.merge(I.walk(u,.72,facing=1),A.hug_self(u,-1)),"sad")
    else:
        draw("ROSIE",(1320,F),A.hug_self(u,1),"shock","sad",look=(.88,-.14))
        draw("OWEN",at("car_exterior","right"),A.look_down_shame(-1),"shame")


def car(c,x,y,s,color):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    K.oval(c,0,-3,185,22,"4e4651")
    K.poly(c,[(-146,-75),(-96,-134),(44,-134),(116,-79)],color)
    for points in ([(-129,-80),(-88,-123),(-28,-123),(-28,-80)],
                   [(-16,-80),(-16,-123),(39,-123),(91,-80)]):
        K.poly(c,points,"9ab0b9")
    S.box(c,-173,-82,344,60,color,20,"514751")
    K.line(c,((-23,-81),(-23,-34)),"6c5460",3)
    for dx in (-104,105):
        K.oval(c,dx,-25,26,27,"282738")
        K.oval(c,dx,-25,12,13,"777785")
    K.oval(c,156,-60,13,8,"fbe7b2")
    c.restore()


@lru_cache(maxsize=64)
def mound_layer(width,height,night):
    layer=I.surf(width+12,height+12)
    S.pile(cairo.Context(layer),width/2+6,height+6,width,height,19,n=950,night=night)
    return layer


def mound(c,x,y,width,height,night=False,opacity=1):
    layer=mound_layer(width,height,night)
    c.set_source_surface(layer,x-width/2-6,y-height-6)
    c.paint_with_alpha(opacity)


def flood(c,a,u):
    if a=="door":
        from msh_a import loading_yard
        c.set_source_surface(loading_yard())
        c.paint()
        x=M["warehouse"]["door_x"]
        k=settle(u-.23,1)
        K.box(c,x-230,509,460,472,"3c303c",4)
        panel=451*(1-k)+9
        K.box(c,x-230,509,460,panel,"707c89",3)
        for y in range(531,int(509+panel),25):
            K.line(c,((x-225,y),(x+225,y)),"596572",3)
        if k:
            c.save()
            c.rectangle(x-222,509+panel,445,473-panel)
            c.clip()
            mound(c,x+45,985,550,296)
            c.restore()
            mound(c,x+167*k,985+140*k,round(410+460*k),round(48+168*k))
            moving_coins(c,x+167*k,985+65*k,u,32)
        clock(c,1060,512,"06:00")
        return
    dawn_sky(c,0,0,K.W,332)
    parked = ((678,1041,.79,"b75058"), (1180,1069,.92,"66778f"),
              (1680,1109,1.04,"a78460"))
    for x,y,scale,color in parked:
        car(c,x,y,scale,color)
    front=420+1815*settle(u,.95)
    c.save()
    c.rectangle(0,0,front,K.H)
    c.clip()
    c.move_to(160,1167)
    c.curve_to(247,1083,393,934,572,927)
    c.curve_to(750,911,820,978,998,937)
    c.curve_to(1150,895,1295,924,1436,932)
    c.curve_to(1610,945,1759,895,1914,951)
    c.curve_to(2069,1017,2168,1100,2260,1208)
    c.line_to(160,1208)
    c.close_path()
    paint=cairo.LinearGradient(0,916,0,1210)
    paint.add_color_stop_rgb(0,*I.C("e6aa70"))
    paint.add_color_stop_rgb(1,*I.C("a65d38"))
    c.set_source(paint)
    c.fill_preserve()
    c.save()
    c.clip()
    S.coins(c,156,2260,908,1208,1400,128,10)
    c.restore()
    for x,y,scale,color in parked:
        c.save()
        c.rectangle(x-154*scale,y-137*scale,283*scale,22*scale)
        c.clip()
        car(c,x,y,scale,color)
        c.restore()
        antenna=(x+32*scale,y-130*scale)
        K.line(c,(antenna,(antenna[0]+10,antenna[1]-23)),"4b4653",3)
        for i in range(12):
            penny(c,x+(i-6)*12*scale,y-112*scale+(i%3)*3,radius=5)
    c.restore()
    if u<.95:
        mound(c,front-103,1180,380,184)
        moving_coins(c,front-74,1025,u,28)


def helmet(c,rig):
    x,y,r=rig["head"]
    c.arc(x,y-r*.36,r*.81,math.pi,math.tau)
    c.close_path()
    I.fill_line(c,I.C("d5a641"),3,I.C("543e34"))
    S.box(c,x-r*.92,y-r*.42,r*1.84,r*.14,"f7cd63",4,"88602e")
    K.poly(c,[(x-13,y-r*.99),(x+13,y-r*.99),(x+11,y-r*.64),
              (x,y-r*.55),(x-11,y-r*.64)],"f7dc9f")
    K.label(c,"FIRE",x,y-r*.73,9,"674635")


def fire_coat(c, x, floor, pose, rig, tan):
    height=C.HT["FIRE"]
    hip=floor+height*(pose["root_y"]-.36)
    c.save()
    c.translate(x,hip)
    c.rotate(pose["lean"])
    shell="b38c5f" if tan else "353438"
    edge="69503c" if tan else "24232a"
    S.box(c,-40,-124,80,137,shell,9,edge)
    S.box(c,-34,-123,22,25,edge,4)
    S.box(c,12,-123,22,25,edge,4)
    K.line(c,((0,-120),(0,10)),edge,3)
    for cy in (-73,-14):
        K.box(c,-38,cy,76,10,"e6cc53",2)
        K.box(c,-38,cy+3,76,4,"e8e3c7",1)
    c.restore()
    for hx,hy in rig["hands"].values():
        dx,dy=x-hx,hip-70-hy
        angle=math.atan2(dy,dx)
        c.save()
        c.translate(hx,hy)
        c.rotate(angle)
        K.box(c,10,-11,12,22,"e6cc53",2)
        K.box(c,14,-11,4,22,"e8e3c7",1)
        c.restore()


def shovel(c, x, y, direction):
    tip=(x+direction*77,y+119)
    K.line(c,((x-direction*64,y-101),tip),"795541",9)
    K.poly(c,[(tip[0]-34,tip[1]-10),(tip[0]+28,tip[1]-10),
              (tip[0]+26,tip[1]+23),(tip[0]+3,tip[1]+39),(tip[0]-28,tip[1]+25)],"576170")
    K.line(c,((tip[0]-28,tip[1]+25),(tip[0]+3,tip[1]+39),
              (tip[0]+26,tip[1]+23)),"a3adb1",4)


def carry_rosie(c,u,draw):
    x=1150+395*settle(u,4.6)
    mp=(x,F)
    rp=(x+74,F-99)
    pose=A.merge(I.walk(u,.7,facing=1),A.offer(1,-.46,.25),
                 reach={"l":A.to_reach(*mp,C.HT["MOM"],(x+78,F-210)),
                        "r":A.to_reach(*mp,C.HT["MOM"],(x+113,F-144))})
    rig=draw("MOM",mp,pose,"sad",look=(.75,.22))
    cradle=A.merge(A.hug_self(u,-1),lean=-.49,root_y=.10,
                   ankles={"l":(.25,-.15),"r":(.35,-.17)})
    draw("ROSIE",rp,cradle,"sad",mouth=.08,look=(-.38,.38))
    for hx,hy in rig["hands"].values():
        K.line(c,((x+28,hy+12),(hx,hy)),"cf474d",22)
        K.oval(c,hx,hy,11,12,"2a2631")


def rescue(c,a,u,draw):
    if a=="carry":
        mound(c,980,F+10,1230,284)
        carry_rosie(c,u,draw)
        return
    x,y=1280,F
    mound(c,1230,F+12,1670,443)
    if a=="memory":
        draw("ROSIE",(1190,F-429),A.reach_up(1,"scared",-.59),"scared",prop=("r","penny"))
        clock(c,1595,480,"06:00")
        return
    if a!="mine":
        draw("OWEN",(1060,F),A.dig(u,1) if a in {"dig","sleeve","cough"} else A.cower(u,1),
             "scared",mouth=.51)
    if a in {"dig","sleeve","cough"}:
        for i,(fx,d) in enumerate(((776,1),(1532,-1))):
            p=A.dig(u+i*.19,d)
            p["reach"]={k:(hx,hy-.21) for k,(hx,hy) in p["reach"].items()}
            r=draw("FIRE" if i==0 else "FIRE_DARK",(fx,F),p,"angry",mouth=.26)
            fire_coat(c,fx,F,p,r,i==0)
            helmet(c,r)
            shovel(c,*r["hands"]["r" if d>0 else "l"],d)
            hx,hy=r["hands"]["r" if d>0 else "l"]
            K.oval(c,hx,hy,11,10,"262532")
        clock(c,1567,586,"9 min",199)
    if a in {"voice","buried"}:
        K.oval(c,x,y-135,25+5*math.sin(u*11),8,"683c35")
    elif a=="sleeve":
        k=settle(u-.35,1)
        root=(x-27,y-156)
        wrist=(x-20+64*k,y-165-43*k)
        K.oval(c,*root,32,15,"694136")
        K.line(c,(root,wrist),"a74672",31)
        K.line(c,(root,wrist),"e574a4",24)
        c.save()
        c.translate(*wrist)
        c.rotate(-.65)
        K.box(c,-12,-12,12,24,"bd5382",3)
        K.oval(c,7,0,15,10,"2d2935")
        K.oval(c,1,-7,8,5,"392f3c")
        c.restore()
        for i in range(21):
            penny(c,root[0]-42+i*4,root[1]+(i%3)*6-5,radius=5+i%3)
    elif a in {"cough","mine"}:
        p=A.offer(-1,-.53,.27) if a=="mine" else A.merge(A.kneel(-1),root_y=.23+.024*math.sin(u*10))
        r=draw("ROSIE",(x,F-53),p,"sad",mouth=.46 if a=="cough" else .26)
        if a=="mine":
            C.held(c,"ROSIE",r,"l","penny")
        else:
            hx,hy=r["hands"]["l"]
            K.oval(c,hx,hy,12,11,"282531")
            mound(c,x,F+12,320,75)


def alone(c,a,u,draw):
    crest=K.pile_crest(1)
    x=1180
    if a in {"draw_map","forty_feet"}:
        S.box(c,924,211,871,472,"eae1ce",9,"9a7a66")
        K.box(c,1305,196,100,31,"ac967f",3)
        for y in range(307,662,32):
            K.line(c,((947,y),(1770,y)),"ddd0ba",1)
        K.label(c,"MAIN STREET • 06:00",1353,282,45,"4d415b")
        K.box(c,986,565,739,42,"797783",2)
        for i,(bx,h,w) in enumerate(((1000,170,163),(1210,105,117),(1350,122,128),(1500,102,185))):
            K.box(c,bx,565-h,w,h,("677886","927875","9a865c","77768a")[i],4)
            for wx in range(bx+15,bx+w-14,32):
                K.box(c,wx,565-h+28,20,26,"b2d0d4",1)
        K.label(c,"WAREHOUSE",1082,548,21,"f7e5bc")
        level=555-185*settle(u,.94) if a=="draw_map" else 370
        if level<550:
            c.save()
            c.rectangle(987,level,725,567-level)
            c.clip()
            c.set_source_rgba(*I.C("b97647"),.73)
            c.paint()
            S.coins(c,989,1704,int(level)+4,561,104,4,4)
            c.restore()
        K.line(c,((1722,370),(1722,565)), "824a48",5)
        for yy in (370,565):
            K.line(c,((1704,yy),(1741,yy)), "824a48",5)
        K.label(c,"40 ft",1652,346,31,"824a48")
        return
    pose=A.slump(1)
    emotion="sad"
    prop=None
    sitting=a not in {"kneel_cry","resolve"}
    mark=(x,crest)
    reach={"l":(.17,-.015),"r":(.31,-.018)}
    if a in {"paper_cup","wipe"}:
        pose=A.wipe_tears(u,1) if a=="wipe" else A.offer(1,-.18-.09*settle(u,1),.26)
        if a=="wipe":
            reach["r"]=(.13+.012*math.sin(u*11),-.465)
            reach["l"]=(.02,-.09)
        else:
            reach["r"]=pose["reach"]["r"]
        prop=("l" if a=="wipe" else "r","lemonade")
        emotion="cry" if a=="wipe" else "sad"
    elif a in {"quiet_phone","call"}:
        pose=A.offer(1,-.48 if a=="call" else -.26,.23)
        reach["r"]=pose["reach"]["r"]
        prop=("r","phone_flat")
    elif a=="kneel_cry":
        pose=A.kneel_cry(u,1)
        emotion="cry"
    elif a=="resolve":
        pose=A.fists_clenched(u,1)
        emotion="angry"
    if sitting:
        K.oval(c,x+7,crest+13,61,17,"895537")
        K.oval(c,x+3,crest+9,43,13,"603b30")
        for i in range(18):
            theta=math.tau*i/18
            penny(c,x+59*math.cos(theta),crest+13+12*math.sin(theta),radius=5+i%3)
        pose=A.merge(pose,sit=True,motion_yaw=.83,face_yaw=.47,root_y=.25,
                     seat_contact=1,lean=.17,reach=reach,
                     ankles={"l":(.23,.15),"r":(.39,.24)})
    r=draw("OWEN",mark,pose,emotion,prop=prop,look=(.68,.66 if emotion!="angry" else -.18))
    if sitting:
        for i in range(12):
            penny(c,x-40+i*6,crest+18+(i%3)*5,radius=5+i%2)
        for dx,dy in ((78,63),(133,92)):
            for i in range(5):
                penny(c,x+dx-14+i*9,crest+dy+i%2*4,radius=5)
    if emotion=="cry":
        tear(c,r,u)


def truck(c,x,y,s,color,label):
    c.save()
    c.translate(x,y)
    c.scale(s,s)
    S.box(c,-145,-157,232,134,color,10,"485168")
    S.box(c,77,-104,79,80,color,11,"485168")
    K.box(c,100,-94,45,32,"8199aa",4)
    K.box(c,-123,-143,172,73,"333f55",5)
    K.label(c,label,-37,-95,21,"ffe1ab")
    for dx in (-87,112):
        K.oval(c,dx,-23,19,23,"242738")
        K.oval(c,dx,-23,9,11,"64758a")
    K.line(c,((-95,-157),(-80,-202)), "8e95a5",6)
    K.oval(c,-68,-202,29,8,"acafbb")
    c.restore()


@lru_cache(maxsize=1)
def street_crowd_layer():
    layer=I.surf(K.W,K.H)
    c=cairo.Context(layer)
    rng=random.Random(48)
    # Several distant ranks sit above the foreground heads and below the news vans.
    for row in range(11):
        spacing=14+row*1.8
        for i in range(int(2250/spacing)):
            x=85+i*spacing+rng.uniform(-.43,.43)*spacing
            y=757+row*13+rng.uniform(-12,12)
            if 1125<x<1210 or rng.random()<.15:
                continue
            radius=rng.uniform(4,7)+row*.48
            K.oval(c,x,y+radius*2,radius*1.35,radius*2.2,
                   rng.choice(("706570","65535e","766364","635d72")))
            K.oval(c,x,y,radius,radius,"322b3b")
    coats=EXTRAS+tuple(I.Ch("EXTRA",color,hair=hair) for color,hair in (
        ("6e6054","beanie"),("80606b","cap"),("8e593f","long"),
        ("a29b85","bun"),("656756","curly"),
    ))
    gestures=(A.slump,A.hands_on_hips,A.arms_crossed)
    for row in range(6):
        spacing=53+row*13
        for i in range(int(2210/spacing)):
            x=112+i*spacing+rng.uniform(-.43,.43)*spacing
            if 1125<x<1210 or rng.random()<.16:
                continue
            ground=952+row*41+rng.uniform(-15,17)
            height=rng.uniform(260,357)*(.34+row*.10)
            direction=rng.choice((-1,1))
            phone=rng.random()<.20
            child=row>=3 and rng.random()<.10 and not phone
            pose=A.reach_up(direction,"neutral",-.82) if phone else rng.choice(gestures)(direction)
            pose=A.merge(pose,E.arc(.3,[(0,"neutral")]),
                         face_yaw=rng.uniform(-.87,.87),look=(rng.uniform(-.65,.65),-.24))
            rig=I.draw_char(c,rng.choice(coats),x,ground,height,pose)
            if phone:
                hx,hy=rig["hands"]["r" if direction>0 else "l"]
                S.box(c,hx-7,hy-21,15,23,"353244",2)
                K.box(c,hx-5,hy-19,11,15,"afd2d2",1)
            if child:
                hx,hy,rad=rig["head"]
                child_floor=hy+rad*1.52
                child_pose=A.merge(A.hands_on_hips(direction),sit=True,root_y=.21,
                                   face_yaw=-pose["face_yaw"],seat_contact=1,
                                   ankles={"l":(-.22,.14),"r":(.22,.14)})
                I.draw_char(c,rng.choice(coats),hx,child_floor,height*.61,child_pose)
    return layer


def town_crowd(c):
    c.set_source_surface(street_crowd_layer())
    c.paint()


def broadcast(c,a,u,t,draw):
    dawn_sky(c,0,0,K.W,362)
    if a=="dex_fade":
        x,y=at("main_street","right")
        rig=draw("DEX",(x,y),A.recoil(-1),"shock",look=(-.17,.87))
        k=settle(u-.18,2.25)
        c.push_group()
        for i in range(4):
            bill(c,x+70+i*7,F-137-i*10,.52,-.49+i*.13)
        c.pop_group_to_source()
        c.paint_with_alpha(1-k)
        S.box(c,x+39,F-130,56,38,"7c7983",4,"555260")
        K.line(c,((x+43,F-127),(x+91,F-131)), "555260",5)
        I.sparkles(c,x+73,F-151,k,n=12,spread=77)
        return
    label="06:00" if a=="street_fade" else "05:59" if a=="silent" else "05:58"
    for i,x in enumerate((422,865,1455,1890)):
        truck(c,x,867 if a=="trucks" else 1010,.91,"728398" if i in (0,3) else "8b8997",f"CH {i+5}  {label}")
    if a=="helicopter":
        K.helicopter(c,1170+140*math.sin(u*.47),397-13*math.sin(u*1.8),.35,
                     tod="night",rotor_t=u,door_open=False)
    if a in {"anchor","anchor_reaction"}:
        x=at("main_street","left")[0]
        rig=draw("ANCHOR",(x,F),A.offer(1,-.64,.23),"neutral",look=(.27,0))
        hx,hy=rig["hands"]["r"]
        K.line(c,((hx,hy+11),(hx+3,hy-27)),"303242",10)
        K.oval(c,hx+3,hy-31,10,12,"252839")
        K.box(c,hx-9,hy-20,25,19,"e8dabf",3)
        K.label(c,"8",hx+4,hy-5,12,"464760")
        clock(c,1140,640,label)
        return
    town_crowd(c)
    if a=="silent":
        clock(c,1190,520,"05:59")
    if a=="street_fade":
        k=settle(u,2.8)
        c.push_group()
        S.coins(c,325,2080,1095,1175,128,6,5)
        c.pop_group_to_source()
        c.paint_with_alpha(1-k)
        for i in range(8):
            I.sparkles(c,400+i*211,1100+i%2*25,k,n=8,spread=120,seed=i)


def witnesses(c,shot,u,t,draw,rigs):
    if shot.action=="heart":
        hook(c,replace(shot,stage="outside",action="penny"),u,t,rigs)
        return
    hook(c,replace(shot,stage="outside",action="rosie"),u,t,rigs)
    draw("GRANDMA",(800,F),A.slump(1),"sad",look=(.86,-.41))
    draw("LILY",(960,F),A.hug_self(u,1),"sad",look=(.66,-.31))
    clock(c,1945,790,"05:59")


@lru_cache(maxsize=32)
def summit_layer(level):
    layer=I.surf(K.W,K.H)
    c=cairo.Context(layer)
    K.penny_pile(c,level/31)
    c.set_operator(cairo.OPERATOR_ATOP)
    c.set_source_rgba(*I.C("272d59"),.22)
    c.paint()
    return layer


def summit_pile(c,amount,alpha=1):
    c.set_source_surface(summit_layer(round(31*amount)))
    c.paint_with_alpha(alpha)


def slope(x, amount=1):
    """Sample the kit's cubic coin mound at a character's floor mark."""
    amount=round(31*amount)/31
    crest=K.pile_crest(amount)
    if 1050<=x<=1330:
        return crest
    if x<1050:
        edge=625-220*amount
        points=((edge,F),(edge+290,F-75*amount),(896,crest),(1050,crest))
    else:
        edge=1760+230*amount
        points=((1330,crest),(1500,crest),(edge-280,F-53*amount),(edge,F))
    def value(p,axis):
        q=1-p
        return sum(weight*point[axis] for weight,point in
                   zip((q**3,3*q*q*p,3*q*p*p,p**3),points))
    lo,hi=0.,1.
    for _ in range(15):
        mid=(lo+hi)/2
        if value(mid,0)<x:
            lo=mid
        else:
            hi=mid
    return value((lo+hi)/2,1)


def moving_coins(c,x,y,u,count=18):
    for i in range(count):
        p=(u*.85+i*.137)%1
        sign=-1 if i%2 else 1
        penny(c,x+sign*p*(42+i*4),y+18+p*p*(28+i*3),radius=3+i%3)


def reunion(c,u,draw):
    # Start on the whole group, then close in on the children during the handoff.
    zoom=1+.49*settle(u-.83,2.35)
    backdrop=c.get_source().get_surface()
    c.save()
    c.translate(1239,859)
    c.scale(zoom,zoom)
    c.translate(-1239,-859)
    c.set_source_surface(backdrop)
    c.paint()
    dawn_window(c,1740,356,386,229)
    mx,ox,rx=1200,1303,1192
    mom=(mx,F)
    owen=(ox,F)
    rosie=(rx,F)
    across=settle(u-1.40,.70)
    release=settle(u-2.28,.55)
    exchange=(1247,F-161)
    rosie_hand=(1215+32*across-26*release,F-133-28*across+43*release)
    draw("KAI",(1395,F),A.merge(A.hands_on_hips(-1),face_yaw=-.36,lean=-.10),
         "smile",mouth=0,look=(-.55,.12))
    mother=A.merge(A.offer(1),face_yaw=.13,lean=.10,root_y=.10,reach={
        "l":A.to_reach(*mom,C.HT["MOM"],(1158,F-157)),
        "r":A.to_reach(*mom,C.HT["MOM"],(1335,F-182)),
    })
    draw("MOM",mom,mother,"laughcry",mouth=.36)
    brother=A.merge(A.offer(-1),face_yaw=-.36,lean=-.24,root_y=.13,blink=1,reach={
        "l":A.to_reach(*owen,C.HT["OWEN"],exchange),
        "r":A.to_reach(*owen,C.HT["OWEN"],(1172,F-123)),
    })
    owen_rig=draw("OWEN",owen,brother,"smile",mouth=0)
    child=A.merge(A.offer(1),face_yaw=.47,lean=.16,reach={
        "l":A.to_reach(*rosie,C.HT["ROSIE"],(1256,F-143)),
        "r":A.to_reach(*rosie,C.HT["ROSIE"],rosie_hand),
    })
    rosie_rig=draw("ROSIE",rosie,child,"smile",mouth=0,look=(.45,-.29))
    grip=rosie_rig["hands"]["r"] if u<2.28 else owen_rig["hands"]["l"]
    penny(c,grip[0]+2,grip[1]-7,True,10)
    c.restore()


def ceramic_impact(c,x,y,elapsed):
    if elapsed<0 or elapsed>.60:
        return
    glow=max(0,1-elapsed/.26)
    if glow:
        K.halo(c,x,y,101,99,"ff5aa5",.79*glow)
        rays=[]
        for i in range(16):
            angle=math.tau*i/16
            distance=(25 if i%2 else 62)*glow
            rays.append((x+distance*math.cos(angle),y+distance*math.sin(angle)))
        K.poly(c,rays,"ffb3d8")
        K.oval(c,x,y,12*glow,10*glow,"fff1ec")
    for i in range(12):
        angle=-math.pi+i*math.pi/11
        speed=150+i%5*43
        px=x+math.cos(angle)*(18+speed*elapsed)
        py=y+math.sin(angle)*(18+speed*elapsed)+122*elapsed**2
        c.save()
        c.translate(px,py)
        c.rotate(angle+i*elapsed)
        K.poly(c,[(-9,0),(0,-9-i%3*3),(8,-5),(5,8)],
               ("ba648c","ed9bb5","ffd2dc")[i%3])
        K.line(c,((-6,0),(0,-7),(6,-4)),"ffe3e3",1.5)
        c.restore()


def summit(c,a,u,draw):
    if a=="reunion":
        reunion(c,u,draw)
        return
    dawn_window(c,1740,356,386,229)
    if a in {"run_in","silence"}:
        if a=="run_in":
            draw("OWEN",(1288,F),A.kneel(-1),"shock","sad")
            draw("KAI",(1477,F),A.crouch(-1),"shock","sad")
            x=623+485*settle(u,3.6)
            draw("MOM",(x-154,F),I.run(u,1,facing=1),"scared","smile")
            draw("ROSIE",(x,F),I.run(u,1,facing=1),"scared","smile")
        else:
            draw("OWEN",(1090,F),A.kneel(1),"shock","sad")
            draw("KAI",(895,F),A.crouch(1),"shock","sad")
        return
    if a=="eruption":
        amount=.74+.26*settle(u,.85)
        summit_pile(c,amount)
        x=1294
        crest=K.pile_crest(amount)
        K.piggy(c,x,crest,.64)
        from msh_b import spray
        spray(c,u,x-10,crest-67,crest,340,60)
        clock(c,1624,225,"06:00")
        return
    if a=="sink":
        k=settle(u,3.4)
        amount=1-k
        summit_pile(c,amount,1-.45*k)
        for i,(name,start,end) in enumerate((("KAI",1080,895),("OWEN",1215,1090))):
            x=start+(end-start)*k
            draw(name,(x,slope(x,amount)),A.crouch(-1,"scared"),"scared","shock")
        moving_coins(c,1230,K.pile_crest(amount),u)
        clock(c,1624,225,"06:00")
        return
    crest=K.pile_crest(1)
    impact=.47
    k=settle(u-.76,1.3) if a=="break" else 0
    if a=="break":
        c.save()
        c.rectangle(401+k*200,0,1600-k*400,F)
        c.clip()
        summit_pile(c,1,1-.39*k)
        c.restore()
        if k:
            for i in range(6):
                I.sparkles(c,510+i*277,1010-i%3*84,k,n=9,spread=165,seed=i+5)
    else:
        summit_pile(c,1)
    for x,y in ((810,220),(1690,240),(877,380),(1530,390)):
        S.crack(c,x,y,141+19*settle(u,2),x)
    label="05:58"
    if a in {"top","pig"}:
        label="05:59"
    elif a=="lift":
        label=f"05:59:{50+min(5,int(u*2.45)):02}"
    elif a=="choice":
        label=f"05:59:{56+min(3,int(u*2)):02}"
    if a=="break":
        label="06:00"
    clock(c,1624,225,label,320 if len(label)>5 else 228)
    pig_x=1307
    if a!="break" or u<impact+.09:
        K.piggy(c,pig_x,crest,.70)
    if a=="break" and u>=impact:
        ceramic_impact(c,pig_x-17,crest-66,u-impact)
        if k:
            I.sparkles(c,pig_x,crest-33,k,n=18,spread=118)
    if a=="pig":
        return
    if a in {"climb","slip","catch","hold","loyal"}:
        path={"climb":(702,950),"slip":(950,875),"catch":(875,976),
              "hold":(976,1035),"loyal":(1035,1048)}
        start,end=path[a]
        x=start+(end-start)*settle(u,2.7)
        y=slope(x)
        pose=A.merge(I.walk(u,.91 if a=="climb" else .52,facing=1),
                     A.reach_up(1,"scared",-.59)) if a=="climb" else A.crouch(1,"scared")
        ro=draw("OWEN",(x,y),pose,"scared",prop=("r","hammer"))
        moving_coins(c,x,y,u,count=12)
        if a in {"catch","hold","loyal"}:
            kx=x-133
            ky=slope(kx)-3
            hx,hy,radius=ro["head"]
            hood=(hx-radius*.58,hy+radius+22)
            K.line(c,((hx+7,hy+radius+14),hood),"235ba1",8)
            p=contact(A.reach_up(1,"angry",-.72),"r",(kx,ky),"KAI",hood)
            draw("KAI",(kx,ky),p,"scared","neutral",mouth=.25)
        return
    if a in {"lift","choice","break"}:
        swing=settle(u-.18,.47) if a=="break" else 0
        pose=A.hammer_overhead(swing)
        if a=="break":
            # The handle arcs from vertical overhead to diagonally down toward
            # the pig. Align the hammer face with the toy before drawing shards.
            p=settle(u-.13,impact-.13)
            # Match the striking end of the steel head to the ceramic shell.
            swing_angle=2.40
            length=C.HT["OWEN"]*E.PROP_SCALE
            tip_x=length*(.055*math.cos(swing_angle)+.220*math.sin(swing_angle))
            tip_y=length*(.055*math.sin(swing_angle)-.220*math.cos(swing_angle))
            target=(pig_x-17-tip_x,crest-66-tip_y)
            gx,gy=A.to_reach(1215,crest,C.HT["OWEN"],target)
            lx,ly=pose["reach"]["l"]
            rx,ry=pose["reach"]["r"]
            release=settle(u-.29,.26)
            pose["reach"]={
                "l":((1-release)*lx-.20*release,(1-release)*ly-.53*release),
                "r":((1-p)*rx+p*gx,(1-p)*ry+p*gy),
            }
        elif a=="lift":
            pose=A.hammer_overhead(.58*(1-settle(u,.66)))
    else:
        pose=A.offer(1,-.57,.24)
    angle=.13
    if a in {"lift","choice"}:
        angle=1.24 if a=="choice" else 1.4-.16*settle(u,.66)
    elif a=="break":
        angle=1.24+1.16*p
    hero=draw("OWEN",(1215,crest),pose,"scared" if a in {"guess","top"} else "angry",
              mouth=.32 if a=="choice" else .02)
    C.held(c,"OWEN",hero,"r","hammer",angle)
    if a!="guess":
        draw("KAI",(1048,crest),A.hug_self(u,1),"sad",look=(.76,.32))


def ledger(c,a,u,draw):
    m=M["kitchen"]
    nx,ny=m["hands"]["notice"]
    S.box(c,nx-54,ny-49,108,96,"e6a5be",3,"89657d")
    K.label(c,"FINAL",nx,ny-10,21,"663e57")
    K.label(c,"NOTICE",nx,ny+17,21,"663e57")
    if a=="notice_back":
        return
    for name,seat,d in (("MOM",m["seats"]["chair"],1),("OWEN",(1440,1000),-1)):
        mark=(seat[0],F)
        K.seat(c,*seat,F,w=166,color="ab7862")
        point=(1325+12*d,m["tops"]["table"]-19)
        p=contact(A.offer(d),"r" if d>0 else "l",mark,name,point)
        draw(name,mark,p,"sad","smile",mouth=0,seat=seat,look=(d*.63,.65))
    K.kitchen_table(c,"night")
    cx,cy=m["hands"]["calculator"]
    S.box(c,cx-42,cy-5,82,29,"41455d",5)
    for i in range(6):
        K.box(c,cx-27+i*10,cy+7,7,9,"b9c3b7",1)


def sink(c,a,u,draw):
    m=B.MARKS["oven"]
    mark=m["stand"]["baker"]
    grandma=(mark[0]+246,F)
    pass_cookie=a=="burnt"
    if a=="sorry":
        draw("OWEN",mark,A.look_down_shame(1),"sad",look=(.64,.42))
        draw("GRANDMA",grandma,A.offer(-1,-.49,.24),"sad","smile",mouth=0)
        return
    top=F-139
    basin=(1250,top+7)
    plate=(1364,top-33)
    pan_x=1255+13*math.sin(u*4)
    points={"r":(pan_x+56,top-6),"l":(pan_x-37,top-7)}
    if pass_cookie:
        points={"r":(plate[0]-45,plate[1]+3),"l":(1180,top-18)}
        p_gran=contact(A.offer(-1),"l",grandma,"GRANDMA",(plate[0]+38,plate[1]+3))
        gran=draw("GRANDMA",grandma,p_gran,"smile",mouth=0,look=(-.50,.37))
    p=A.merge(A.offer(1),face_yaw=.37,
              reach={side:A.to_reach(*mark,C.HT["OWEN"],point) for side,point in points.items()})
    rig=draw("OWEN",mark,p,"smile",mouth=0,look=(.42,.46))
    x,y,rad=rig["head"]
    straps_y=y+rad+10
    K.line(c,((x-22,straps_y),(x-19,straps_y+29)),"e0c5a0",6)
    K.line(c,((x+22,straps_y),(x+19,straps_y+29)),"e0c5a0",6)
    K.poly(c,[(x-23,straps_y+25),(x+22,straps_y+25),(x+36,top+9),
              (x-35,top+9)],"eddbba")
    S.box(c,x-19,top-36,38,25,"d9bd98",4)
    S.box(c,1087,top-7,322,135,"9e7260",8,"704d51")
    S.box(c,1101,top+51,293,65,"b58870",4,"795e56")
    K.line(c,((1250,top+55),(1250,top+112)),"8d6558",3)
    S.box(c,1075,top-12,346,38,"d6b9a2",9,"896d62")
    K.oval(c,*basin,101,23,"84909a")
    K.oval(c,basin[0],basin[1]-2,91,17,"435f69")
    K.oval(c,basin[0],basin[1]+3,83,13,"83b5b6")
    K.line(c,((1160,top-7),(1160,top-50),(1169,top-62),(1190,top-62),(1199,top-48)),
           "728a92",10)
    K.line(c,((1161,top-15),(1161,top-48),(1170,top-58),(1190,top-58)),"ced7ce",3)
    if pass_cookie:
        K.oval(c,*plate,48,11,"8c776d")
        K.oval(c,plate[0],plate[1]-3,46,9,"efe2c8")
        for dx,dy in ((-21,-2),(-1,1),(16,-3)):
            K.oval(c,plate[0]+dx,plate[1]+dy-6,11,7,"49302d")
            K.oval(c,plate[0]+dx-3,plate[1]+dy-9,2,2,"8f644c")
        K.oval(c,*gran["hands"]["l"],10,9,"332730")
        K.oval(c,*rig["hands"]["r"],10,9,"262630")
    else:
        K.line(c,((1199,top-44),(1199,top+6)),"bde9e2",3)
        K.oval(c,pan_x,top-1,42,14,"4e505b")
        K.oval(c,pan_x,top-4,37,10,"777b81")
        K.line(c,((pan_x+32,top-1),rig["hands"]["r"]),"3b3a46",8)
        for i in range(18):
            phase=(u*.55+i*.19)%1
            bx=1182+i*7
            by=top+12-phase*(9+i%4*5)
            K.oval(c,bx,by,4+i%4,3+i%3,"eaf3e4")
        for x,y in rig["hands"].values():
            K.oval(c,x,y,10,9,"282632")


def house_front(c):
    K.box(c,450,435,1470,567,"d2b79b",4)
    for y in range(452,1000,24):
        K.line(c,((450,y),(1920,y)),"ba9c89",2)
    K.poly(c,[(382,466),(1147,233),(2003,466)],"78636b")
    K.window(c,710,552,327,261,"day")
    K.door(c,1840,color="716b58",glass=True)
    K.box(c,1460,987,460,66,"b49b8a",4)
    K.box(c,1430,1040,490,38,"af978b",4)
    for x in (511,1398,1970):
        K.plant(c,x,1075,1.4)


def spring_ride(c,a,u,draw):
    house_front(c)
    if a=="cans":
        mark=at("car_exterior","left")
        p=A.crouch(1,hands={"l":(.25,-.29),"r":(.32,-.34)})
        r=draw("KAI",mark,p,"smile",mouth=0)
        x,y=r["hands"]["r"]
        S.box(c,x-13,y-16,25,31,"a6ad82",4)
        K.oval(c,x,y-15,11,4,"d7dad1")
        S.box(c,mark[0]+123,F-76,88,76,"a98556",5)
        K.label(c,"CANS",mark[0]+168,F-29,20,"f6e6c1")
        return
    x=686+778*settle(u,3.8) if a=="rides" else 1350
    scale=.94
    K.bicycle(c,x,F,scale,"b24d45")
    if a=="rides":
        seat=(x-42*scale,F-194*scale)
        mark=(seat[0],F-38)
        p=contact(A.offer(1),"r",mark,"KAI",(x+81*scale,F-203*scale))
        p=K.seated_pose(seat,mark[1],C.HT["KAI"],p)
        p.update(motion_yaw=1.02, face_yaw=.53, seat_contact=.32,
                 ankles={"l":(.18+.07*math.cos(u*7),-.075+.05*math.sin(u*7)),
                         "r":(.18-.07*math.cos(u*7),-.075-.05*math.sin(u*7))})
        draw("KAI",mark,p,"smile",mouth=0,look=(.8,.07))
    else:
        mark=(x+182,F)
        pose=contact(A.offer(-1),"l",mark,"KAI",(x+81*scale,F-203*scale))
        r=draw("KAI",mark,pose,"smile",mouth=0,prop=("l","bell"))
        ring(c,r["hands"]["l"],u,(.37,1.34))
        draw("OWEN",at("car_exterior","right"),A.talk(u,-1,.3),"smile",mouth=0)


def lemonade(c,a,u,draw):
    lily,owen=at("bakery","seller"),at("bakery","center")
    top=M["bakery"]["tops"]["stand"]
    draw("LILY",lily,A.nervous(u,-1) if a!="trust" else A.offer(-1,-.54,.24),
         "smile",mouth=.22 if a=="bold" else 0,look=(-.73,.23))
    B.lemonade_stand(c)
    x,y=1340,top-10
    if a!="open_stand":
        K.oval(c,x,y+7,42,9,"9d794e")
        S.coins(c,x-31,x+34,y-7,y+5,24,8,6)
    if a=="real_pennies":
        owen=(owen[0]+126,F)
        p=contact(A.offer(1),"r",owen,"OWEN",(x-28,y-4))
    else:
        p=A.nervous(u,1)
    draw("OWEN",owen,p,"blush","smile",mouth=0,look=(.83,-.10))


def cat_bank(c,x,y):
    K.oval(c,x,y+3,64,9,"887084")
    c.move_to(x+34,y-22)
    c.curve_to(x+87,y-26,x+79,y-63,x+66,y-61)
    c.set_source_rgb(*I.C("b38baa"))
    c.set_line_width(13)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.stroke()
    K.oval(c,x,y-30,47,33,"bb91ad")
    K.poly(c,[(x-52,y-49),(x-48,y-87),(x-21,y-66),(x-5,y-64),
              (x+19,y-82),(x+26,y-45)],"ce9eb9")
    K.oval(c,x-14,y-43,39,26,"ce9eb9")
    for dx in (-32,2):
        K.oval(c,x+dx,y-48,4,5,"46384a")
    K.oval(c,x-14,y-38,5,4,"b96089")
    K.box(c,x+16,y-62,24,5,"4d3e50",2)
    for dx in (-24,22):
        K.oval(c,x+dx,y-4,18,5,"ce9eb9")


def cat(c, a, u, draw):
    m=M["bedroom"]
    bx,by=1730,m["tops"]["desk"]
    if a=="two":
        K.oval(c,bx+50,by,48,10,"8b6b59")
        penny(c,bx+31,by-6,True,14)
        penny(c,bx+71,by-6,False,14)
        cat_bank(c,bx-49,by)
        return
    if a=="viewer":
        draw("OWEN",m["stand"]["right"],A.merge(A.talk(u,1,.5),face_yaw=0,motion_yaw=0),
             "neutral","smile",mouth=0,look=(0,0))
        cat_bank(c,bx,by)
        return
    mark=(bx-118 if a in {"cat_bank","luck"} else bx-98,F-42)
    phase=settle(u-.75,.42)
    target=(bx+28,by-96)
    pose=contact(A.offer(1),"r",mark,"ROSIE",target) if a=="drop" else A.offer(1,-.67,.25)
    K.box(c,mark[0]-54,F-42,105,42,"a1826c",5)
    K.box(c,mark[0]-48,F-31,93,21,"7c655e",3)
    r=draw("ROSIE",mark,pose,"smile",mouth=.26 if a=="luck" else 0,look=(.68,.37))
    cat_bank(c,bx,by)
    if a=="drop":
        if phase<.12:
            hx,hy=r["hands"]["r"]
            penny(c,hx,hy+5,True,9)
        elif phase<.95:
            penny(c,bx+28,by-96+phase*37,True,9)


def play(c,shot,u,t,rigs):
    a,stage=shot.action,shot.stage
    draw=players(c,shot,u,t,rigs)
    if stage=="fight":
        fight(c,a,u,t,draw)
    elif stage=="apart":
        apart(c,u,t,draw)
    elif stage in {"sale","penny_bread"}:
        sale(c,a,u,draw)
    elif stage=="checkout":
        checkout(c,a,u,draw)
    elif stage=="parking":
        parking(c,a,u,draw)
    elif stage=="flood":
        flood(c,a,u)
    elif stage=="rescue":
        rescue(c,a,u,draw)
    elif stage in {"alone","forecast"}:
        alone(c,a,u,draw)
    elif stage=="summit":
        summit(c,a,u,draw)
    elif stage=="witness":
        witnesses(c,shot,u,t,draw,rigs)
    elif stage=="broadcast":
        broadcast(c,a,u,t,draw)
    elif stage in {"ledger", "fridge"}:
        ledger(c,a,u,draw)
    elif stage=="sink":
        sink(c,a,u,draw)
    elif stage=="spring_ride":
        spring_ride(c,a,u,draw)
    elif stage=="spring_stand":
        lemonade(c,a,u,draw)
    else:
        cat(c,a,u,draw)
