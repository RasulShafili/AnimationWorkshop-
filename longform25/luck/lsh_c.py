"""Birthday isolation, the city fair rescue, and the kitchen reprise."""
import math

import cairo

from lcast import A, CAST, HEIGHT, I, K, clover, coin, draw
import camera as CM
import lsets as S
import storyboard as B
from lsh_a import beat, bean, grip, hook, move as hook_move, smooth
from lsh_b import actor, car, extra, hand, walking
from sets_kit import box, halo, label, line, oval, poly

F = S.F
PIN = S.wheel_point(-math.pi/2)
GAP = 1.5 * S.CABIN_HEIGHT
TIP = B.ladder_tip(PIN, GAP)
CALLBACK = {"truck", "piano", "bolt"}
FAIR_CLOSE = {"cabin_cry", "catch", "swing_down", "climb"}
MARKS = {
    "hall_lily": (1100, F),
    "fair_ben": (872, 1244), "fair_jay": (1160, 1244),
    "kitchen_dad": (850,F), "kitchen_ben": (1080,F),
    "kitchen_lily": (1450,F), "kitchen_mom": (1715,F), "kitchen_jay": (1940,F),
}


def register(r):
    landscape = {"arrival","stop","crack","at_top","scream","count","short",
                 "flight","swing_down","climb","cheer","catch","cabin_cry","tails"}
    def cut(lid, stage, rows, *cues):
        beats = [beat(stage,x,y,z,a,"wide" if z < 1.5 or a in landscape else "medium",bool(talk))
                 for a,x,y,z,*talk in rows]
        if len(rows) == 1 and not cues:
            r.cut(lid, beats, cues=())
        else:
            r.cut(lid, beats, min_seconds=.70 if lid in {"c10_n2","c11_n1"} else 1.0 if len(rows)>3 else 1.5,
                  cues=[(cue,(i+1)/len(rows)) for i,cue in enumerate(cues)])

    cut("c10_n1","garage",[("birthday",1145,815,1.04),("lock",1220,835,1.65)],"you lock")
    cut("c10_n2","break_room",[("vase",1030,878,1.8),("television",1320,801,1.72),
        ("step",1660,932,1.84),("sing",1270,833,1.44),("closed",1220,904,1.7)],
        "the tv","the stairs","through the door","you don't")
    cut("c10_n2b","garage",[("book",1621,951,4.9),("graph",1635,941,13.0)],"your line")
    cut("c10_n3","garage",[("candle",1480,898,2.04),("slide",1220,1087,3.85),
        ("tape",1197,1111,5.9)],"then something","the big leaf")
    cut("c10_lily1","hall",[("lily_door",1100,877,2.03,True)])

    cut("c11_n1","street",[("billion",1480,869,2.19),("truck",1040,822,1.02),
        ("piano",1655,536,1.49),("bolt",1550,770,1.29)],
        "that's the morning","the piano","lightning")
    cut("c11_n2","street",[("strikes",1470,777,1.15),("strikes_near",1543,821,1.43)],"today")
    cut("c11_n3","fair",[("arrival",1200,683,.85),("at_top",1455,182,4.6)],
        "lily begged")
    cut("c11_n4","fair",[("edge",1010,1045,1.68),("drain",1160,690,.91)],"but your luck")
    cut("c11_n5","fair",[("stop",2070,690,1.77),("crack",1440,246,3.25)],"and the ferris")
    cut("c11_lily1","fair",[("cabin_cry",1415,188,10.2,True)])
    global FAIR_CLOCK
    snap_line = r.lines["c11_n10"]
    FAIR_CLOCK = round(next((start for start,_,word in snap_line["words"]
                            if word.casefold().strip(".,!?")=="snaps"),
                            snap_line["t0"]+4.16)*30)
    cut("c11_n6","fair",[("tilt",1320,690,.94),("scream",632,1020,2.08),
        ("count",810,1020,4.1),("short",1480,239,4.85)],"ten thousand","the news","the firefighters")
    cut("c11_n7","fair",[("in_hand",982,1028,3.54),("decision",916,979,3.85)],"and finally")
    cut("c11_ben1","fair",[("give",906,982,3.9,True)])
    cut("c11_n8","fair",[("power",991,1021,3.4),("cold",976,1038,4.45)],"your hands")
    cut("c11_n9","fair",[("handoff_throw",1060,1008,2.12)])
    cut("c11_jay1","fair",[("call",1170,935,2.9,True)])
    cut("c11_n10","fair",[("flight",1152,880,2.05),("catch",1414,192,9.2),
        ("swing_down",1490,245,5.65)],"it lands","and the car")
    cut("c11_n11","fair",[("climb",1480,309,5.9),("cheer",680,1038,2.0),
        ("cry",908,985,4.3)],"ten thousand","you're crying")

    cut("c12_n1","kitchen",[("toast",1080,950,1.87),("butter_down",1028,1093,3.8),
        ("grin",1085,855,2.9)],"your toast","you've never")
    cut("c12_n2","recovery",[("cast_off",1180,893,1.8),("sorry",1360,879,1.7),
        ("books",1250,905,1.77)],"you apologize","he makes")
    cut("c12_n3","vance_office",[("empty",1220,840,1.24),("police",1300,859,1.4),
        ("refund",1210,892,1.85)],"the police","the families")
    cut("c12_n4","workshop",[("dad_job",1290,848,1.52),("framed",1199,770,1.61)],"and the paper")
    cut("c12_n5","kitchen",[("candles",1280,880,1.53),("all",1350,843,1.04)],"this time")
    cut("c13_mom1","kitchen",[("mom_cake",1610,831,1.77,True)])
    cut("c13_n1","kitchen",[("flip",1130,899,2.12),("tails",1171,870,3.15),
        ("laugh",1390,875,1.58)],"tails","you laugh")
    cut("c13_jay1","kitchen",[("fifty",1840,829,2.3,True)])
    cut("c13_n2","kitchen",[("lily_flips",1472,920,2.9),("knowing",1453,851,4.0)],
        "she looks")
    cut("c13_n3","kitchen",[("last_smile",1453,851,4.0)])


def effective_stage(shot):
    return {"sing":"garage","closed":"garage","books":"school_hall",
            "police":"vance_entry","refund":"draw_room","framed":"lily_room",
            **{a:"fair_sky" for a in FAIR_CLOSE}}.get(shot.action,"fair_base" if shot.stage=="fair" else shot.stage)


def break_room(c):
    K.room(c,"817387","63566c")
    K.window(c,858,544,311,250,"night")
    K.table(c,1035,917,222,1120)
    K.cabinet(c,1162,885,320,1115,"8d6d70",3)
    for j in range(6):
        x=1530+j*69
        y=1095-j*71
        box(c,x,y,79,1120-y,"716075",2)
        box(c,x-5,y-6,83,13,"a08586",2)
    line(c,((1485,846),(1944,432)),"ad9090",12)
    for j in range(6):
        x=1536+j*73
        line(c,((x,927-j*74),(x,1080-j*72)),"a88a91",7)


def vance_entry(c):
    K.pavement(c,"day")
    box(c,710,437,1180,631,"d1bca8",7)
    for y in range(480,1040,46):
        line(c,((714,y),(1888,y)),"b8a59c",3)
    for x in (825,1555):
        K.window(c,x,576,220,242,"day")
    K.door(c,1270,1069,"75697a")
    box(c,1226,678,92,30,"aaa7a2",4)
    label(c,"214",1272,699,21,"4c4657")
    box(c,1130,1069,265,27,"c4ab99",5)


def workshop(c):
    K.room(c,"d5c3a6","a98c72")
    K.window(c,910,483,419,295,"day")
    K.table(c,1376,956,470,1124,"a48768")
    K.cabinet(c,1805,711,280,1119,"a47e64",3)
    box(c,1430,524,367,243,"af987a",9)
    for x in range(1448,1790,25):
        for y in range(546,757,23):
            oval(c,x,y,2,2,"806a5c")
    for x,y in ((1487,608),(1577,585),(1716,611)):
        line(c,((x,y),(x+13,y+99)),"69565c",8)
        line(c,((x-13,y-7),(x,y),(x+14,y-10)),"716b70",7)
    for j in range(5):
        box(c,1804+j*10,1089-j*14,230,12,("bb9470","e2bd8c")[j%2],2)
    label(c,"WORKSHOP",1620,477,25,"665367")


def office(c):
    K.room(c,"b7adab","958788")
    K.window(c,907,489,455,334,"day")
    for i,h in enumerate((60,108,86,154,102,67,123,88,62)):
        x=914+49*i
        box(c,x,813-h,34,h,"858b9e",2)
        for y in range(825-h,804,14):
            line(c,((x+6,y),(x+26,y)),"aeb5bd",2)
    K.table(c,935,943,374,1116,"8e7476")
    c.save()
    c.translate(1056,1066)
    c.rotate(-1.18)
    box(c,-42,-18,121,28,"4c4958",7)
    box(c,-53,-117,25,114,"716571",7)
    line(c,((32,0),(32,57),(3,66),(64,66)),"4c4958",9)
    c.restore()
    for x,y,w in ((1170,1045,115),(1266,1090,101),(1249,1009,78)):
        box(c,x,y,w,49,"b48b6d",3)
        line(c,((x+w*.55,y),(x+w*.55,y+18)),"e0c2a2",8)
    for x,y in ((901,1102),(977,1131),(1119,1123),(1204,1150),(1316,1142)):
        poly(c,((x,y),(x+34,y-7),(x+54,y+9),(x+17,y+17)),"eee4d5")
    for x in (810,1352,1553):
        box(c,x,498,12,608,"646879",2)
    line(c,((811,498),(1567,498)),"646879",13)
    line(c,((818,791),(1347,563)),"c5c6cc",3)
    line(c,((1371,752),(1548,660)),"c5c6cc",3)
    box(c,1381,616,151,42,"434858",5)
    label(c,"VANCE",1457,644,25,"fff0cf")
    box(c,1526,878,18,42,"646879",3)
    poly(c,((1359,825),(1559,878),(1559,906),(1359,853)),"e7bd5f")
    c.save()
    c.translate(1458,865)
    c.rotate(.26)
    label(c,"POLICE LINE",0,4,18,"4c3a35")
    c.restore()



SETS = {"break_room":break_room,"recovery":None,"vance_office":office,
        "workshop":workshop,"vance_entry":vance_entry,"fair_sky":S.fair_sky,"fair_base":lambda c:S.fair(c,False)}


def bake(stage):
    if stage=="recovery":
        from lsh_b import bake as bake_b
        return bake_b("clinic")
    if stage not in SETS:
        return S.bake(stage)
    surface=I.surf(S.W,S.H)
    SETS[stage](cairo.Context(surface))
    return I.to_pil(surface).convert("RGB")


def ben(c,shot,rigs,u,where,pose,mood,scale=1):
    return actor(c,shot,rigs,"BEN",where,pose,u,mood,scale)


def garage_book(c,p):
    poly(c,((1572,927),(1817,927),(1838,958),(1548,958)),"b79a86")
    c.save()
    c.translate(1621,943)
    c.scale(.51,.31)
    oval(c,2,3,114,47,"947364")
    c.transform(cairo.Matrix(1,0,-.36,.63,0,0))
    box(c,-110,-68,220,136,"6e5957",6)
    box(c,-106,-70,104,133,"e7d7b3",4)
    box(c,1,-70,103,133,"f4e1b9",4)
    label(c,"JAY'S COIN LOG",-53,-48,10,"695663")
    label(c,"BEN'S LUCK",56,-51,11,"655263")
    for n in range(7):
        y=-35+n*13
        line(c,((-94,y),(-12,y)),"b3a19a",1)
        line(c,((15,y),(92,y)),"c4b09e",1)
    line(c,((16,45),(47,41),(69,20),(79,-13),(85,-70),(87,-82-10*p)),"795574",3.5)
    c.restore()


def birthday_alone(c,shot,u,p,rigs):
    a=shot.action
    if a=="lily_door":
        actor(c,shot,rigs,"LILY",MARKS["hall_lily"],A.talk(u,1,.35),u,"sad")
        return
    if a in {"vase","television","step"}:
        x,y={"vase":(1035,916),"television":(1315,882),"step":(1671,953)}[a]
        bx=x-160+92*smooth(p)
        ben(c,shot,rigs,u,(bx,1120),walking(u) if p<.47 else A.recoil(1),"scared")
        k=smooth((p-.36)/.38)
        if a=="vase" and k==0:
            oval(c,x,y-36,24,37,"9a8fa4")
            box(c,x-13,y-78,27,29,"9a8fa4",4)
            oval(c,x,y-77,14,4,"6b637c")
            line(c,((x-11,y-49),(x-14,y-33),(x-11,y-25)),"d3bac5",3)
        elif a=="television":
            S.board_screen(c,x-116,y-118,232,108,"","")
            if k:
                line(c,((x-67,y-119),(x+11,y-65),(x-9,y-45),(x+92,y-10)),"dcb5c1",3)
                line(c,((x+11,y-65),(x+54,y-104),(x+76,y-104)),"c3a3ab",2)
        elif a=="step" and k:
            poly(c,((x-48,y-10),(x+13,y-10),(x+35,y+2),(x-52,y+7)),"453b50")
            line(c,((x-42,y+4),(x+24,y+14+34*k)),"ba9381",10)
        if k and a!="television":
            for j in range(11):
                dx=math.sin(j*7)*k*83
                yy=y+(112 if a=="vase" else 75)*k-22*math.sin(k*math.pi)
                poly(c,((x+dx,yy),(x+dx+10,yy+6),(x+dx-4,yy+8)),
                     ("b19ba9","80697d","ae897c")[j%3])
        return

    if a in {"sing","closed","lock","birthday","candle"}:
        car(c,481,1133,.80,"71677b")
        S.garage_stool(c)
        lit=a!="candle" or p<.52
        if lit:
            halo(c,1578,864,154,135,"ffd18b",.53)
        S.cupcake(c,1578,S.GARAGE_BENCH,.87,lit=lit)
        if a in {"birthday","candle"}:
            x,y=S.GARAGE_SEAT
            blow=math.sin(math.pi*I.clamp((p-.20)/.62)) if a=="candle" else 0
            pose=K.seated_pose((x,y),F,HEIGHT["BEN"],
                 hand(bean(0,look=(.66,.50),lean=.20*blow,head_x=.055*blow),
                      l=(-.18,-.39),r=(.20,-.37)))
            ben(c,shot,rigs,u,(x,F),A.merge(pose,plant_seated_feet=True),"sad")
            if a=="candle" and .37<p<.59:
                for j in range(3):
                    xx=1531+(p-.37)*155+j*7
                    yy=860+j*5
                    line(c,((xx,yy),(xx+6,yy-1),(xx+12,yy-4)),"e3cbb6",1.4)
            if a=="candle" and p>.52:
                for j in range(3):
                    oval(c,1579+10*p+3*math.sin(u*8+j),860-j*10-21*p,4+j,6,"aca0ac")
        else:
            x=1370 if a=="lock" else 1480
            reach=A.to_reach(x,F,HEIGHT["BEN"],(1298,801+49*(1-math.sin(math.pi*p))))
            pose=hand(bean(-1,look=(-.74,-.28)),l=reach) if a=="lock" else A.hug_self(u,-1)
            ben(c,shot,rigs,u,(x,F),pose,"sad")
        if a=="sing":
            for i,(x,w) in enumerate(((1102,13),(1145,24),(1202,15),(1265,22))):
                dx=5*math.sin(u*3+i)
                poly(c,((x-w,1097),(x+w,1097),(x+w*2+dx,1127),
                        (x-w*1.8+dx,1127)),"75636a")
        return
    if a in {"book","graph"}:
        garage_book(c,p if a=="graph" else 1)
    else:
        x=1201-25*smooth(p) if a=="slide" else 1176
        y=1086+36*smooth(p) if a=="slide" else 1122
        c.save()
        c.rectangle(1030,1098,383,150)
        c.clip()
        c.translate(x,y)
        c.scale(1,.42)
        clover(c,0,0,.76,True)
        c.restore()


def fair_path(p):
    return (1217+(PIN[0]-1244)*p-105*math.sin(math.pi*p),
            953+(PIN[1]-915)*p)


def storm(c,u,x,y,strength=1):
    seed=int(u*13)
    for j in range(3):
        dx=math.sin(seed*3.2+j*5.1)*75*strength
        x0=x-115+j*108
        S.lightning(c,((x0,y-320),(x0+dx,y-225),(x0+dx-42,y-174),
                       (x+dx+62-j*55,y-82),(x+j*10,y)),5*strength)
    halo(c,x,y,135*strength,90*strength,"e8b3a2",.43)


def lily_passenger(c,a,p,rigs):
    h=S.CABIN_HEIGHT*.45
    if a=="cabin_cry":
        from lcore import speaking
        shot,u=rigs.pop("lily_voice")
        pose=hand(bean(0,emo="scared",look=(-.7,.4),
                        mouth=speaking(shot,shot.start/30+u)),
                  l=(-.25,-.53),r=(.25,-.53))
        rig=draw(c,"LILY",0,68,pose,scale=h/HEIGHT["LILY"])
        x,y,r=rig["head"]
        rigs["lily_head_device"]=(c.user_to_device(x,y),c.user_to_device(x+r,y))
    elif a=="catch":
        k=smooth(p*2)
        pose=hand(bean(-1,emo="scared"),l=(-.25+.07*k,-1+.27*k),r=(.23,-.58))
        rig=draw(c,"LILY",0,68,pose,scale=h/HEIGHT["LILY"])
        x,y=rig["hands"]["l"]
        B.paper_clover(c,x-21*(1-k),y+18*(1-k),.13,True)
    elif a=="swing_down":
        pose=hand(bean(0,emo="scared"),l=(-.20,-.67),r=(.25,-.57))
        rig=draw(c,"LILY",0,68,pose,scale=h/HEIGHT["LILY"])
        B.paper_clover(c,*rig["hands"]["l"],.10,True)
    elif a!="climb" or p<.12:
        return B.lily_at_rail(c)


def moving_cabin(c,a,p):
    park=smooth(p) if a=="swing_down" else float(a=="climb")
    tx,ty=TIP
    drop_x=tx-6
    drop_y=ty-S.CABIN_HEIGHT
    x=PIN[0]+(drop_x-PIN[0])*park-25*math.sin(math.pi*park)
    y=PIN[1]+(drop_y-PIN[1])*park
    tilt=S.LILY_CABIN_TILT*(1-park)+.19*math.sin(p*math.tau)*float(a=="crack" or a=="at_top")
    if a=="swing_down":
        tilt-=.18*math.sin(math.pi*park)
    if a=="swing_down":
        line(c,((PIN[0]+2,PIN[1]+1),(x-12*math.sin(math.pi*park),y-24*park),(x,y)),"ad8d97",3.4)
    return x,y,tilt


def rain(c,u,close=False):
    for j in range(99 if close else 186):
        x,y=(j*263-u*165)%2400,(j*97+u*550)%1350
        line(c,((x,y),(x-6,y+14)) if close else ((x,y),(x-12,y+29)),
             "b3a3b9",.75 if close else 1.2)


def fair(c,shot,u,p,rigs):
    a=shot.action
    if a in CALLBACK:
        return hook(c,shot,u,p,rigs)
    if a=="billion":
        ben(c,shot,rigs,u,S.MARKS["street"]["ben"],A.hug_self(u,0),"scared")
        return
    if a in {"strikes","strikes_near"}:
        K.streetlamp(c,1570,1159)
        ben(c,shot,rigs,u,S.MARKS["street"]["ben"],A.recoil(1),"scared")
        for j,(x,y) in enumerate(((1200,720),(1570,822),(1820,687))):
            if (u*1.6+j*.33)%1<.26:
                storm(c,u+j,x,y,.8)
        return
    close=a in FAIR_CLOSE
    if a in {"tilt","drain"}:
        halo(c,*S.WHEEL_HUB,390,425,"8d5d86",.31+.16*p)
    c.save()
    # The bearings turn while the support towers stay planted.
    hx,hy=S.WHEEL_HUB
    straighten=-S.WHEEL_TILT*(1-smooth(p)) if a=="tilt" else 0
    c.translate(hx,hy)
    c.rotate(straighten)
    c.translate(-hx,-hy)
    S.fair_rim(c)
    for j in range(1,16):
        pin=S.wheel_point(j*math.tau/16-math.pi/2)
        S.wheel_cabin(c,pin,{2:.20,13:-.19}.get(j,0),low_angle=close)
    x,y,tilt=moving_cabin(c,a,p)
    _, top, _, bottom = c.clip_extents()
    if a=="cabin_cry":
        rigs["lily_voice"]=(shot,u)
    passenger=(lambda ctx:lily_passenger(ctx,a,p,rigs)) if a!="flight" and top-66<y<bottom+10 else None
    S.wheel_cabin(c,(x,y),tilt,passenger,low_angle=close)
    c.restore()
    if "lily_head_device" in rigs:
        point,radius_point=rigs.pop("lily_head_device")
        hx,hy=c.device_to_user(*point)
        rx,ry=c.device_to_user(*radius_point)
        rigs["LILY"]={"head":(hx,hy,math.hypot(rx-hx,ry-hy))}
    if a in {"crack","tilt","short","cabin_cry"} or a=="catch" and p>.58:
        B.wheel_fault(c,PIN)
        if (u*1.3)%1<.36:
            storm(c,u,*PIN,.64)
    if not close:
        S.fair_access_road(c)
        S.truck(c,800,S.WHEEL_GROUND,.17,"news")
        S.truck(c,B.TRUCK_X,B.TRUCK_Y,B.TRUCK_SCALE,"rescue")
        remaining=max(0,math.ceil((FAIR_CLOCK-shot.start-u*30)/30))
        S.board_screen(c,683,1058,82,42,"LIVE",f"00:{remaining:02d}","ffb49f")
    S.rescue_ladder(c,*B.LADDER_BASE,*TIP,rung_step=17 if close else 36,
                    from_tip=close,rail_half=9 if close else 16,weight=.65 if close else 1)
    if close or a=="short":
        tx,ty=TIP
        pose=hand(bean(0,emo="scared",look=(-.4,-.8)),l=(-.23,-.47),r=(.16,-.49))
        draw(c,"FIREFIGHTER",tx+20 if a=="climb" else tx+11,ty+125 if a=="climb" else ty+27,pose,scale=.125)
        if a=="climb" and p>=.12:
            k=smooth((p-.12)/.88)
            h=S.CABIN_HEIGHT*.45
            step=(u*3.1)%1
            pose=hand(bean(0,emo="scared"),l=(-.20,-.61),r=(.20,-.51))
            pose=A.merge(pose,ankles={"l":(-.12,-.1*math.sin(math.pi*step)),
                                     "r":(.13,-.1*math.sin(math.pi*((step+.5)%1)))})
            draw(c,"LILY",tx+2+12*k,ty+11+76*k,pose,scale=h/HEIGHT["LILY"])

    if a=="stop":
        for j in range(7):
            xx=2052+j*43
            oval(c,xx,634,7,7,"4c4155" if p>.43 else "efbf82")
            if .35<p<.66:
                B.wheel_fault(c,(xx,553+11*math.sin(j+u*12)))
        coast=1-(1-min(1,p/.55))**3
        for j in range(4):
            phase=j*.87+coast*2.4
            xx=2056+j*91+13*math.sin(phase)
            yy=775+16*math.sin(phase)
            line(c,((xx,650),(xx,yy+14)),"ad909e",6)
            oval(c,xx,yy,23,13,"bc8893")
            oval(c,xx+18,yy-12,10,13,"cf9aa0")
    if a=="catch":
        k=smooth((p-.55)/.25)
        if k:
            bx=PIN[0]+20+19*k
            by=PIN[1]+71+88*k
            line(c,((bx-7,by-6),(bx+8,by+5)),"ac8f97",3.6)
    if a in {"scream","cheer"}:
        for j in range(6):
            xx=208+j*126
            extra(c,xx,1096,44+(j%2)*5,
                  A.merge(A.cheer(u+j*.19,0) if a=="cheer" else A.hands_on_head(u,0),
                          emo="happy" if a=="cheer" else "scared"),
                  ("80746d","9c8479","757078")[j%3],hair=("cap","bun","short")[j%3])
        line(c,((195,1088),(873,1088)),"c19a9d",6)

    foreground={"edge","drain","in_hand","decision","give","power","cold",
                "handoff_throw","call","cry","tilt"}
    if a in foreground:
        bx,by=MARKS["fair_ben"]
        jx,jy=MARKS["fair_jay"]
        if a!="call":
            pose=hand(bean(0,look=(.8,.45)),l=(-.03,-.58),r=(.32,-.58))
            if a in {"edge","drain","tilt","cry"}:
                pose=A.merge(A.hug_self(u,0,"cry" if a=="cry" else "scared"),
                             look=(.67,-.77))
            if a=="handoff_throw":
                reach=1-smooth((p-.46)/.22)
                bx+=26
                pose=hand(bean(0),r=(.17+.28*reach,-.43-.10*reach),l=(-.20,-.39))
            b=ben(c,shot,rigs,u,(bx,by),pose,
                  "cry" if a=="cry" else "scared" if a in {"edge","drain","tilt"} else "neutral",.82)
            if a=="cry":
                hx,hy,r=b["head"]
                for dx in (-.32,.35):
                    for i in range(3):
                        k=(u*2.6+i/3)%1
                        oval(c,hx+dx*r+math.copysign(k*18,dx),hy+11+k*103,
                             4-k*2,9-k*4,"b8dfec")
            if a in {"in_hand","decision","give","power","cold"} or a=="handoff_throw" and p<.45:
                hx,hy=b["hands"]["r"]
                if a=="power":
                    for j in range(20):
                        theta=j*2.399+u*2.5
                        rr=(j*29)%175*(1-p)*1.3
                        oval(c,hx+math.cos(theta)*rr,hy+math.sin(theta)*rr*.62,
                             2+j%4,2+j%3,("ffc879","ff9bc1","fff1c3")[j%3])
                    I.power_disc(c,hx+12,hy,5+21*((u*1.35)%1),max_r=192,s=.13)
                if a in {"cold","power"}:
                    for xh,yh in b["hands"].values():
                        halo(c,xh,yh,49,41,"9adbec",.28+.51*p)
                grip(c,"BEN",b,"r",lambda c,x,y:B.paper_clover(c,x+7,y,.31,True),.82)
        if a in {"tilt","handoff_throw","call"}:
            if a=="handoff_throw":
                bring=smooth((p-.37)/.25)
                lift=smooth((p-.58)/.25)
                jx-=59*(1-bring)
                pose=hand(bean(0,look=(-.7+1.3*lift,.45-1.25*lift)),
                          r=(-.30+.56*bring+.07*lift,-.49-.52*lift))
            else:
                pose=hand(bean(0,look=(.6,-.8)),r=(.33,-1.01))
            from lcore import speaking
            j=draw(c,"JAY",jx,jy,A.merge(pose,emo="scared",
                   mouth=speaking(shot,shot.start/30+u) if a=="call" else 0),.82,injured=True)
            rigs["JAY"]=j
            if a=="handoff_throw" and p>=.45:
                hx,hy=j["hands"]["r"]
                travel=smooth((p-.83)/.17)
                B.paper_clover(c,hx+45*travel,hy-94*travel,.30,True)
    if a=="flight":
        for j in range(1,19):
            x,y=fair_path(max(0,p-j*.012))
            halo(c,x,y,25-j*.9,20-j*.65,"cee69c",.35)
            oval(c,x,y,3-j*.1,3-j*.1,"f7efb7")
        x,y=fair_path(p)
        B.paper_clover(c,x,y,.33-.16*p,True)
    rain(c,u,close)


FAIR_CLOCK=0


def recovery(c,shot,u,p,rigs):
    a=shot.action
    if a=="cast_off":
        release=smooth((p-.30)/.33)
        flex=smooth((p-.68)/.32)
        j=draw(c,"JAY",1090,F,hand(bean(0,emo="smile"),
               l=(-.28+.08*flex,-.53-.23*flex),r=(.24,-.47)))
        x,y=j["hands"]["l"]
        h=430
        target=(x-38-87*release,y+54*release)
        doctor=extra(c,868,F,h,hand(bean(1,emo="smile"),r=A.to_reach(868,F,h,target)),
                     "bab2a8",hair="short")
        hx,hy=doctor["hands"]["r"]
        c.save()
        c.translate(x-39+(hx-x+39)*release,y+(hy-y)*release)
        c.rotate(-.11-.44*release)
        box(c,-7,-16,76,31,"f5ecdc",9)
        line(c,((-4,0),(64,0)),"c7b7ad",2)
        c.restore()
        return
    if a=="sorry":
        ben(c,shot,rigs,u,(1180,F),A.look_down_shame(1),[(0,"sad"),(.70,"smile")])
        actor(c,shot,rigs,"JAY",(1480,F),A.talk(u,-1,.28),u,"smile")
        return
    x=1020+184*smooth(p)
    b=ben(c,shot,rigs,u,(x,F),hand(walking(u),l=(-.05,-.45),r=(.32,-.44)),"happy")
    actor(c,shot,rigs,"JAY",(x+273,F),walking(u+.29),u,"happy")
    hx,hy=b["hands"]["r"]
    for j in range(8):
        w=108-(j%3)*9
        xx=hx-w/2+(j%3-1)*7
        yy=hy-8-j*15
        box(c,xx,yy,w,17,("8b6676","a87d65","879778","6d6a83")[j%4],3)
        box(c,xx+9,yy+4,w-12,9,"e7d3b5",2)


def resolution(c,shot,u,p,rigs):
    a=shot.action
    if a in {"cast_off","sorry","books"}:
        return recovery(c,shot,u,p,rigs)
    if a=="empty":
        rig=extra(c,1612,1135,390,bean(-1,emo="neutral"),
                  "67666c",name="OFFICER",hair="cap")
        x,y=rig["collar"]
        poly(c,((x-21,y+26),(x-9,y+29),(x-11,y+44),(x-20,y+39)),"d5b38a")
        return
    if a=="police":
        for i,x in enumerate((1135,1451)):
            rig=extra(c,x,F,444,hand(bean(1 if i==0 else -1,emo="neutral"),
                      r=(.28,-.69)),"67666c",name="OFFICER",hair="cap")
            xx,yy=rig["collar"]
            poly(c,((xx+29,yy+22),(xx+43,yy+18),(xx+44,yy+37),(xx+35,yy+43)),
                 "d5b38a")
        return
    if a=="refund":
        reader=extra(c,1170,F,430,hand(bean(0,emo="happy"),r=(.26,-.56)),"a28e76",hair="bun")
        extra(c,1490,F,399,A.merge(A.cheer(u,0),emo="happy"),"837c78",hair="short")
        x,y=reader["hands"]["r"]
        box(c,x-64,y-62,152,73,"f8ecd6",4)
        label(c,"COMMUNITY BANK",x+12,y-39,12,"535367")
        label(c,"FUNDS RETURNED",x+12,y-19,13,"688270")
        return
    if a=="dad_job":
        dad=actor(c,shot,rigs,"DAD",(1280,F),hand(bean(0,look=(.53,.5)),
                  r=(.29,-.63-.12*math.sin(u*7)),l=(-.1,-.5)),u,"happy")
        x,y=dad["hands"]["r"]
        line(c,((x,y),(x+21,y-66)),"9d715b",8)
        box(c,x+3,y-72,36,14,"79737d",4)
        box(c,1400,933,226,27,"c8a37e",4)
        box(c,1510,899,27,43,"a58267",3)
        line(c,((1513,897),(1537,897)),"e3bd8f",3)
        return
    if a=="framed":
        return
    return kitchen(c,shot,u,p,rigs)


def cake_in_hands(c,rig,tilt,lit=True):
    lx,ly=rig["hands"]["l"]
    rx,ry=rig["hands"]["r"]
    c.save()
    c.translate((lx+rx)/2,(ly+ry)/2-7)
    c.rotate(math.atan2(ry-ly,rx-lx)+tilt)
    B.birthday_cake(c,0,0,lit)
    c.restore()
    for x,y in ((lx,ly),(rx,ry)):
        I._mitten(c,CAST["MOM"],x,y,HEIGHT["MOM"],0,grip=True)


def flipping(c,x,y,q,heads):
    q=I.clamp(q)
    travel=math.sin(math.pi*smooth(q))
    c.save()
    c.translate(x+7*travel,y-111*travel)
    c.scale(1,max(.14,abs(math.cos(travel*math.tau))))
    coin(c,0,0,21,heads=heads if q>.67 or travel<.15 else math.cos(travel*14)>0)
    c.restore()


def toast(c,x,y,scale,butter):
    c.save()
    c.translate(x,y)
    c.scale(scale,scale)
    poly(c,((-33,-5),(-29,-18),(-16,-23),(23,-22),(35,-14),(34,4),(-26,6)),"ae7950")
    poly(c,((-27,-6),(-22,-16),(20,-17),(29,-12),(26,-2),(-21,2)),"e3ae6f")
    if butter:
        oval(c,7,-12,12,5,"ffdf83")
    c.restore()


def kitchen(c,shot,u,p,rigs):
    a=shot.action
    if a in {"toast","butter_down","grin"}:
        if a=="butter_down":
            oval(c,1028,1100,44,9,"ad887e")
            toast(c,1028,1094,.72,butter=False)
            oval(c,1024,1100,18,3,"e4ad67")
            return
        b=ben(c,shot,rigs,u,MARKS["kitchen_ben"],
              hand(bean(0,look=(-.42,.60)),l=(-.27,-.52)),"smile" if a=="toast" else "happy")
        S.kitchen_table(c)
        x,y=b["hands"]["l"]
        if a=="toast":
            k=smooth((p-.18)/.72)
            c.save()
            c.translate(x+(1028-x)*k,y+(1094-y)*k)
            c.rotate(math.pi*k)
            toast(c,0,0,.72,butter=k<.50)
            c.restore()
        return
    if a in {"candles","all"}:
        for who in ("DAD","BEN","LILY","MOM","JAY"):
            point=MARKS["kitchen_"+who.lower()]
            pose=hand(bean(1,look=(.7,.47),lean=.19),r=(.22,-.53)) if who=="BEN" else A.clap(u,.0)
            actor(c,shot,rigs,who,point,pose,u,"neutral" if who=="BEN" and p<.58 else "happy")
        S.kitchen_table(c)
        B.birthday_cake(c,1280,S.KITCHEN_TOP-3,a=="candles" and p<.56)
        return
    if a=="fifty":
        actor(c,shot,rigs,"JAY",MARKS["kitchen_jay"],A.talk(u,-1,.42),u,"smile")
        return
    if a in {"lily_flips","knowing","last_smile"}:
        pick_up=smooth((p-.10)/.29) if a=="lily_flips" else 1
        lower=smooth(p) if a=="knowing" else float(a=="last_smile")
        pose=hand(bean(-1,look=(-.77,-.12 if a!="lily_flips" else -.50)),
                  l=(-.42+.08*pick_up+.11*lower,-.49-.15*pick_up+.28*lower))
        r=actor(c,shot,rigs,"LILY",MARKS["kitchen_lily"],pose,u,
                "smile" if a!="lily_flips" else "happy")
        if a=="lily_flips":
            S.kitchen_table(c)
        x,y=r["hands"]["l"]
        if a=="lily_flips":
            t=shot.start/30+u
            results=[w[0] for w in shot.line["words"] if w[2].lower().strip(".")=="heads"]
            if len(results)!=3:
                results=[shot.line["t0"]+i for i in (2.22,2.76,3.24)]
            start=shot.line["t0"]+1.37
            flip=0
            for end in results:
                flip=I.clamp((t-start)/max(.1,end-start))
                if t<=end+.09:
                    break
                start=end+.09
            lift=smooth((t-shot.line["t0"]-.50)/.77)
            flipping(c,(1-lift)*1318+lift*x,(1-lift)*917+lift*y,flip,True)
        return
    if a in {"mom_cake","laugh"}:
        r=actor(c,shot,rigs,"MOM",MARKS["kitchen_mom"],
                hand(bean(0,look=(-.61,.36)),l=(-.22,-.49),r=(.20,-.47)),
                u,"smile" if a=="mom_cake" else [(0,"shock"),(.57,"happy")])
        cake_in_hands(c,r,.38*math.sin(u*7)*(1-p) if a=="laugh" else 0)
    if a in {"flip","tails","laugh"}:
        if a=="laugh":
            pose=hand(I.laugh_bounce(u),l=(-.14,-.52),r=(.13,-.55))
            b=draw(c,"BEN",*MARKS["kitchen_ben"],pose)
        else:
            pose=hand(bean(0,look=(.56,-.43)),r=(.24,-.59))
            b=ben(c,shot,rigs,u,MARKS["kitchen_ben"],pose,"smile")
        S.kitchen_table(c)
        x,y=b["hands"]["r"]
        if a=="tails":
            coin(c,x+4,y-7,21,heads=False)
        elif a=="flip":
            flipping(c,x,y,p,False)


def move(cam,shot,u):
    a=shot.action
    p=u/shot.duration
    if a in CALLBACK:
        return hook_move(cam,shot,u)
    if a=="flight":
        cam["cx"],cam["cy"]=fair_path(p)
    if a in {"knowing","last_smile","cabin_cry","catch","swing_down","climb"}:
        cam["cx"] -= 60*shot.drift*u/shot.camera[2]
    if a=="crack":
        k=smooth((p-.28)/.70)
        cam["cx"]-=26*k
        cam["cy"]-=53*k
        cam["z"]+=2.32*k
    if a=="crack":
        return CM.shake(cam,u,.26,12,.5)
    if a=="climb":
        cam["cy"]+=61*smooth(p)
    return cam


def play(c,shot,u,t,rigs):
    p=I.clamp(u/shot.duration)
    chapter=shot.line["ch"]
    if chapter=="c10":
        birthday_alone(c,shot,u,p,rigs)
    elif chapter=="c11":
        fair(c,shot,u,p,rigs)
    elif chapter=="c12":
        resolution(c,shot,u,p,rigs)
    else:
        kitchen(c,shot,u,p,rigs)
