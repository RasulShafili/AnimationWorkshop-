"""Keys & Cargo medium-duty delivery truck. Only pycairo is required.

draw(c, x, ground_y, px_per_m, facing=1, state=None)
The anchor is the midpoint of the near tyre contact line. Positive wheel
angles roll toward the cab. Set state["view"] to "3/4" for the front view.
All artwork uses centimetres, +x toward the bonnet, -y up, +z away.
"""
from contextlib import contextmanager
from functools import lru_cache
from math import atan2, cos, pi, radians, sin, tau

import cairo


_AXLES = (103, 202, 663)
_R = 41
_PIVOT = (393, -62)
_PITCH = radians(2.08)

meta = {
    "name": "Keys & Cargo",
    "size_m": (7.5, 3.4),
    "width_m": 2.4,
    "anchor": "middle of near ground line",
    "views": ("side", "3/4", "rear"),
    # Metres relative to anchor, right facing, height positive up, at rest.
    "contacts": {
        "tyres": tuple(((a - 375) / 100, 0.) for a in _AXLES),
        "cab_step": (1.79, .48), "cab_door": (1.68, 1.55),
        "driver_seat": (1.86, 1.31), "rear_door": (-3.68, 1.08),
    },
    "animatable": {
        "wheel_angle": "radians", "brake_dip": (0., 1.),
        "smoke": (0., 1.), "driver": (False, True),
    },
}


@contextmanager
def _save(c):
    c.save()
    try:
        yield
    finally:
        c.restore()


@lru_cache(maxsize=256)
def _rgb(col):
    return tuple(b / 255 for b in bytes.fromhex(col if len(col) == 8 else col + "ff"))


def _paint(c, color):
    if isinstance(color, str):
        c.set_source_rgba(*_rgb(color))
    else:
        c.set_source(color)


def _grad(y0, y1, *colors):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for n, color in enumerate(colors):
        g.add_color_stop_rgba(n / (len(colors) - 1), *_rgb(color))
    return g


def _finish(c, fill, edge=None, lw=1):
    _paint(c, fill)
    if edge is None:
        c.fill()
    else:
        c.fill_preserve()
        _paint(c, edge)
        c.set_line_width(lw)
        c.stroke()


def _path(c, pts, closed=True):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:
        if len(p) == 2:
            c.line_to(*p)
        else:
            c.curve_to(*p)
    if closed:
        c.close_path()


def _shape(c, pts, *style):
    _path(c, pts)
    _finish(c, *style)


def _line(c, pts, col, w=1):
    _path(c, pts, False)
    _paint(c, col)
    c.set_line_width(w)
    c.stroke()


def _rect(c, x, y, w, h, r):
    r = min(r, w/2, h/2)
    c.new_path()
    if r == 0:
        c.rectangle(x, y, w, h)
        return
    for i, (cx, cy) in enumerate(((x+w-r, y+r), (x+w-r, y+h-r),
                                  (x+r, y+h-r), (x+r, y+r))):
        c.arc(cx, cy, r, (i-1)*pi/2, i*pi/2)
    c.close_path()


def _box(c, x, y, w, h, r, *style):
    _rect(c, x, y, w, h, r)
    _finish(c, *style)


def _oval(c, x, y, rx, ry, *style):
    with _save(c):
        c.translate(x, y)
        c.scale(rx, ry)
        c.new_path()
        c.arc(0, 0, 1, 0, tau)
    _finish(c, *style)


class _View:
    """Orthographic projection. Pitch only affects points on the sprung body."""
    def __init__(self, three, dip):
        yaw = radians(38) if three else 0.
        elevation = radians(7.5) if three else 0.
        self.three = three
        self.u, self.v = cos(yaw), sin(yaw)
        self.e, self.h = sin(elevation), cos(elevation)
        self.pitch = dip * _PITCH

    def point(self, x, y, z, body=True):
        if body:
            ax, ay = _PIVOT
            co, si = cos(self.pitch), sin(self.pitch)
            x, y = ax + (x-ax)*co - (y-ay)*si, ay + (x-ax)*si + (y-ay)*co
        x -= 375
        return self.u*x + self.v*z, self.e*(self.v*x - self.u*z) + self.h*y

    @contextmanager
    def plane(self, c, z=0, *, front=None, body=True):
        # Local horizontal is length on a side face, width on an end face.
        def at(a, b):
            if front is None:
                return self.point(a, b, z, body)
            return self.point(front, b, a, body)

        x, y = at(0, 0)
        u, v = at(1, 0)
        w, h = at(0, 1)
        with _save(c):
            c.transform(cairo.Matrix(u-x, v-y, w-x, h-y, x, y))
            yield

    def strip(self, c, a, b, near, far, *style):
        pts = (self.point(*a, near), self.point(*b, near),
               self.point(*b, far), self.point(*a, far))
        _shape(c, pts, *style)


_PLUM = "422e40"
_INK = "393543"
_TRIM = "93432e"
_RUBBER = "262431"
_RED = "d4512e"


def _word(c, text, x, y, w, h, col, tracking=0):
    """Fit vector glyph outlines by ink bounds, independent of screen scale."""
    with _save(c):
        matrix = c.get_matrix()
        c.identity_matrix()
        c.select_font_face("Montserrat XB", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        opts = cairo.FontOptions()
        opts.set_hint_metrics(cairo.HINT_METRICS_OFF)
        opts.set_hint_style(cairo.HINT_STYLE_NONE)
        c.set_font_options(opts)
        c.set_font_size(100)
        c.new_path()
        cursor = 0
        for ch in text:
            c.move_to(cursor, 0)
            c.text_path(ch)
            cursor += c.text_extents(ch).x_advance + tracking
        l, t, r, b = c.fill_extents()
        path = c.copy_path()
        c.set_matrix(matrix)
        c.new_path()
        c.translate(x, y)
        c.scale(w / (r-l), h / (b-t))
        c.translate(-l, -t)
        c.append_path(path)
        _finish(c, col)


def _piano(c):
    """A painted baby grand, keyboard seen over the near cheek."""
    dark, gold = _PLUM, "e88136"
    # Tapered legs, brass shoes and lyre.
    for x in (14, 76, 102):
        _shape(c, [(x-4,59),(x+5,59),(x+2,102),(x-2,102)], dark)
        _box(c,x-3.3,100,6.6,4.2,1.4,gold)
    _line(c,[(83,77),(82,91),(92,91)],dark,3)
    _line(c,[(83,93),(89,93)],gold,2.5)
    # Raised lid and prop stick.
    _line(c,[(57,20),(67,50)],dark,3)
    _shape(c,[(5,47),(5,41),(26,25,54,13,88,4),(94,2,97,7,92,10),
              (7,49)],dark)
    _line(c,[(27,40),(89,13)],gold,2.5)
    _shape(c,[(5,46),(93,46),(94,57),(110,61),(110,78),(70,78),
              (51,78,53,59,23,63),(11,65,4,58,5,46)],dark)
    _line(c,[(10,51),(86,51)],"825464",1.5)
    _box(c,59,61,48,11,1.5,"fff4d7")
    for j in range(1,11):
        x = 59 + j*48/11
        _line(c,[(x,61),(x,72)],dark,.7)
        if j not in (3,7,10):
            _box(c,x-1.5,60,3,7.4,.4,dark)
    _line(c,[(62,74.7),(107,74.7)],gold,1.4)
    # Two beamed quavers.
    _shape(c,[(2,8),(24,2),(24,21),(21,21),(21,9),(5,13),(5,27),(2,27)],_RED)
    for x,y in ((-.5,27),(18.5,21)):
        _oval(c,x,y,5.5,4,_RED)


def _decal(c, facing):
    # Sign painter's layout is independent of vehicle facing.
    with _save(c):
        c.translate(255, -227)
        c.scale(facing, 1)
        with _save(c):
            c.translate(-204,-58)
            _piano(c)
        _word(c, "KEYS", -78, -36, 100, 34, _PLUM)
        _word(c, "&", 30, -33, 26, 31, "d45930")
        _word(c, "CARGO", 64, -36, 136, 34, _PLUM)
        _word(c, "PIANO DELIVERY", -47, 14, 216, 17.5, "974632", 12)
        for x in (-77,178):
            _line(c,[(x,23),(x+21,23)],"df803d",2.6)


def _marker(c, x, y, rear=False):
    _box(c,x-6,y-2.6,12,5.2,2.3,"753e38","883d2c",.65)
    _box(c,x-4.8,y-1.9,9.6,3.65,1.7,"f85c41" if rear else "ffb537")
    _line(c,[(x-3,y-.8),(x+2.7,y-.8)],"ffe6a3",.85)


def _bolt(c, x, y, r=.85):
    _oval(c,x,y,r,r,"817984")
    _oval(c,x-.12*r,y-.3*r,r*.78,r*.64,"e2ddda")


def _cargo(c, view, facing):
    if view.three:
        # A little of the aluminium roof and the forward bulkhead shows.
        view.strip(c,(6,-339),(497,-339),-6,234,"eee2d1","918889",1)
        view.strip(c,(16,-339),(487,-339),6,222,"f4e9d7","cec0b2",.75)
        for xx in range(78,489,82):
            _line(c,[view.point(xx,-339,6),view.point(xx,-339,222)],"d6cbbf",.9)
        with view.plane(c,front=497):
            _box(c,-6,-339,240,235,2,"bd502e",_TRIM,1.2)
            _box(c,1,-330,226,214,2,_grad(-330,-120,"da6238","ac472f"))
            for z in (6,65,116,169,224):
                _line(c,[(z,-326),(z,-120)],"a8442f",1.45)
                _line(c,[(z+2,-326),(z+2,-120)],"e58250",1.8)
            _box(c,225,-335,8.5,230,1,"ad9b93","75636b")
            _box(c,-5,-339,239,8,1.5,"beb4ae","746971")
            for z in (12,211):
                _marker(c,z,-325)
    with view.plane(c,-6):
        _box(c,6,-337,491,234,4,_grad(-337,-103,"fc9b5e","ef703b","d5532e"),_TRIM,1.5)
        # Foreshortened slat ends, roller guides and latch at the rear jamb.
        _box(c,5,-333,18,226,1,"615b66","5a5056")
        for i in range(14):
            y = -328 + 15.2*i
            _box(c,7,y,12,14.6,.8,_grad(y,y+14,"e3deda","b1acb0"),"736b73",.75)
            _line(c,[(8,y+1.3),(18,y+1.3)],"fff3de",.7)
        _box(c,4,-333,3.6,221,1,"aeaab2","756873",.8)
        _box(c,17.5,-334,6.8,229,1,"ddd6cb","796969")
        for y in (-318,-254,-190,-123):
            _box(c,16,y,10,6,1,"b1a5a5","786976",.85)
            _bolt(c,21,y+3,1.15)
        _box(c,9,-139,6,16,1,_INK)
        _line(c,[(14,-138),(11,-127)],"f2dac1",1.6)
        # Enamel panel and the two swept bands along its sill.
        _box(c,29,-322,452,199,5,"ffb271","b94928",1.1)
        _box(c,30,-321,450,196,4,_grad(-321,-125,"fff2d5","ffe9c2","f8cf9c"),"f8b36f",1.15)
        with _save(c):
            _rect(c,30,-321,450,196,4)
            c.clip()
            _shape(c,[(28,-308),(184,-288,338,-331,482,-292),(482,-325),(28,-325)],"fff7ddab")
            _shape(c,[(29,-161),(126,-113,360,-163,481,-148),(481,-121),(29,-121)],"f1a34c")
            _shape(c,[(28,-150),(135,-111,318,-156,482,-137),(482,-120),(28,-120)],"e66a34")
            _line(c,[(29,-165),(126,-117,360,-167,481,-152)],"fff6d9",2.2)
        _decal(c,facing)
        # Corner caps, roof flashing, lower rub rail and conspicuity tape.
        _box(c,484,-335,12.7,229,1.8,"ccc2bc","80584b",.9)
        _box(c,485,-335,4,225,.5,"fff2d7")
        _box(c,4.5,-339.4,493,8.4,2,_grad(-339,-331,"fff7e0","e4d9ca","b2aab0"),"847578",1.2)
        _line(c,[(26,-330),(483,-330)],"ffd795",1.45)
        _box(c,4,-114,494,11.4,1.6,_grad(-114,-103,"ded6ca","aca4a5"),"71626a",1)
        _line(c,[(5,-113),(495,-113)],"fff0d9",1.3)
        for x in (36,145,255,365,464):
            _marker(c,x,-119,x==36)
        for x in (38,459):
            _marker(c,x,-326,x==38)
        for x in range(29,466,64):
            _box(c,x,-110.8,56,5.4,.9,"fff2dd","93817d",.6)
            _box(c,x,-110.8,27,5.4,.7,"d9503e","a64431",.55)
        for y in range(-318,-119,25):
            _bolt(c,491,y,1.12)
        for x in range(19,495,32):
            _bolt(c,x,-335)
        _box(c,2,-158,6.7,27,1.3,"843642","6a3036",.85)
        _box(c,3,-156,4.8,10,1,"ff6a50")
        _box(c,3,-144,4.8,5,1,"ffb54a")


def _tread(c, dx, dy, angle):
    """Extrude the exposed half of the tread to the inboard sidewall."""
    a = atan2(dy, dx)
    c.new_path()
    c.arc(dx,dy,_R,a-pi/2,a+pi/2)
    c.arc(0,0,_R,a+pi/2,a+3*pi/2)
    c.close_path()
    _finish(c,_grad(-41,41,"464351","363443","242230"),"262432",1.1)
    for k in range(38):
        t = (k*tau/38 + angle - a) % tau
        if cos(t) <= 0:
            continue
        x, y = _R*cos(t+a), _R*sin(t+a)
        for start,end in ((.03,.30),(.36,.64),(.7,.97)):
            _line(c,[(x+start*dx,y+start*dy),(x+end*dx-1.4,y+end*dy+.7)],
                  "232231",1.25)
    for k in (1/3,2/3):
        c.new_path()
        c.arc(dx*k,dy*k,_R,a-pi/2,a+pi/2)
        _paint(c,"22202f")
        c.set_line_width(1.45)
        c.stroke()


def _tyre(c, view, axle, z, angle, outer=False):
    with view.plane(c,z,body=False):
        c.rectangle(axle-44,-85,118,85)
        c.clip()
        c.translate(axle,-40)
        if view.three:
            width = 28 if axle == _AXLES[-1] else 23
            _tread(c,width*view.v/view.u,-width*view.e/(view.h*view.u),angle)
        _oval(c,0,0,40.45,40.45,_grad(-41,41,"484454","322f3f","24232e"),"24222f",1.1)
        _oval(c,0,0,36,36,"363340","252332",1.3)
        if not outer:
            _oval(c,0,0,25,25,"46414d","201e2b")
            _oval(c,0,0,17,17,"302c39")
            return
        _oval(c,0,0,34.9,34.9,_grad(-35,35,"514c59","363240","2a2835"))
        _oval(c,0,0,29,29,"373544","242132",.9)
        _oval(c,0,0,26.6,26.6,"292836","554e59",.9)
        _oval(c,0,0,24.5,24.5,_grad(-24,24,"fffbea","c0bec6","9394a2"),"211f2d",1)
        _oval(c,0,0,21.8,21.8,_grad(-22,22,"666473","b2aeb5","eae1d7"),"716d7a",1)
        _oval(c,0,0,19.8,19.8,_grad(-20,20,"eae6dc","c0bdc3","a3a2b0"),"777584",.8)
        # Only angular details roll. Sidewall light and rim shading stay put.
        with _save(c):
            c.rotate(angle)
            for i in range(38):
                _line(c,[(1,-39.7),(-.7,-37.2)],"242230",1.45)
                c.rotate(tau/38)
            for i in range(8):
                _oval(c,0,-15.8,3.2,2.85,"484652","faf2de",.68)
                _line(c,[(-2,-16.9),(0,-18.6,2,-17,2.2,-16.6)],"322f3f",1)
                c.rotate(pi/4)
        _oval(c,0,0,10.9,10.9,"7b7785","66616e",.9)
        with _save(c):
            c.rotate(angle+pi/8)
            for i in range(8):
                _bolt(c,0,-9,1.53)
                c.rotate(pi/4)
        if axle == _AXLES[-1]:
            _oval(c,0,0,6.6,6.6,_grad(-7,7,"fff5e5","c3c1ca","9592a3"),"615e6a")
            _oval(c,0,0,4,4,"b3b1bf","eae3db",.7)
        else:
            _oval(c,0,0,6.4,6.4,_grad(-6,6,"9997a4","5a5867"),"45434e")
            _oval(c,-.7,-.15,4.3,4.5,"cac7c5","43424e",.8)


def _frame(c, view):
    # Far frame rail and underside. The axle tubes stay with the tyres.
    if view.three:
        for a in _AXLES:
            with view.plane(c,front=a,body=False):
                _box(c,20,-48,191,15,2,"302d39","23212e")
                _box(c,91,-55,46,31,10,"383443","292634")
        view.strip(c,(15,-100),(732,-100),5,221,"413946","39313c")
        with view.plane(c,210):
            _box(c,16,-99,710,29,1,"4f4850",_INK)
            _box(c,285,-90,210,52,4,"494552",_INK)
        with view.plane(c,front=23):
            _box(c,1,-51,223,14,2,"716e79",_INK)
        with view.plane(c,front=725):
            _box(c,8,-89,216,37,2,"423c48",_INK)
    with view.plane(c,25):
        _box(c,10,-104,715,35,1.5,_grad(-104,-69,"312d3a","554e59"),_INK,1.5)
        _box(c,12,-77,710,6,1,"6b6471",_INK)
        # Rear underride bar, lamps, suspension beams and spring shackles.
        _shape(c,[(12,-80),(28,-80),(47,-42),(16,-42)],"564e59",_INK)
        _box(c,.65,-52,43,15,2.3,"817c88",_INK,1.3)
        _line(c,[(4,-49),(40,-49)],"c7c1bf",2.5)
        _box(c,1,-91,30,13,2,"4b424e",_INK)
        _box(c,2,-90,12,10,1.4,"dd4441","913745",.9)
        _box(c,15,-90,8,10,1.4,"ffae42","b6683f",.8)
        _box(c,24,-90,5,10,1,"fff1cf","b39179",.7)
        _shape(c,[(31,-74),(69,-74),(51,-59),(31,-59)],"514754",_INK)
        for ax in _AXLES:
            _box(c,ax-12,-74,24,37,4,"46404a",_INK)
        _line(c,[(91,-46),(128,-26,186,-26,220,-46)],"383440",12)
        _line(c,[(91,-46),(128,-26,186,-26,220,-46)],"706875",3)
        _box(c,141,-76,24,34,4,"66616e",_INK)
        _bolt(c,153,-48,3)
        # Underbody exhaust with swept, rearward-facing outlet.
        _line(c,[(385,-64),(300,-64),(289,-64,295,-37,271,-37)],"45414d",10)
        _line(c,[(385,-65),(300,-65),(289,-65,295,-38,271,-38)],"98909a",6)
        _oval(c,271,-37,2.3,4.5,"373440","666471",1)
    with view.plane(c,4):
        # Alloy tank, two tension straps, filler cap, and tool locker.
        _box(c,304,-86,119,52,10,_grad(-86,-34,"756f7d","d9d6d3","918f9c"),"534f5b",1.3)
        _box(c,308,-75,111,8,2,"ede5d7")
        _box(c,309,-44,109,7,2,"837e8b")
        for x in (320,397):
            _box(c,x,-87,10,54,2,"585360","383643",.9)
            _line(c,[(x+2,-82),(x+2,-38)],"989099",1.5)
            _bolt(c,x+5,-77,1.45)
        _oval(c,347,-72,7,6,"655f68",_INK,.9)
        _oval(c,347,-73,5,4.4,"9a959d")
        _line(c,[(343,-73),(351,-73)],"5e5865",1.6)
        _box(c,434,-91,63,49,3,"6d6876",_INK)
        _box(c,437,-87,57,40,2.3,_grad(-87,-47,"a09ca4","736f7f"),"534d59")
        _box(c,456,-82,19,8,1.3,"494755",_INK,.7)
        _box(c,459,-81,13,4,1,"d5cfcf")
        for x in (443,479):
            _box(c,x,-49,9,4,1,"b3aeb6","4a4853",.7)
        # Rear pair share a pressed steel arch and a full-width splash flap.
        _shape(c,[(36,-54),(56,-54),(52,-16),(32,-16)],"403c4a","292633",1.2)
        _line(c,[(36,-22),(50,-22)],"716c79",1.8)
        _shape(c,[(39,-50),(47,-88,65,-100,98,-100),(206,-100),
                  (242,-100,255,-81,263,-50),(253,-48),(245,-71),
                  (81,-71),(52,-48)],"383441","292532",1.4)
        lip = [(41,-48),(49,-86,67,-96,99,-96),(208,-96),(238,-96,252,-78,259,-49)]
        _line(c,lip,"3f3b47",8)
        _line(c,lip,"847e86",4.5)
        _line(c,[(60,-85),(70,-94,82,-97,99,-97),(207,-97)],"b9b3b6",1.4)
        _box(c,252,-55,12,8,1,"57525e","37313e")
        _bolt(c,258,-51,1.3)


def _driver(c):
    # Painted behind the beltline, with the seat and steering column.
    _oval(c,563,-170,25,20,"aa5138","673e37",1.3)
    _oval(c,563,-181,23,11,"da7550","803f35",1)
    _line(c,[(569,-177),(582,-162),(600,-179)],"844331",15)
    _line(c,[(569,-177),(582,-162),(600,-179)],"df7950",12)
    g = cairo.RadialGradient(558,-221,2,566,-210,24)
    for k,col in ((0,"48424c"),(.55,"221e2a"),(1,"13131b")):
        g.add_color_stop_rgba(k,*_rgb(col))
    _oval(c,566,-210,23.3,23.3,g,"14121c",1.2)
    _oval(c,566,-210,22.6,22.6,"ffffff00","736b76",.64)
    with _save(c):
        c.translate(556,-223)
        c.rotate(-.49)
        _oval(c,0,0,5,2.5,"fff4e958")
    for ex in (569,581):
        _oval(c,ex,-209,2.35,4.45,"fff8f0")
        _line(c,[(ex-2.7,-216),(ex-1,-218,ex+1,-218,ex+2.6,-216)],"fff9f2",1.3)
    _oval(c,563,-202,3.3,1.75,"ee9696")
    _oval(c,585,-202,1.9,1.45,"ee9696")
    _line(c,[(571,-200),(573,-198,576,-198,578,-200)],"fff5ed",1.25)


def _window(c, driver):
    surround = [(525,-169),(525,-236),(525,-246,530,-250,539,-250),
                (592,-250),(600,-250,605,-247,608,-240),
                (633,-182),(636,-175,635,-168,628,-168),(531,-168)]
    glass = [(529,-173),(529,-236),(529,-243,533,-246,540,-246),
             (592,-246),(599,-246,602,-242,604,-238),(629,-181),
             (632,-174,631,-172,626,-172)]
    _shape(c,surround,"403c48","813c2c",1.8)
    _shape(c,glass,_grad(-246,-172,"305063","6290a0","94b2b6"),"272f3b",1)
    with _save(c):
        _path(c,glass)
        c.clip()
        # Far sill, upholstery and seat back.
        _shape(c,[(521,-182),(576,-188),(633,-184),(636,-163),(523,-164)],"49616c")
        _box(c,533,-211,14,30,5,"494453","343143")
        _box(c,531,-190,27,36,7,"524953","332d3d")
        _shape(c,[(605,-167),(614,-188),(640,-193),(640,-162)],"394451","2b3440")
        _line(c,[(617,-167),(602,-181)],"363542",4)
        with _save(c):
            c.translate(602,-181)
            c.rotate(-.8)
            _oval(c,0,0,13,3.9,"4c5c67","2c2b38",2.3)
        if driver:
            _driver(c)
            _oval(c,598,-178,6.1,6.3,"25212e","14121b",.8)
            _oval(c,596,-181,1.9,1.1,"605864")
        _shape(c,[(524,-246),(615,-246),(608,-239),(524,-239)],"25283762")
        for x,w in ((535,13),(553,4),(596,8)):
            _shape(c,[(x,-249),(x+w,-249),(x-34+w,-169),(x-34,-169)],
                   "d0f4f921" if driver else "d8fcff42")
        _shape(c,[(603,-243),(641,-176),(632,-170),(622,-170)],"233c4885")
    _line(c,[(529,-177),(529,-236),(529,-243,533,-246,540,-246),(592,-246)],
          "a4c4cd",1.6)
    _line(c,[(528,-169),(629,-169)],"716775",1.1)
    _line(c,[(528,-166),(622,-166)],"ffc387",1.3)


def _mirror(c,x,y,far=False):
    with _save(c):
        c.translate(x,y)
        if far:
            c.scale(1.3,1)
        _shape(c,[(-26,8),(-21,0),(-15,0),(-11,11),(-24,11)],"514c58",_INK)
        _line(c,[(-21,6),(2,6),(2,-12)],"373643",6)
        _line(c,[(-20,4),(0,4),(0,-10)],"8f8a95",1.6)
        _box(c,-8,-35,18.5,37,4.5,_grad(-35,2,"656371","413e4b"),"322f3d",1.3)
        if not far:
            _box(c,-5.7,-32,11,22,2.6,_grad(-32,-10,"95b4c0","57727b"),"343441",.9)
            _box(c,-5.7,-8,11,7,1.8,"829aa5","332e3e",.8)
            _line(c,[(-4,-19),(1,-30)],"c3e2eb",1.4)
        _line(c,[(8,-27),(8,-6)],"99939c",1.1)
        _box(c,7,-15,3,6,1,"f8a641","bc5d32",.6)


def _side_cab(c, view, driver):
    with view.plane(c,7):
        # Folded step brackets and front mud flap.
        _shape(c,[(596,-61),(608,-61),(607,-14),(591,-14)],"46414d",_INK)
        _line(c,[(596,-20),(605,-20)],"87808b",1.6)
        _box(c,511,-82,87,40,4,"57525e",_INK,1.3)
        for x,y,w in ((512,-69,86),(506,-49,92)):
            _box(c,x,y,w,8,2,_grad(y,y+8,"e2dad3","a7a7b1","817d8a"),"44414e",1)
            _line(c,[(x+4,y+1.2),(x+w-3,y+1.2)],"fff1da",1.2)
            for i in range(7):
                _box(c,x+7+11*i,y+3,6,1.5,.7,"686976")
        # Wheel housing is deep enough for full spring compression.
        with _save(c):
            c.rectangle(602,-110,118,64)
            c.clip()
            _oval(c,663,-48,58,52,"302c39","393541")
        _box(c,606,-68,111,19,3,"302c39")
        cab = [(509,-77),(509,-237),(509,-257,518,-265,538,-265),
               (596,-265),(610,-265,619,-259,625,-246),(660,-173),
               (719,-160),(734,-157,740,-148,740,-133),(740,-70),
               (720,-70),(713,-108,611,-107,606,-67),
               (518,-67),(511,-67,509,-70,509,-77)]
        _shape(c,cab,_grad(-265,-67,"ff9c58","ef733d","d65731"),_TRIM,1.55)
        # Reflections on the roof lip and red kick panel.
        _line(c,[(512,-232),(512,-255,518,-262,538,-262),(595,-262),
                 (610,-262,617,-254,621,-246)],"ffd28b",2.65)
        _shape(c,[(510,-88),(605,-88),(603,-68),(516,-68),(510,-76)],"b94629")
        _line(c,[(512,-88),(606,-88)],"fa9755",2.2)
        _line(c,[(512,-73),(598,-73)],"f27a42",1.8)
        _shape(c,[(511,-232),(515,-240),(516,-82),(511,-80)],"ffbc777c")
        # Door stamping and window frame.
        door = [(521,-87),(521,-236),(521,-250,527,-254,539,-254),(593,-254),
                (605,-254,608,-250,612,-242),(638,-185),(643,-174,641,-163,640,-156),
                (632,-111),(611,-83),(525,-83),(522,-83,521,-84,521,-87)]
        _line(c,door,"a74628",1.6)
        _line(c,[(524,-98),(524,-86),(609,-86),(630,-112)],"ffab68",1.1)
        _window(c,driver)
        # Raked edge of windshield. The full screen occupies the front plane.
        _shape(c,[(611,-250),(619,-247),(654,-174),(646,-174)],
               _grad(-250,-174,"85afbf","456877"),"47404a",1.4)
        _line(c,[(618,-242),(647,-181)],"c8e5e7",1.5)
        _line(c,[(642,-170),(658,-170)],"453e48",3)
        _line(c,[(514,-161),(636,-161)],"ffab6e",1.6)
        _line(c,[(516,-159),(629,-159)],"c85731",.8)
        _box(c,531,-154,25,8.5,3,"b1472b","9f412b",.9)
        _box(c,530,-155,25,5.5,2,"544953","703f36",1)
        _line(c,[(533,-153),(550,-153)],"e0d1c4",2.6)
        _oval(c,534,-141.5,1.9,1.9,"edcfac","813a2b",.9)
        _line(c,[(532,-99),(601,-99),(611,-110)],"c5502d",1.4)
        _line(c,[(531,-97),(603,-97),(612,-108)],"fa9155",1.6)
        # Small fleet insignia on the cab.
        _box(c,569,-138,32,15,3,"faab61","bd4c2b",.8)
        _box(c,570,-137,30,13,2,"fff1cf")
        for i in range(1,7):
            _line(c,[(570+4.3*i,-137),(570+4.3*i,-124)],_PLUM,.65)
            if i != 3:
                _box(c,569+4.3*i,-137,2.5,8,.4,_PLUM)
        # Bonnet contour, side vents and amber turn signal.
        _shape(c,[(658,-172),(721,-158),(733,-155,738,-148,739,-138),
                  (652,-147)],"f88a47")
        _line(c,[(660,-170),(718,-157),(727,-155,733,-152,735,-145)],"ffbe75",2.6)
        _line(c,[(658,-169),(647,-125),(650,-116),(703,-116)],"af4627",1.35)
        _line(c,[(655,-146),(735,-139)],"bc4b2c",1.35)
        _box(c,659,-140,30,13,3,"b94b2b","904330",.85)
        for i in range(4):
            x = 664 + i*6
            _line(c,[(x,-130),(x+2,-137)],"6d4040",2.5)
            _line(c,[(x+1.9,-129),(x+4,-136)],"fa9150",1.1)
        _marker(c,698,-132)
        # Rolled front fender.
        lip = [(599,-57),(601,-98,625,-105,662,-105),
               (699,-105,718,-100,724,-65),(715,-58),
               (708,-93,691,-95,662,-95),(631,-95,615,-89,611,-57)]
        _shape(c,lip,_grad(-105,-61,"ffab5d","e76632","c4492d"),"943f2b",1.4)
        _line(c,[(601,-61),(604,-93,621,-102,662,-102),
                 (692,-102,710,-98,716,-82)],"ffce83",2.1)
        _line(c,[(610,-58),(614,-91,632,-96,662,-96),
                 (695,-96,708,-91,716,-59)],"593e40",3)
        # Wrap-around light cluster and the end of the radiator grille.
        _shape(c,[(710,-136),(739,-134),(739,-112),(717,-112),
                  (713,-112,710,-124,710,-136)],"5b4750","8f3b27",1.1)
        _shape(c,[(713,-133),(740,-131),(740,-117),(717,-117)],
               _grad(-133,-117,"fffeed","ffe3a0"),"ad7750",.7)
        _shape(c,[(713,-133),(720,-132),(723,-117),(717,-117)],"ffab36","cb642c",.8)
        _line(c,[(724,-129),(736,-128)],"ffffff",2.2)
        _box(c,721,-109,19,29,2,"483e49","833e34",1.1)
        for i in range(4):
            _line(c,[(724,-105+6*i),(740,-105+6*i)],"bcb0ac",2)

    with view.plane(c,-9):
        _mirror(c,638,-180)


def _bumper(c, view):
    with view.plane(c,7):
        _box(c,712,-78,37.3,30,4,_grad(-78,-48,"87818b","55535e"),"373541",1.4)
        _line(c,[(716,-75),(745,-75)],"d1c6bc",2.1)
        _box(c,712,-61,37,7,2,"484451","373442",.9)
        _box(c,718,-71,13,5,1.4,"ffbf50","9b6040",.8)
        _marker(c,537,-259)


def _windshield(c, driver):
    _box(c,15,0,198,77,6,"393742","813c2e",1.6)
    _box(c,19,3.5,190,70,4,_grad(4,74,"35596b","7194a3","b6cecd"),"282e3a",1.2)
    with _save(c):
        _rect(c,19,3.5,190,70,4)
        c.clip()
        _box(c,17,3,195,9,0,"30455075")
        for z in ((146,) if driver else (38,146)):
            _box(c,z,46,39,31,8,"42505db8")
            _box(c,z+7,33,25,17,5,"414a5ac9")
            _line(c,[(z+11,35),(z+24,35)],"788894",1.7)
        _shape(c,[(17,60),(74,57,143,57,213,60),(214,76),(16,76)],"414654")
        _oval(c,62,62,18,10,"39424d00","292d3d",3)
        for x,w in ((19,17),(42,6),(112,36),(154,10)):
            _shape(c,[(x,77),(x+60,3),(x+w+60,3),(x+w,77)],"d2f9ff41")
        _line(c,[(114,3),(114,14)],"343343",3)
        _box(c,101,13,26,6,2,"49454d","373441",1)
    _line(c,[(20,51),(20,9),(20,5,23,5,28,5),(201,5)],"b6d3d8",1.5)
    for x in (36,128):
        _line(c,[(x,75),(x+19,67),(x+48,64)],"2d2f3b",2)
        _line(c,[(x+10,69),(x+65,62)],"343040",3.5)
        _line(c,[(x+10,67.8),(x+65,60.8)],"8e8990",1)


def _nose(c, view, driver):
    # Roof, scuttle, raked windscreen and the top of the hood.
    with view.plane(c,250):
        _mirror(c,658,-183,True)
    view.strip(c,(536,-265),(598,-265),7,221,"ffbd78","b85b35",1.1)
    view.strip(c,(597,-265),(613,-261),7,221,"ffa861","c75830",.9)
    view.strip(c,(612,-262),(625,-246),7,221,"f88a45",_TRIM,1.25)
    for z in (21,91,114,137,207):
        with view.plane(c,front=613):
            _box(c,z-6,-265,12,6,2,"9b482b","85472e",.8)
            _box(c,z-4.5,-264,9,3.5,1.5,"ffbd3d","f0782f",.6)
            _line(c,[(z-3,-263),(z+1,-263)],"fff0a4",1)
    view.strip(c,(624,-247),(660,-172),7,221,"e06838",_TRIM,1.3)
    with _save(c):
        x,y = view.point(624,-247,0)
        u,v = view.point(624,-247,1)
        w,h = view.point(660,-172,0)
        c.transform(cairo.Matrix(u-x,v-y,(w-x)/77,(h-y)/77,x,y))
        _windshield(c, driver)
    view.strip(c,(659,-173),(720,-160),7,221,"ff9f57",_TRIM,1.15)
    view.strip(c,(665,-172),(717,-161),46,182,"ffb566","dd6b36",.9)
    for z in (19,209):
        _line(c,[view.point(663,-171,z),view.point(720,-159,z)],"ffd184",2)
    view.strip(c,(719,-160),(733,-153),7,221,"f98a45","c1512a")
    view.strip(c,(732,-154),(740,-134),7,221,"dc5b30",_TRIM,1.2)
    with view.plane(c,front=736):
        _line(c,[(12,-146),(216,-146)],"ffad65",2.6)
    with view.plane(c,front=740):
        _box(c,7,-135,214,77,2,_grad(-135,-58,"dc5a31","b7462e"),_TRIM,1.2)
        # Chrome surround and six grille bars with a small fleet badge.
        _box(c,44,-141,140,63,6,"5c4446","8f3827",1.1)
        _box(c,45,-141,138,62,6,_grad(-141,-79,"fff5db","b0a6a5","e3d9cc"),"814438")
        _box(c,50,-136,128,52,3,"393743","76646a",1.2)
        for k in range(6):
            y = -132 + k*8.4
            _box(c,51,y,126,3.45,1,"b0a9ad","54505b",.65)
            _line(c,[(52,y+.5),(176,y+.5)],"fff0d5",.8)
        _oval(c,114,-111,12.5,9,"d1c8be","696372",1.2)
        _oval(c,114,-111,10,7,"ae4528","fff4dc",1)
        _shape(c,[(109,-111),(113,-115),(119,-112),(114,-107)],"ffe5ac")
        for flip in (False,True):
            with _save(c):
                if flip:
                    c.translate(228,0)
                    c.scale(-1,1)
                _box(c,7,-134,33,26,3,"564451","873629",1.3)
                _box(c,8,-132,30,20,2,_grad(-132,-112,"fffdf1","ffe4a6"),"af7045")
                _box(c,9,-131,6,18,1.5,"ffb74b","c36a2c",.75)
                _line(c,[(16,-130),(16,-113)],"d3965b",1)
                _oval(c,26,-122,7.7,8.1,"fffbdf","e9bf85",.8)
                _line(c,[(20,-127),(32,-127)],"ffffff",2)
                _box(c,9,-104,30,22,1.5,"a6432c","893a2e")
                for yy in (-101,-95,-89):
                    _line(c,[(13,yy),(35,yy)],"6e3f39",3)
    with view.plane(c,front=749):
        _box(c,2,-78,224,30,3.5,_grad(-78,-48,"989099","706c79","575262"),"3a3746",1.4)
        _line(c,[(6,-75),(221,-75)],"dfd4c5",2.5)
        _box(c,3,-62,222,8,2,"454351","34303f",1)
        for z in (18,188):
            _box(c,z,-68,22,11,2,"34313d","766d72",1)
            _box(c,z+3,-66,16,7,2,"fbe6af","a29181")
        _box(c,91,-70,46,19,2,"48434f","33303b",.9)
        _box(c,93,-68,42,15,1,"efbd6e","935536",1)
        _bolt(c,96,-61,1.2)
        _bolt(c,132,-61,1.2)


def _puff(c, x, y, rx, ry, tilt, alpha):
    with _save(c):
        c.translate(x,y)
        c.rotate(tilt)
        c.scale(rx,ry)
        g = cairo.RadialGradient(0,0,0,0,0,1)
        g.add_color_stop_rgba(0,1,.98,.90,alpha)
        g.add_color_stop_rgba(.5,.94,.91,.88,.77*alpha)
        g.add_color_stop_rgba(1,.83,.80,.81,0)
        _oval(c,0,0,1,1,g)


def _smoke(c, view, amount):
    # Soft-edged brake dust shearing backward from the two rear contact patches.
    with view.plane(c,-1,body=False):
        for axle in _AXLES[:2]:
            for i, (drift, rise, size) in enumerate(((6,4,6),(20,9,10),
                                                      (41,10,12),(62,17,16),
                                                      (87,14,13),(106,27,20))):
                r = size * (.35 + .65*amount)
                x = axle - 12 - drift*amount
                y = -max(r*.98, rise * amount)
                _puff(c,x,y,2.15*r,.91*r,-.07 if i % 2 else .18,(.84-.092*i)*amount)


def _rear(c, view, angle, facing):
    """Straight-on inspection of the shutter and tandem dual tyres."""
    for d in (-1, 1):
        with _save(c):
            c.scale(d, 1)
            # The second rear axle is directly behind the first in elevation.
            for x in (65, 91):
                with _save(c):
                    _rect(c,x,-81,23,81,5)
                    c.clip()
                    _box(c,x,-81,23,81,0,_grad(-81,0,"373142","4d4958","272432"))
                    for xx in (x+7,x+16):
                        _line(c,[(xx,-77),(xx,0)],"262330",1.3)
                    for i in range(16):
                        a = angle + tau*i/16
                        if cos(a) > 0:
                            y = -40 - 38.8*sin(a)
                            _line(c,[(x,y),(x+7,y+1.2),(x+16,y-1.1),(x+23,y)],"292735",1.6)
    _box(c,-70,-48,140,16,3,"353341","2b2632")
    _oval(c,0,-40,20,17,"4d4955","332d3a",1.3)
    _oval(c,0,-40,15,12,"393644","67606b")
    for x in (-54,37):
        _box(c,x,-84,17,50,3,"4c4755",_INK)
    # Pitch is foreshortened from behind. The shutter, lights, underride bar
    # and flaps lift with the rear corner. Axle and tyre centres are fixed.
    with _save(c):
        c.translate(0, (6-_PIVOT[0])*sin(view.pitch))
        _box(c,-110,-112,220,39,3,"46414d",_INK)
        for d in (-1,1):
            with _save(c):
                c.scale(d,1)
                _box(c,61,-71,54,55,1.4,"44414d","292631")
                _line(c,[(65,-22),(111,-22)],"726e79",1.8)
                _shape(c,[(38,-80),(58,-80),(56,-46),(42,-46)],"776f7a",_INK)
                _box(c,65,-95,50,20,3,"544851","272537",1.2)
                for i,col in enumerate(("fff0c8","f05244","f05244","ffb433")):
                    _box(c,68+11*i,-92,10,14,1.2,col,"5a3741",.85)
                    _line(c,[(70+11*i,-89),(75+11*i,-89)],"fff2c9",1)
        _box(c,-113,-53,226,16,1.5,_grad(-53,-37,"b6b4ba","706c79"),_INK,1.2)
        for x in range(-108,108,36):
            _box(c,x,-49,18,7,1,"dc5345")
            _box(c,x+18,-49,18,7,1,"fff2d3")
        _box(c,-23,-96,46,17,2,"efbd6e","5d4543")
        for x in (-20,20):
            _bolt(c,x,-88,1.3)
        _box(c,-119,-337,238,234,4,_grad(-337,-103,"fe9453","de5b32"),_TRIM,1.5)
        _box(c,-109,-323,218,214,2,_grad(-323,-109,"5b5360","393441"),"843b28")
        for i in range(14):
            y = -321 + 14.5*i
            _box(c,-102,y,204,14.4,.8,_grad(y,y+14.4,"fff2d9","efe1cd","dbcdbe"),"9b8782",.8)
            _line(c,[(-101,y+1),(101,y+1)],"fff7e7",.8)
        _box(c,-119.4,-339.4,238.8,8,2,_grad(-339,-331,"fff1da","b2a7a8"),"796b70",1.2)
        _box(c,-119,-114,238,11,1,_grad(-114,-103,"ebded0","b2a9ac"),"69616b",1)
        for d in (-1,1):
            with _save(c):
                c.scale(d,1)
                _box(c,103,-323,6,208,1,"bbb5b9","756976",.85)
                _box(c,114,-331,4,216,1,"e0d3c4","856460",.85)
                for y in range(-295,-124,29):
                    _box(c,95,y,12,5,1.2,"b6afb1","726974",.6)
                    _bolt(c,99,y+2.7,1)
                _box(c,66,-142,16,16,2,"b6abad","847574")
                _line(c,[(69,-130),(69,-138),(79,-138),(79,-130)],"62575d",2.7)
                _line(c,[(69,-131),(69,-137),(79,-137),(79,-131)],"fff2d6",1.35)
                _box(c,109,-161,5,28,1,"712e3b")
                _box(c,110,-159,3,11,1,"fe613c")
                _box(c,110,-145,3,10,1,"ffb546")
        for x in (-106,-17,0,17,106):
            _marker(c,x,-327,True)
        # Lower seal, cam lock, safety keeper.
        _box(c,-103,-123,206,6,1,"847e86","554d57")
        _box(c,-8,-140,16,30,2,"afa4a0","655a60")
        _oval(c,0,-134,5,5,"6d6570","494351")
        _line(c,[(1,-134),(23,-134),(25,-131)],"534c55",5)
        _line(c,[(1,-135),(21,-135)],"e4dad0",2)
        _box(c,16,-140,4,12,1,"baac9d","716674",.8)
        _bolt(c,0,-134,2.8)
        # The same fleet mark is painted across the roller slats.
        with _save(c):
            c.scale(facing,1)
            c.translate(-57,-286)
            c.scale(1.07,1.07)
            _piano(c)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    """Paint one truck without a ground shadow. State keys are optional.

    wheel_angle is in radians, brake_dip and smoke range from 0 to 1,
    driver is boolean, view is 'side' (default), '3/4' or 'rear'. x and ground_y
    refer to the near side of the truck halfway along its length.
    """
    state = state or {}
    if facing not in (-1, 1) or px_per_m <= 0:
        raise ValueError("Use facing +1 or -1 and positive px_per_m")
    view_name = state.get("view", "side")
    if view_name not in meta["views"]:
        raise ValueError("Expected view 'side', '3/4' or 'rear'")
    angle = float(state.get("wheel_angle", 0)) % tau
    dip = min(1., max(0., float(state.get("brake_dip", 0))))
    smoke = min(1., max(0., float(state.get("smoke", 0))))
    view = _View(view_name == "3/4", dip)
    driver = bool(state.get("driver",False))
    path = c.copy_path()
    c.new_path()
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing * px_per_m / 100, px_per_m / 100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_dash([])
        if view_name == "rear":
            _rear(c,view,angle,facing)
            if smoke:
                for sign in (-1,1):
                    _puff(c,sign*90,-7,30,7,0,.73*smoke)
                    _puff(c,sign*(93+16*smoke),-14,22,13,-sign*.15,.48*smoke)
        else:
            if view.three:
                # Far duals and far steering tyre, followed by the near duals.
                for a in _AXLES[:2]:
                    for z in (205,179):
                        _tyre(c,view,a,z,angle)
                _tyre(c,view,_AXLES[-1],200,angle)
            _frame(c,view)
            _cargo(c,view,facing)
            if view.three:
                _nose(c,view,driver)
            _side_cab(c,view,driver)
            for a in _AXLES:
                if view.three and a != _AXLES[-1]:
                    _tyre(c,view,a,26,angle)
                _tyre(c,view,a,0,angle,True)
            _bumper(c,view)
            if smoke:
                _smoke(c,view,smoke)
    c.new_path()
    c.append_path(path)


if __name__ == "__main__":
    # Review staging only. No backdrop, scale figures or ground shadow in draw().
    from pathlib import Path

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

    def _sheet():
        surface = cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
        c = cairo.Context(surface)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        _street(c,1,587,-76,636)
        draw(c,733.5,612,170)
        _silhouette(c,1530,612,1.45*170,True)
        _silhouette(c,1724,612,1.75*170,False)
        _box(c,0,652,1920,7,0,"fff8ee")
        c.rectangle(0,659,1920,421)
        c.clip()
        _street(c,.61,1020,-64,1067)
        draw(c,333,1033,92,state={"view":"3/4","wheel_angle":.19})
        draw(c,905,1052,100,state={"view":"rear"})
        draw(c,1476,1052,103,-1,{"brake_dip":1,"wheel_angle":.42,"smoke":.8,"driver":True})
        surface.write_to_png(str(Path(__file__).with_name("truck_review.png")))

    _sheet()
