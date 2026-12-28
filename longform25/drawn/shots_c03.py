from math import sin, cos, pi
import dr_kit as q
from dr_kit import Frame, I, rect, poly, line, oval, ramp

CUTS=[]
B,O,R,M='BEN','OMAR','ROSIE','MAYOR'
dark,gold,white='302439','ffca4e','fff8de'

def label(c,x,y,w,h,msg,col=dark,fg=white):
    rect(c,x-w/2,y-h/2,w,h,col)
    c.select_font_face('DejaVu Sans',0,1)
    c.set_font_size(h*.65)
    a,b,u,v,*_=c.text_extents(msg)
    c.set_font_size(h*.65*min(1,w*.89/max(1,u)))
    a,b,u,v,*_=c.text_extents(msg)
    c.move_to(x-u/2-a,y-v/2-b)
    c.set_source_rgb(*(i/255 for i in bytes.fromhex(fg)))
    c.show_text(msg)


def calendar(f):
    q.PAGE(f,'bike',draw=ramp(f.p,.52,1))
    def dates(c):
        x=1200-1900*ramp(f.p,.46,.72)
        rect(c,x-535,270,1070,800,white)
        label(c,x,365,1070,150,'SALTBY','bb3942')
        for i in range(28):
            a,b=x-450+i%7*150,535+i//7*140
            label(c,a,b,135,125,str(i+1),'ffe4bb',dark)
            if i<55*f.p:line(c,[(a-50,b+46),(a+46,b-46)],'c32a35',10)
    f.put(3010,dates)

def race(f):
    def road(c):
        for i,msg in enumerate(('SCHOOL','SALTBY','WEST BAY')):
            x=540+i*650-220*f.p
            rect(c,x-13,680,26,425,dark)
            label(c,x,700,397,105,msg,'27756b')
        I.draw(c,'bike',478+1550*f.p,1250,379,f.t)
    f.put(1750,road)

def bite(f,last=False):
    u=f.p if last else 0
    def bag(c,r):
        x,y=r['hands']['l']
        x-=72
        if u<.58:label(c,x-92*ramp(u,.15,.58),y,171,166,'CRISPS','d33d32',gold)
        I.draw(c,'sandwich',x-243,y+149,1590,f.t,open_=1-ramp(u,.3,.56))
        for i in range(9):
            v=ramp(u,.38+i*.032,.98)
            if v:oval(c,x-115-80*v*cos(i),y+320*v*v,8,6,gold,1)
    f.on(O,at=(1430,1200),d=-1,emo='shock',over=dict(reach={'l':(-.38,-.48)}),after=bag)

def pony(f,night=False):
    f.opts.update(arrival=0)
    f.on(R,at=(1660,1190),d=-1,emo='happy')
    def grass(c):
        oval(c,1130,1225,470,34,'524332',0,.34)
        I.draw(c,'pony',1130,1220,405,f.t)
        if night:
            y=994-85*(1-ramp(f.p)) + 6*sin(f.t*2)
            poly(c,[(830,y+153),(896,y+19),(1086,y-22),(1240,y+16),(1262,y+155)],'db5262',6)
            line(c,[(860,y+127),(1232,y+127)],gold,15)
    f.put(1221,grass)

def kit(f,test=False):
    f.opts.update(arrival=0)
    f.put(1210,lambda c:I.draw(c,"pony",475,1210,230,f.t))
    if not test:f.on(O,at=(940,1260),prop='kit',emo='happy' if test else 'focused')
    def tray(c):
        c.save()
        c.translate(0,-71)
        rect(c,695,1030,947,400,'743a2c')
        rect(c,722,1051,895,287,'edb770')
        for d in (-1,1):
            oval(c,818,1164+d*44,41,32,'ec533f',6)
            oval(c,818,1164+d*44,23,14,'edb770')
            line(c,[(854,1164+d*31),(1052,1164-d*46)],'dfedf0',21)
        label(c,1142,1170,140,78,'ERASER','f3978a',dark)
        for i,col in enumerate(('ac5426',gold,'ffdc92')):
            y=1244-i*34
            poly(c,[(1255,y),(1548,y),(1400,y-119)],col,7)
        if test:
            x=1427+155*(1-sin(pi*f.p))
            line(c,[(x,1082),(x+254,802)],gold,33)
            poly(c,[(x-22,1107),(x-9,1069),(x+14,1092)],dark)
        c.restore()
    f.put(1580,tray)

def visit(f,talk=False):
    f.opts.update(arrival=0)
    f.put(2100,lambda c:q.FX.rain(c,0,0,f.t,1350,2400,1.35,ground=.87))
    def biscuit(c,r):
        x,y=r['hands']['r']
        if talk:
            poly(c,[(x-12,y),(x+28,y-46),(x+128,y-46),(x+172,y),(x+138,y),(x+114,y-21),(x+51,y-21),(x+19,y)],'d28b49',5)
    f.on(M,at=(1170,1210),emo='happy',over=dict(reach={'r':(.39,-.59)}),after=biscuit)
    f.put(1230,lambda c:I.draw(c,'pony',570,1215,301,f.t))
    q.cat_life(f,'wave',1600,1210,325)

def statue(f,seen=False):
    f.on(B,at=(862,1210),emo='happy')
    f.on(M,at=(1640,1210),d=-1,emo='happy')
    def unveil(c):
        I.draw(c,'statue',1240,1215,350,f.t)
        y=461+817*ramp(f.p,.18,.72)
        if not seen and y<1220:
            poly(c,[(1014,1220),(1055,y),(1412,y),(1470,1220)],'a62254',6)
            line(c,[(1064,y+16),(1406,y+16)],gold,12)
    f.put(1216,unveil)

def friends(f):
    def box(c,r):
        x,y=r['hands']['l']
        for i in range(12):oval(c,x+i%5*20-40,y-51-i//5*12,17,16,white,2)
        label(c,x,y,114,115,'POP','bc3732')
    f.on(O,at=(1340,1200),d=-1,emo='sad',after=box)
    f.on(B,at=(950,1200),emo='sad',over=dict(reach={'r':(.36,-.59)},look=(.6,.8)),hold=('phone','r'))
    f.put(1220,lambda c:I.draw(c,'bike',1810,1210,295,f.t,speed=0,brake=1))

def poster(f):
    f.on(M,at=(622,1180),emo='happy')
    def art(c):
        label(c,1210,338,550,86,'TWO MOONS OVER SALTBY')
        rect(c,935,381,550,245,'363364')
        oval(c,1096,498,79,79,white)
        for i in range(28):
            a=i*pi/14
            oval(c,1342+82*cos(a),498+82*sin(a),5,5,gold,0)
        label(c,1466,628,104,79,'16','c83143')
    f.put(850,art)

def c03_1(s):
    with Frame(s) as f:
        calendar(f)

def c03_2(s):
    with Frame(s) as f:
        q.bike_chase(f)

def c03_3(s):
    with Frame(s) as f:
        race(f)

CUTS.append(('c03_n1',[
    q.reprise('dr_garden:day','c03_1'),
    q.cut('dr_street:day','c03_2','wide','wide'),
    q.cut('dr_harbour:day','c03_3',(1060,936,1.04),'medium',pan=(300,0))], [("you draw",0.3333333333333333),("it doesn't",0.6666666666666666)]))

def c03_4(s):
    with Frame(s) as f:
        q.bike_chase(f,catch=True)
        f.put(2100,lambda c:q.FX.rain(c,0,0,f.t,1350,2400,1.8*sin(pi*f.p)**2,ground=.9))

def c03_5(s):
    with Frame(s) as f:
        q.FIX(f)

CUTS.append(('c03_n2',[
    q.cut('dr_street:day','c03_4','wide','wide'),
    q.reprise('dr_street:day','c03_5')], [("then",0.5)]))

def c03_6(s):
    with Frame(s) as f:
        q.PAGE(f,'sandwich',draw=.12+.88*f.p)

def c03_7(s):
    with Frame(s) as f:
        bite(f)

def c03_8(s):
    with Frame(s) as f:
        bite(f,True)

CUTS.append(('c03_n3',[
    q.reprise('dr_harbour:day','c03_6'),
    q.cut('dr_harbour:day','c03_7',(1090,1024,1.94),'medium'),
    q.cut('dr_harbour:day','c03_8',(1190,947,1.62),'medium')], [("so",0.3333333333333333),("it eats",0.6666666666666666)]))

def c03_9(s):
    with Frame(s) as f:
        q.PAGE(f,'pony',peel=f.p)

def c03_10(s):
    with Frame(s) as f:
        pony(f)

def c03_11(s):
    with Frame(s) as f:
        pony(f)

def c03_12(s):
    with Frame(s) as f:
        pony(f,True)

CUTS.append(('c03_n4',[
    q.reprise('dr_garden:day','c03_9'),
    q.cut('dr_garden:day','c03_10',(1190,970,1.55),'medium'),
    q.cut('dr_garden:day','c03_11',(1065,1154,2.72),'medium',pan=(184,0)),
    q.cut('dr_garden:night','c03_12',(1220,972,1.7),'medium')], [("it has",0.25),("you were",0.5),("it hasn't",0.75)]))

def c03_13(s):
    with Frame(s) as f:
        kit(f)

def c03_14(s):
    with Frame(s) as f:
        kit(f,True)

CUTS.append(('c03_n5',[
    q.cut('dr_garden:day','c03_13',(1120,972,1.38),'medium'),
    q.cut('dr_garden:day','c03_14',(1200,1160,2.34),'medium')], [("a real",0.5)]))

def c03_15(s):
    with Frame(s) as f:
        visit(f)

def c03_16(s):
    with Frame(s) as f:
        visit(f)

CUTS.append(('c03_n6',[
    q.cut('dr_garden:dusk','c03_15',(1140,877,1.25),'medium'),
    q.cut('dr_garden:dusk','c03_16',(1160,782,2.15),'medium')], [("at your",0.5)]))

def c03_17(s):
    with Frame(s) as f:
        visit(f,True)

CUTS.append(('c03_m1',[
    q.cut('dr_garden:dusk','c03_17',(1170,784,1.98),'medium',dlg=True)], []))

def c03_18(s):
    with Frame(s) as f:
        q.beach_roll(f,.45+.02*f.p,kneel=True)

def c03_19(s):
    with Frame(s) as f:
        q.beach_roll(f,.47+.19*f.p)

def c03_20(s):
    with Frame(s) as f:
        q.beach_roll(f,.66+.34*f.p)

CUTS.append(('c03_n7',[
    q.cut('dr_beach:day','c03_18','wide','wide'),
    q.cut('dr_beach:day','c03_19',(1170,937,1.28),'medium',pan=(255,0)),
    q.cut('dr_beach:day','c03_20',(1370,1100,2.22),'medium',pan=(315,0))], [("you're",0.3333333333333333),("even",0.6666666666666666)]))

def c03_21(s):
    with Frame(s) as f:
        q.bridge_rise(f)

def c03_22(s):
    with Frame(s) as f:
        f.opts.update(bridge=.89+.11*ramp(f.p))

def c03_23(s):
    with Frame(s) as f:
        pass

CUTS.append(('c03_n8',[
    q.cut('dr_beach:dawn','c03_21','wide','wide'),
    q.cut('dr_harbour:day','c03_22','bridge','medium'),
    q.cut('dr_harbour:day','c03_23',(690,521,3.2),'medium',pan=(235,0))], [("it stands",0.3333333333333333),("except",0.6666666666666666)]))

def c03_24(s):
    with Frame(s) as f:
        statue(f)

def c03_25(s):
    with Frame(s) as f:
        statue(f,True)

CUTS.append(('c03_n9',[
    q.cut('dr_harbour:day','c03_24',(1220,855,1.31),'medium'),
    q.cut('dr_harbour:day','c03_25',(1030,866,1.84),'medium')], [("it keeps",0.5)]))

def c03_26(s):
    with Frame(s) as f:
        f.seat(B,'desk',emo='sad',hold=('phone','r'),
               over=dict(reach={'r':(.36,-.56)},look=(.64,.66)))
        f.put(809,lambda c:label(c,1570,681,340,100,'12:00 AM',dark,gold))

def c03_27(s):
    with Frame(s) as f:
        q.PAGE(f,'whale',draw=f.p)

def c03_28(s):
    with Frame(s) as f:
        q.SEAT(f,'omar')

def c03_29(s):
    with Frame(s) as f:
        q.PAGE(f,'whale',peel=f.p,zoom=1.23)

CUTS.append(('c03_n10',[
    q.cut('dr_room:night','c03_26','writing','medium'),
    q.reprise('dr_room:night','c03_27'),
    q.reprise('dr_cinema:night','c03_28'),
    q.reprise('dr_room:night','c03_29')], [("you draw",0.25),("while",0.5),("it started",0.75)]))

def c03_30(s):
    with Frame(s) as f:
        f.opts.update(sky='night',boat=170*f.p,sing=.1)

def c03_31(s):
    with Frame(s) as f:
        f.opts.update(sky='night',boat=170+50*f.p,sing=1)

CUTS.append(('c03_n11',[
    q.cut('dr_harbour:night','c03_30',(1140,720,1.82),'medium',pan=(155,0)),
    q.cut('dr_harbour:night','c03_31',(1100,766,3.75),'medium')], [("and sings",0.5)]))

def c03_32(s):
    with Frame(s) as f:
        friends(f)

CUTS.append(('c03_o1',[
    q.cut('dr_street:night','c03_32',(1270,900,1.38),'medium',dlg=True)], []))

def c03_33(s):
    with Frame(s) as f:
        friends(f)

CUTS.append(('c03_b1',[
    q.cut('dr_street:night','c03_33',(900,844,2.59),'medium',dlg=True)], []))

def c03_34(s):
    with Frame(s) as f:
        poster(f)

def c03_35(s):
    with Frame(s) as f:
        poster(f)

CUTS.append(('c03_n12',[
    q.cut('dr_mayor:day','c03_34',(1080,685,1.29),'medium'),
    q.cut('dr_mayor:day','c03_35',(1210,473,2.27),'medium')], [("a second",0.5)]))


# beach_roll derives walking ankles and stance from broom x/stride.
# The broom pose itself has no travel channel for the QA tracker.
# The title fits in its own painted band. QA picks adjacent small
# calendar squares and the gold frame underneath the poster as panels.
WAIVE={'SLIDE_NO_STEPS':{'c03_n7_02','c03_n7_03'},
       'TEXT_OUT':{'c03_n1_01','c03_n12_01','c03_n12_02'}}
