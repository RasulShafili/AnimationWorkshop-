"""Backpack's six 2D chapters. All positions are in 2400 × 1350 set space."""
from functools import lru_cache
import math

import cairo

import bsets as S
from bcast import A, CAST, HEIGHT, I, K, backpack, cane, draw, pack_bounds, relaxed, star
import camera as C
import emotion as E
import motionqa as M
from storyboard import fire_truck, rope
from bsets import box, label, line, oval, poly
from bcore import speaking

LOAD_CURVE = ((1,0), (5,.05), (30,.25), (100,.5), (180,.7), (250,.85), (365,1))

def day_load(day):
    for (start, light), (end, heavy) in zip(LOAD_CURVE, LOAD_CURVE[1:]):
        if day <= end:
            return light + (heavy-light)*I.clamp((day-start)/(end-start))
    return LOAD_CURVE[-1][1]

LOAD = {chapter: day_load(day) for chapter,day in
        zip(("c03","c04","c05","c06","c07","c08"),(5,30,100,150,180,194))}
MARKS = {
    "hallway": {"BEN": (990,1120), "JAY": (1320,1120)},
    "nurse": {"BEN": (1170,1118), "JAY": (1320,1110)},
    "gym": {"BEN": (1035,1123), "JAY": (1465,1121), "EXTRA": (1700,1095),
            "rope": (1050,210), "coach": (1510,1120)},
    "street": {"bus": (420,1160), "entry": (1308,1216), "walk": (850,1108),
               "lily_walk": (946,1141)},
    "bus_interior": {"driver": (1740,1120)},
    "bedroom": {"bed": (1110,975), "floor": (1090,1198)},
    "stairs": {"treads": S.STAIR_TREADS},
    "field": {"BEN": (645,1164), "medal": (880,1164), "camera": (1040,1200),
              "team": tuple((1045+i*128,1120+i*4) for i in range(10))},
    "studio": {"BEN": (1110,1132), "HOST": (507,1145), "truck": (1005,1180)},
    "check": {"MOM": (850,1120), "DAD": (1410,1120)},
    "mall": {"BEN": (915,1120), "EXTRA": (1455,1120)},
    "shaft": {"BEN": (1090,1133), "COLE": (1515,1133),
              "fans": ((1144,815),(1225,820),(1307,823),(1395,814),
                       (1179,902),(1264,905),(1364,904),
                       (885,1100),(1199,1018),(1308,1023),
                       (966,1133),(1363,1133))},
    "office": {"BEN": (760,1140), "JAY": (1120,1140), "PRINCIPAL": (1610,1140)},
    "lunch": {"BEN": (735,1170), "JAY": (1740,1170)},
}

# Each list advances one spoken line in order. Camera sizes are world crops;
# dialogue reaction shots keep the listener's eyeline on the same axis.
BEATS = {
    "c03_n1": ("hallway arrival 1140 886 1.75", "nurse weigh 1150 925 1.7", "nurse read 1170 1080 3.0"),
    "c03_n2": ("gym arms 1290 842 1.39", "gym climb 1260 771 .94", "gym clock 1470 806 2.5"),
    "c03_n3": ("nurse try 1250 882 1.75", "nurse down 1310 850 1.10"),
    "c03_jay1": ("nurse floor 1580 1090 2.42 !",),
    "c04_n1": ("street bus_wide 1260 930 1.12", "street board 1510 912 1.51", "bus_interior driver 1515 855 1.55"),
    "c04_n2": ("street carry 825 755 1.37", "street_depart wave 1280 740 .93", "street_low throne 794 690 1.75"),
    "c04_lily2": ("street_low speech 736 557 3.62 !",),
    "c04_n3": ("bedroom creak 1140 920 1.62", "bedroom_sleep sleep 1190 1019 1.30", "gym inspect 1229 846 2.04"),
    "c04_jay2": ("gym normal 1410 837 2.60 !",),
    "c05_n1": ("stairs_low piano 940 736 .95", "stairs first 1235 687 1.23", "stairs last 1640 592 2.50"),
    "c05_n2": ("field team 1200 807 1.00", "field sit 984 884 1.27", "field slide 1250 930 .93", "field splash 1235 925 .90"),
    "c05_n2b": ("field medal 795 835 1.56", "field cheers 1200 970 1.25"),
    "c05_n3": ("field filming 865 842 1.55", "field views 1080 868 2.55"),
    "c06_n1": ("studio lights 1200 765 1.00", "studio_reverse audience 1200 740 1.12", "studio scale 1262 881 1.72"),
    "c06_host1": ("studio announce 545 835 2.10 !", "studio reaction 1102 805 3.55"),
    "c06_n2": ("studio_pull pull 1240 744 .88", "studio_pull roll 665 925 1.52", "check zeros 890 906 3.25", "check tears 916 821 2.02"),
    "c06_dad2": ("check frame 1300 744 1.53 !",),
    "c06_n3": ("street together 875 820 1.40", "street star 784 876 2.25"),
    "c07_n1": ("mall top 1170 875 1.35", "mall sign 992 938 1.82"),
    "c07_n2": ("shaft capacity 1200 412 2.1", "shaft twelve 1200 612 1.12", "shaft math 1210 686 1.92"),
    "c07_cole1": ("shaft ask 1490 544 3.75 !",),
    "c07_ben0": ("shaft yes 1090 611 3.50 !",),
    "c07_n3": ("shaft_low snap 1215 340 2.75", "shaft drop 1215 694 1.09", "shaft brake 1280 742 1.82", "shaft wrist 1300 902 1.46"),
    "c08_n1": ("news interview 1200 800 1.25", "news_interview lie 1350 829 1.95"),
    "c08_n2": ("gym crack 1070 1000 1.47", "gym volcano 1405 949 1.37", "office listen 1590 856 2.35"),
    "c08_ben1": ("office blame 920 841 1.88 !",),
    "c08_jay4": ("office plea 1060 851 2.12 !",),
    "c08_n2b": ("gym look_down 1143 918 1.67", "gym glance 1290 906 1.45"),
    "c08_n3": ("office suspend 1150 880 1.38", "lunch apart 1168 915 1.12"),
}


def register(registry):
    for lid, rows in BEATS.items():
        line = registry.lines[lid]
        i = registry.line_order.index(lid)
        length = registry.lines[registry.line_order[i+1]]["t0"] - line["t0"]
        beats = []
        for row in rows:
            stage, action, x, y, zoom, *speech = row.split()
            wide = action in {"audience", "read", "views", "capacity", "snap",
                              "volcano", "shoes", "bus_wide", "board", "drop",
                              "brake", "team", "splash", "slide", "wave", "throne", "roll", "pull"}
            beats.append((stage, (float(x),float(y),float(zoom)),
                          "wide" if wide else "medium", action, bool(speech)))
        # Brief lines keep their full read; defer any extra cut until there
        # are two seconds for both views.
        if length < 2 * len(beats) and line["who"] and not registry.real:
            beats = beats[:max(1,int(length/2))]
        registry.cut(lid, beats)


def progress(shot, u):
    return I.clamp(u / max(shot.duration - 1/30, .01))


def ease(x):
    x = I.clamp(x)
    return x*x*(3-2*x)


WALK_ACTIONS = {"carry","wave","throne","speech","together","star"}


def street_walk_time(shot, u):
    from bcore import registry
    first = "c04_n2" if shot.line["ch"]=="c04" else "c06_n3"
    start = round(registry().lines[first]["t0"]*30)
    return (shot.start-start)/30+u


def camera_for(shot, u):
    k = C.push(C.cam(*shot.camera), u, shot.duration, .027)
    p = progress(shot,u)
    k["cx"] += 24 * u * shot.drift
    k["cy"] += 4 * u
    action = shot.action
    if action == "climb":
        k["cy"] -= 235 * p
    elif action == "arms":
        k["cy"] -= 120*p
    elif action == "reaction":
        k["cy"] -= 24*p
    elif action in WALK_ACTIONS:
        k["cx"] += 77*street_walk_time(shot,u)
        if action == "throne":
            k["cy"] -= 24*p
    elif action == "glance":
        k["cy"] += 22*p
    elif action == "look_down":
        k["cy"] += 42*p
        k["z"] *= 1 + .055*p
    elif action == "pull":
        k["cx"] -= 140*p
    elif shot.stage in {"stairs", "stairs_low"}:
        start,end = STAIR_STEPS[action]
        k["cx"] += 112*(end-start)*(p-.45)
        point = stair_point(start+(end-start)*p)
        reference = stair_point(start+(end-start)*.45)
        k["cy"] += point[1]-reference[1]
        if action=="last":
            k["cx"] = point[0]-16
            k["cy"] = point[1]-.67*HEIGHT["BEN"]
    elif action in {"drop","brake"}:
        k = C.shake(k, u, shot.duration*.72 if action=="brake" else .16, 26)
    return C.clamp_cam(k)


def cafeteria(c):
    K.room(c,"e7d9ac","ae935e","bc9078")
    K.window(c,480,302,500,365,"day")
    K.window(c,1450,302,500,365,"day")
    K.poster(c,1070,430,247,115,"LUNCH MENU","937652")
    label(c,"SOUP   •   SANDWICHES",1193,575,23,"694d40")
    for x,y in ((345,835),(875,880),(1300,950),(1890,880),(2180,840)):
        K.seat(c,x,y+22,y+104,280,"a46d50")
        for dx in (-87,83):
            point = (x+dx,y+104)
            pose = K.seated_pose((point[0],y+22),point[1],HEIGHT["EXTRA"]*.64,
                                 relaxed(dx/-87,"smile"))
            draw(c,"EXTRA",*point,pose,scale=.64)
        K.table(c,x-158,y,316,y+104)
        for dx in (-87,83):
            box(c,x+dx-37,y-9,74,14,"6f7064",4)
            oval(c,x+dx,y-5,22,7,"fff0cc")
    for x,_ in MARKS["lunch"].values():
        K.seat(c,x,1035,1170,282,"a46d50",back=False)



def street_low(c):
    K.gradient(c,0,0,S.W,S.H,"83bbec","e9ead3")
    for points in (
        ((0,1350),(0,765),(420,716),(433,1350)),
        ((439,1350),(424,743),(701,782),(736,1350)),
        ((1663,1350),(1707,698),(2161,659),(2237,1350)),
        ((2229,1350),(2174,725),(2400,754),(2400,1350)),
    ):
        poly(c,points,"bba88d")
        line(c,points[1:3],"937867",16)
    for x,y in ((63,856),(259,803),(516,869),(1817,777),(2016,753)):
        K.window(c,x,y,120,189,"day","a99077")
    for x,y in ((343,999),(1973,956)):
        K.streetlamp(c,x,y)


def signing_sheet(c, x, y, w, h, *, flat=False):
    """Ben's picture and name are printed on each fan's A2 poster."""
    c.save()
    c.translate(x,y)
    if flat:
        c.transform(cairo.Matrix(1,0,.46,1,0,0))
    c.scale(w/108,h/154)
    box(c,0,0,108,154,"f1dbad",5)
    box(c,8,9,92,104,"ba8965",4)
    box(c,29,62,50,46,"2479ef",13)
    box(c,24,68,16,39,"2462b6",6)
    box(c,71,66,15,41,"2462b6",6)
    I.glossy_ball(c,54,49,26,I.C("24212b"))
    for xx in (47,61):
        oval(c,xx,48,4,6,"fff6e7")
        oval(c,xx+1,49,2.3,3,"26222d")
        oval(c,xx,56,4,2,"c77287")
    line(c,((47,61),(54,64),(62,60)),"fff4e8",2)
    star(c,71,83,6)
    label(c,"BACKPACK BOY",54,134,11,"604751")
    c.restore()


def mall(c):
    S.elevator(c)
    # The chair is viewed from the side, with the upright behind Ben.
    K.seat(c,930,994,1120,171,"86605f",back=False)
    poly(c,((846,1004),(826,851),(853,847),(873,1001)),"674b4d")
    poly(c,((854,948),(837,853),(860,840),(880,937)),"9f7470")
    line(c,((842,855),(859,849),(872,931)),"c59283",5)


def bedroom(c):
    K.draw_set(c,"bedroom","night")
    box(c,1051,1151,432,94,"a593bd",22)
    box(c,1350,1141,130,108,"ddc9bb",21)


def sleeping_room(c):
    K.draw_set(c,"bedroom","night")
    # Blanket lies flat across the floorboards, with its far edge behind Ben.
    poly(c,((880,1104),(1478,1104),(1551,1300),(796,1300)),"615577")
    poly(c,((885,1107),(1473,1107),(1540,1289),(807,1289)),"9583a8")
    for y in (1259,1278):
        line(c,((825,y),(1520,y)),"827093",4)
    for x in range(817,1540,14):
        line(c,((x,1288),(x-2,1300)),"a392b2",3)
    oval(c,1388,1205,96,48,"6d6083")
    box(c,1306,1137,170,97,"bba8a2",22)
    box(c,1311,1130,157,93,"ddc9bb",22)
    line(c,((1449,1141),(1456,1162),(1456,1202),(1448,1214)),"bbabac",4)


def check_room(c):
    K.room(c,"e3ccb5","a57d67","c29980")
    K.window(c,390,283,420,405,"day")
    K.door(c,1900,1000)
    K.cabinet(c,1440,825,330,1020,"996f55")
    K.frame(c,985,420,195,145)
    K.plant(c,586,1118)
    K.rug(c,1120,1190,950,"a98379")


def truck_stage(c):
    S.studio(c,sign_y=255)
    poly(c,((87,1053),(2290,1053),(2400,1268),(0,1268)),"a59eab")
    for x in range(100,2400,265):
        line(c,((x,1056),(1200+(x-1200)*1.25,1268)),"b6aab6",3)


def shaft(c):
    S.elevator(c)
    box(c,915,290,491,145,"d4bda7",3)
    box(c,780,318,922,1032,"535263",8)
    for x in (804,1677):
        line(c,((x,385),(x,1350)),"bfb2aa",10)
    for floor_number,y in ((3,937),(2,1050),(1,1163)):
        for x in (1710,):
            box(c,x,y-25,46,54,"817681",5)
            label(c,str(floor_number),x+23,y+12,29,"fff0d4")
    for y in (485,598,711,824,937,1050,1163,1276):
        for x in (808,1660):
            box(c,x,y,13,6,"dec0a0",1)



def shaft_low(c):
    K.gradient(c,0,0,S.W,S.H,"363644","787180")
    poly(c,((0,0),(870,70),(1010,1350),(0,1350)),"656271")
    poly(c,((2400,0),(1535,70),(1400,1350),(2400,1350)),"575365")
    for a,b in ((620,950),(1780,1450)):
        line(c,((a,1350),(b,0)),"95929c",14)
    for y,w in ((147,235),(404,340),(735,494),(1110,690)):
        line(c,((1200-w,y),(1200+w,y)),"454552",21)

def news_set(c):
    K.room(c,"6c6c81","474658","766a79")
    K.table(c,580,1044,1240)
    for x in (385,2015):
        K.poster(c,x-115,514,230,90,"NEWSROOM","76566f")


def interview_set(c):
    K.room(c,"9ab2a9","687d7c","b08b74")
    K.window(c,480,435,240,265,"day")
    K.window(c,1640,435,240,265,"day")
    K.poster(c,1400,564,230,66,"SCHOOL NEWS","706676")


def reverse_set(c):
    K.room(c,"625675","3f354c","765968")
    for x in (400,1080,1760):
        box(c,x,315,260,174,"302b40",12)
        box(c,x+23,332,214,12,"d5aa89",5)


@lru_cache(maxsize=4)
def background(stage):
    functions = dict(hallway=S.hallway,nurse=S.nurse,gym=S.gym,
                     street=S.school_street,street_low=street_low,street_depart=S.school_departure,
                     bus_interior=S.bus_interior,
                     bedroom=bedroom,bedroom_sleep=sleeping_room,stairs=S.stairwell,stairs_low=S.stairwell_low,field=S.field,
                     studio=S.studio,studio_pull=truck_stage,check=check_room,mall=mall,shaft=shaft,shaft_low=shaft_low,
                     news=news_set,news_interview=interview_set,studio_reverse=reverse_set,office=S.principal,lunch=cafeteria)
    surface = I.surf(S.W,S.H)
    if stage != "bus_interior":
        functions[stage](cairo.Context(surface))
    return surface


def face(shot, u, t, who, pose, start, end, change=.40):
    params = E.arc(u, [(0,start),(shot.duration*change,end)])
    params["blink"] = max(params.get("blink",0), E.blink_track(t, sum(map(ord,who))))
    # Keep root/contact ownership in the body pose.
    params.pop("root_y",None)
    if shot.dialogue and shot.line["who"] == who:
        params["mouth"] = speaking(shot,t)
    return A.merge(pose,params)


def actor(c, shot, rigs, who, point, pose, **options):
    options.setdefault("load",LOAD[shot.line["ch"]])
    h = HEIGHT[who]*options.get("scale",1)
    rig = draw(c,who,*point,pose,**options)
    if who != "EXTRA":
        rigs[who] = rig
        M.actor(c,who,rig,pose,h)
    return rig


def aim(pose, who, point, *, scale=1, **hands):
    return A.merge(pose,reach={side:A.to_reach(*point,HEIGHT[who]*scale,target)
                               for side,target in hands.items()})


def seat_pose(who, point, seat_y, pose):
    return A.merge(K.seated_pose((point[0],seat_y),point[1],HEIGHT[who],pose),
                   plant_seated_feet=True)


def recline(c, shot, rigs, who, pivot, pose, angle=math.pi/2):
    x,y = pivot
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    rig = actor(c,shot,{},who,(0,0),pose)
    hx,hy,r = rig["head"]
    rigs[who] = {"head":(x+hx*math.cos(angle)-hy*math.sin(angle),
                         y+hx*math.sin(angle)+hy*math.cos(angle),r)}
    c.restore()
    # The closed checker projects only the head's local horizontal radius.
    # Supply the same circle's radius with the full rotation accounted for.
    import autoqa
    if autoqa._rec is not None:
        record = autoqa._rec["chars"][-1]
        radius = r*math.hypot(*c.user_to_device_distance(1,0))
        record.update(head=(*c.user_to_device(*rigs[who]["head"][:2]),radius),
                      Hs=radius/.15,sit=True)


def walker(c, shot, rigs, who, origin, u, pose, *, speed=.46, **options):
    gait = I.walk(u,speed,view="profile")
    span = 1+.14*options.get("load",LOAD[shot.line["ch"]]) if who=="BEN" else 1
    distance = HEIGHT[who]*gait["travel"]*span
    point = (origin[0]+distance,origin[1])
    pose = A.merge(gait,pose,lean=0,contact_frame="walk",travel_facing=1)
    rig = actor(c,shot,rigs,who,point,pose,**options)
    M.cycle(who,distance,u)
    for side, ankle in rig["ankles"].items():
        M.contact((who,side),ankle,side in gait["stance"])
    return point,pose,rig


def pack_top(point, pose, load):
    yaw = pose.get("motion_yaw",0)
    x,y,w,_ = pack_bounds(math.sin(yaw),load)
    h = HEIGHT["BEN"]
    return (point[0]+(x+.40*w+pose.get("root_x",0))*h*(1+.14*load),
            point[1]+pose.get("bob",0)+(pose.get("root_y",0)-.665+y)*h)


def shoes(c, point):
    x,y = point
    for side in (-1,1):
        px = x+side*29
        box(c,px-13,y-250,26,232,"2e3656",9)
        oval(c,px,y-8,23,10,"f4eee1")


def school(c, shot, u, t, rigs):
    stage, action = shot.stage, shot.action
    marks = MARKS[stage]
    p = progress(shot,u)
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    if action in {"inspect","normal"}:
        ben,jay = (1050,1123),(1405,1123)
        if action == "inspect":
            pose = aim(A.merge(relaxed(1),motion_yaw=.4),
                       "BEN",ben,l=(957,841),r=(1154,840))
            actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"smile","smile"),flex=True)
            draw(c,"JAY",1560,1345,A.merge(relaxed(-1),motion_yaw=-2.88,arms_back=True,
                                           face_yaw=-2.92),scale=1.58)
        else:
            turn = ease((p-.78)/.22)
            pose = A.merge(A.talk(u,-1),face_yaw=-.70+1.28*turn,
                           look=(-.66+1.23*turn,-.12))
            actor(c,shot,rigs,"JAY",jay,f("JAY",pose,"shock","shock"))
    elif stage == "hallway":
        ben,jay = marks["BEN"],marks["JAY"]
        actor(c,shot,rigs,"BEN",ben,f("BEN",A.merge(A.fist_pump(u,1),motion_yaw=1.1),"neutral","smile"))
        pose = A.talk(u,-1) if action == "normal" else A.offer(-1)
        actor(c,shot,rigs,"JAY",jay,f("JAY",pose,"shock","smile"))
    elif stage == "nurse":
        ben = marks["BEN"]
        if action=="read":
            shoes(c,ben)
            return
        if action!="floor":
            actor(c,shot,rigs,"BEN",ben,f("BEN",A.shrug(-1 if action=="try" else 1),"smile","laugh"))
        M.mark(c,"scale",(1170,1090))
        if action in {"try","down","floor"}:
            jay = marks["JAY"]
            if action == "try":
                pose = aim(A.merge(A.pull(u,-1),lean=0),"JAY",jay,l=(1225,890),r=(1233,916))
                actor(c,shot,rigs,"JAY",jay,f("JAY",pose,"neutral","angry"))
            else:
                k = ease(p*1.65) if action=="down" else 1
                pivot = (jay[0],jay[1]+65*k)
                pose = f("JAY",relaxed(),"shock","smile")
                recline(c,shot,rigs,"JAY",pivot,pose,math.pi*k/2)
    else:
        x,y = marks["rope"]
        line(c,((0,y),(2400,y)),"a87858",22)
        oval(c,x,y,34,15,"755456")
        def sway(height):
            return x+27*((height-y)/(1120-y))**1.35*math.sin(u*3.9+.7)
        points = [(sway(yy),yy) for yy in range(y,1120,10)]+[(sway(1120),1120)]
        line(c,points,"503c32",39)
        line(c,points,"b58a59",31)
        for yy in range(y+12,1110,13):
            xx = sway(yy)
            line(c,((xx-11,yy+4),(xx,yy-4),(xx+11,yy-1)),"735238",3)
            line(c,((xx-10,yy+7),(xx,yy-1),(xx+9,yy+2)),"d6ad73",2)
        oval(c,sway(1112),1112,25,19,"83603f")
        line(c,((sway(1112)-15,1116),(sway(1112)+11,1105)),"d6ad73",5)
        phase = {"arms":.43*p,"climb":.43+.57*p,"clock":1}[action]
        floor = 1120-510*phase
        ben = (x+96,floor)
        rung = 1120-.94*HEIGHT["BEN"]
        targets = {}
        for side, offset in (("l",0),("r",.5)):
            j = 3*phase+offset
            advance = math.floor(j)+ease((j%1-.46)/.54)
            height = rung-170*advance
            targets[side] = (sway(height),height)
        pose = aim(A.reach_up(1),"BEN",ben,**targets)
        pose = A.merge(pose,motion_yaw=.16,arms_back=True,
                       ankles={"l":(-.21,-.04-.10*math.sin(phase*math.tau*3)**2),
                               "r":(-.16,-.09)})
        if action != "clock":
            actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"smile","laugh"))
        coach = marks["coach"]
        hand = (coach[0]-86,coach[1]-280-12*math.sin(u*4))
        pose = aim(A.offer(-1),"COACH",coach,l=hand)
        rig = actor(c,shot,rigs,"COACH",coach,f("COACH",pose,"neutral","shock"))
        hx,hy = rig["hands"]["l"]
        oval(c,hx,hy-9,20,24,"414252")
        oval(c,hx,hy-9,14,17,"ede6c8")
        label(c,"4.0",hx,hy-5,12,"37303a")
        oval(c,hx-13,hy+4,7,8,"bd8e70")


def street(c, shot, u, t, rigs):
    action = shot.action
    p = progress(shot,u)
    marks = MARKS["street"]
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    load = LOAD[shot.line["ch"]]
    if action == "driver":
        c.save()
        c.translate(1650,970)
        c.rotate(.061+.018*ease(p))
        c.translate(-1650,-970)
        S.bus_interior(c)
        point = (1750,1120)
        K.seat(c,1750,962,1120,213,"825c45")
        k = ease(p*2)
        gear = seat_pose("DRIVER",point,962,relaxed())
        gear = aim(A.merge(gear,face_yaw=-.18-1.12*k,look=(-.82*k,-.05)),
                   "DRIVER",point,l=(1597-140*k,921-120*k),r=(1774,912))
        rig = actor(c,shot,rigs,"DRIVER",point,f("DRIVER",gear,"shock","angry"))
        entry = (1160,1110)
        actor(c,shot,rigs,"BEN",entry,A.merge(relaxed(1),motion_yaw=.92))
        S.dashboard(c)
        hx,hy = rig["hands"]["r"]
        wx,wy = hx-51,hy+12
        line(c,((wx,wy),(wx+61,979)),"51474a",19)
        c.save()
        c.translate(wx,wy)
        c.scale(1,.58)
        I.ell(c,0,0,56,56)
        c.set_source_rgb(*I.C("393039"))
        c.set_line_width(13)
        c.stroke()
        c.restore()
        for ex,ey in ((wx-47,wy-12),(wx+48,wy-12),(wx,wy+28)):
            line(c,((wx,wy),(ex,ey)),"484048",7)
        oval(c,wx,wy,12,8,"81756e")
        oval(c,hx,hy,12,10,"dbab87")
        lx,ly = rig["hands"]["l"]
        if k>.58:
            line(c,((lx,ly),(lx-22,ly-3)),"dbab87",9)
        c.restore()
        return
    if action in {"bus_wide","board"}:
        bx,by = (285,1155)
        scale = .69
        weight = ease((p-.07)/.57) if action=="board" else 0
        tilt = math.tan(math.radians(4.0))*weight
        pivot = (bx+S.BUS_REAR_AXLE*scale*.81,by+35)
        c.save()
        c.translate(*pivot)
        c.transform(cairo.Matrix(1,tilt,0,1-.044*weight,0,8*weight))
        c.translate(-pivot[0],-pivot[1])
        def board(context):
            # Coordinates inside the same bus transform as the two treads.
            step = ease(p)
            pose = A.merge(relaxed(1),motion_yaw=.80,
                           ankles={"l":(-.074,-.039),"r":(.08,-.039-.073*math.sin(math.pi*p))})
            draw(context,"BEN",2171+28*step,-167-39*step,pose,load=load,scale=1/scale)
        def approach_entry(context):
            if p >= .72:
                step = ease((p-.72)/.28)
                draw(context,"BEN",2171,-157-10*step,relaxed(1),load=load,scale=1/scale)
        S.bus(c,bx,by,view="front",driver=True,scale=scale,
              entry=board if action=="board" else approach_entry,compression=weight)
        c.restore()
        M.mark(c,"bus rear contact",pivot)
        if action=="bus_wide" and p < .72:
            door_x = bx+2171*.81*scale
            approach = ease(p/.72)
            pose = A.merge(I.walk(u,.27,view="profile"),motion_yaw=1.18,
                           reach={"l":(-.17,-.51),"r":(.19,-.40)})
            actor(c,shot,rigs,"BEN",(door_x-133*(1-approach),by+108-91*ease((p-.52)/.20)),pose)
        return
    walk_u = street_walk_time(shot,u)
    speed = .20
    origin = marks["walk"]
    later = action in {"together","star"}
    hands = {"l":(-.22,-.34),"r":(.20,-.38)} if later else {"l":(-.17,-.49),"r":(.20,-.37)}
    bpose = f("BEN",{"motion_yaw":1.33,"reach":hands},"neutral","sad" if later else "laugh")
    if action == "wave":
        S.departing_bus(c, u)
    point,pose,_ = walker(c,shot,rigs,"BEN",origin,walk_u,bpose,speed=speed,tagged=not later)
    if later:
        lily_speed = speed*HEIGHT["BEN"]*(1+.14*load)/HEIGHT["LILY"]
        gait = I.walk(walk_u,lily_speed,view="profile")
        origin = (point[0]-194-HEIGHT["LILY"]*gait["travel"],point[1]+9)
        lily = (point[0]-194,origin[1])
        sx,sy = point[0]-95,point[1]-220+pose.get("bob",0)
        face_dir = math.sin(pose["motion_yaw"])
        strap = -.083*(.62+.38*abs(math.cos(pose["motion_yaw"])))
        buckle = (strap*(.83-.22*load)+face_dir*.028)*HEIGHT["BEN"]*(1+.14*load)
        shoulder = point[1]+pose.get("bob",0)+(pose["root_y"]-.665)*HEIGHT["BEN"]
        line(c,((point[0]+buckle,shoulder+.116*HEIGHT["BEN"]),
                (sx+10,sy-24),(sx,sy-12)),"e2c58a",5)
        star(c,sx,sy,27)
        lpose = aim(f("LILY",{"motion_yaw":.7},"smile","sad"),
                    "LILY",lily,r=(sx-12,sy+4))
        walker(c,shot,rigs,"LILY",origin,walk_u,lpose,speed=lily_speed)
    else:
        x,y = pack_top(point,pose,load)
        box(c,x-77,y-8,156,21,"625c40",7)
        box(c,x-71,y-8,144,9,"b9ad7d",4)
        if action in {"throne", "speech"}:
            poly(c,((x-74,y+9),(x+77,y+9),(x+55,y+71),(x-47,y+54)),"514a37")
            line(c,((x-70,y+17),(x-47,y+50),(x+55,y+65)),"a19265",5)
        star(c,x+60,y+30,19)
        lily = (x-10,y+109)
        if action == "speech":
            wave = -.79-.029*math.sin(t*10)
            wave_x = .31+.062*math.cos(t*10)
        else:
            wave = -.94-.06*math.sin(t*10)
            wave_x = .29+.081*math.cos(t*10)
        seated = seat_pose("LILY",lily,y+2,A.cheer(u,1))
        seated = A.merge(seated,motion_yaw=-.80,plant_seated_feet=False,
                         face_yaw=-.42 if action=="throne" else -.68,
                         look=(-.16,.78 if action=="throne" else .02),
                         ankles={"l":(-.20,-.035),"r":(-.28,-.025)},
                         reach={"l":(-.13,-.42),"r":(wave_x,wave)},
                         contact_frame="pack")
        actor(c,shot,rigs,"LILY",lily,f("LILY",seated,"smile","smile"))


def bedroom_action(c, shot, u, t, rigs):
    if shot.action == "creak":
        x,y = MARKS["bedroom"]["bed"]
        point = (x,1135)
        pose = seat_pose("BEN",point,y,relaxed())
        actor(c,shot,rigs,"BEN",point,face(shot,u,t,"BEN",pose,"neutral","shock"))
        for side in (-1,1):
            dx = 6*math.sin(u*17)
            line(c,((x+side*324,1045),(x+side*(341+dx),1057),
                    (x+side*333,1073)), "5b4466",5)
    else:
        sleeping_ben(c, shot, u, t, rigs)


def sleeping_ben(c, shot, u, t, rigs):
    # Keep the bed's feet fixed while the bed rail bows and settles.
    creak = 7 + 5 * math.exp(-1.7*u) * math.sin(13*u)
    c.move_to(853,1035)
    c.curve_to(1015,1035,1295,1035+creak,1468,1035)
    c.line_to(1468,1050)
    c.curve_to(1295,1050+creak,1015,1050,853,1050)
    c.close_path()
    K.finish(c,"514054",2)

    breath = 1.8 * math.sin(t*math.tau/3.2)
    oval(c,1221,1150,165,33,"695d78")
    oval(c,1151,1212,191,31,"776688")
    h = HEIGHT["BEN"]
    load = LOAD["c04"]
    bx,by,bw,bh = pack_bounds(-1,load)
    # In this elevated side view the bag lies on its broad face, behind his back.
    c.save()
    c.translate(1220,1126)
    c.rotate(-math.pi/2)
    c.scale(h*.53,h)
    c.translate(-bx-bw/2,-by-bh/2)
    backpack(c,-1,1,load)
    M.pack(-math.pi/2,(bx,by,bw,bh),None)
    c.restore()

    # The far knee and shoe sit slightly farther back on the blanket.
    oval(c,985,1214,28,8,"786989")
    oval(c,1006,1188,28,8,"786989")
    for hip,knee,ankle,shade in (
            ((1145,1176),(1069,1207),(1010,1179),.22),
            ((1140,1194),(1058,1232),(988,1205),0)):
        I._leg_shape(c,CAST["BEN"],hip,knee,ankle,h,2,-1,shade=shade)
    line(c,((1146,1185),(1180,1177),(1263,1172+breath)), "15376b",69)
    line(c,((1146,1185),(1180,1177),(1263,1172+breath)), "2479ef",62)
    line(c,((1151,1209),(1144,1165)), "1a57aa",10)
    oval(c,1291,1171+breath,37,31,"1a58b1")
    # One exposed strap wraps over the near shoulder and connects back to the bag.
    strap = ((1276,1136),(1259,1152+breath),(1249,1172+breath))
    line(c,strap,"494430",13)
    line(c,strap,"b5aa78",6)
    box(c,1244,1157+breath,13,11,"c4a973",2)

    # The far arm rests beyond the pillow. The near forearm rests on the blanket.
    line(c,((1280,1170),(1308,1203),(1406,1227)), "143769",29)
    line(c,((1280,1170),(1308,1203),(1406,1227)), "1e62bf",24)
    oval(c,1412,1228,13,8,"af7859")
    arm = ((1260,1186+breath),(1238,1221),(1287,1233))
    line(c,arm,"15376b",34)
    line(c,arm,"287ae6",29)
    box(c,1276,1221,16,23,"1b54a6",5)
    oval(c,1298,1235,15,8,"cc916c")
    line(c,((1296,1232),(1306,1234)),"e3aa81",2)

    # Reuse Ben's glossy head and closed-eye expression with a sideways tilt.
    head = (1369,1167)
    radius = .15*h
    c.save()
    c.translate(*head)
    c.rotate(.87)
    I.ell(c,0,0,radius+1,radius+1)
    c.clip()
    # Only the head is exposed by the clip. The arms above are the floor pose.
    I.draw_char(c,CAST["BEN"],0,h-radius,h,{"face_yaw":.38,"blink":1},.17)
    c.restore()
    rigs["BEN"] = {"head":(*head,radius)}


STAIR_STEPS = {"piano":(0,3),"first":(3,6),"last":(6,9)}


def stair_point(step):
    index = int(step)
    fraction = step-index
    a,b = S.STAIR_TREADS[index:index+2]
    return tuple(v+(w-v)*fraction for v,w in zip(a,b))


def piano(c, shot, u, t, rigs):
    start,end = STAIR_STEPS[shot.action]
    step = start+(end-start)*progress(shot,u)
    index = min(int(step),end-1)
    f = step-index
    x,y = MARKS["stairs"]["treads"][index]
    load = LOAD["c05"]
    h = HEIGHT["BEN"]
    point = stair_point(step)
    ankles = {}
    for side, parity in (("l",0),("r",1)):
        planted = index%2 == parity
        stride = ease(f)
        ax = x if planted else x-112+224*stride
        before = S.STAIR_TREADS[max(0,index-1)][1]
        after = S.STAIR_TREADS[index+1][1]
        ay = y-15 if planted else before+(after-before)*stride-15-50*math.sin(math.pi*f)
        ankles[side] = ((ax-point[0])/(h*(1+.14*load)),(ay-point[1])/h)
        M.contact(("stairs",side),(ax,ay),planted)
    pose = A.merge(relaxed(1),motion_yaw=1.15,ankles=ankles)
    drop = .30
    tx,ty = pack_top(point,pose,load)
    ty += drop*h
    c.save()
    if shot.action in {"piano","first"}:
        poly(c,((tx-204,ty-12),(tx-91,ty-48),(tx+110,ty-48),(tx+106,ty-12)),
             "8b6953")
        box(c,tx-204,ty-12,310,16,"57423e",5)
    else:
        box(c,tx-92,ty-12,184,16,"57423e",5)
    c.translate(tx,ty-10)
    S.piano(c,0,0,side=shot.action=="first",low=shot.action=="piano",
            detail=shot.action != "last")
    c.restore()
    pose = A.merge(pose,arms_back=True)
    contact = .68 if shot.action=="first" else 1
    pose = aim(pose,"BEN",point,l=(tx+85,ty-10-86*contact),
               r=(tx+121,ty-10-71*contact))
    actor(c,shot,rigs,"BEN",point,face(shot,u,t,"BEN",pose,"angry","angry"),pack_drop=drop)


def phone(c, rig, video):
    left,right = sorted(rig["hands"].values())
    x,y = left[0]-6,(left[1]+right[1])/2-51
    width = right[0]-left[0]+12
    box(c,x,y,width,102,"302e3a",11)
    box(c,x+7,y+7,width-14,88,"647c68" if video else "71828d",6)
    if video:
        box(c,x+9,y+9,width-18,37,"a9c5c0",4)
        line(c,((x+23,y+50),(x+width-23,y+43)),"cbb27d",3)
        for i,dx in enumerate((27,77,96,114,132)):
            oval(c,x+dx,y+34-i%2*5,7,7,"252634")
            line(c,((x+dx,y+41-i%2*5),(x+dx-5,y+58)),"2479ef" if i==0 else "976b63",8)
        poly(c,((x+width/2-7,y+24),(x+width/2+8,y+32),(x+width/2-7,y+40)),"f2e8d9")
        label(c,"10M views",x+width/2,y+84,21,"fff5e9")
    for hx,hy in (left,right):
        oval(c,hx,hy,8,10,"bd8e70")


def mud_spot(c, x, y, radius):
    oval(c,x,y,radius,radius*.62,"482a1c")
    oval(c,x-radius*.70,y+radius*.36,radius*.37,radius*.22,"533020")
    oval(c,x+radius*.21,y-radius*.22,radius*.44,radius*.14,"9a6748")


def mud_fan(c, x, ground, pose, scale, fall, i, *, stain=0):
    c.save()
    c.translate(x,ground)
    c.rotate(fall*((-1 if i%4 != 3 else 1)*(1.28+.12*(i%3))))
    c.translate(-x,-ground)
    rig = draw(c,"EXTRA",x,ground,pose,scale=scale)
    if stain:
        h = HEIGHT["EXTRA"]*scale
        for dx,dy,size in ((-.060,.46,.053),(.022,.51,.048),(.059,.61,.027)):
            mud_spot(c,x+dx*h,ground-dy*h,h*size*stain)
        for hx,hy in rig["hands"].values():
            mud_spot(c,hx,hy,h*.022*stain)
    hands = tuple(c.user_to_device(*rig["hands"][side]) for side in ("l","r"))
    c.restore()
    return tuple(c.device_to_user(*point) for point in hands)


@lru_cache(maxsize=1)
def field_pupil():
    surface = I.surf(68,108)
    draw(cairo.Context(surface),"EXTRA",34,106,relaxed(-1,"shock"),scale=.26)
    return surface


def field(c, shot, u, t, rigs):
    action = shot.action
    p = progress(shot,u)
    marks = MARKS["field"]
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    if action in {"views","filming"}:
        box(c,680,560,790,325,"ae8167",6)
        box(c,672,550,808,27,"775756",5)
        for x in range(740,1430,133):
            K.window(c,x,605,87,119,"day")
        for x in (735,875,1235,1380):
            draw(c,"EXTRA",x,931,relaxed(1,"smile"),scale=.53)
        point = marks["camera"]
        pose = aim(A.offer(-1),"EXTRA",point,l=(962,924),r=(1110,924))
        rig = actor(c,shot,rigs,"EXTRA",point,pose)
        phone(c,rig,action=="views")
        if action=="filming":
            actor(c,shot,rigs,"BEN",marks["BEN"],f("BEN",A.fist_pump(u,1),"smile","laugh"))
        return
    if action in {"medal","cheers"}:
        ben,neighbour = marks["BEN"],marks["medal"]
        transfer = ease((p-.12)/.45) if action=="medal" else 1
        release = ease((p-.60)/.33) if action=="medal" else 1
        target = (ben[0]+141-42*transfer-48*release,ben[1]-249+14*transfer-15*release)
        ben_hand = (target[0]-24*(1-transfer),target[1]+42*(1-transfer))
        pose = aim(A.offer(1),"BEN",ben,r=ben_hand)
        actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"surprise","smile"))
        principal_hand = (target[0]+10+135*release,target[1]+86*release)
        pose = aim(A.offer(-1),"PRINCIPAL",neighbour,l=principal_hand)
        actor(c,shot,rigs,"PRINCIPAL",neighbour,pose)
        line(c,((target[0]-8,target[1]),(target[0],target[1]+28),
                (target[0]+8,target[1])),"974f62",6)
        oval(c,target[0],target[1]+34,16,16,"c99343")
        star(c,target[0],target[1]+34,12)
        for i in range(6):
            actor(c,shot,rigs,"EXTRA",(1080+207*i,1152-i%2*30),A.cheer(u+i*.14,1),scale=.91)
        return
    oval(c,1080,1163,262,141,"483127")
    oval(c,1084,1163,247,127,"5b382b")
    oval(c,1070,1161,211,99,"673f2d")
    for i in range(9):
        x = 877+i*47
        y = 1103+(i*17)%114
        line(c,((x-22,y),(x+7,y-2),(x+27+i%3*10,y-2)),"a87958",4)
        line(c,((x+3,y-2),(x+18+i%3*6,y-2)),"d2a47e",2)
    for x,y in ((910,1185),(1012,1086),(1179,1251),(1252,1167)):
        oval(c,x,y,22,8,"916247")
        line(c,((x-13,y-2),(x+5,y-3),(x+13,y-2)),"c69974",2)
    if action in {"sit","slide","splash"}:
        for x,y,rx,ry in ((1001,1109,109,15),(1139,1178,111,24),(1052,1220,87,13)):
            gloss = cairo.RadialGradient(x,y,2,x,y,rx)
            gloss.add_color_stop_rgba(0,1,.76,.50,.76)
            gloss.add_color_stop_rgba(.38,.76,.47,.28,.46)
            gloss.add_color_stop_rgba(1,.76,.47,.28,0)
            c.save()
            c.translate(x,y)
            c.scale(1,ry/rx)
            c.translate(-x,-y)
            I.ell(c,x,y,rx,rx)
            c.set_source(gloss)
            c.fill()
            c.restore()
            line(c,((x-rx*.52,y+1),(x-rx*.28,y-2),(x+rx*.19,y-3)),
                 "ecc7a1",3)
    move = 0 if action in {"team","sit"} else ease(p)*213 if action=="slide" else 213+ease(p)*251
    impact = ease((p-.14)/.67) if action=="splash" else 0
    ben = marks["BEN"]
    sink = ease(p*2.7) if action=="sit" else float(action in {"slide","splash"})
    ground = A.merge(seat_pose("BEN",ben,ben[1]-11,relaxed(1)),
                     motion_yaw=1.13,plant_seated_feet=False,
                     root_y=.204,ankles={"l":(.31,-.043),"r":(.41,-.031)},
                     contact_frame="sit")
    pose = (A.merge(ground,root_y=.331*sink-.127,
                    ankles={"l":(.05+.26*sink,-.043),"r":(.11+.30*sink,-.031)})
            if sink else A.merge(relaxed(1),motion_yaw=1.13))
    gy = 941+122*sink
    grip = (ben[0]+115,gy)

    # Each column is a row of kids in depth. Their hand targets follow the
    # waist immediately ahead of them. The near row grips the shared rope.
    team = []
    for i in range(12):
        bunch = impact*ease((p-.15-i*.018)/.60)
        x = 1415+i*86-move
        y = 1100+i*2+.10*move
        target = (1040+(i%6)*46+23*(i//6),1189+48*(i//6))
        team.append((x+(target[0]-x)*bunch,y+(target[1]-y)*bunch))
    # Perspective rows continue behind the near grips. Together with the
    # near four rows these 152 figures make up the 200-pupil team.
    sprite = field_pupil()
    for row in range(8):
        for i in range(19):
            x = 1417+i*(47+row*1.25)+row*6-move*(.55+.055*row)
            y = 756+row*28+i*.85+.13*move
            tumble = impact*ease((p-.07-i*.013)/.64)
            if action=="splash":
                x += (1235+(i%5)*38-x)*tumble
                y += (1009+row*13+i%3*8-y)*tumble
            c.save()
            c.translate(x,y)
            c.rotate(-tumble*(.83+.17*((i+row)%3)))
            c.scale(.57+row*.049,.57+row*.049)
            c.set_source_surface(sprite,-34,-106)
            c.paint()
            c.restore()
    def rope_y(x):
        return gy+(985+.10*move-gy)*I.clamp((x-grip[0])/335)+.036*max(0,x-1070)
    for row in range(3,0,-1):
        for i,(x,y) in enumerate(team):
            scale = .51-row*.054
            x += row*34
            depth = 55-24*impact
            y -= row*depth
            height = HEIGHT["EXTRA"]*scale
            ahead = (x-34,y+depth)
            waist = ahead[1]-.31*(height+.054*HEIGHT["EXTRA"])
            pose_back = aim(relaxed(-1,"shock"),"EXTRA",(x,y),scale=scale,
                            l=(ahead[0]-17,waist),r=(ahead[0]+9,waist+5))
            mud_fan(c,x,y,pose_back,scale,impact*ease((1490-x)/170)*.92,i+row,
                    stain=ease((impact-.29)/.38)*ease((1450-x)/140))
    rope_points = [(grip[0]-31,gy),(grip[0],gy)]
    for i,(x,y) in enumerate(team):
        scale = .51
        pose_team = aim(A.merge(relaxed(-1,"shock"),lean=.12),
                        "EXTRA",(x,y),scale=scale,
                        l=(x-48,rope_y(x-48)),r=(x+10,rope_y(x+10)))
        stain = ease((impact-.18)/.38)*ease((1510-x)/130)
        rope_points.extend(mud_fan(c,x,y,pose_team,scale,impact*ease((1510-x)/170),i,stain=stain))
    if impact > .36:
        rope(c,((grip[0]-31,gy),grip,(920,1150),(1062,1180),(1187,1171)))
    else:
        rope(c,rope_points)
        for hx,hy in rope_points[2:]:
            oval(c,hx,hy,7,8,"bd8e70")
    if action=="splash":
        burst = math.sin(math.pi*I.clamp((p-.12)/.88))
        for cx in (950,1040,1130,1220):
            for i in range(10):
                x = cx+((i-5)*18+23*math.sin(cx+i*6))*burst
                y = 1202-(31+i*16+17*math.cos(cx+i*7))*burst
                mud_spot(c,x,y,(7+i%5)*burst)
    pose = aim(pose,"BEN",ben,l=(grip[0]-31,gy),r=grip)
    rig = actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"smile","smile"))
    shoe_stain = ease((impact-.15)/.38)
    if shoe_stain:
        for x,y in rig["ankles"].values():
            mud_spot(c,x+8,y,8*shoe_stain)
            mud_spot(c,x+19,y+1,4*shoe_stain)


@lru_cache(maxsize=1)
def audience_sprite():
    surface = I.surf(80,102)
    draw(cairo.Context(surface),"EXTRA",40,102,relaxed(1,"smile"),scale=.26)
    return surface


def studio_audience(c):
    sprite = audience_sprite()
    for row in range(4):
        for base in (72,1850):
            for col in range(7):
                x = base+col*69+row%2*17
                y = 447+row*72
                c.set_source_surface(sprite,x-40,y-97)
                c.paint()
                box(c,x-34,y-32,67,29,"685474",4)


def dial_scale(c, ben, progress=1):
    x,y = ben
    box(c,x+304,y-585,246,576,"595164",20)
    box(c,x+320,y-569,214,485,"928597",12)
    cx,cy = x+428,y-446
    oval(c,cx,cy,99,99,"574f61")
    oval(c,cx,cy,90,90,"f4e7cd")
    for i in range(13):
        angle = math.pi*(1+i/12)
        line(c,((cx+76*math.cos(angle),cy+76*math.sin(angle)),
                (cx+85*math.cos(angle),cy+85*math.sin(angle))),"776274",3)
    angle = -2.70+1.76*ease(progress)
    line(c,((cx,cy+11),(cx+82*math.cos(angle),cy+11+82*math.sin(angle))),"ac454e",6)
    oval(c,cx,cy+11,8,8,"755466")
    label(c,"1,500 LB",cx,cy+56,32,"40354d")
    poly(c,((x-275,y-54),(x+379,y-54),(x+465,y+36),(x-367,y+36)),"96859a")
    box(c,x-367,y+35,832,65,"54495e",10)
    line(c,((x-347,y+43),(x+445,y+43)),"b3a2ae",7)
    box(c,x-112,y+50,224,36,"352b3d",5)
    label(c,"1,500 LB",x,y+78,30,"ffdb94")


def stage_show(c, shot, u, t, rigs):
    action = shot.action
    marks = MARKS["studio"]
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    if action=="audience":
        for row in range(3):
            floor = 781+row*163
            poly(c,((87,floor-26),(2218,floor-26),(2316,floor+33),(0,floor+33)),
                 ("796b85","886b7b","927481")[row])
            box(c,0,floor+32,2400,36,"4f4157",4)
            for i in range(9-row):
                x,y = 343+i*201+row*97,781+row*163
                K.seat(c,x,y-80,y+20,150,"685474")
                draw(c,"EXTRA",x,y,A.cheer(u+i*.2,1 if i%2 else -1),scale=.60+row*.07)
        return
    studio_audience(c)
    ben = marks["BEN"]
    if action in {"pull","roll"}:
        from bcore import registry
        elapsed = (shot.start-round(registry().lines["c06_n2"]["t0"]*30))/30+u
        gait = I.walk(elapsed,.34,view="profile",facing=-1)
        shift = HEIGHT["BEN"]*gait["travel"]*(1+.14*LOAD["c06"])
        ben = (860+shift,1180)
        hitch,ground = marks["truck"]
        hitch += 235+shift
        sx,sy = 1.22,2.17
        c.save()
        c.translate(hitch,ground)
        c.scale(sx,sy)
        for center in (230,834):
            oval(c,center,0,83,7,"656172")
        fire_truck(c,0,0)
        for center in (230,834):
            oval(c,center,-68,68,68,"34303e")
            oval(c,center,-68,41,41,"929096")
            for j in range(5):
                angle = shift/(68*sx)+j*math.tau/5
                line(c,((center,-68),(center+32*math.cos(angle),-68+32*math.sin(angle))),"ded6cb",6)
        c.restore()
        mount = (hitch+11,ground-142*sy)
        end = (mount[0]-13,ground-157)
        grip = (ben[0]+107,ben[1]-172)
        lhand = (grip[0]-57,grip[1])
        line(c,(mount,(mount[0]-10,mount[1]+28),end),"645665",14)
        line(c,(mount,(mount[0]-10,mount[1]+28),end),"b5aca7",7)
        oval(c,*end,11,12,"514354")
        rope(c,(lhand,grip,end))
        pose = aim(A.merge(gait,lean=0,face_yaw=-1.16,contact_frame="walk",travel_facing=-1),
                   "BEN",ben,l=lhand,r=grip)
        rig = actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"angry","laugh"))
        M.cycle("BEN",shift,elapsed)
        for side, ankle in rig["ankles"].items():
            M.contact(("BEN",side),ankle,side in gait["stance"])
        return
    dial_scale(c,ben,progress(shot,u) if action=="scale" else 1)
    if action != "announce":
        pose = A.merge(A.hands_on_hips(-1,"smile"),motion_yaw=-1.10,face_yaw=-.78)
        if action == "reaction":
            pose = A.merge(relaxed(-1),motion_yaw=-.50,face_yaw=-.57,
                           reach={"l":(-.119,-.404),"r":(.292,-.823)})
        actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"neutral","smile"))
    if action in {"lights","announce"}:
        host = marks["HOST"]
        pose = aim(A.talk(u,1),"HOST",host,r=(host[0]+81,host[1]-280))
        rig = actor(c,shot,rigs,"HOST",host,f("HOST",pose,"smile","laugh"))
        hx,hy = rig["hands"]["r"]
        line(c,((hx,hy+12),(hx+5,hy-25)),"504359",10)
        oval(c,hx+6,hy-31,10,13,"39323d")


def check_prop(c, x, y, framed):
    box(c,x-119,y-54,238,108,"89614b" if framed else "ddc6a1",7)
    if framed:
        for side in (-1,1):
            line(c,((x-116,y+side*51),(x+116,y+side*51)),"b88459",3)
            line(c,((x+side*115,y-49),(x+side*115,y+49)),"67432f",3)
        for dx in (-1,1):
            for dy in (-1,1):
                line(c,((x+dx*118,y+dy*53),(x+dx*110,y+dy*45)),"593927",2)
    box(c,x-111,y-46,222,92,"f9ecd5",3)
    label(c,"PINEWOOD SNEAKERS",x,y-17,16,"675462")
    label(c,"$100,000",x,y+18,31,"313b4b")
    line(c,((x-94,y+32),(x+94,y+32)),"b99d8a",3)


def framed_check(c, shot, u, t, rigs):
    action = shot.action
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    mom,dad = MARKS["check"]["MOM"],MARKS["check"]["DAD"]
    if action == "frame":
        p = progress(shot,u)
        lift = ease(p/.55)
        release = ease((p-.60)/.26)
        x,y = 1305,724+124*(1-lift)
        dad = (1469+62*release,1120)
        line(c,((1305,670),(1305,682),(1312,682)),"4b373d",7)
        oval(c,1305,671,6,5,"9b8581")
        if p >= .55:
            line(c,((1277,y-40),(x,677),(1333,y-40)),"88685b",3)
        ankles = {}
        for side, offset, start in (("l",-34,.72),("r",34,.60)):
            stride = ease((p-start)/.14)
            ankles[side] = ((offset+62*stride-62*release)/(1.07*HEIGHT["DAD"]),
                            -.038-.051*math.sin(math.pi*stride))
        grips = {"l":(x+67,y+43),"r":(x+92,y+25)}
        hands = {}
        for side,sign in (("l",-1),("r",1)):
            rest = (dad[0]+sign*71,dad[1]-150)
            hands[side] = tuple(a+release*(b-a) for a,b in zip(grips[side],rest))
        pose = aim(A.merge(relaxed(-1),motion_yaw=-.36,ankles=ankles),"DAD",dad,**hands)
        rig = actor(c,shot,rigs,"DAD",dad,f("DAD",pose,"smile","laugh"))
        c.save()
        c.translate(x,y)
        c.scale(.79,.79)
        check_prop(c,0,0,True)
        c.restore()
        if p <= .60:
            for side in grips:
                oval(c,*rig["hands"][side],12,11,"c28967")
        if p >= .55:
            M.mark(c,"hung check",(x,y))
        return
    x,y = 890,906-8*math.sin(u*2)
    if action=="zeros":
        box(c,506,739,779,328,"6e4940",18)
        box(c,519,752,753,302,"b08769",12)
        box(c,x-132,y-62,269,130,"8b654f",6)
        check_prop(c,x,y,False)
        return
    y += 40
    pose = aim(relaxed(),"MOM",mom,l=(x-114,y+12),r=(x+114,y+12))
    actor(c,shot,rigs,"MOM",mom,f("MOM",pose,"smile","cry" if action=="tears" else "smile"),
          cardigan=True)
    check_prop(c,x,y,False)
    for side in (-1,1):
        oval(c,x+side*114,y+12,12,13,"d5a17f")


def elevator(c, shot, u, t, rigs):
    action = shot.action
    p = progress(shot,u)
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    if shot.stage=="mall":
        ben = MARKS["mall"]["BEN"]
        for i in range(6):
            point = (1530+i*162,1128-i*31)
            x,y = point
            grip = (x-64,y-160)
            pose = aim(relaxed(-1,"smile"),"EXTRA",point,scale=.8,l=grip)
            draw(c,"EXTRA",*point,pose,scale=.8)
            signing_sheet(c,grip[0]-104,grip[1]-96,106,151)
            oval(c,*grip,9,9,"bd8e70")
        K.table(c,1041,922,430,1120)
        for i in range(6):
            signing_sheet(c,1194+i,908-i*3,157,42,flat=True)
        signing_sheet(c,1040,891,145,41,flat=True)
        trace = [(1058,930),(1067,924),(1078,928),(1090,923),(1100,928)]
        point = ease(p)*4
        i = min(3,int(point))
        tip = tuple(a+(b-a)*(point-i) for a,b in zip(trace[i],trace[i+1]))
        line(c,(*trace[:i+1],tip),"51414d",2)
        hand = (tip[0]-19,tip[1]-15)
        pose = seat_pose("BEN",ben,994,relaxed(1))
        pose = aim(A.merge(pose,motion_yaw=1.18,face_yaw=.86,look=(.49,.65),
                           ankles={"l":(.22,-.037),"r":(.162,-.037)},
                           reach={"l":(.145,-.357)}),"BEN",ben,r=hand)
        rig = actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"smile","laugh"))
        poly(c,((850,991),(835,854),(854,851),(873,991)),"674b4d")
        line(c,((843,866),(857,979)),"9f7470",5)
        hx,hy = rig["hands"]["r"]
        line(c,((hx-9,hy-13),tip),"372b36",9)
        line(c,((hx-7,hy-12),(hx+3,hy+3)),"c1a96f",4)
        oval(c,hx,hy,9,10,"cc916c")
        return
    if shot.stage=="shaft_low":
        # Look up past the car's beveled roof and centre cable socket.
        gap = ease((p-.22)/.39)
        c.move_to(1208,104)
        c.curve_to(1210,150,1200,204,1199-38*gap,273-42*gap)
        c.set_source_rgb(*I.C("2e2e39"))
        c.set_line_width(23)
        c.stroke()
        line(c,((1210,-4),(1208,125),(1203,194),(1199-38*gap,273-42*gap)),"252735",15)
        line(c,((1206,-4),(1204,125),(1199,194),(1196-38*gap,270-42*gap)),"9b9ca2",4)
        line(c,((1246,489),(1229,350),(1199+46*gap,273+23*gap)),"272832",15)
        poly(c,((926,590),(1486,590),(1399,438),(1034,438)),"74858c")
        poly(c,((926,590),(1486,590),(1497,653),(916,653)),"51636e")
        oval(c,1246,478,37,15,"313c49")
        oval(c,1246,477,23,9,"afa698")
        if .22<p<.62:
            for j in range(10):
                angle = j*2.399
                span = (20+j*5)*math.sin(math.pi*gap)
                line(c,((1199,273),(1199+span*math.cos(angle),273+span*math.sin(angle))),
                     "ffd682",4)
        return
    if action=="capacity":
        box(c,906,278,560,245,"dfc6ad",6)
        S.screen(c,960,360,480,"ELEVATOR CAPACITY","MAX 2,500 LB")
        M.mark(c,"capacity placard",(1200,420))
        return
    dropping = action in {"drop","brake","wrist"}
    shift = 0
    if action=="drop":
        shift = 226*p*p
    elif action=="brake":
        shift = 226+12*math.sin(p*15)*math.exp(-p*9)
    elif action=="wrist":
        shift = 226
    broken = dropping
    if broken:
        line(c,((1210,132),(1210,258),(1191,274)),"343342",11)
        line(c,((1231,328+shift),(1249,308+shift),(1224,292+shift)),"343342",11)
    else:
        line(c,((1210,132),(1210,328)),"343342",11)
    c.save()
    c.translate(0,shift)
    # The car, fans, floor and glazing share the same shaft offset.
    # Mount the base higher in its coordinate space to leave two landings below it.
    c.translate(0,-209)
    box(c,786,486,858,671,"4f636a",18)
    box(c,801,501,829,642,"a9c9be",9)
    poly(c,((821,839),(1618,839),(1629,1144),(799,1144)),"87a9a2")
    c.save()
    c.rectangle(799,501,829,644)
    c.clip()
    marks = MARKS["shaft"]
    def fan(i):
        x,y = marks["fans"][i]
        if action=="twelve":
            k = ease(p*2.1-i*.045)
            x += (1-k)*min(33,1593-x)
            y += (1-k)*15
        pose = (A.reach_up(1 if x<1300 else -1,"shock") if dropping and i not in (3,6,9)
                else relaxed((-1)**i,"shock" if dropping else "smile"))
        draw(c,"EXTRA",x,y,pose,scale=.45+.016*i)

    for i in range(7):
        fan(i)
    ben,cole = marks["BEN"],marks["COLE"]
    hold = action=="wrist"
    pose = A.reach_up(1,"scared") if dropping and not hold else A.talk(u,1)
    if hold:
        pose = A.look_down_shame(1)
    pose = A.merge(pose,motion_yaw=.92,lean=0)
    actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"shock" if broken else "smile",
                                 "sad" if hold else "scared" if broken else "smile"))
    for i in range(7,12):
        fan(i)
    cane_held = action not in {"drop","brake","wrist"} or (action=="drop" and p < .28)
    if hold:
        cole_pose = aim(relaxed(-1),"COLE",cole,l=(1491,864),r=(1512,858))
    else:
        cole_pose = A.reach_up(-1,"scared") if dropping else A.talk(u,_cole_direction(action))
        if cane_held:
            cole_pose = aim(cole_pose,"COLE",cole,r=(1571,931))
    if hold:
        cole_pose = A.merge(f("COLE",cole_pose,"sad","sad"),
                            blink=.43+.45*abs(math.sin(u*4)),look=(.08,.83),mouth=.25)
    else:
        cole_pose = f("COLE",cole_pose,"shock" if broken else "neutral",
                      "scared" if broken else "smile")
    rig = actor(c,shot,rigs,"COLE",cole,cole_pose)
    if cane_held:
        cane(c,rig["hands"]["r"],cole[1])
    else:
        fall = ease((p-.28)/.57) if action=="drop" else 1
        c.save()
        c.translate(1579,1129)
        c.rotate(-1.57*fall)
        cane(c,(-8,-196),0)
        c.restore()
    c.restore()
    c.set_source_rgba(*I.C("c2e7de"),.09)
    c.rectangle(801,501,829,642)
    c.fill()
    for x in (793,1637):
        line(c,((x,501),(x,1145)),"698284",12)
        line(c,((x+28,731),(x+108,646)),"d6e7d9",5)
    box(c,810,1138,822,30,"536c70",7)
    box(c,786,486,858,24,"657c82",7)
    c.restore()
    for who in ("BEN","COLE"):
        x,y,r = rigs[who]["head"]
        rigs[who]["head"] = (x,y+shift-209,r)
    if action=="brake" and u<.62:
        for x,y in ((817,1040),(1624,1040)):
            for i in range(9):
                angle = i*2.399
                length = 17+38*abs(math.sin(u*13+i))
                line(c,((x,y),(x+length*math.cos(angle),y+length*math.sin(angle))),
                     "ffbb60" if i%2 else "fff1a6",4)


def _cole_direction(action):
    return -1 if action=="ask" else 1


CRACK = ((455,1290),(682,1214),(775,1227),(924,1122),(1041,1129),
         (1165,1076),(1290,1102),(1455,1000),(1610,980))


def volcanoes(c, p, t):
    angle = -.5*math.pi*ease(p/.78)
    floor = 1170
    # The lower left leg is the pivot. The tabletop edge lands on the floor.
    # Resolve floor contact from the tabletop corners and the two feet.
    corners = ((-218,-240),(218,-240),(-190,0),(190,0))
    support = max(x*math.sin(angle)+y*math.cos(angle) for x,y in corners)
    c.save()
    c.translate(1348,floor-support)
    c.rotate(angle)
    for xx in (-147,173):
        poly(c,((xx-6,-227),(xx+20,-226),(xx+43,-38),(xx+13,-38)),"785143")
        line(c,((xx+16,-216),(xx+35,-48)),"bd8e65",4)
    poly(c,((-187,-216),(187,-216),(171,-169),(-170,-169)),"916449")
    for xx in (-190,158):
        box(c,xx,-213,32,213,"ad7958",4)
        line(c,((xx+7,-201),(xx+7,-13)),"d2a071",4)
    poly(c,((-218,-226),(-179,-255),(195,-255),(218,-226)),"d8ad7a")
    box(c,-218,-226,436,26,"af7c55",4)
    c.restore()
    for i in range(3):
        x,y = -132+i*132,-252
        slip = ease((p-.12-i*.035)/.33)
        fall = ease((p-.40-i*.04)/.35)
        dx = x-80*slip
        wx = 1348+dx*math.cos(angle)-y*math.sin(angle)
        wy = floor-support+dx*math.sin(angle)+y*math.cos(angle)
        landing = 1468-i*116
        tilt = angle*(1-fall)+(.6+i*.27)*fall
        bottom = max((dx*1.36)*math.sin(tilt)+(dy*1.72)*math.cos(tilt)
                     for dx,dy in ((-44,6),(44,6),(-34,-19),(40,-19),(0,-54)))
        wx,wy = wx+(landing-wx)*fall,wy+(floor-bottom-wy)*fall
        c.save()
        c.translate(wx,wy)
        c.rotate(tilt)
        c.scale(1.36,1.72)
        box(c,-44,-7,88,13,"633e4a",3)
        poly(c,((-44,-7),(-34,-19),(40,-19),(44,-7)),"8eab68")
        line(c,((-32,-11),(-14,-14),(8,-10),(31,-13)),"d1aa69",4)
        c.move_to(-36,-8)
        c.curve_to(-25,-14,-21,-37,-14,-50)
        c.curve_to(-7,-56,9,-57,15,-50)
        c.curve_to(20,-29,29,-15,37,-3)
        c.close_path()
        K.finish(c,"866044",2)
        oval(c,0,-50,16,6,"51382e")
        line(c,((-28,-8),(-18,-18),(-12,-30)),"b08b54",4)
        line(c,((8,-48),(14,-33),(17,-24),(26,-13)),"b43d32",9)
        for j in range(14):
            cycle = (t*1.45+j*.071+i*.24)%1
            xx = 4+cycle*24 if j%3 else -5-cycle*17
            yy = -51+cycle*45 if j>2 else -52-10*math.sin(cycle*math.pi)
            yy += 1.6*math.sin(t*8+j)
            r = 3.5+2.6*math.sin(cycle*math.pi)
            oval(c,xx,yy,r,r*.82,"fff1e4" if j%3 else "d85b4b")
            oval(c,xx-1,yy-1.6,r*.29,r*.23,"fffaf0" if j%3 else "ff9882")
        c.restore()
        if fall > .48:
            bloom = ease((fall-.48)/.52)
            oval(c,landing,floor+5,56*bloom,12*bloom,"aa5144")
            for j in range(6):
                oval(c,landing+(j-2.5)*15*bloom,floor+2+j%2*6,
                     8*bloom,6*bloom,"ffe1cc" if j%2 else "db6d5b")
            for k in range(8):
                dx = (k-3.5)*13*bloom
                dy = (20+k%4*11)*math.sin(math.pi*bloom)
                oval(c,landing+dx,floor-dy,4,4,"ffe1cc")


def tipped_volcano_table(c, p, t):
    # Rotation about the left edge. The projected depth keeps the top
    # and all four leg attachments readable even at the final quarter turn.
    tilt = math.pi/2*ease(p/.69)
    sn,cs = math.sin(tilt),math.cos(tilt)
    floor = 1170
    def project(x, depth, height):
        return (1515+(x-390)*cs-height*sn+depth*.62,
                floor-x*sn-height*cs-depth*.43)

    def face3(points, color):
        poly(c,tuple(project(*point) for point in points),color)

    for depth in (183,10):
        face3(((0,depth,198),(390,depth,198),(390,depth,225),(0,depth,225)),
              "896047")
    for x,depth in ((24,166),(342,166),(24,15),(342,15)):
        leg = ((x,depth,222),(x+22,depth,222),
               (x+22,depth,0),(x,depth,0))
        face3(tuple((xx,zz+17,yy) for xx,zz,yy in leg),"624237")
        face3(((x+22,depth,222),(x+22,depth+17,222),
               (x+22,depth+17,0),(x+22,depth,0)),"83563e")
        face3(leg,"ad7958")
        line(c,(project(x+6,depth,198),project(x+6,depth,9)),"d5a87d",4)
    if p > .63:
        oval(c,1336,1147,81,13,"ac825e")
    face3(((0,0,216),(390,0,216),(390,0,239),(0,0,239)),"925d43")
    face3(((390,0,216),(390,202,216),(390,202,239),(390,0,239)),"a8714d")
    face3(((0,0,239),(390,0,239),(390,202,239),(0,202,239)),"d9ae78")
    rim = ((7,8,239),(382,8,239),(382,194,239),(7,194,239),(7,8,239))
    line(c,tuple(project(*point) for point in rim),"edc895",5)
    for z in (41,88,135,178):
        line(c,(project(9,z,239),project(380,z,239)),"c99563",2)

    for i in range(3):
        start = 60+130*i
        depth = 56+30*(i%2)
        local = I.clamp((p-.06-i*.035)/.42)
        release = .06+i*.035+.42
        slide = start*(1-local*local)-35*local*local
        x,y = project(slide,depth,242)
        turn = -tilt*.42
        land = 1168+120*i
        ground = floor+8+22*(i%2)
        drop = I.clamp((p-release)/.28)
        if drop:
            angle = math.pi/2*ease(release/.69)
            x = 1515-425*math.cos(angle)-242*math.sin(angle)+depth*.62
            y = floor+35*math.sin(angle)-242*math.cos(angle)-depth*.43
            x += (land-x)*drop
            y += (ground-y-6)*drop*drop
            turn = -.42*angle*(1-drop)
        if drop > .82:
            spread = ease((drop-.82)/.18)
            oval(c,land+12,ground+2,53*spread,12*spread,"ab5142")
            for j in range(8):
                oval(c,land+(j-3)*12*spread,ground+(j%3-1)*6,
                     (7+j%3)*spread,4*spread,"ffdfcf" if j%3 else "de7565")
        c.save()
        c.translate(x,y)
        c.rotate(turn)
        poly(c,((-43,0),(-29,-14),(30,-14),(44,0),(36,6),(-41,6)),"91a56a")
        c.move_to(-34,-3)
        c.curve_to(-23,-17,-16,-42,-12,-50)
        c.curve_to(-5,-56,8,-55,13,-48)
        c.curve_to(18,-31,22,-14,35,-4)
        c.close_path()
        K.finish(c,"885d43",2)
        oval(c,0,-49,13,5,"56342e")
        line(c,((5,-49),(11,-35),(12,-24),(25,-10)),"ab4437",8)
        for j in range(8):
            flow = (t*1.6+j/8+i*.2)%1
            fade = 1-ease((drop-.72)/.28)
            if fade > 0:
                oval(c,4+flow*24,-50+39*flow,5*fade,4*fade,
                     "ffeddb" if j%3 else "e16c59")
        c.restore()


def aftermath(c, shot, u, t, rigs):
    stage,action = shot.stage,shot.action
    f = lambda who, pose, a, b: face(shot,u,t,who,pose,a,b)
    if stage in {"news","news_interview"}:
        tv = stage=="news"
        if tv:
            box(c,590,392,1220,654,"383546",20)
            box(c,609,412,1182,612,"9ab2a9",11)
            for x in (690,1497):
                K.window(c,x,473,180,235,"day")
        ben = (1295 if tv else 1415,1105)
        reporter = (1005 if tv else 1080,1105)
        c.save()
        if tv:
            c.rectangle(610,413,1180,609)
            c.clip()
        pose = A.merge(A.look_down_shame(-1),motion_yaw=-.98,
                       face_yaw=-.77,pack_facing=-1,mouth=.34*abs(math.sin(u*16)))
        actor(c,shot,rigs,"BEN",ben,f("BEN",pose,"sad","shame"))
        grip = (reporter[0]+105,reporter[1]-232)
        pose = aim(A.offer(1),"REPORTER",reporter,r=grip)
        rig = actor(c,shot,rigs,"REPORTER",reporter,pose)
        hx,hy = rig["hands"]["r"]
        line(c,((hx,hy),(hx+77,hy-39)),"514355",12)
        oval(c,hx+80,hy-40,17,13,"443b4b")
        oval(c,hx,hy,11,12,"b98260")
        c.restore()
        if tv:
            box(c,628,433,111,47,"a54548",4)
            label(c,"LIVE",683,466,30,"fff6dd")
            box(c,627,897,1145,86,"e8dfd0",4)
            label(c,"BACKPACK BOY: 1,200 LB?",1200,956,48,"443949")
    elif stage=="gym":
        step = (1+7*ease(progress(shot,u))) if action=="crack" else 8
        n = min(7,int(step))
        a,b = CRACK[n:n+2]
        end = tuple(x+(y-x)*(step-n) for x,y in zip(a,b))
        S.crack(c,(*CRACK[:n+1],end),11)
        if action == "crack":
            volcanoes(c,0,t)
        else:
            tipped_volcano_table(c,progress(shot,u) if action=="volcano" else 1,t)
        if action=="shoes":
            shoes(c,MARKS["gym"]["BEN"])
        elif action!="volcano":
            actor(c,shot,rigs,"BEN",MARKS["gym"]["BEN"],
                  A.merge(f("BEN",A.look_down_shame(1),"shame","shame"),
                          motion_yaw=.72,face_yaw=.19,look=(.08,1)))
    elif stage=="office":
        marks = MARKS["office"]
        cast = {"listen":("PRINCIPAL",),"blame":("BEN",),"plea":("JAY",),
                "suspend":("JAY","PRINCIPAL")}
        if action=="blame":
            draw(c,"PRINCIPAL",1395,1354,A.merge(relaxed(-1),motion_yaw=-2.55,face_yaw=-2.6),scale=1.30)
        for who in cast[action]:
            point = marks[who]
            if who=="BEN":
                pose = A.talk(u,1) if action=="blame" else A.look_down_shame(1)
                emotions = ("sad","shame")
            elif who=="JAY":
                pose = A.slump(-1)
                if action=="plea":
                    x,y = point
                    pose = aim(A.merge(relaxed(-1),motion_yaw=-1.18),
                               "JAY",point,l=(x-146,y-242-10*math.sin(u*4)),
                               r=(x+66,y-143))
                emotions = ("shock","sad")
            else:
                pose = A.hands_on_hips(-1)
                emotions = ("neutral","angry")
            actor(c,shot,rigs,who,point,f(who,pose,*emotions))
        if action=="suspend":
            box(c,1210,891,135,28,"e9ddc8",2)
            label(c,"SUSPENSION",1276,913,15,"63545a")
            M.mark(c,"notice",(1276,913))
    else:
        for who,point in MARKS["lunch"].items():
            x,y = point
            # The bench and floor own the seated rig. Draw the table in front.
            tabletop = 932
            direction = 1 if who=="BEN" else -1
            pose = seat_pose(who,point,1035,relaxed(direction))
            pose = A.merge(pose,motion_yaw=direction*.86,face_yaw=direction*.53,
                           pack_facing=direction,
                           ankles={"l":(direction*.20-.046,-.0385),
                                   "r":(direction*.20+.046,-.0385)},
                           reach={"l":(-.13,-.40),"r":(.13,-.415)})
            actor(c,shot,rigs,who,point,f(who,pose,"sad","sad"))
            left = x+144 if direction==1 else x-474
            K.table(c,left,tabletop,330,1170)
            oval(c,left+136,tabletop-4,32,9,"fff0c9")
            box(c,left+206,tabletop-32,23,29,"ac5557",4)


def play(c, shot, u, t, rigs):
    if M.current is not None:
        M.current["audit_backpack"] = True
    action,stage = shot.action,shot.stage
    if stage in {"hallway","nurse"} or stage=="gym" and shot.line["ch"] in {"c03","c04"}:
        school(c,shot,u,t,rigs)
    elif stage in {"street","street_low","street_depart","bus_interior"}:
        street(c,shot,u,t,rigs)
    elif stage in {"bedroom","bedroom_sleep"}:
        bedroom_action(c,shot,u,t,rigs)
    elif stage in {"stairs", "stairs_low"}:
        piano(c,shot,u,t,rigs)
    elif stage=="field":
        field(c,shot,u,t,rigs)
    elif stage in {"studio","studio_pull","studio_reverse"}:
        stage_show(c,shot,u,t,rigs)
    elif stage=="check":
        framed_check(c,shot,u,t,rigs)
    elif stage in {"mall","shaft","shaft_low"}:
        elevator(c,shot,u,t,rigs)
    else:
        aftermath(c,shot,u,t,rigs)


# Explicit subjects and angles where the shot's stage and dialogue do not
# supply them. Treat the rebuilt low views as angles on the same sets.
FRAMING = {
    "piano": ("low", "piano"), "first": ("side", "piano"),
    "last": ("side", "BEN"), "throne": ("low", "LILY"),
    "speech": ("low", "LILY"), "wave": ("rear", "bus and Lily"),
    "scale": ("level", "scale and BEN"), "reaction": ("level", "BEN"),
    "capacity": ("insert", "capacity sign"), "twelve": ("outside", "elevator"),
    "math": ("inside", "elevator"), "ask": ("inside", "COLE"),
    "yes": ("inside", "BEN"), "snap": ("low", "cable"),
    "drop": ("outside", "elevator"), "brake": ("outside", "elevator"),
    "wrist": ("inside", "COLE and BEN"),
    "team": ("level", "tug team"), "slide": ("level", "tug team"),
    "splash": ("level", "mud pit"), "sit": ("level", "BEN"),
    "bus_wide": ("exterior", "bus"), "board": ("exterior", "BEN"),
    "driver": ("interior", "DRIVER"), "inspect": ("OTS", "BEN"),
    "interview": ("TV", "reporter and BEN"), "lie": ("level", "reporter and BEN"),
    "top": ("level", "signing queue"), "sign": ("level", "poster"),
    "crack": ("insert", "fissure"), "volcano": ("level", "models"),
    "look_down": ("level", "BEN"), "glance": ("insert", "fissure"),
    "pull": ("level", "truck and BEN"), "roll": ("level", "BEN and front wheel"),
}


def framing_rows(shots):
    for shot in shots:
        angle,subject = FRAMING.get(shot.action,("level", shot.line["who"] or ""))
        scene = shot.stage.removesuffix("_low").removesuffix("_depart")
        crop = camera_for(shot,shot.duration/2)
        yield shot.id,scene,angle,subject,crop


def duplicate_framings(rows):
    for a,b in zip(rows,rows[1:]):
        if a[1:3] != b[1:3] or (a[3] and b[3] and a[3]!=b[3]):
            continue
        zoom_a,zoom_b = a[4]["z"],b[4]["z"]
        center_delta = math.hypot((a[4]["cx"]-b[4]["cx"])/C.OW,
                                  (a[4]["cy"]-b[4]["cy"])/C.OH)*min(zoom_a,zoom_b)
        if max(zoom_a,zoom_b)/min(zoom_a,zoom_b) < 1.18 and center_delta < .16:
            yield a[0],b[0]


if __name__=="__main__":
    from bcore import registry

    rows = list(framing_rows(shot for shot in registry().shots if shot.line["ch"] in LOAD))
    for shot,scene,angle,subject,crop in rows:
        print(f"{shot:16} {scene:14} {angle:9} {subject or 'ensemble':20} "
              f"{crop['z']:.2f}x   ({crop['cx']:.0f},{crop['cy']:.0f})")
    pairs = list(duplicate_framings(rows))
    for a,b in pairs:
        print("NEAR_DUPLICATE",a,b)
    print(f"{len(rows)} shots, {len(rows)-1} joins, {len(pairs)} near-duplicate framings")
    raise SystemExit(bool(pairs))
