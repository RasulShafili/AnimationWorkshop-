"""Projected practical effects for the Build B plates."""
import math
import random

import cairo
from bcast import I, K, tiny_box
from bsets import line, oval, poly


def loose_pack(c, view, point, angle=0, *, size=1):
    x,y,s,depth = view.project(point)
    if depth <= .12:
        return
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    s *= size
    c.scale(s,s)
    tiny_box(c,-.48,-.72,.96,1.44,"555039",.19)
    tiny_box(c,-.44,-.70,.86,1.32,"8e8857",.20)
    tiny_box(c,-.37,-.54,.72,1.04,"a49a68",.16)
    tiny_box(c,-.31,.07,.60,.43,"716b48",.10)
    line(c,((-.23,.15),(.23,.15)),"c6b98b",.023)
    line(c,((-.19,-.69),(-.15,-.83),(.14,-.83),(.20,-.69)),"6a6245",.05)
    for side in (-1,1):
        line(c,((side*.41,-.44),(side*.66,-.15),(side*.52,.28)),
             "61553b",.062)
    c.restore()


def splash(c, view, p):
    # A broad, dense core rises behind the spray and then collapses into foam.
    age = max(0,(p-.14)/.86)
    center = (2.40,8.30)
    if p < .14:
        loose_pack(c,view,(*center,2.88*(1-(p/.14)**2)),.85+p*3)
        return
    height = 7.35*math.sin(math.pi*age**.68)**.76
    x,y,s,_ = view.project((*center,0))
    xt,yt,_,_ = view.project((*center,height))
    for j in range(3):
        points = [view.project((center[0]+(1+age*3+j*.24)*math.cos(a),
                                 center[1]+(1+age*3+j*.24)*math.sin(a),.015))[:2]
                  for a in (i*math.tau/80 for i in range(81))]
        c.set_source_rgba(.89,.98,.99,(.8-j*.14)*(1-age*.82))
        c.move_to(*points[0])
        for point in points[1:]:
            c.line_to(*point)
        c.set_line_width(s*(.09-j*.019))
        c.stroke()
    if height>.04:
        width = s*(.92+.72*age)
        shift = (.12-.32*age)*s
        c.move_to(x-width,y)
        c.curve_to(x-width*.64,y-height*s*.19,xt-width*.58,yt+width*.20,xt-width*.21,yt)
        c.curve_to(xt+shift,yt-width*.52,xt+width*.32,yt-width*.27,xt+width*.33,yt+width*.19)
        c.curve_to(xt+width*.49,yt+width*.47,xt+width*.49,yt+width*.65,xt+width*.43,yt+width*.93)
        c.curve_to(xt+width*.68,yt+width*.69,xt+width*.82,yt+width*.98,xt+width*.78,yt+width*1.31)
        c.curve_to(xt+width*.67,yt+width*1.79,x+width*.58,y-width*.56,x+width,y)
        c.curve_to(x+width*.40,y+width*.31,x-width*.62,y+width*.54,x-width,y)
        gradient = cairo.LinearGradient(xt,yt,x,y)
        for at,color in ((0,"fbffff"),(.48,"e1f4f5"),(.82,"b5dbdf"),(1,"f2ffff")):
            gradient.add_color_stop_rgb(at,*I.C(color))
        c.set_source(gradient)
        c.fill()
        for i in range(5):
            q = (i+1)/6
            c.set_source_rgba(1,1,1,.38)
            c.set_line_width(s*.042)
            c.move_to(x+(q-.5)*width*1.68,y)
            c.curve_to(x+(q-.5)*width,y-width,xt+(q-.52)*width,mix(yt,y,.5),
                       xt+(q-.51)*width,mix(yt,y,.13+.20*q))
            c.stroke()
    rng = random.Random(74)
    for _ in range(108):
        a = rng.random()*math.tau
        speed = rng.uniform(1.4,6.5)
        launch = rng.uniform(0,.33)
        dt = age-launch
        h = (rng.uniform(12,23)*dt-22*dt*dt)
        if dt <= 0 or h <= 0:
            continue
        xx,yy,sc,_ = view.project((center[0]+math.cos(a)*speed*dt,
                                   center[1]+math.sin(a)*speed*dt,h))
        I.ell(c,xx,yy,sc*rng.uniform(.018,.073),sc*rng.uniform(.05,.16))
        c.set_source_rgba(.93,.99,1,.78-dt*.33)
        c.fill()


def mix(a,b,t):
    return a+(b-a)*t


def blowout(c, x, y, s, p):
    age = max(0,(p-.24)/.76)
    if age == 0:
        return
    drop = min(1,age*8)*.18*s
    # Torn sidewall, collapsed tread, rim sinking to the road.
    oval(c,x,y-.025*s,.373*s,.352*s,"2d3036")
    oval(c,x,y+.23*s,.48*s,.28*s,"343639")
    for i in range(8):
        a = i*math.tau/8
        xx,yy = x+math.cos(a)*s*.35,y+drop+math.sin(a)*s*.38
        poly(c,((xx-7,yy-9),(xx+13,yy-3),(xx+8,yy+13),(xx-10,yy+4)),"24262b")
    oval(c,x,y+drop,.29*s,.32*s,"586069")
    oval(c,x-3,y+drop-2,.238*s,.26*s,"a4adb2")
    oval(c,x,y+drop,.092*s,.10*s,"747f89")
    for i in range(7):
        a=i*math.tau/7
        oval(c,x+math.cos(a)*s*.16,y+drop+math.sin(a)*s*.18,s*.025,s*.026,"59656d")
    rng = random.Random(31)
    for i in range(22):
        dx = rng.uniform(-1.8,1.5)*age
        dy = rng.uniform(-1.3,.1)*age+.72*age**2
        c.save()
        c.translate(x+s*dx,y+s*(dy+.21))
        c.rotate(i+age*9)
        c.set_source_rgba(.13,.14,.15,1-age*.68)
        c.move_to(-.067*s,0)
        c.line_to(.054*s,-.018*s)
        c.line_to(.035*s,.052*s)
        c.close_path()
        c.fill()
        c.restore()
    for i in range(10):
        dx = rng.uniform(-.88,.87)*age
        dy = rng.uniform(-.43,.19)*age
        r = (.08+age*.35)*s
        xx,yy=x+s*dx,y+s*(.33+dy)
        fog=cairo.RadialGradient(xx,yy,0,xx,yy,r)
        fog.add_color_stop_rgba(0,.77,.72,.60,.48*(1-age))
        fog.add_color_stop_rgba(1,.77,.72,.60,0)
        c.set_source(fog)
        c.arc(xx,yy,r,0,math.tau)
        c.fill()


def webbing_point(start, end, width, q, *, slack=0):
    sag = min(width*.87,math.dist(start,end)*.07)+slack
    return (mix(start[0],end[0],q),mix(start[1],end[1],q)+4*sag*q*(1-q))


def cut_strap(c, start, end, width, severed, *, slack=0):
    vx,vy = (end[0]-start[0],end[1]-start[1])
    length = max(.001,math.hypot(vx,vy))
    tx,ty = vx/length,vy/length
    nx,ny = -ty,tx

    def strip(q0,q1,drop=0):
        upper,lower = [],[]
        for j in range(17):
            t = j/16
            q = mix(q0,q1,t)
            x,y = webbing_point(start,end,width,q,slack=slack)
            curl = drop*t*t
            x += tx*curl*.32*math.sin(math.pi*t)
            y += curl*(1-.48*t**5)
            half = width*(.48+.12*math.sin(math.pi*t))
            upper.append((x-nx*half,y-ny*half))
            lower.append((x+nx*half,y+ny*half))
        c.move_to(*upper[0])
        for point in upper[1:]+lower[::-1]:
            c.line_to(*point)
        c.close_path()
        K.finish(c,"534137",width*.10)
        for points in (upper,lower):
            line(c,points,"30292c",width*.11)
            for a,b in zip(points[::2],points[1::2]):
                offset = width*(.18 if points is upper else -.17)
                line(c,((a[0]+nx*offset,a[1]+ny*offset),(b[0]+nx*offset,b[1]+ny*offset)),
                     "aa8d70",width*.08)
        return ((upper[-1][0]+lower[-1][0])*.5,(upper[-1][1]+lower[-1][1])*.5)

    if severed is None:
        strip(0,1)
        return
    for sign,outer in ((-1,0),(1,1)):
        q = .50+sign*(.017+.17*severed)
        x,y = strip(outer,q,width*(2.6+sign*.8)*severed)
        for j in range(8):
            off = (j-3.5)*width*.115
            fiber = sign*width*(.23+.13*(j%4))
            line(c,((x+nx*off,y+ny*off),
                    (x-tx*fiber+nx*off*1.6,y-ty*fiber+ny*off*1.6)),
                 ("c6a787","8b6854")[j%2],width*.072)
    cx,cy = webbing_point(start,end,width,.5)
    for j in range(9):
        x = cx+(j-4)*width*1.4*severed
        y = cy-width*severed*(4+j%3)+width*5*severed**2
        line(c,((x,y),(x+width*.29,y-width*.31)),"bb9b79",width*.085)
