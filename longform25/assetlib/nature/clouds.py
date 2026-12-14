"""Place ground_y at cloud base altitude. Sizes describe distant scenery."""
from ..core import _save,_shape,_grad,_path,_line
from ._forms import frame

sizes={'puff':(100,43),'bank':(100,25),'wisp':(100,15)}
meta=dict(name='clouds',size_m=sizes['puff'],sizes_m=sizes,anchor='base centre',
          contacts={'base':(0,0)},animatable={'shape':tuple(sizes)},views=('side',))
profiles={
'puff':[(-50,-8),(-49,-15,-44,-18,-38,-17),(-38,-27,-30,-33,-21,-31),
        (-16,-48,10,-47,14,-31),(25,-34,33,-25,32,-18),
        (41,-20,50,-14,50,-7),(50,-1,41,0,30,0),(-36,0),(-47,0,-50,-3,-50,-8)],
'bank':[(-50,-3),(-49,-8,-42,-9,-37,-8),(-34,-15,-26,-17,-21,-14),
        (-18,-21,-9,-22,-5,-19),(3,-30,21,-25,22,-14),
        (29,-17,35,-12,35,-8),(42,-9,49,-7,50,-3),(49,0,32,0,17,0),
        (-34,0),(-42,0,-50,-1,-50,-3)],
'wisp':[(-50,-1),(-45,-4,-39,-3,-34,-5),(-31,-9,-22,-11,-16,-10),
        (-7,-17,6,-16,11,-10),(22,-12,26,-6,32,-5),(36,-4,46,-4,50,-1),
        (36,0,21,0,1,0),(-22,0,-40,0,-50,-1)]}

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    key=(state or {}).get('shape','puff')
    h=sizes[key][1]
    with frame(c,x,ground_y,px_per_m,facing):
        c.scale(100,100)
        rim=profiles[key]
        _shape(c,rim,_grad(-h*.7,0,'fffef9','e4eff6'),'9cbaca',.21)
        _path(c,rim)
        c.clip()
        c.scale(1,h/40)
        _shape(c,[(-52,-11),(-48,-4,-39,-5,-33,-7),(-26,-4,-17,-6,-14,-10),
                (-8,-6,4,-8,8,-14),(16,-10,25,-14,26,-21),
                (35,-17,39,-20,42,-28),(54,-20),(54,1),(-52,1)],'cddfec')
        _shape(c,[(-25,-14),(-23,-23,-13,-26,-8,-23),(-4,-32,8,-34,14,-26),
               (5,-31,-3,-25,-5,-19),(-12,-23,-20,-20,-25,-14)],'ffffff')
