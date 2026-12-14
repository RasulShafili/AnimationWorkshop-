"""Countertop microwave. Bottom at the feet."""
from ..core import _box,_shape,_line,_oval,_grad
from .kitchen_counter import _local,_steel

meta=dict(name="microwave",size_m=(.52,.31),depth_m=.40,
          contacts=dict(handle=(.110,.161),hinge=(-.24,.16),dial=(.205,.113)),animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with _local(c,x,ground_y,px_per_m,facing):
        for a in (-225,175):
            _box(c,a,-22,50,21,4,"575564","3f4050",2)
        _box(c,-259,-309,518,295,17,_grad(-309,-14,"fcf9ee","c2ccd2","9ba0ae"),"686b7c",2)
        _line(c,[(-251,-32),(-251,-296,-253,-302,-232,-302),(236,-302)],"ffffff",4)
        _box(c,-246,-294,401,266,11,_grad(-294,-28,"505566","292b3a"),"383c4a",2.6)
        _box(c,-225,-268,296,209,17,"7a808e","222b3b",3)
        _box(c,-218,-261,282,195,13,_grad(-261,-66,"273044","536074"),"404556",2)
        _oval(c,-78,-106,118,13,"72828f","a2b2bd",2)
        _oval(c,-78,-110,118,12,"57667a","8898a9",2)
        for a,w in ((-120,45),(-63,13),(22,31)):
            _shape(c,[(a,-259),(a+w,-259),(a+w-89,-68),(a-89,-68)],"c9f3ff32")
        for y in (-267,-78):
            _box(c,103,y,32,30,5,"797c89","393d4e",2)
        _box(c,98,-276,24,230,9,_grad(-276,-46,"fcfff8","bbc6d2","979cad"),"596273",2)
        _line(c,[(104,-269),(104,-56)],"ffffff",3)
        _box(c,163,-294,84,266,10,_grad(-294,-28,"535768","383b4b"),"3b3f50",2)
        _box(c,169,-281,72,48,6,"233644","737987",2)
        # Standby clock
        for u in (183,210,227) if facing==1 else (227,200,183):
            _box(c,u-5,-267,10,20,2,"233644","a0fad7",2)
        for v in (-261,-253):
            _oval(c,205-9*facing,v,1.5,1.5,"a0fad7")
        for i in range(3):
            for j in range(2):
                _box(c,174+j*34,-217+i*22,28,13,4,_steel(-217+i*22,13),"242e42",1.4)
        _oval(c,205,-111,31,31,"262d3c","757d89",2)
        _oval(c,205,-113,26,26,_steel(-139,52),"818895",1.6)
        _line(c,[(205,-133),(205,-122)],"515463",3)
        for j,col in enumerate(("ee795a","88cfaa")):
            _box(c,174+j*34,-66,28,20,5,col,"252b3b",2)
        _box(c,183,-60,9,9,1,"fff3e7")
        _shape(c,[(222-4*facing,-61),(222-4*facing,-51),(222+4*facing,-56)],"f5fff8")
