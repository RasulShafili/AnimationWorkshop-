from ._forms import frame,crown,green,deep,leaf

meta=dict(name='bush',size_m=(1.81,.96),contacts={'roots':(0,0)},animatable={},views=('side',))

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        for a,b,w,h,p in [(0,-1,144,65,deep),(-46,-6,89,62,green),
                        (42,-4,97,71,deep),(0,-22,110,73,green),
                        (-21,-1,87,50,deep),(51,-2,73,45,green)]:
            crown(c,a,b,w,h,p)
        for a,d in [(-56,-1),(8,1),(25,-1),(62,1)]:
            leaf(c,a,-.3,d*12,-9,4,'9bce60','53964c')
            leaf(c,a,-.3,-d*6,-14,3,'b5da67','629f4d')
