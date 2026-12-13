"""Project film-local IFN rigs and contacts onto the hybrid sets."""
from dataclasses import dataclass
import math

import cairo

from bcast import A, ADULTS, HEIGHT, I, K, backpack, draw, pack_bounds, relaxed, star, tiny_box
from bfx_b import cut_strap
import autoqa
import motionqa as M

PACK_VOLUME = .48

METRES = {who: 1.45 * height / HEIGHT["BEN"] for who,height in HEIGHT.items()}


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


@dataclass(frozen=True)
class View:
    eye: tuple
    right: tuple
    up: tuple
    forward: tuple
    focal: float

    def project(self, point):
        delta = tuple(p-e for p,e in zip(point,self.eye))
        depth = dot(delta,self.forward)
        scale = self.focal/max(.01,depth)
        return 960+dot(delta,self.right)*scale, 540-dot(delta,self.up)*scale, scale, depth

    def unproject(self, x, y, depth):
        return tuple(e + depth*(f + (x-960)*r/self.focal - (y-540)*u/self.focal)
                     for e,f,r,u in zip(self.eye,self.forward,self.right,self.up))

    def screen_direction(self, point, direction):
        tip = tuple(p+d for p,d in zip(point,direction))
        x,y,*_ = self.project(point)
        xx,yy,*_ = self.project(tip)
        return (xx-x,yy-y)


def pack_layer(c, pose, h, load, drop, tagged, *, front=False, webbing=False):
    yaw = pose.get("motion_yaw", 0)
    f = math.sin(yaw)
    spread = 1+.14*load
    torso_x = pose.get("root_x", 0)*h
    torso_y = pose.get("bob", 0)+(pose.get("root_y", 0)+(.127 if pose.get("sit") else 0))*h
    shoulder = torso_y-(.965-.30*pose.get("headk", 1))*h
    c.save()
    c.scale(spread, 1)
    c.translate(torso_x, torso_y-.36*h)
    c.rotate(pose.get("lean", 0))
    c.translate(0, shoulder-torso_y+.36*h)
    c.scale(h, h)
    if front:
        if abs(yaw)<1.65:
            width = .62+.38*abs(math.cos(yaw))
            if webbing:
                shoulder_webbing(c,f,width,load,tagged)
            else:
                backpack(c,f,width,load,True,tagged)
    else:
        M.pack(yaw,pack_bounds(f,load),pose.get("travel_facing"))
        x,y,w,bh = pack_bounds(f,load)
        y += drop
        c.move_to(x,y+bh*.33)
        c.curve_to(x,y+bh*.10,x+w*.13,y,x+w*.44,y)
        c.curve_to(x+w*.83,y,x+w,y+bh*.12,x+w,y+bh*.35)
        c.line_to(x+w,y+bh*.82)
        c.curve_to(x+w,y+bh,x+w*.81,y+bh,x+w*.53,y+bh)
        c.curve_to(x+w*.22,y+bh,x,y+bh,x,y+bh*.84)
        c.close_path()
        fill = cairo.LinearGradient(x,y,x+w,y+bh*.85)
        for at,color in ((0,"c1b589"),(.39,"8d8758"),(.72,"777347"),(1,"4b4935")):
            fill.add_color_stop_rgb(at,*I.C(color))
        c.set_source(fill)
        c.fill_preserve()
        c.set_source_rgb(*I.C("4b4835"))
        c.set_line_width(.009)
        c.stroke()
        for side in (0,1):
            pocket_x = x+w*(.01 if side==0 else .79)
            tiny_box(c,pocket_x,y+bh*.57,w*.20,bh*.31,"625d40",.042)
            K.line(c,((pocket_x+w*.04,y+bh*.63),(pocket_x+w*.16,y+bh*.63)),"bbb083",.008)
        c.move_to(x+w*.10,y+bh*.31)
        c.curve_to(x+w*.25,y+bh*.18,x+w*.75,y+bh*.18,x+w*.90,y+bh*.31)
        c.set_source_rgb(*I.C("c4b585"))
        c.set_line_width(.008)
        c.stroke()
    c.restore()


def shoulder_webbing(c, f, width, load, tagged):
    for side in (-1,1):
        if side*f > .84:
            continue
        sx = side*.083*width
        buckle = sx*(.83-.22*load)+f*.028
        cut_strap(c,(sx,-.025-.024*load),(buckle,.103),.028,None)
        cut_strap(c,(buckle,.103),(sx*(.91-.19*load)+f*.025,.187),.026,None)
        tiny_box(c,buckle-.015,.085,.031,.031,"353234",.005)
        tiny_box(c,buckle-.009,.093,.019,.010,"928681",.003)
        if tagged and (side==-1 or f<-.84):
            K.line(c,((buckle,.116),(buckle-.004,.143)),"e0d2a2",.006)
            star(c,buckle-.004,.151,.024)


class Cast:
    def __init__(self, c, view, shot, time, rigs, stance_right):
        self.c = c
        self.view = view
        self.shot = shot
        self.time = time
        self.rigs = rigs
        self.stance_right = stance_right

    def ground_shadow(self, point, width=.25, opacity=.22):
        c = self.c
        x,y,_,z = self.view.project(point)
        if z < .1:
            return
        xx,xy = self.view.screen_direction(point, (width,0,0))
        yx,yy = self.view.screen_direction(point, (0,width*.62,0))
        if abs(xx*yy-xy*yx) < .01:
            return
        import cairo
        c.save()
        c.transform(cairo.Matrix(xx,xy,yx,yy,x,y))
        paint = cairo.RadialGradient(0,0,0,0,0,1)
        paint.add_color_stop_rgba(0,.08,.055,.095,opacity)
        paint.add_color_stop_rgba(1,.08,.055,.095,0)
        c.set_source(paint)
        c.arc(0,0,1,0,math.tau)
        c.fill()
        c.restore()

    def attached(self, who, origin, depth, height, pose, **options):
        return self.actor(who,self.view.unproject(*origin,depth),pose,
                          shadow=False,length_px=height,**options)

    def actor(self, who, point, pose=None, *, seat=None, angle=0, shadow=True,
              feet=None, length_px=None, check_feet=True, pajamas=False, workwear=None, foreground_arm=None, **options):
        from bcore import speaking

        x,y,ppm,z = self.view.project(point)
        if z <= .12:
            return None
        c = self.c
        h = length_px or METRES[who]*ppm
        pose = dict(pose or relaxed())
        pose.setdefault("blink", .95 if (self.time+sum(map(ord,who))*.277)%4.77 < .11 else 0)
        if self.shot.dialogue and self.shot.line["who"] == who:
            pose["mouth"] = speaking(self.shot,self.time)
        if shadow:
            self.ground_shadow(point,.24 if seat is None else .37)
        if seat is not None:
            seat_y = self.view.project(seat)[1]
            yaw = pose.get("motion_yaw",0)
            pose = K.seated_pose((x,seat_y),y,h,pose)
            pose.update(motion_yaw=yaw,contact_frame="hybrid",plant_seated_feet=True)
            pose["root_x"] = (self.view.project(seat)[0]-x)/h
        if feet is None and not angle and shadow:
            # Camera-facing 2D actors stand over two ground anchors. The
            # billboard does not introduce tilt or a screen-space ankle drift.
            right = self.stance_right
            offset = (.084*right[0],.084*right[1],0)
            feet = {side:tuple(p+sign*d for p,d in zip(point,offset))
                    for side,sign in (("l",-1),("r",1))}
        physical_load = options.get("load",0)
        options.setdefault("pack_drop", .13*physical_load)
        options["load"] = physical_load*PACK_VOLUME
        if feet:
            spread = 1.07 if who in ADULTS else 1+.14*options.get("load",0) if who=="BEN" else 1
            ankles = {}
            for side,target in feet.items():
                ax,ay,*_ = self.view.project(target)
                ankles[side] = ((ax-x)/(h*spread), (ay-y)/h-I._SOLE)
            pose["ankles"] = ankles
        c.save()
        c.translate(x,y)
        c.rotate(angle)
        rounded_pack = who=="BEN" and physical_load>=.8 and options.get("bag",True)
        if rounded_pack:
            pack_layer(c,pose,h,options["load"],options["pack_drop"],options.get("tagged",True))
        rig = draw(c,who,0,0,pose,scale=h/HEIGHT[who],
                   **(dict(options,bag=False) if rounded_pack else options))
        if rounded_pack:
            pack_layer(c,pose,h,options["load"],0,options.get("tagged",True),front=True,
                       webbing=self.shot.line["ch"] in {"c11","c12"})
        if workwear is not None:
            self.workwear(rig,h,workwear)
        if pajamas:
            hip_y = (pose.get("root_y",0)-.36)*h
            c.save()
            c.translate(0,hip_y)
            c.rotate(pose.get("lean",0))
            for yy in (-.521,-.485,-.449,-.413,-.377):
                K.line(c,((-.095*h,(yy+pose.get("root_y",0))*h-hip_y),
                          (.095*h,(yy+pose.get("root_y",0))*h-hip_y)), "c8bdc4", .0038*h)
            c.restore()
            for ax,ay in rig["ankles"].values():
                I.ell(c,ax,ay-.033*h,.022*h,.008*h)
                c.set_source_rgb(*I.C("ada3b6"))
                c.fill()
        c.restore()
        if angle:
            co,si = math.cos(angle),math.sin(angle)
            def place(v):
                return x+v[0]*co-v[1]*si,y+v[0]*si+v[1]*co
        else:
            def place(v):
                return x+v[0],y+v[1]
        if foreground_arm:
            side = foreground_arm
            sign = -1 if side == "l" else 1
            yaw = pose.get("motion_yaw",0)
            spread = 1+.14*options["load"]
            width = .62+.38*abs(math.cos(yaw))
            shoulder = (pose.get("root_x",0)*h+sign*.112*width*math.cos(yaw)*h,
                        rig["collar"][1])
            hand = (rig["hands"][side][0]/spread,rig["hands"][side][1])
            elbow = I._natural_elbow(shoulder,hand,h,math.sin(yaw),sign)
            rig["foreground_arm"] = tuple(place((px*spread,py)) for px,py in (shoulder,elbow,hand))
        hx,hy,r = rig["head"]
        rig["head"] = (*place((hx,hy)),r)
        rig["collar"] = place(rig["collar"])
        for key in ("hands","ankles"):
            rig[key] = {side:place(p) for side,p in rig[key].items()}
        if feet and check_feet and M.current is not None:
            for side,point in feet.items():
                sx,sy,*_ = self.view.project(point)
                ax,ay = rig["ankles"][side]
                error = math.hypot(ax-sx,ay-sy+h*I._SOLE)
                if error>.35:
                    M.current["projection_hits"].append(("FOOT_PROJECTION",(who,side,round(error,3))))
        if angle and autoqa._rec is not None:
            record = autoqa._rec["chars"][-1]
            radius = r*math.hypot(*c.user_to_device_distance(1,0))
            record.update(head=(*c.user_to_device(*rig["head"][:2]),radius),
                          Hs=radius/.15,sit=True)
        self.rigs[who] = rig
        return rig,h

    def workwear(self, rig, h, palette):
        c = self.c
        hx,hy,r = rig["head"]
        x,y = rig["collar"]
        vest,hat = (("dc702f","edb643"),("d49c32","e78b37"))[palette]
        for sign in (-1,1):
            K.poly(c, [(x+sign*dx*h,y+dy*h) for dx,dy in
                       ((.035,.025),(.085,.016),(.099,.081),(.108,.288),(.021,.288))],vest)
            K.line(c,((x+sign*.059*h,y+.043*h),(x+sign*.065*h,y+.259*h)),
                   "f1e5b6",.014*h)
        tiny_box(c,x-.114*h,y+.249*h,.228*h,.031*h,"624132",.008*h)
        tiny_box(c,x-.017*h,y+.245*h,.036*h,.038*h,"be9c61",.005*h)
        for sign in (-1,1):
            tiny_box(c,x+sign*.095*h-.034*h,y+.249*h,.069*h,.087*h,"91613f",.012*h)
        c.save()
        c.translate(hx,hy-.57*r)
        c.scale(r,r)
        c.move_to(-.97,0)
        c.curve_to(-.97,-1.08,.95,-1.16,.97,0)
        c.close_path()
        c.set_source_rgb(*I.C(hat))
        c.fill()
        K.line(c,((-.23,-.77),(-.36,-.37),(-.39,-.06)),"f6ce7f",.07)
        tiny_box(c,-1.08,-.12,2.17,.16,"d1943f",.07)
        c.restore()

    def walk(self, who, origin, direction, distance, *, run=False, emotion="neutral", reach=None, yaw=None, **options):
        rig_fn = I.run if run else I.walk
        height = METRES[who]
        stride = (.58 if run else .45)*height
        cycle = (12 if run else 14)/30
        u = distance/stride*cycle
        dx = self.view.screen_direction(origin,direction)[0]
        d = 1 if dx >= 0 else -1
        pose = rig_fn(u,view="profile",facing=d)
        pose.update(emo=emotion,contact_frame="walk",travel_facing=d)
        swing = math.sin(math.tau*u/cycle)
        pose["reach"] = {"l":(-.16+.08*swing*d,-.49-.055*swing),
                         "r":(.17-.08*swing*d,-.50+.055*swing)}
        if reach is not None:
            pose["reach"] = reach
        if yaw is not None:
            pose["motion_yaw"] = yaw
        point = tuple(p+axis*distance for p,axis in zip(origin,direction))
        feet = {}
        for side,(step,lift) in pose["ankles"].items():
            contact = distance+step*height*d
            offset = .055 if side == "l" else -.055
            position = (origin[0]+direction[0]*contact-direction[1]*offset,
                        origin[1]+direction[1]*contact+direction[0]*offset,
                        origin[2]+direction[2]*contact)
            feet[side] = (position[0],position[1],position[2]+height*(-lift-I._SOLE))
            M.contact((who,side),tuple(p*200 for p in position[:2]), side in pose["stance"])
        M.cycle(who,distance*200,u)
        return self.actor(who,point,pose,feet=feet,**options)
