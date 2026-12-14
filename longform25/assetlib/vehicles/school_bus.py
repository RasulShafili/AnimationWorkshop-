"""Conventional school bus, driver's side. stop_arm=1 swings out across the lane."""
from math import pi, cos, sin
import cairo
from ._bigveh import (B,O,L,P,G,ink,trim,steel,metal,gold,rust,window,handle,lamp,label,
                      mirror,chassis,windscreen,fascia,render,_save)

meta=dict(name='School bus',size_m=(12,3.25),width_m=2.5,views=('side','3/4'),
          anchor='middle of near ground line',
          contacts=dict(tyres=((-2.95,0),(4.68,0)),driver_seat=(3.42,1.5),
                        door=(3.15,.41),stop_hinge=(2.77,1.39)),
          animatable=dict(kids=(False,True),stop_arm=(0,1),wheel_angle='radians',lights_on=(False,True)))

axles=(305,1068)
profile=[(20,-325),(974,-325),(999,-309),(1018,-184),(1175,-162),(1196,-145),(1196,-39)]


def passenger(c,x,y,i):
    B(c,x-17,y+13,34,21,10,('ef8370','98b888','ffbb54')[i%3],ink)
    O(c,x,y,21,21,G(y-20,y+19,'535161','272634','171923'),'191928',1)
    O(c,x-6,y-12,8,3,'ffffff1f')
    for u in (x-4,x+10):
        O(c,u,y,2.5,5,'fffdf7')
        O(c,u+1,y+1,1.3,2.6,ink)
        L(c,[(u-3,y-8),(u,y-11,u+2,y-10,u+3,y-8)],'fffafa',1.4)
        O(c,u+(-5 if u<x else 4),y+6,3,1.6,'ff9eae')
    L(c,[(x,y+8),(x+1,y+12,x+6,y+12,x+7,y+8)],'ffffff',1.4)


def side(c,d,s):
    P(c,[(4,-43),(4,-302),(4,-318,10,-325,24,-325),*profile[1:],
         (1018,-43)],G(-325,-42,'ffdf62','ffc12a','f39718'),rust,2)
    B(c,7,-313,972,8,3,'fff19a')
    B(c,5,-293,965,5,2,ink)
    for i in range(10):
        u=18+i*87
        window(c,u,-284,83,107)
        B(c,u+1,-254,81,5,1,trim,ink)
        B(c,u+3,-254,77,1,0,steel)
        B(c,u+6,-202,22,22,4,'414356')
        if s.get('kids') and i not in (2,7):
            with _save(c):
                c.rectangle(u+3,-249,77,69)
                c.clip()
                passenger(c,u+45,-211+(i%3)*3,i)
    window(c,892,-284,80,107)
    B(c,899,-221,16,41,5,trim,ink)
    L(c,[(959,-180),(949,-199)],ink,5)
    L(c,[(938,-191),(959,-209)],ink,4)
    P(c,[(979,-284),(993,-283),(1009,-181),(979,-181)],'54788a',ink,4)
    for y in (-174,-117,-61):
        B(c,5,y,981,9,2,ink)
        B(c,7,y+1,977,2,1,'777078')
    for x in range(24,990,85):
        for y in (-169,-112,-56):
            O(c,x,y,1.35,1.35,'aca09a')
        if x<910:
            L(c,[(x,-106),(x,-63)],'cc761c',1)
    label(c,d,'SCHOOL BUS',388,-155,279,29,ink)
    B(c,422,-103,124,38,3,'f6a621',rust)
    handle(c,474,-99)
    for x in (432,524):
        B(c,x,-67,12,4,1,steel,ink)
    for x in (23,213,513,815,945):
        lamp(c,x,-310,16,7,x==23)
        lamp(c,x,-49,15,6,x==23)
    P(c,[(993,-184),(1018,-184),(1174,-162),(1196,-162,1196,-145,1196,-126),
         (1196,-39),(980,-39)],G(-184,-39,'ffce39','f28a16'),rust,2)
    L(c,[(1001,-178),(1170,-155),(1187,-151)],'ffe879',4)
    for x in range(1020,1076,9):
        L(c,[(x,-156),(x-4,-138)],rust,4)
    B(c,1165,-126,30,19,3,'fff5ce',rust,2)
    lamp(c,1167,-105,26,9)
    for u in (0,1153):
        B(c,u,-61,47,22,3,G(-61,-39,trim,ink),ink,2)
        B(c,u+3,-58,41,3,1,steel)
    B(c,3,-156,10,35,2,ink)
    lamp(c,4,-154,8,18,True)
    chassis(c,axles,51,-43,rust,'ffd34c')
    mirror(c,1011,-221)


def front(c,v,d,s):
    with v.plane(c,front=997):
        B(c,0,-315,250,30,6,gold,rust,2)
        label(c,d,'SCHOOL BUS',52,-309,146,17,ink)
        for x in (14,35,215,236):
            O(c,x,-300,11,11,ink)
            O(c,x,-300,8,8,'e4442b' if x in (14,236) else 'ff9418')
            O(c,x-2,-303,4,2,'fff6b8')
    windscreen(c,v,1003,-282,.15,250,96)
    fascia(c,v,1196,250,-140,101,s.get('lights_on'))


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    render(c,x,ground_y,px_per_m,facing,state,1200,250,axles,51,profile,side,front,
           ['ffe78a','ffc236','ec9721','ffd957','f8a522','ed8b18'],rust)
    # Project the octagon on a hinged plane even when it turns edge-on.
    from ._bigveh import Projection
    s=state or {}
    v=Projection(s.get('view')=='3/4',1200)
    a=max(0,min(1,s.get('stop_arm',0)))*pi/2
    with _save(c):
        c.translate(x,ground_y)
        c.scale(px_per_m*facing/100,px_per_m/100)
        with v.plane(c):
            B(c,868,-161,16,44,3,trim,ink)
            B(c,873,-157,8,36,2,metal(-157,36),ink)
        c.translate(*v.point(877,-139,-2))
        c.transform(cairo.Matrix(max(.045,v.u*cos(a)+v.v*sin(a)),
                                 v.e*(v.v*cos(a)-v.u*sin(a)),0,v.h,0,0))
        B(c,-44,-5,44,10,2,steel,ink)
        for r,col in ((37,'942b2b'),(35,'fff6df'),(32,'db3833')):
            P(c,[(-46+r*cos((i+.5)*pi/4),r*sin((i+.5)*pi/4)) for i in range(8)],col)
        label(c,facing,'STOP',-72,-8,52,16,'fffdf4')
        for y in (-21,21):
            O(c,-46,y,5,5,'ff9474','a02b30')
