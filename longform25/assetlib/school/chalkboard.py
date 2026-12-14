import cairo
from ..core import _save, _box, _grad, _line, _shape
from ._parts import frame, slab, bolt, maple

meta=dict(name="Wall chalkboard",size_m=(3.,1.23),width_m=.13,
          anchor="floor under board centre",contacts=dict(tray=(0,.84),board=(0,1.45)),
          animatable=dict(text="multiline string"))

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with frame(c,x,ground_y,px_per_m,facing):
        _box(c,-150,-205,300,123,1.6,_grad(-205,-82,'ffdb98','ce8148'),maple[3],.66)
        _box(c,-146,-201,292,115,.4,'734531')
        _box(c,-145,-200,290,113,0,_grad(-200,-87,'194e46','286959','337462'),'5c412e',.55)
        _shape(c,[(-145,-200),(145,-200),(145,-196),(-142,-196),(-142,-87),(-145,-87)],'143f3b88')
        _line(c,[(-148,-203),(148,-203)],'fff1c0',.8)
        for d in (-1,1):
            for y,k in ((-205,1),(-82,-1)):
                _line(c,[(d*150,y),(d*145,y+k*5)],'a36942',.6)
                bolt(c,d*147.5,y+k*8,1)
            _shape(c,[(d*112,-82),(d*119,-82),(d*114,-76)],'84888d','565f62',.6)
        slab(c,-130,-84,258,3,2,3,('fffce9','d3d8d6','919ca2','606976'))
        _box(c,79,-90,25,5.5,1,'4d535c','383f49',.5)
        slab(c,79,-93,25,4,2,2,maple)
        for a,col in ((-112,'fff9e8'),(-99,'ffdf80'),(-90,'ffaf9b')):
            _box(c,a,-87,8,2,.7,col,'b99c80',.35)
        lines=str((state or {}).get('text','')).splitlines()
        if lines:
            with _save(c):
                c.scale(facing,1)
                c.select_font_face("Nunito ExtraLight")
                c.set_font_size(32)
                ext=[c.text_extents(t) for t in lines]
                scale=min(1,258/max(1,max(e.width for e in ext)),88/(40*len(lines)))
                c.translate(0,-144)
                c.scale(scale,scale)
                c.transform(cairo.Matrix(1,0,-.08,1,0,0))
                c.set_line_width(.75)
                for i,(t,e) in enumerate(zip(lines,ext)):
                    c.move_to(-e.x_bearing-e.width/2,40*(i-(len(lines)-1)/2)+11)
                    c.text_path(t)
                    # A soft edge and dry streaks clipped to the chalk strokes.
                    c.set_source_rgba(1,.99,.87,.55)
                    c.stroke_preserve()
                    c.set_source_rgba(1,.99,.87,.88)
                    c.fill_preserve()
                    with _save(c):
                        c.clip()
                        left,top,right,bottom=c.clip_extents()
                        for j in range(0,int(bottom-top)*2,3):
                            y=top+j/2+.13*(j%4)
                            _line(c,[(left,y),(right,y-.42*(j%6))],'27645322',.24+.08*(j%5))
