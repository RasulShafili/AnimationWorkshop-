"""Orthographic and oblique projections of a 7.32 m clear opening."""
from ..core import _line, _shape
from ._parts import frame, bolt

meta=dict(name="Soccer goal",size_m=(7.32,2.44),width_m=2.,
          contacts=dict(posts=((-3.66,0),(3.66,0)),crossbar=(0,2.44)),
          views=("side","front","3/4","perspective"),animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    view=(state or {}).get('view','side')
    # The mouth stays level. Only depth moves the rear rail up the pitch.
    side=view=='side'
    w,dx,dy,taper={'front':(742,0,-23,0),'side':(0,-200,0,0)}.get(
        view,(596,-124,-23,.035))
    def p(s,z,y):
        inset=12*z if view=='front' else 0
        return ((s-.5)*(w-2*inset)+(z-.5)*dx,z*dy-y*(1-taper*s))
    def mesh(a,b,d,e,n,m):
        def lerp(l,r,t):
            return tuple(x+(y-x)*t for x,y in zip(l,r))
        _shape(c,[a,b,d,e],'d0e6ee19')
        for u,v,j,k,count in [(a,b,e,d,n),(a,e,b,d,m)]:
            for i in range(count+1):
                t=i/count
                _line(c,[lerp(u,v,t),lerp(j,k,t)],'627f9199',.93)
    def pipe(pts,r):
        for col,f in [('657987',1),('c5d2db',.81),('fffef3',.56)]:
            _line(c,pts,col,r*f)
    with frame(c,x,ground_y,px_per_m,facing):
        a,b,t,u=[p(s,0,y) for s,y in [(0,5),(1,5),(0,249),(1,249)]]
        l,r,v,q=[p(s,z,y) for s,z,y in [(0,1,3),(1,1,3),(0,.38,246),(1,.38,246)]]
        if not side:
            mesh(l,r,q,v,56,20)
            mesh(v,q,u,t,56,6)
            mesh(b,r,q,u,14,20)
            pipe([b,r,q,u],4.5)
            pipe([v,q],4)
            pipe([l,r],6)
            for i in range(1,56,4):
                x0,y0=p(i/56,1,3)
                _line(c,[(x0,y0-4),(x0,y0+2)],'829daa',1.6)
            pipe([b,u],9.6 if taper else 10)
        mesh(a,l,v,t,14,20)
        pipe([a,l],6)
        pipe([l,v,t],4.5)
        pipe([a,t] if side else [a,t,u],10)
        for pt in ((a,t) if side else (a,b,t,u)):
            bolt(c,*pt,1.5)
