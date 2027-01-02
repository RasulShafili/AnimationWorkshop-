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

# Dimensions from the film bible. Never mutate the body shared with an extra.
child=dict(head_scale=1.08,leg_len_ratio=.354,neck=.006,shoulder_w=.215,hip_w=.21,belly=.045,arm_thick=.063,leg_thick=.061)
brown='442921'
register('RUFUS',2.,'f3c39e','ben+beard',brown,'b3262e','plain',build=dict(wide,head_scale=.92,leg_len_ratio=.422,belly=.22,posture=0),iris='637e90',brow_k=1.65,shoes='53332d',male=True)
register('BEN',1.28,'f9cfa9','ben',brown,'2879dc','hoodie',build=child,loose=False,pants='393443',iris='637e90',shoes='fffdf5')
register('BERTRAM',1.78,'fac4a0','sidep','f8eee2','fff3d9','plain','X9:elder:m',dict(wide,belly=1.12,hip_w=.36,leg_len_ratio=.34,posture=0),brow_col='fff4e3',shoes='654333')
register('MUM',1.66,light,'braid','6b3828','ffefd1','cardigan','X32:adult:f',skirt='274d3b',pants='344134',shoes='653c29')
register('BO',1.45,'885034','curlytop','2b1b1b','ffefcf','jacket','X4:kid:m',dict(child,belly=.35,hip_w=.24))
register('RUBY',1.42,'b87350','puffs','281c21','bf3038','plain','X17:kid:f',child,shoes='59322c')
register('GIRL',1.05,light,'wavybob','804525','fabb33','plain','X7:kid:f',dict(child,head_scale=1.15))
register('RUFUS_YOUNG',1.55,'f3c39e','ben',brown,'ffefd5','jacket','X40:teen:m',iris='637e90')
register('ADVISER',1.85,'d4996e','sidep','ece4d5','872538','coat','X43:elder:m',dict(shoulder_w=.19,hip_w=.16,belly=.01),brow_col='fff9ec',brow_k=1.6)
register('HOTDOG',1.73,'c57d54','curlytop','402721','835336','plain',build=wide)
register('BAKER',1.72,'8e5237','crew','382424','af2532','plain',build=wide)
register('TEACHER',1.65,light,'knot','6a392c','902138','coat','X12:adult:f',glasses=True)
MAIN=PEOPLE[:]
WHITE=[]; RED=[]
for red,team in enumerate((WHITE,RED)):
    for i in range(30):
        name=('RED' if red else 'WHITE')+str(i+1)
        team.append(name)
        kid=i%4==1
        g='mf'[i%3==1]
        register(name,(1.32 if kid else 1.54)+.019*((i*7+red)%(10 if kid else 21)),
                 ('efbf99','ae6846','855136','d99863','f6cead','c48a5a')[(i+red)%6],
                 (('crew','ben','curlytop','sidep') if g=='m' else ('pixie','braid','wavybob','pony'))[i%4],
                 ('452721','27191a','885137','68402e','aa673c')[i%5],
                 (('b3262e','8a1e32','c83a34','962033','701f2f') if red else ('fff3dc','e3caab','faebcf','d8bf9f','f5dfbd'))[i%5],
                 'jacket' if i%2 else 'coat',f"X{i+1}:{'kid' if kid else 'adult'}:{g}",child if kid else None,shoes='573634')
CITY=WHITE+RED
ALIASES={'HOT-DOG MAN':'HOTDOG','HOTDOG_MAN':'HOTDOG','HOT_DOG_MAN':'HOTDOG','HOT_DOG':'HOTDOG','HOTDOGMAN':'HOTDOG'}
for n,v in ALIASES.items():K.CAST[n]=K.CAST[v];K.HEIGHT[n]=K.HEIGHT[v]
K._spec.cache_clear()

def crown(c,gold):
    base,lit,dim=('e6a536','fff39a','9c551f') if gold else ('777783','e4dcd6','393542')
    with at(c,0,-.78,.001):
        h=1130 if gold else 760
        poly(c,[(-860,-h),(-430,-310),(-275,-h+50),(0,-320),(275,-h+50),(430,-310),(860,-h),(755,88),(0,155),(-755,88)],base,39)
        poly(c,[(-810,-h+96),(-465,-280),(-650,-94)],lit,0)
        poly(c,[(800,-h+107),(731,66),(332,104)],dim,0)
        line(c,[(-762,-109),(0,-53),(762,-109)],dim,72)
        line(c,[(-760,-136),(0,-80),(760,-136)],lit,20)
        for i in range(-2,3):oval(c,i*302,41-17*abs(i),38,38,lit,12)

def helmet(c,u,dark=False,dent=False,back=False):
    col='453841' if dark else 'fff5df'
    trim='8d7971' if dark else 'c9ae88'
    with at(c,0,0,.001):
        if not back:line(c,[(-948,-552),(-786,628),(-354,926),(0,1010),(354,926),(786,628),(948,-552)],'744932',75)
        with at(c,0,-365+814*u,1,.065 if dent else -.07*u):
            # The lower edge slides while the top stays over the hair.
            peak=-1300-767*u
            c.move_to(-1200,-172)
            c.curve_to(-1240,peak+154,-794,peak,0,peak)
            c.curve_to(794,peak,1240,peak+154,1200,-172)
            c.close_path()
            K.I.fill_line(c,K.C(col),32,K.C('79655a' if not dark else '261d21'))
            line(c,[(-390,peak+46),(-520,peak*.76),(-580,peak*.45),(-580,-191)],trim,24)
            if dent:poly(c,[(280,-1250),(439,-879),(773,-1000),(493,-1040)],trim,11)
            box(c,-1235,-295,2470,245,trim,103,30)
            line(c,[(-1120,-225),(1110,-225)],col,56)
            for i in (-1,1):oval(c,i*1000,-143,46,46,col,12)

def adorn(c,n,p,back):
    f=sin(p.get('face_yaw',0))
    if not back:
        with at(c,0,0,.001):
            if n=='ADVISER':
                _,_,expr=K._emo_info(p)
                for q,ex,ey,rx,ry,_ in K.I.eye_geom(p)[1]:
                    y=ey-ry*1.02-.075-expr['brow_up']
                    with at(c,1000*ex,1000*y,1,-q*expr['brow_tilt']*2.4,q):
                        poly(c,[(-174,35),(-153,-56),(149,-58),(308,-12),(75,26)],'fff8e6',10)
            if n=='BERTRAM':
                for q in (-1,1):oval(c,624*q+160*f,283,159,78,'ed8872',0,.42)
            if n=='BERTRAM':
                for q in (-1,1):
                    with at(c,q*241+f*646,339,1,.18*q):oval(c,0,0,254,83,'fff6ea',16)
            if n=='BEN' and p.get('huge'):
                with at(c,720*f,594,1,-.09*f):
                    oval(c,0,0,512,393,'451728',34)
                    oval(c,0,207,336,146,'e9646e',0)
                    box(c,-334,-297,668,112,'fff8dc',52,0)
            if p.get('teary'):
                for q,ex,ey,rx,ry,_ in K.I.eye_geom(p)[1]:
                    oval(c,1000*(ex+.48*q*rx),1000*(ey+.82*ry),71,31,'d9f7ff',6,.86)
            if p.get('wet'):
                for i in (-1,1):
                    for j in range(2):
                        with at(c,i*(830-165*j),-250+720*j):
                            poly(c,[(0,-95),(-41,7),(0,48),(41,7)],'cee2e0',8,.84)
                            oval(c,-9,4,11,17,'ffffff',0)
    if n=='GIRL' and p.get('straw',True):
        with at(c,0,-.48+.76*p.get('slip',1),.001,.09):
            lift=640*p.get("slip",1)
            box(c,-1130,-970-lift,2260,1040+lift,'e7ae57',420,30)
            box(c,-1070,-327,2140,284,'934232',67,25)
            oval(c,0,0,1470,198,'f9ce77',31)
            for i in range(-10,11):line(c,[(126*i,0),(126*i-70,73)],'d79743',16)
    if n in ('HOTDOG','BAKER') and p.get('cap',True):
        with at(c,0,-.8,.001):
            if n=='BAKER':
                for j in (-1,0,1):oval(c,612*j,-390+125*abs(j),513,465,'fff8e7',22)
            box(c,-1040,-354,2080,502,'fff8e7',126,29)
            line(c,[(-937,-101),(937,-101)],'a83629',72)
    if n in ('RUFUS','BERTRAM') and p.get('crown',True):crown(c,n=='BERTRAM')
    u=p.get('helmet',0 if n in WHITE+RED or n in ('BO','RUFUS_YOUNG') else None)
    if u is not None and u is not False:helmet(c,0 if u is True else u,n in RED,n=='BO',back)

if not hasattr(K,'_ek_base'):K._ek_base=K._garment,K._leg_shape
_coat,_leg=K._ek_base
def garment(c,ch,p,b,f,w,v,top,bot):
    n=p['_who']
    if n not in PEOPLE:return _coat(c,ch,p,b,f,w,v,top,bot)
    h=(bot-top)*1000
    x=w*1000
    mid=f*x*.61
    red=n=='RUFUS' and p.get('coat',True)
    if red or n=='BERTRAM':
        with at(c,0,top,.001):
            hem=p.get('hem_length',0 if p.get('_no_hem') else 204)
            a=x+48
            poly(c,[(-x,12),(x,12),(a,h+hem-9),(0,h+hem+8),(-a,h+hem-9)],'8e1925' if red else 'edcf9c',5)
            line(c,[(-a+6,h+hem-22),(0,h+hem-6),(a-6,h+hem-22)],'c65345' if red else 'fff4d7',6)
    _coat(c,ch,p,b,f,w,v,top,bot)
    with at(c,0,top,.001):
        if red:
            for i in range(-5,6):
                oval(c,i*(x+28)/5,51-2*i*i,39,38,'39262b',0)
                oval(c,i*(x+28)/5,38-2*i*i,36,30,'50373a' if i%2 else '463036',0)
        if n=='RUFUS' and not red and p.get('string',True):
            for j in range(7):
                y=h-92+j*10
                line(c,[(-x,y),(0,y+8),(x,y)],'fff5dd',7)
                for i in range(-3,4):oval(c,i*x*.264+6*sin(j*3+i),y+5,5,6,'fff9e4',1)
        if red and not p.get('_no_hem'):
            # Let the front overlap run through the old shirt hem.
            poly(c,[(-v*925,h-15),(v*925,h-15),(a-12,h+hem-32),(-a+12,h+hem-32)],'ae222d',0)
            poly(c,[(-v*900,h-6),(-v*480,h-6),(-a*.63,h+hem-33),(-a+12,h+hem-33)],'9f1c2b',0)
            if not p['_back']:
                line(c,[(mid+20,79),(mid+20,h+hem-25)],'771a25',5)
                line(c,[(mid+25,82),(mid+25,h+hem-30)],'d2433e',3)
                for j in (1,2):oval(c,mid,h+66*j,12,12,'67565a',3)
        if n=='BEN':
            line(c,[(-x*.71,4),(x*.86,h-4)],'d1bcab',44)
            line(c,[(-x*.71,4),(x*.86,h-4)],'fff8eb',36)
        if p['_back']:return
        if n=='RUBY':
            box(c,-x+12,h-87,49,55,'e38558',5,3)
            for i in range(3):line(c,[(-x+17+i*15,h-93),(-x+17+i*15,h-82)],'fff1cf',3)
            if p.get('key',True):
                line(c,[(-x*.67,9),(mid,121),(x*.67,9)],'44232a',6)
                with at(c,mid,126,1,-.19):
                    box(c,-8,12,16,74,'e3af51',4,3)
                    box(c,4,60,26,18,'f8d383',4,3)
                    oval(c,0,0,26,26,'f8d383',4)
                    oval(c,0,0,12,12,'983335',3)
        if n in ('HOTDOG','BAKER'):
            poly(c,[(-x*.4,0),(x*.4,0),(x*.82,h+64),(-x*.82,h+64)],'fff2d4',4)
            box(c,-x*.44,h*.48,x*.88,82,'efe0bf',12,2)
        if n=='MUM':
            poly(c,[(-x*.51,0),(x*.51,0),(x*.33,h),(-x*.33,h)],'2d533d',3)
            for i in range(3):oval(c,x*.55,71+i*61,8,8,'895335',2)
        if red or n=='BERTRAM':
            for j in range(max(0,min(4,int(p.get('buttons',4))))):
                y=99+j*(h-117)/3
                oval(c,mid,y,14,14,'e7a735' if not red else '766669',3)
                oval(c,mid-4,y-4,6,5,'fff1b8',0)
K._garment=garment

def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    who=ALIASES.get(who,who)
    k=pose.pop('s',k)
    a,b=M.lead(d)
    move=move.lower()
    view=pose.pop('view','front')
    base={'backwards':'walk','approach':'walk','sit':'sit_floor','chase':'run','stand_muddy':'get_up'}.get(move,move)
    p=M.pose(base if base in M.MOVES else 'idle',-t if move=='backwards' else t,d,who)
    if who=='RUFUS':
        if not pose.get('coat',True):pose.setdefault('top','593439')
        if base=='idle':p.update(emo='sad')
    if who=='BERTRAM':p.update(upright=True,face_roll=-.14*d,look=(.51*d,-.56))
    mood=pose.pop('mood',move)
    if mood in ('shout','laugh','cry','laughcry','sad','happy','smile','focused','angry','shock'):
        p.update(emo=mood,mouth=.93 if mood in ('shout','laugh','laughcry') else .07)
    stage_pose(p,who,move,t,d,pose)
    if move in ('approach','stretch','sit','sit_floor','reach','arm','tag','chase','tie','crouch','shoe','boots','flat','belly','slide','crawl','pull_flat','lie','creak','frozen','freeze','throw','throw_helmet','pull'):
        fit_arms(who,p,d,move)
    if view=='side' :view='front';p.update(motion_yaw=.98*d,face_yaw=.85*d)
    if view in ('three','three-quarter'):view='front';p.update(motion_yaw=.54*d,face_yaw=.47*d)
    if pose.pop('front',False) or move=='approach':p.update(motion_yaw=0,face_yaw=0,look=(0,.26 if move=='approach' else 0))
    if 'reach' in pose and 'elbows' not in pose:p.pop('elbows',None)
    if 'reach' not in pose and ('la' in pose or 'ra' in pose):
        p['reach']={j:q for j,q in p.get('reach',{}).items() if j+'a' not in pose}
    p.update(pose)
    for key in ('la','ra'):
        if isinstance(p.get(key),(int,float)):p[key]=(p[key],d*.18)
    if p.get('wet') and 'top' not in p:
        col=K.CAST[who]['top']
        p['top']=''.join(f'{round(.78*int(col[i:i+2],16)):02x}' for i in (0,2,4))
    if p.get('root_y',0)>.1 or p.get('sit') or abs(p.get('lean',0))>.64:p['_no_hem']=True
    p.pop('palms',None)
    old=p.get('head_overlay')
    def overlay(ctx):
        adorn(ctx,who,p,view=='back')
        if old:old(ctx)
    p['head_overlay']=overlay
    wear={key:p.pop(key) for key in K.WEAR if key in p}
    token=feet.set((who,p,list(K.I._limb_order(0 if view=='back' else p.get('motion_yaw',0)))))
    c.save()
    if p.get('_no_hem') and not p.get('_rot'):
        H=K.height(who,k)
        c.rectangle(x-2*H,y-2*H,4*H,2.004*H);c.clip()
    try:r=K.draw(c,who,x,y,p,t,k,outfit=p.pop('outfit',None),view=view,**wear)
    finally:c.restore();feet.reset(token)
    extras(c,r,who,p,t,d,move)
    if old:p['head_overlay']=old
    else:p.pop('head_overlay')
    r.update(pose=p,move=base,hand=r['hands'][a])
    hx,hy=r['hand']
    r['contact']=(hx+d*.035*K.hand_size(who)*r['h'],hy)
    capture=speech_rigs.get()
    if capture is not None:capture[who]=r
    return r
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


def review(name,items,d=1,cols=3,w=510,h=600):
    def paint(c,item,w,h):
        n,m,o=item
        low=m in ('flat','belly','crawl','slide','boots','lie','pull_flat')
        H=min(h*(.72 if m in ('chase','run') else .755),w*(.97 if low else .91 if 'throw' in m else 1.06))
        if low:H=.84*w
        if n in CITY and w==248:H=K.height(n,120/K.PPM)
        y=h*.91
        rect(c,0,y,w,h-y,'bba18a')
        line(c,[(0,y),(w,y)],'725644',3)
        if m=='sit':
            for i in range(9):line(c,[(i*w/8,y),(i*w/8-18,h)],'855f44',3)
        o=dict(o)
        person(c,n,w*.5-(.102*d*H if low or m in ('tie','crouch') or 'throw' in m else 0),y,o.pop('t',.33),d,H/K.height(n),m,**o)
        if m=='plates':
            for i in (-1,1):box(c,w*.5+i*w*.37-9,y-.34*H,18,.34*H,'956247',4,3)
            box(c,w*.03,y-.405*H,w*.94,H*.08,'c68c5a',10,3)
            for i in (-1,0,1):
                oval(c,w*(.5+.293*i),y-.405*H,w*.13,w*.031,'fff7e6',3)
                oval(c,w*(.5+.293*i),y-.405*H,w*.09,w*.015,'efdeca',2)
    sheet(items,name,paint,cols,w,h)
if not hasattr(K,'_ek_elements'):K._ek_elements=K._elements
def elements(kind,theta):
    parts=K._ek_elements(kind,theta)
    if kind=='braid':
        result=[]
        plaits=0
        for z,depth,fn,tag in parts:
            if tag=='tie:d0a03e':
                plaits+=1
                if plaits==2 and feet.get() and feet.get()[0]=='MUM':
                    result.pop()
                    continue
                x,y=result[-1][2].spine[-3]
                def tie(c,x=x,y=y):
                    K.I.ell(c,x,y,.113,.055)
                fn,tag=tie,'tie:28503e'
            result.append((z,depth,fn,tag))
        return result
    return parts
K._elements=elements

def cord(c,pts,w=6):
    line(c,pts,'644740',w+3)
    line(c,pts,'fff9e4',w)

def knot(c,x,y,r=1,loops=3):
    with at(c,x,y,r):
        for i in range(loops):
            ang=(-1.1,1.1,0)[i]
            with at(c,0,0,1,ang):
                cord(c,[(10*sin(j*pi/8),-16+16*cos(j*pi/8)) for j in range(17)])
        oval(c,0,0,7,6,'fff8da',2)

feet=ContextVar('ek_feet',default=None)
def shoe(c,thick,ch,hip,kn,an,Hs,lw,side,**kw):
    info=feet.get()
    if not info or not info[2]:return _leg(c,thick,ch,hip,kn,an,Hs,lw,side,**kw)
    n,p,order=info
    l=order.pop(0)
    sock=n=='RUFUS' and p.get('one_boot') and l==p.get('sock_side','l')
    if sock:
        from copy import copy
        ch=copy(ch);ch.shoes=K.C('c5ab8c')
    _leg(c,thick,ch,hip,kn,an,Hs,lw,side,**kw)
    if n=='RUFUS' and not sock:
        with at(c,0,0,.001):
            with at(c,0,-9,1,atan2(kn[0],-kn[1])):
                box(c,-47,-75,94,88,'59362f',13,4)
                box(c,-52,-84,104,26,'794e3e',7,4)
                line(c,[(-32,-49),(-32,-13)],'8b5842',6)
    if n not in ('BEN','GIRL','RUFUS') or sock:return
    with at(c,side*.024,-.005,.001,0,1 if side>=0 else -1):
        if n=='RUFUS' and not p.get('one_boot') and not p.get('lace'):return
        style=p.get('lace','open')
        if l!=p.get('lace_side','r'):style=p.get('other_lace','bow')
        if style in ('open','loose'):
            cord(c,[(0,0),(27,3),(49,37),(83,40),(103,35)],5)
            cord(c,[(0,0),(-13,18),(-28,40),(-61,41)],5)
        elif style:knot(c,0,0,.81,3 if style in ('clover','knot') else 2)
K._leg_shape=shoe

def stage_pose(p,n,m,t,d,o):
    a,b=M.lead(d)
    leg=K.CAST[n]['body']['leg_len_ratio']
    if m in ('sit','sit_floor'):
        p.update(root_y=leg-.03,lean=-.085*d)
        p['reach'][b]=(-d*.129,-.034)
    if m=='approach':
        body=K.CAST[n]['body']
        phase=cos(2*pi*t/(.92+.13*body['belly']))*d
        half=.5*body['shoulder_w']+.042
        p.update(emo='focused',look=(0,.26),motion_yaw=0,face_yaw=0,
                 reach={j:(q*half+.022*phase,-.409-.036*phase*q) for j,q in zip('lr',(-1,1))})
        p['ankles']={j:(s*.089,y) for (j,s),(x,y) in zip(zip('lr',(-1,1)),[p['ankles'][q] for q in 'lr'])}
    if m in ('tie','crouch','shoe','creak'):
        p.update(root_y=leg-.158,lean=1.04*d,face_roll=-.37*d,motion_yaw=1.21*d,face_yaw=.54*d,
                 look=(.19*d,.93),emo='focused',arms_front=True,
                 reach={a:(.464*d,-.075),b:(.364*d,-.068)},
                 ankles={b:(-.22*d,-.078),a:(.14*d,-.0385)},knees={b:(-.025*d,-.043),a:(.19*d,-.205)},
                 foot_roll={b:d*.95,a:0})
        if m=='creak':
            # Both feet plant wide before the back knee descends.
            u=max(0,min(1,o.get('down',t/.97)))
            u=u*u*(3-2*u)
            p.update(lean=(.21*u+.008*sin(t*34)*sin(u*pi))*d,emo='sad',motion_yaw=.17*d,
                     face_roll=d*(-.14+.27*u),root_y=(leg-.158)*u,hem_length=204*(1-u),
                     reach={a:(.245*d,-.38+.126*u),b:(-.245*d,-.38+.126*u)},
                     ankles={a:(.14*d,-.0385),b:(-.19*d,-.0385-.035*u)},
                     knees={a:((.119+.071*u)*d,-.202),b:((-.14+.115*u)*d,-.202+.159*u)},
                     foot_roll={b:d*.95*u})
    if m in ('flat','belly','crawl','lie','boots','slide','pull_flat'):
        crawl=.072*sin(6*t) if m=='crawl' else 0
        p.update(lean=d*1.38,upright=True,head_x=-.052*d,motion_yaw=d*1.22,face_yaw=.76*d,face_roll=-1.15*d,
                 root_y=leg-(.196 if n=='BERTRAM' else .109),look=(d*.84,-.12),
                 ankles={a:(-d*.355,-.057),b:(-d*.337,-.055)},knees={a:(-d*.17,-.061),b:(-d*.17,-.05)},
                 foot_roll={a:d*.35,b:d*.35},reach={a:((.588+crawl)*d,-.078),b:((.518-crawl)*d,-.044)},
                 elbows={a:((.482+crawl*.5)*d,-.093),b:((.411-crawl*.5)*d,-.046)},emo='focused',
                 crown=False,no_shadow=True)
        if n=='RUFUS':
            o.setdefault('coat',False)
            if not o['coat']:o.setdefault('top','593439')
        if m=='crawl':p['travel']=.16*t*d
        if m=='slide':p['travel']=.69*t*d
    if m=='stretch':
        p.update(motion_yaw=.07*d,arms_front=True,emo='shock',reach={a:(.419*d,-.615),b:(-.419*d,-.615)},
                 elbows={a:(.262*d,-.594),b:(-.262*d,-.594)})
    if m in ('reach','tag','arm','chase'):
        p.update(motion_yaw=.95*d,face_yaw=.77*d,reach={a:(d*.391,-.635),b:(-d*.211,-.43)},emo='happy' if m=='chase' else 'focused')
    if m in ('frozen','freeze'):p.update(emo='shock',motion_yaw=.12*d,mouth=.98,reach={a:(.237*d,-.472),b:(-.237*d,-.472)})
    if m in ('pull','string','hold_string','pillow','carry_pillow'):
        p.update(arms_front=True,motion_yaw=.39*d,face_yaw=.61*d,reach={a:(d*.263,-.55),b:(d*.091,-.529)},emo='focused')
        if 'pillow' in m:p.update(motion_yaw=.17*d,reach={a:(d*.171,-.535),b:(-d*.169,-.544)})
        if m=='pull':p.update(lean=-.19*d,reach={a:(d*.246,-.584),b:(d*.146,-.574)})
    if m in ('throw','throw_helmet'):
        u=min(1,max(0,t/.65))
        p.update(arms_front=True,reach={a:((.23+.139*sin(pi*u))*d,-.69-.319*u),b:(-.205*d,-.416)},emo='happy',helmet=False)
    if m=='clap':
        w=.036+.048*(1+cos(17*t))
        p.update(emo='happy',arms_front=True,motion_yaw=.08*d,reach={a:(w*d,-.566),b:(-w*d,-.566)})
    if m=='stand_muddy' and t<.38:
        rest=max(0,1-max(0,t-.05)/.33)
        p['root_y']+=(.015+.5*K.CAST[n]['body']['leg_thick'])*rest
        p['reach'][b]=(p['reach'][b][0],p['reach'][b][1]+.019*rest)
    if m in ('muddy','stand_muddy'):
        p.update(wet=True,muddy=True,crown=False,emo='sad')
    if m in ('trying','hold_tears','teary'):p.update(emo='sad',look=(.1*d,.62),mouth=.035,teary=True)
    if m in ('huge','huge_shout'):p.update(huge=True,emo='shout',mouth=.97,face_yaw=.23*d)
    if m=='plates':p.update(look=(.22*d,.94),emo='sad',face_roll=.26*d)
    if n=='BO' and m in ('idle','eat') and o.get('props',True) and 'reach' not in o and o.get('food',True):
        p.update(food=True,arms_front=True,reach={a:(.212*d,-.68+.021*sin(t*6)),b:(-.165*d,-.396)})
    if n=='ADVISER' and m=='idle' and o.get('props',True) and 'reach' not in o:
        p.update(scroll=True,reach={a:(.246*d,-.555),b:(-.145*d,-.412)},arms_front=True)

def extras(c,r,n,p,t,d,m):
    a,b=M.lead(d)
    H=r['h'];x,y=r['hands'][a];xx,yy=r['hands'][b]
    if p.get('wrist') or p.get('wrist_knot'):
        l=p.get('wrist') if p.get('wrist') in ('l','r') else 'l'
        (u,v),(i,j)=r['hands'][l],r['arms']['lr'.index(l)][1]
        with at(c,u*.76+i*.24,v*.76+j*.24,H/1000,atan2(j-v,i-u)):
            cord(c,[(0,-35),(0,35)],13);knot(c,0,0,1.33)
    if p.get('wet'):
        for pt in [r['collar'],r['hip']]+[arm[1] for arm in r['arms']]:
            with at(c,*pt,H/1000):
                for j in (-1,1):
                    u=j*18; v=11+7*sin(6*t+j)
                    line(c,[(u,-12),(u,v)],'c6dcdf',4,.69)
                    oval(c,u,v,4,6,'dceeed',0,.8)
    if p.get('muddy') or p.get('mud'):
        for (u,v) in list(r['ankles'].values())+[r['collar']]:
            with at(c,u,v,H/1000):
                for i in range(9):oval(c,sin(i*7)*35,-abs(cos(i*5))*39,5+i,9,'805234',0,.82)
    if not p.get('props',True):return
    if m in ('string','hold_string','pull','tie','shoe','crouch'):
        with at(c,x,y,H/1000):
            X,Y=(xx-x)*1000/H,(yy-y)*1000/H
            cord(c,[(X,Y),(X*.5,Y*.5+19),(0,0)],8)
            if m in ('string','hold_string','pull'):
                cord(c,[(0,0),(d*25,70),(d*14,144),(d*29,216)],8)
                for i in range(3):knot(c,d*19,55+66*i,.62)
            else:knot(c,X*.5,Y*.5+19,.79)
        for j in 'lr':LH.grasp(c,n,r,j)
    if m in ('pillow','carry_pillow'):
        with at(c,(x+xx)/2,(y+yy)/2,H/1000,atan2(yy-y,xx-x)):
            box(c,-183,-98,366,196,'fff9e7',54,5)
            box(c,-166,-81,332,162,'f6e5cb',39,2)
            for q in (-1,1):line(c,[(q*151,-66),(q*105,-40)],'cdba9d',5)
        for j in 'lr':LH.grasp(c,n,r,j)
    if p.get('food'):
        with at(c,x,y,H/1000,-.62*d):
            box(c,-18,-98,36,159,'ad432d',17,4)
            box(c,-32,-72,64,120,'f4b863',28,4)
            line(c,[(-12,-66),(-11,39)],'954326',10)
            line(c,[(i%2*13-19,-61+i*11) for i in range(8)],'ffdb39',5)
        LH.grasp(c,n,r,a)
    if p.get('scroll'):
        with at(c,x,y,H/1000,.26*d):
            box(c,-26,-147,52,221,'f7dc99',8,4)
            oval(c,0,-142,26,11,'c79858',3)
            box(c,-29,-61,58,19,'ac3033',4,2)
        LH.grasp(c,n,r,a)
    if m in ('throw','throw_helmet'):
        u=max(0,t-.65)
        with at(c,x+d*H*(.062+.48*u),y+H*(.059-.95*u+1.42*u*u),H*.125,u*d*5):
            helmet(c,0,n in RED,back=True)
        if not u:LH.grasp(c,n,r,a)

MOVES='idle approach backwards tie flat crawl reach string shout trying laughcry sit stretch slide creak chase plates run tag frozen boots pull pillow throw_helmet clap stand_muddy huge'.split()
def check(names=MAIN,steps=(.33,)):
    import cairo
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,1,1))
    issues={}
    for n in names:
        for m in MOVES:
            for d in (-1,1):
                for t in steps:
                    r=person(c,n,0,0,t,d,1,m)
                    r.update(x=0,floor=0)
                    for msg in M.rig_issues(r):issues.setdefault(m,{}).setdefault(msg.split()[0],set()).add(n)
    for m,what in issues.items():print(m,' '.join(q+' '+str(len(v))+' '+','.join(sorted(v)[:2]) for q,v in what.items()))
    return issues

def fit_arms(n,p,d,m):
    """Fit authored action targets to each build. Shot-specific reach wins afterwards."""
    body=K.CAST[n]['body']
    yaw=p['motion_yaw']
    f=sin(yaw)
    leg=body['leg_len_ratio']
    hip=p.get('root_y',0)-leg
    lean=p.get('lean',0)+(0 if p.get('upright') else f*body['posture']*.28)
    w=body['shoulder_w']*(.5-.15*f*f)*cos(yaw)
    top=leg-1+.3*body['head_scale']+.041*body['posture']+body['neck']+.036
    p['elbows']={}
    for j,(wx,wy) in p['reach'].items():
        q=1 if j=='r' else -1
        sy=top+q*p.get('shrug',0)
        X=q*w*cos(lean)-sy*sin(lean)
        Y=hip+q*w*sin(lean)+sy*cos(lean)
        if m in ('tie','crouch','shoe','boots','flat','belly','slide','crawl','pull_flat','lie'):
            wx=d*min(d*wx,d*X+max(.001,.328**2-(wy-Y)**2)**.5)
        dx,dy=wx-X,wy-Y
        length=hypot(dx,dy)
        scale=min(1,.324/max(.001,length))
        dx*=scale;dy*=scale
        p['reach'][j]=(X+dx,Y+dy)
        bend=min(.11,max(.001,.166**2-(min(length,.324)*.5)**2)**.5)
        if m=='approach':ex,ey=q*.022,.002
        elif m=='stretch':ex,ey=0,.015
        elif abs(f)<.25:
            ex,ey=q*dy*bend/max(.001,length),-q*dx*bend/max(.001,length)
        else:
            ex,ey=-dy*d*bend/max(.001,length),dx*d*bend/max(.001,length)
            if ey<0:ex*=.19;ey*=.19
        p['elbows'][j]=(X+.5*dx+ex,Y+.5*dy+ey)

def lineup():
    def paint(c,_,w,h):
        y=h-82
        for j in range(1,11):
            yy=y-j*36
            line(c,[(52,yy),(w-8,yy)],'bdaca3',1.3)
            label(c,f'{.2*j:.1f}',26,yy,16)
        rect(c,0,y,w,h-y,'ba9a80')
        for i,n in enumerate(sorted(MAIN,key=K.height)):
            x=(104,207,313,426,540,649,755,871,1005,1159,1301,1441)[i]
            person(c,n,x,y,.23,1 if i<6 else -1,180/K.PPM,front=True,props=False)
            label(c,n,x,y+30,13)
            label(c,f"{K.CAST[n]['body']['height']:.2f} m",x,y+54,18)
    sheet([0],'lineup',paint,1,1550,520)

def side_by_side():
    def paint(c,item,w,h):
        d,v=item
        rect(c,0,h-44,w,44,'bf9b77')
        for n,q in [('BEN',-1),('RUFUS',1)]:
            person(c,n,w*.5+d*q*112,h-44,.22,-d*q,1,front=v=='front',view=v,helmet=0 if n=='BEN' else False)
    sheet([(d,v) for d in (1,-1) for v in ('front','three','side')],'scale',paint,3,510,616)

def proofs():
    lineup();side_by_side()
    review('first',[(n,'idle',dict(view='back')) for n in MAIN],cols=4,w=390,h=480)
    review('actions',[(n,'stand_muddy',dict(t=t,coat=False,one_boot=n=='RUFUS')) for n in ('RUFUS','MUM') for t in (0,.4,.77,1.2)],cols=4,w=390,h=463)
    review('family',[('BERTRAM','creak',dict(t=t,buttons=4-int(t*3))) for t in (0,.3,.7,1)],cols=4,w=393,h=476)
    review('ben',[('BEN','idle',dict(helmet=u,front=True)) for u in (0,.25,.55,1)],cols=4,w=393,h=493)
    review('rufus',[('RUFUS','approach',dict(t=t)) for t in (0,.19,.43,.68)],cols=4,w=393,h=498)
    review('details',[(n,'idle',o) for n,o in [('GIRL',dict(slip=0)),('BO',dict(helmet=False)),('RUFUS_YOUNG',dict(helmet=False)),('RUFUS',dict(crown=False,coat=False))]],cols=4,w=393,h=486)
    for d,suffix in [(1,'r'),(-1,'l')]:
        for name,items in [
            ('rufus',[('RUFUS',m,o) for m,o in [('approach',{}),('backwards',{}),('reach',{}),('string',dict(coat=False)),('shout',{}),('trying',{}),('laughcry',dict(crown=False)),('idle',dict(wet=True,coat=False,one_boot=True,crown=False)),('tie',{})]]),
            ('ben',[('BEN',m,o) for m,o in [('idle',dict(helmet=0)),('idle',dict(helmet=.5)),('idle',dict(helmet=1)),('huge_shout',{}),('sit',dict(lace='clover')),('stretch',dict(wrist=True,lace='clover')),('tie',{}),('shout',dict(lace='clover')),('throw_helmet',{})]]),
            ('family',[('BERTRAM',m,{}) for m in ('idle','creak','chase')]+[('MUM',m,{}) for m in ('plates','tie','idle')]),
            ('actions',[(n,m,{}) for n,m in zip(('RUBY','RUFUS_YOUNG','WHITE3','ADVISER','TEACHER','RED1','BO','BAKER','HOTDOG'),('run','tag','frozen','pull','pillow','throw_helmet','clap','stand_muddy','reach'))]),
            ('support',[(n,'idle',{}) for n in MAIN[3:]])]:
            review(name+'_'+suffix,items,d,w=460,h=534)
        review('ground_'+suffix,[(n,m,{}) for n,m in [('RUFUS','flat'),('RUFUS','crawl'),('MUM','flat'),('BERTRAM','flat'),('BEN','slide'),('RUBY','boots')]],d,cols=2,w=710,h=349)
    for team,name in ((WHITE,'white'),(RED,'red')):
        review(name,[(n,'idle',{}) for n in team],cols=6,w=248,h=303)



def contacts():
    """Review only. Use measured hand and ankle centres, independent of the kit."""
    def paint(c,item,w,h):
        d,n,s=item
        y=h-37
        rect(c,0,y,w,37,'b59b7f')
        line(c,[(0,y),(w,y)],'483022',3)
        k=min(1.14,452/K.height(s),502/K.height(n))
        H=K.height(n,k);S=K.height(s,k)
        x=w/2
        if n=='RUBY':
            k=.81;H=K.height(n,k);S=K.height(s,k);x-=.1*d*H
            prev=person(c,s,x+.344*d*S,y,.23,d,k,'flat')
            xx=x-.568*d*H
            reach={j:((a-xx)/H,(b-y)/H+q*.033) for (j,(a,b)),q in zip(prev['ankles'].items(),(-1,1))}
            person(c,n,xx,y,.23,d,k,'boots',reach=reach,head_x=-.105*d,arms_front=True)
            return
        if n=='MUM' and s=='BEN':
            k=.94;H=K.height(n,k);S=K.height(s,k)
            xx=x-.57*d*H
            rect(c,x-.42*S,y-4,.84*S,42,'668984')
            other=person(c,s,x+.42*d*S,y+.536*S,.25,-d,k,'stretch',wrist=M.lead(d)[0],no_shadow=True,lace='clover')
            a,b=M.lead(d)
            u,v=other['hands'][b]
            person(c,n,xx,y,.25,d,k,'flat',reach={a:((u-xx)/H-.041*d,(v-y)/H-.009),b:(.48*d,-.037)},arms_front=True)
            u,v=other['hands'][a]
            person(c,'RUFUS',u+.615*d*K.height('RUFUS',k),y,.25,-d,k,'flat',reach={b:(-.58*d,-.064),a:(-.52*d,-.045)})
            return
        if n=='BERTRAM':
            k=.91;H=K.height(n,k);S=K.height(s,k)
            xx=x-.36*d*H
            other=person(c,s,x+.045*d*S,y,.25,-d,k,'idle')
            u,v=other['arms'][0 if d==1 else 1][0]
            a,b=M.lead(d)
            person(c,n,xx,y,.25,d,k,'tag',reach={a:((u-xx)/H,(v-y)/H),b:(-.183*d,-.425)},arms_front=True,emo='laugh')
            return
        xx=x-.416*d*H
        opts=dict(helmet=0) if s=='BEN' else dict(crown=False,coat=False,one_boot=True) if s=='RUFUS' else {}
        front,back=M.lead(-d)
        partner=person(c,s,x+.258*d*S,y,.24,-d,k,'idle',lace=False,sock_side=back,
            lean=.14*d,ankles={front:(-.237*d,-.0385),back:(.069*d,-.0385)},look=(-d*.35,.84),**opts)
        rig=person(c,n,xx,y,.24,d,k,'tie',props=False,head_x=-.111*d,face_roll=-.47*d,lace='clover' if n=='BEN' else None)
        u,v=partner['ankles'][front]
        u-=d*.021*S;v-=.011*S
        for j,(hx,hy) in rig['hands'].items():
            cord(c,[(u,v),((u+hx)/2,hy+.006*H),(hx,hy)],.008*H)
            LH.grasp(c,n,rig,j)
        knot(c,u,v,.001*S)
    sheet([(d,n,s) for n,s in [('RUFUS','BEN'),('MUM','RUFUS'),('BEN','GIRL')] for d in (-1,1)],'shoes',paint,2,724,568)
    sheet([(d,n,s) for n,s in [('BERTRAM','HOTDOG'),('MUM','BEN'),('RUBY','RUFUS')] for d in (-1,1)],'contact',paint,2,792,525)

if __name__=='__main__':
    proofs()
    contacts()
