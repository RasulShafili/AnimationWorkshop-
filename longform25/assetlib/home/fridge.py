"""Bottom-freezer fridge. Main hinge on the right before reflection."""
from math import cos,sin,radians
from ..core import _box,_oval,_grad,_save,_line,_shape,_word
from .kitchen_counter import _local,_steel

meta=dict(name="fridge",size_m=(.8,1.84),depth_m=.72,
          contacts=dict(hinge=(.39,1.21),handle=(-.323,1.02),freezer=(0,.47),
                        shelves=tuple((0,h) for h in (.85,1.12,1.39,1.66))),
          animatable={"door_open":(0,1),"stocked":(False,True)})

def _door(c,y,h):
    _box(c,-395,y,790,h,30,_grad(y,y+h,"fafffa","dbe4e6","b4bfc9"),"737f90",5)
    _line(c,[(-386,y+h-40),(-386,y+27,-386,y+10,-361,y+10),(361,y+10)],"ffffff",8)
    _line(c,[(382,y+31),(382,y+h-44),(382,y+h-21,378,y+h-14,357,y+h-14),(-359,y+h-14)],"a1afbc",15)

def _bin(c,x,y,w,h):
    _box(c,x,y,w,h,16,_grad(y,y+h,"eafcff","aacddb"),"7796ad",4)
    _shape(c,[(x+60,y+6),(x+119,y+6),(x+61,y+h-7),(x+12,y+h-7)],"ffffff55")
    _box(c,x-3,y-5,w+6,24,6,_grad(y,y+19,"faffff","c3dee8"),"7899aa",3)
    _line(c,[(x+9,y+h-12),(x+w-10,y+h-12)],"91b5c9",6)

def _handle(c,x,y,length,vertical=False):
    with _save(c):
        c.translate(x,y)
        if vertical:
            c.rotate(1.570796327)
        for u in (-length/2+30,length/2-30):
            _box(c,u-22,-23,44,61,7,"84919e","647084",4)
        _box(c,-length/2,-17,length,39,14,_steel(-17,39),"627084",4)
        _line(c,[(-length/2+13,-7),(length/2-13,-7)],"ffffff",5)

def _stock(c,y,facing):
    # The glass shelf extends 29 units behind the front rail.
    with _save(c):
        c.translate(0,y-6)
        if y==-1660:
            for x,col in [(-267,"e98a58"),(-134,"84b582"),(136,"e98a58"),(269,"84b582")]:
                _box(c,x-56,-60,112,60,10,_grad(-60,0,"fff9de","e7caaa"),"a68173",3)
                _box(c,x-60,-74,120,19,6,col,"976e5e",3)
                _box(c,x-33,-44,66,27,5,col)
        elif y==-1390:
            _box(c,-289,-191,116,191,5,_grad(-191,0,"fffefa","c9e4eb"),"63889d",4)
            _shape(c,[(-289,-191),(-265,-222),(-197,-222),(-173,-191)],"9dd5ef","5789a5",4)
            _box(c,-267,-232,72,14,3,"538db6","477495",3)
            _box(c,-289,-147,116,78,0,"508bb6")
            with _save(c):
                c.translate(-231,-124)
                c.scale(facing,1)
                _word(c,"MILK",-47,0,94,30,"ffffff")
            for x,h,light,dark,rim in [(-61,204,"ffcc61","ed8638","ae5934"),
                                       (74,222,"a1d488","529d80","3c7867"),
                                       (209,187,"fc9874","cf5040","a4453b")]:
                with _save(c):
                    c.translate(x,0)
                    _shape(c,[(-37,0),(-50,0,-51,-8,-51,-19),(-51,66-h),
                              (-51,37-h,-21,46-h,-21,17-h),(21,17-h),
                              (21,46-h,51,37-h,51,66-h),(51,-19),(51,-8,50,0,37,0)],
                           _grad(-h,0,light,dark),rim,4)
                    _box(c,-27,-h,54,21,4,light,rim,4)
                    _box(c,-51,-109,102,72,3,"ffefcc",rim,2)
                    _oval(c,0,-73,22,22,dark)
                    _line(c,[(-36,70-h),(-36,89-h)],"ffffff99",8)
        elif y==-1120:
            for x,fill,edge in [(-236,"ef6451","ac4335"),(-111,"a7cb50","668b43"),
                                (22,"f8a63b","c9772e"),(148,"ef6451","ac4335"),(267,"f8a63b","c9772e")]:
                _oval(c,x,-55,57,55,_grad(-110,0,fill,fill,edge),edge,3)
                _line(c,[(x,-107),(x-6,-129)],"80563c",6)
                _shape(c,[(x,-112),(x+5,-139,x+26,-143,x+43,-138),
                          (x+39,-119,x+19,-111,x,-112)],"70a651","508248",3)
                _oval(c,x-26,-79,9,13,"ffffff70")
        else:
            for x,w,h,col,rim in [(-176,248,134,"f8ba56","b16b35"),(120,278,176,"84bda5","488675")]:
                _box(c,x-w/2,-h,w,h,6,_grad(-h,0,"fff2ce",col),rim,4)
                _box(c,x-w/2,-h,w,29,4,col,rim,3)
                _box(c,x-w/2+17,45-h,w-34,h-66,10,"fffae9",rim,2)
                _oval(c,x,12-h/2,33,22,col,rim,3)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    a=radians(165*max(0,min(1,s.get("door_open",s.get("open",0)))))
    with _local(c,x,ground_y,px_per_m,facing):
        for xx in (-350,278):
            _box(c,xx,-54,72,52,8,"556171","474d61",4)
        _box(c,-397,-1837,794,1802,29,_grad(-1840,0,"a7b3c0","697689"),"586175",6)
        for i in range(-10,11):
            _box(c,i*31-10,-87,20,37,6,"424e60","8996a6",2)
        _door(c,-577,482)
        _handle(c,0,-470,596)
        _box(c,-382,-1817,764,1216,23,"f5ffff","788b9f",5)
        _box(c,-343,-1781,686,1139,25,_grad(-1781,-642,"96b9cc","e4f5fa","afcad8"),"779bb1",4)
        _box(c,-120,-1775,240,36,15,"fffbd4","96b3c4",4)
        for i in range(-4,5):
            _box(c,i*33-9,-1569,18,64,7,"96b6c7","ebfbff",3)
        for y in (-1660,-1390,-1120,-850):
            _shape(c,[(-343,y),(-304,y-29),(304,y-29),(343,y)],"f1ffff","97b6c5",3)
            if a and s.get("stocked"):
                _stock(c,y,facing)
            _box(c,-350,y,700,23,6,_steel(y,23),"829db0",3)
        for xx in (-337,5):
            _bin(c,xx,-804,332,150)
            _box(c,xx+92,-780,148,18,8,"93b7c7","f0ffff",3)
        # Project the door face and the exposed thickness separately.
        k=cos(a)
        t=52*sin(a)
        edge=390-790*k
        if t>0.1:
            _box(c,edge-t,-1830,t+1,1234,4,"99a9b9","68778a",3)
        if abs(k)>.001:
            with _save(c):
                c.translate(390-(t if k<0 else 0),0)
                c.scale(k,1)
                c.translate(-395,0)
                if k>0:
                    _door(c,-1835,1244)
                    _handle(c,-318,-1020,581,True)
                    _box(c,160,-1727,144,43,12,_steel(-1727,43),"8695a4",3)
                    for i in range(3):
                        _line(c,[(210+i*22,-1696),(222+i*22,-1715)],"748796",6)
                else:
                    _box(c,-395,-1835,790,1244,25,"d2dce5","6c7b90",5)
                    _box(c,-368,-1807,736,1188,18,"f7ffff","97acbd",6)
                    _box(c,-321,-1759,642,1090,28,_grad(-1759,-669,"b4d2df","eaf8fd"),"98adbe",5)
                    for y,h in ((-1595,131),(-1298,139),(-856,173)):
                        _bin(c,-334,y,668,h)
        for y in (-1832,-651):
            _box(c,361,y,38,60,7,_steel(y,60),"657487",3)
