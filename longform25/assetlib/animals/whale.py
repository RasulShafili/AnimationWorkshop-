"""Humpback elevation. Surface crown height is measured to the blowholes."""
from ..core import _save, _grad, _shape, _line, _box, _oval, _word, _path
from math import sin, cos, radians, pi

meta = dict(name="Humpback whale", size_m=(14, 3.25), calf_m=(4.5, 1.045),
            anchor="waterline centre", waterline={"adult":1.05,"calf":.3375},
            contacts={"blowholes":(3.75,1.05)}, animatable={"size":("adult","calf"),"pose":("swim","surface","sing")})


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    st=state or {}
    pose=st.get("pose","swim")
    s=px_per_m/100*(4.5/14 if st.get("size")=="calf" else 1)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*s,s)
        c.set_line_join(1)
        c.set_line_cap(1)
        if pose=="sing":
            c.rotate(-pi/2)
        elif pose=="swim":
            c.translate(0,-44)
        ink="273f56"
        # Far flipper and banked flukes, joined at the caudal peduncle.
        _shape(c,[(305,95),(210,240,55,304,-60,313),(-101,310,-4,266,62,208),(173,98)],"93b6c4",ink,3)
        body=[(-554,22),(-451,25,-424,-25,-363,-34),
              (-347,-38,-353,-58,-379,-78),(-332,-80,-326,-56,-293,-54),
              (-178,-53,50,-84,295,-90),(347,-92,349,-106,390,-102),
              (492,-99,680,-46,696,6),(708,44,680,102,621,139),
              (533,207,374,232,180,211),(-110,186,-322,74,-554,64),
              (-601,86,-603,169,-690,194),(-662,161,-716,74,-662,30),
              (-635,23),(-645,15),(-703,-43,-682,-101,-699,-149),
              (-608,-115,-590,-13,-554,22)]
        _shape(c,body,_grad(-100,204,"527893","304b67","263e57"),ink,3)
        with _save(c):
            _path(c,body)
            c.clip()
            _shape(c,[(-560,60),(-180,36,8,186,263,119),(400,94,574,103,703,19),(706,265),(-590,260)],"7296a9")
            belly=[(-392,114),(10,135,206,229,357,64),(431,103,626,89,698,25),(719,262),(-402,260)]
            _shape(c,belly,_grad(65,220,"f3f7ef","b9d7de"))
            with _save(c):
                _path(c,belly)
                c.clip()
                for i in range(13):
                    _line(c,[(130,167+i*5),(368+i*17,159+i*11,483+i*19,77+i*9,704,30+i*3)],"88acb9",2.4)
            _line(c,[(-265,-44),(-78,-44,193,-90,312,-76)],"87abba",6)
            for i in range(14):
                _oval(c,-320+i*26,69+i*4+sin(i*4)*8,3+i%5,2+i%3,"aed0d7")
        _line(c,[(-678,180),(-622,150,-604,79,-561,62)],"cee4e7",8)
        # Mouth tapers up at the corner.
        _line(c,[(374,49),(406,100,624,84,694,27)],ink,5)
        _line(c,[(365,60),(363,51,371,44,382,45)],ink,3)
        _oval(c,337,35,18,15,"7599ac")
        _oval(c,339,34,14,14,"edf7f6")
        _oval(c,342,33,11,12,"182f44")
        _oval(c,346,28,4,4,"ffffff")
        _line(c,[(315,12),(322,5,336,3,345,7)],"203950",4)
        for a,b in [(354,-100),(380,-102)]:
            _oval(c,a,b,11,3,ink)
        for a,b in [(457,-91),(507,-79),(557,-65),(602,-48),(646,-28),(678,-5),
                    (490,-53),(546,-35),(604,-17),(655,4),(582,6),(626,20)]:
            _oval(c,a,b,9,7,"658ca4","41647e",2)
            _oval(c,a-2,b-3,4,2,"a7c7d3")
        # Scalloped leading edge and white ventral margin.
        with _save(c):
            c.translate(248,113)
            c.rotate({"surface":.29,"sing":-.09}.get(pose,0))
            fin=[(21,28),(-21,73,-30,58,-52,84),(-80,110,-96,94,-121,123),
                 (-152,147,-163,133,-200,159),(-273,192,-427,206,-440,177),
                 (-401,153,-338,158,-262,110),(-156,47,-75,-48,5,-33)]
            _shape(c,fin,_grad(-32,200,"365573","7499ad","dae9e7"),ink,3)
            with _save(c):
                _path(c,fin)
                c.clip()
                _shape(c,[(-445,175),(-158,196,-105,52,25,9),(33,217),(-450,220)],"f6faf3")
                for i in range(10):
                    _oval(c,-354+32*i,167-i*i*1.3,5+i%4,3+i%3,"e0eded")
