from .sofa import _seat

meta = dict(name="armchair", size_m=(.94,.90), depth_m=.94, seat_line=.45, views=("side","3/4"),
            contacts={"seat":(.12,.45),"seat_3/4":(.115,.45),"arm":(.1,.40),"arm_3/4":(.1,.64)}, animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    _seat(c,x,ground_y,px_per_m,facing,state,1,
          ("fff1af","ffc961","ed9242","ce6037","aa4832","963f30"))
