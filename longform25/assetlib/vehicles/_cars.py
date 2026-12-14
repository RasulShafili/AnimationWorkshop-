"""Passenger vehicle geometry in cm, measured from rear, positive y down."""
from math import sin, cos, tau
import cairo
from ..core import _save, _grad, _shape, _path, _line, _box, _oval, _word, _rgb
from .box_truck import _driver

INK, RUBBER, TRIM = '34303f','272634','534e5d'
STEEL = _grad(-10,10,'faf7e8','a39fa9')
PAINT = {
 'blue': ('a6eaff','55baf4','2787db','1964b2','234984'),
 'silver': ('fffefa','e1e8ec','b6c3d1','8493a8','57647a'),
 'red': ('ffb697','ff7860','eb4839','c82f31','912c39'),
 'taxi': ('fff4a6','ffda53','ffb526','ea8a1d','ac591c'),
 'police_car': ('9093a0','626675','414453','323442','242434'),
 'suv': ('a5eee3','55bfb8','2c9597','1d7179','21525e'),
 'pickup': ('ffcf94','ff9a4e','ea6b34','c34c29','8e3928'),
 'white': ('ffffff','fffef7','f1f1ef','c0c7d1','777986')
}

def metadata(kind):
    length, height, width, radius = {
        'suv':(480,180,194,38), 'pickup':(530,184,200,40)
    }.get(kind,(470,145,184,33))
    hinge = length-147
    contacts = dict(tyres=((.94-length/200,0),(length/200-.96,0)),
                    driver_seat=((hinge-61-length/2)/100,((height-92)/100 if radius>34 else .60)),
                    driver_door=((hinge-79-length/2)/100,(height-61)/100),
                    door_hinge=((hinge-length/2)/100,(height-61)/100))
    parts = dict(wheel_angle='radians', doors=(0.,1.),driver=(False,True))
    if kind=='sedan':
        parts['colour']=('blue','red','silver')
    if kind=='police_car':
        parts['lights_on']=(False,True)
    if kind=='pickup':
        contacts['bed']=(-1.84,.82)
    extra = {'taxi':20,'police_car':12}.get(kind,0)
    return dict(name=kind,size_m=(length/100,(height+extra)/100),width_m=width/100,
                wheel_radius_m=radius/100, anchor='middle of near ground line',
                contacts=contacts,views=('side','3/4'),animatable=parts)

def label(c,text,x,y,w,h,col,d):
    with _save(c):
        c.translate(x+(w if d<0 else 0),y)
        c.scale(d,1)
        _word(c,text,0,0,w,h,col)

def wheel(c,x,r,a,depth):
    with _save(c):
        c.translate(x,-r)
        c.scale(r/33,r/33)
        if depth:
            for i in range(12,0,-1):
                _oval(c,i,-i*.29,32.8,32.8,INK if i%4 else RUBBER)
        _oval(c,0,0,32.5,32.5,_grad(-33,33,'4d4958','252431'),RUBBER,1)
        c.rotate(a)
        for i in range(36):
            c.rotate(tau/36)
            _line(c,[(29,-1),(32,1)],RUBBER,1.1)
        for radius,col in [(29,INK),(25,RUBBER),(23,'eee9df'),(21,'9996a1'),(19,TRIM),(15,'777381')]:
            _oval(c,0,0,radius,radius,col,RUBBER,.7)
        for i in range(5):
            c.rotate(tau/5)
            _shape(c,[(4,-5),(18,-7),(21,-4),(9,0),(21,4),(18,7),(4,5)],STEEL,'726e7e',.75)
            _line(c,[(9,-3),(18,-6)],'fffdf3',1)
        _oval(c,0,0,8,8,'aba8b0',TRIM,1)
        _oval(c,0,0,4,4,STEEL,TRIM,.8)
        for i in range(5):
            c.rotate(tau/5)
            _oval(c,6,0,1.1,1.1,INK)

def glass(c,pts,front=False,pane=False):
    top=min(p[-1] for p in pts)
    bot=max(p[-1] for p in pts)
    if pane:
        left_x=pts[0][0]+35
        _shape(c,pts,'9ad5e812',INK,4)
        _line(c,[(left_x,top+4),(left_x-14,bot-3)],'ffffff40',6)
        return
    _shape(c,pts,_grad(top,bot,'32556b','7199a9','a0c1c7'),INK,4)
    with _save(c):
        _path(c,pts)
        c.clip()
        left=min(p[0] for p in pts)
        right=max(p[-2] for p in pts)
        _line(c,pts+[pts[0]],'b4d5dc',2)
        _box(c,left,top,right-left,7,0,'24364966')
        for x in ([] if front else [left+9]):
            _box(c,x,top+19,16,35,6,TRIM,INK,1.3)
            _box(c,x-4,top+33,26,22,5,'686371',INK,1)
        _shape(c,[(left,bot),(right,bot),(right,bot-10),(left,bot-3)],'394254')
        for offset,width in [(65,10),(80,4)]:
            x=left+offset
            _shape(c,[(x,top),(x+width,top),(x+width-23,bot),(x-23,bot)],'efffff42')

def mirror(c,x,y,paint):
    hi,light,mid,dark,edge=paint
    _line(c,[(x+3,y+4),(x-9,y-6)],INK,6)
    _box(c,x-23,y-15,24,14,6,TRIM,INK,1.3)
    _shape(c,[(x-21,y-6),(x-22,y-14,x-19,y-16,x-12,y-16),
              (x+1,y-16,x+2,y-11,x+1,y-6)],_grad(y-16,y-6,light,dark),edge,1)
    _line(c,[(x-16,y-12),(x-8,y-12)],hi,1.5)

def handle(c,x,y,p):
    _oval(c,x,y+1,9,4,p[3])
    _box(c,x-10,y-2,20,4,2,_grad(y-2,y+2,'fffdf3','afaab2'),p[4],1)
    _line(c,[(x+5,y-1),(x+5,y+1)],p[4],.8)

def door(c,b,y,s,p):
    # Local door coordinates before fitting the panel to the opening.
    police=b=='police_car'
    q=PAINT['white'] if police else p
    hi,light,mid,dark,edge=q
    bottom=-32 if y<-110 else -25
    outline=[(0,bottom),(0,y-48),(46,y-48),(66,y-48,91,y-22,117,y),
             (117,bottom-9),(116,bottom,113,bottom,108,bottom)]
    window=[(5,y),(5,y-43),(43,y-43),(62,y-43,81,y-22,108,y)]
    with _save(c):
        _path(c,window)
        c.rectangle(-10,y-55,150,180)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.clip()
        _shape(c,outline,_grad(y-12,bottom,light,mid,dark),edge,1.25)
    _shape(c,[(2,y+6),(115,y+6),(115,y+12),(2,y+17)],mid)
    _line(c,[(2,y+6),(114,y+6)],hi,1.5)
    _shape(c,[(2,bottom-7),(112,bottom-12),(107,bottom-5),(2,bottom-3)],dark)
    _line(c,[(4,bottom-8),(107,bottom-12)],light,1.4)
    glass(c,window,pane=True)
    handle(c,23,y+13,q)
    _oval(c,30,y+18,1.3,1.3,edge)
    if police:
        label(c,'POLICE',9,y+24,98,21,INK,s)
        _box(c,10,y+48,96,3,1,'3466a1')
    mirror(c,105,y,p)

def roof_unit(c,kind,s,on,depth):
    taxi=kind=='taxi'
    if not taxi and kind!='police_car':
        return
    with _save(c):
        c.translate(222 if taxi else 231,-145)
        if taxi and depth:
            # Across the roof, expressed in the side plane after its shear.
            c.translate(48,-12.8)
            _shape(c,[(-30,-4),(30,-4),(56,-11),(56,-6),(30,1),(-30,1)],INK)
            _shape(c,[(21,-20),(47,-27),(50,-25),(54,-11),(28,-4),(24,-18)],
                   _grad(-27,-4,'ffda64','df8822'),'995725',1)
            _shape(c,[(-23,-19),(-21,-20),(5,-27),(47,-27),(21,-20),(24,-18)],
                   'fff1ae','995725',1)
        if taxi:
            _box(c,-30,-4,60,5,2,INK)
            _shape(c,[(-28,-4),(-24,-18),(-21,-20),(21,-20),(24,-18),(28,-4)],
                   _grad(-20,-4,'fffce3','ffd96d'),'995725',1.2)
            label(c,'TAXI',-19,-16,38,10,INK,s)
        else:
            _box(c,-19,-5,38,6,2,INK)
            with _save(c):
                if depth:
                    c.transform(cairo.Matrix(1,-.19,0,1,0,0))
                w=104 if depth else 50
                _box(c,-25,-12,w,10,2,TRIM,INK,1.2)
                for i,(cold,hot) in enumerate([('b93240','ff4045'),('315b9c','399aff')]):
                    x=-24+i*w/2
                    _box(c,x,-11,w/2-2,7,1,_grad(-11,-4,hot,cold))
                    _box(c,x+2,-10,w/2-6,2,1,'fff6ec9a')
                    if on:
                        g=cairo.RadialGradient(x+w/4,-8,0,x+w/4,-8,35)
                        for t,cl in [(0,'ffffeeff'),(.38,hot+'aa'),(1,hot+'00')]:
                            g.add_color_stop_rgba(t,*_rgb(cl))
                        _oval(c,x+w/4,-8,35,35,g)
                        _box(c,x+4,-10,w/2-10,5,2,'fffdec')

def seat_frame(c,y,seat,floor):
    # Twin runners and angled height adjusters leave daylight under the cushion.
    _box(c,8,floor-4,62,4,1,'898794',RUBBER,1)
    _line(c,[(12,floor-3),(66,floor-3)],'c4c2ca',1)
    for x in (17,52):
        _line(c,[(x,floor-6),(x+9,seat+10)],'555766',6)
        _oval(c,x,floor-6,2,2,'b1adb6',INK,1)
    _box(c,12,seat+8,50,6,2,TRIM,RUBBER,1)
    _line(c,[(16,y-18),(20,y+1)],'b4b1b9',4)
    _box(c,7,y-30,16,19,5,_grad(y-30,y-11,'797987',TRIM),RUBBER,1)
    _shape(c,[(8,y-5),(8,y-11,21,y-10,23,y-5),(32,seat-1),
              (28,seat+9),(17,seat+4)],_grad(y-8,seat,'787786','464655'),RUBBER,1.3)
    _line(c,[(12,y-4),(20,seat-4)],'9d9aa6',1.3)
    _shape(c,[(17,seat+3),(23,seat-3),(43,seat+1,58,seat-6,65,seat-3),
              (71,seat,68,seat+8,63,seat+10),(20,seat+11)],
           _grad(seat-4,seat+11,'96939e','5b5b69'),RUBBER,1.2)
    _line(c,[(33,seat+5),(61,seat+3)],'b1adb8',1)
    _oval(c,22,seat+5,5,5,TRIM,INK,1)
    _oval(c,22,seat+5,2,2,'aaa8b1')


def motorist(c,y,seat,floor,occupied):
    hip=seat-8
    if occupied:
        leg=[(39,hip),(76,hip-6),(92,floor-8)]
        for colour,width in [('28304c',17),('405680',14)]:
            _line(c,leg,colour,width)
        _box(c,86,floor-10,25,10,4,'f7f2e7',TRIM,1)
        _line(c,[(89,floor-2),(108,floor-2)],'a4a4b0',1)
        _shape(c,[(25,y+3),(23,y-10,50,y-14,54,y+1),(58,hip+2),
                  (53,hip+6,30,hip+5,28,hip)],_grad(y-9,hip,'eb8654','b94e34'),'874134',1)
        _line(c,[(45,y-1),(59,y+1),(75,y-12)],'ad5137',10)
        with _save(c):
            # Reuse the truck portrait above the collar.
            c.translate(41,y-21)
            c.scale(.91,.79)
            c.arc(0,0,23.9,0,tau)
            c.clip()
            c.translate(-566,210)
            _driver(c)
    _line(c,[(99,y+12),(72,y-4)],'666370',7)
    with _save(c):
        c.translate(72,y-4)
        c.rotate(.49)
        _oval(c,0,0,5,17,'ffffff00',RUBBER,3.5)
        _line(c,[(4,-10),(5,-6),(5,6)],'817e8c',1.2)
        _line(c,[(0,-13),(0,13)],INK,2)
        _oval(c,0,0,5,6,TRIM,RUBBER,1)
    if occupied:
        _oval(c,77,y-14,4,4,'f6ab78','914932',1)
        arm=[(42,y+5),(55,y+12),(67,y-5)]
        for colour,width in [('92422f',12),('eb8654',10)]:
            _line(c,arm,colour,width)
        _oval(c,67,y-5,5,5,'ffbf94','934d39',1)


def cabin(c,y,seat,bottom,driver,s,depth,p):
    floor=seat+26
    glass(c,[(5,y),(5,y-43),(43,y-43),(62,y-43,81,y-22,108,y)],front=True)
    _box(c,2,y,113,floor-y,0,_grad(y,floor,'454451','262632'))
    _box(c,1,floor,115,7,1,'514f5f')
    _line(c,[(7,floor+4),(110,floor+4)],'96939e',1.4)
    if bottom-floor>20:
        _box(c,1,floor+7,115,bottom-floor-11,1,_grad(floor+7,bottom,p[3],p[2]),p[4],1)
        _line(c,[(4,floor+10),(112,floor+10)],p[1],1.5)
        _box(c,7,floor+13,102,7,2,TRIM,INK,1)
        for x in range(14,106,10):
            _line(c,[(x,floor+16),(x+5,floor+16)],'9c99a5',1.3)
    _line(c,[(4,floor),(113,floor)],'777785',2)
    _box(c,88,y-3,30,22,5,TRIM,INK,1)
    _line(c,[(91,y+4),(114,y+4)],'94919b',2)
    if s<0 and not depth:
        with _save(c):
            c.translate(-6,-1)
            motorist(c,y,seat,floor,driver)
        _box(c,2,y-44,114,floor-y+44,0,'26334a4a')
        _box(c,50,seat-5,45,floor-seat+5,5,'434555',INK,1)
    seat_frame(c,y,seat,floor)
    if s<0:
        _shape(c,[(22,seat),(35,seat-6,57,seat-10,64,seat-5),
                  (68,seat-3),(31,seat+1)],'878696',TRIM,1)
        _line(c,[(18,y-4),(24,seat-9)],'777785',5)
    if s>0:
        motorist(c,y,seat,floor,driver)


def door_edge(c,y,bottom,p,amount):
    # The latch side exposes the return, rubber seal and padded interior trim.
    w=14*amount
    _shape(c,[(0,y-48),(-w*.52,y-50),(-w*.52,y-4),(-w,y),
              (-w,bottom-6),(0,bottom)],p[3],p[4],1)
    _line(c,[(-w*.38,y-46),(-w*.38,bottom-5)],INK,2*amount)
    _box(c,-w,y+2,w*.57,bottom-y-10,2,TRIM,INK,.8)
    _box(c,-w*1.2,y+21,w*.76,10,2,'767280',INK,1)
    _box(c,-w*.34,y+12,w*.31,9,1,'bab8be',INK,.7)
    _line(c,[(-w*.18,y+15),(-w*.18,y+18)],INK,1)


def side(c,k,L,h,r,p,s,a,opening,driver,on,depth):
    hi,light,mid,dark,edge=p
    h-=7 if k=="suv" else 0
    y=51-h
    b=L-245
    tall=r>34
    truck=k=='pickup'
    bottom=-28 if tall else -21
    top=b+46
    back=176 if truck else 28 if tall else 174
    axles=(94,L-96)
    _box(c,19,bottom-27,L-39,31,6,INK)
    if tall and not truck:
        for x in (64,232):
            _box(c,x,-h-5,10,9,2,TRIM)
        _box(c,48,-h-7,213,4,2,TRIM,INK,1)
        _line(c,[(52,-h-6),(254,-h-6)],'aaaab2',1)
    body=[(5,bottom-9),(3,y+20),(3,y-1,6,y-4,18,y-5)]
    if truck:
        body += [(166,y-5),(171,-h+9),(172,-h,175,-h,186,-h)]
    elif tall:
        body += [(27,-h+10),(30,-h,38,-h,55,-h)]
    else:
        body += [(66,y-10),(110,y-28,136,-h,174,-h)]
    body += [(top,-h),(top+27,-h,b+104,y-20,b+130,y-3),
             (L-19,y+5,L-6,y+10,L-5,y+24),(L-3,bottom-9),(L-12,bottom),
             (15,bottom)]
    if depth and not tall:
        # Crown and rear glass in projected side coordinates. The near
        # C-pillar masks the lower edge where it meets the boot lid.
        _shape(c,[(58,y-9),(101,y-44,142,-h-16,185,-h-22),
                  (293,-h-32.6),(174,-h),(122,y-15)],light,edge,1.5)
        _shape(c,[(72,y-15),(109,y-46,145,-h-13,185,-h-19),
                  (249,-h-26),(169,-h+3),(97,y-11)],
               _grad(-h-19,y-12,'34576b','90b8c6'),INK,1.6)
        _shape(c,[(117,y-28),(142,-h-7),(157,-h-12),(131,y-29)],'d8f9ff69')
        _line(c,[(174,-h),(293,-h-32.6)],edge,1.5)
    _shape(c,body,_grad(-h,bottom,hi,light,mid,dark),edge,1.7)
    with _save(c):
        _path(c,body)
        c.clip()
        _shape(c,[(0,y+8),(L,y+4),(L,bottom),(0,bottom)],_grad(y+5,bottom,mid,dark))
        _shape(c,[(0,y+8),(L,y+4),(L,y+9),(0,y+23)],light+'99')
        _line(c,[(4,y+6),(L-12,y+5)],hi,2)
        _line(c,[(10,bottom-8),(L-13,bottom-12)],light,2)
        _line(c,[(back,-h+3),(top,-h+3),(top+26,-h+3,b+100,y-18,b+127,y-1)],hi,2)
    _box(c,125,bottom-3,L-248,8,2,TRIM,INK,1.3)
    _line(c,[(136,bottom),(L-136,bottom)],'b6b2b9',1.6)
    for x in axles:
        with _save(c):
            c.rectangle(x-r-10,-2*r-12,2*r+20,2*r+bottom+14)
            c.clip()
            _oval(c,x,-r,r+6,r+6,INK,TRIM if tall else edge,3)
        for col,width,dr in [(TRIM if tall else mid,5,8),(('888693' if tall else light),1.6,10)]:
            u=r+dr
            _line(c,[(x-u,-r),(x-u,-r-u*.56,x-u*.56,-r-u,x,-r-u),
                     (x+u*.56,-r-u,x+u,-r-u*.56,x+u,-r)],col,width)
        wheel(c,x,r,a,depth)
    if truck:
        _box(c,4,y-8,160,6,2,TRIM,INK,1)
        _line(c,[(166,y-4),(166,bottom-3)],edge,1.7)
        _line(c,[(169,y-4),(169,bottom-5)],hi,1)
        _box(c,180,bottom+4,184,6,2,'777582',INK,1)
    elif tall:
        glass(c,[(23,y-3),(35,y-36),(39,y-43),(102,y-43),(104,y-2)])
    if k=='police_car':
        _shape(c,[(96,y),(b,y),(b,-25),(137,-25),(137,-66,117,-75,96,-77)],
               _grad(y,-25,'ffffff','d4dae0'),TRIM,1)
    if truck:
        rear=[(181,y),(181,y-43),(b-6,y-43),(b-6,y)]
    elif tall:
        rear=[(111,y),(109,y-43),(b-6,y-43),(b-6,y)]
    else:
        rear=[(85,y-4),(121,y-23,147,y-43,175,y-43),(b-6,y-43),(b-6,y)]

    glass(c,rear)
    if not tall:
        _line(c,[(126,y-25),(132,y-2)],INK,5)
    start=175 if truck else 106 if tall else 126
    seam=[(start+(6 if not tall else 0),y-2),(start+6,y+19)]
    if k=='suv':
        seam.extend([(115,-91),(139,-82,146,-60,146,bottom-5)])
    else:
        seam.append((start+27,bottom-5))
    _line(c,seam+[(b,bottom-5)],edge,1.25)
    if not truck:
        handle(c,start+23,y+13,PAINT['white'] if k=='police_car' else p)
    _box(c,48,y+14,21,15,4,mid,edge,1.2)
    _line(c,[(64,y+18),(64,y+24)],edge,1)
    if k=='taxi':
        for i in range(15):
            _box(c,148+5*i,y+27+(i%2)*5,5,5,0,INK)
    # Corner lamps, bumper inserts and exhaust lip.
    if not truck:
        _shape(c,[(4,y+4),(50,y+6),(42,y+17),(4,y+23)],_grad(y+4,y+22,'ff7771','b21f34'),'8e3444',1.6)
        _line(c,[(9,y+9),(40,y+10)],'ffd9ca',2.8)
    if truck:
        _box(c,4,y+2,16,42,3,'dc3931','9f3439',1)
        _box(c,6,y+25,12,7,1,'fff0da')
    _box(c,0,bottom-17,43,15,4,TRIM,INK,1.4)
    _box(c,4,bottom-14,22,4,1,'f05646')
    _box(c,9,bottom-2,20,6,2,'a6a2ae',TRIM,1)
    _shape(c,[(L-54,y+9),(L-5,y+15),(L-2,y+30),(L-36,y+25)],
           _grad(y+10,y+27,'fffef3','ffda91'),edge,1.8)
    _line(c,[(L-40,y+14),(L-10,y+18)],'ffffff',3)
    _line(c,[(L-45,y+15),(L-39,y+21)],'f49931',4)
    _box(c,L-44,bottom-17,44,16,4,TRIM,INK,1.4)
    _box(c,L-29,bottom-14,22,6,2,'ffedc4',INK,1)
    roof_unit(c,k,s,on,depth)
    with _save(c):
        c.translate(b,0)
        c.scale(.84,1)
        _shape(c,[(47,y-48),(74,y-46,112,y-19,148,y),(111,y)],light,edge,1)
        _line(c,[(85,y-30),(132,y-2)],INK,3)
        seat=-(h-92+(7 if k=="suv" else 0)) if tall else -60
        with _save(c):
            _path(c,[(1,bottom-5),(1,y-47),(46,y-47),(67,y-47,92,y-20,116,y),
                     (116,bottom-5)])
            c.clip()
            cabin(c,y,seat,bottom,driver,s,depth,p)
        if opening:
            angle=opening*1.39
            c.translate(117,0)
            span=cos(angle)+(.74 if depth else 0)*sin(angle)
            c.transform(cairo.Matrix(span,
                                     -.15*sin(angle),0,1,0,0))
            c.translate(-117,0)
            with _save(c):
                c.transform(cairo.Matrix(1/span,.15*sin(angle)/span,0,1,0,0))
                door_edge(c,y,bottom-4,PAINT['white'] if k=='police_car' else p,sin(angle))
        door(c,k,y,s,p)

def nose(c,k,L,h,r,W,p,far_driver):
    """Draw in projected space. x runs along the near side, z across the bonnet."""
    hi,light,mid,dark,edge=p
    h-=7 if k=="suv" else 0
    y=51-h
    bottom=-28 if r>34 else -21
    def pt(x,v,z):
        return (.8*x+.6*z,v+.08*x-.14*z)
    def panel(coords,fill,stroke=edge):
        _shape(c,[pt(*xyz) for xyz in coords],fill,stroke,1.4)
    for x in (94,L-96):
        u,v=pt(x,-r,W-15)
        if x==L-96:
            # Show the inboard tread below the valance.
            for i in range(13):
                _oval(c,u-i*.6,v+i*.63,r*.81,r,INK if i%4 else RUBBER)
        _oval(c,u,v,r*.83,r,INK,RUBBER,1)
        _oval(c,u,v,r*.56,r*.71,TRIM)
    panel([(20,bottom,0),(L-5,bottom,0),(L-5,bottom,W),(20,bottom,W)],RUBBER,INK)
    if k=='pickup':
        panel([(5,y-7,0),(165,y-7,0),(165,y-7,W),(5,y-7,W)],TRIM,INK)
        panel([(14,y-6,9),(157,y-6,9),(157,y-6,W-9),(14,y-6,W-9)],INK)
        for z in (23,42,61,80,99,118,137,156):
            _line(c,[pt(22,y-5,z),pt(145,y-5,z)],TRIM,1.5)
    back=182 if k=='pickup' else 49 if k=='suv' else 171
    t=L-199
    panel([(back,-h,0),(t,-h,0),(t,-h,W-21),(back,-h,W-21)],light)
    _line(c,[pt(back+11,-h,13),pt(t-8,-h,13)],hi,1.7)
    if k=='suv':
        for x in (68,236):
            _line(c,[pt(x,-h,W-30),pt(x,-h-6,W-30)],TRIM,4)
        _line(c,[pt(48,-h-6,W-30),pt(256,-h-6,W-30)],TRIM,4)
    mirror(c,*pt(L-120,y,W+7),p)
    panel([(t,-h,0),(t,-h,W-21),(L-115,y-3,W),(L-115,y-3,0)],mid)
    with _save(c):
        c.translate(*pt(t,-h,0))
        c.transform(cairo.Matrix(.60,-.14,1.32,1.13,0,0))
        glass(c,[(8,5),(W-26,5),(W-11,47),(8,47)],front=True)
        if far_driver:
            with _save(c):
                _path(c,[(8,5),(W-26,5),(W-11,47),(8,47)])
                c.clip()
                c.translate(W-73,27)
                inverse=cairo.Matrix(.60,-.14,1.32,1.13,0,0)
                inverse.invert()
                c.transform(inverse)
                c.scale(.76,.76)
                c.translate(-566,210)
                _driver(c)
                _oval(c,586,-178,17,15,'ffffff00',RUBBER,3)
                _oval(c,598,-184,5,5,'ffbf94')
        _box(c,W/2-24,8,25,5,2,INK)
        for x in (19,W/2):
            _line(c,[(x,46),(x+43,40)],INK,2)
    panel([(L-121,y-3,0),(L-115,y-3,W),(L-19,y+7,W),(L-5,y+15,W-12),
           (L-5,y+15,0)],light)
    for z in (17,W-26):
        _line(c,[pt(L-101,y,z),pt(L-23,y+10,z)],hi,2)
    with _save(c):
        c.translate(*pt(L-5,y+15,0))
        c.transform(cairo.Matrix(.6,-.14,0,1,0,0))
        w=W-12
        H=bottom-y-15
        _box(c,-4,-1,w+6,H,6,_grad(0,H,mid,dark),edge,1.8)
        _box(c,-5,H-17,w+11,17,4,TRIM,INK,1.6)
        _box(c,32,2,w-64,H-20,6,'bbbcc5',edge,1.5)
        _box(c,35,4,w-70,H-24,4,INK)
        for j in range(9,int(H-21),7):
            _line(c,[(39,j),(w-39,j)],'b4b5bc',2)
        _oval(c,w/2,17,10,8,'ede8db',TRIM,1)
        _oval(c,w/2,17,7,5,dark)
        _line(c,[(w/2-4,16),(w/2,19),(w/2+4,16)],hi,1.5)
        for x in (0,w-31):
            _box(c,x,2,31,15,3,_grad(2,17,'fffff6','ffdb97'),edge,1.6)
            for dx in (8,22):
                _oval(c,x+dx,9,6,5,'fffef4','efbb76',1)
            _box(c,x+4,H-13,24,7,2,'fff0c8',INK,1.2)
        _box(c,w/2-22,H-18,44,14,2,'fff2d6',TRIM,1.3)
        for dx in (-18,18):
            _oval(c,w/2+dx,H-12,1.1,1.1,TRIM)

def draw_car(meta,c,x,ground_y,px_per_m,facing,state):
    st=state or {}
    k=meta['name']
    colour=st.get('colour',st.get('color','blue')) if k=='sedan' else k
    p=PAINT[colour]
    L=round(meta['size_m'][0]*100)
    h={'suv':180,'pickup':184}.get(k,145)
    W=round(meta['width_m']*100)
    r=round(meta['wheel_radius_m']*100)
    a=float(st.get('wheel_angle',0))
    opening=min(1,max(0,float(st.get('doors',st.get('door_open',0)))))
    depth=st.get('view','side')=='3/4'
    if facing not in (-1,1) or px_per_m<=0 or st.get('view','side') not in meta['views']:
        raise ValueError('Expected positive scale, facing ±1 and view side or 3/4')
    path=c.copy_path()
    c.new_path()
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        if depth:
            c.translate(-.4*L,-.04*L)
            nose(c,k,L,h,r,W,p,facing<0 and st.get("driver",False))
            c.transform(cairo.Matrix(.8,.08,0,1,0,0))
        else:
            c.translate(-L/2,0)
        side(c,k,L,h,r,p,facing,a,opening,st.get('driver',False),st.get('lights_on',False),depth)
    c.new_path()
    c.append_path(path)
