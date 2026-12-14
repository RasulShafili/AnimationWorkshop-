"""Ladder company 12, aerial stowed for travel."""
from ..core import _box, _line, _shape, _oval, _grad
from ._fleet import EDGE, WHITE, STEEL, metadata, shell, label, latch, lamp, draw_truck, truck

meta = metadata('FIRE DEPT 12',3.58,{'pump_panel':(.66,1.61),'ladder_pivot':(-2.87,3.1),
                'hose_reels':((-3.03,1.64),(-2.03,1.64))},lights_on=(False,True))
GOLD = 'ffcc60'


def _ladder(c,v):
    for z in (159,48):
        with v.plane(c,z):
            _box(c,29,-291,123,17,3,'7e2838','61273b')
            _box(c,35,-298,111,9,2,'bbc5d0',EDGE)
            _shape(c,[(51,-297),(70,-327),(105,-327),(132,-297)],'cd2535','84253a',2)
            _box(c,432,-309,14,35,2,'9b2033','792739')
            _box(c,422,-311,35,7,2,'505666')
    for z in (159,48):
        if z==48 and v.three:
            for x in range(65,683,26):
                _line(c,[v.point(x,-338,159),v.point(x,-338,48)],EDGE,4)
                _line(c,[v.point(x,-339,159),v.point(x,-339,48)],'dce5ef',2)
        with v.plane(c,z):
            for i,x in enumerate(range(54,678,26)):
                y1,y2 = (-348,-312) if i%2 else (-312,-348)
                _line(c,[(x,y1),(x+26,y2)],EDGE,6)
                _line(c,[(x,y1),(x+26,y2)],'d8e0e8',3.6)
            for x in (53,365,677):
                _box(c,x-4,-353,9,44,1,'bcc7d4',EDGE)
            for y in (-357,-341,-313):
                _box(c,46,y,640,9,2,_grad(y,y+9,*STEEL),EDGE,1.1)
                for x in range(54,681,104):
                    truck._bolt(c,x,y+4,1.3)
            for x in (44,675):
                _box(c,x,-357,12,53,2,'cc3339','81253a')
                for y in (-352,-309):
                    truck._bolt(c,x+6,y,1.7)
            _oval(c,88,-310,13,13,'912337','6d2639')
            _oval(c,88,-310,7,7,'d7dce4',EDGE)
    if v.three:
        for y in (-352,-309):
            _line(c,[v.point(683,y,48),v.point(683,y,159)],EDGE,7)
            _line(c,[v.point(683,y,48),v.point(683,y,159)],'c6d2de',4)


def _body(c,v,f,s):
    shell(c,v,-275,True)
    with v.plane(c,-6):
        _box(c,17,-225,468,7,0,GOLD)
        _box(c,17,-215,468,3,0,WHITE)
        label(c,f,'FIRE DEPT 12',103,-259,296,28,WHITE)
        for x in (24,435):
            lamp(c,x,-262,43,24,s.get('lights_on'))
        _box(c,23,-207,198,88,5,'622338','932638',2)
        for x in (72,172):
            for r,col in ((41,'adb6c2'),(37,'4f4253'),(33,'e69640'),(27,'ffc063'),
                          (21,'ffca77'),(15,'ffc776'),(10,'919eaf'),(5,'dce6ee')):
                _oval(c,x,-164,r,r,col,'9e522b' if 11<r<36 else '45465a',1.6)
            _line(c,[(x,-198),(x+35,-198,x+41,-176,x+41,-149)],'ffbb58',6)
            _box(c,x+37,-151,9,13,1,'d4dbe3',EDGE)
            _box(c,x+35,-141,13,5,1,EDGE)
        for x in (229,316):
            _box(c,x,-206,81,87,3,'952338','772337')
            _box(c,x+3,-203,75,81,2,_grad(-203,-122,'faf4ea','b4bcc8'),EDGE)
            for y in range(-195,-125,8):
                _line(c,[(x+5,y),(x+75,y)],'8993a1',1)
                _line(c,[(x+5,y+1),(x+75,y+1)],WHITE,1)
            latch(c,x+40,-134)
        _box(c,404,-206,75,87,3,'545566','762436')
        for x in (424,458):
            _oval(c,x,-186,13,13,'d6dce5','393f53',2)
            _oval(c,x,-186,10,10,WHITE,EDGE)
            _line(c,[(x,-184),(x-5,-191)],RED,2)
            _oval(c,x,-185,2,2,EDGE)
            for y in (-160,-135):
                _oval(c,x,y,10,10,'bcc4cf','363a4b',1.5)
                _oval(c,x,y,6,6,RED if y==-160 else '35445a',EDGE)
                _line(c,[(x-7,y),(x+7,y)],GOLD if y==-160 else WHITE,3)
    _ladder(c,v)


RED = 'c12b39'


def _badge(c,f):
    _box(c,523,-136,109,16,0,WHITE)
    _box(c,523,-118,106,3,0,GOLD)
    _shape(c,[(560,-148),(602,-148),(600,-120),(596,-111),(581,-104),(566,-111),(562,-120)],
           '942438',GOLD,2)
    label(c,f,'12',569,-139,24,22,WHITE)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    draw_truck(c,x,ground_y,px_per_m,facing,state,_body,_badge,'fire')
