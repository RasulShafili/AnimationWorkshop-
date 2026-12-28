"""Jobs, a saved seat, and an invitation."""
from dr_kit import Frame, cut, reprise, insert, ramp, I, P, T, OB, rect, line, oval, sin, pi
import dr_kit as q
from math import cos,atan
import cairo

class CafeFrame(Frame):
    def _args(self,who,kw):
        state=super()._args(who,kw)
        if who=='OMAR2':
            # Use one paper rig for speech and drawing, tape it in the tray callback.
            kw.update(vector=True,tape=0)
        return state

CUTS=[]
def seq(lid,key,views,*words):
    beats=[]
    for v in views:
        stage=key
        if isinstance(v,list):stage,v=v
        name='c08_'+str(1+sum(len(row[1]) for row in CUTS)+len(beats))
        globals()[name]=play
        beats.append(reprise(stage,name) if v is None else cut(stage,name,v,dlg=lid[0]!='n',
                     pan=(-85,0) if name=='c08_1' else (0,0)))
    CUTS.append(('c08_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(words)]))

def finger(c,x,y,dx,col,skin='ffcea7'):
    line(c,[(x+dx*1100,y+1100),(x,y)],col,164)
    oval(c,x,y,93,76,skin,8)
    for j in range(3):oval(c,x-dx*58+j*dx*21,y-27+j*27,48,22,skin,5)

def repair(c,t,p):
    gap=164*(1-ramp(p,0,.42))
    # Rasterise the outlined rig once at the insert's native 2x scale.
    copy=cairo.ImageSurface(cairo.FORMAT_ARGB32,1120,1040)
    ink=cairo.Context(copy)
    ink.scale(2,2)
    ink.translate(280,470)
    I.omar_two(ink,0,0,187,t,vector=True,over=dict(no_shadow=True))
    def halves(a):
        for d in (-1,1):
            a.save()
            a.translate(d*gap*.5,0)
            a.rectangle(min(0,340*d),-470,340,510)
            a.clip()
            a.scale(.5,.5)
            a.set_source_surface(copy,-560,-940)
            a.paint()
            a.restore()
    T.PAGE(c,t,None,False,artist=halves)
    y=166+728*ramp(p,.4,.93)
    rect(c,851,142,74,y-142,'e3c16a',.59)
    finger(c,780-gap,835,-1,'ec6494')
    finger(c,966+gap,y,1,'ec6494')

def cinema(c,t,i,p):
    T.SEAT(c,t,'empty')
    c.scale(2,2)
    def seated(who,x,d):
        laugh=sin(3*pi*p)**2 if i==9 else 0
        return P.draw(c,who,x,480,278,t,'sit',d=d,ch=8,seat=(x,395),yaw=.08,hands='arms',
            over=dict(ankles={'l':(-.075,-.0385),'r':(.075,-.0385)},
                      reach={'l':(-.175,-.23),'r':(.175,-.23)},face_yaw=.32*d,
                      lean=.073*d*laugh,emo='happy' if i==9 else 'smile',
                      mouth=.13+.55*laugh,look=(0,-.55) if i==9 else (d,0)))
    ben=seated('BEN',299,1)
    if i==9:seated('OMAR',661,-1)
    if i==8 and p>.05:
        u=ramp(p,.05,.69)
        a=661+386*(1-u)
        if u<1:
            speed=-q.M.walk(1,-1,'OMAR')['travel']*q.K.height('OMAR',278/q.K.PPM)
            P.draw(c,'OMAR',1047,538,278,386*u/speed,'walk',d=-1,ch=8,over=dict(emo='happy',look=(-1,0),no_shadow=True))
        else:
            seated('OMAR',a,-1)
    if ben:
        x,y=ben['hands']['r']
        for j in range(2):
            c.save()
            c.translate(x+19+10*j,y-7*j)
            c.rotate(-.25+.29*j)
            rect(c,-47,-28,94,54,'602038')
            rect(c,-44,-25,88,48,'ffdc80')
            c.set_source_rgb(.31,.12,.12)
            c.set_font_size(16)
            c.move_to(-32,4)
            c.show_text('FRIDAY')
            c.restore()

def wax(c,x,y,col):
    line(c,[(x,y),(x+194,y+56)],'502737',39)
    line(c,[(x,y),(x+194,y+56)],col,30)
    line(c,[(x+51,y+15),(x+155,y+45)],'ffefbb',31)

def family(c,t,i,p):
    T.FAMILY(c,t,'new')
    if i==11:
        for j,(x,y,d,col) in enumerate([(508,726,-1,'2369bc'),(1200,780,1,'ef669a'),(869,876,0,'348852')]):
            x+=29*sin(p*13+j)
            wax(c,x,y,col)
            finger(c,x+140,y+69,d,col,'a76748' if j==2 else 'ffcca0')
    else:wax(c,1205,942,'e74958')

def finish(c,t,p):
    T.PAGE(c,t,None,False)
    OB.pen(c,1430,815,2130,rot=1.29)
    x=1350-524*ramp(p,.15,.67)
    line(c,[(x,904),(x+110,915)],'272234',52)
    line(c,[(x+34,884),(x+90,891)],'ecaf37',9)
    y=1130-237*ramp(p,.38,.65)
    line(c,[(320,1280),(622,y+116),(766,y)],'211e28',19)
    oval(c,767,y,53,40,'ffffff',8)
    for j in range(3):
        oval(c,793+15*j,y+24-j*27,34,14,'fffefa',6)

def kitchen(f,i):
    u=ramp(f.p)
    if i==15:
        f.seat('DAD','end_l',d=1,emo='happy',over=dict(look=(.8,.4)))
        f.on('MOM',at=(1910,1010),d=-1,emo='happy',over=dict(look=(0,.8)))
    for who,seat,d in [('BEN','table_l',1),('ROSIE','table_r',-1),('OMAR','end_r',-1)]:
        over=dict(look=(d,.4),emo='smile',lean=d*.075*sin(f.p*pi))
        if who=='ROSIE' and i==12:over.update(reach={'r':(.26,-.57-.17*u)},look=(1,.26),emo='shock')
        if who=='BEN' and i==13:over.update(reach={'r':(.18,-.48+.15*u)})
        def crayon(c,r):
            x,y=r['hands']['r']
            line(c,[(x-18,y-14),(x+36,y+20)],'e64c5c',12)
        f.seat(who,seat,d=d,over=over,after=crayon if who=='BEN' and i==13 else None)
    def table(c):
        c.save()
        c.translate(1580,935)
        c.scale(.129,.065)
        T.FAMILY(c,0,'new' if i!=10 else 'old')
        c.restore()
        if i==10:rect(c,1625,942,161,55,'fff8da')
        if i==15:
            rect(c,1631,938,37*u,10,'eac87c')
            rect(c,1735,938,37*u,10,'eac87c')
        for j,col in enumerate(('e75d60','ee9737','589e50')):
            line(c,[(1825,979-14*j),(1905,991-14*j)],col,11)
        I.draw(c,'cat',1870,970,186,f.t,'sit',blink=1)
    f.put(1310,table)

def play(s):
    i=int(s.shot.action.split('_')[-1])
    with CafeFrame(s) as f:
        t,p=f.t,f.p
        u=ramp(p)
        if i==1:
            f.opts.update(sing=0)
            def booth(c):
                rect(c,909,903,317,274,'a44936')
                for k in range(7):rect(c,909+46*k,767,47,96,'fdf2dd' if k%2 else 'c74640')
                rect(c,912,859,20,65,'7c442c')
                rect(c,1200,859,20,65,'7c442c')
                for k in range(4):oval(c,962+64*k,895,32,18,'e3a747')
            f.put(1175,booth)
            q.cat_life(f,'queue',450,1170,369)
            f.put(1170,lambda c:I.draw(c,'knight',752,1170,201,t))
        elif i==2:
            f.opts.update(boat=85*u)
            f.put(3,lambda c:q.FX.light_beam(c,1710,163,t,1900,ang=2.9+.48*u,night=1))
        elif i==3:
            f.opts.update(boat=85+237*u,sing=u)
            def ring(c):
                x,y=856+237*u+32*sin(.48*t),658-202*u
                q.FX.light_beam(c,1710,163,t,1750,ang=pi-atan((y-163)/(1710-x)),night=1)
                for w,a in [(28,.19),(17,.34),(7,.58)]:
                    line(c,[(x+(22+85*u)*sin(j*pi/30),y+(8+42*u)*cos(j*pi/30)) for j in range(61)],'fffdf3',w,a*sin(pi*p))
            f.put(3,ring)
        elif i==4:insert(f,lambda c,t:repair(c,t,p))
        elif i in (5,6):
            def cakes(c,r):
                hx,hy,radius=r['head']
                for j in range(9):
                    y=hy-radius+(r['hip'][1]-hy+radius)*(j+.5)/9
                    x=hx if y<hy+radius else r['hip'][0]
                    rect(c,x-14,y-10,28,20,'e4c777',.71)
                x,y=r['hands']['l']
                oval(c,x,y-12,129,19,'fff1c1',6)
                for d in (-1,1):
                    a=x+58*d
                    rect(c,a-45,y-69,90,54,'a7452e')
                    rect(c,a-45,y-57,90,11,'ffcea0')
                    oval(c,a,y-69,46,11,'fff7d8')
                    oval(c,a,y-82,13,14,'cc213d')
            f.on('OMAR2',at=(1150,1120),d=-1,emo='smile',after=cakes,
                 over=dict(reach={'l':(-.31,-.56-.06*u)},look=(-1,.21)))
            q.cat_life(f,'wave',266,561,322,z=1300)
            f.seat('MOM','chair5',d=-1,emo='happy')
            f.seat('DAD','chair2',d=1,emo='happy')
        elif i in (7,8,9):insert(f,lambda c,t:cinema(c,t,i,p))
        elif i in (10,12,13,15):kitchen(f,i)
        elif i in (11,14):insert(f,lambda c,t:family(c,t,i,p))
        else:insert(f,lambda c,t:finish(c,t,.45*p if i==16 else .45+.55*p))

K='dr_kitchen:day'
C='dr_cafe:day'
seq('n1','dr_harbour:day',[(1120,675,.85)])
seq('n2','dr_harbour:dusk',['high',(1220,586,1.06)],'the whale')
seq('n3',K,[None,[C,'six']],'he works')
seq('t1',C,[(809,658,1.44)])
seq('n4','dr_cinema:night',[None,None,None],'with the','you save')
seq('n5',K,[(1705,830,1.53),None],'and you')
seq('r1',K,[(1810,770,2.52)])
seq('b1',K,[(1505,770,2.53)])
seq('n6',K,[None,(1660,763,1.33)],"they don't")
seq('n7',K,[None,None],'what would')
