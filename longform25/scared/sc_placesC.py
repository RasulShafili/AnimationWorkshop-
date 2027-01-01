"""Whitepan. See PLACES_C.md. All coordinates in 2400 x 1350 plate pixels."""
from math import sin,cos,pi,sqrt
from random import Random
import cairo
from filmkit.lib import K,M,SL,A,Scene
from la_core import box,rect,line,oval,poly,grad,halo,label,floor_lines,hexmix,plant,wall_frame
from la_props import school_bus
from la_core import yz,pz
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
cam=R.Cam(470,2.5,1200)
sets,views,points,chairs={},{},{},{}
ink='203144'
gold='ffcb65'
cream='fff1c8'
rose='eb746d'
palette=['ea6656','f99b42','80d4b2','f5759a','f8ce51']
def ppm(y):return (y-470)/2.5
def scale(y):return ppm(y)/K.PPM
def sat(x):return max(0,min(1,x))
def dot(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def flat(c,p,col,a=1):poly(c,p,col,0,a,False)
def shadow(c,x,y,w):oval(c,x,y,w,w*.14,'1b1633',0,.32,False)
def stroke(c,x,y,r,h,col,w):
    c.save();c.translate(x,y);c.scale(1,h/r);c.arc(0,0,r,0,2*pi)
    c.set_line_width(w)
    c.set_source_rgb(*(int(col[i:i+2],16)/255 for i in (0,2,4)));c.stroke();c.restore()
def register(name,start,extra,frames,seats=None):
    key='sc_'+name
    cam=R.Cam(235,2.5,1200) if name=='cut' else R.Cam(470,2.5,1200)
    p=points[key]=dict(center=(1200,1095),stand=(1200,1095),hero=(910,1095),left=(910,1095),right=(1490,1095),**extra)
    if name=='cut':p.update(center=(1200,451),stand=(1200,451),hero=(774,451),left=(774,451),right=(1640,451))
    f=views[key]=dict(wide=(1200,675,2400),medium=(1200,835,1460),close=(910,795,760),low=(1200,1030,1120),high=(1200,675,2400))
    f.update(frames)
    chairs[key]=seats or {}
    top=[(0,start),(2400,start)]
    bottom=1350
    if name=='hall':top=[(0,start),(632,start),(632,710),(1768,710),(1768,start),(2400,start)]
    if name=='lake':top=[(0,1010),(1070,935),(1750,900),(1820,760),(2060,760),(2160,908),(2400,1030)]
    if name=='cut':bottom=461
    R.register(key,cam,{k:cam.world(*v) for k,v in p.items()},
       [[cam.world(x,y) for x,y in top+[(2400,bottom),(0,bottom)]]],[],
       {k:(*cam.world(x,y),('right' if x<1200 else 'left') if name=='hall' else 'front',h) for k,(x,y,h) in chairs[key].items()},framings=f,z_main=cam.yz(p["center"][1]))
    R.ENGINE_SETS.add(key);R.MODULE[key]=__file__
    @S.stage(key,native=True,info='Whitepan '+name)
    def draw(L,o):
        v=o['variant'] or ''
        n=o['tod'] in ('night','dusk') or v in ('market','stopped','sinking','dust','lights')
        a,b,c=[L.ctx[k] for k in ('far','mid','near')]
        backdrop(a,name,n)
        if v!='motion':landscape(b,name,n,v,0,{})
        edges(c,name,n)
    sets[key]=draw
register('square',780,dict(tower=(1440,790),ring=(1200,925),exit=(2070,1095)),dict(clock=(1200,223,380),bell=(1200,380,460),high=(1200,760,2060)))
register('hill',945,dict(bus=(2000,1010),road=(650,990)),dict(town=(1040,490,1730),bus=(1970,826,840),high=(1080,598,2120)))
register('pump',980,dict(wheel=(647,1010),switch=(966,1010),map=(1330,1010),stairs=(1840,1060)),dict(note=(959,558,387),map=(1330,440,795),photo=(1630,541,318),wheel=(557,667,1050),stairs=(1950,973,900)))
register('cut',410,dict(bed=(1200,451)),dict(medium=(1200,337,1120),close=(774,360,484),low=(1200,460,930),mine=(1200,934,1460),bed=(1200,300,900)))
register('hall',796,dict(stage=(1200,726),door=(490,802),aisle=(1200,945)),dict(stage=(1200,500,1200),row=(610,1000,1200)),{f'r{i}{"L" if d<0 else "R"}{j}':(1200+d*(410+j*(115+i*24)),y,.38) for i,y in enumerate((829,938,1070,1240)) for d in (-1,1) for j in range(7-i) if 410+j*(115+i*24)<1210})
register('lake',946,dict(path=(1600,991),steps=(1960,912)),dict(high=(1200,620,2150),house=(1860,572,1050)),dict(ledgeL=(950,1070,.44),ledgeR=(1390,1070,.44)))

def backdrop(c,name,n):
    grad(c,0,0,2400,1350,*(['09233e','49979a'] if n else ['76c9e1','fff3bd']))
    if name=='pump':return pump_room(c,n)
    if name=='hall':return hall_room(c,n)
    if n:
        for i in range(97):dot(c,i*311%2400,i*i*43%534,1+i%3,cream,.7)
    x=590 if name!='hill' else 1410
    my=78 if name=='hill' else 171
    halo(c,x,my,345,345,cream,.42);dot(c,x,my,51 if name=='hill' else 66,cream)
    for j,col in enumerate(('385471','243f58','19394a') if n else ('b1bac5','779e99','558b79')):
        y=305+79*j if name!='hill' else 128+j*45
        flat(c,[(0,1350)]+[(i,y+48*sin(i*.009+j)+40*cos(i*.016-j)) for i in range(0,2500,80)]+[(2400,1350)],col)
def edges(c,name,n):
    if name in ('hill','lake'):
        for d in (-1,1):
            x=1200+d*1160
            for i in range(15):
                u=x+210*sin(i*4)
                flat(c,[(u-35,1350),(u+90*cos(i),1120+170*sin(i*3)),(u+35,1350)],('132c38','26474a','356058')[i%3] if n else ('467752','67924f','95ae59')[i%3])
    elif name=='pump':
        for x in (22,2378):
            rect(c,x-24,0,48,1350,ink)
            for y in (150,820,1220):box(c,x-43,y,86,55,'43615c')
    elif name=='cut':
        for i in range(25):
            x=i*101
            flat(c,[(x-96,1350),(x-61,1314),(x+9,1281+32*sin(i)),(x+88,1323),(x+104,1350)],'2b2533')
    elif name=='hall':
        for x in (0,2400):
            box(c,x-36,-20,72,762,'632938',22,5)
            box(c,x-46,475,92,41,'c6884d',12)
    elif name=='square':
        for x in (0,2400):
            box(c,x-81,1263,162,171,'394051',16,6)
            oval(c,x,1265,81,28,'96867c',6)
            dot(c,x,1217,48,'e5ac62')
            dot(c,x-14,1198,17,cream)

def house(c,x,y,w,n,lit=True,i=0):
    c.save();c.translate(x,y);c.scale(w/300,w/300)
    wall=('8193a3','768996','a59ba7')[i%3] if n else ('fff1d5','f5dfca','fff9ee')[i%3]
    rect(c,-142,-218,284,218,wall);rect(c,74,-218,68,218,ink,.24)
    rect(c,58,-283,38,79,wall)
    poly(c,[(-163,-208),(-91,-301),(79,-301),(163,-208)],('884453','596078','9c5651')[i%3] if n else ('d66348','a56a62','de945f')[i%3])
    line(c,[(-157,-208),(162,-208)],cream,6,.6)
    for a in (-96,0,96):
        for b in (-152,-60):
            if not a and b==-60:continue
            box(c,a-27,b-34,54,69,ink,5,4)
            rect(c,a-20,b-27,40,50,gold if lit else '304457')
            rect(c,a-2,b-30,5,56,'74494a')
            if lit and n:halo(c,a,b,72,76,'ff9c32',.47)
            rect(c,a-33,b+32,66,9,wall)
    box(c,-32,-96,64,96,('9c4246','38746c','bb7145')[i%3],12,5)
    dot(c,19,-43,5,gold);c.restore()
def tower(c,x,y,k,clock):
    c.save();c.translate(x,y);c.scale(k,k)
    box(c,-128,-505,256,505,'e9b787',4,7);rect(c,61,-498,66,495,'ad6b59')
    for yy in (-440,-214,-34):box(c,-148,yy,296,24,'ffdb9b',3,5)
    box(c,-74,-180,148,187,'753e40',58,6)
    box(c,-87,-409,174,177,ink,67,7)
    line(c,[(0,-412),(0,-338)],gold,8);dot(c,0,-270,14,'e18e31')
    poly(c,[(-62,-278),(-43,-305),(-36,-353),(-17,-373),(17,-373),(36,-353),(43,-305),(62,-278)],gold)
    line(c,[(-32,-306),(-27,-350),(-13,-360)],cream,10)
    box(c,-148,-617,296,190,'af6049',8,6)
    poly(c,[(-176,-609),(-102,-681),(102,-681),(176,-609)],'435467',6)
    from sc_things import clock as face
    face(c,0,-522,95,clock if isinstance(clock,str) else '%d:%02d'%clock)
    c.restore()
def landscape(c,name,n,v,t,o):
    globals()[name](c,n,v,t,o)
def live(s,t=None,**o):
    stage=getattr(s,'stage',None)
    if stage is None:s=s.s;stage=s.stage
    key,tod,v=SL.parse(stage)[:3]
    if key not in sets:return
    name=key[3:];v=v or ''
    t=s.u if t is None else t
    n=tod in ('night','dusk') or v in ('market','stopped','sinking','dust','lights')
    state=o.get('state',v)
    if v in ('motion','running','dust') or state!=v or any(k in o for k in ('sink','dust','rings','clock','lights','running','water','thin','wave','door','swing','bus','torch','ledge')):
        def paint(c):
            c.save()
            if v!='motion':backdrop(c,name,n)
            landscape(c,name,n,state,t,o);c.restore()
        s.put(12,paint)
    people(s,name,state,t,o)
def people(s,name,v,t,o):
    if name not in ('square','hill','hall'):return
    if name=='hall':return audience(s,t,o)
    if name=='square' and (o.get('sink',0)>0 or o.get('dust',0)>0):return
    if not o.get('crowd',(name=='hill' and v!='lake') or v in ('market','stopped')):return
    stop=sat(o.get('stop',float(v=='stopped')))
    for i in range(30):
        a=i*2*pi/30
        x=1200+cos(a)*(727+180*stop);y=904+sin(a)*(133+68*stop)+26*sin(i*4.5)
        if name=='square' and sin(a)<0 and 505<x<946:
            y=max(y,823+12*cos(i))
        if name=="square" and sin(a)>.44:
            x+=stop*(1 if cos(a)>0 else -1)*(545-460*abs(cos(a)))
        if name=="hill":
            x=(i%5)*148+84+(i//10%2)*67+20*cos(i*14.7)
            if i%10>=5:x=2260-x
            if x>1900 or 780<x<1620:continue
            y=958+i//10*111+35*sin(4.2*i)
        def draw(c,x=x,y=y,i=i):
            d=1 if x<1200 else -1
            shadow(c,x,y,ppm(y)*.45)
            mode='dance' if name=='square' and stop<.99-i%5*.115 else 'idle'
            from sc_people import TOWN
            M.draw(c,mode,TOWN[(i*13+7)%40],x,y,t+.31*i,d,scale(y),over={} if mode=='dance' else dict(emo='surprise',reach={'r':(.17,-.53-.07*sin(i+t)),'l':(-.14,-.48)}))
        s.put(y,draw)
def mist(c,x,y,w,h,u,t):
    if u<=0:return
    for i in range(42):
        a=sin(12.7*i)
        halo(c,x+a*w,y+cos(i*2.4+t)*h*.46,w*(.23+i%4*.07),h*(.6+.1*(i%4)),'fff9ed',.64*u)
    for i in range(115):
        dot(c,x+w*sin(77*i+t*.14),y+h*cos(i*5.1+t*.35),2+i%8,'fffdf3',u*.82)
def echoes(c,x,y,u):
    if not u:return
    for i in range(3):
        r=(u-.105*i)*2450
        if r<5:continue
        for w,col in ((34,'ffbc68'),(15,'fffce2')):stroke(c,x,y,r,r*.47,col,w)
def stall(c,x,y,n,col):
    shadow(c,x,y,226)
    for d in (-1,1):box(c,x+d*157-8,y-365,16,362,'8c5642',2)
    box(c,x-182,y-125,364,116,'9c5041')
    for i in range(10):rect(c,x-170+35*i,y-115,7,98,'cb8056')
    box(c,x-193,y-139,386,25,'ffcd83')
    for j in range(3):
        for i in range(9-j):dot(c,x-143+35*i+17*j,y-153-j*26,17,('f68d38','cb483b','96b74e')[i//3])
    for i in range(9):
        a=x-207+i*46;b=x-153+i*34;w=col if i%2==0 else cream
        poly(c,[(b,y-395),(b+34,y-395),(a+46,y-313),(a,y-313)],w)
        box(c,a,y-323,46,46,w,16)
    halo(c,x,y-232,232,167,gold,.31)
def lantern(c,x,y,k,col,on,t):
    c.save();c.translate(x,y);c.rotate(.12*sin(t*4+x));c.scale(k,k)
    line(c,[(0,0),(0,29)],ink,5)
    if on:halo(c,0,61,119,111,col,.76)
    box(c,-37,22,74,82,col if on else '454258',30,4)
    for j in range(4):line(c,[(-32,40+j*15),(32,40+j*15)],ink,2,.21)
    for j in (18,99):box(c,-20,j,40,9,ink,3)
    if on:halo(c,0,58,40,46,cream,.8)
    line(c,[(0,107),(0,131)],gold if on else ink,6);c.restore()
def paving(c,u,n):
    # Independent keystones fall around each course. The central disk stays intact.
    oval(c,1200,987,1240,362,'172536',4)
    tiles=[]
    for i in range(5):
        r=1230-i*150;h=354-i*41
        col=('785872','68556d')[i%2] if n else 'e1ad84'
        p=u*5.35-i
        if p<=0:
            oval(c,1200,987,r,h,col,4)
            stroke(c,1200,987,r-8,h-3,'efa664',10)
            continue
        count=28-i*3
        for j in range(count):
            a=(j+.5+i*.29)*2*pi/count
            k=sat((p-.54*((j+3*i)%count)/count)*1.26)
            caught=(j+2*i)%4==1
            if k==1 and not caught:continue
            tilt=sin(7.17*j+2.3*i)
            drop=(80+48*cos(5.1*j))*k*k
            half=pi/count*(1-.21*k)
            def pt(b,q):
                return (1200+(r-150*q-51*k)*cos(a+b*half)+18*k*tilt,
                    987+(h-41*q)*sin(a+b*half)+drop+53*b*tilt*k+32*k*(q-.5))
            edges=[pt(-1,0),pt(-.18,.035*k),pt(.08,-.053*k),pt(1,0),pt(.86,1),pt(-1,1)]
            tiles.append((987+h*sin(a),edges,k,col,j,caught))
    for _,top,k,col,j,caught in sorted(tiles,key=lambda z:z[0]):
        alpha=1-max(0,k-.8)*(1.6 if caught else 5)
        thick=12+48*k
        for a,b in zip(top,top[1:]+top[:1]):
            if a[0]>=b[0]:continue
            poly(c,[a,b,(b[0],b[1]+thick),(a[0],a[1]+thick)],'786780' if j%2 else 'a18084',3,alpha)
            for z in (.28,.64):
                x=a[0]+(b[0]-a[0])*z;y=a[1]+(b[1]-a[1])*z
                line(c,[(x,y),(x-8,y+thick*.53),(x+3,y+thick*.82)],'e8c8b9',4,alpha)
        poly(c,top,hexmix(col,'c39085',.31*(1+sin(5*j))),4,alpha)
        line(c,top[:4],gold,6,alpha)
        line(c,top[3:6],'fff6dd',6,alpha)
        if k>.09:
            x,y=top[0]
            for b in range(4):
                dx=x+36*sin(j*7+b*5);dy=y-67*k*cos(j+b*9)
                flat(c,[(dx-7,dy),(dx,dy-9),(dx+10,dy+7),(dx-3,dy+6)],cream,alpha)
    oval(c,1200,987,482,150,'705970' if n else 'dfb186',4)
    stroke(c,1200,987,472,147,'ffcb81',9)
    if u>.52:
        for j in range(11):
            x=717+92*j;y=997+142*sqrt(max(0,1-((x-1200)/480)**2))
            line(c,[(x,y),(x+28,y-27),(x+25,y-42),(x+53,y-67)],ink,6,sat((u-.52)*2))
def square(c,n,v,t,o):
    u=sat(o.get('sink',{'sinking':.6,'dust':1}.get(v,0)))
    dust=sat(o.get('dust',1 if v=='dust' else u**3*.62))
    grad(c,0,620,2400,730,'73546a' if n else 'dca789','293d58' if n else 'ffe3b2')
    floor_lines(c,650,1350,ink,step=152,rows=range(683,1350,76),w=4,a=.23)
    c.save();c.rectangle(0,0,2400,750);c.clip()
    for i in range(9):
        if i==4:continue
        k=sat(3*u-abs(i-4)*.31+.17*sin(i))
        house(c,i*300,685+abs(i-4)*11+405*k,322,n,k<.17,i)
    fall=sat((u-.5)*2)
    c.save();c.translate(1200,745+fall*236);c.rotate(-fall*.16)
    tower(c,0,0,1,o.get('clock',(3,19) if u else (3,7)))
    c.restore();c.restore()
    if dust:
        rect(c,0,0,2400,1350,'f7ece7',dust*.31)
        mist(c,1200,485,1150,475,dust*.33,t*.52)
    paving(c,u,n)
    if u>0:
        # A strip of intact paving on the uphill side stays under the escape route.
        c.save();c.push_group()
        poly(c,[(1415,962),(2400,948),(2400,1180),(1447,1112)],'7e6476',5)
        line(c,[(1474,1110),(2400,1177)],cream,9)
        for j in range(5):
            x=1595+178*j;line(c,[(x,960),(x-24,1007),(x+18,1066),(x-6,1123+11*j)],'463947',6)
        c.pop_group_to_source();c.paint_with_alpha(sat(4*u));c.restore()
    halo(c,1200,974,700,204,gold,.34)
    for d in (-1,1):
        drop=sat((u-(.18+.065*d))*2.3)
        c.save();c.rectangle(0,0,2400,887);c.clip()
        c.translate(1200+980*d,863+drop*178);c.rotate(-d*drop*.39)
        stall(c,0,0,n,rose if d<0 else '398f7e')
        if drop:halo(c,0,-319,270,200,'453451',.67*drop)
        c.restore()
    if o.get('fountain',True):
        # Fountain behind the acting circle.
        c.save();c.rectangle(0,0,2400,801);c.clip();c.translate(739,783+sat(4*u-2.3)*337)
        for y,r in ((0,174),(-42,176),(-142,97)):
            oval(c,0,y,r,r*.24,'b6bac9',5)
            if y:oval(c,0,y-7,r*.91,r*.17,'77deec')
            if not y:rect(c,-170,-42,340,42,'8295aa')
            else:box(c,-24,y-96,48,95,'e5d7c0')
        for d in (-1,1):
            for r in (74,119):
                line(c,[(d*r*i/20,-232-88*sin(i*pi/20)+i*(4 if r==74 else 9)) for i in range(21)],'bbf8ff',6)
        c.restore()
    for d in ((-1,1) if o.get("market",v in ("motion","market","sinking","stopped","dust")) else ()):
        for j in range(3):
            k=sat(3*u-j)
            def xy(a):
                return (1200+d*(1200-1070*a)-fall*a*(93-21*j),-80+129*j+145*sin(a*pi)+a*(182+20*j)+k*(236+105*sin(a*pi)*(1+.4*d)))
            c.save();c.rectangle(0,0,2400,810);c.clip()
            line(c,[xy(i/32) for i in range(33)],ink,7)
            for i in range(7):
                x,y=xy((i+.5)/7)
                lantern(c,x,y,1.12-.075*i,palette[(i+j+d)%5],k<i/9+.03,t+o.get('swing',0))
            c.restore()
    if dust:
        rect(c,0,0,2400,1350,'fff5e7',dust*.34)
        mist(c,1200,759,1190,537,dust*.36,t)
        for i in range(11):
            halo(c,1200+1200*cos(i*7.2+t*.23),944+211*sin(4*i+t*.48),514,249,'fffef4',dust*.72)

    echoes(c,2550,900,o.get('rings',0))
def ripples(c,x,y,w,h,t,n):
    for i in range(94):
        a=x+w*sin(113*i+.03*t);b=y+h*cos(i*2.15)
        line(c,[(a,b),(a+13+35*(1+sin(i+t)),b)],'ffe3c6',2+i%5,.16 if n else .46)
def hill(c,n,v,t,o):
    u=sat(o.get('sink',1 if v=='dust' else 0))
    lake=v=='lake'
    grad(c,0,230,2400,680,'b37392' if n else 'ffd0bf','432e56' if n else 'eb7c96')
    ripples(c,1200,391,1200,150,t,n)
    land='294852' if n else '82aa68'
    flat(c,[(0,391),(290,320),(730,291),(940,302),(1480,254),(1870,303),(2400,243),(2400,947),(0,947)],land)
    for j in range(77):
        x=35*j;y=349+56*cos(j*.31)+28*sin(j*11)
        if x<480 or x>1610:
            dot(c,x,y,36+j%17,'143848' if n else '537e57')
            dot(c,x-8,y-13,23+j%13,'24505a' if n else '6e9b5d')
    cx,cy=1020,560
    oval(c,cx,cy,923,306,'e9a693' if lake else ('52485e' if n else 'b69e82'),5)
    if lake:
        c.save();c.translate(cx,cy);c.scale(1,.322);c.arc(0,0,891,0,2*pi);c.clip();c.scale(1,1/.322)
        grad(c,-910,-306,1820,612,'fff4da','e66392')
        ripples(c,0,0,894,287,t,n)
        halo(c,254,-73,333,290,cream,.52);c.restore()
    else:
        c.save()
        c.translate(cx,cy-21);c.scale(1.17,1.24);c.translate(-cx,-cy)
        oval(c,cx,cy,922,302,'192838' if n else 'b69e82',4)
        houses=[]
        for j,count in enumerate((16,24,32,40,52,64,76)):
            r=236+j*104
            k=sat(7*u-(6-j))
            stroke(c,cx,cy,r,.317*r,hexmix('805354' if n else 'f8dfbb','11182b',k),96)
            if k<1:
                stroke(c,cx,cy,r+46,.317*(r+46),hexmix('ffbb61' if n else 'fff1ce','382938',k),8)
                for lamp in range(count*2):
                    a=pi*(lamp+.5)/count
                    if n and o.get('lights',1)>=(j+1)/7:
                        dot(c,cx+(r+45)*cos(a),cy+.317*(r+45)*sin(a),3.2,'fff6b0',1-k)
            if k>.01:
                stroke(c,cx,cy,r+43,.317*(r+43),'936e76' if k==1 else 'ffd298',6)
                if k<1:stroke(c,cx,cy,r-39,.317*(r-39),'ffda8a',12)
            for i in range(count):
                a=2*pi*(i+j*.41)/count
                x=cx+r*cos(a);y=cy+.317*r*sin(a)
                drop=sat(k*1.4-.2-.2*sin(i*.9))
                if drop<1:houses.append((y,x,i,j,drop))
        oval(c,cx,cy,189,61,'86595a',3)
        oval(c,cx,cy,119,43,'b97968',3)
        for j in range(3):stroke(c,cx,cy,108-23*j,38-7*j,gold,4)
        for y,x,i,j,k in sorted(houses+[(cy,cx,-1,0,0)]):
            if i==-1:
                if u<1:
                    c.save();c.rectangle(cx-55,cy-149,110,150);c.clip()
                    tower(c,cx,cy+145*sat((u-.93)/.07),.206,(3,19));c.restore()
                continue
            lit=n and k<.15 and o.get('lights',1)>=(j+1)/7
            c.save();c.rectangle(x-48,y-98,96,101);c.clip()
            p=.73+(y-340)/1420
            c.translate(x,y+88*k);c.scale(p,p)
            rect(c,-22,-33,44,34,('9896aa' if n else 'fff1d9'))
            rect(c,10,-33,12,34,ink,.29)
            poly(c,[(-27,-31),(-13,-51),(14,-51),(27,-31)],('b95b48','823e48','575071','d18056')[i%4],2)
            for a in (-17,4):rect(c,a,-25,13,18,'fffbb0' if lit else ink)
            if lit:
                halo(c,0,-18,43,31,'ff981e',.45+.08*sin(t*3+i))
                for a in (-12,9):dot(c,a,-17,5,'fffde4')
            c.restore()
        mist(c,cx,cy,762,330,.46*o.get('dust',1 if v=='dust' else .4*u),t)
        c.restore()
    echoes(c,2220,975,o.get('rings',0))
    flat(c,[(0,906),(1930,858),(2400,758),(2400,1350),(0,1350)],'625a67' if n else 'aa8a78')
    for y in (935,1250):
        line(c,[(0,y),(2400,y-79)],cream,11,.63)
    for i in range(9):
        x=i*295;line(c,[(x,1174-.036*x),(x+160,1169-.036*x)],gold,12,.54)
    for i in range(10):
        x=200*i;y=910-.024*x
        box(c,x-11,y-96,22,103,'724539',3,3)
        rect(c,x-11,y-91,22,16,cream)
    line(c,[(0,845),(1810,801)],'806669',23)
    line(c,[(0,837),(1810,793)],'f6c896',6)
    if o.get('bus',v!='lake'):
        c.save();c.translate(2780,953);s=ppm(953)/pz(yz(953));c.scale(s,s);c.translate(-1200,-953)
        school_bus(c,0,yz(953),1,'e8a532');c.restore()
        halo(c,1745,740,250,340,gold,.2)
    halo(c,1550,1054,730,178,gold,.18)
def pipe(c,pts,w=61):
    for a,col in ((w+11,ink),(w,'436562'),(w*.66,'6e9082'),(w*.16,'b4c3a2')):
        line(c,[(x-(w-a)*.22,y-(w-a)*.22) for x,y in pts],col,a)
def dial(c,x,y,r,u):
    for a,col in ((1,ink),(.91,'bc9251'),(.76,cream)):dot(c,x,y,r*a,col)
    for i in range(9):
        a=(i-4)*.52
        line(c,[(x+sin(a)*r*k,y-cos(a)*r*k) for k in (.52,.72)],ink,3)
    line(c,[(x,y),(x+sin(u)*r*.57,y-cos(u)*r*.57)],'bc4035',6);dot(c,x,y,7,ink)
def wall_clues(c):
    from sc_things import mine_map,photo,stick
    box(c,1107,311,433,257,'734434',6,8)
    mine_map(c,1323,440,501)
    box(c,1546,485,168,112,'865339',4,5)
    photo(c,1630,541,763)
    stick(c,1538,690,321,d=-1,rot=-.18)
    for y in (680,801):box(c,1521+(y-690)*.18,y,33,15,'c4ad78',3)
def pump_room(c,n):
    grad(c,0,0,2400,940,'132b35','536c65')
    for j in range(12):
        for i in range(15):
            x=178*i-96*(j%2);y=j*77
            box(c,x,y,175,74,'749584' if (i+j)%5 else '9caca0',6,2,.13)
    for x in (68,1050,1770,2310):
        box(c,x-26,0,52,936,'253f43',3)
        for y in range(70,920,130):dot(c,x,y,7,'779489')
    grad(c,0,920,2400,430,'334044','687974')
    floor_lines(c,920,1350,ink,rows=(950,1012,1107,1240),w=4,a=.47)
    for y in (78,173):pipe(c,[(-40,y),(1484,y),(1582,y-96),(1582,-50)],42)
    for x in range(180,1450,233):box(c,x,39,20,169,'506968',2,4)
    # Window and sloping light from the lake.
    box(c,1821,133,439,434,'775947',8,10)
    grad(c,1844,157,394,381,'112543' if n else '7acfec','ba8eaa')
    dot(c,2144,240,41,cream)
    flat(c,[(1844,387),(1844,330),(1980,293),(2100,351),(2238,302),(2238,387)],ink)
    grad(c,1844,383,394,157,'faadc1','834870')
    for i in range(7):line(c,[(2070+i*9,391+i*19),(2200-8*i,391+i*19)],cream,6,.7)
    for x in (1966,2100):rect(c,x,152,16,393,'453f3e')
    rect(c,1840,342,400,19,'453f3e');box(c,1800,547,481,27,'996848')
    flat(c,[(1840,545),(2240,545),(1770,1300),(612,1300)],'ffe4bb',.08)
def pump(c,n,v,t,o):
    from sc_things import note
    running=sat(o.get('running',float(v=='running')))
    water=sat(o.get('water',float(v=='flood')))
    # Recessed flight descending away from the landing.
    box(c,1808,690,512,274,ink,14,8)
    for j in range(7):
        w=158+15*j;y=738+j*32
        rect(c,2065-w,y,2*w,29,hexmix('263744','a8987e',j/7))
        rect(c,2065-w,y,2*w,6,'bdb4a3')
    h=242*water
    if h:
        c.save();c.rectangle(1812,703,506,h);c.clip()
        grad(c,1810,699,512,h+10,'ffefea','ee8db1')
        ripples(c,2065,820,232,110,t,False)
        line(c,[(1818,700+h),(2317,700+h)],cream,13);c.restore()
    for x,d in ((1819,1),(2311,-1)):
        for a,y in ((0,951),(82,745)):pipe(c,[(x+d*a,y),(x+d*a,y-149)],16)
        pipe(c,[(x,809),(x+d*82,601)],20)
    for j in range(9):
        x=1808+56*j;flat(c,[(x,966),(x+24,966),(x+42,944),(x+18,944)],gold)
    # Pump casing, bolted shoes, shaft, brass pressure gauges and wheel.
    shadow(c,532,984,541)
    pipe(c,[(-38,710),(172,710),(172,399),(326,399)],107)
    pipe(c,[(795,795),(795,877),(1170,877),(1170,960)],85)
    for y in (482,564,653):box(c,100,y,145,25,'46655b',4,5)
    box(c,198,898,771,87,'283e41',13,7)
    box(c,247,315,665,608,'205642',68,9)
    box(c,265,326,625,542,'3f8b61',55,5)
    line(c,[(301,414),(318,369),(361,350),(808,350)],'a6ca85',11)
    for i in range(7):box(c,738,692+i*22,123,13,'163d36',6,2)
    for x in (298,464,626,853):dot(c,x,941,14,'809487');dot(c,x,941,7,ink)
    for x in (415,693):dial(c,x,318,68,-1.7+running*(2.5+.13*sin(19*t)))
    c.save();c.translate(507,653);c.rotate(t*running*5)
    for r,col in ((268,ink),(257,'92ab96'),(241,'244b46'),(213,ink)):dot(c,0,0,r,col)
    for i in range(8):
        c.rotate(pi/4);line(c,[(0,0),(0,-235)],'548576',34);line(c,[(-10,0),(-10,-233)],'a0bb90',6)
        dot(c,0,-239,10,gold if i==2 else '9bb5a5')
    dot(c,0,0,68,'162d36');dot(c,0,0,55,'bd7943');dot(c,0,0,38,gold)
    line(c,[(-25,0),(25,0)],ink,9);c.restore()
    box(c,838,401,207,273,'648278',19,7)
    box(c,869,431,52,207,ink,9,4)
    box(c,850,566-running*130,89,46,'c84335',7)
    dot(c,985,447,21,'8cff73' if running else rose);halo(c,985,447,61,61,'88fc89' if running else rose,.65)
    note(c,996,553,597,-.06)
    wall_clues(c)
    for x in (378,1332):
        line(c,[(x,0),(x,175)],ink,9)
        dot(c,x,210,35,cream)
        poly(c,[(x-92,210),(x-39,147),(x+39,147),(x+92,210)],'2c4c47',6)
        halo(c,x,233,250,226,gold,.44)
        flat(c,[(x-74,214),(x+74,214),(x+329,923),(x-382,923)],gold,.064)
    halo(c,506,1034,643,173,'90dfae',.17)
def cut(c,n,v,t,o):
    import sc_people
    water=sat(o.get('water',float(v=='flood')))
    thin=sat(o.get('thin',float(v=='thin')))
    wave=sat(o.get('wave',0))
    for i,x in enumerate((0,258,520,765,1635,1883,2145,2400)):
        house(c,x,419,249,n,n and i%3!=0,i)
    rect(c,0,419,2400,41,'c89379')
    # An opened upstairs room directly over the riser.
    box(c,908,165,584,285,'814637',6,6)
    grad(c,927,184,546,247,'384663' if n else 'c58b67','a97874' if n else 'f9cd98')
    poly(c,[(848,185),(1048,54),(1346,54),(1552,185)],'994539',6)
    line(c,[(858,185),(1544,185)],gold,9)
    box(c,1269,207,130,97,'f8db98',4)
    rect(c,1276,215,116,82,'253658' if n else '80c6db')
    rect(c,1330,215,8,82,'e0ae81')
    box(c,952,351,77,80,'805241')
    line(c,[(990,350),(990,301)],gold,8)
    poly(c,[(960,313),(975,273),(1008,273),(1022,313)],gold)
    halo(c,990,311,133,139,gold,.48)
    if o.get('sleeper'):o['sleeper'](c,t)
    else:M.draw(c,'sleep','BEN',1220,355,t,1,1.12*215/K.height('BEN',1),props=True,over={'pj':True})
    grad(c,0,456,2400,894,'a1624f','453041')
    for j,col in enumerate(('cc8b64','814442','a76755','563742','ab735c','c3816e','694252')):
        y=484+j*23
        line(c,[(x,y+8*sin(x*.012+j*.42)) for x in range(0,2460,60)],col,21)
    rng=Random(17)
    for i in range(124):
        x=rng.randrange(2400);y=rng.randrange(475,1330)
        oval(c,x,y,rng.randrange(5,36),rng.randrange(3,12),'331e30',0,.29,False)
    grad(c,0,651,2400,543,'142341','59415d')
    pipe(c,[(0,704),(2400,704)],18)
    for x in range(20,2610,300):
        box(c,x-107,769,214,351,'111f37',101,8)
        for j in range(3):stroke(c,x,884+j*6,92-j*9,105-j*6,'343350',7)
        for d in (-1,1):line(c,[(x+d*86,883),(x+d*86,1105)],'343350',13)
        line(c,[(x,715),(x,779)],ink,6);dot(c,x,779,13,gold);halo(c,x,790,93,111,gold,.42)
    rect(c,0,1088,2400,104,'453345')
    for x in range(0,2400,75):line(c,[(x,1092),(x-51,1185)],ink,12)
    for y in (1110,1151):line(c,[(0,y),(2400,y)],'986851',8)
    for x in (0,361,755,1200,1645,2039,2400):
        r=(137 if x==1200 else 106)*(1-.83*thin)
        contour=[(r*1.75,0),(r*1.3,52),(r,117),(.82*r,262),(.88*r,398),(r*1.25,466),(r*1.78,520)]
        p=[(x+d*a,650+b) for d in (1,-1) for a,b in (contour if d==1 else contour[::-1])]
        poly(c,p,'fff6dc',5)
        flat(c,[(x+.2*a,650+b) for a,b in contour]+[(x+a,650+b) for a,b in contour[::-1]],'b1c5d2')
        flat(c,[(x-r*.84,770),(x-r*.44,751),(x-r*.62,1046)],'ffffff')
        for j in range(6):
            y=792+j*55;line(c,[(x-.82*r,y),(x-.24*r,y+12),(x+.14*r,y-6)],'b7a098',3,.55)
        for d in (-1,1):
            for j in range(3):
                a=x+d*(r+j*33)
                poly(c,[(a-25,1182),(a-17,1134),(a+8,1109+j*15),(a+25,1182)],'e1dfe0',2)
    pipe(c,[(0,568),(2400,568)],32)
    pipe(c,[(1200,667),(1200,456)],36)
    for x in range(120,2400,180):box(c,x,539,22,58,'966549',3)
    y=1179-water*367
    if water:
        c.save();c.rectangle(0,y,2400,1195-y);c.clip();c.push_group()
        grad(c,0,y,2400,1195-y,'ffdbdc','ce608a')
        ripples(c,1200,(y+1190)/2,1200,(1190-y)/2,t,False)
        c.pop_group_to_source();c.paint_with_alpha(.82);c.restore()
        line(c,[(x,y+5*sin(t*4+x*.03)) for x in range(0,2425,20)],'fff9eb',11)
    if wave:
        for j in range(3):
            a=wave*1.25-j*.12
            if 0<=a<=1.13:
                y=1025-614*a
                halo(c,1200,y,219,108,'ffc854',.8)
                line(c,[(1200+x,y-48*cos(x*pi/387)) for x in range(-180,181,10)],cream,12)
    for j in range(3):line(c,[(x,1216+38*j+13*sin(j+x*.011)) for x in range(0,2500,60)],'a36a58',16)
def hall_room(c,n):
    grad(c,0,0,2400,803,'5e3943','f3bb80')
    grad(c,0,755,2400,595,'9f5940','e9b178')
    floor_lines(c,755,1350,'643e38',rows=range(790,1350,76),w=4,a=.46)
    flat(c,[(1094,755),(1306,755),(1514,1350),(886,1350)],'9f4244')
    for d in (-1,1):
        line(c,[(1200+d*92,755),(1200+d*285,1350)],gold,7)
        for j in range(3):
            x=1200+d*(669+j*241)
            box(c,x-105,181,211,532,'783d3a',8,6)
            box(c,x-83,204,166,467,'b27156',8,3)
            box(c,x-53,225,106,161,'643540',48,5)
            box(c,x-39,239,78,128,'ffdc87',35,3)
            halo(c,x,306,238,269,'ffbd58',.66)
            line(c,[(x,382),(x,409)],gold,11)
        for j in range(11):
            x=1200+d*(552+j*65)
            box(c,x,647,65,143,'834738',3,4)
        line(c,[(1200+d*558,642),(1200+d*1205,642)],'582d30',18)
    for j in range(5):
        x=240+480*j
        flat(c,[(x-96,0),(x+96,0),(1200+.75*(x-1200)+48,132),(1200+.75*(x-1200)-48,132)],'392433')
    for y in (119,142):line(c,[(0,y),(2400,y)],'9c5a3d' if y==119 else 'f2b86d',24)
    # Backstage curtains and the mayor's low dais.
    box(c,626,137,1148,608,'4b2635',9,7)
    for i in range(17):
        x=647+i*65
        grad(c,x,163,66,563,'793044','ae4550',True)
    for d in (-1,1):
        x=1200+d*477
        for j in range(4):box(c,x+46*j-96,113,66,609,'9f3543' if j%2 else 'c84c48',31,4)
        box(c,x-94,483,207,34,'e5a249',10)
        plant(c,x,721,.79)
    for i in range(3):
        oval(c,840+i*360,144,214,89,'ad3e43',5)
        line(c,[(840+i*360+201*cos(a*pi/32),144+77*sin(a*pi/32)) for a in range(33)],gold,8)
    box(c,612,711,1176,96,'733934',7,6)
    for i in range(13):box(c,642+87*i,733,71,60,'9a5240',6,3)
    box(c,586,706,1228,27,'d89056',8,4)
    for j in range(3):
        box(c,985-24*j,731+33*j,430+j*48,36,'965239',5,4)
        rect(c,988-24*j,734+33*j,424+j*48,7,'ffc67a')
    for x in (990,1410):
        line(c,[(x,0),(x,91)],ink,12)
        box(c,x-42,64,84,73,ink,12)
        oval(c,x,135,41,10,cream,3)
        flat(c,[(x-33,137),(x+33,137),(1452,707),(929,707)],cream,.12)
        halo(c,x,135,204,177,gold,.69)
    halo(c,1200,716,335,50,gold,.58)
def hall(c,n,v,t,o):
    # Door hinges on its left jamb.
    u=sat(o.get('door',float(v=='open')))
    box(c,322,432,293,373,'572b32',6,6)
    grad(c,343,452,252,339,'ffce79','fff0b9')
    if u:flat(c,[(344,791),(595,791),(1148,1276),(664,1276)],cream,.32*u)
    c.save();c.translate(343,451)
    c.transform(cairo.Matrix(cos(1.49*u),.12*sin(u*1.49),0,1,0,0))
    box(c,0,0,252,340,'38706a',4,4)
    for j in range(2):box(c,21,21+152*j,210,128,'2d5d56',5,3)
    dot(c,219,173,13,gold);c.restore()
    wall_frame(c,1851,455,262,155,'landscape',5)
def chair(c,x,y,h,d):
    m=ppm(y);top=y-m*h
    shadow(c,x,y,.38*m)
    for j in (-1,1):box(c,x+j*m*.195-.03*m,top,.06*m,m*h,'572f2d',3,3)
    box(c,x-.27*m,top-.51*m,.54*m,.58*m,'6d3431',.08*m,4)
    box(c,x-.23*m,top-.46*m,.46*m,.39*m,'b46b4b',.065*m,3)
    box(c,x-.30*m,top,.60*m,.092*m,'cd8356',.03*m,4)
def audience(s,t,o):
    from sc_people import TOWN
    skip=o.get('empty',('r3L0',))
    for i,(k,(x,y,h)) in enumerate(chairs['sc_hall'].items()):
        def paint(c,x=x,y=y,h=h,k=k,i=i):
            d=1 if x<1200 else -1
            chair(c,x,y,h,d)
            if not o.get('crowd',True) or k in skip:return
            lean=sat(o.get('lean',0)*2.2-x/2100)
            down=sat(o.get('shoes',0)*1.85-.79*(i%7)/6)
            who=TOWN[(i*11+4)%40]
            seat=A.on_seat(SL,'sc_hall',k,who,d)
            H=K.height(who,seat['scale'])
            lift=y-seat['seat'][1]-M.seat_top(who)*H
            if lift>=.09*H:
                box(c,x+d*.20*H-.116*H,y-lift,.232*H,lift,'744335',5,3)
            M.draw(c,'sit',who,x,y,t+.19*i,**seat,
                   over=dict(lean=d*(.06-.29*lean+.24*down),face_roll=d*down*.21,
                   look=(.53*d*(1-down),-.2+down*1.2),emo='shame' if down>.42 else 'surprise' if lean>.32 else 'neutral'))
        s.put(y,paint)
def reeds(c,x,y,k,n):
    c.save();c.translate(x,y);c.scale(k,k)
    for j in range(11):
        a=(j-5)*18;b=110+72*sin(j*31.7)
        col=('204449','356258','284849')[j%3] if n else ('54824d','90ad4c','467755')[j%3]
        flat(c,[(a*.4-8,0),(a*.8,-b*.66),(a*1.41,-b),(a*.4+16,0)],col)
        if j%3==0:
            line(c,[(a*.4,0),(a,-b-37)],col,5)
            line(c,[(a,-b-12),(a*1.06,-b-59)],'814632',13)
    c.restore()
def lake(c,n,v,t,o):
    grad(c,0,508,2400,842,'dc8eac' if n else 'ffd6cb','5f3b68' if n else 'e66f94')
    flat(c,[(0,475),(615,495),(824,530),(679,545),(0,552)],'344857' if n else '73905b')
    line(c,[(0,554),(677,549),(815,534)],cream,6,.67)
    for i in range(8):house(c,i*96,519,80,n,i%3==0,i)
    tower(c,315,517,.21,(3,0) if n else (5,30))
    halo(c,578,566,254,158,cream,.5)
    for i in range(21):
        x=576+45*sin(i*7+t);w=32+84*(.5+.5*sin(i*9))
        line(c,[(x-w,531+14*i),(x+w,531+14*i)],cream,6,.65)
    ripples(c,1200,717,1200,194,t,n)
    # Salt crust and ochre verge curve towards the pump.
    flat(c,[(0,953),(632,900),(1106,827),(1261,778),(1573,713),(1883,659),(2400,655),(2400,1350),(0,1350)],'46645a' if n else '7e9956')
    line(c,[(0,932),(590,894),(1125,822),(1257,771),(1570,705)],'f8dfcf',19,.84)
    for j in range(26):
        x=1392+42*j;y=693+38*sin(j*.2)
        dot(c,x,y,114+51*cos(j*13),'1f4143' if n else '5c8643')
    # Industrial shed, vent slats, exhaust, glazed door, lamp, downspout.
    shadow(c,1929,800,447)
    pipe(c,[(2087,453),(2240,453),(2240,154)],49)
    box(c,2188,128,102,38,'784b41',8)
    box(c,1530,363,732,399,'4c6968' if n else 'bfa588',4,7)
    for x in range(1540,2256,36):rect(c,x,367,8,391,ink,.24)
    rect(c,2075,369,176,387,ink,.25)
    poly(c,[(1454,377),(1704,201),(2079,201),(2330,377)],'783e40' if n else 'b8503d',8)
    for i in range(12):
        line(c,[(1711+33*i,207),(1476+i*75,374)],'ffb578',6,.29)
    box(c,1458,365,867,34,'3d494b',7)
    box(c,1754,257,273,83,ink)
    for y in range(270,336,17):rect(c,1770,y,242,7,'83968e')
    box(c,1831,434,214,326,'3c3033',4,6)
    box(c,1845,450,187,310,'235f54',3,4)
    box(c,1865,480,148,101,gold,6,5)
    for x in (1911,1961):rect(c,x,478,8,105,ink)
    dot(c,1993,633,13,gold)
    box(c,1572,455,205,214,ink,4,7)
    for i in range(3):
        for j in range(2):rect(c,1582+65*i,467+j*97,55,88,'f6b461' if n else 'b9e1db')
    halo(c,1672,556,204,178,gold,.35)
    pipe(c,[(2206,391),(2206,735),(2300,778)],31)
    dot(c,2085,489,33,cream);halo(c,2085,489,203,220,gold,.74)
    poly(c,[(2033,481),(2063,449),(2106,449),(2137,481)],ink)
    flat(c,[(1769,774),(2093,774),(2400,1029),(2400,1350),(0,1350),(0,1010),(1067,935)],
         '74606a' if n else 'd9a77c')
    for j in range(4):
        x=1780-29*j;y=753+39*j
        box(c,x,y,313+58*j,46,'796366',3,4);rect(c,x,y,312+58*j,11,'dec19a')
    for d in (-1,1):
        a=1938+149*d;b=1938+243*d
        line(c,[(a,751),(a,614),(b,757),(b,912)],ink,16)
        line(c,[(a,608),(b,751)],'c79a6b',6)
    halo(c,1988,914,399,163,gold,.31)
    for i in range(48):
        x=i*319%2400;y=1071+i*171%285
        oval(c,x,y,11+i%5*7,4+i%4,'f4c997',0,.38,False)
    for x,y in ((127,992),(1075,913),(1261,889),(2298,924)):
        reeds(c,x,y,.81,n)
    for x,y in ((70,1334),(2268,1327)):
        for j in range(6):
            a=x+46*j-74;b=y-32*sin(j)
            oval(c,a,b,51,26,'433e52' if n else 'b77a56',3)
            oval(c,a-8,b-13,37,12,'756172' if n else 'efb480',0,1,False)
        reeds(c,x,y,1.35,n)
    for j in range(8):
        x=1380+53*j;y=923-14*j
        oval(c,x,y,43,18,'514354' if n else 'b47c5c',3)
        oval(c,x-9,y-8,35,10,'957e83' if n else 'ffd6a8',0,1,False)
    if v=='ledge' or o.get('ledge'):
        for i in range(5):
            x=461+i*289
            box(c,x,964,287,112,'967981' if n else 'ba8460',8)
            box(c,x-5,942,297,40,'dec4b3' if n else 'ffe0bc',8)
        line(c,[(469,950),(1888,950)],cream,6)
    if o.get('torch'):
        x=860+305*sin(t);halo(c,x,799,198,58,cream,.85)
        for j in range(5):line(c,[(x-70+j*24,782+j*10),(x+90-j*16,782+j*10)],cream,5,.7)

cases={
'square':[(':night+market',{}),(':night+stopped',{}),(':night+empty',dict(clock=(3,19))),(':night+sinking',dict(sink=.48)),(':night+sinking',dict(sink=.91)),(':night+dust',dict(rings=.57))],
'hill':[(':night+lights',{}),(':night',dict(sink=.42)),(':night',dict(sink=.88,rings=.68)),(':night+dust',{}),('+lake',dict(crowd=False)),('',dict(crowd=False))],
'pump':[(':night',{}),(':night',dict(running=1)),(':night',dict(water=.5)),(':night',dict(water=1))],
'cut':[('',{}),(':night',dict(water=.4,thin=.3)),(':night',dict(water=.9,thin=.83,wave=.38)),(':night',dict(water=1,thin=1,wave=.93))],
'hall':[('',dict(door=1)),('',dict(lean=.45)),('',dict(lean=1)),('',dict(shoes=1))],
'lake':[('',{}),(':night',{}),('+ledge',{}),(':night',dict(torch=True))]}
def sheet(name):
    from PIL import Image
    from pathlib import Path
    from types import SimpleNamespace
    import sc_people as P
    out=Image.new('RGB',(1600,450*(len(cases[name])//2)))
    for i,(suffix,opts) in enumerate(cases[name]):
        key='sc_'+name+suffix
        im=bake(key).convert('RGB')
        surf=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,1350)
        surf.get_data()[:]=im.tobytes('raw','BGRX');surf.mark_dirty()
        c=cairo.Context(surf);scene=Scene(c,SimpleNamespace(stage=key,duration=1),.43,.43,{})
        live(scene,**opts)
        pair={'cut':[(774,451),(1640,451)],'pump':[(815,1220),(1500,1210)],'hall':[(1120,1095),(1360,920)]}.get(name,[(952,1120),(1448,1120)])
        for j,(x,y) in enumerate(pair):
            def actor(c,j=j,x=x,y=y):
                if name=='lake' and suffix=='+ledge':
                    who='JUNO' if j else 'BEN'
                    M.draw(c,'sofa',who,t=.12,**A.on_seat(SL,key,'ledgeR' if j else 'ledgeL',who,1-2*j),over={'emo':'laugh'})
                    return
                k=scale(y) if name!='cut' else .34
                shadow(c,x,y,k*110)
                P.person(c,'JUNO' if j else ('MOM' if name=='cut' else 'BEN'),x,y,.36,1-2*j,k,'talk' if j else 'idle',reach={'r':(.16,-.55),'l':(-.17,-.42)})
            scene.put(y,actor)
        scene.flush()
        surf.flush()
        im=Image.frombytes('RGB',(2400,1350),bytes(surf.get_data()),'raw','BGRX')
        out.paste(im.resize((800,450),Image.Resampling.LANCZOS),(800*(i%2),450*(i//2)))
    out.save(Path(__file__).parent/'assets'/('placesC_'+name+'.jpg'),quality=93)
if __name__=='__main__':
    import sys
    sheet(sys.argv[1])
