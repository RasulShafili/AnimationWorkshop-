"""Backpack opening, home collapse, bridge rescue and resolution."""
from functools import lru_cache
import json
import math
import random

import cairo
from PIL import Image, ImageChops, ImageFilter

from bcast import A, I, K, relaxed, star, tiny_oval
from bcast_b import Cast, METRES, PACK_VOLUME, View, dot
from bcore import H, W, dialogue
from bfx_b import blowout, cut_strap, loose_pack, splash, webbing_point
from bplates import OUT, PLATES, camera_pose
from bsets import box, crack, label, line, oval, poly
import camera as C
from lines import L
import motionqa as M
import autoqa as Q
from storyboard import axe

BEATS = {
    "c01_n1": "aerial reveal bumper brace",
    "c01_n2": "bumper counter rear_window lily_window",
    "c01_n3": "approach axe_run rear_window lily_window bumper brace",
    "c02_n1": "bed wake bed_side notice family turn",
    "c02_n2": "strap pliers family butter strap clip",
    "c02_lily1": "family luck!",
    "c02_dad1": "family reassure!",
    "c02_n3": "bath weigh dial10 day1 dial20 day2 dial30 day3",
    "c09_n1": "floor tremor fall collapse broken_table impact",
    "c09_n2": "broken_table dust dad timber",
    "c09_dad3": "dad grandpa! broken_table grandpa!",
    "c09_n3": "new_table repair garage settle sleep_side sleep",
    "c10_n1": "phone text phone no_reply",
    "c10_n2": "garage birthday mat silence candle flame",
    "c10_n2b": "wall listen whisper question",
    "c10_n3": "mat star phone alone",
    "c11_n1": "ride riding ride follow tire burst",
    "c11_n2": "breach crash bumper hanging rear_window sticker",
    "c11_n3": "aerial crowd aerial news bumper tip",
    "c11_n4": "friends hesitate friends jay_arrives friends meet",
    "c11_jay3": "friends pillars!",
    "c11_ben3": "friends heavy!",
    "c11_jay3b": "friends right_place!",
    "c11_n5": "pilasters crossing pilasters last_step level counterweight",
    "c11_n6": "rescue evacuate_1 rescue evacuate_2 rescue evacuate_3 rescue lily_last swing caught",
    "c12_n1": "bumper straps level decide",
    "c12_ben2": "swing cut!",
    "c12_n2": "swing first swing second drop empty_bus splash water",
    "c12_n2b": "water_quiet hush bank still_crowd",
    "c12_n3": "aftermath on_chest aftermath star_fist",
    "c13_n1": "store groceries store bag_handoff store cole",
    "c13_n2": "office truth lunch volcanoes",
    "c13_n3": "new_table build new_table crooked",
    "c13_n4": "monday monday dial0 just_ben monday new_bag school piggyback",
    "c13_lily3": "school throne!",
    "c13_n5": "school final school arrival",
}

WIDE = {"hook","bed","bath","fall","garage","ride","breach","bank","aerial","pilasters",
        "level","drop","splash","water_quiet","school","new_table","broken_table","rescue","approach","bumper"}
INSERTS = {"rear_window","dial0","dial10","dial20","dial30","tire","candle"}
LOAD = dict(c01=1,c02=0,c09=.85,c10=.90,c11=1,c12=1,c13=0)
BUBBLES = {"luck":(1360,230),"reassure":(930,104),"grandpa":(450,121),
           "pillars":(1010,111),"heavy":(1430,150),"right_place":(950,155),
           "cut":(950,150),"throne":(970,190)}


def register(registry, *, opening):
    for chapter,lid,_,_ in L:
        if lid not in BEATS or (chapter in {"c01","c02"}) != opening:
            continue
        fields = iter(BEATS[lid].split())
        rows = []
        for plate, action in zip(fields,fields):
            rows.append((plate,(960,540,1),"wide" if plate in WIDE|INSERTS else "medium",
                         action.rstrip("!"), action.endswith("!")))
        registry.cut(lid,rows)


def smooth(u):
    u = I.clamp(u)
    return u*u*(3-2*u)


def mix(a,b,u):
    return a + (b-a)*u


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def unit(v):
    n = math.hypot(*v)
    return tuple(value/n for value in v)


@lru_cache(maxsize=10)
def metadata(name):
    return json.loads((OUT/name/"marks.json").read_text())


@lru_cache(maxsize=192)
def view_at(name, sample):
    meta = metadata(name)
    if "cameras" in meta:
        raw = meta["cameras"][str(sample)]
        return View(*(tuple(raw[field]) for field in ("eye","right","up","forward")),
                    raw["focal"]*W/meta["res"][0])
    values = camera_pose(PLATES[name]["camera_keys"],sample)
    eye = tuple(values[:3])
    forward = unit(tuple(p-e for p,e in zip(values[3:],eye)))
    right = unit(cross(forward,(0,0,1)))
    return View(eye,right,cross(right,forward),forward,W*PLATES[name]["lens"]/36)


@lru_cache(maxsize=8)
def plate_surface(name, sample, preview):
    target = OUT/name/"plate"/f"{sample:04d}.png"
    with Image.open(target) as source:
        image = source.convert("RGB")
        if name in {"bumper","approach","friends","pilasters","level","rescue","swing","breach"}:
            view = view_at(name,sample)
            for base in (16.55,23.85,31.15):
                rect = [view.project((x,y,z)) for x in (base,base+6.85)
                        for y in (-2.9,-.55) for z in (4.76,6.9)]
                if any(q[3]<.1 for q in rect):
                    continue
                x0,x1 = [round(fn(q[0] for q in rect)*image.width/W) for fn in (min,max)]
                y0,y1 = [round(fn(q[1] for q in rect)*image.height/H) for fn in (min,max)]
                bounds = (max(0,x0),max(0,y0),min(image.width,x1),min(image.height,y1))
                if bounds[0]>=bounds[2] or bounds[1]>=bounds[3]:
                    continue
                crop = image.crop(bounds)
                r,g,b = crop.split()
                mask = ImageChops.multiply(
                    ImageChops.subtract(r,g).point(lambda n:max(0,min(255,(n-11)*19))),
                    ImageChops.subtract(g,b,offset=30).point(lambda n:max(0,min(255,(72-n)*14))))
                gray = crop.convert("L")
                tint = Image.merge("RGB",(gray.point(lambda n:n*.88),gray,
                                           gray.point(lambda n:n*1.08+4)))
                image.paste(tint,bounds[:2],mask)
        if not preview and name not in WIDE | INSERTS:
            image = image.filter(ImageFilter.GaussianBlur(2.1))
        image = image.resize((480,270) if preview else (W,H),Image.Resampling.LANCZOS)
        if not preview and (name in WIDE | INSERTS):
            image = image.filter(ImageFilter.UnsharpMask(radius=1.1,percent=37,threshold=3))
        rgba = image.convert("RGB").tobytes("raw","BGRX")
        surface = cairo.ImageSurface.create_for_data(bytearray(rgba),cairo.FORMAT_RGB24,*image.size)
    surface.set_device_scale(.25 if preview else 1,.25 if preview else 1)
    return surface


def clip_world(c, view, points):
    for i,point in enumerate(points):
        x,y,*_ = view.project(point)
        (c.move_to if i==0 else c.line_to)(x,y)
    c.close_path()
    c.clip()


def foreground_rail(c, view, plate):
    """Restore the near rail from the rendered plate over the deck cast."""
    def hull(points):
        def half(vertices):
            edge = []
            for point in vertices:
                while len(edge)>1:
                    a,b = edge[-2:]
                    if (b[0]-a[0])*(point[1]-a[1]) > (b[1]-a[1])*(point[0]-a[0]):
                        break
                    edge.pop()
                edge.append(point)
            return edge[:-1]
        points.sort()
        return half(points)+half(reversed(points))

    def cuboid(x, y, z):
        vertices = [view.project((a,b,d)) for a in x for b in y for d in z]
        if any(vertex[3]<=.1 for vertex in vertices):
            return
        points = hull([vertex[:2] for vertex in vertices])
        c.move_to(*points[0])
        for point in points[1:]:
            c.line_to(*point)
        c.close_path()

    c.save()
    c.new_path()
    # Two rails and posts at the dimensions in sets_bridge.railing.
    for x in range(-12,12,1):
        for z in (.48,.98):
            cuboid((x,x+1),(-3.6975,-3.6025),(4.304+z,4.396+z))
    for i in range(17):
        x = -12+1.5*i
        cuboid((x-.07,x+.07),(-3.72,-3.58),(4.35,5.45))
    c.clip()
    c.set_source_surface(plate)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    c.restore()


def mark(view, point):
    return view.project(point)[:2]


def prop_phone(c, hand, h, text):
    x,y = hand
    w = h*.21
    tall = w*1.64
    top = y-tall*.76
    box(c,x-w/2,top,w,tall,"383645",w*.11)
    box(c,x-w*.445,top+w*.09,w*.89,tall-w*.17,"c6cfbe",w*.07)
    box(c,x-w*.15,top+w*.115,w*.30,w*.027,"63676d",w*.012)
    label(c,"Messages",x,top+tall*.23,w*.122,"424857")
    box(c,x-w*.38,top+tall*.34,w*.76,tall*.30,"e9e4d3",w*.08)
    label(c,text,x,top+tall*.53,w*.087,"4b4651")
    # The thumb wraps around the screen edge.
    oval(c,x+w*.43,y+w*.07,w*.105,w*.13,"cc916c")


def dust(c, view, u, *, falling=False):
    for j in range(29):
        seed = math.sin(j*54.317)*56315 % 1
        x = 1.8*(seed-.5) + .24*u*math.cos(j)
        y = .7+.52*math.sin(j*7)
        z = (2.66 if falling else 1.23) - (1.4 if falling else .73)*u
        z += .35*math.sin(j*134)
        xx,yy,scale,depth = view.project((x,y,max(.05,z)))
        if depth > 0:
            c.set_source_rgba(.98,.82,.59,(.06+.14*seed)*(1-.47*u))
            c.arc(xx,yy,scale*(.008+.026*seed),0,math.tau)
            c.fill()


def tool(c, hand, h, name):
    x,y = hand
    if name == "pliers":
        for dx in (-.027,.029):
            line(c,((x+dx*h,y+.077*h),(x,y),(x-dx*h,y-.081*h)),"b9bfc4",.016*h)
            line(c,((x+dx*h,y+.079*h),(x+dx*h*.32,y+.036*h)),"ad504c",.025*h)
        oval(c,x,y,.013*h,.013*h,"4d4a56")
    elif name == "butter":
        box(c,x-.071*h,y-.027*h,.146*h,.058*h,"e7c775",.011*h)
        line(c,((x-.055*h,y-.015*h),(x+.052*h,y-.015*h)),"fff1b1",.006*h)
    elif name == "timber":
        poly(c,((x-.25*h,y-.035*h),(x+.06*h,y-.047*h),(x+.027*h,y+.019*h),
                (x-.20*h,y+.044*h),(x-.238*h,y+.011*h)),"a87856")
        line(c,((x-.211*h,y+.008*h),(x-.028*h,y-.014*h)),"d6a77c",.012*h)
    else:
        line(c,((x,y+.062*h),(x,y-.076*h)),"a97a5f",.022*h)
        box(c,x-.068*h,y-.091*h,.126*h,.034*h,"68686a",.01*h)


def repair_floor(c, cast, p):
    view = cast.view
    # Floor boards seat into a shallow recess, one at a time.
    left, right, back, front = -.66, .57, -.24, -.68
    def patch(x0,x1,y0,y1,z,color):
        poly(c,[mark(view,v) for v in ((x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z))],color)

    patch(left,right,back,front,.009,"52392e")
    for y in (-.29,-.59):
        patch(left,right,y,y+.029,.010,"876347")
    pitch = (right-left)/6
    rng = random.Random(29)
    for i,color in enumerate(("b8885b","c99767","be8e60","cf9f70","b8895e","c4966a")):
        x0 = left+i*pitch
        slide = .17*(1-smooth((p-.13*i)/.32))
        if i and p < .13*i-.06:
            continue
        patch(x0+.006,x0+pitch-.006,back-slide,front-slide,.013,color)
        for j in range(3):
            x = x0+pitch*(.18+.29*j)
            start = back-slide-rng.uniform(.08,.31)
            end = front-slide+rng.uniform(.07,.28)
            line(c,(mark(view,(x,start,.014)),mark(view,(x+.023,end,.014))),
                 ("a97952","d9ad81")[j%2],1.35)

    holder, carpenter = (-.96,-.51,0),(.86,-.36,0)
    lx,ly,ls,_ = view.project(holder)
    rx,ry,rs,_ = view.project(carpenter)
    lh,rh = ls*METRES["DRIVER"],rs*METRES["COACH"]
    lift = smooth(p/.25)
    start = (lx-.235*lh,ly-(.52+.14*lift)*lh)
    end = (rx-.13*rh,ry-(.51+.15*lift)*rh)
    def along(q):
        return tuple(mix(a,b,q) for a,b in zip(start,end))

    edge = .052*lh
    q = (p*3.95)%1
    strike = smooth((q-.63)/.27)
    windup = smooth(q/.58)
    raise_hammer = windup*(1-strike)*smooth((p-.22)/.13)
    nail_x,nail_y = along(.82)
    nail_tip = nail_y-rh*(.024-.018*smooth((p-.36)/.34))
    grips = {side:((x-lx)/lh,(y+edge*.57-ly)/lh)
             for side,(x,y) in zip(("l","r"),(along(.020),along(.32)))}
    c.push_group()
    holder_rig,_ = cast.actor("DRIVER",holder,A.merge(relaxed(.34,"neutral"),reach=grips),workwear=0)
    holder_layer = c.pop_group()
    c.set_source(holder_layer)
    c.paint()
    angle = .12+.97*raise_hammer
    head = (nail_x-.045*rh*raise_hammer,nail_tip-.028*rh-.17*rh*raise_hammer)
    axis = (math.cos(angle),math.sin(angle))
    grip = (head[0]+.21*rh*axis[0],head[1]+.21*rh*axis[1])
    reach = {"l":((grip[0]-rx)/rh,(grip[1]-ry)/rh),"r":(.15,-.40)}
    rig,_ = cast.actor("COACH",carpenter,A.merge(relaxed(-.27,"neutral"),reach=reach),
                       workwear=1)
    poly(c,(start,end,(end[0],end[1]+edge),(start[0],start[1]+edge)),"af794e")
    line(c,(start,end),"e8b885",.014*lh)
    ax,ay = along(.09)
    bx,by = along(.90)
    line(c,((ax,ay+.030*lh),(bx,by+.034*lh)),"c38d5d",.005*lh)
    for x,y in holder_rig["hands"].values():
        c.new_sub_path()
        c.arc(x,y,.038*lh,0,math.tau)
    c.save()
    c.clip()
    c.set_source(holder_layer)
    c.paint()
    c.restore()
    line(c,((nail_x,nail_y),(nail_x,nail_tip)),"424043",.007*rh)
    line(c,((nail_x-.014*rh,nail_tip),(nail_x+.014*rh,nail_tip)),"777477",.006*rh)
    hand = rig["hands"]["l"]
    line(c,(head,hand),"80543b",.025*rh)
    c.save()
    c.translate(*head)
    c.rotate(angle)
    box(c,-.028*rh,-.048*rh,.052*rh,.074*rh,"616772",.009*rh)
    box(c,-.035*rh,.013*rh,.067*rh,.017*rh,"aeb3b5",.004*rh)
    c.restore()


def home(c, cast, action, p, t):
    stage = cast.shot.stage
    load = LOAD[cast.shot.line["ch"]]
    if action == "repair":
        repair_floor(c,cast,p)
        return
    if stage.startswith("dial"):
        x,y,ppm,_ = cast.view.project((5.72,-.47,.102))
        if action.startswith("day"):
            # A paper note beside the dial advances with the mornings.
            c.save()
            c.translate(x+.41*ppm,y+.07*ppm)
            c.rotate(-.11)
            box(c,-.111*ppm,-.065*ppm,.22*ppm,.135*ppm,"f1dfac",.009*ppm)
            label(c,f"DAY {action[-1]}",0,.025*ppm,.046*ppm,"625849")
            c.restore()
        return
    if stage == "candle":
        x,y,s,_ = cast.view.project((-5.50,-.39,.159))
        K.halo(c,x,y,.18*s,.16*s,"ffd582",.20+.07*math.sin(t*12))
        return
    if stage in {"bed","bed_side"}:
        if action == "wake":
            wake = smooth((p-.14)/.56)
            foot = (-2.12,mix(.34,-.24,wake),mix(3.30,2.85,wake))
            seat = (-2.12,.11,3.345)
            if wake < .01:
                heel = (-2.15,.30,3.39)
                pillow = (-2.15,1.59,3.46)
                fx,fy = mark(cast.view,heel)
                hx,hy = mark(cast.view,pillow)
                cast.actor("BEN",heel,A.merge(relaxed(.19,"confused"),blink=1),load=.012,
                           shadow=False,angle=math.atan2(hx-fx,fy-hy),
                           length_px=math.hypot(hx-fx,hy-fy)/.86,tagged=False)
            else:
                feet = {side:(foot[0]+sign*.14,foot[1],foot[2])
                        for side,sign in (("l",-1),("r",1))}
                cast.actor("BEN",foot,A.merge(relaxed(0,"confused"),look=(.53,.47),
                           lean=.19*(1-wake),reach={"l":(-.19,-.44),"r":(.19,-.44)}),seat=seat,feet=feet,shadow=False,
                           load=.012,tagged=False)
        else:
            cast.actor("BEN",(-1.01,-.48,2.87),A.merge(relaxed(-1,"confused"),look=(-.74,.76)),
                       load=0,tagged=False)
        return
    if stage in {"family","strap"}:
        focal = .05 if action in {"pliers","clip"} else -.13
        if action == "reassure":
            cast.actor("DAD",(.91,-.20,2.85),A.merge(A.talk(t,-1,.45),emo="confused"),
                       bag=False)
        ben,h = cast.actor("BEN",(focal,-.62,2.87),A.merge(relaxed(1,"confused"),look=(.55,.35)),
                           load=.007,tagged=action in {"luck","reassure"} or action=="clip" and p>.69)
        bx,by,r = ben["head"]
        buckle = (bx+.060*h,by+r+.132*h)
        if action in {"pliers","butter","clip","luck"}:
            who = {"pliers":"DAD","butter":"MOM","clip":"LILY","luck":"LILY"}[action]
            point = (.65,-.61,2.87) if who=="LILY" else (.68,-.11,2.85)
            x,y,s,_ = cast.view.project(point)
            h2 = METRES[who]*s
            focus = smooth(p/.46)
            dx = max(-.35,(buckle[0]-x)/h2)
            dy = (buckle[1]-y)/h2+.034
            pose = A.merge(relaxed(-1,"happy" if who=="LILY" else "confused"),motion_yaw=-.24,
                           face_yaw=-.53,reach={"l":(mix(-.14,dx,focus),mix(-.48,dy,focus)),
                                                "r":(.18,-.42)})
            if who=="MOM":
                xh,yh = x,y-.85*h2
                oval(c,xh+.12*h2,yh-.115*h2,.076*h2,.068*h2,"754633")
            other,h2 = cast.actor(who,point,pose,cardigan=who=="MOM")
            hand = other["hands"]["l"]
            if action in {"pliers","butter"}:
                tool(c,hand,h2,action)
            elif action=="clip" and p<=.69:
                star(c,*hand,.027*h2)
        return
    if stage in {"bath","monday"}:
        ben = cast.actor("BEN",(5.72,-.47,.10),
                         A.merge(relaxed(1,"relief" if stage=="monday" else "confused"),look=(.24,.43)),
                         load=.016,bag=stage=="bath" or action=="new_bag",
                         replacement=action=="new_bag",tagged=action!="new_bag" or p>.57)
        if action == "new_bag":
            ben_rig,hb = ben
            bx,by = ben_rig["collar"]
            point = (6.13,-.46,.012)
            x,y,ppm,_ = cast.view.project(point)
            h = ppm*METRES["LILY"]
            target = (bx+.072*hb,by+.136*hb)
            q = smooth(p/.46)
            reach = {"l":(mix(-.16,(target[0]-x)/h,q),mix(-.51,(target[1]-y)/h,q)),
                     "r":(.19,-.45)}
            lily,h = cast.actor("LILY",point,A.merge(relaxed(-.27,"happy"),reach=reach))
            if p < .57:
                star(c,*lily["hands"]["l"],h*.027)
        return
    if stage == "floor":
        cast.actor("BEN",(-.35,-.17,2.86),A.merge(A.crouch(1,"shock",hands={"l":(-.25,-.53),"r":(.17,-.58)}),head_x=.012*math.sin(t*31)),
                   load=load)
        x,y,ppm,_ = cast.view.project((-.71,.06,2.87))
        reach = .15+.85*smooth(p/.73)
        crack(c,[(x+ppm*dx*reach,y+ppm*dy*reach)
                 for dx,dy in ((-.63,.14),(-.39,.01),(-.20,.065),(.05,-.089),(.42,-.11))],5)
        dust(c,cast.view,p,falling=True)
        return
    if stage == "fall":
        q = smooth(p/.80)
        z = mix(2.16,.42,q)
        pose = A.merge(relaxed(1,"shock"),motion_yaw=.79,root_y=.14+.05*q,
                       reach={"l":(-.29,-.63),"r":(.31,-.65)})
        cast.actor("BEN",(-.07,.65,z),pose,angle=.26*math.sin(math.pi*p),load=load,shadow=False)
        for j in range(6):
            direction = -1 if j%2 else 1
            offset = max(0,p-.047*j)
            plank = (direction*(.48+.23*offset+.034*j),.37+.11*j,max(.08,2.80-3.07*offset**2))
            x,y,s,depth = cast.view.project(plank)
            if depth > .15:
                c.save()
                c.translate(x,y)
                c.rotate(direction*(.44+offset*2.4)+j*.32)
                box(c,-s*.09,-s*.016,s*.18,s*.032,"ac7a58",s*.009)
                line(c,((-s*.071,-s*.003),(s*.067,-s*.003)),"c89a75",s*.004)
                c.restore()
        dust(c,cast.view,p,falling=True)
        return
    if stage in {"broken_table","dad"}:
        cast.actor("BEN",(-.53,-.13,0),A.merge(A.crouch(1,"sad",hands={"l":(-.19,-.37),"r":(.05,-.59)}),look=(.52,.64)),load=load)
        if action != "impact":
            pose = A.merge(relaxed(-.42,"sad"),reach={"l":(-.25,-.52),"r":(.19,-.40)})
            if action == "timber":
                bend = smooth(p/.38)*(1-.85*smooth((p-.43)/.48))
                pose.update(root_y=.25*bend,root_x=.06*bend,lean=-.40*bend,
                            face_yaw=-.40,look=(-.6,.20+.40*bend))
                pose["reach"] = {"l":(-.24-.08*bend,-.51+.38*bend),
                                 "r":(.18,-.39+.24*bend)}
                if p < .42:
                    x,y,s,_ = cast.view.project((.72,-.44,.035))
                    tool(c,(x,y),s*METRES["DAD"],"timber")
            point = (1.01,.22,0) if action=="timber" else (1.06,-.36,0)
            dad,h = cast.actor("DAD",point,pose,pajamas=True)
            if action != "timber" or p >= .42:
                tool(c,dad["hands"]["l"],h,"timber")
        dust(c,cast.view,p)
        return
    if stage == "whisper":
        cast.actor("MOM",(1.47,-.20,0),A.merge(relaxed(-1,"sad"),look=(-.54,.44)))
        cast.actor("LILY",(.50,-.22,0),
                   A.merge(A.talk(t,1,.38),emo="confused",mouth=.12+.28*abs(math.sin(t*7))))
        return
    if stage == "new_table":
        if action=="crooked":
            a,b,d,e = [mark(cast.view,point) for point in
                       ((-.94,.62,.79),(.92,.80,.745),(.92,.80,.691),(-.94,.62,.735))]
            poly(c,(a,b,d,e),"a87349")
            line(c,(a,b),"cea076",5)
            line(c,((mix(a[0],b[0],.13),mix(a[1],b[1],.13)+5),
                    (mix(a[0],b[0],.65),mix(a[1],b[1],.65)+7)),"c19167",2)
        ben,h = cast.actor("BEN",(-1.04,-.16,0),A.merge(A.offer(1,-.51,.29),emo="happy"),bag=False)
        dad,hd = cast.actor("DAD",(1.11,.03,0),
            A.merge(relaxed(-1,"happy"),reach={"l":(-.25,-.54-.10*math.sin(t*8)),"r":(.20,-.43)}))
        tool(c,dad["hands"]["l"],hd,"hammer")
        return
    if stage in {"garage","mat","phone","wall","sleep_side"}:
        if action == "sleep":
            feet = (-6.14,-.77,.16)
            head = (-6.15,.82,.29)
            fx,fy = mark(cast.view,feet)
            hx,hy = mark(cast.view,head)
            angle = math.atan2(hx-fx,fy-hy)
            cast.actor("BEN",feet,A.merge(relaxed(0,"sad"),blink=1),angle=angle,
                       load=load,shadow=False,length_px=math.hypot(hx-fx,hy-fy)/.85)
            return
        seat = (-6.13,.12,.069)
        phone = action in {"text","no_reply","alone"}
        pose = A.merge(relaxed(.08,"sad"),look=(.55,.55),
                       reach={"l":(-.25,-.05),"r":(.25,-.05)})
        if phone:
            pose["reach"]["r"] = (.24,-.39 if action=="no_reply" else -.33)
        if action == "listen":
            pose.update(look=(1,.1),face_yaw=.50)
        if action == "star":
            pose.update(look=(-.38,.64),reach={"l":(-.21,-.33),"r":(.27,-.040)})
        loose_pack(c,cast.view,(-6.12,.40,.68),-.10,size=.99)
        x,y,ppm,depth = cast.view.project(seat)
        h = ppm*METRES["BEN"]
        floor_y = y+.162*h
        pose = K.seated_pose((x,y),floor_y,h,pose)
        pose.update(motion_yaw=.06,seat_contact=.05,
                    ankles={"l":(-.177,-.055),"r":(.185,-.083)})
        cast.ground_shadow(seat,.45,.29)
        rig,h = cast.attached("BEN",(x,floor_y),depth,h,pose,bag=False)
        x,y = rig["collar"]
        for sign in (-1,1):
            line(c,((x+sign*.080*h,y+.035*h),(x+sign*.068*h,y+.19*h)),"b8a270",.016*h)
        if phone:
            prop_phone(c,rig["hands"]["r"],h*.61,
                       {"text":"Sorry. Old news.","no_reply":"No new messages","alone":"No messages"}[action])
        elif action == "star":
            star(c,*rig["hands"]["l"],h*.033)
        elif action == "birthday":
            x,y,s,_ = cast.view.project((-5.50,-.39,.159))
            K.halo(c,x,y,.38*s,.31*s,"ffd889",.25+.04*math.sin(t*12))


def bus_basis(pose):
    # Fallback for a still generated before the library exported the bus marks.
    tilt = pose.get("tilt",19)
    pitch = math.radians(tilt)
    heading = math.radians(84)
    z = 4.35+.51*(1-math.cos(pitch))-2.82*math.sin(pitch)
    lip = .83+.012*max(0,17-tilt)
    underside = (4.35-z+lip*math.sin(pitch))/math.cos(pitch)
    y = 3.71-math.sin(heading)*(lip*math.cos(pitch)+underside*math.sin(pitch))+math.cos(heading)*1.23
    return (3.72,y,z), heading, pitch


def bus_world(stage, local):
    cfg = PLATES[stage]
    if cfg["variant"] == "normal":
        origin,heading,pitch = (.7,.96,4.35),0,0
    else:
        origin,heading,pitch = bus_basis(cfg)
    x,y,z = local
    along = x*math.cos(pitch)+z*math.sin(pitch)
    return (origin[0]+along*math.cos(heading)-y*math.sin(heading),
            origin[1]+along*math.sin(heading)+y*math.cos(heading),
            origin[2]+z*math.cos(pitch)-x*math.sin(pitch))


def bus_mark(stage, anchors, name, local):
    if name in anchors and "world" in anchors[name]:
        return tuple(anchors[name]["world"])
    return bus_world(stage,local)


def kid_head(c, x, y, r, t, *, lily=False, pose="scared"):
    if r < 1:
        return
    c.save()
    c.translate(x,y)
    c.scale(r,r)
    fill = cairo.RadialGradient(-.34,-.52,.06,-.04,-.08,1.23)
    fill.add_color_stop_rgb(0,.28,.27,.32)
    fill.add_color_stop_rgb(.50,.115,.10,.13)
    fill.add_color_stop_rgb(1,.035,.028,.052)
    c.set_source(fill)
    c.arc(0,0,1,0,math.tau)
    c.fill()
    if lily:
        for sign in (-1,1):
            tiny_oval(c,sign*.64,-.73,.28,.26,"5e4339")
    blink = .14 if t%4.23 < .12 else 1
    for sign in (-1,1):
        tiny_oval(c,sign*.29,-.04,.093,.153*blink,"fffaed")
        tiny_oval(c,sign*.55,.24,.13,.072,"cd8899")
    c.set_source_rgb(*I.C("fff3e8"))
    c.set_line_width(.060)
    c.arc(0,.48,.14,math.pi*1.17,math.pi*1.85)
    c.stroke()
    c.restore()


def bus_transform(stage, anchors):
    coordinates = (
        ("rear_lower_left",(-6.09,-.36,2.02)),
        ("rear_lower_right",(-6.09,.36,2.02)),
        ("rear_upper_left",(-6.09,-.36,2.67)),
    )
    if not all(key in anchors and "world" in anchors[key] for key,_ in coordinates):
        return lambda local: bus_world(stage,local)
    origin,side,upper = (bus_mark(stage,anchors,key,coords) for key,coords in coordinates)
    right = unit(tuple(b-a for a,b in zip(origin,side)))
    up = unit(tuple(b-a for a,b in zip(origin,upper)))
    along = cross(right,up)

    def world(local):
        x,y,z = local
        return tuple(o+(x+6.09)*a+(y+.36)*b+(z-2.02)*d
                     for o,a,b,d in zip(origin,along,right,up))

    return world


def bus_windows(c, view, stage, anchors, t, *, number=20, special=False):
    # The emergency-window matte clips the child to the actual angled glass.
    world = bus_transform(stage,anchors)
    center = world((-2,0,2.50))
    eye = tuple(a-b for a,b in zip(view.eye,center))
    for side in (() if stage=="rear_window" else (-1,1)):
        near = world((-2,side,2.5))
        outward = tuple(a-b for a,b in zip(near,center))
        if dot(eye,outward)<=0:
            continue
        seats = [(i,0) for i in range(10)]
        if side==-1:
            seats = [(0,0),(1,-.16),(1,.16),(2,0),(3,0),(4,-.16),(4,.16),(5,0),(6,0),(9,0)]
        # The tenth child on the rear half is Lily, visible in the door glass.
        capacity = min(len(seats),(max(0,number-1)+(side==1))//2)
        for i,offset in seats[:capacity]:
            along = -5.38+i*.97
            across = side*1.315
            point = world((along+offset,across,2.58))
            x,y,s,z = view.project(point)
            if z <= .1:
                continue
            c.save()
            clip_world(c,view,[world((along+dx,across,2.47+dy))
                               for dx,dy in ((-.37,-.35),(.37,-.35),(.37,.35),(-.37,.35))])
            kid_head(c,x,y,s*.122,t+i*.69)
            c.restore()
    if not special:
        return
    rear = bus_mark(stage,anchors,"rear_head",(-6.09,0,2.36))
    x,y,s,depth = view.project(rear)
    front = world((-4.90,0,2.36))
    if depth <= 0 or dot(tuple(a-b for a,b in zip(view.eye,rear)),
                         tuple(a-b for a,b in zip(rear,front)))<=0:
        return
    corners = [
        bus_mark(stage,anchors,name,point) for name,point in (
            ("rear_lower_left",(-6.09,-.36,2.02)),("rear_lower_right",(-6.09,.36,2.02)),
            ("rear_upper_right",(-6.09,.36,2.67)),("rear_upper_left",(-6.09,-.36,2.67)))]
    c.save()
    clip_world(c,view,corners)
    kid_head(c,x,y,s*.177,t,lily=True)
    sx,sy = mark(view,bus_mark(stage,anchors,"rear_star",(-6.09,-.22,2.28)))
    tiny_oval(c,sx+s*.025,sy+s*.034,s*.040,s*.041,"bf8d72")
    star(c,sx,sy,s*.059)
    c.restore()


def draw_axe(c, hand, height, angle):
    c.save()
    c.translate(*hand)
    c.scale(height/395,height/395)
    axe(c,(0,0),angle)
    c.restore()


def ride_bumper(c, cast, anchors, p, *, board=False, carrying=False, climbing=False):
    stage = cast.shot.stage
    if cast.shot.action=="reveal":
        sign = 1 if cast.view.eye[0]<3.7 else -1
        name = "bumper_seat_left" if sign==1 else "bumper_seat_right"
        seat = bus_mark(stage,anchors,name,(-6.16,.77*sign,.905))
    else:
        seat = bus_mark(stage,anchors,"bumper_seat",(-6.16,0,.905))
    if carrying:
        # Sit towards the exposed end, with the knees tucked under the chest.
        edge = bus_mark(stage,anchors,"bumper_seat_left",(-6.16,.77,.905))
        seat = tuple(mix(a,b,.94) for a,b in zip(seat,edge))
    base = (seat[0], seat[1]-(.13 if carrying else .53), max(4.369,seat[2]-.30))
    blend = smooth(p/.37) if board else 1
    foot = (mix(2.49,base[0],blend),mix(-2.85,base[1],blend),base[2])
    seat = (seat[0],seat[1],mix(4.42,seat[2],blend))
    if board:
        foot = (foot[0],foot[1],mix(4.369,base[2],blend))
    direction = 1 if cast.view.eye[0]<3.7 else -1
    origin = (mix(foot[0],seat[0],blend),mix(foot[1],seat[1],blend),foot[2])
    offset = tuple(axis*.095 for axis in (*cast.stance_right[:2],0))
    feet = {side:tuple(v+sign*d for v,d in zip(foot,offset))
            for side,sign in (("l",-1),("r",1))}
    x,y,ppm,_ = cast.view.project(origin)
    sx,sy = mark(cast.view,seat)
    h = ppm*METRES["BEN"]
    reach = {side:((sx-x)/h+sign*.17,(sy-y)/h-.016)
             for side,sign in (("l",-1),("r",1))}
    if carrying:
        grip = bus_mark(stage,anchors,"bumper_seat",(-6.16,0,.905))
        gx,gy = mark(cast.view,tuple(mix(a,b,.56) for a,b in zip(seat,grip)))
        near = "l" if gx > sx else "r"
        far = "r" if near == "l" else "l"
        side = 1 if near == "l" else -1
        spread = 1+.14*PACK_VOLUME
        reach = {near:((sx-x)/(h*spread)-side*.22,(sy-y)/h-.244),
                 far:((gx-x)/(h*spread),(gy-y)/h-.026)}
        direction = side
    pose = A.merge(relaxed(.52*direction,"scared"),face_yaw=-.23*direction,reach=reach)
    if climbing:
        pose.update(head_x=.085,face_yaw=.40,headk=.94)
    if carrying:
        cast.c.save()
        cast.c.rectangle(-W,-H,3*W,H+sy+.035*h)
        cast.c.clip()
    result = cast.actor("BEN",origin,pose,seat=seat,feet=feet,load=1,tagged=not carrying,
                        foreground_arm=near if carrying else None)
    if carrying:
        cast.c.restore()
    return result


@lru_cache(maxsize=4)
def crowd_sprite(palette):
    sf=I.surf(32,46)
    ctx=cairo.Context(sf)
    colors=("bd7a68","8a9870","b99161","8e7884")
    char=I.Ch("CROWD",colors[palette])
    I.draw_char(ctx,char,16,45,40,relaxed((.62,.32,-.37,.07)[palette],"scared"))
    return sf


def bank_crowd(c, cast, t):
    view = cast.view
    rows = []
    rng = random.Random(91)
    # The crowd fans out along the western bank, with winding gaps.
    bank = cast.shot.stage=="bank"
    cx,cy = (-22.4,-1.8) if bank else (13.65,5.29)
    groups = ((-.83,.18,.31,.52),(-.27,-.44,.26,.35),
              (.27,.43,.28,.39),(.78,-.12,.24,.61),(.12,-.78,.18,.27))
    if not bank:
        cx += .8
        cy -= .3
        groups = ((-.88,.35,.22,.40),(-.43,-.38,.26,.28),(-.02,.64,.20,.27),
                  (.37,-.18,.21,.40),(.85,.36,.17,.28),(.78,-.86,.21,.19))
    for i in range(300 if bank else 138):
        gx,gy,wx,wy = groups[i%len(groups)]
        a = rng.uniform(0,math.tau)
        radius = rng.random()**.58
        x = cx+4.4*(gx+wx*radius*math.cos(a))
        y = cy+2.5*(gy+wy*radius*math.sin(a))
        sx,sy,s,z = view.project((x,y,4.35))
        if z > 0 and -140 < sx < W+140 and 0 < sy < H+140:
            rows.append((z,sx,sy,s,i,i//25))

    def person(x,y,h,palette):
        c.save()
        c.translate(x,y)
        c.scale(h/40,h/40)
        c.set_source_surface(crowd_sprite(palette),-16,-45)
        c.paint()
        c.restore()

    for _,x,y,s,i,j in sorted(rows,reverse=True):
        h = s*(1.49+.185*math.sin(i*17+j*13))
        c.set_source_rgba(.25,.22,.24,.27)
        I.ell(c,x+h*.075,y+h*.008,h*.22,h*.046)
        c.fill()
        person(x,y,h,(i*7+j)%4)
        if i%29==0:
            person(x+h*.075,y-h*.67,h*.52,(i+2)%4)


def news(c, view, t):
    x,y,s,z = view.project((5.1,-2.40,12.2))
    if z <= 0 or not (130<y<520 and 320<x<1500):
        x,y,s = 1320,260,108
    x += 18*math.sin(t*.72)
    y += 10*math.cos(t*1.1)
    scale = I.clamp(s/240,.19,.39)
    K.helicopter(c,x,y,scale,rotor_t=t,door_open=False)
    box(c,x-122*scale,y+54*scale,244*scale,90*scale,"ab4b49",9*scale)
    label(c,"LIVE",x,y+118*scale,72*scale,"fff0d4")


def bridge(c, cast, anchors, action, p, t):
    stage = cast.shot.stage
    view = cast.view
    if action in {"reveal","brace","counter","lily_window","sticker","hanging","tip",
                  "crash","counterweight","follow","riding"}:
        bus_windows(c,view,stage,anchors,t,special=action not in {"follow","crash"})
    if action in {"reveal","brace","counter"}:
        ride_bumper(c,cast,anchors,p)
    if action in {"axe_run","reveal"}:
        jay,h = cast.walk("JAY",(-3.6,-2.33,4.377),(1,0,0),(2.7 if action=="axe_run" else 1.7)*p,
                          run=True,emotion="scared")
        draw_axe(c,jay["hands"]["r"],h*.85,2.18+.15*math.sin(t*8))
        return
    if action == "riding":
        return
    if action == "follow":
        cast.walk("BEN",(-6.75,.12,4.379),(1,0,0),2.28*p,load=1,emotion="neutral")
        return
    if action == "burst":
        center = bus_mark(stage,anchors,"tire_hub",(4.28,-1.18,.51))
        x,y,s,_ = view.project(center)
        blowout(c,x,y,s,p)
        return
    if action in {"crowd","still_crowd","news","hush"}:
        bank_crowd(c,cast,t)
        if action in {"news","hush"}:
            news(c,view,t)
        return
    if action == "decide":
        bumper_carry(c,cast,anchors,p)
        return
    if action in {"hesitate","jay_arrives","meet","pillars","heavy","right_place"}:
        ben = cast.actor("BEN",(-.79,-1.49,4.377),A.merge(relaxed(-.31,"scared"),look=(-.41,.18)),load=1)
        if action == "jay_arrives":
            cast.walk("JAY",(-4.0,-1.85,4.377),(1,0,0),1.38*p,run=True,emotion="scared")
        elif action != "hesitate":
            pose = A.merge(relaxed(1,"scared"),reach={"l":(-.16,-.42),"r":(.32,-.62)})
            if action in {"pillars","right_place"}:
                pose.update(reach={"l":(-.17,-.41),"r":(.43,-.61)})
            cast.actor("JAY",(-2.22,-1.60,4.377),pose)
        return
    if action == "crossing":
        cast.walk("BEN",(-3,-2.18,4.377),(0,1,0),3.42*p,emotion="scared",load=1)
        return
    if action == "last_step":
        cast.walk("BEN",(3,-2.96,4.377),(0,1,0),2.02*p,emotion="scared",load=1)
        return
    if action == "counterweight":
        ride_bumper(c,cast,anchors,p,board=True)
        return
    if action.startswith("evacuate") or action == "lily_last":
        world = bus_transform(stage,anchors)
        def door_quad(vertices):
            return [mark(view, world(vertex)) for vertex in vertices]
        # The opening occupies the rear door footprint. The swung door
        # appears edge-on to the left of the rescue route.
        poly(c,door_quad([(-6.105,-.52,1.04),(-6.105,.52,1.04),
                         (-6.105,.52,2.86),(-6.105,-.52,2.86)]),"34343a")
        poly(c,door_quad([(-6.105,.52,1.04),(-6.88,.57,1.07),
                         (-6.88,.57,2.84),(-6.105,.52,2.86)]),"d6a036")
        poly(c,door_quad([(-6.15,.53,2.01),(-6.82,.58,2.01),
                         (-6.82,.58,2.68),(-6.15,.53,2.68)]),"8eb3bf")
        ben,h = ride_bumper(c,cast,anchors,p,climbing=True)
        seat = bus_mark(stage,anchors,"bumper_seat",(-6.16,0,.905))
        if action == "lily_last":
            who,shift = "LILY",p
        else:
            who = "EXTRA"
            batch = int(action[-1])-1
            count = (6,7,6)[batch]
            remaining = 20-sum((6,7,6)[:batch])-int(p*count)
            bus_windows(c,view,stage,anchors,t,number=remaining,special=False)
            shift = (p*count)%1
        depth = view.project(seat)[3]
        bx,by = ben["collar"]
        child_h = h*(.76 if who=="LILY" else .78)
        # The near shoe stays on the shoulder while the other leg clears
        # the pack. The upper hand takes weight before the planted step.
        shoulder = (bx-.106*h,by+.008*h)
        back = (bx-.17*h,by-.309*h)
        descend = smooth((shift-.65)/.35)
        cross = smooth((shift-.10)/.56)
        root = (bx+h*mix(mix(-.19,-.36,cross),-.72,descend),
                by+h*mix(mix(-.27,-.115,cross),.65,descend))
        def local(point):
            return ((point[0]-root[0])/child_h,(point[1]-root[1])/child_h)
        def blend_point(a,b,q):
            return tuple(mix(v,w,q) for v,w in zip(a,b))
        contact = smooth(shift/.23)*(1-smooth((shift-.62)/.24))
        brace = smooth((shift+.05)/.20)*(1-smooth((shift-.73)/.14))
        shoe = blend_point((.12,-.045),local(shoulder),contact)
        back_step = blend_point((-.11,-.10),local((bx-.17*h,by-.355*h)),
                                1-smooth((shift-.21)/.34))
        press = smooth((shift-.51)/.20)
        grip = blend_point(back,(bx-.137*h,by+.029*h),press)
        hand = blend_point((.13,-.24),local(grip),brace)
        pose = A.merge(A.crouch(-.45,"scared",hands={"l":(-.22,-.28),"r":hand}),
                       root_y=.32,lean=.36-.19*descend,ankles={"l":(back_step[0],back_step[1]-I._SOLE),
                                                   "r":(shoe[0],shoe[1]-I._SOLE)})
        if who=="LILY" and shift>.76:
            cradle = smooth((shift-.76)/.24)
            settle_root, settle_pose, _ = lily_hold(ben,h,-1)
            root = blend_point(root,settle_root,cradle)
            child_h = mix(child_h,.70*h,cradle)
            for key in ("root_y","lean"):
                pose[key] = mix(pose[key],settle_pose[key],cradle)
            for key in ("reach","ankles"):
                for side in ("l","r"):
                    pose[key][side] = blend_point(pose[key][side],settle_pose[key][side],cradle)
        rider,hr = cast.attached(who,root,depth,child_h,pose,
                                 angle=-.32*smooth((shift-.76)/.24) if who=="LILY" else 0)
        if who=="LILY":
            star(c,*rider["hands"]["r"],hr*.032)
        return
    if action in {"first","second"}:
        strap_insert(c,view,anchors,stage,p,action=="second")
        return
    if action in {"caught","straps","cut","on_chest","star_fist"}:
        rescue(c,cast,anchors,action,p,t)
        return
    if action == "water":
        splash(c,view,p)
        return
    if action == "empty_bus":
        arc = 2.41*math.sin(math.pi*p*.70)
        path = (2.43+.69*p,3.37+3.33*p,6.1-3.22*p*p)
        point = tuple(x+axis*arc for x,axis in zip(path,view.right))
        loose_pack(c,view,point,.22+.63*p,size=1.22)


def lily_hold(ben, h, side):
    x,y = ben["collar"]
    pose = A.merge(A.crouch(-side*.32,"scared"),root_y=.06,lean=-side*.05,
                   reach={"l":(-.08,-.48),"r":(.11,-.50)},
                   ankles={"l":(-.10,-.085),"r":(.12,-.14)})
    return (x+side*.086*h,y+.438*h),pose,side*.32


def carry_lily(c, cast, ben, h, side):
    root,pose,angle = lily_hold(ben,h,side)
    girl,hg = cast.attached("LILY",root,8,h*.70,pose,angle=angle)
    star(c,*girl["hands"]["r"],hg*.035)


def paint_cradle_arm(c, layer, ben, h):
    shoulder,elbow,hand = ben["foreground_arm"]
    c.push_group()
    line(c,(shoulder,elbow), "ffffff",.092*h)
    line(c,(elbow,hand), "ffffff",.081*h)
    oval(c,*hand,.039*h,.039*h,"ffffff")
    mask = c.pop_group()
    c.set_source(layer)
    c.mask(mask)


def bumper_carry(c, cast, anchors, p, *, straps=False):
    c.push_group()
    ben,h = ride_bumper(c,cast,anchors,p,carrying=True)
    layer = c.pop_group()
    c.set_source(layer)
    c.paint()
    runs = ()
    x,y = ben["collar"]
    hook = mark(cast.view,bus_mark(cast.shot.stage,anchors,"bumper_hook",(-6.14,-.97,.816)))
    side = -1 if hook[0] > x else 1
    if straps:
        runs = [((x-side*.102*h,y+(.108+i*.085)*h),(hook[0],hook[1]+i*.035*h))
                for i in range(2)]
        for i,(start,end) in enumerate(runs):
            cut_strap(c,start,end,max(4,.027*h),None,slack=h*(.111+i*.043))
    carry_lily(c,cast,ben,h,side)
    paint_cradle_arm(c,layer,ben,h)
    return runs


def strap_insert(c,view,anchors,stage,p,second):
    hook = mark(view,bus_mark(stage,anchors,"bumper_hook",(-6.14,-.97,.816)))
    strap = (hook[0]-215,hook[1]-117+second*22), (hook[0],hook[1]+second*17)
    a,b = strap
    contact = webbing_point(a,b,9,.5)
    if second:
        cut_strap(c,(a[0],a[1]-22),(b[0],b[1]-17),8,1)
    cut_strap(c,a,b,9,smooth((p-.47)/.36) if p>=.47 else None)
    h = 297
    angle = mix(-.82,-1.98,smooth(p/.47))+.35*smooth((p-.49)/.51)
    cx,cy = contact
    co,si = math.cos(angle),math.sin(angle)
    edge_x,edge_y = 46*h/395,-101*h/395
    grip = (cx-(edge_x*co-edge_y*si)+15*(1-smooth(p/.47)),
            cy-(edge_x*si+edge_y*co)-80*(1-smooth(p/.47))+56*smooth((p-.47)/.53))
    # The insert sees the near sleeve entering from the right edge.
    gx,gy = grip
    cuff = (gx+15,gy+3)
    line(c,((gx+365,gy+29),(gx+61,gy+21),cuff),"364a31",28)
    line(c,((gx+365,gy+27),(gx+61,gy+18),cuff),"68885a",23)
    draw_axe(c,grip,h,angle)
    oval(c,gx+2,gy+2,8.7,9.0,"ad7354")
    if .46<p<.57:
        for angle in (-2.1,-1.4,-.7,.9,1.48):
            line(c,(contact,(cx+18*math.cos(angle),cy+18*math.sin(angle))),"cbb399",1.2)


def rescue(c, cast, anchors, action, p, t):
    stage = cast.shot.stage
    view = cast.view
    z = 4.379
    if action in {"on_chest","star_fist"}:
        base = (3.54,-.31,z)
        for i in range(7):
            q = i/6
            cast.ground_shadow((mix(2.20,3.54,q),mix(-.20,-.31,q),z),.22,.25)
        c.push_group()
        ben,h = cast.actor("BEN",base,A.merge(relaxed(.12,"relief"),
                           reach={"l":(.045,-.348),"r":(.25,-.345)}),
                           angle=-1.39,bag=False,shadow=False,foreground_arm="l")
        ben_layer = c.pop_group()
        c.set_source(ben_layer)
        c.paint()
        hx,hy,_ = ben["head"]
        hg = h*.78
        angle = -1.04
        face = (hx+.282*h,hy-.086*h)
        root = (face[0]-.81*hg*math.sin(angle),face[1]+.81*hg*math.cos(angle))
        girl,hg = cast.attached("LILY",root,8,hg,
                                A.merge(relaxed(.18,"relief"),root_y=.04,
                                        reach={"l":(-.16,-.50),"r":(.18,-.57)}),angle=angle)
        paint_cradle_arm(c,ben_layer,ben,h)
        star(c,*girl["hands"]["r"],hg*.039)
        return
    straps = bumper_carry(c,cast,anchors,p,straps=True)
    if action == "caught":
        # Split the deck from the near edge toward the loaded rear wheel.
        points = [(2.6,-3.58,z),(2.84,-2.66,z),(2.74,-2.35,z),
                  (3.15,-1.58,z),(3.00,-1.18,z),(3.52,-.36,z),(3.56,.50,z)]
        crack(c,[mark(view,v) for v in points],6+6*smooth(p/.8))
        crack(c,[mark(view,v) for v in (points[3],(2.73,-1.48,z),(2.45,-.99,z))],5)
    a,b = straps[0]
    hit = (mix(a[0],b[0],.5),mix(a[1],b[1],.5))
    depth = view.project((3.7,-.64,z))[3]
    jh = METRES["JAY"]*view.focal/depth
    side = 1 if b[0] > a[0] else -1
    jx,jy = hit[0]+side*.48*jh,hit[1]+.48*jh
    reach = {"l":(-.18,-.38),"r":(.18,-.44)}
    jay,jh = cast.attached("JAY",(jx,jy),depth,jh,A.merge(relaxed(-.12,"scared"),reach=reach))
    draw_axe(c,jay["hands"]["l"],jh,2.29)


def grocery(c, hand,h):
    x,y = hand
    poly(c,((x-.11*h,y+.04*h),(x+.09*h,y+.04*h),(x+.065*h,y+.25*h),
            (x-.091*h,y+.25*h)),"b48d66")
    line(c,((x-.083*h,y+.071*h),(x-.059*h,y-.03*h),(x+.044*h,y-.03*h),
            (x+.063*h,y+.046*h)),"876749",.010*h)
    for i,color in enumerate(("688467","bc7960","e0bb72")):
        oval(c,x+(.058*i-.061)*h,y+.055*h,.033*h,.025*h,color)



def market_shelves(c,view):
    rng = random.Random(23)
    for center in (-1.90,.36,1.96):
        for row in range(4):
            z = .054+row*.415
            x0,x1 = center-.600,center+.600
            panel = [mark(view,v) for v in ((x0,1.968,z+.388),(x1,1.968,z+.388),
                                            (x1,1.968,z),(x0,1.968,z))]
            poly(c,panel,"73533d")
            for j in range(5):
                xx = mix(x0,x1,(j+.52)/5.05)
                x,y,s,_ = view.project((xx,1.962,z+.022))
                color = rng.choice(("bc6248","dfb364","78915c","d4bd83","83a4a0"))
                if row==0:
                    box(c,x-.105*s,y-.047*s,.21*s,.053*s,"9d6b46",.007*s)
                    for k,offset in enumerate((-.063,0,.061)):
                        yy = y-s*(.084+.029*(k%2))
                        oval(c,x+offset*s,yy,.040*s,.038*s,color)
                        line(c,((x+offset*s,yy-.034*s),(x+(offset+.009)*s,yy-.050*s)),
                             "586641",.007*s)
                    line(c,((x-.091*s,y-.008*s),(x+.091*s,y-.008*s)),"c79563",.010*s)
                elif row==1:
                    for k in (-1,1):
                        xx = x+k*.050*s
                        box(c,xx-.045*s,y-.127*s,.091*s,.128*s,color,.016*s)
                        oval(c,xx,y-.127*s,.046*s,.014*s,"c5beb0")
                        box(c,xx-.040*s,y-.097*s,.080*s,.053*s,"f0dfb7",.005*s)
                        oval(c,xx,y-.069*s,.019*s,.014*s,color)
                elif row==2:
                    box(c,x-.043*s,y-.203*s,.086*s,.199*s,color,.022*s)
                    box(c,x-.019*s,y-.223*s,.038*s,.041*s,"e3dab0",.007*s)
                    line(c,((x-.030*s,y-.104*s),(x+.030*s,y-.104*s)),"f3e3be",.044*s)
                else:
                    box(c,x-.094*s,y-.151*s,.188*s,.151*s,color,.009*s)
                    box(c,x-.061*s,y-.116*s,.123*s,.061*s,"eddbb2",.006*s)
                    oval(c,x,y-.087*s,.026*s,.019*s,color)

def montage(c, cast, action, p, t):
    if action in {"groceries","bag_handoff","cole"}:
        market_shelves(c,cast.view)
        cole,h = cast.actor("COLE",(1.03,-.02,0),A.merge(relaxed(-.52,"happy"),
                            reach={"l":(-.18,-.49),"r":(.23,-.37)}))
        x,y = cole["hands"]["r"]
        line(c,((x,y),(x+h*.02,y+h*.36)),"62463d",h*.035)
        if action=="groceries":
            ben,h = cast.walk("BEN",(-1.20,-.27,0),(1,0,0),.93*p,bag=False,emotion="happy")
        else:
            ben,h = cast.actor("BEN",(-.23,-.27,0),A.merge(relaxed(.47,"happy"),
                               reach={"l":(-.16,-.40),"r":(.24,-.47)}),bag=False)
        grocery(c,ben["hands"]["r" if action!="groceries" else "l"],h)
    elif action == "truth":
        cast.actor("PRINCIPAL",(1.12,.74,0),A.merge(relaxed(-1,"neutral"),look=(-.46,0)))
        cast.actor("BEN",(-.47,-.14,0),A.merge(A.talk(t,1,.66),emo="sad"),bag=False)
    elif action == "volcanoes":
        cast.actor("BEN",(-.85,.15,0),A.merge(relaxed(1,"happy"),look=(.5,.39)),
                   seat=(-.85,.43,.46),bag=False)
        cast.actor("JAY",(.81,.15,0),A.merge(A.offer(-1,-.51,.24),emo="happy"),
                   seat=(.81,.43,.46))
        for i in (-1,1):
            x,y,s,_ = cast.view.project((i*.31,.91,.78))
            poly(c,((x-.19*s,y),(x-.073*s,y-.23*s),(x+.084*s,y-.22*s),(x+.19*s,y)),"a18065")
            oval(c,x,y-.224*s,.071*s,.026*s,"69514b")
            line(c,((x,y-.22*s),(x+.013*s,y-.149*s),(x+.060*s,y-.088*s)),"bf6050",.029*s)
    else:
        interval = {"piggyback":(0,.70),"throne":(.70,1.12),
                    "final":(1.12,2.05),"arrival":(2.05,2.82)}[action]
        origin = (-1.49,-.13,0)
        direction = (.94,-.341,0)
        d = mix(*interval,p)
        point = tuple(x+axis*d for x,axis in zip(origin,direction))
        depth = cast.view.project(point)[3]
        ben,h = cast.walk("BEN",origin,direction,d,load=0,bag=True,replacement=True,
                          emotion="happy",yaw=.44,
                          reach={"l":(-.198,-.535),"r":(.201,-.535)})
        bx,by = ben["collar"]
        hg = .80*h
        # Straddle the shoulder line. Lily's ankles drop to the front,
        # above Ben's palms, while the ball of his head stays in the gap.
        rider_x,rider_y = bx,by+.19*h
        pose = K.seated_pose((bx,by-.089*h),rider_y,hg,
                             A.merge(relaxed(.08,"happy"),
                             reach={"l":(-.22,-.47),"r":(.22,-.50)}))
        pose.update(motion_yaw=.08,ankles={"l":(-.250,-.040),"r":(.250,-.040)},
                    seat_contact=.54)
        hx,hy,r = ben["head"]
        c.save()
        c.rectangle(0,0,W,H)
        c.new_sub_path()
        c.arc(hx,hy,r*.985,0,math.tau)
        for hand in ben["hands"].values():
            c.new_sub_path()
            c.arc(*hand,.023*h,0,math.tau)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.clip()
        girl,_ = cast.attached("LILY",(rider_x,rider_y),depth,hg,pose)
        c.restore()
        if action in {"final","arrival"}:
            star(c,bx-h*.064,by+.17*h,h*.022)


def render(frame, shot, u, t, preview, motion):
    duration = max(1,shot.stop-shot.start-1)
    p = (frame-shot.start)/duration
    stage = shot.stage
    config = PLATES[stage]
    # A move shared by consecutive crossing cuts never jumps back to frame one.
    plate_p = (p*.5 if shot.action=="crossing" else .5+p*.5) if stage=="pilasters" else p
    if shot.action == "repair":
        plate_p = 0
    if shot.action == "silence":
        plate_p = .25+p*.44
    sample = 1+round(plate_p*(config["frames"]-1))
    view = view_at(stage,sample)
    anchors = metadata(stage)["frames"][str(sample)]
    scale = .25 if preview else 1
    surface = I.surf(round(W*scale),round(H*scale))
    surface.set_device_scale(scale,scale)
    c = cairo.Context(surface)
    rigs = {}
    # Very short still moves are registered with the plate and every cast layer.
    zoom = 1.018+min(.095,.034*u) if config["frames"]==1 else 1+.008*p
    if shot.action in {"star_fist","star","clip","straps"}:
        zoom += .10
    if shot.action == "repair":
        zoom += min(.085,.027*u)
    if shot.action == "last_step":
        zoom += .20
    cx,cy = (1020 if shot.action == "last_step" else 960)+shot.drift*min(11,3*u),540
    if shot.action in {"star_fist","star"}:
        cy = 625
    frames = {
        "c10_n1_02": (1.47,943,570), "c10_n3_01": (1.04,935,660),
        "c09_n2_02": (1.00,980,501), "c11_n3_02": (1.10,931,495),
        "c01_n1_02": (1.68,1450,590), "c01_n2_01": (1.14,1050,575),
        "c01_n2_02": (1.10,965,525), "c01_n3_02": (1.62,1010,487),
        "c01_n3_03": (1.33,1190,592),
        "c09_n2_01": (1.18,1080,578), "c09_dad3_01": (1.20,1080,445),
        "c09_dad3_02": (1.62,540,680), "c09_n3_01": (1.015,960,562),
        "c11_n3_01": (1.20,805,457), "c11_n1_02": (1.67,416,622), "c11_n4_01": (1.71,1060,630),
        "c11_n4_03": (1.23,880,667), "c11_jay3_01": (1.17,890,550),
        "c11_ben3_01": (2.93,1170,467), "c11_jay3b_01": (1.41,820,588),
        "c11_n6_02": (1.60,633,572), "c11_n6_03": (2.00,565,491),
        "c11_n6_04": (1.55,647,618), "c11_n6_05": (1.48,680,621),
        "c12_n1_01": (1.08,1080,527), "c12_n1_02": (1.12,967,565),
        "c12_ben2_01": (1.55,695,619), "c12_n2_01": (6.19,486,660),
        "c12_n2_02": (6.81,475,693), "c12_n3_01": (1.42,770,710),
        "c12_n3_02": (2.85,879,586),
        "c13_n1_02": (1.84,690,522), "c13_n1_03": (1.54,1360,514),
        "c13_n3_02": (1.55,1050,515), "c13_n4_03": (1.29,1045,614),
        "c13_lily3_01": (1.87,807,512), "c13_n5_01": (1.24,1040,680),
        "c13_n5_02": (1.52,1290,584),
    }
    if shot.id in frames:
        factor,cx,cy = frames[shot.id]
        zoom *= factor
        cx += shot.drift*min(11,3*u)
    if shot.action=="burst" and p>.24:
        kick = (p-.24)*duration/30
        zoom *= 1+.045*math.exp(-kick*10)
        cx += 21*math.sin(kick*43)*math.exp(-kick*9)
        cy -= 20*smooth(kick/.14)
    if shot.action=="timber":
        cy += 127*smooth(p/.34)*(1-.85*smooth((p-.43)/.48))
    if shot.action=="decide":
        sample = config["frames"]
        view = view_at(stage,sample)
        anchors = metadata(stage)["frames"][str(sample)]
    camera = C.cam(cx,cy,zoom)
    c.save()
    C.apply(c,camera)
    background = plate_surface(stage,sample,preview)
    c.set_source_surface(background)
    c.get_source().set_extend(cairo.EXTEND_PAD)
    c.paint()
    if motion:
        M.begin(c)
    cast = Cast(c,view,shot,t,rigs,view_at(stage,1).right)
    room = config["set"]
    if room == "bridge":
        bridge(c,cast,anchors,shot.action,p,t)
        if ((stage in {"friends","level","rescue","swing","pilasters","approach"}
             and shot.action not in {"first","second"}) or shot.id=="c12_n1_01"):
            foreground_rail(c,view,background)
    elif room in {"store","office","lunch","school"}:
        montage(c,cast,shot.action,p,t)
    else:
        home(c,cast,shot.action,p,t)
    c.restore()
    placement = (1510,157) if shot.id=="c09_dad3_01" else BUBBLES.get(shot.action)
    dialogue(c,shot,t,rigs,camera,placement)
    return I.to_pil(surface).convert("RGB")
