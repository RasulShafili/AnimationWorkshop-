from math import sin,cos,atan2,pi,hypot
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect
from contextvars import ContextVar
# A dialogue shot may draw its speaker directly inside a clipped group.
speech_rigs=ContextVar('speech_rigs',default=None)
PEOPLE=[]
def register(name,h,skin,hair,hc,top,kind='sweater',base='X18:adult:m',build=None,**kw):
    if name not in K.CAST: K.add(name,base)
    s=K.CAST[name]
    s.update(skin=skin,hair=hair,hair_col=hc,top=top,costume=kind,hat=None,glasses=False,
             skirt=None,scarf=None,pack=None,pants='514654',shoes='fff4e4',sleeve=None,
             brow_col='50322c',iris='694535')
    s.update(kw)
    s['body']=dict(s['body'],height=h,**(build or {}))
    K.HEIGHT[name]=K.M(h)
    PEOPLE.append(name)
light='f2c9a4'
wide=dict(shoulder_w=.31,hip_w=.29,belly=.56,arm_thick=.09,leg_thick=.086)
import la_hands as LH
from contextlib import contextmanager

@contextmanager
def at(c,x,y,scale=1,rot=0,d=1):
    c.save()
    c.translate(x,y)
    c.rotate(rot)
    c.scale(scale*d,scale)
    try: yield c
    finally: c.restore()

crowbody=dict(head_scale=.58,posture=0,neck=.056,shoulder_w=.218,hip_w=.156,belly=.02,arm_thick=.052,leg_thick=.055,leg_len_ratio=.465)
register('CROW',2.06,'eac1a4','slick','9b9da2','222128','plain',build=crowbody,iris='9ab9c2',brow_col='504e52',pants='38353b',shoes='211e25',male=True)
register('BEN',1.74,'f8d0aa','ben','49291e','2879dc','hoodie',pants='393648',shoes='fffafa',iris='426fa1',loose=False)
def kid(name,h,skin,hair,hc,top,g='m',**kw):
    register(name,h,skin,hair,hc,top,'plain','X9:kid:'+g,
             dict(head_scale=1.06,leg_len_ratio=.355,neck=.005,shoulder_w=.215,hip_w=.22,belly=.04,arm_thick=.066,leg_thick=.063),male=g=='m',**kw)
register('REMY',1.70,'7a4a30','curlytop','241b1c','2f9e5b','jacket','X8:teen:m',iris='a66a36',shoes='fffafa')
kid('DOT',1.14,light,'braid','663728','fdd24f','f',pants='e04a3a')
register('PLUM',1.58,'a8714a','granny','f7ede1','7a3b6b','plain','X5:elder:f',wide,sleeve='f4ddbe',pants='613455',shoes='703d3a')
register('LENA',1.66,'f1c197','bowl','251e24','ffc42c','sweater','X5:teen:f')
kid('CROW7',1.22,'eac1a4','slick','292224','946040',iris='9ab9c2')
kid('PLUM7',1.20,'a8714a','braid','241c22','803765','f',skirt='803765')
register('FOREMAN',1.85,'d49768','crew','492c25','fa7926','plain',build=wide,hat='hardhat',hat_col='fffaf0',sleeve='604c45',shoes='473532')
register('CRANE',1.79,'a56542','sidep','271c20','eb8124','plain',hat='hardhat',hat_col='ffcd39',sleeve='54483e')
register('HEADMASTER',1.78,light,'teacher','70605b','825540','suit',build=dict(shoulder_w=.2,hip_w=.17,belly=.01),shoes='3a2825')
register('GRANDMA',1.61,'90583c','knot','d6c6bc','b94847','cardigan','X9:elder:f',glasses=True)
register('DRIVER',1.76,'c98958','flattop','453331','766543','shirt',hat='cap',hat_col='634334')
register('NEWGIRL',1.62,'f8c6a4','pixie','9e452c','999599','coat','X7:teen:f')
for n in ('DRIVER','CRANE','HEADMASTER'):
    K.CAST[n]['body'].update(arm_thick=.064,leg_thick=.062,belly=.01,neck=.016,
                             shoulder_w=.20 if n=='HEADMASTER' else .254,hip_w=.195)
K.CAST['CROW7']['body'].update(arm_thick=.082,hip_w=.235,neck=.046)
K.CAST['LENA']['hair']='vale'
MAIN=PEOPLE[:]
KIDS=['KID%d'%i for i in range(28)]
CITY=['CITY%d'%i for i in range(40)]
OLD=['OLD%d'%i for i in range(20)]
colors='cc6550 f7ba46 9652a6 8f8444 dd6991 82474a c55628 b9926e 784c34 675773 d89c31 8e995a 894666 e78f71'.split()
for group,age in [(KIDS,'teen'),(CITY,'adult'),(OLD,'kid')]:
    for i,n in enumerate(group):
        g='mf'[i%2]
        K.add(n,'X%d:%s:%s'%(i+10,age,g))
        s=K.CAST[n]
        s.update(top=colors[i%14],hat=None,scarf=None,pack=None,sleeve=None,pants='483c42',
                 costume=('sweater','stripe','tee','shirt','cardigan')[i%5],hair=(K.HAIR_M if not i%2 else K.HAIR_F)[(i//2)%10])
        h=(1.54 if age=='teen' else 1.58)+.01*((i*13)%27)
        if group==OLD:
            s.update(costume='plain',top=['906042','ab7352','735037','b28153','785340'][i%5],hair='braid' if i%2 else ('sidep','bowl','crew')[i%3],shoes='57392a')
            h=1.14+.01*((7*i)%16)
        s['body']=dict(s['body'],height=h)
        K.HEIGHT[n]=K.M(h)
        PEOPLE.append(n)
# Separate members of the crew need stable identities alongside the cab driver.
for name,skin in [('GROUND1','a56542'),('GROUND2','e0ac79')]:
    K.CAST[name]=dict(K.CAST['CRANE'],skin=skin)
    K.HEIGHT[name]=K.HEIGHT['CRANE']
K.CAST['KID15']['top']='aa435c'
TOWN=CITY
ALIASES={'CRANE_DRIVER':'CRANE','CRANEDRIVER':'CRANE','BUS':'DRIVER','BUS_DRIVER':'DRIVER','BUSDRIVER':'DRIVER','NEW_GIRL':'NEWGIRL','GIRL':'NEWGIRL','NEW':'NEWGIRL'}
for n,v in ALIASES.items():
    K.CAST[n]=K.CAST[v]
    K.HEIGHT[n]=K.HEIGHT[v]
K._spec.cache_clear()
if not hasattr(K,'_dy_base'):
    K._dy_base=K._garment,K._anime_face,K._leg_shape,K._draw_hair
_coat,_face,_leg,_hair=K._dy_base

def garment(c,ch,p,b,f,w,v,top,bot):
    n=p['_who']
    back=p['_back']
    with at(c,0,top,.001):
        h=(bot-top)*1000
        m=f*w*600
        if n=='CROW' or p.get('black_coat'):
            box(c,-51,-105,102,134,"292730",11,3)
            lean=p.get('lean',0)
            wind=p.get('wind',0)
            seat=p.get('sit') or p.get('seat_contact',0)>=.5
            def hem(q):
                x=q*(113+abs(wind)*81)-wind*112
                y=250-abs(wind)*107+wind*q*54
                if seat:x,y=q*240,198 if p.get("tiny") else 38
                return (x*cos(lean)+y*sin(lean),h-20+y*cos(lean)-x*sin(lean))
            l,r=hem(-1),hem(1)
            a=w*1000
            b=v*1000
            if p.get('tiny_side'):
                with at(c,0,0,1,0,1 if f>0 else -1):
                    c.move_to(57,0)
                    c.curve_to(-131,7,-117,166,-97,h-43)
                    c.line_to(-184,h+178)
                    c.line_to(-94,h+178)
                    c.line_to(-44,h-9)
                    c.line_to(50,h-17)
                    c.close_path()
                    from la_core import fin
                    fin(c,'25242d',5)
                    line(c,[(-77,117),(-80,h-39),(-154,h+163)],'3c3b45',12)
                l,r=(-65,h-11),(67,h-18)
            if p.get('tiny'):
                c.save()
                c.rectangle(-400,-100,800,950)
                c.rectangle(-84,h+2,168,400)
                c.set_fill_rule(1);c.clip()
            poly(c,[(-a-14,38),(-49,0),(49,0),(a+14,38),(b,h-72),r,
                    ((l[0]+r[0])/2,(l[1]+r[1])/2+11),l,(-b,h-72)],'24232a',5)
            poly(c,[(-a,55),(-b+8,h-85),(l[0]+5,l[1]-2),(l[0]+44,l[1]-6),(-b+29,h-83)],'373641',0)
            if not back:line(c,[(m,h-21),((r[0]+l[0])/2,(r[1]+l[1])/2+8)],'14131a',4)
            if p.get('tiny'):c.restore()
        if n=='BEN' and not back:
            with at(c,-f*143,25,1,-f*.38):
                oval(c,0,0,84,86,'1d5db3',5)
                oval(c,0,-30,82,40,'408ef0',4)
                oval(c,0,-34,67,23,'153d82',2)
    if n!='CROW' and not p.get('black_coat'):_coat(c,ch,p,b,f,w,v,top,bot)
    with at(c,0,top,.001):
        if n=='CROW' or p.get('black_coat'):
            for q in (-1,1):
                poly(c,[(0,38),(q*w*1000,27),(q*77,-59),(q*46,-42)],'37363e',4)
                if not back:
                    poly(c,[(m,112),(q*w*815,41),(q*57,35),(q*93,16),(q*65,-5)],'42404a',3)
            if not back:
                line(c,[(m,137),(m,h)],'17151c',4)
                for j in range(3):oval(c,m+13,133+j*46,7,7,'77747b',3)
                if p.get('daisy'):
                    with at(c,m+45*(1-abs(f)),83):
                        line(c,[(0,0),(-8,36)],'81964e',5)
                        for j in range(9):
                            with at(c,0,0,1,j*2*pi/9):oval(c,0,-14,6,13,'fffef3',1)
                        oval(c,0,0,9,9,'ffc331',1)
        if back:
            if p.get('harness'):
                for q in (-1,1):line(c,[(q*79,30),(-q*64,h-31)],'ef9125',25)
                line(c,[(-v*990,h-47),(v*990,h-47)],'49322c',30)
            if n=='BEN':
                oval(c,0,43,119,102,'2163bc',5)
                oval(c,0,20,114,86,'3688e9',3)
            return
        if n=='REMY':
            with at(c,0,0):
                c.scale(1-.34*abs(f),1)
                for q in (-1,1):
                    for y in (85,h-102):
                        x=m+q*49
                        box(c,x-40,y,80,87,'22884d',16,4)
                        box(c,x-39,y,78,32,'58be74',9,3)
                        oval(c,x,y+21,6,6,'ffe6af',2)
        if n=='DOT':
            for q in (-1,1):line(c,[(m+q*65,0),(m+q*46,113)],'e04a3a',28)
            box(c,m-83,94,166,h-95,'e04a3a',18,4)
            for j,col in enumerate(('7f428a','f79739','5fc755')):
                with at(c,m-29+j*28,145,1,(j-1)*.22):
                    box(c,-10,-34,20,68,col,5,3)
            box(c,m-54,143,108,64,'f06849',9,4)
        if n in ('FOREMAN','CRANE','GROUND1','GROUND2'):
            for q in (-1,1):line(c,[(m+q*60,5),(m+q*56,h-8)],'fff0a1',19)
            line(c,[(-v*940,h-62),(v*940,h-62)],'fff0a1',18)
        if p.get('harness'):
            m*=.36
            for q in (-1,1):
                pts=[(m+q*w*740,10),(m+q*v*390,h*.5),(m+q*v*630,h-47)]
                line(c,pts,'31292a',30);line(c,pts,'ffa62c',16)
            line(c,[(-v*990,h-47),(v*990,h-47)],'49322c',30)
            box(c,m-24,h-68,48,42,'dfd7bf',6,6)
        if n=='PLUM':
            box(c,m-113,63,226,h-64,'984679',36,4)
            box(c,m-65,h-101,130,74,'763059',20,3)

def face(c,p,t):
    n=p['_who']
    if n in ("CROW","CROW7","CROW20Z"):return magnus(c,p)
    _face(c,p,t)
    if n=="FOREMAN":
        f=K._theta(p)/.93
        with at(c,.77*sin(1.11*f),.354,.001,-.12*f):
            for i in (-1,1):
                with at(c,i*136,0,1,.27*i):oval(c,0,0,196,99,'51312b',12)
    if n=='LENA':
        lenses=[]
        for side,x,y,rx,ry,_ in K.I.eye_geom(p)[1]:
            with at(c,x,y,.001):
                oval(c,0,0,rx*1260+32,ry*1150+58,'fffefe',0,.13)
                K.I.ell(c,0,0,rx*1260+32,ry*1150+58)
                c.set_source_rgb(*K.C('3c2931'));c.set_line_width(42);c.stroke()
            lenses.append((x,y,rx*1.26+.032))
        if len(lenses)==2:
            a,b=sorted(lenses)
            K._stroke(c,[(a[0]+a[2],a[1]),(b[0]-b[2],b[1])],K.C('3c2931'),.04)
    if n=='NEWGIRL':
        for side,x,y,rx,ry,_ in K.I.eye_geom(p)[1]:
            for j in range(5):
                with at(c,x+side*(j-2)*.055,y+ry+.09+.035*sin(j*4),.001):oval(c,0,0,21,19,'a75838',0)

def hair(c,p,layer,back=False):
    if p["_who"] in ("CROW","CROW20Z","CROW7"):
        if back and layer=="front":magnus(c,p,True)
        return
    c.save()
    if p['_s'].get('hat')=='hardhat':
        c.rectangle(-2,-.595,4,4);c.clip()
    if p['_who']=='LENA' and layer=='back':
        with at(c,0,0,.001):
            box(c,-1084,-634,2168,1562,'251e24',275,42)
    _hair(c,p,layer,back)
    c.restore()
    if p['_who']=='DOT':
        for z,depth,fn,tag in K._elements('braid',K._theta(p,back)):
            if tag=='tie:e53230' and (z<0)==(layer=='back'):
                fn(c)
                c.set_source_rgb(*K.C('ff3425'));c.fill()
    if layer!='front':return
    with at(c,0,0,.001):
        if p['_who']=='LENA' and not back:
            poly(c,[(-889,-410),(-732,-719),(18,-951),(701,-725),(863,-417),
                    (599,-409),(523,-531),(518,-404),(-226,-392),(-282,-552),(-303,-393)],'251e24',9)
        if p['_who']=='PLUM':
            with at(c,0,-806,1,-.08):
                oval(c,0,-41,838,335,'773364',24)
                oval(c,0,0,923,219,'853c76',28)
                oval(c,654,44,170,146,'a4568c',23)
        if p.get('tower'):
            for i,col in enumerate(('9a3331','df962d','71644b')):
                with at(c,0,-844-271*i,1-i*.105,(-.08,.14,-.16)[i]):
                    oval(c,0,-82,880,393,col,31)
                    box(c,-949,-97,1898,243,col,96,29)
                    if i==2:oval(c,0,-505,168,161,'eee2cb',28)
        if p.get('dust') or p.get('tower'):
            for j in range(24):
                oval(c,800*sin(17*j),(-755 if j%3 else 364)+67*sin(4*j),22+12*cos(j),26,'ccc3b5',0,.69)
        if p.get('pencil_ear'):
            q=1 if back else -1
            with at(c,q*978,103,1,q*.30):
                box(c,-55,-373,110,623,'ffbe17',11,20)
                line(c,[(-25,-350),(-25,207)],'ffe96e',19)
                poly(c,[(-55,-375),(0,-491),(55,-375)],'f8ce96',15)
                poly(c,[(-19,-449),(0,-491),(19,-449)],'312634',0)
            oval(c,q*981,228,119,174,p['_s']['skin'],23)

K._garment,K._anime_face,K._draw_hair=garment,face,hair

# Keep the shoe anchored even on rolled feet during the run cycle.
shoe_order=ContextVar("daisy_shoes",default=None)
def shoes(c,thick,ch,*args,**kwargs):
    order=shoe_order.get()
    if order=="tiny":return
    if order and order.pop(0)=='l':
        from copy import copy
        ch=copy(ch)
        ch.shoes=K.C('d8372c')
    return _leg(c,thick,ch,*args,**kwargs)
K._leg_shape=shoes
if not hasattr(K,'_dy_elements'):K._dy_elements=K._elements
def elements(kind,theta):
    parts=K._dy_elements(kind,theta)
    if kind=='braid':
        result=[]
        for z,depth,fn,tag in parts:
            if tag=='tie:d0a03e':
                x,y=result[-1][2].spine[-3]
                def tie(c,x=x,y=y):
                    K.I.ell(c,x,y,.113,.055)
                fn,tag=tie,'tie:e53230'
            result.append((z,depth,fn,tag))
        return result
    return parts
K._elements=elements

def hand(u):
    return dict(hand=max(0,min(1,u)))

def raised(p,who,d,u,scratch,t):
    b=K.CAST[who]['body']
    a,near=M.lead(d)
    u=max(0,min(1,u))
    z=min(1,u/.55)
    v=max(0,(u-.55)/.45)
    shift=p.get('root_y',0)+.127*bool(p.get('sit'))
    r=.15*b['head_scale']
    yaw=p['motion_yaw']
    shoulder=(.5-.15*sin(yaw)**2)*b['shoulder_w']*cos(yaw)
    r*=p.get("headk",1)
    ear=-1+r+.19*r+shift+.041*b["posture"]
    shoulder=max(shoulder,b["shoulder_w"]*.5+.043)
    x=shoulder+(r+.011-shoulder)*z
    y=(-b['leg_len_ratio']+.031+shift)*(1-z)+z*ear
    p.setdefault('face_yaw',yaw)
    p['motion_yaw']=0
    x+=.065*sin(pi*z)
    limit=max(r+.047,b['shoulder_w']*.5+.012)
    x=x*(1-v)+v*limit
    elbow_x=x+.116*sin(pi*u)-v*(limit-b['shoulder_w']*.5)*.5
    y+=v*(-1.088+shift-ear)
    if scratch:y+=.014*sin(27*t)
    elbow_y=-.62+shift-.325*v-.105*sin(pi*u)
    if who=='CROW':
        elbow_y-=.084*sin(pi*u)
        elbow_x+=.036*sin(pi*u)
    if v:
        # Place the elbow on the shoulder-to-wrist segment at full extension.
        sh=-1+2*r-.018+b['neck']+.054+.041*b['posture']+shift-.047
        elbow_y=elbow_y*(1-v)+v*(sh+y)*.5
    p.update(shrug=d*.047*v,arms_front=True,lean=0,
             reach={near:(-x*d,y),a:(d*.13,-.896+shift) if p.get("tiny") else (d*.16,-.411+shift)},
             elbows={near:(-elbow_x*d,elbow_y)})
    return near

SPECIAL='normal polite flat wall scared happy knock bend door nose stare board egg tiny hand raise scratch lean slide laugh whisper clap desk break snap hug point bowl case shout cry smile sit'.split()
def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    who=ALIASES.get(who,who)
    k=pose.pop('s',k)
    move=move.lower()
    a,b=M.lead(d)
    mood=pose.pop('mood',move).lower()
    view=pose.pop('view','back' if move=='board' else 'front')
    front=pose.pop('front',False)
    base={'desk':'write','sit':'sofa','tiny':'sofa','slide':'sofa'}.get(move,'idle' if move in SPECIAL else move)
    p=M.pose(base,t,d,who)
    item=None
    if who=='CROW':
        p.update(upright=True,wind=d*(.91+.09*sin(17*t)) if base=='run' else 0)
        if base=='idle':p.update(root_y=0,shrug=0,face_roll=.048*d,look=(.25*d,.28),reach={a:(.145*d,-.42),b:(-.132*d,-.418)})
    if who=='CROW7':p.update(headk=.90,emo='sad' if base=='idle' else p.get('emo','neutral'))
    if who=='REMY':
        if pose.pop('scarf',not (pose.get('tower') or pose.get('ball'))):pose['scarf']='ff7926'
        # At the porthole, the pencil arm is braced and the high arm
        # trembles outside the rim. Preserve the shot's wrist movement.
        target=pose.get('reach',{}).get(a)
        if (pose.get('tower') and target and target[1]<-1 and
                b in pose.get('elbows',{}) and a not in pose['elbows']):
            pose['reach']={**pose['reach'],a:(target[0]+d*.137,target[1]-.169)}
            pose['elbows']={**pose['elbows'],a:(d*.304,-.995)}
            pose.setdefault('shrug',-.068*d)
    if pose.get('helmet') or (pose.get('ball') and who=='BEN'):
        pose.update(hat='hardhat',hat_col='fff3d7')
        pose.setdefault('harness',True)
    if pose.get('c08'):pose.update(daisy=True)
    if mood in ('flat','wall','scared'):
        p.update(motion_yaw=.05*d,face_yaw=.43*d,emo='scared',arms_front=True,reach={a:(.287*d,-.54),b:(-.287*d,-.54)})
    if mood in ('laugh','happy','cry','smile','shout'):
        p.update(emo=('cry' if who=='CROW' and mood=='cry' else {'cry':'laughcry'}.get(mood,mood)),mouth=.81 if mood in ('laugh','shout') else .12)
    if mood=='laugh':
        p.update(lean=-.09*d,face_roll=-.09*d,reach={a:(.12*d,-.681),b:(-.07*d,-.51)},arms_front=True)
    if mood=='whisper':
        p.update(emo='focused',mouth=.32,reach={a:(.14*d,-.735),b:(-.128*d,-.4)},arms_front=True)
    if move=='clap':
        w=.034+.057*(1+cos(15*t))
        p.update(emo='happy',arms_front=True,motion_yaw=.11*d,reach={a:(w*d,-.56),b:(-w*d,-.56)})
    if move in ('break','snap','bowl','case'):
        item='break' if move=='snap' else move
        w=.066 if item!='break' else .039+.05*pose.get('snap',1)
        p.update(motion_yaw=0,arms_front=True,look=(0,.71),reach={a:(w*d,-.524),b:(-w*d,-.524)})
    if move=='hug':
        p.update(motion_yaw=d,face_yaw=.74*d,emo='laughcry',arms_front=False,reach={a:(.241*d,-.62),b:(.259*d,-.546)})
    if move=='point':
        p.update(motion_yaw=.76*d,face_yaw=.69*d,reach={a:(.368*d,-.683),b:(-.129*d,-.393)})
    if move=='board':
        p.update(reach={a:(d*(.262+.03*sin(t*8)),-.82+.024*cos(t*16)),b:(-d*.145,-.4)},arms_back=True)
        item='chalk'
    if move=='egg':
        a,b=b,a
        p.update(reach={a:(.071*d,-.785),b:(.142*d,-.416)},arms_front=True,mouth=.38,motion_yaw=.1*d,face_yaw=d*.63,elbows={a:(-.126*d,-.586)})
        item='egg'
    if move=='knock' or 'knock' in pose:
        z=pose.get('knock',(.5-.5*cos(t*14)))
        p.update(motion_yaw=d*.98,face_yaw=d*.8,reach={a:(d*(.23+.099*z),-.688),b:(-.105*d,-.4)})
    if move in ('door','bend','nose','lean') or 'bend' in pose:
        z=pose.get('bend',dict(door=.59,lean=.28,nose=1.115).get(move,.88))
        p.update(motion_yaw=d*.98,face_yaw=d*.75,lean=d*z,face_roll=-d*z*.79,
                 arms_back=True,root_y=.038*z,head_x=d*.032*z,
                 reach={a:(-.075*d,-.51),b:(-.091*d,-.527)},
                 elbows={a:(.055*d*z,-.702),b:(.032*d*z,-.709)})
    if move=='stare':p.update(motion_yaw=0,face_roll=0,look=(d*pose.get('eyes',.86),.04))
    if move in ('desk','write'):
        item='write'
        p.update(arms_front=True,reach={a:(d*(.224+.025*sin(11*t)),-.418+.005*cos(21*t)),b:(d*.15,-.416)})
    if move in ('slide','sit','desk','write'):
        p['root_y']=K.CAST[who]['body']['leg_len_ratio']-.127*bool(p.get('sit'))-.19
        if move=='slide':p.update(emo='scared',mouth=.21)
    if move=='slide':x-=d*pose.get('slide',1)*K.height(who,k)*.19
    if move=='tiny':
        profile=view=='side' or pose.get('tiny_side') or (('motion_yaw' in pose or 'elbows' in pose) and not front)
        p.update(tiny=True,tiny_side=bool(profile),root_y=.13,motion_yaw=0,emo='sad',mouth=0,
                 head_x=d*.067 if profile else 0,face_yaw=.85*d if profile else 0,
                 face_roll=.13*d if profile else 0,reach={a:(.16*d,-.45),b:(-.16*d,-.45)})
        xs=(.232*d,.305*d) if profile else (.163*d,-.163*d)
        p['knees']={j:(xx,-.524 if profile else -.635) for j,xx in zip((a,b),xs)}
        p['ankles']={j:(xx,-.0385) for j,xx in zip((a,b),xs)}
    if move=='idle' and 'reach' not in pose and pose.get('props',True):
        item={'PLUM':'ladle','FOREMAN':'clipboard','HEADMASTER':'cup'}.get(who)
        if item:p.update(arms_front=True,reach={a:(.215*d,-.526),b:(-.164*d,-.39)})
    if view=='side':view='front';p.update(motion_yaw=.98*d,face_yaw=.82*d)
    if view in ('three','three-quarter'):view='front';p.update(motion_yaw=.54*d,face_yaw=.47*d)
    if front:p.update(motion_yaw=0,face_yaw=0,look=(0,0))
    p.update(pose)
    if who=='CROW':
        if p.get('child') or p.get('child_eyes'):p.update(emo='scared')
        if p.get('daisy') and 'emo' not in pose and move=='idle':p['emo']='smile'
    if move=='tiny' and 'reach' not in pose:pose.setdefault('hand',1)
    if 'hand' in pose or move in ('hand','raise','scratch'):
        a=raised(p,who,d,pose.get('hand',.55 if move=='scratch' else 1),move=='scratch' or pose.get('scratch'),t)
        if item in ('ladle','clipboard','cup'):item=None
    if who=='CROW':
        lifting=any(pt[1]<-.97 for pt in p.get('reach',{}).values()) and 'elbows' in p
        if move in ('tiny','hand','raise') or 'hand' in pose or lifting:
            if p.get('emo') in ('neutral','focused','smile','angry'):p['emo']='sad'
        if p.get('tiny_side'):
            p.update(motion_yaw=d*.19,face_yaw=d*.85,arms_front=True)
            p['reach']=dict(p['reach'])
            far,near=M.lead(d)
            p['reach'][far]=(.228*d,-.548)
            # HAND supplies reach directly. Keep the near forearm outside
            # the cheek through the ear beat, then straighten at the top.
            if near in p.get('elbows',{}):
                wx,wy=p['reach'][near]
                lift=max(0,min(1,(-wy-.41)/.40))
                clear=max(0,min(1,(-wy-.58)/.23))
                wx=min(wx*d,-.215+.105*clear)
                ex=-.11-.13*sin(pi*lift)
                p['reach'][near]=(d*wx,wy)
                p['elbows']=dict(p['elbows'])
                p['elbows'][near]=(d*ex,-.344-.296*lift)
    p.pop('palms',None)
    wear={key:p.pop(key) for key in K.WEAR if key in p}
    token=shoe_order.set("tiny" if p.get("tiny") else list(K.I._limb_order(0 if view=='back' else p['motion_yaw'])) if who=='REMY' else None)
    try:
        r=K.draw(c,who,x,y,p,t,k,outfit=p.pop('outfit',None),view=view,**wear)
    finally:
        shoe_order.reset(token)
    if who=='CROW7':
        sx,sy=r['arms'][0 if d>0 else 1][1]
        with at(c,sx,sy,r['h']/1000,.27*d):
            box(c,-30,-31,60,62,'70432b',15,3)
            for j in range(4):
                line(c,[(-26,-23+15*j),(-17,-18+15*j)],'efc180',4)
                line(c,[(16,-23+15*j),(26,-18+15*j)],'efc180',4)
    if p.get("tiny"):
        with at(c,x,y,r['h']/1000):folded_legs(c,p,d)
        for j in 'lr':LH.grasp(c,who,r,j)
    r['pose']=p;r['move']=base
    capture=speech_rigs.get()
    if capture is not None:capture[who]=r
    hx,hy=r['hand']=r['hands'][a]
    r['contact']=(hx+d*.035*K.hand_size(who)*r['h'],hy)
    if item and pose.get('props',True):prop(c,r,item,a,d,t)
    if who=='HEADMASTER' and not item and pose.get('props',True):
        prop(c,r,'cup',M.lead(d)[0],d,t)
    return r

def prop(c,r,item,a,d,t):
    import dy_things as T
    x,y=r['hands'][a]
    m=r['h']/K.CAST[r['who']]['body']['height']
    if item in ('bowl','case','break'):
        l,h=[r['hands'][j] for j in 'lr']
        x,y=(l[0]+h[0])/2,(l[1]+h[1])/2
        if item=='case':T.case(c,x,y-.014*m,m)
        if item=='bowl':T.soup(c,x,y,m,t=t)
        if item=='break':
            z=r['pose'].get('snap',1)
            for q in (-1,1):
                with at(c,x+q*z*.044*r['h'],y-.033*r['h'],r['h']/1000,q*z*.28,q):
                    poly(c,[(0,-7),(77,-7),(91,0),(77,7),(0,7),(4,1)],'ffc518',2)
        for j in 'lr':LH.grasp(c,r['who'],r,j)
        return
    if item=='write':T.pencil(c,x+d*.024*m,y-.049*m,20,m,-d*1.1,'whole',False,chewed=False)
    elif item=='egg':T.egg(c,x,y-.084*m,m*1.58,cracked=True)
    elif item=='chalk':T.chalk(c,x+d*.074*m,y,m*1.38,d)
    elif item=='cup':
        with at(c,x,y,m/1000,0,d):
            box(c,22,-95,115,130,'fff7dc',17,4)
            oval(c,79,-94,56,12,'5b3526',4)
    else:getattr(T,item)(c,x,y,m,d)
    LH.grasp(c,r['who'],r,a)
def sheet(items,name,paint,cols=4,w=390,h=520):
    import cairo
    from PIL import Image
    W,H=w*cols,h*((len(items)+cols-1)//cols)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s)
    for i,item in enumerate(items):
        c.save();c.translate(i%cols*w,i//cols*h);c.rectangle(0,0,w,h);c.clip()
        rect(c,0,0,w,h,'e3ede7' if i%2 else 'f5e5d9')
        paint(c,item,w,h);c.restore()
    Image.frombytes('RGB',(W,H),bytes(s.get_data()),'raw','BGRX').save('assets/cast_'+name+'.jpg',quality=93)

def review(name,n,items,cols=4,w=390,h=534):
    def paint(c,key,w,h):
        i,d=key
        move,opts=items[i] if isinstance(items[i],tuple) else (items[i],{})
        who=opts.get('actor',n)
        H=h*.79
        if move=="nose":H=min(H,w*.93)
        s=H/K.height(who)
        m=s*K.PPM
        x,y=w*.5,h-35
        if move in ('door','nose','bend','point','knock','hug'):x-=d*(.31 if move=="nose" else .135)*H
        if move=='slide':x+=d*.1*H
        if move in ('desk','write','sit','slide','tiny'):
            xx=x-(d*.19*H if move=='slide' else 0)
            with at(c,xx,y,H/1000,0,d):
                for q in (-1,1):box(c,88*q-10,-142,20,142,'815542',4,3)
                box(c,-124,-184 if move=='tiny' else -169,248,43,'b37b52',9,4)
                box(c,-122,-443,29,284,'ae7040',8,4)
        if move in ('door','knock'):
            with at(c,x,y,m/1000,0,d):
                box(c,727,-2010,62,2010,'936849',4,5)
                box(c,-670,-2045,1459,65,'936849',4,5)
        if move=='board':rect(c,0,0,w,h*.66,'486861')
        if move=='nose':
            with at(c,x+d*H*.704,y,H/1000,0,d):
                box(c,-90,-164,180,32,'a16a46',6,4)
                for q in (-1,1):box(c,72*q-9,-136,18,136,'834932',4,3)
            person(c,'BEN',x+d*H*.704,y,.2,-d,s,'sit',view='side',pencil_ear=True,emo='scared')
        line(c,[(0,y),(w,y)],'706353',2)
        r=person(c,who,x,y,opts.get('time',.16),d,s,move,**opts)
        if move in ('desk','write'):
            with at(c,x,y,H/1000,0,d):
                box(c,162,-361,29,361,'735345',2,4)
                box(c,125,-385,365,32,'b98556',5,5)
        label(c,who+' / '+move,x,h-15,16)
    sheet([(i,d) for i in range(len(items)) for d in (1,-1)],name,paint,cols,w,h)
CROW_POSES=[
[('idle',dict(front=True)),('idle',dict(view='side')),('idle',dict(view='three')), 'door','nose','stare'],
['board','egg',("tiny",dict(emo="neutral")),'hand',('hand',dict(child=True)),('tiny',dict(hand=1,view='side'))],
['walk','run','shout','cry','case','knock'],
[('idle',dict(c08=True)),('door',dict(c08=True)),('idle',dict(brow=1)),('idle',dict(mouth=.4))]]

def magnus(c,p,back=False):
    from la_core import fin
    yaw=K._theta(p)/.93
    side=-1 if yaw<0 else 1
    u=min(1,abs(yaw)*1.16)
    skin=p['_s']['skin']
    ink='352932'
    young=p['_who']!='CROW'
    steel='30252a' if young else '79808a'
    glint='59464a' if young else 'c3cad0'
    with at(c,0,0,.001,0,side):
        j=420*u
        c.move_to(-1015,50)
        c.curve_to(-1080,-1450,1060,-1400,1015,28)
        c.line_to(970,500)
        c.line_to(755+166*u,1160)
        c.line_to(j+327,1460)
        c.line_to(j-263,1460)
        c.line_to(-760+u*212,1050)
        c.close_path()
        fin(c,steel if back else skin,47)
        if back:
            for i in range(-3,4):
                line(c,[(i*200,-614),(i*292,90),(i*224,910),(i*130,1280)],glint,22)
            return
        poly(c,[(-988,-80),(-870,555),(-692+u*245,988),(j-245,1430),(j+269,1430),
                (j-137,1305),(-468+u*334,790),(-671+u*621,14)],'d3987e',0)
        mid=734*u
        c.move_to(-1010,472)
        c.curve_to(-1370,-802,-561,-1180,205,-1030)
        c.curve_to(770,-957,1030,-665,1010,-127+105*u)
        c.line_to(847+u*137,-10)
        c.curve_to(774+u*230,-835,mid+394-266*u,-726,mid,-393)
        c.curve_to(mid-566,-861,-827+715*u,-588,-765+580*u,316)
        c.line_to(-930+370*u,743)
        c.close_path()
        fin(c,steel,42)
        for i in range(4):
            c.move_to(mid-35-i*72,-467-i*106)
            c.curve_to(-380,-895-i*89,-830-i*90,-657,-949-i*32,72+i*76)
            c.set_source_rgb(*K.C(glint));c.set_line_width(26);c.stroke()
        for q in (-1,1):
            if q==1 and u>.55:continue
            x=q*975+u*544
            oval(c,x,366,153,253,skin,38)
            line(c,[(x+q*70,351),(x,268),(x-q*44,413)],'ae725e',30)
        emo=p.get('emo','neutral')
        afraid=emo in ('sad','cry','laughcry','scared','worried','shock','fear') or p.get('child')
        warm=emo in ('happy','smile','laugh') or p.get('soft')
        loud=emo in ('shout','angry','rage')
        blink=p.get('blink',0)
        gx,gy=p.get('look',(0,0))
        for q in (-1,1):
            if q>0 and u>.76:continue
            x=mid+q*430*(1-.4*u)
            with at(c,x,173,1,0,q):
                if blink>.87:
                    line(c,[(-305,120),(0,173),(311,119)],ink,54)
                    line(c,[(-300,-41),(284,-80)],"46424a",89)
                    continue
                c.scale(1-max(0,q*u)*.66,1)
                rise=173 if afraid else (94 if warm or young else 0)
                if loud:rise=85
                y=26-rise+blink*(190+rise)
                slope=106 if afraid else -123 if loud else 35 if warm else -52
                c.save()
                c.move_to(-307,y-slope)
                c.line_to(322,y+slope)
                c.curve_to(285,368,-214,372,-307,y-slope)
                c.close_path()
                c.set_source_rgb(1,.979,.94);c.fill_preserve();c.clip()
                ix=111*q*side*gx
                iy=51+gy*98
                oval(c,ix,iy,149,194,'a3c2cc',34)
                oval(c,ix,iy,74,127,'26303c',0)
                oval(c,ix-51*q,iy+49,34,37,'ffffff',0)
                c.restore()
                c.move_to(-307,y-slope);c.curve_to(-214,372,285,368,322,y+slope)
                c.set_source_rgb(*K.C(ink));c.set_line_width(27);c.stroke()
                line(c,[(-308,y-slope),(322,y+slope)],ink,54)
                by=-33-rise-(p.get('brow',0)*168 if q<0 else 0)
                poly(c,[(-330,by-slope),(-279,by-slope-110),(228,by+slope-135),(391,by+slope-21),(201,by+slope-42)],'46424a',19)
                if emo in ('cry','laughcry'):
                    line(c,[(84,282),(111,613),(65,768)],'b4e3ed',67)
                    oval(c,65,777,51,85,'d1fafe',9)
        nx=mid+u*105
        poly(c,[(nx+26,177),(nx+u*402+78,651),(nx+u*343,673),(nx-143,735)],'ce9076',0)
        line(c,[(nx+26,177),(nx+u*402+78,651),(nx-95,723)],'804d40',41)
        for q in (-1,1):
            if not young and (q<0 or u<.49):
                line(c,[(mid+q*219,631),(mid+q*437,829),(mid+q*476,1110)],'975e51',32)
        with at(c,mid,1014):
            c.scale(1-u*.47,1)
            gap=max(.84 if loud and emo=='shout' else 0,p.get('mouth',0))
            if gap>.16:
                oval(c,0,0,362,266*gap,ink,27)
                oval(c,0,119*gap,226,87*gap,'c16562',0)
                box(c,-230,-185*gap,460,85*gap,'fffbeb',30,0)
            else:
                lift=-115 if warm else 62
                line(c,[(-395,lift),(-216,0),(223,0),(395,lift)],ink,43)

def closeups():
    def paint(c,key,w,h):
        move,kw=key
        person(c,'CROW',w*.49,1279,0,1,1270/K.height('CROW'),move,**kw)
    sheet([('stare',dict(eyes=i)) for i in (-1,0,1)]+[
        ('idle',dict(view='side')),('idle',dict(brow=1)),('idle',dict(mouth=.43)),
        ('shout',{}),('cry',{}),('smile',dict(c08=True)),
        ('hand',dict(child=True)),('egg',{}),('idle',dict(c08=True,front=True))],
        'faces',paint,3,465,394)

def threshold():
    def paint(c,key,w,h):
        d,view=key
        with at(c,w/2,h-25,1,0,d):
            box(c,-256,-610,512,16,'825637',3,3)
            for q in (-1,1):box(c,q*248-8,-596,16,596,'825637',4,3)
            line(c,[(-300,0),(300,0)],'5f4946',3)
        person(c,'BEN',w/2-d*116,h-25,.3,d,300/K.PPM,'idle',pencil_ear=True,emo='scared')
        person(c,'CROW',w/2+d*103,h-25,.3,-d,300/K.PPM,'idle',view=view,front=view=='front')
    sheet([(d,v) for d in (1,-1) for v in ('front','three','side')],'threshold',paint,3,530,690)

def hug(c,x,y,t=0,d=1,k=1,hold=1):
    """c07, midpoint on the ball's flat ring. Return both rigs."""
    H=K.height('BEN',k)
    gap=.154*H
    rock=.035*sin(pi*hold)
    a,b=M.lead(d)
    rb=person(c,'BEN',x-d*gap,y,t,d,k,'hug',helmet=True,lean=d*(.026-rock),
              arms_back=True,reach={a:(d*.288,-.549),b:(d*.358,-.444)})
    rr=person(c,'REMY',x+d*gap,y,t,-d,k,'hug',tower=True,lean=-d*(.014+rock),
              reach={b:(-d*.309,-.461),a:(-d*.374,-.614)})
    sh,el,wr,_=rb['arms']['lr'.index(b)]
    for col,width in [('133969',.066),('2879dc',.058)]:
        line(c,[sh,el,wr],col,width*H)
    LH.grasp(c,'BEN',rb,b)
    return rb,rr

def lineup():
    def paint(c,_,w,h):
        baseline=390
        m=159
        for i in range(11):
            y=baseline-m*.2*i
            line(c,[(40,y),(1590,y)],'bbaea1',1)
            label(c,'%.1f'%(i*.2),21,y,13)
        for i,n in enumerate(MAIN):
            x=98+i*109
            person(c,n,x,baseline,.2,1,m/K.PPM,'idle',front=True,props=False)
            label(c,n,x,416,13)
            label(c,'%.2f m'%K.CAST[n]['body']['height'],x,438,14)
    sheet([0],'lineup',paint,1,1600,460)

def pair_sheet():
    def draw(c,d,w,h):
        oval(c,w*.5,h+220,330,266,'39363e',5)
        box(c,148,h-56,w-296,25,'514f5e',12,4)
        hug(c,w*.5,h-56,.1,d,1.22)
    sheet([1,-1],'hug',draw,2,775,710)

def extras():
    for group,name,cols in ((KIDS,'kids',7),(CITY,'city',8),(OLD,'old',5)):
        def sample(c,n,w,h):
            i=group.index(n)
            person(c,n,w/2,h-31,.22,1 if i%2 else -1,(h-87)/K.height(n),
                   'idle',emo=('scared','smile','happy','focused','sad','neutral')[i%6])
            label(c,n,w/2,h-13,14)
        sheet(group,name,sample,cols,1600//cols,326)

def check_cast(names=PEOPLE):
    """Small offscreen render, with rig checks independent of chapter availability."""
    import cairo
    from math import isfinite,dist
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,128,180))
    count=0
    for n in names:
        for d in (1,-1):
            spans=[]
            for move in 'idle hand scratch lean slide wall laugh whisper clap desk break hug point bowl sit ear'.split():
                k=124/K.height(n)
                opts={'hand':.55} if move=='ear' else {}
                r=person(c,n,64,166,.23,d,k,'hand' if opts else move,**opts)
                count+=1
                assert all(isfinite(x) for pair in r['hands'].values() for x in pair)
                x,y,R=r['head']
                X,Y=r['hand']
                if move=='ear':
                    assert abs(Y-y-.19*R)<.08*R and abs(abs(X-x)-R)<.24*R,(n,d,X,Y,x,y,R)
                if move=='hand':
                    assert Y<y-R and (X-x)*d<-R,(n,d,X,Y,x,y,R)
                if move in ('idle','desk','sit'):
                    spans.append(dist(r['collar'],K.hip_of(n,64,166,r['h'],r['pose'])))
                    assert all(abs(pt[1]-166+.0385*124)<.1 for pt in r['ankles'].values()),(n,d,move)
            assert max(spans)-min(spans)<.01,(n,d,spans)
    return count

def cast_sheets():
    review('ref','CROW',['tiny',('tiny',dict(view='side')),'egg'],cols=2,w=620,h=590)
    threshold()
    closeups()
    pair_sheet()
    lineup()
    for i,moves in enumerate(CROW_POSES):
        review('crow'+str(i),'CROW',moves,w=399,h=553)
    review('test','CROW',['nose','tiny'],cols=2,w=780,h=720)
    review('moves0','BEN',[('hand',dict(hand=i)) for i in (0,.55,1)]+['scratch','lean','slide'])
    review('moves1','KID1',['wall','laugh','whisper','clap','desk','break'])
    review('moves2','REMY',['hug','point','bowl','sit','hand',('idle',dict(scarf=False))])
    review('detail','BEN',[('idle',dict(actor='DOT')),('idle',dict(actor='LENA')),('idle',dict(helmet=True)),
                           ('idle',dict(view='back',pencil_ear=True)),'desk','scratch'])
    review('variants','BEN',[('idle',dict(actor=n,**o)) for n,o in [
        ('BEN',dict(pencil_ear=True,view='side')),('BEN',dict(helmet=True,view='back')),
        ('REMY',dict(tower=True)),('REMY',dict(scarf=False)),('PLUM7',{}),('CROW7',{})]])
    review('main','PLUM',[('idle',dict(actor=n)) for n in MAIN[8:]+['PLUM','REMY']])

def folded_legs(c,p,d):
    """Millimetres per thousandth of H. Rear thigh first, near shin last."""
    from la_core import fin
    profile=p.get('tiny_side')
    for q in ((-d,d) if profile else (-1,1)):
        sign=d if profile else q
        kx,ky=p['knees']['r' if q>0 else 'l']
        far=profile and q!=d
        x,y=kx*1000*sign,ky*1000
        with at(c,0,0,1,0,sign):
            seat=22 if profile else 43
            # Coat tails pool beside the little chair.
            if not profile:
                poly(c,[(72,-317),(153,-431),(189,-141),(265,-10),(129,-8),(82,-194)],'25242d',5)
                poly(c,[(170,-244),(198,-69),(237,-18),(191,-23)],'41404c',0)
            col='302d38' if far else '464451'
            c.move_to(seat-40,-261)
            c.line_to(x-39,y-12)
            c.curve_to(x+2,y-64,x+59,y-22,x+26,y+46)
            c.line_to(seat+59,-201)
            c.curve_to(seat+26,-161,seat-71,-176,seat-40,-261)
            fin(c,col,5)
            line(c,[(seat-19,-247),(x-24,y+17)],'585663' if not far else '403c49',10)
            with at(c,x,0):
                c.move_to(-31,y+41)
                c.curve_to(-69,y-50,30,y-66,40,y-9)
                c.line_to(34,y+57)
                c.line_to(41,y+86)
                c.curve_to(29,y+178,25,-151,29,-85)
                c.line_to(36,-54)
                c.line_to(-33,-54)
                c.line_to(-25,-93)
                c.curve_to(-39,-235,-43,y+124,-31,y+41)
                fin(c,'34323f' if not far else '272530',5)
                poly(c,[(26,y-12),(32,y+17),(17,y+119),(10,-84),(-2,-101),(0,y+28)],col,0)
                line(c,[(-29,y+20),(-8,y+34),(25,y+26)],'211f28',6)
                line(c,[(-31,y+43),(9,y+55),(-15,y+65)],'24212e',5)
                line(c,[(-19,y-10),(1,y-19),(22,y-11)],'615e6b',7)
                line(c,[(-26,-90),(18,-79),(-25,-67)],'23212b',5)
                oval(c,22,-28,62,26,'24232b',5)
                box(c,-40,-19,125,17,'14131a',7,3)
                line(c,[(13,-43),(44,-40),(61,-31)],'54505b',6)
