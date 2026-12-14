from .core import _save, _box, _grad, _shape, _line, _oval

def _street(c, scale, ground, offset, lane_y):
    with _save(c):
        c.translate(offset, ground)
        c.scale(scale, scale)
        _box(c,-600,-800,5000,860,0,"d9d3ca")
        for x in range(-495,4000,495):
            _box(c,x,-770,495,603,0,_grad(-700,-167,"d8d0c8","ede2d6"),"b8adb0",2)
            _box(c,x+26,-640,443,410,3,"f4ede0","bcb1ac",2)
            _box(c,x+38,-625,419,384,2,_grad(-625,-241,"adc5d0","d7e5e4"),"9fa6a9",2)
            # Glazing, transom and reflections of the buildings opposite.
            with _save(c):
                c.rectangle(x+40,-624,415,381)
                c.clip()
                _shape(c,[(x+36,-351),(x+124,-351),(x+124,-328),
                          (x+245,-328),(x+245,-386),(x+328,-386),
                          (x+328,-346),(x+455,-346),(x+455,-241),(x+36,-241)],"a7bdc15e")
                for dx,w in ((116,57),(193,18),(407,108)):
                    _shape(c,[(x+dx,-630),(x+dx+w,-630),(x+dx+w-197,-232),
                              (x+dx-197,-232)],"f9ffff51")
            _box(c,x+237,-625,17,384,0,"f7ede0","bbc0bc",1.6)
            _box(c,x+35,-526,425,14,0,"f6ecdf","b3b6b4",1.6)
            _box(c,x+19,-240,456,16,2,"fff4e2","b8afa9",1.8)
            _box(c,x+19,-225,456,10,0,"c6b9b455")
            _box(c,x,-185,495,19,1,"bbb2b2","9d989c",1.3)
            _box(c,x+25,-627,444,11,1,"87838e36")
        # Flagstones, curb, and neutral asphalt.
        _box(c,-600,-166,5000,68,0,_grad(-166,-98,"d5c9bf","eee2d5"),"aba1a1",2)
        for x in range(-495,4000,165):
            _line(c,[(x,-164),(x+(x-1000)*.035,-102)],"c3b9b3",1.7)
        _box(c,-600,-99,5000,22,0,_grad(-99,-77,"fff4e1","c4bcbb"),"a59e9e",1.8)
        for x in range(-450,4000,225):
            _line(c,[(x,-97),(x,-79)],"b0a6a5",1.6)
        _box(c,-600,-77,5000,330,0,_grad(-77,66,"9a98a2","aaa7ae"))
        _box(c,-600,-77,5000,6,0,"69677639")
        for x in range(-310,4000,352):
            _box(c,x,(lane_y-ground)/scale,157,4.5,1.3,"f7eacaaf")

def _silhouette(c, x, base, height, child):
    # A single ink silhouette, measured crown to sole. Feet share the
    # same floor as the three tyre patches in the elevation.
    with _save(c):
        c.translate(x,base)
        c.scale(height/100,height/100)
        col = "4b4958" if child else "393948"
        r = 15 if child else 13.8
        _oval(c,-1,.1,20,1.5,"47465438")
        _oval(c,-1,0,16,.85,"3734434a")
        for d in (-1,1):
            _line(c,[(d*5,-38),(d*6.5,-22),(d*8.1,-5)],col,8.5)
            _box(c,8.1*d-8,-6.7,13,6.7,3.1,col)
            _box(c,8.1*d-8,-2.8,13,2.8,1.1,col)
            _line(c,[(8*d,-63),(13.7*d,-51),(15.6*d,-39)],col,7)
            _oval(c,15.6*d,-36,3.85,4.15,col)
        _box(c,-11,-70,22,36,5.5,col)
        _oval(c,1,-69,12,5.3,col)
        _oval(c,-1,-100+r,r,r,col)

