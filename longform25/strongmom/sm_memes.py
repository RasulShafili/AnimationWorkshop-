"""Strongmom sight gags. Coordinates in caller's space, nominal width 2400."""
from math import sin, cos, pi, tau
from contextlib import contextmanager
import cairo

INK='261e35'
PAPER='fff6dc'
RED='dc4049'
GOLD='ffca42'
TEAL='13746d'

def _color(c,col):
    c.set_source_rgb(*(i/255 for i in bytes.fromhex(col)))

def _paint(c,col,w=10):
    if col:
        _color(c,col)
        c.fill_preserve()
    if w:
        _color(c,INK)
        c.set_line_width(w)
        c.stroke()
    c.new_path()

def _box(c,x,y,w,h,col=PAPER,r=26,l=10):
    c.new_path()
    for i,(a,b) in enumerate(((x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r))):
        c.arc(a,b,r,(i-1)*pi/2,i*pi/2)
    c.close_path()
    _paint(c,col,l)

def _oval(c,x,y,a,b,col,w=8):
    c.save()
    c.translate(x,y)
    c.scale(a,b)
    c.arc(0,0,1,0,tau)
    c.restore()
    _paint(c,col,w)

def _path(c,pts,col=INK,w=10,fill=False):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if fill:
        c.close_path()
        _paint(c,col,w)
    else:
        _color(c,col)
        c.set_line_width(w)
        c.stroke()

def _text(c,x,y,msg,size,width,col=INK):
    c.save()
    c.select_font_face('Nunito Heavy',0,cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    a,b,w,h,*_=c.text_extents(msg)
    c.translate(x,y)
    c.scale(min(1,width/max(w,1)),1)
    c.move_to(-a-w/2,-b-h/2)
    _color(c,col)
    c.show_text(msg)
    c.restore()

def _star(c,x,y,r):
    _path(c,[(x+sin(i*pi/5)*d,y-cos(i*pi/5)*d)
             for i in range(10) for d in [r*(.49 if i%2 else 1)]],GOLD,r*.10,True)

@contextmanager
def _cue(f,x,y,t,s,seconds,slide=0,fixed=False):
    c=getattr(f,'c',f)
    c.save()
    c.new_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    a=max(0,min(1,t*seconds*6))
    b=max(0,min(1,(1-t)*seconds*6))
    k=1+.14*(1-a)**2*(5*a-1)-.08*(1-b)
    c.translate(x,y-slide*s*(1-a)**2)
    c.scale(s*k,s if fixed else s*k)
    c.push_group()
    try:
        yield c
    finally:
        c.pop_group_to_source()
        c.paint_with_alpha(a*b)
        c.restore()

def M1(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.4) as c:
        _box(c,-475,-232,970,500,INK)
        _box(c,-490,-250,970,500)
        _box(c,-473,-233,936,128,RED,18,0)
        _text(c,-122,-170,'ben.exe',118,565,PAPER)
        _text(c,385,-170,'×',125,90,PAPER)
        _text(c,0,-12,'has stopped working',105,878)
        _box(c,-157,74,314,132,GOLD)
        _text(c,0,140,'OK',100,210)



def M2(f,x,y,t,s=1):
    """Multiplier about (x,y). Keep the underlying drift. Cut on release."""
    if not 0<t<1:
        return 1.
    i=int(t>=.32)+int(t>=.60)
    a=min(1,(t-(0,.32,.60)[i])*9)
    return 1+s*((1.23,1.61,2.68)[i]*(1+.026*sin(pi*a))-1)


def M3(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.1,330) as c:
        c.scale(23,23)
        for i,row in enumerate(('11111111111111111111111111','01111111111111111111111110',
                                '00111111111000011111111100','00011111111000011111111000',
                                '00001111110000001111110000','00000111100000000111100000')):
            for j,v in enumerate(row):
                if v=='1':
                    c.rectangle(j-13,i-2,1.02,1.02)
        _paint(c,'171425',0)
        for j in (3,6,15,18):
            for i in range(3):
                c.rectangle(j+i-13,i-1,1,1)
        _paint(c,PAPER,0)


def M4(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.7) as c:
        c.rotate(.09*(t-.5))
        for pts in [
            [(-900,50),(-520,-275),(-520,50),(-900,50)],
            [(-580,50),(-580,-10),(-520,-10)],
            [(-830,50),(-839,14),(-851,9)],
            [(510,-210),(880,-210),(880,80),(710,80)],
            [(615,80),(510,80),(510,-210)],
            [(680,-210),(680,-60),(740,-60)],
            [(500,200),(620,277),(770,253),(858,165)],
            [(775,163),(858,165),(853,241)],
            [(-720,155),(-615,260),(-488,233)],
            [(-560,194),(-488,233),(-534,296)]]:
            _path(c,pts,INK,19)
            _path(c,pts,PAPER,11)


def M5(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.8) as c:
        _box(c,-125,-237,250,90,RED,22)
        _box(c,-432,-180,864,380,INK,86)
        _box(c,-411,-159,822,338,'463852',70,0)
        _text(c,0,-75,'SECRET KEPT' if t<.5 else 'NEW RECORD',103,720,GOLD)
        _text(c,0,78,'10:58:40' if t<.5 else '10:58:41',155,750,PAPER)



def M6(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.65) as c:
        c.rotate(-.045)
        _box(c,-512,-233,1024,466,TEAL)
        _box(c,-512,-250,1024,466)
        for i in range(-2,3):
            _star(c,i*161,-144,76)
        _text(c,0,2,'Best shed.',121,865)
        _text(c,0,130,'Would fly again.',110,915)


def M7(f,x,y,t,s=1,n=1):
    with _cue(f,x,y,t,s,1.12) as c:
        c.rotate(-.075)
        _oval(c,0,-40,203,163,GOLD,18)
        _text(c,0,-54,'x%d'%n,207,310)
        if n==3:
            _box(c,-494,78,988,166,TEAL)
            _text(c,0,160,'CLEAN COMBO!',115,928,PAPER)


def M8(f,x,y,t,s=1):
    """Left edge and vertical centre. Clip to a reserved phone lane."""
    with _cue(f,x,y,t,s,1.8,fixed=True) as c:
        c.rectangle(0,-410,1050,820)
        c.clip()
        for i,msg in enumerate(('MOM???','is that a WHALE','W mom','she forgot her shoes')):
            y0=166*i-249-580*(t-.5)
            w=(575,891,510,1040)[i]
            _box(c,6,y0-72,w-14,144,INK,54,0)
            _oval(c,80,y0,33,33,(GOLD,'ff8275','82dfbe','deb8fc')[i],0)
            _text(c,w/2+51,y0,msg,104,w-185,PAPER)



def M9(f,x,y,t,s=1):
    """Draw before Ben, with y at his chest."""
    with _cue(f,x,y,t,s,1.65) as c:
        for i in range(14):
            a=i*tau/14+.18*t
            _path(c,[(0,0)]+[(540*cos(a+d),505*sin(a+d)) for d in (-.09,.09)],GOLD,0,True)
        _box(c,-493,-610,986,176,GOLD)
        _text(c,0,-523,'LEVEL UP: BOSS',126,910)


def M10(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.48) as c:
        for side in (-1,1):
            c.save()
            c.translate(side*191,0)
            c.rotate(side*.045)
            _box(c,-180,-113,360,226,'b5514b',43,8)
            _box(c,-173,-111,346,199,'ec8770',40,0)
            for j in (-1,1):
                _path(c,[(129*j,-66),(87*j,-39),(39*j,-32)],'74373a',16)
                _path(c,[(100*j,-6),(58*j,-6)],'74373a',10)
            _path(c,[(-43,51),(0,40),(43,51)],'954442',9)
            c.restore()


def M11(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.6) as c:
        _box(c,-510,-250,1020,500,PAPER,58,16)
        _box(c,-485,-225,970,146,TEAL,42,0)
        _text(c,0,-148,'Your Mom',130,815,PAPER)
        _text(c,0,0,'is arriving.',111,900)
        _path(c,[(-444,79),(444,79)],INK,6)
        _text(c,-252,153,'1 min.',106,345)
        _star(c,44,152,59)
        _text(c,265,153,'5.0 stars',93,345)


def M12(f,x,y,t,s=1,hit=0):
    """0 intro, 1 towel, 2 water, 3 age, 4 click at 1/3."""
    with _cue(f,x,y,t,s,(1.7,1.16,1.15,1.42,1.8)[hit]) as c:
        if hit==4 and t>=1/3:
            p=min(1,(t-1/3)*2)
            for i in range(24):
                c.save()
                c.translate((1 if i%2 else -1)*(535+36*i%361+210*p),
                            (i%4-1.5)*61*p+30*p*p)
                c.rotate(i+6*p)
                r=35*(1-p)
                if r>1:
                    _box(c,-r,-r*.5,2*r,r,GOLD if i%3 else RED,0,4)
                c.restore()
            _box(c,-542,-92,1084,184,GOLD)
            _text(c,0,0,'JAR DEFEATED',134,996)
        else:
            _box(c,-1030,-121,2060,242,INK,48)
            _box(c,-995,36,1990,51,RED,22,0)
            _box(c,-978,41,1956,13,'ff9885',5,0)
            _text(c,-507 if hit in (1,2,3) else 0,-43,'THE JAR, final boss',103,930,PAPER)
            if 1<=hit<=3:
                _text(c,486,-43,('Towel','Hot water','Age')[hit-1]+': 0 damage',98,946,GOLD)


def E7(f,x,y,t,s=1,lean=0):
    """x,y are shifted base BEFORE subsidence. Use lean only in open/cranes."""
    c=getattr(f,'c',f)
    c.save()
    c.translate(x,y-86*lean)
    c.rotate(.19*lean)
    c.translate(0,-1012)
    with _cue(c,0,0,t,s,1.8) as g:
        g.scale(.1,.1)
        wing=sin(pi*max(0,min(1,(lean-.06)/.9)))**.65
        for a in (-46,26):
            _path(g,[(a,-80),(a,-5),(a+38,1)],INK,24)
            _path(g,[(a,-80),(a,-5),(a+38,1)],'f39249',12)
        _path(g,[(-82,-99),(-270,-155),(-235,-84),(-87,-48)],'50516a',16,True)
        for d in (-1,1):
            if d==1:
                _oval(g,0,-114,154,94,'a2a4b6',17)
                _oval(g,79,-178,80,83,TEAL,12)
            g.save()
            g.translate(d*29,-140)
            g.scale(d,1)
            g.rotate(-1.02*wing+.48)
            length=110+180*wing
            _path(g,[(-30,0),(60,-58),(length,-77),(length-32,-38),
                     (length+6,-43),(length-21,-6),(length+11,-3),
                     (length-37,38),(43,53)],'686781',13,True)
            _path(g,[(56,-32),(80,20)],INK,16)
            g.restore()
        _oval(g,92,-247,79,72,'63627a',15)
        _path(g,[(162,-255),(222,-224),(162,-214)],GOLD,12,True)
        _oval(g,115,-248,31,30,PAPER,9)
        _oval(g,125,-243,10,13,INK,0)
        if wing<.35:
            _box(g,80,-284,70,34,'63627a',0,0)
            _path(g,[(80,-250),(150,-250)],INK,10)
    c.restore()




def E1(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.4) as c:
        c.rotate(.23)
        c.move_to(-73,6)
        c.curve_to(-132,-174,68,-165,87,-83)
        c.line_to(43,-60)
        c.line_to(93,-44)
        c.curve_to(94,24,46,29,37,94)
        c.curve_to(29,154,-72,137,-62,55)
        c.close_path()
        _paint(c,'f69880',13)
        c.move_to(-44,-13)
        c.curve_to(-80,-113,65,-115,20,-28)
        c.curve_to(8,-3,-16,2,-12,48)
        _color(c,'943d50')
        c.set_line_width(19)
        c.stroke()


def E2(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.32) as c:
        _box(c,-398,-301,796,602,'fff2d3',6)
        _path(c,[(-355,-247),(355,-247)],RED,18)
        _text(c,0,-140,'RANK 0 SAVES',104,716)
        _text(c,0,-21,'HERO SCHOOL',103,716)
        _box(c,-346,65,222,180,TEAL,0,0)
        _star(c,-236,149,81)
        for i in range(6):
            _path(c,[(-85,75+32*i),(340-45*(i%3),75+32*i)],'817367',13)


def E3(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.35) as c:
        c.rotate(.13)
        _box(c,-237,-274,474,548,INK)
        _box(c,-225,-262,446,511,PAPER,20,0)
        _box(c,-236,-211,472,489,RED,18)
        _path(c,[(-185,-195),(-185,264)],'9b2d49',10)
        _text(c,24,-121,'THE',98,290,PAPER)
        _text(c,24,13,'NO',219,326,PAPER)
        _text(c,24,183,'BOOK',106,338,PAPER)


def E4(f,x,y,t,s=1):
    """Carry scale by bottom rim. Goose rides pan."""
    with _cue(f,x,y,t,s,1.35) as c:
        _box(c,-181,-188,362,186,RED,46)
        _oval(c,0,-89,82,82,PAPER)
        for i in range(-2,3):
            a=i*.61
            _path(c,[(r*sin(a),-89-r*cos(a)) for r in (52,65)],INK,7)
        _path(c,[(0,-89),(48,-118)],RED,12)
        _box(c,-213,-218,426,44,'afc9c8',18)
        _path(c,[(-130,-251),(-242,-364),(-82,-335)],PAPER,9,True)
        _oval(c,-28,-301,171,86,PAPER)
        c.move_to(69,-287)
        c.curve_to(174,-301,43,-480,168,-480)
        p=c.copy_path()
        for col,w in [(INK,87),(PAPER,67)]:
            c.new_path()
            c.append_path(p)
            _color(c,col)
            c.set_line_width(w)
            c.stroke()
        _oval(c,172,-486,63,52,PAPER)
        _path(c,[(218,-491),(292,-456),(220,-449)],'ff902e',9,True)
        _oval(c,184,-492,10,13,INK,0)
        _path(c,[(-146,-327),(-70,-282),(4,-305)],'b89f88',10)


def E5(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.55) as c:
        c.rotate(.12*cos(t*pi))
        _path(c,[(-175,191),(0,0),(175,191)],INK,26)
        _path(c,[(-175,191),(0,0),(175,191)],'f79ac2',11)
        c.move_to(0,301)
        c.curve_to(-215,515,-359,154,-166,138)
        c.line_to(166,138)
        c.curve_to(359,154,215,515,0,301)
        c.close_path()
        _paint(c,'a065aa',13)
        for d in (-1,1):
            _oval(c,d*129,243,79,72,PAPER)
            _oval(c,d*111,237,27,37,INK,0)
            _oval(c,d*111-9,225,9,9,PAPER,0)



def E6(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.65) as c:
        for d in (-1,1):
            _path(c,[(125*d,0),(0,219)],INK,73)
            _path(c,[(125*d,0),(0,219)],RED,53)
        _oval(c,0,391,247,242,'b77b48',12)
        _oval(c,0,373,247,242,'f3ca85',10)
        _star(c,0,211,54)
        for i,msg in enumerate(('FOR MY','SLOW','BROTHER')):
            _text(c,0,310+i*88,msg,85,393 if i<2 else 361)



def E8(f,x,y,t,s=1):
    with _cue(f,x,y,t,s,1.7) as c:
        _box(c,-207,-304,414,304,'7945ad',23)
        _box(c,-206,-60,412,44,'542e87',8,0)
        _box(c,-229,-357,458,102,'b184dd',22)
        _path(c,[(-129,-337),(105,-337)],'eed7fa',11)
        _star(c,0,-147,114)





