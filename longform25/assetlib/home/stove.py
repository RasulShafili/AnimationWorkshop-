"""Electric range. burner_on accepts a boolean or four flags in back-to-front order."""
from math import sin,cos
from ..core import _box,_oval,_line,_grad,_shape
from .kitchen_counter import _local,_steel,_top,TOP_BACK,TOP_DEPTH,TOP_FRONT

meta=dict(name="stove",size_m=(.76,.99),depth_m=.65,
          contacts=dict(cooktop=(0,.9),oven_handle=(0,.667),oven_hinge=(0,.204),
                        burners=((-.18,.9),(.18,.9),(-.18,.9),(.18,.9))),
          animatable={"burner_on":"bool or four flags"})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    on=(state or {}).get("burner_on",False)
    if not isinstance(on,(tuple,list)):
        on=[on]*4
    with _local(c,x,ground_y,px_per_m,facing):
        for xx in (-345,275):
            _box(c,xx,-59,70,57,7,"5b5966","393949",4)
        _box(c,-369,-884,738,844,14,_grad(-884,-40,"dce2e5","8e90a0"),"676677",5)
        _box(c,-355,-180,710,132,9,_grad(-180,-48,"d5dade","a0a5b2"),"686a7c",4)
        _box(c,-206,-163,412,27,9,"626374","f7f0ee",3)
        _box(c,-358,-718,716,528,17,_grad(-718,-190,"454557","26293a"),"292839",5)
        _box(c,-302,-604,604,355,29,"626574","898c97",4)
        _box(c,-290,-592,580,331,20,_grad(-592,-261,"282a39","485267"),"242639",5)
        for yy in (-457,-367):
            _shape(c,[(-279,yy),(-227,yy-21),(227,yy-21),(279,yy)],"596176","34374b",3)
            _line(c,[(-278,yy),(278,yy)],"8b95a6",6)
        for u,w in [(-89,96),(28,29),(201,53)]:
            _shape(c,[(u,-589),(u+w,-589),(u+w-161,-264),(u-161,-264)],"e4ffff24")
        for xx in (-318,271):
            _box(c,xx,-681,47,51,9,"888997","535564",3)
            _box(c,xx,-216,47,24,4,_steel(-216,24),"666879",3)
        _box(c,-331,-684,662,36,12,_steel(-684,36),"5b5d6b",4)
        _box(c,-374,-850,748,129,9,_grad(-850,-721,"f6f7f3","b6bbc7"),"747784",4)
        _box(c,-107,-826,214,81,10,"393b4b","9396a3",4)
        # Seven-segment clock is drawn in reading order on either facing.
        for x0 in (-71,-30,30,71):
            digit=1 if x0*facing==-71 else (2 if x0*facing==-30 else 0)
            for j,(u,v,U,V) in enumerate([(0,0,23,0),(23,0,23,19),(23,24,23,43),(0,43,23,43),(0,24,0,43),(0,0,0,19),(0,21,23,21)]):
                if str(j) in ("012345","12","01643")[digit]:
                    _line(c,[(x0+(u-12)*facing,v-807),(x0+(U-12)*facing,V-807)],"a4fce0",5)
        for y in (-793,-777):
            _oval(c,0,y,3,3,"abffe2")
        for i,xx in enumerate((-298,-179,179,298)):
            _oval(c,xx,-780,39,39,"727680","5a5866",3)
            _oval(c,xx,-786,34,34,_steel(-820,68),"686878",3)
            a=1.9 if on[i] else 0
            _line(c,[(xx,-786),(xx+25*sin(a),-786-25*cos(a))],"4b4958",6)
            _oval(c,xx+43,-821,6,6,"ff7147" if on[i] else "848394","72616a",2)
        _box(c,-378,TOP_FRONT+2,756,50,6,_steel(TOP_FRONT,52),"666978",4)
        _top(c,760,"747685","585967")
        _box(c,-366,TOP_BACK+5,732,TOP_DEPTH-10,6,"353847","b9c1cc",3)
        for i,r in enumerate((105,128,143,106)):
            xx=180 if i%2 else -180
            yy=TOP_BACK+TOP_DEPTH*(.28 if i<2 else .72)
            hot=on[i]
            _oval(c,xx,yy,r+11,17,"863c44" if hot else "232535","ff8766" if hot else "9193a0",2)
            for j in range(4):
                _oval(c,xx,yy,r*(1-j*.23),13-j*3,"ad4036" if hot else "303043","ffad58" if hot else "666578",2)
