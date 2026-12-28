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


def festival(f,last=False):
    def stall(c):
        label(c,1300,490,924,115,'TWO MOONS OVER SALTBY','832950',gold)

    f.put(1501,stall)
    q.cat_life(f,'sell',1030,953,382,z=1100)
    def ticket(c,r):
        x,y=r['hands']['l']
        label(c,x,y,197,94,'20,000',gold,dark)
    f.on(M,at=(1510,1190),d=-1,emo='happy',over=dict(reach={"l":(-.38,-.54)}),after=ticket if last else None)
    q.reaction(f,x=287,y=1180,n=3)

def launch(f):
    f.opts.update(moon=0)
    f.on(B,at=(838,1170),emo='happy')
    m=q.SL.ppm(f.s.stage,1080)
    for side,xs in ((3,(205,372,540)),(17,(1640,1810,1985,2160))):
        for i,(who,x) in enumerate(zip(q.K.crowd(len(xs),side,ages=('adult','teen','elder')),xs)):
            y=1075+22*(i%2)
            def fan(c,who=who,x=x,y=y,i=i):
                q.P.draw(c,who,x,y,m,f.t+.3*i,'cheer',d=1 if x<1000 else -1,over=dict(emo='happy'))
            f.put(y,fan)
    def lift(c):
        u=ramp(f.p)
        I.draw(c,'moon',1240+147*u,1080-510*u,30+29*u,f.t,glow_=1)
    f.put(1220,lift)

def beauty(f):
    f.opts.update(boat=1110,sing=.5)
    f.put(1380,lambda c:I.draw(c,'whale',970,1015,93,f.t,sing=.45))

def pole(f):
    f.opts.update(water=.19+.16*f.p)
    def rise(c):
        rect(c,939,308,122,872,'ede2ba')
        for i in range(5):
            y=1040-145*i
            label(c,1000,y,122,91,str(i),'bb3434',white)
        y=935-481*ramp(f.p)
        q.grad(c,0,y,2400,1400-y,'418ba1','153457')
        for i in range(24):
            x=390+i*57
            line(c,[(x,y+7*sin(i+5*f.t)),(x+58,y+7*sin(i+1+5*f.t))],white,9)
    f.put(1390,rise)

def street(f):
    w=ramp(f.p)
    f.opts.update(water=w,drift=0)
    def shoe(c):
        x,y=2390-1870*w,1350-392*w
        oval(c,x,y,86,22,'ff834e',5)
        line(c,[(x-56,y),(x+3,y-32),(x+51,y)],gold,14)
    f.put(1450,shoe)

def office(f,smile=False):
    def ticket(c,r):
        x,y=r['hands']['l']
        label(c,x,y,197,94,'20,000',gold,dark)
    f.on(B,at=(916,1210),emo='happy' if smile else 'sad',
         over=dict(reach={'r':(.36,-.81+.48*ramp(f.p) if smile else -.81)}))
    if f.id=='c04_n9':
        def crowd(c):
            c.save()
            c.rectangle(1695,493,247,145)
            c.clip()
            q.P.crowd(c,1835,663,69,f.t,n=4)
            c.restore()
        f.put(850,crowd)
    f.on(M,at=(1460,1140),d=-1,emo='happy',over=dict(reach={"l":(-.38,-.54)}),after=ticket)

def door(f):
    f.on(O,at=(661,1210),emo='angry',prop='kit')
    f.on(B,at=(1040,1210),emo='happy')
    f.on(M,at=(1460,1140),d=-1)

def c04_1(s):
    with Frame(s) as f:
        festival(f)

def c04_2(s):
    with Frame(s) as f:
        festival(f,True)

CUTS.append(('c04_n1',[
    q.cut('dr_street:dusk','c04_1',(1040,793,1.13),'medium',pan=(315,0)),
    q.cut('dr_street:night','c04_2',(1430,844,1.92),'medium')], [("twenty",0.5)]))

def c04_3(s):
    with Frame(s) as f:
        q.PAGE(f,'moon',draw=.68*f.p)

def c04_4(s):
    with Frame(s) as f:
        q.PAGE(f,'moon',draw=.68+.32*f.p,zoom=1.23)

def c04_5(s):
    with Frame(s) as f:
        launch(f)

CUTS.append(('c04_n2',[
    q.reprise('dr_roof:night','c04_3'),
    q.reprise('dr_roof:night','c04_4'),
    q.cut('dr_roof:night','c04_5','wide','wide')], [("you feel",0.3333333333333333),("so",0.6666666666666666)]))

def c04_6(s):
    with Frame(s) as f:
        beauty(f)

CUTS.append(('c04_n3',[
    q.cut('dr_harbour:night','c04_6',(863,483,1.12),'medium',pan=(70,26))], []))

def c04_7(s):
    with Frame(s) as f:
        f.opts.update(water=.19*ramp(f.p))

def c04_8(s):
    with Frame(s) as f:
        pole(f)

CUTS.append(('c04_n4',[
    q.cut('dr_harbour:night','c04_7','wide','wide'),
    q.cut('dr_harbour:night','c04_8',(1000,683,1.7),'medium')], [("and now",0.5)]))

def c04_9(s):
    with Frame(s) as f:
        high_water(f)

CUTS.append(('c04_n5',[
    q.cut('dr_harbour:night','c04_9','wide','wide')], []))

def c04_10(s):
    with Frame(s) as f:
        street(f)

def c04_11(s):
    with Frame(s) as f:
        f.opts.update(water=.16*f.p)
        cafe_mat(f,0)

def c04_12(s):
    with Frame(s) as f:
        q.CAFE(f,water=.16+.38*f.p)
        cafe_mat(f,ramp(f.p))

CUTS.append(('c04_n6',[
    q.cut('dr_street:night','c04_10','wide','wide'),
    q.cut('dr_cafe:night','c04_11','six','medium'),
    q.cut('dr_cafe:night','c04_12',(1200,860,1.35),'medium')], [("and into",0.3333333333333333),("mrs",0.6666666666666666)]))

def c04_13(s):
    with Frame(s) as f:
        q.CAFE(f,water=.54+.46*f.p,cat=True)

CUTS.append(('c04_l1',[
    q.cut('dr_cafe:night','c04_13',(970,813,1.42),'medium',dlg=True)], []))

def c04_14(s):
    with Frame(s) as f:
        f.on(B,at=(1030,1180),emo='shock')
        f.opts.update(water=.74,crest=0,drift=.08+.85*f.p)
        cake(f)

CUTS.append(('c04_n7',[
    q.cut('dr_street:night','c04_14',(1140,865,1.21),'medium')], []))

def c04_15(s):
    with Frame(s) as f:
        f.opts.update(water=.74,crest=0,drift=1.2)
        f.walk(B,(250,1190),(2130,1190),gait='run',over=lambda pose:dict(reach={'r':(.25+.17*sin(11.22*(f.t-.2)), -.55+.085*cos(11.22*(f.t-.2))) }))

def c04_16(s):
    with Frame(s) as f:
        office(f)

CUTS.append(('c04_n8',[
    q.cut('dr_street:night','c04_15','wide','wide'),
    q.cut('dr_mayor:night','c04_16',(1160,647,1.42),'medium')], [("but",0.5)]))

def c04_17(s):
    with Frame(s) as f:
        office(f)

CUTS.append(('c04_m1',[
    q.cut('dr_mayor:night','c04_17',(1280,701,1.63),'medium',dlg=True)], []))

def c04_18(s):
    with Frame(s) as f:
        office(f)

def c04_19(s):
    with Frame(s) as f:
        office(f,True)

CUTS.append(('c04_n9',[
    q.cut('dr_mayor:night','c04_18','wide','wide'),
    q.cut('dr_mayor:night','c04_19',(915,763,4.22),'medium')], [("so",0.5)]))

def c04_20(s):
    with Frame(s) as f:
        door(f)

def c04_21(s):
    with Frame(s) as f:
        door(f)
        def drip(c):
            for x in (611,710):
                oval(c,x,1214,56+18*f.p,11,'719ba6',0,.66)
                v=(f.t*2+x)%1
                oval(c,x+18,1150+59*v*v,4,7,'96e0f2',1)
        f.put(1205,drip)

CUTS.append(('c04_n10',[
    q.cut('dr_mayor:night','c04_20',(810,856,1.82),'medium',pan=(0,-69)),
    q.cut('dr_mayor:night','c04_21',(722,1150,3.83),'close')], [('with wet',.65)]))


# Distant festival crowd seen through office window, on the street below.
WAIVE={'FEET_OFF_FLOOR':{'c04_n9_01'}}

def high_water(f):
    # One surge clock carries the boat and its reflection over the quay.
    u=ramp(f.p,.16,1)
    f.opts.update(water=.35+.65*u,surge=f.p)
    def sweep(c):
        x=1360-390*u
        y=865+432*u+7*sin(4*f.t)
        m=36+69*u
        q.H._afloat(c,x,y,m,f.t,lambda:q.OB.fishing_boat(c,x,y,m,night=.38))
        line(c,[(x-3*m,y),(x,y+9),(x+3*m,y-3)],'b5e7ed',8,.85)
    f.put(1680,sweep)

def cake(f):
    # Match dr_town.flood exactly, including its final chair's lift and tilt.
    def ride(c):
        c.save()
        c.translate(4410-f.opts['drift']*4350,1350-392*.74+76+96+.96*8*sin(f.t*3+5))
        c.rotate(.96*(.32*sin(35+2*f.t)+.22))
        oval(c,0,-124,38,6,white,3)
        line(c,[(0,-125),(0,-164)],white,13)
        oval(c,0,-164,74,8,white,3)
        rect(c,-51,-200,102,32,'f4b36c')
        oval(c,0,-201,52,9,'fff4de',3)
        for x in (-30,0,30):oval(c,x,-210,8,9,'ce3442',2)
        c.restore()
    f.put(1450,ride)

def cafe_mat(f,u):
    def spin(c):
        c.save()
        c.translate(1620-206*u,1210-86*u)
        c.scale(1,.39)
        c.rotate(2.9*u)
        label(c,0,0,359,141,'WELCOME','99462d',white)
        c.restore()
    f.put(1390,spin)
