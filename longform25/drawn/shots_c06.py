from math import sin,pi,cos
import cairo
from functools import lru_cache
import dr_kit as q
from dr_kit import Frame,rect,oval,line,poly,ramp
from dr_town import label,box
CUTS=[]
def seq(lid,cues,*views):
    beats=[]
    for key,v in views:
        n=1+sum(len(b) for _,b,_ in CUTS)+len(beats)
        name=f'{chapter}_{n}'
        globals()[name]=lambda s,i=n:scene(s,i)
        beats.append(q.reprise(key,name) if not v else q.cut(key,name,v,dlg=lid[0]!='n' and lid!='r1'))
    CUTS.append((chapter+'_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues.split('|') if cues else [])]))


chapter='c06'
S,H,C,N,W='dr_studio:day dr_harbour:day dr_cafe:dusk dr_harbour:night dr_harbour:storm'.split()
seq('n1','',(S,(1080,747,.96)))
seq('h1','',(S,(1450,777,1.46)))
seq('r1','and i',(S,(1371,786,3.98)),(S,(1140,738,2.62)))
seq('n2','she looks',(S,None),(S,(1140,765,2.68)))
seq('t1','',(S,(991,688,4.49)))
seq('n3','he waves',(S,None),(S,(1000,832,1.6)))
seq('b1','',(S,(966,760,1.52)))
seq('r2','',(S,(1260,818,2.61)))
seq('n4','and you|harder and',(S,None),(S,(733,802,2.68)),(S,None))
seq('n5','',(S,(735,791,2.8)))
seq('n6','it eats|then it|and into',(S,None),(S,(1000,811,1.69)),(S,(1390,640,1.02)),(H,(1020,638,1.34)))
seq('n7','you sit|in pencil',('dr_harbour:dusk',(900,688,1.22)),(C,'six'),(C,None))
seq('n8','',(C,(1545,796,2.92)))
seq('b2','',(C,(1330,774,1.68)))
seq('l1','',(C,(1230,760,2.13)))
seq('n9','so two|and something',(N,(1050,933,1.54)),(N,'wide'),(W,'high'))

@lru_cache(maxsize=1)
def print_plate():
    # A single flat, immobile print. Both halves share the exact same seam.
    page=cairo.ImageSurface(cairo.FORMAT_ARGB32,732,752)
    q.I.omar_two(cairo.Context(page),366,722,311,0,d=-1,vector=True)
    return page

def paper(c,t,u):
    q.T.PAGE(c,t,None,hand=False)
    plate=print_plate()
    for side in (-1,1):
        c.save()
        c.translate(960+side*247*u,889+62*u)
        c.rotate(side*.19*u)
        points=[(15*sin(j*23),-47*j) for j in range(17)]
        poly(c,points+[(side*366,-752),(side*366,0)],'fffdf4')
        c.move_to(*points[0])
        for pt in points[1:]+[(side*366,-752),(side*366,0)]:c.line_to(*pt)
        c.clip()
        c.set_source_surface(plate,-366,-752)
        c.paint_with_alpha(.21+.76*u)
        c.restore()

def scraps(c,y):
    for a in (-1,1):
        poly(c,[(986+24*a,y),(986+118*a,y-27),(986+127*a,y+4),(986+54*a,y+28)],'fffdf1')
        line(c,[(986+53*a,y),(986+83*a,y+6),(986+97*a,y-8)],'231925',5)

def guests(f,n):
    p=f.p
    f.on('HOST','point' if n==2 else 'idle','host',-1,emo='happy' if n<4 else 'shock')
    if n<10:
        greeting={'r':(.242,-.51-.09*sin(3*pi*p))} if n==0 else {}
        f.seat('BEN','left_guest',emo='smile' if n<4 else 'shock',over=dict(reach=greeting))
    else:
        reach={}
        if n in (13,15,17,18):
            a=sin(10*pi*p) if n==13 else 0
            reach={'r':(.201+.03*a,-.503+.028*a if n==13 else -.565)}
        f.on('BEN','angry_talk' if n==10 else 'idle',(694,1170),emo='angry' if n<17 else 'scared',
             over=dict(reach=reach,look=(.64,.76 if n in (13,15) else 0)))
    grip={'l':(-.186,-.317),'r':(.175,-.317)} if n<12 else {}
    if n==4:grip['l']=(-.186-.177*ramp(p,.1,.46),-.317-.115*ramp(p,.1,.46))
    f.seat('ROSIE','right_guest',d=1 if n<=2 else -1,emo='sad' if n<9 else 'scared' if n!=11 else 'angry',
           over=dict(reach=grip,mouth=dialogue(f,'ROSIE') if n in (3,4) else 0,
                     look=(.64 if n<3 else -.85,.55 if n==4 else -.24)))
    if n<9:f.seat('OMAR2','middle',vector=True,d=1,emo='smile',over=dict(look=(.8,.35 if n>=4 else 0)))
    elif n==9:
        def wave(c):
            u=ramp(p,.30,.78)
            if u<1:
                c.save()
                c.translate(991,1010)
                c.scale(1-.29*u,1-u)
                q.I.omar_two(c,0,0,324,f.t,'sofa',1,vector=True,seat=(0,0),over=dict(reach={'l':(-.258+.038*sin(9*pi*p),-.665)}))
                c.restore()
            if u>.48:scraps(c,893+123*u)
        f.put(1120,wave)
    else:f.put(1120,lambda c:scraps(c,1016))
    if n<12:
        def book(c):
            if n in (4,6):
                oval(c,1285,917,56,9,'663344',0,.25)
            box(c,1189,931,189,73,'983d36')
            box(c,1195,923,177,68,'fff6d9')
            for x,y in f.s.rigs['ROSIE']['hands'].values():
                if 1180<x<1389:oval(c,x,y,13,16,q.K.CAST['ROSIE']['skin'])
            line(c,[(1282,924),(1282,990)],'ab7244',3)
        f.put(1200,book)
    q.cat_life(f,'wave',354,1172,244,z=1380)
    if n==1 and f.s.shot.id.endswith('_01'):
        def finder(c):
            a=1-ramp(p,.05,.47)
            for x,y,d,e in [(245,336,1,1),(1900,336,-1,1),(245,1160,1,-1),(1900,1160,-1,-1)]:
                line(c,[(x+d*83,y),(x,y),(x,y+61*e)],'fffef2',7,a)
            oval(c,321,398,16,16,'ec3034',0,a)
        f.put(2010,finder)

def birth(c,t,p):
    q.T.FAMILY(c,t,'black')
    rect(c,-80,-80,2080,1240,'080612',.43*(1-ramp(p,.73,1)))
    u=ramp(p,.29,.58)
    if u:
        for d in (-1,1):
            x=973+233*d
            c.save()
            c.translate(x,549)
            c.rotate(-.29*d)
            q.halo(c,0,0,242,178,'ed7730',.38*u)
            oval(c,0,0,136,93*u,'fff6cf')
            oval(c,4,0,27,81*u,'130e1b')
            oval(c,-13,-25*u,10,11*u,'ffffff',0)
            line(c,[(-147*d,-68*u),(151*d,-114*u)],'fffbe5',24)
            c.restore()
    if p>.74:
        c.push_group()
        q.T.EYEBROWS(c,t)
        c.pop_group_to_source()
        c.paint_with_alpha(ramp(p,.74,.98))

def hatch(c,t,p):
    m=88+51*ramp(p,0,.68)
    x,y=979,988
    bite=ramp(p,.29,.73)
    q.I.draw(c,'small',x,y,m,t,open_=.12+.85*sin(pi*bite))
    if bite<1:
        c.save()
        c.translate(x+108,y-183*bite)
        c.rotate(-1.36*bite)
        box(c,-67,-36,134,54*(1-bite)+2,'fffbdd')
        rect(c,-54,-32,108,43*(1-bite),'21182a')
        c.restore()

def escape(c,t,p):
    c.save()
    c.rectangle(0,0,2210,1340)
    c.clip()
    u=ramp(p)
    q.I.draw(c,'small',979+1840*u,988-284*sin(pi*u*.77),139+204*u,t)
    c.restore()

def dive(c,t,p):
    u=ramp(p,0,.66)
    c.save()
    c.rectangle(0,0,2400,878)
    c.clip()
    c.translate(1270-250*u,304+935*u)
    c.rotate(1.64)
    q.I.draw(c,'small',0,0,125,t)
    c.restore()
    v=ramp(p,.31,.98)
    if v:oval(c,1260,877,340*v,23*v,'161524',0,.87)
    if p>.29:q.FX.splash(c,1260,873,(p-.29)*1.85,364,1.35)

def search(c,t,p):
    # The trawl balloons over the whale's chimney, tethered to the cutter.
    boat=35+32*sin(.48*t)
    x0=862+boat
    u=ramp(p,.15,.67)
    v=684+5*sin(1.6*t)
    def mesh(a,b):
        return (x0+a*(117+62*u*sin(pi*b)),v+34-67*b-163*b*u*(1-a*a))
    for i in range(11):
        line(c,[mesh(i/5-1,j/12) for j in range(13)],'59333a',4)
    for i in range(6):
        line(c,[mesh(j/10-1,i/5) for j in range(21)],'ffcb68',4)
    line(c,[mesh(1,1),(1128+boat,792)],'ffc66c',5)
    for a in (-1,1):
        x=1215+boat
        y=811+4*sin(35+2*t)
        dx=a*(330+430*sin(pi*p))
        poly(c,[(x,y),(x+dx-170,215),(x+dx+170,215)],'fff6be',0,.22)
        oval(c,x,y,12,11,'fff8cc')
    c.save()
    c.translate(x,y+12)
    box(c,-68,-48,136,39,'ebefe9',3)
    label(c,'POLICE',0,-17,27,'183c48')
    c.restore()
    q.halo(c,x,y-8,95,54,'ff3525',.65+.33*sin(p*21))

def sketch(c,t):
    q.T.PAGE(c,t,None,hand=False)
    for j in range(5):
        x=472+j*240
        y=511+47*sin(4*j)
        oval(c,x,y,67,70,'fff9e9')
        for a in (-1,1):
            oval(c,x+26*a,y,6,7,'59494a')
            line(c,[(x,y+132),(x+84*a,y+89)],'695b5d',6)
            for i in range(5):
                line(c,[(x+84*a,y+89),(x+84*a+14*(i-2),y+39+6*abs(i-2))],'695b5d',5)
            line(c,[(x,y+211),(x+a*48,y+290)],'695b5d',7)
        line(c,[(x,y+68),(x,y+211)],'695b5d',7)
        line(c,[(x-23,y+24),(x,y+34),(x+23,y+24)],'695b5d',4)
    label(c,'OUR FAMILY',950,316,113,'695b5d')
    label(c,'40',1496,826,62,'695b5d')

def cafe(f,n):
    p=f.p
    f.on('BELL',at=(1100,1130),emo='smile' if n==25 else 'sad',
         over=dict(reach={'r':(.212,-.47+.093*ramp(p) if n==24 else -.37)} if n>=24 else {}))
    if n<24:f.seat('BEN','chair4','sad_sit',d=-1,emo='sad',over=dict(lean=-.08-.07*ramp(p),look=(-.61,.64)))
    else:f.on('BEN',at=(1395,1140),d=-1,emo='shame')
    def table(c):
        for x in (1194,1669):rect(c,x,987,30,232,'754238')
        box(c,1148,956,604,57,'ad613b')
        for j in range(18):
            box(c,1560+14*sin(3*j),944-6*j,156,15,'fff8df',2)
        box(c,1300,943,167,19,'fff9e7')
        if n>=24:
            y=887-56*(1-ramp(p,.04,.53)) if n==24 else 887
            oval(c,1195,y+35,19,21,'e39065')
            box(c,1200,y,69,71,'de5f40')
            oval(c,1234,y,35,9,'603128')
            box(c,1283,870,57,85,'262032')
            rect(c,1289,877,45,67,'fdecbb')
            oval(c,1312,901,12,13,'dc936e')
            for d in (-1,1):oval(c,1312+d*11,886,7,7,'512e23')
            poly(c,[(1295,939),(1312,911),(1329,939)],'ffcc22')
    f.put(1240,table)

# A split line cannot flag both halves as dialogue in lock_picture.
# Keep the reveal and mouth on the original aligned words across the cut.
def dialogue(f,who):
    from filmkit import core
    import ifnlib as I
    s=f.s
    def paint(c):
        visible,_=core._aligned_visible(s.shot.line,s.t)
        if not visible:return
        x,y,r=s.rigs[who]['head']
        z=s.shot.camera[2]*(1+.025*f.t)
        c.save()
        c.translate(x,y)
        c.scale(1/z,1/z)
        by=(s.shot.camera[1]-y)*z-370
        I.bubble(c,s.shot.line['text'],visible,96 if s.shot.action=='c06_4' else 452,by,((-.77 if s.shot.action=='c06_4' else .46)*r*z,-r*z*.86),
                 (s.t-s.shot.line['t0'])*core._fps(),50,685)
        c.restore()
    f.put(3500,paint)
    return core.speaking(s.shot,s.t)

def scene(s,n):
    with Frame(s) as f:
        p=f.p
        if n in (5,8):
            def turn(c,t):
                paper(c,t,0 if n==5 else ramp(p,0,.79))
                if n==5:
                    a=1-ramp(p,0,.53)
                    if a:
                        poly(c,[(592,121),(592+729*a,121),(592+766*a,894),(592,894)],'fffce8')
                    y=763-260*ramp(p,.23,.92)
                    line(c,[(1900,1240),(1512,y+170)],'e9447a',158)
                    line(c,[(1512,y+170),(1363,y+83),(1289,y)],'edb68d',93)
                    oval(c,1381,y+111,103,88,'edb68d',0)
            q.insert(f,turn)
        elif n==12:q.FAMILY(f,'old',hand=p>.74)
        elif n==14:q.insert(f,lambda c,t:q.T.FAMILY(c,p*1.6,'old',black=.12+.88*ramp(p,0,.95),hand=True))
        elif n==16:q.insert(f,lambda c,t:birth(c,t,p))
        elif n<=18:
            guests(f,n)
            if n in (13,15,17,18):
                def ink(c,r):
                    x,y=r['hands']['r']
                    line(c,[(x-23,y-68),(x+18,y+57)],'141226',13)
                    line(c,[(x-21,y-63),(x-19,y-55)],'ffbe44',14)
                # Render the nib over the fingers at the rig's live grip.
                f.put(1280,lambda c:ink(c,s.rigs['BEN']))
            if n==13:
                f.put(1169,lambda c:box(c,736,952,190,61,'fff6e3'))
            if n==17:f.put(1320,lambda c:hatch(c,f.t,p))
            if n==18:f.put(1320,lambda c:escape(c,f.t,p))
        elif n==19:
            f.opts.update(boat=-226*ramp(p))
            f.put(1,lambda c:dive(c,f.t,p))
        elif n==20:
            def dusk(c):
                rect(c,0,0,2400,1350,'231a40',.48*ramp(p))
                search(c,f.t,p)
            f.put(1,dusk)
        elif n==22:q.insert(f,sketch)
        elif n<=25:cafe(f,n)
        elif n==26:
            f.opts.update(water=.3)
            f.on('MAYOR','shrug','center',emo='confident')
            def tickets(c):
                box(c,1170,979,346,232,'a05c36')
                for j in range(18):box(c,1187+j*16,941+13*sin(j*5),35,61,'ffde94')
                box(c,1181,1021,323,125,'ffeec7')
                label(c,'20,000',1343,1103,68,'572b2a')
            f.put(1250,tickets)
        elif n==27:f.opts.update(water=.3+.7*ramp(p))
        else:
            # The board begins the rise here. The chapter state flips at c07_n1.
            f.set_live=False
            q.H.live(s,'c07_n1',rise=ramp(p))

# Separate the close details even if the new performance runs under five seconds.
def detail(s):
    with Frame(s) as f:
        if f.id=='c06_n5':
            def grip(c,t):
                q.T.FAMILY(c,t,'black')
                c.save()
                c.translate(-580,-280)
                c.scale(2.9,2.9)
                q.T.nib(c,q.OB.Pen(c,230,1,0),367,233)
                c.restore()
            q.insert(f,grip)
        else:
            def fingers(c,t):
                c.save()
                c.translate(-994,-386)
                c.scale(2,2)
                sketch(c,t)
                c.restore()
            q.insert(f,fingers)

for lid,beats,cues in CUTS:
    if lid=='c06_n5':
        beats.append(q.reprise(S,'c06_grip'))
        cues.append(('and',.56))
    if lid=='c06_n8':
        beats.insert(0,q.reprise(C,'c06_fingers'))
        cues.append(('and',.56))
c06_grip=c06_fingers=detail

def c06_sofa(s):
    with Frame(s) as f:
        guests(f,0)

# The voiced roll call now lasts over five seconds. Move through the finder once.
CUTS[0][1].append(q.cut(S,'c06_sofa',(1000,810,1.54)))
CUTS[0][2].append(('omar',.47))

# The white figure is the still ink outline printed on the page in the
# hand insert. Its floor and pose are independent of the studio floor.
# Rosie's shot changes to her point of view and returns to the sofa.
WAIVE={'FEET_OFF_FLOOR':{'c06_5','c06_8'},
       'CUT_GONE':{'c06_5','c06_6','c06_8','c06_9'},
       # After the wave he folds flat in the seat, leaving two halves.
       # The projection compresses head, elbows and torso to zero height.
       'HEAD_DETACH':{'c06_9'},'ELBOW_BACKWARD':{'c06_9'},
       'SEAT_TORSO':{'c06_9'},# First cache fill registers the printed figure once on a separate Cairo surface.
       'POP':{'c06_5','c06_8','c06_9'}}
