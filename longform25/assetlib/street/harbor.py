"""Pier anchor is mid-deck. Pass sea the high-water y (deck + 1.15 m).
Its return value is the current water y for boat, whale and net.
"""
from ..core import _save, _grad, _shape, _line, _box, _oval, _word, _path
from math import sin, cos, radians, pi

meta=dict(name="Timber pier",size_m=(6,9.68),anchor="deck centre",
          contacts=dict(deck=0,rail=1.05,high_water=-1.15,low_water=-2.05),
          animatable=dict(length_m=6,tide=(0,1)))


def draw_sea(c,x0,x1,water_y,px_per_m,tide=0):
    tide=max(0,min(1,tide))
    y=water_y+px_per_m*.9*tide
    with _save(c):
        bottom=c.clip_extents()[3]
        c.translate(x0,y)
        c.scale(px_per_m/100,px_per_m/100)
        w=(x1-x0)*100/px_per_m
        h=max(1,(bottom-y)*100/px_per_m)
        c.rectangle(0,-90*tide,w,h+90*tide)
        c.clip()
        if tide:
            _box(c,0,-90,w,91,0,_grad(-90,0,"bbb29a","827968"))
            for i in range(int(w/57)+1):
                a=i*57
                b=-15-(i*37)%53
                _oval(c,a,b,35,6,"645f5555")
                _shape(c,[(a-22,b),(a-13,b-15),(a+6,b-18),(a+22,b-3),(a+12,b+2)],"716d67","625d57",1)
                _shape(c,[(a-22,b),(a-13,b-15),(a+6,b-18),(a-1,b-7)],"a29d8a")
        _box(c,0,0,w,h,0,_grad(0,max(h,420),"91dedd","53aec5","286686"))
        for i in range(int(w/45)+1):
            a=(i*193)%w
            b=8+(i*31)%105
            _line(c,[(a,b),(a+16,b-3,a+34,b+3,a+53,b)],"efffff92",2.5)
        _line(c,[(0,1),(w,1)],"efffff",3)
    return y


def draw_pier(c,x,ground_y,px_per_m,length_m=6,facing=1):
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_cap(1)
        c.set_line_join(1)
        w=length_m*100
        c.translate(-w/2,0)
        wood="774c39"
        iron="405062"
        n=max(1,round(w/180))
        for i in range(n+1):
            a=22+(w-44)*i/n
            for d in (-1,1):
                if 0<a+d*78<w:
                    _line(c,[(a,89),(a+d*78,14)],wood,15)
                    _line(c,[(a,89),(a+d*78,14)],"ac7552",10)
            _box(c,a-14,5,28,655,4,_grad(5,308,"734b38","b37f59","426768"),wood,2)
            _box(c,a-11,29,5,85,2,"daa16e")
            _shape(c,[(a-14,108),(a-4,115),(a+6,106),(a+14,111),(a+14,660),(a-14,660)],
                   _grad(110,300,"778346","43635a","33657b"))
            for j in (38,96,163):
                _box(c,a-15,j,30,8,2,"677278",iron,1)
            _box(c,a-6,-109,12,111,2,"c38e60",wood,2)
        for b in (-105,-54):
            _box(c,0,b,w,10,2,_grad(b,b+10,"f1bb7e","aa6e48"),wood,2)
        _box(c,0,0,w,27,2,_grad(0,27,"cf9262","91583e"),wood,2)
        for i in range(max(1,int(w/38))):
            width=w/max(1,int(w/38))
            _box(c,i*width,0,width,9,1,"edba80",wood,1.2)
            _oval(c,i*width+10,18,2.6,2.6,"d2bd9c",wood,1)
        for a in range(47,int(w-35),520):
            _box(c,a-5,-248,10,248,2,"64758a",iron,2)
            _box(c,a-12,-43,24,43,4,iron)
            _shape(c,[(a-16,-241),(a-24,-287),(a+24,-287),(a+16,-241)],_grad(-283,-241,"fff9cd","ffc86b"),iron,5)
            _line(c,[(a,-285),(a,-242)],iron,3)
            _shape(c,[(a-30,-286),(a,-308),(a+30,-286)],iron)
            _oval(c,a,-307,5,6,iron)
        for a in (24,w-25):
            _box(c,a-11,-28,22,28,3,iron)
            _box(c,a-17,-33,34,10,4,"728399",iron,2)
            _box(c,a-17,-6,34,6,2,"657384",iron,1)
        for a in (67,w-67):
            _line(c,[(a,-3),(a,-14)],iron,10)
            _line(c,[(a-18,-17),(a,-10),(a+18,-17)],iron,6)
        for color,lw in [(wood,6),("f2c484",3)]:
            _line(c,[(24,-18),(42,-18,46,44,67,-13)],color,lw)
        for b in range(18,255,29):
            _line(c,[(w-145,b),(w-99,b)],iron,7)
            _line(c,[(w-145,b),(w-99,b)],"c0cfcf",4)
        for a in (w-145,w-99):
            for col,lw in [(iron,9),("d7dfdd",5)]:
                _line(c,[(a-14,0),(a-14,-40,a,-40,a,0),(a,259)],col,lw)


def draw_net(c,x,water_y,px_per_m,width_m):
    with _save(c):
        c.translate(x-width_m*px_per_m/2,water_y)
        c.scale(px_per_m/100,px_per_m/100)
        w=width_m*100
        net=[(0,0),(w,0),(w*.95,143),(w*.75,189,w*.25,189,w*.05,143)]
        _shape(c,net,"20537244","28556b",3)
        with _save(c):
            _path(c,net)
            c.clip()
            for a in range(-200,int(w)+200,19):
                for d in (-1,1):
                    _line(c,[(a,0),(a+d*160,185)],"295871",1.4)
        n=max(1,round(w/37))
        for i in range(n+1):
            a=i*w/n
            _oval(c,a,0,12,9,"fa7836","ac4425",2)
            _oval(c,a-3,-4,5,2,"ffcc77")


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    draw_pier(c,x,ground_y,px_per_m,(state or {}).get("length_m",6),facing)
