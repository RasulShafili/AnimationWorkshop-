"""Shared coachwork in cm. Local x starts at the tail, y=0 at road level."""
from math import cos, sin, pi
import cairo
from ..core import (_save, _grad as G, _shape as P, _line as L, _box as B,
                    _oval as O, _word, _rect)
from .box_truck import _View, _tyre

ink, trim, steel = '343340','535363','858492'
glass = lambda y,h: G(y,y+h,'294355','548094','a0c3cb')
metal = lambda y,h: G(y,y+h,'fff7e6','cac9cd','858392')
gold, rust = 'ffb220','ae551b'


def label(c,d,text,x,y,w,h,col):
    with _save(c):
        c.translate(x+w/2,y)
        c.scale(d,1)
        _word(c,text,-w/2,0,w,h,col)


def window(c,x,y,w,h,r=5):
    B(c,x,y,w,h,r,ink,'262836',1.4)
    B(c,x+3,y+3,w-6,h-6,r,glass(y,h),'768896',1)
    with _save(c):
        _rect(c,x+3,y+3,w-6,h-6,r)
        c.clip()
        for a,b in ((.37,.13),(.55,.04)):
            u=x+w*a
            P(c,[(u,y),(u+b*w,y),(u+b*w-h*.42,y+h),(u-h*.42,y+h)],'dafcff38')
        L(c,[(x+3,y+3),(x+w,y+3)],'e1ffff94',3)


def lamp(c,x,y,w,h,red=False):
    B(c,x,y,w,h,h*.36,'d84432' if red else 'ff9822','8c4026',1.5)
    B(c,x+w*.19,y+h*.16,w*.62,h*.31,2,'ffbd99' if red else 'fff1a0')


def handle(c,x,y):
    B(c,x,y,19,6,3,ink)
    B(c,x+2,y+1,15,2,1,'adb0b9')


def doors(c,x,w,y,bottom,t):
    h=bottom-y
    B(c,x,y,w,h,5,'242836',ink,3)
    with _save(c):
        c.translate(x,bottom)
        # Back wall, aisle, moulded seat and stanchion behind the threshold.
        B(c,4,-h+4,w-8,h-8,3,G(-h,-50,'d1d8ce','889da6','424757'))
        window(c,28,-h+22,80,92)
        B(c,15,-98,100,6,1,trim)
        P(c,[(5,-64),(w-5,-64),(w-5,-20),(5,-20)],G(-64,-20,'575969','adb0af'))
        L(c,[(67,-64),(41,-23)],'737784',1.5)
        B(c,35,-83,8,31,2,trim,ink)
        B(c,22,-135,22,57,8,G(-135,-78,'60bdbe','28727c'),ink,2)
        B(c,22,-89,40,13,6,'358b95',ink,2)
        L(c,[(29,-86),(54,-86)],'85d6c9',2)
        u=77
        B(c,u-5,-56,13,6,2,metal(-56,6),ink)
        B(c,u-2,-h+5,7,h-58,2,'ffbb34','92552b',1)
        B(c,u,-h+6,2,h-62,1,'fff39e')
        L(c,[(u,-174),(u-15,-174),(u-15,-145),(u,-130)],'ffca42',4)
        for i in (2,1,0):
            v=-5-10*i
            P(c,[(15,v-5),(w-16,v-5),(w-9,v),(9,v)],'d8d6c8',trim,1)
            B(c,10,v,w-20,5,1,trim)
            B(c,10,v-2,w-20,3,1,'ffcb47')
        B(c,8,-2,w-16,3,1,'ffe38b')
    for a in (0,1):
        width=(w/2-2)*(1-.68*t)
        u=x+2 if not a else x+w-2-width
        B(c,u,y+2,width,h-5,2,trim,'1e2936',2)
        if width>14:
            window(c,u+2,y+5,width-4,h*.56,3)
            window(c,u+2,y+h*.56+7,width-4,h*.44-14,3)
        if t:
            fold=u+(width-5*t if a else 0)
            B(c,fold,y+4,5*t,h-10,1,'202939')
            L(c,[(fold+2*t,y+9),(fold+2*t,bottom-12)],'83beca',1.6*t)
        for v in (y+21,bottom-34):
            B(c,x+a*w-2,v,4,11,1,metal(v,11),ink,.8)
        L(c,[(u+width-2,y+4),(u+width-2,bottom-6)],'969ba7',1)


def chassis(c,axles,r,bottom,edge,lip):
    for x in axles:
        a=x-r-9
        b=x+r+9
        y=-r
        B(c,a-1,bottom-4,7, -bottom-8,1,ink)
        pts=[(a,bottom),(a,y),(a,y-r*.83,x-r*.69,y-r-9,x,y-r-9),
             (x+r*.69,y-r-9,b,y-r*.83,b,y),(b,bottom)]
        P(c,pts,ink,edge,2)
        L(c,pts,edge,6)
        L(c,pts,lip,3)


class Projection(_View):
    def __init__(self,three,length):
        super().__init__(three,0)
        self.offset=375-length/2

    def point(self,x,y,z,body=True):
        return super().point(x+self.offset,y,z,False)


def render(c,x,ground_y,ppm,d,state,length,width,axles,r,profile,side,front,roof,edge):
    s=state or {}
    v=Projection(s.get('view')=='3/4',length)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(ppm*d/100,ppm/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        # Draw tyres in the truck's native units inside each axle plane.
        def wheels(z,near):
            for axle in axles:
                with _save(c):
                    if near and v.three:
                        bottom_clearance = abs(profile[-1][1])
                        with _save(c):
                            c.transform(cairo.Matrix(v.u,v.e*v.v,0,v.h,*v.point(axle,0,0)))
                            c.new_path()
                            c.arc(0,-r,r+6,pi,2*pi)
                            c.line_to(r+6,-bottom_clearance)
                            c.line_to(2*r,-bottom_clearance)
                            c.line_to(2*r,1)
                            c.line_to(-r-6,1)
                            c.close_path()
                        c.clip()
                    c.translate(*v.point(axle,0,z))
                    c.scale(r/40,r/40)
                    c.translate(-v.u*(663-375),-v.e*v.v*(663-375))
                    _tyre(c,_View(v.three,0),663,0,s.get('wheel_angle',0),near)
        if v.three:
            wheels(width-r*.72,False)
            v.strip(c,(8,-49),(length-5,-49),0,width,ink,ink)
            for i,(a,b) in enumerate(zip(profile,profile[1:])):
                v.strip(c,a,b,0,width,roof[i],edge,1.15)
                if i==0:
                    for k in range(1,8):
                        u=a[0]+(b[0]-a[0])*k/8
                        v.strip(c,(u,a[1]),(u+1,a[1]),0,width,'65504b40')
            front(c,v,d,s)
        with v.plane(c):
            B(c,16,-67,length-32,21,2,ink)
            side(c,d,s)
        wheels(1,True)


def windscreen(c,v,x,y,slope,w,h):
    with v.plane(c,front=x):
        c.translate(0,y)
        c.transform(cairo.Matrix(1,0,v.u*slope/v.v,1+v.e*v.v*slope/v.h,0,0))
        window(c,5,0,w-10,h,9)
        for a in (.26,.74):
            u=a*w
            B(c,u-28,h-29,56,25,7,'414354a0')
            L(c,[(u+25,h-4),(u-24,h-17)],ink,4)
            L(c,[(u-46,h-22),(u+13,h-14)],ink,3)
        if w>220:
            B(c,w/2-2,1,4,h-2,0,ink)


def fascia(c,v,x,w,y,depth,lights):
    with v.plane(c,front=x):
        B(c,0,y+depth-21,w,21,4,G(y+depth-21,y+depth,'727180',ink),ink,2)
        B(c,3,y+depth-18,w-6,3,1,'adabb4')
        B(c,w/2-22,y+depth-17,44,12,1,'ffce79',trim)
        h=depth-29
        B(c,44,y+3,w-88,h,5,ink,steel,2)
        for j in range(1,6):
            B(c,48,y+3+h*j/6,w-96,2,1,'9898a2')
        O(c,w/2,y+3+h/2,10,10,metal(y+3+h/2-10,20),ink)
        O(c,w/2,y+3+h/2,6,6,'526174')
        for u in (4,w-39):
            B(c,u,y+6,35,26,4,trim,ink,2)
            B(c,u+2,y+8,31,16,3,G(y+8,y+24,'fffefd','ffe39a' if lights else 'a7b9c2'))
            lamp(c,u+3,y+25,29,6)
            B(c,u+7,y+depth-13,20,7,2,'fff1c1',steel)


def mirror(c,x,y):
    L(c,[(x-20,y+27),(x,y+27),(x,y)],ink,5)
    B(c,x-9,y-17,18,34,5,trim,ink,2)
    B(c,x-6,y-14,11,21,2,glass(y-14,21),'a1adba')
    B(c,x-6,y+9,11,5,1,'9fb3be')
