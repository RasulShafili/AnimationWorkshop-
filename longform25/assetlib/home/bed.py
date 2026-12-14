"""Head at left. Composite a sleeper after draw_base and before draw_quilt."""
from ..core import _save, _box, _grad, _line, _shape, _path
from ._bedroom import space, oak, screw, edge

meta=dict(name="bed",size_m=(2.1,.98),depth_m=.96,depths_m={"single":.96,"double":1.56},
          contacts={"mattress":(0,.53),"pillow":(-.75,.65),"quilt_edge":(-.52,.64)},
          animatable={"size":("single","double"),"lift":(0,1)})

def _pillow(c,x,y):
    with _save(c):
        c.translate(x,y)
        _shape(c,[(-24,0),(-22,-5),(-24,-12),(-18,-9,-15,-14,1,-13),
                  (15,-13,18,-9,24,-11),(22,-5),(24,0),(12,-2,0,4,-24,0)],
               _grad(-13,1,"fffef4","fff6df","dacbca"),"ae8e86",.43)
        _line(c,[(-22,-5),(-16,-2,15,-1,22,-5)],"d5baba",.45)
        _line(c,[(-17,-10),(-14,-9,-14,-3,-16,.4)],"d7b9ad",.5)
        _shape(c,[(22,-5),(16,-6),(21,-4)],"dac4bc")

def draw_base(c,x,ground_y,px_per_m,facing=1,state=None):
    double=(state or {}).get("size")=="double"
    with space(c,x,ground_y,px_per_m,facing):
        depth=15 if double else 7
        _box(c,-99,-38,199,18,1,"954934",edge,.5)
        for a in (-105,97):
            h=98 if a<0 else 43
            oak(c,a,-h+2,8,h-2)
            oak(c,a-.55,-h,9.1,3)
            _box(c,a+.9,-h+4,6,2,.2,"ae573c99")
        _box(c,-97,-53-depth,194,34+depth,5,_grad(-53-depth,-20,"fffcec","eadcd1","baa6af"),"a38a89",.48)
        _box(c,-97,-53,194,31,5,_grad(-53,-22,"fffef3","f4e5d8","d0bbc0"),"b99e95",.46)
        _line(c,[(-96,-47),(-96,-51,-93,-51,-89,-51),(89,-51)],"dfc8bd",.45)
        if double:
            _pillow(c,-73,-67)
        _pillow(c,-73,-53)
        oak(c,-98,-34,196,18)
        _box(c,-97.5,-20,195,3,.5,"c16a3f")
        for a in (-101,101):
            for b in (-30,-21):
                screw(c,a,b)

def draw_quilt(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    with space(c,x,ground_y,px_per_m,facing):
        depth=15 if s.get("size")=="double" else 7
        h=-57-depth-21*min(1,max(0,s.get("lift",0)))
        outline=[(-53,h+3),(-53,h,-51,h,-48,h),(16,h,35,-57-depth,85,-57-depth),
                 (97,-57-depth,98,-54,97,-42),(97,-26),(92,-23,88,-27,81,-25),
                 (53,-21,34,-27,12,-24),(-8,-21,-27,-27,-49,-23),
                 (-53,-22,-54,-24,-53,-28),(-51,-39,-55,-47,-53,h+3)]
        _shape(c,outline,_grad(h,-22,"97e3da","4cb7b6","308f9c"),"216478",.56)
        with _save(c):
            _path(c,outline)
            c.clip()
            _shape(c,[(-55,h),(98,-75),(98,-50),(81,-64,2,-45,-55,h+12)],"dcfff755")
            for a in (-22,5,32,59,86):
                _line(c,[(a,h),(a+3,-47,a-3,-38,a,-21)],"23768988",.48)
                _line(c,[(a+.55,h),(a+3.55,-47,a-2.45,-38,a+.55,-21)],"d8ffff70",.39)
                _shape(c,[(a-4,-22),(a,-27,a-2,-34,a+4,-40),(a,-32,a+5,-29,a+2,-21)],"18668245")
            for y in (-49,-32,-29):
                _line(c,[(-54,y),(-19,y-4,16,y+4,48,y),(70,y-2,86,y+2,98,y-1)],
                      "23758877" if y==-49 else "b6f3de",.55 if y!=-32 else 1.7)
            _shape(c,[(-54,h),(-36,h),(-33,-47,-39,-33,-34,-20),(-55,-20)],"19687b77")
            _shape(c,[(-55,h),(-39,h),(-36,-47,-42,-33,-37,-20),(-55,-20)],
                   _grad(h,-23,"f4fff4","b5e7db","78babb"),"307d87",.43)
            _line(c,[(-42,h),(-39,-47,-45,-33,-40,-20)],"f7fff0",.8)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    draw_base(c,x,ground_y,px_per_m,facing,state)
    draw_quilt(c,x,ground_y,px_per_m,facing,state)
