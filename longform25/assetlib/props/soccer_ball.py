"""Orthographic projection of a spherical truncated icosahedron."""
from math import sin, cos, tau, sqrt
from itertools import combinations
import cairo
from ..core import _save, _oval, _shape, _line
from ._tools import asset, frame

meta=asset("soccer_ball",220,220,(0,110),angle="radians")

def _panels():
    vertices=[(0,0,1),(0,0,-1)]
    for i in range(10):
        a=tau*i/10-tau/4
        vertices.append((2*cos(a)/sqrt(5),2*sin(a)/sqrt(5),(-1)**i/sqrt(5)))
    def adjacent(i,j):
        return sum(a*b for a,b in zip(vertices[i],vertices[j]))>.44 and i!=j
    def cut(i,j):
        return tuple(2*a+b for a,b in zip(vertices[i],vertices[j]))
    for i in range(12):
        ring=[j for j in range(12) if adjacent(i,j)]
        order=[ring.pop()]
        while ring:
            order.append(next(j for j in ring if adjacent(j,order[-1])))
            ring.remove(order[-1])
        yield [cut(i,j) for j in order]
    for i,j,k in combinations(range(12),3):
        if adjacent(i,j) and adjacent(i,k) and adjacent(j,k):
            yield [cut(i,j),cut(j,i),cut(j,k),cut(k,j),cut(k,i),cut(i,k)]

def _project(panel):
    points=[]
    for a,b in zip(panel,panel[1:]+panel[:1]):
        for i in range(12):
            x,y,z=[u*(12-i)+v*i for u,v in zip(a,b)]
            y,z=.96*y-.28*z,.28*y+.96*z
            r=109/sqrt(x*x+y*y+max(z,0)**2)
            points.append((x*r,y*r,z))
    if max(p[2] for p in points)>0:
        return [(x,y) for x,y,z in points]

_PANELS=[(len(p),_project(p)) for p in _panels()]

def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    with frame(c,x,ground_y,px_per_m,facing,220):
        c.translate(0,110)
        _oval(c,0,0,109,109,"fafbff")
        with _save(c):
            c.arc(0,0,109,0,tau)
            c.clip()
            with _save(c):
                c.rotate((state or {}).get("angle",0))
                for n,p in _PANELS:
                    if p and n==6:
                        _line(c,p+[p[0]],"939bb1",1.65)
                for n,p in _PANELS:
                    if p and n==5:
                        _shape(c,p,"39384d","292b40",1.5)
            _shape(c,[(-109,5),(-58,116,86,75,87,-72),(119,-53),
                      (120,120),(-120,120)],"39458032")

            light=cairo.RadialGradient(-42,-55,4,-20,-25,144)
            light.add_color_stop_rgba(0,1,1,1,.2)
            light.add_color_stop_rgba(.5,1,1,1,0)
            light.add_color_stop_rgba(1,.18,.24,.4,.27)
            _oval(c,0,0,110,110,light)
        _oval(c,0,0,109,109,"ffffff00","60647b",2)
