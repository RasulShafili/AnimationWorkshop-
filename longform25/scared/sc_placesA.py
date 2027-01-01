"""Whitepan. Import to register, queue live(scene, **options) once per frame."""
from math import sin,cos,pi
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
import la_props as props
from la_core import rect,box,line,oval,poly,grad,halo,label
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
cam=R.Cam(470,2.5,1200)
sets,views={},{}
KNOCK=(1440,790)
COLORS=['a34c68','548849','cf6c30','975395','397869','bb7634','ce393b','85713e','bd5578','558f45','984835','218276','e8ae26']
# Ten plots. Door 12 is left of centre on the opening plate.
HOUSES=(12,8,9,1,2,3,4,5,6,7)
NEW_HOUSES=(7,*HOUSES[1:-1],12)
def door_x(n,scroll=0,new=False):
    return 850+540*(NEW_HOUSES if new else HOUSES).index(n)-scroll
def register(name,points,frames,seats=None):
    key='sc_'+name
    p=dict(center=(1200,1095),hero=(910,1095),left=(910,1095),right=(1490,1095))
    p.update(points)
    f=dict(wide=(1200,675,2400),medium=(1200,835,1460),close=(910,795,760),
           low=(1200,1030,1120),high=(1200,675,2280))
    f.update(frames)
    views[key]=f
    R.register(key,cam,{k:cam.world(*v) for k,v in p.items()},
        [[cam.world(x,y) for x,y in ((0,960),(2400,960),(2400,1350),(0,1350))]],[],
        {k:(*cam.world(x,y),'front',h) for k,(x,y,h) in (seats or {}).items()},
        framings=f,z_main=cam.yz(1095))
    R.ENGINE_SETS.add(key)
    R.MODULE[key]=__file__
    @S.stage(key,native=True,info='Whitepan '+name)
    def draw(L,o):
        base(L.ctx['mid'],name,state(o['tod'],o['variant']))
    sets[key]=draw
for name in ('street','newtown'):
    register(name,dict(step=(850,960),window=(690,966),road=(1220,1160),lake=(340,975)),
             dict(house=(850,620,1900),close=(850,758,820),low=(850,814,1730)))
register('door',dict(knock=(1280,1095),inside=(1550,1095),step=(1140,1095)),
         dict(close=(1410,765,540),medium=(1310,815,1100),handle=(1420,853,380)))
register('living',dict(hide=(1040,1000),dog=(690,1000),door=(1880,980)),
         dict(close=(1030,795,900),side=(1350,823,1680),entry=(1860,694,1080)),dict(sofa_l=(820,1140,.44),sofa_r=(1190,1140,.44)))
register('hole',dict(lip=(1210,1030),fence=(540,990),plate=(1670,1020)),
         dict(high=(1200,750,2070),close=(1660,953,740)))
def state(t,v):
    return 'dawn' if t=='sunrise' else v if v in SKY else t if t in SKY else 'day'
SKY=dict(day=('58bddb','fff6dd','f89eac','fff9ed','e9dacd'),night=('09213c','368b93','b05683','81acb6','375569'),
         dusk=('605087','ffb485','df748e','ffd2b9','a27e88'),dawn=('9dbbdb','ffe7d5','ffaabc','fff6ef','e0d8dd'))
ink='20354a'
gold='ffcb61'
def dot(c,x,y,r,col,a=1):
    oval(c,x,y,r,r,col,0,a,False)
def fill(c,p,col,a=1):
    poly(c,p,col,0,a,False)
def clamp(x):return min(1,max(0,x))
def base(c,name,tod):
    top,sky,pink,white,road=SKY[tod]
    grad(c,0,0,2400,690,top,sky)
    for i in range(62):
        if tod=='night':dot(c,(i*751)%2400,(i*i*41)%430,1+i%3,'fffcea',.7)
    x,y={'day':(782,124),'dawn':(435,409),'dusk':(264,455),'night':(283,222)}[tod]
    if tod=='night':
        halo(c,x,y,294,294,'9ee8ff',.36)
        dot(c,x,y,69,'ebfbff')
        for dx,dy,r in ((-36,-16,14),(-5,31,18),(17,-38,9),(38,-24,6)):
            dot(c,x+dx,y+dy,r,'c1e0ee',.72)
    else:
        halo(c,x,y,511,497,'ffd477',.63)
        dot(c,x,y,80 if tod=='day' else 102,'fff7bf')
        for j in range(8):
            a=j*pi/4
            line(c,[(x+110*cos(a),y+110*sin(a)),(x+138*cos(a),y+138*sin(a))],'fff3b6',8,.6)
    for i,col in enumerate((sky,top,ink)):
        y=488+i*41
        fill(c,[(0,640)]+[(x,y+45*sin(x/170+i)+30*cos(x/83)) for x in range(0,2501,60)]+[(2500,640)],col,.32)
    grad(c,0,615,2400,305,pink,sky)
    for i in range(85):
        x,y=i*331%2400,625+i*57%260
        line(c,[(x,y),(x+23+i%84,y)],'fff2cf',3,.36)
    grad(c,0,900,2400,450,road,top if tod=='night' else white)
def live(s,t=None,**o):
    s=getattr(s,'s',s)
    key,tod,v=SL.parse(s.stage)[:3]
    if key not in sets:return
    tod=state(tod,v)
    name=key[3:]
    t=s.u if t is None else t
    def put(z,fn):
        def draw(c):
            c.save()
            if name not in ('street','newtown') and z>=1000:
                c.translate(o.get('drift',0),0)
            fn(c)
            c.restore()
        s.put(z,draw)
    if name=='street' and getattr(s,'shot',None) and s.shot.line['id']=='c03_n11' and set(o.get('holes',()))=={8,9}:
        # This tracking shot reserves two extra widths for the fenced lots.
        # Its own projecting shop sign is centred at x=2470.
        o.update(long_walk=True,holes=(-1,-2))
    if name in ('street','newtown'):street(put,tod,t,o,name=='newtown')
    elif name=='door':
        put(10,lambda c:porch(c,tod,t,o))
        put(1009,porch_bike)
        put(1124,urn)
    elif name=='living':living(put,tod,t,o)
    else:
        put(10,lambda c:pit(c,tod,t,o))
        put(1225,lambda c:curb(c,SKY[tod][3]))

def brass(c,x,y,n,w):
    box(c,x-w*.5,y-w*.32,w,w*.64,'694731',w*.12,3)
    box(c,x-w*.48,y-w*.34,w*.96,w*.59,gold,w*.1,2)
    line(c,[(x-w*.36,y-w*.28),(x+w*.36,y-w*.28)],'fff5ab',w*.04)
    fill(c,[(x-.38*w,y+.20*w),(x-.15*w,y-.27*w),(x+.06*w,y-.27*w),(x-.17*w,y+.20*w)],'fff9bd',.37)
    for d in (-1,1):dot(c,x+d*w*.4,y,max(1.6,w*.022),'805336')
    label(c,str(n),x,y+w*.125,w*(.46 if len(str(n))==1 else .41 if len(str(n))==2 else .31),'593320')
def eyes(c,x,y):
    for d in (-1,1):
        oval(c,x+d*15,y,13,17,'fffbee',2)
        dot(c,x+d*15-3,y+3,7,ink)
        dot(c,x+d*15,y,2,'ffffff')
def panel(c,x,y,w,h,col,n,a,peek=False,handle=0):
    c.save()
    c.translate(x+w,y)
    c.transform(cairo.Matrix(max(.025,cos(a*pi*.49)),0,0,1,0,0))
    c.translate(-w,0)
    box(c,0,0,w,h,col,3,5)
    for u,v in ((.06,.39),(.59,.35)):
        box(c,w*.11,h*u,w*.78,h*v,col,6,4)
        line(c,[(w*.12,h*(u+v)),(w*.87,h*(u+v)),(w*.87,h*u)],'fff1d8',5,.4)
        line(c,[(w*.14,h*(u+v)-7),(w*.14,h*u+7),(w*.84,h*u+7)],ink,6,.28)
    if n is not False:brass(c,w*.5,h*.222,n,w*.47)
    box(c,w*.29,h*.485,w*.45,h*.06,ink,5,3)
    if peek:
        c.save()
        c.translate(w*.515,h*.513)
        c.scale(w/162,h/620)
        eyes(c,0,0)
        c.restore()
    box(c,w*.27,h*.478,w*.49,h*(.016 if peek else .054),gold,4,2)
    dot(c,w*.105,h*.534,w*.065,'6d4528')
    dot(c,w*.105,h*.53,w*.054,gold)
    line(c,[(w*.105,h*.53),(w*.25,h*(.53+.045*handle))],gold,w*.045)
    dot(c,w*.09,h*.52,w*.016,'fff7d4')
    c.restore()
def beam(c,x,y,w,a):
    if a<=0:return
    fill(c,[(x,y),(x+w*a,y),(x+w*a-160,y+430),(x-765,y+430)],'ffcd72',.48*a)
    halo(c,x,y-100,482,489,'ffb342',.58*a)
def bike(c,x,y,m,d=1):
    c.save()
    c.translate(x,y)
    k=m/props.pz(6)
    c.scale(k,k)
    bx,by=props.pt(0,0,6)
    c.translate(-bx,-by)
    props.bicycle(c,0,6,'ed684a',d)
    c.restore()
def porch(c,tod,t,o):
    n=int(o.get('number',7))
    col=o.get('color') or ('e8ae26' if o.get('last') else COLORS[(n-1)%13])
    a=clamp(o.get('open',0))
    light=o.get('light',a)
    white=SKY[tod][3]
    # Receding plaster return wall and angled entrance.
    fill(c,[(530,0),(2400,0),(2400,1140),(530,950)],white)
    fill(c,[(530,0),(1030,0),(1030,1000),(530,950)],ink,.34)
    for y in range(80,955,94):
        line(c,[(530,y),(2400,y+(y-470)*.2)],ink,4,.14)
    fill(c,[(530,0),(2400,0),(2400,740),(1856,585),(1340,357),(530,374)],ink,.16)
    fill(c,[(530,950),(1030,1000),(779,1360),(0,1360),(0,1280)],ink,.19)
    box(c,639,490,288,316,ink,6,6)
    window(c,783,650,1.85,o.get('curtains',.17),0,o.get('window_eyes',o.get('eyes',False)))
    box(c,598,803,369,26,white)
    c.save()
    c.translate(1380,1095)
    c.transform(cairo.Matrix(1,.11,0,1,0,0))
    box(c,-58,-613,429,627,ink,4,5)
    box(c,-48,-603,411,617,white,4,4)
    box(c,-15,-567,344,572,ink,3,5)
    grad(c,0,-550,314,550,'ffe8aa','ffc471')
    for x in (38,246):rect(c,x,-550,12,475,'af583b',.42)
    box(c,88,-478,136,140,'9e583e')
    box(c,100,-466,112,116,'fff2b8')
    rect(c,0,-88,314,88,'ac5937')
    rect(c,0,-98,314,12,'fff1b0')
    c.rectangle(-3,-554,320,558)
    c.clip()
    panel(c,0,-550,314,550,col,n,a,o.get('eyes'),o.get('handle',0))
    if tod in ('night','dusk'):
        halo(c,57,-440,307,485,'ffb44e',.34)
        rect(c,0,-550,6,550,'ffcf75',.85)
    rect(c,0,-6,314,7,'fff8ab',light)
    c.restore()
    fill(c,[(1130,1101),(1800,1175),(1570,1280),(737,1178)],'593946')
    line(c,[(1090,1121),(1700,1190),(1560,1255),(855,1175),(1090,1121)],'e9a65d',7)
    # Shallow portico with a striped cornice and a planted urn.
    fill(c,[(530,235),(2400,160),(2400,303),(530,315)],ink,.18)
    for y,h,color in ((125,78,ink),(202,25,white),(227,14,ink)):
        fill(c,[(505,y),(2400,y-87),(2400,y-87+h),(505,y+h)],color)
    for x in (541,2210):
        y=952+(x-530)*.1
        box(c,x-29,239,66,y-239,white,4,4)
        rect(c,x-29,242,20,y-245,ink,.25)
        for z in (239,y-105,y-37):box(c,x-44,z,96,25,white,3)
    for x in (1150,1920):
        lantern(c,x,489,1.2,tod in ('night','dusk'))
    box(c,1070,735,134,143,'833e39',11,5)
    box(c,1062,720,150,52,'d66b4e',11,4)
    box(c,1083,737,109,13,ink,3)
    box(c,1104,789,70,24,'ffdd94',5)
    dot(c,1138,846,10,gold)
    beam(c,1380,1095,314,max(a,.25*light))
    if light:halo(c,1525,1110,280,65,gold,light*.72)
    rings(c,*KNOCK,t,o.get('knocks',()))
def rings(c,x,y,t,knocks):
    for start in knocks:
        u=(t-start)/.39
        if not 0<=u<1:continue
        r=24+98*u**.67
        c.save()
        c.translate(x,y)
        c.scale(.62,1)
        c.arc(0,0,r,0,pi*2)
        c.set_source_rgba(1,1,.97,1-u)
        c.set_line_width(10-8*u)
        c.stroke()
        for i in range(37):
            k=r*(.87+.39*sin(i*71))
            dot(c,k*cos(i*7),k*sin(i*7)+21*u*u,2+i%5,'fffef1',1-u)
        c.restore()
def lantern(c,x,y,k,on):
    c.save()
    c.translate(x,y)
    c.scale(k,k)
    box(c,-17,-68,34,152,ink,7)
    fill(c,[(-50,-54),(0,-94),(50,-54)],ink)
    poly(c,[(-43,-54),(43,-54),(31,41),(-31,41)],'ffdb81' if on else 'b6ced0',6)
    for d in (-1,1):line(c,[(d*24,-52),(d*17,40)],ink,4)
    box(c,-38,39,76,10,ink)
    dot(c,0,-93,9,ink)
    if on:
        halo(c,0,0,212,226,'ffb22e',.62)
        oval(c,0,-5,13,34,'fffad0',0,1,False)
    c.restore()
def window(c,x,y,k,close,light,peek):
    c.save()
    c.translate(x,y)
    c.scale(k,k)
    box(c,-75,-90,150,180,'fbe6d1',4,4)
    box(c,-66,-82,132,163,'183046',2,4)
    rect(c,-64,-80,128,158,'ffcd62',light)
    if peek:
        oval(c,0,17,43,49,ink,0,1,False)
        eyes(c,0,11)
    for d in (-1,1):
        c.save()
        c.scale(d,1)
        gap=46*(1-close)
        fill(c,[(64,-80),(gap*.49,-80),(gap,16),(gap*.45,78),(64,78)],'ea9472' if light>.4 else 'b57e95')
        line(c,[(gap*.49+6,-78),(gap+6,16),(gap*.45+6,76)],'ffe6d7',4,.65)
        c.restore()
    line(c,[(-65,-33),(65,-33)],'f2e6d7',6)
    box(c,-84,81,168,13,'f9ece1',3,3)
    if light:halo(c,0,0,172,195,'ffb532',.48*light)
    c.restore()
def pit(c,tod,t,o):
    dark=tod in ('dusk','night')
    wall=SKY[tod][3]
    road=SKY[tod][4]
    grad(c,0,547,2400,803,wall,road)
    for j in range(68):
        x,y=j*379%2400,575+j*73%772
        line(c,[(x,y),(x+25+j%9*6,y)],ink,4,.19)
    for x,n in ((90,9),(2320,6)):
        c.save()
        c.translate(x,600)
        c.scale(.59,.59)
        house(c,n,tod,t,{},0)
        c.restore()
    for i in range(43):
        x=220+47*i
        dot(c,x,532,38+i%5*7,'294956' if dark else '679764')
        dot(c,x-19,543,29+i%5*5,'3b625e' if dark else '8fb053')
    if o.get('fence',True):
        fence(c,345,2055,581,114)
        for x in (315,2085):
            box(c,x-9,288,18,306,ink)
            lantern(c,x,291,.68,dark)
            halo(c,x,598,160,66,gold,.37 if dark else .08)
    crater(c,1200,800,760,195,t)
    for i in range(51):
        ang=i*2.4
        x=1200+(789+i%6*11)*cos(ang)
        y=800+(215+i%5*9)*sin(ang)
        dot(c,x,y,3+i%6,'fff9ef',.83)
    oval(c,1670,1025,69,11,ink,0,.32,False)
    if o.get('number') is not False:brass(c,1670,994,o.get('number',7),101)
    dust(c,1200,925,o.get('dust',0),t,716)
def crater(c,x,y,w,h,t):
    oval(c,x,y,w+14,h+10,'fff5df',3)
    oval(c,x,y,w,h,'25304a',0,1,False)
    c.save()
    c.translate(x,y)
    c.scale(w,h)
    c.arc(0,0,1,0,pi*2)
    c.clip()
    grad(c,-1,-1,2,2,'735875','141b36')
    for j in range(4):
        c.arc(0,.23*j+.15,1,pi,pi*2)
        c.set_source_rgba(.96,.74,.74,.15)
        c.set_line_width(.019)
        c.stroke()
    for j in range(29):
        v=sin(j*2.7)
        line(c,[(v,-1),(v*.81,.53)],'161a32',.028,.19)
    oval(c,0,.79,.87,.42,'d06b93',0,1,False)
    for i in range(14):
        u=.49+.09*(i%6)
        v=.5*sin(i*9)+.02*sin(t*2+i)
        line(c,[(v,u),(v+.09,u)],'ffb2ab',.014)
    c.restore()
def fence(c,x,end,y,h):
    count=max(2,round((end-x)/196))
    for i in range(count+1):
        a=x+(end-x)*i/count
        box(c,a-11,y-h,22,h,'9a5c41',4,3)
        dot(c,a,y-h,13,'f4cb83')
    for j in (.35,.81):
        box(c,x-20,y-h*j,end-x+40,21,'d78551',4,3)
        line(c,[(x-15,y-h*j+3),(end+15,y-h*j+3)],'ffe3ac',4)
def living(put,tod,t,o):
    dark=tod=='night'
    side=o.get('side')
    def room(c):
        grad(c,0,0,2400,960,'17253f' if dark else 'ac7d76','486478' if dark else SKY[tod][3])
        grad(c,0,960,2400,390,'493344' if dark else 'a46b52','201f38' if dark else 'e9a676')
        for j in range(0,2500,128):
            rect(c,j,0,39,740,'fffacd',.035)
            box(c,j,734,128,225,'293e56' if dark else 'b67861',4,2)
            line(c,[(j,960),(j+(j-1200)*.76,1350)],ink,4,.48)
        for y in (716,924):box(c,-5,y,2410,32,'583d49',4)
        for y in (993,1046,1129,1256):line(c,[(0,y),(2400,y)],ink,4,.38)
        oval(c,1140,1160,925,161,'773c53',5)
        oval(c,1140,1160,868,137,'c37b68',4)
        oval(c,1140,1160,824,116,'854359',4)
        # A collection of framed lake prints.
        for x,y,w in ((818,440,168),(1100,379,301),(1406,439,190)):
            box(c,x-w/2,y,w,175,'784745',6,5)
            box(c,x-w/2+11,y+11,w-22,153,'ffdbac',4,2)
            rect(c,x-w/2+23,y+23,w-46,129,'456578')
            dot(c,x+21,y+64,23,'ffcb7a')
            fill(c,[(x-w/2+23,y+121),(x-21,y+73),(x+w/2-23,y+121)],'859695')
            rect(c,x-w/2+23,y+120,w-46,32,'ce8282')
        box(c,1694,407,372,553,'6b4550',6,6)
        box(c,1710,432,340,530,ink)
        a=clamp(o.get('open',0))
        light=o.get('light',1)
        grad(c,1730,450,300,510,'203350','75999d')
        panel(c,1730,450,300,510,'85404a',o.get('number',7),a)
        rect(c,1730,950,300,9,'ffdf82',light)
        fill(c,[(1730,959),(2030,959),(1935,1015),(1498,1015)],gold,.16*light)
        halo(c,1880,963,300,80,gold,.56*light)
        rings(c,1790,667,t,o.get('knocks',()))
        window(c,425,592,2.9,o.get('curtains',.47),0,False)
        line(c,[(152,314),(699,314)],'724545',18)
        for x in (142,708):dot(c,x,314,19,gold)
        fill(c,[(220,826),(615,826),(1415,1350),(565,1350)],'a8ecff',.1)
        # Entry console and task lamp.
        for x in (2123,2330):box(c,x,790,23,177,'6d4544')
        box(c,2095,747,282,86,'935846')
        box(c,2080,724,314,31,'cf8a57')
        dot(c,2231,787,12,gold)
        box(c,2214,537,23,187,'6f4840')
        oval(c,2225,712,74,13,'995040')
        poly(c,[(2157,476),(2290,476),(2336,603),(2115,603)],'ffd991',4)
        halo(c,2224,561,281,348,'ffc25c',.56)
        for i in range(3):box(c,2101+i*6,705-19*i,90,18,('895053','dd9965','487359')[i])
        oval(c,253,1017,122,25,ink,0,.4,False)
        poly(c,[(136,967),(358,967),(384,1020),(112,1020)],'dc7752')
        oval(c,246,967,111,23,'f5ad74')
        oval(c,246,969,83,12,ink)
    put(10,room)
    def sofa(c):
        x,w=(1270,360) if side else (485,1040)
        oval(c,x+w/2,1136,w*.59,52,ink,0,.4,False)
        for a in (x+38,x+w-78):box(c,a,1070,42,70,'58323a')
        if side:
            box(c,x,900,w,190,'933c53',39,6)
            box(c,x,769,110,301,'a94a60',45,6)
            box(c,x+95,940,265,91,'da776c',32,5)
            box(c,x+42,897,316,193,'b75862',56,6)
            box(c,x+65,915,271,144,'994152',49,4)
            dot(c,x+202,983,12,'d07867')
        else:
            box(c,x,770,w,326,'8e4256',60,7)
            for j in range(3):
                a=x+38+323*j
                box(c,a,790,319,216,'b75663',46,5)
                line(c,[(a+31,821),(a+272,821)],'f7a183',5,.6)
                for dx in (98,216):dot(c,a+dx,898,11,'813950')
            box(c,x,1005,w,70,'d2706e',29,4)
            for a in (x,x+w-103):
                box(c,a,887,103,203,'a64856',36,4)
                dot(c,a+51,923,48,'cf6c69')
                dot(c,a+51,923,25,'913f57')
            if o.get('throw',True):
                box(c,x+680,763,175,221,'d29556',14,4)
                for j in range(6):line(c,[(x+697+j*27,774),(x+697+j*27,997)],'ffe8bd',6,.68)
    put(1100,sofa)

def val(o,key,n,default=0):
    v=o.get(key,default)
    return v.get(n,default) if isinstance(v,dict) else v
def dust(c,x,y,u,t,w):
    if not 0<u<1:return
    for i in range(19):
        dx=w*(i/9-1)
        a=sin(pi*u)**.55
        halo(c,x+dx,y-(33+44*sin(i*3+t*5))*u,33+i%4*14,32+i%5*12,'fffaed',.27*a)
        dot(c,x+dx,y-180*((u+i*.273)%1),1+i%4,'ffffff',a)
def house(c,n,tod,t,o,u):
    dark=tod=='night'
    wall=SKY[tod][3]
    roof=['733e55','465678','377172','ab5240','75517a'][n%5]
    top=-756 if n in (9,5) else -510-36*(n%3)
    a=val(o,'open',n)
    light=val(o,'lights',n,float(n==(7 if o.get('new') else 12) and dark))
    peek=val(o,'eyes',n)
    close=val(o,'curtains',n)
    c.save()
    c.translate(0,(1060 if n in (9,5) else 902)*u)
    c.rotate(-.115*sin(u*pi*.87))
    # Chimney and a brass swallow vane.
    box(c,80,top-224,68,192,wall,3,5)
    box(c,71,top-233,86,29,roof,3,4)
    if n==12:
        line(c,[(113,top-233),(113,top-324)],gold,7)
        dot(c,113,top-283,10,gold)
        poly(c,[(52,top-307),(100,top-327),(142,top-321),(176,top-347),(165,top-319),(184,top-301),(127,top-309),(91,top-300)],gold,3)
    box(c,-241,top,482,-top,wall,2,5)
    fill(c,[(-240,top),(-240,-5),(-205,-5),(-205,top+46),(239,top+78),(239,top)],ink,.21)
    for i in range(17):
        x=-220+i*73%401
        rect(c,x,top+98+i*79%365,30,10,ink,.09)
    box(c,-242,-31,484,31,'596070',3)
    peak=top-145-20*(n%4)
    ridge=(n%3-1)*58
    if n%2 or n==12:
        poly(c,[(-242,top),(ridge,peak),(242,top)],wall,4)
        line(c,[(-255,top),(ridge,peak-9),(255,top)],ink,37)
        line(c,[(-255,top-4),(ridge,peak-13),(255,top-4)],roof,26)
        line(c,[(-256,top-17),(ridge,peak-27),(255,top-17)],'ffe6cc',5)
        dot(c,ridge,top-61,40,ink)
        dot(c,ridge,top-61,32,'ffda7a' if light else '456078')
        line(c,[(ridge-29,top-61),(ridge+29,top-61)],wall,5)
    else:
        poly(c,[(-259,top),(-187,peak),(186,peak),(259,top)],roof,6)
        for j in range(1,5):
            line(c,[(-255+14*j,top+(peak-top)*j/5),(255-14*j,top+(peak-top)*j/5)],ink,5,.34)
        box(c,-254,top,508,18,'f6d9bd')
    # Eaves, downpipes, lintels and individually dressed attic vents.
    side=1 if n%3 else -1
    line(c,[(209*side,top+15),(228*side,top+49),(228*side,-59),(215*side,-45)],ink,13,.58)
    line(c,[(209*side,top+15),(228*side,top+49),(228*side,-59),(215*side,-45)],wall,6)
    if n%2==0 and n!=12:
        for dx in (-106,0,106) if n==8 else (-72,72):
            box(c,dx-30,top-95,60,90,wall,4)
            box(c,dx-21,top-83,42,74,'43516a',3)
            line(c,[(dx-21,top-54),(dx+21,top-54)],wall,5)
    if n in (1,4,7,9,13):
        for dx in (-160,160):
            for j in range(6):
                box(c,dx-69+j*23,-380,24,46,roof if j%2 else 'ffeace',9,2)
    for d in (-1,1):
        window(c,d*161,-276,.86,close,light if d<0 or 'lights' in o else 0,peek and not u)
        if n%2==0:
            for j in range(8):
                dot(c,d*161-49+j*14,-189-9*(j%3),12,'35665b')
                dot(c,d*161-49+j*14,-198-9*(j%3),6,'ff9979' if j%2 else 'ffe082')
            box(c,d*161-56,-188,112,30,'ab5a43',4)
    box(c,-93,-420,186,421,ink,5,5)
    grad(c,-82,-402,164,402,'fff7bf','ffac4e')
    if o.get('dim_hall') and light<1:rect(c,-82,-402,164,402,'252339',1-light)
    panel(c,-82,-402,164,402,'e8ae26' if n==7 and o.get('new') else COLORS[n-1],o.get('plate_number',n),a,o.get('mail_eyes') and not u,val(o,'handle',n))
    box(c,-109,-437,218,25,roof,6,4)
    if n in (9,5):
        for dx in (-116,116):
            window(c,dx,-591,1.04,close,light,peek and not u)
        if n==9:
            box(c,-217,-497,434,33,roof,5)
            for dx in range(-198,216,33):line(c,[(dx,-572),(dx,-497)],ink,8)
            box(c,-210,-579,420,14,'c98159',4)
        else:
            line(c,[(-216,-602),(0,-553),(216,-602)],ink,4)
            for j,col in enumerate(('e69571','fff3ca','c27784','efba46')):
                x=-146+j*96
                y=-553-abs(x)*.225
                c.save()
                c.translate(x,y)
                c.rotate(.05*sin(t*3+j))
                box(c,-35,-5,70,88,col,6,3)
                line(c,[(-34,65),(34,65)],'fffbd7',6,.62)
                for d in (-1,1):box(c,d*24,-11,8,22,'915843',2)
                c.restore()
    if n==8:
        for dx in (-165,165):
            box(c,dx-72,-363,144,297,'894e38',8,4)
            box(c,dx-64,-356,128,277,'4c3d48',4,2)
            for j in range(3):
                y=-114-j*77
                box(c,dx-64,y,128,14,'da965d',3)
                for d in (-1,1):
                    oval(c,dx+d*28,y-22,28,19,'eb993c',3)
                    for a in (-7,7):line(c,[(dx+d*28+a-3,y-33),(dx+d*28+a+2,y-21)],'ffe299',4)
            for j in range(6):
                box(c,dx-74+j*25,-397,26,74,'b8473d' if j%2 else 'ffde91',8,2)
        if not o.get('long_walk'):
            box(c,-141,-545,282,88,'643637',19)
            label(c,'BAKERY',0,-485,52,'ffedaf')
    if n in (1,6):
        x=168
        box(c,x-54,-134,108,123,'496653',9,5)
        box(c,x-66,-151,132,24,'658465',7,4)
        for d in (-1,1):
            dot(c,x+d*42,-12,13,ink)
            line(c,[(x+d*24,-103),(x+d*24,-43)],ink,5)
    if n in (9,4):
        bike(c,245 if n==9 else -240,8,153,-1 if n==4 else 1)
    if n==3:
        for dx in (-296,-131):box(c,dx,-109,15,116,ink)
        for y in (-148,-116,-77):box(c,-323,y,230,25,'b57046',5,4)
    if n in (7,12):
        for d in (-1,1):
            x=165*d
            for j in range(7):
                dx=x+36*cos(j*7)
                line(c,[(x,-34),(dx,-88-31*sin(j*5))],'43664b',9)
                dot(c,dx,-88-31*sin(j*5),13,'de7756' if j%2 else 'ffd36b')
            poly(c,[(x-41,-61),(x+41,-61),(x+29,-1),(x-29,-1)],'b35f40')
            box(c,x-47,-70,94,19,'e39764',5)
    c.restore()
def street(put,tod,t,o,new):
    scroll=o.get('scroll',0)
    dark=tod in ('night','dusk')
    holes=set(o.get('holes',()))
    plots=NEW_HOUSES if new else HOUSES
    if o.get('long_walk'):plots=(12,-1,-2,*HOUSES[1:])
    if 'street_plots' in o:plots=o['street_plots']
    if new:o=dict(o,new=True)
    road=({'night':'574d62','day':'eecb99','dawn':'f6d2a5','dusk':'ad7972'}[tod] if new else SKY[tod][4])
    def shore(c):
        c.translate(-.19*scroll,0)
        for j in range(15):
            x=490+j*233
            for i in range(5):
                y=870-67*cos(i+j)-i*22
                oval(c,x+33*i,y,50,915-y,'203e50' if dark else '7c9991',0,.87,False)
        if new:
            fill(c,[(0,880),(259,817),(542,866),(826,799),(3200,846),(3200,925),(0,925)],'605567')
            for j in range(28):
                x=j*121
                poly(c,[(x,909),(x+12,858),(x+70,831+j%4*11),(x+138,864),(x+162,909)],'84747a',2)
    put(5,shore)
    def row(c):
        c.translate(-scroll,0)
        for i,n in enumerate(plots):
            x=850+540*i
            if not -410<x-scroll<2810:continue
            drop=clamp(o.get('collapse',0)*12-i-1)
            u=max(drop,1 if n in holes else o.get('sink',0) if n==12 else 0)
            c.save()
            c.translate(x,960)
            if u:
                oval(c,0,-60,266,105,road,0,1,False)
                crater(c,0,-60,251,91,t)
                for j in range(11):
                    dx=-232+46*j
                    y=30-58*(dx/245)**2
                    fill(c,[(dx-15,y+5),(dx-9,y-7),(dx+17,y-4),(dx+10,y+7)],'ffefd9')
                    line(c,[(dx+10,y+6),(dx+18,y+1)],ink,2,.65)
            if u<1:
                c.save()
                if u:
                    c.move_to(-320,-1100)
                    c.line_to(320,-1100)
                    c.line_to(320,-54)
                    for j in range(25):
                        dx=252-j*21
                        c.line_to(dx,-60+88*max(0,1-(dx/252)**2)**.5)
                    c.close_path()
                    c.clip()
                house(c,n,tod,t,o,u)
                c.restore()
            if not u:
                box(c,-114,-6,228,18,'dfd1be',3)

            if n in holes or n in o.get('fences',()):fence(c,-228,228,36,134)
            dust(c,0,0,u,t,237)
            c.restore()
        for i in range(12):
            x=40+i*540
            if not -480<x-scroll<2790:continue
            u=clamp(o.get('collapse',0)*12-i)
            if u:
                fill(c,[(x,930),(x+540,930),(x+610,1520),(x-45,1520)],ink)
                if u==1:continue
            c.save()
            c.translate(x,560*u)
            c.rotate(.12*u)
            fill(c,[(0,991),(539,991),(610,1520),(-45,1520)],road)
            box(c,0,986,539,34,'bfbec0',3,3)
            for j in range(6):
                line(c,[(j*94,986),(j*94,1018)],ink,3,.5)
            for j in range(19):
                a,b=j*179%505,1040+j*83%295
                line(c,[(a,b),(a+22+j%7*5,b)],ink,3,.19)
            if new:
                for j in range(4):
                    y=1030+92*j
                    line(c,[(0,y),(270,y+9),(540,y)],ink,4,.25)
                    line(c,[(124*j,y),(124*j-41,y+87)],ink,4,.25)
            if i%2==1:
                fill(c,[(-16,970),(17,970),(320,1320),(238,1320)],ink,.19)
                oval(c,0,978,88,13,ink,0,.35,False)
                box(c,-10,366,20,604,ink)
                box(c,-25,868,50,108,ink)
                box(c,-41,964,82,16,ink)
                for z in (875,903,943):box(c,-29,z,58,7,'957657',3)
                lantern(c,0,365,1,dark)
                if dark:
                    fill(c,[(-28,402),(28,402),(246,1033),(-232,1033)],gold,.08)
                    halo(c,0,1020,338,116,gold,.49)
            c.restore()
            dust(c,x+260,1000,u,t,250)
        for i,n in enumerate(plots):
            if n in holes or (n==12 and o.get('sink')) or o.get('collapse',0)*12>i+1:continue
            beam(c,850+540*i-82,960,164,val(o,'open',n))
        if new:
            # Sunlit stone parapet beside the lookout.
            for j in range(5):
                box(c,j*109-8,812,109,111,'82737c',9,4)
                box(c,j*109-8,805,109,25,'d8b894',5,3)
            halo(c,485,551,936,943,'ffb24c',.15 if dark else .32)
            for x in range(580,5900,1080):
                if x-scroll>2800 or x-scroll<-1300:continue
                for j in range(1,17):
                    a=x+(j-1)*67.5
                    b=289+98*sin(pi*(j-1)/16)
                    d=289+98*sin(pi*j/16)
                    line(c,[(a,b),(a+67.5,d)],ink,4)
                    if j in (1,16):continue
                    poly(c,[(a+12,b+3),(a+52,d+3),(a+30+7*sin(t*2+j),b+59)],
                         ('e68055','fadd87','bc5366','77ac91')[j%4],2)
    put(20,row)
    def near(c):
        c.translate(-scroll*1.23,0)
        for x in range(0,7200,1190):
            if -400<x-scroll*1.23<2800:
                if o.get('collapse',0) and x/1.23<o['collapse']*6480:continue
                fence(c,x-165,x+130,1410,200)
                for j in range(13):
                    dot(c,x+117+j*15,1350+20*cos(j*7),43+j%5*7,'173745' if dark else '366453')
                    dot(c,x+117+j*15,1330+23*cos(j*7),9,'529680' if dark else '91be52',.68)
    if o.get('front',True):put(1490,near)

def urn(c):
    oval(c,2050,1124,167,21,ink,0,.45,False)
    for i in range(19):
        dx=sin(i*7)*125
        line(c,[(2050,974),(2050+dx,891-65*cos(i*5))],'365a45',10)
        oval(c,2050+dx,891-65*cos(i*5),30,53,'44745b' if i%2 else '729959',2)
        if i%3==0:dot(c,2050+dx,845-65*cos(i*5),17,'ff9474')
    poly(c,[(1945,960),(2155,960),(2119,1120),(1981,1120)],'a45844',5)
    box(c,1934,938,232,43,'d97951',8,4)

def porch_bike(c):
    oval(c,479,1009,264,16,ink,0,.4,False)
    bike(c,489,1009,214,-1)

def curb(c,wall):
    for x in range(-238,2638,238):
        box(c,x,1225,237,38,wall,3,3)
        fill(c,[(x,1264),(x+236,1264),(x+236,1350),(x,1350)],ink,.21)
