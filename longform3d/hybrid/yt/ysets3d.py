"""Metric sets for the hybrid opening. Front of each set is negative Y."""
import math
import random

import bpy
from mathutils import Vector
import lib3d as L
import sets3d as S


def box(name, size, loc, color, bevel=.025, emit=0):
    return L.box(size, loc, L.mat(color, .72, emit=emit), bevel, name)


def words(body, x, y, z, size, color="f5eafb", flat=False):
    item = L.text3d(body, (x, y, z), size, L.mat(color, emit=.85),
                    rot=(0, 0, 0) if flat else (math.pi/2, 0, 0), extrude=0)
    item.data.align_x = "CENTER"
    return item


def area(name, position, target, power, color, size):
    data = bpy.data.lights.new(name, "AREA")
    data.energy, data.color, data.shape, data.size = power, color, "DISK", size
    light = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(light)
    light.location = position
    light.rotation_euler = (Vector(target) - light.location).to_track_quat("-Z", "Y").to_euler()


def mesh_quads(name, quads, colors):
    vertices, faces = [], []
    for corners, _ in quads:
        first = len(vertices)
        vertices.extend(corners)
        faces.append(tuple(range(first, first+4)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for color in colors:
        mesh.materials.append(L.mat(color, .85))
    for polygon, (_, color) in zip(mesh.polygons, quads):
        polygon.material_index = color


def maze():
    """Stadium, four playable corridors, tower, deck and scoreboard."""
    box("Arena apron", (68, 59, .32), (0, 6, -.16), "686a92")
    for lane, y in enumerate((-11, -6, -1, 4, 9)):
        box("Foam track", (38, 4.7, .12), (0, y, -.045),
            ("a698c5", "edab9c", "91bfd0")[lane % 3])
        for j in range(13):
            x = -18 + 3*j
            if abs(x)<4.2 and -2<y<5:
                continue
            if (j+2*lane)%6 == 2:
                # The surrounding pad divides the actual green recess from the lane.
                box("Raised pit curb", (2.87, .50, .45), (x, y+1.58, .225), "7b659e")
                box("Slime obstacle", (2.58, 1.1, .035), (x, y+1.02, .02), "96cd54")
            else:
                box("Padded corridor wall", (2.85, .64, 1.04), (x, y+2.18, .52),
                    ("eb8f97", "ffc496", "8cbfcd", "b79bcd")[(j+lane)%4], .16)
            if j%4 == lane%4:
                box("Maze return", (.65, 1.75, 1.04), (x+.56, y+1.18, .52), "df9cac", .13)
    for row in range(8):
        y, z = 16 + row*1.32, .55 + row*.68
        box("Terrace", (62, 1.36, .69), (0, y, z-.33), ("77719c", "9a87a6")[row%2])
        for side in (-1, 1):
            box("Side bleachers", (1.32, 39, .69), (side*(21+1.32*row), -3, z-.33), "8983a9")
    rng = random.Random(61)
    cards = []
    for row in range(8):
        for i in range(126):
            x, y, z = (i-63)*.47, 15.8+row*1.32, 1+row*.68+rng.uniform(-.1,.2)
            w = rng.uniform(.12,.20)
            cards.append(([(x-w,y,z),(x+w,y,z),(x+w,y,z+.34),(x-w,y,z+.34)], rng.randrange(6)))
    for side in (-1,1):
        for row in range(8):
            for i in range(80):
                x,y,z=side*(20.86+1.32*row), -21+i*.46, 1+row*.68+rng.uniform(-.1,.2)
                cards.append(([(x,y-.15,z),(x,y+.15,z),(x,y+.15,z+.31),(x,y-.15,z+.31)],rng.randrange(6)))
    mesh_quads("Stadium crowd cards", cards, ["eac396","ad7892","eddac6","927ab9","6da7bb","e99c9b"])
    box("Stadium fascia", (64, .5, 1), (0, 27, 5.8), "665687")
    for x in (-26,-20,20,26):
        box("Light mast", (.26,.28,8), (x,19,4), "77789e")
        box("Floodlight", (2.2,.44,.56), (x,19,8), "f7e3bc", emit=.45)
    for x in (-2.7,2.7):
        for y in (-.2,3.1):
            box("Tower column", (.35,.35,20), (x,y,10), "685c90")
            if y > 0:
                for z in (2.5,7.5,12.5,17.5):
                    L.capsule((x,y,z-2.3),(-x,y,z+2.3),.10,L.mat("be8eae"))
        for z in range(2,20,2):
            box("Tower crossbar", (.19,3.7,.2), (x,1.45,z), "b981a4")
    for x in (-1.85,1.85):
        box("Foam deck wing", (2.3,3.8,.45), (x,1.08,19.775), "b388b1", .075)
    box("Deck bridge", (1.4,1,.45), (0,2.48,19.775), "b388b1")
    box("Trapdoor", (1.38,2.72,.16), (0,.58,19.92), "f3a88a")
    for x in (-.55,.55):
        box("Trapdoor tape", (.045,2.51,.01), (x,.58,20.007), "ffd995")
    for x in (-2.88,2.88):
        for y in (-.55,1,2.83):
            box("Deck upright", (.09,.09,1), (x,y,20.5), "edb8b1")
        box("Deck side rail", (.085,3.5,.085), (x,1.14,21), "edb8b1")
    box("Rear rail", (5.8,.09,.09), (0,2.83,21), "edb8b1")
    box("Slime pool base", (6.9,4.9,.26), (0,1.25,.14), "66539a", .15)
    box("Slime pool", (6.45,4.45,.09), (0,1.25,.31), "9ed74e", .16)
    for i in range(24):
        L.sph(rng.uniform(.05,.18),(rng.uniform(-3,3),rng.uniform(-.75,3.27),.365),
              L.mat(rng.choice(("b6e56d","83c744")), .4), scale=(1,1,.20),seg=12)
    box("Button podium", (.36,.36, .77), (-.94,.32,20.385), "78659c")
    box("Button podium face", (.47,.43,.12), (-.94,.32,20.81), "3c325b")
    L.cyl(.132,.072,(-.94,.32,20.905),L.mat("f45768", .38, emit=.12))
    for x,y in ((2.25,.68),(2.58,1.48),(1.84,1.42)):
        L.capsule((2.26,1.19,20.94),(x,y,20.04),.027,L.mat("45405e"))
    box("Tripod camera body", (.23,.25,.17), (2.26,1.19,21.02), "413652")
    box("Tripod lens", (.13,.13,.12), (2.26,1.01,21.02), "675a7d")
    for x in (-4.55,4.55):
        box("Video board support", (.26,.3,22), (x,4.3,11), "685c90")
    box("Video board", (11,.4,3.3), (0,4.26,23), "504468", .12)
    box("Video board face", (10.6,.03,2.95), (0,4.04,23), "302340", emit=.25)
    title = words("BABY LEO",0,4.015,23.52,.49,"ffb8d2")
    count = words("99,999,710",0,4.015,22.32,1.12)
    balls = []
    for j, (y,r) in enumerate(((-11,1.11),(-6,1.27),(-1,1.52))):
        ball = L.sph(r,(-10+j*4,y,r+.024),L.mat(("f3b65f","e694b8","86bede")[j]),seg=24)
        bpy.ops.mesh.primitive_torus_add(major_segments=24, minor_segments=8,
                                         major_radius=r*.997, minor_radius=.035)
        ring = bpy.context.object
        ring.parent = ball
        ring.rotation_euler.y = .55
        ring.data.materials.append(L.mat("fff0cc"))
        balls.append(ball)
    L.world(L.hexc("b9cce9"), .7)
    L.sun_lights(44,2.1)
    area("Sky bounce",(0,-13,28),(0,2,0),2600,(.68,.78,1),22)

    def update(action, u, t):
        title.data.body = "TRAPDOOR COUNTDOWN" if action == "countdown" else "BABY LEO"
        count.data.body = (str(10-min(2,int(u*1.5))) if action == "countdown" else
                           "100,000,000" if action == "counter" else f"{99_999_710+int(t*11.7):,}")
        for j, ball in enumerate(balls):
            x = -14+j*6+(t*1.1) % 26
            ball.location.x = x
            ball.rotation_euler.y = x/ball.location.z

    return update, {}


def edit():
    """One physical room, shared by all three v2 editing-room stages."""
    box("Plank floor",(7.6,8,.15),(0,-1.3,-.075),"4d4965")
    for j in range(15):
        box("Floor seam",(.012,8,.004),(-3.5+j*.5,-1.3,.002),"3b3a54",0)
    box("Back wall",(7.6,.14,3.05),(0,2.7,1.525),"3f4770")
    box("Left wall",(.14,8,3.05),(-3.8,-1.3,1.525),"47496e")
    box("Skirting",(7.6,.04,.105),(0,2.61,.052),"696583")
    box("Door panel",(.9,.045,2.1),(-2.81,2.6,1.05),"57516d")
    box("Door head",(.99,.06,.055),(-2.81,2.568,2.12),"7c6b87")
    for x in (-3.28,-2.34):
        box("Door lining",(.05,.065,2.15),(x,2.568,1.075),"7c6b87")
    L.sph(.025,(-2.48,2.54,1.06),L.mat("c69d76"),seg=12)
    box("Night window",(1.86,.03,1.12),(2.39,2.60,2.06),"172242",emit=.5)
    rng = random.Random(18)
    for j in range(12):
        x, height = 1.58+j*.145,rng.uniform(.16,.59)
        box("Skyline",(.12,.01,height),(x,2.573,1.53+height/2),"293656",.002,emit=.45)
        for k in range(1,int(height/.07)):
            if rng.random()>.51:
                box("Office lights",(.023,.005,.023),(x,2.566,1.53+k*.07),"e3b489",0,emit=.7)
    for x in (1.43,2.4,3.35):
        box("Mullion",(.05,.09,1.19),(x,2.54,2.06),"696282")
    for z in (1.48,2.63):
        box("Window rail",(1.97,.11,.06),(2.39,2.54,z),"696282")
    S.poster(-1.58,2.61,2.09,.58,.75,8)
    S.poster(-.81,2.61,2.29,.56,.63,11)
    S.poster(.66,2.61,2.34,.61,.61,17)
    box("Bed frame",(1.22,2.02,.25),(2.6,.97,.245),"695371",.08)
    box("Mattress",(1.18,1.96,.18),(2.6,.97,.44),"c3a8ae",.085)
    box("Pillow",(.77,.43,.13),(2.6,1.61,.57),"d4bac4",.06)
    box("Bed cover",(1.20,1.32,.10),(2.6,.67,.55),"82769f",.06)
    box("Bed foot",(1.25,.09,.47),(2.6,-.04,.31),"695371",.04)
    S.shelf(-2.74,.91,w=1.12,h=1.27,d=.36,rows=3,seed=12)
    S.plant(1.50,1.75,0,.59)
    box("Woven rug",(2.55,2.04,.013),(.23,-.44,.008),"695d7e",.03)
    for y in (-1.34,-1.20,.32,.46):
        box("Rug piping",(2.42,.023,.002),(.23,y,.015),"9c7e9b",.005)
    box("Low storage bench",(1.34,.43,.43),(-2.64,-2.45,.22),"69536f",.045)
    for x in (-3.09,-2.64,-2.19):
        box("Storage drawer",(.40,.035,.31),(x,-2.21,.24),"88708a",.019)
        box("Storage handle",(.11,.05,.022),(x,-2.18,.27),"ac90a0",.008)
    for y,z,w,h,color in ((-1.88,1.69,.65,.86,"9d789f"),(-.94,1.96,.48,.57,"7b91b3")):
        box("Side wall poster",(.025,w,h),(-3.72,y,z),color)
        box("Poster graphic",(.028,w*.66,h*.31),(-3.70,y,z+.1),"cda8ad")
    S.plant(-3.38,-1.42,0,.47)
    box("Digital clock",(.28,.12,.09),(-1.16,.93,.805),"282437",.015)
    words("2:00 AM",-1.16,.866,.793,.038,"e7a1ba")
    desk_parts = []
    desk_parts.append(box("Desk top",(2.53,.84,.075),(0,.65,.7125),"8d6b73",.028))
    for x in (-1.17,1.17):
        for y in (.31,1):
            desk_parts.append(box("Desk leg",(.075,.076,.69),(x,y,.345),"54455e"))
    desk_parts.append(box("Keyboard",(.51,.18,.027),(0,.41,.764),"454359",.014))
    for j in range(11):
        for k in range(3):
            desk_parts.append(box("Key",(.033,.038,.007),(-.218+j*.044,.35+k*.044,.781),"7b7793",.002))
    desk_parts.append(box("Mouse",(.079,.13,.034),(.47,.42,.768),"6c668a",.025))
    for j,(x,y) in enumerate(((-.95,.37),(-1.06,.65),(.96,.83))):
        desk_parts.append(L.cyl(.032,.123,(x,y,.8115),L.mat(("b36e93","6b9dab","a587a8")[j],.43)))
        desk_parts.append(L.cyl(.030,.008,(x,y,.874),L.mat("bfc7d6",.4)))
    desk_parts.append(box("Phone case",(.157,.084,.02),(.72,.33,.762),"24233a",.008))
    desk_parts.append(box("Phone glass",(.147,.076,.006),(.72,.33,.775),"7962a1",.006,emit=.65))
    phone = words("INCOMING: Mom",.72,.334,.779,.011,flat=True)
    desk_parts.append(phone)
    screens = []
    titles, values, sparks, heads = [], [], [], []
    for j,x in enumerate((-.82,0,.82)):
        screens.append(box("Monitor back",(.745,.075,.476),(x,.961,1.105),"332940",.033))
        screens.append(box("Monitor stand",(.062,.11,.14),(x,.975,.82),"51475e"))
        screens.append(box("Monitor foot",(.26,.165,.022),(x,.945,.762),"5a4d61"))
        screens.append(box("Monitor display",(.704,.012,.433),(x,.918,1.104),"3c2a55",.01,emit=.55))
        titles.append(words(("BABY LEO","MAXIMUM","EXPORT")[j], x,.907,1.234,.044,"ffa7cf"))
        values.append(words(("100,000,000","","RENDER QUEUE")[j],x,.905,1.107,.047))
        for row in range(3):
            for i in range(8):
                screens.append(box("Timeline clip",(.066,.008,.015),(x-.304+i*.086,.908,.915+row*.024),
                                   ("a66191","6392a4","b8896e")[(row+i//3)%3],.003,emit=.6))
        heads.append(box("Timeline playhead",(.007,.009,.075),(x,.901,.938),"e1eaf7",.002,emit=1))
    for j in range(15):
        spark=L.sph(.033+(j%4)*.007,(0,.91,1.132),
                    L.mat(("ef854f","ffcc87","db6461")[j%3],emit=.9),scale=(1,.06,.71),seg=12)
        sparks.append(spark)
    chair = []
    chair.append(box("Task chair seat",(.54,.49,.084),(0,-.16,.423),"736484",.09))
    chair.append(box("Task chair back",(.50,.09,.49),(0,-.387,.755),"625474",.08))
    chair.append(L.cyl(.043,.38,(0,-.16,.22),L.mat("494356")))
    for j in range(5):
        a=j*math.tau/5
        x,y=.27*math.cos(a),-.16+.27*math.sin(a)
        chair.append(L.capsule((0,-.16,.082),(x,y,.06),.023,L.mat("4d465c")))
        chair.append(L.sph(.041,(x,y,.046),L.mat("403a51"),seg=12))
    S.lamp(-1.57,1.36,h=1.46,col="ffd3a0")
    L.world(L.hexc("28365b"), .34)
    area("Lamp pool",(-1.47,.74,1.78),(-.35,.25,.52),116,(1,.63,.37),.65)
    area("Soft navy fill",(.65,-1.8,2.7),(0,.6,1),196,(.47,.59,1),4)
    area("City spill",(2.48,2.35,2.34),(1,.5,.25),65,(.39,.53,1),1.1)
    area("Monitor spill",(0,.88,1.25),(0,-.3,.72),12,(.60,.53,1),.72)

    def update(action, u, t):
        titles[0].data.body = "BABY LEO" if action=="match" else "MAXIMUM"
        values[0].data.body = "100,000,000" if action=="match" else "80,000,000"
        values[1].data.body = "900 VIDEOS" if action=="credits" else ""
        fired = action in {"email","fired","collapse"}
        titles[2].data.body = "NEW EMAIL" if fired else "EXPORT"
        values[2].data.body = "YOU’RE FIRED" if fired else "RENDER QUEUE"
        phone.data.body = "CALL DECLINED" if action=="listen" and u>.65 else "INCOMING: Mom"
        phone.location.x = .72 + (.002*math.sin(u*43) if action in {"phone","listen"} else 0)
        for j, spark in enumerate(sparks):
            angle = j*2.399
            radius = (.025+.006*j)*(.78+.22*math.sin(u*7-j*.35))
            spark.location.x = 1.45*radius*math.cos(angle)
            spark.location.z = 1.122+radius*.60*math.sin(angle)
            spark.hide_render = action not in {"match","ots","typing","credits"}
        for j, head in enumerate(heads):
            head.location.x = (j-1)*.82-.305+(u*.085)% .60

    # Only objects between the cast and lens belong on top of the cutout.
    return update, {"ots": chair[:2], "listen": chair[:2],
                    "credits": desk_parts+screens, "promise": desk_parts,
                    "typing": desk_parts[:1], "fired": desk_parts[:1], "collapse": desk_parts[:1]}


edit_side = edit
edit_front = edit
