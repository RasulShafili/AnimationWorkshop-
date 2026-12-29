"""Bellwater cast. Register before height lookup."""
from math import sin,cos,pi
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect
import la_hands as hands
import ts_things as T

PEOPLE=[]
def register(name,h,skin,hair,hc,top,kind='sweater',base='X18:adult:m',build=None,**kw):
    if name not in K.CAST: K.add(name,base)
    s=K.CAST[name]
    s.update(skin=skin,hair=hair,hair_col=hc,top=top,costume=kind,hat=None,glasses=False,
             skirt=None,scarf=None,pack=None,pants='514048',shoes='503839',sleeve=None,
             brow_col='50322c',iris='694535')
    s.update(kw)
    s['body']=dict(s['body'],height=h,**(build or {}))
    K.HEIGHT[name]=K.M(h)
    PEOPLE.append(name)
light='f2c9a4'
wide=dict(shoulder_w=.31,hip_w=.29,belly=.56,arm_thick=.09,leg_thick=.086)
register('BEN',1.71,light,'ben','49291e','2879dc','hoodie',pants='413e52',shoes='fff9f2',iris='3b7ad8')
register('OMAR',1.68,'a8714c','omar','231a17','3f9a55','hoodie',build=wide,glasses=True)
register('ROSIE',1.55,'f1c7a3','puffs','593024','ee7fb0','hoodie','X9:kid:f',
         dict(head_scale=1,leg_len_ratio=.37,neck=.005,shoulder_w=.205,hip_w=.215,belly=0,arm_thick=.064,leg_thick=.066))
register('BELL',1.69,'955d41','sidep','fff6e2','e26a56','apron','X45:elder:m')
register('IDA',2.04,'f6c298','knot','7d3728','ffba68','overalls','X24:adult:f',
         dict(wide,shoulder_w=.39,arm_thick=.119,leg_thick=.1,hip_w=.33,belly=.3),pants='c43640')
register('SPANNER',1.92,'cb855b','crew','432924','ff9226','hiviz',build=dict(shoulder_w=.19,belly=0,hip_w=.16,arm_thick=.055,leg_thick=.05,leg_len_ratio=.41))
TOWN=K.crowd(24,64,ages=('adult','elder','teen','kid'))
K._spec.cache_clear()

if not hasattr(K,'_ts_original'):K._ts_original=K._garment
def garment(c,ch,p,b,f,w,v,top,bot):
    K._ts_original(c,ch,p,b,f,w,v,top,bot)
    if p['_back']:return
    c.save();c.translate(f*w*.48,top);c.scale(.001,.001)
    if p['_who']=='OMAR' and p.get('cord',True):
        a=12*sin(6*p['_t'])
        line(c,[(-70,12),(a,139),(70,12)],'422b39',9)
        T.dial(c,a,158,.31,'',False)
    if p['_who']=='ROSIE' and p.get('bow'):
        for j in (-1,1):poly(c,[(0,52),(47*j,23),(48*j,78)],'ffdb38',4)
        oval(c,0,51,14,16,'ffa820',4)
    c.restore()
K._garment=garment

# Seated and background actors go through K.draw directly in filmkit.
if not hasattr(K,'_ts_head'):K._ts_head=K._head_wear
def head_wear(c,p,layer):
    K._ts_head(c,p,layer)
    if p['_who']!='BELL' or layer!='front':return
    c.save();c.scale(.01,.01)
    if p.get('cap',True):T.cap(c,0,-89)
    if not p['_back']:
        a=85*sin(1.11*K._theta(p)/.93)
        for j in (-1,1):oval(c,a+j*13,36,17,9,'fffbe6',2)
    c.restore()
K._head_wear=head_wear

def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    k=pose.pop('s',k)
    p=M.pose(move,t,d,who);p.update(pose);p.pop('palms',None)
    view=p.pop('view','front')
    return K.draw(c,who,x,y,p,t,k,view=view)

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


def sides(d):return 'lr' if d>0 else 'rl'
def grip(c,r,*labs):
    for l in labs or 'lr':hands.grasp(c,r['who'],r,l)
    return r

def jam(c,x,y,t=0,d=1,k=1,lunch=False,who='BEN',opened=0,**pose):
    h=K.height(who,k);a,b=sides(d)
    Y=-.52+.007*sin(29*t)*(1-opened)
    X=.118*d
    w=.102 if lunch else .066
    p=dict(motion_yaw=.45*d,face_yaw=.4*d,arms_front=True,look=(.2*d,.92),emo='focused',
           reach={a:(X-w*d,Y+.032),b:(X+w*d,Y-.061-.09*opened)})
    p.update(pose)
    r=person(c,who,x,y,t,d,k,**p)
    T.jar(c,x+h*X,y+h*Y,h*.00091,lunch,opened)
    return grip(c,r)

def pockets(c,x,y,t=0,d=1,k=1,u=1,**pose):
    h=K.height('BEN',k)
    p=dict(motion_yaw=.14*d,face_yaw=.42*d,arms_front=True,emo='sad',
           elbows={'l':(-.146,-.503),'r':(.146,-.503)},
           reach={l:(.007*d+j*(.17-.102*T.ease(u)),-.43-.047*(1-u)) for j,l in zip((-1,1),'lr')})
    p.update(pose)
    r=person(c,'BEN',x,y,t,d,k,**p)
    if u>.61:
        T.at(c,x+.007*d*h,y-.432*h,h/1000)
        box(c,-86,-37,172,76,'206bc4',14,2)
        c.restore()
    return r

def mechanic(c,x,y,t=0,d=1,k=1,**pose):
    h=K.height('SPANNER',k);a,b=sides(d)
    p=dict(motion_yaw=d*.83,arms_front=True,reach={a:(.177*d,-.43),b:(.225*d,-.655)})
    p.update(pose)
    r=person(c,'SPANNER',x,y,t,d,k,**p)
    T.spanner(c,x+.201*d*h,y-.5425*h,k,.21*d)
    return grip(c,r)

def fridge(c,x,y,t=0,d=1,k=1,**pose):
    a,b=sides(d);h=K.height('BEN',k)
    p=dict(motion_yaw=.78*d,emo='shock',reach={b:(.286*d,-.58)},arms_front=True)
    p.update(pose)
    r=person(c,'BEN',x,y,t,d,k,**p)
    T.fridge(c,*r['hands'][b],k,d)
    return grip(c,r,b)

def _lift(d,lift,ground):
    # Ground clearance is set by each vehicle's wheels. Ben squats with his feet planted.
    z=T.ease(lift)
    h=K.height('BEN')
    Y=-ground/h*(1-z)-.955*z
    squat=(.235 if ground<80 else .19)*(1-z)
    elbow=.5*(Y-.646+squat)
    width=.209+.048*sin(pi*z)
    return dict(motion_yaw=.05*d,face_yaw=.28*d,emo='happy',arms_front=True,
                ankles={'l':(-.161,-.039),'r':(.161,-.039)},root_y=squat,
                elbows={l:(j*(.173+.071*sin(pi*z)),elbow) for j,l in zip((-1,1),'lr')},
                reach={'l':(-width,Y),'r':(width,Y)})

def truck(c,x,y,t=0,d=1,k=1,reach=1,cat=True,ball=True,lift=None,**pose):
    h=K.height('BEN',k);a,b=sides(d)
    z=T.ease(reach)
    # Scoop with the free hand as his knees fold. The chassis stays behind the hair silhouette.
    p=dict(motion_yaw=.12*d,face_yaw=.6*d,lean=(.23+.51*z)*d,root_y=.144*z,
           look=(.6*d,.92),emo='focused',
           reach={a:((-.139+.199*z)*d,-.95+.213*z),b:((.262+.122*z)*d,-.382+.29*z)},
           elbows={a:((-.143+.151*z)*d,-.791+.219*z)},arms_front=True,
           ankles={a:(-.146*d,-.039),b:(.15*d,-.039)})
    if not ball and cat:
        p['reach'][b]=((.262+.15*z)*d,-.382+.206*z)
    if lift is not None:p=_lift(d,lift,102)
    p.update(pose)
    X,Y=p['reach'][a]
    T.pickup(c,x+(X*h if lift is None else 0),y+Y*h-5*k,k,d)
    r=person(c,'BEN',x,y,t,d,k,**p)
    if ball:T.ball(c,x+.413*d*h,y,k)
    if cat:T.cat(c,x+(.686 if ball else .508)*d*h,y,k,-d,t)
    return grip(c,r,a,b)

def car(c,x,y,t=0,d=1,k=1,turn=0,lift=1,**pose):
    h=K.height('BEN',k)
    p=_lift(d,lift,45)
    p.update(pose)
    z=cos(pi*turn)
    c.save();c.translate(x,y+h*p["reach"]["l"][1]);c.scale(.55+.45*abs(z),1)
    box(c,-227*k,-107*k,454*k,100*k,'322e38',13*k,4*k)
    if abs(z)<.2:
        c.scale(1.5,1)
        # Keep the front tyres but clip the library ground shadow from the aerial turn.
        c.rectangle(-410*k,-500*k,820*k,514*k)
        for side in (-1,1):c.rectangle((187*side-33)*k,14*k,66*k,31*k)
        c.clip()
        OB.car(c,0,45*k,K.PPM*k,view='front',col='db4135')
    else:
        OB.car(c,0,45*k,K.PPM*k,view='side' if abs(z)>.71 else '3/4',d=d if z>=0 else -d,colour='red')
    c.restore()
    return grip(c,person(c,'BEN',x,y,t,d,k,**p))

def piano(c,x,y,t=0,d=1,k=1,move='walk',**pose):
    h=K.height('BEN',k);a,b=sides(d)
    p=M.pose(move,t,d,'BEN');z=p.get('root_y',0)
    p.update(lean=.45*d,motion_yaw=1.28*d,face_yaw=.78*d,emo='focused',
             elbows={a:(.006*d,z-.535),b:(.04*d,z-.535)},
             reach={a:(-.112*d,z-.504),b:(-.06*d,z-.501)})
    p.update(pose)
    OB.piano(c,x-.509*d*h,y+(z-.608)*h,K.PPM*k,d=d,at='base',rot=.23*d)
    r=K.draw(c,'BEN',x,y,p,t,k)
    return grip(c,r,a)

def throw(c,x,y,t=0,d=1,k=1,u=0,**pose):
    h=K.height('BEN',k)
    z=T.ease(u/.29);v=max(0,(u-.29)/.71)
    p=dict(motion_yaw=.05*d,arms_front=True,emo='focused',look=(.2*d,-1),
           reach={l:(j*(.235-.035*z),-.462-.486*z) for j,l in zip((-1,1),'lr')})
    p['elbows']={l:(j*(.176+.015*z),-.501-.275*z) for j,l in zip((-1,1),'lr')}
    p.update(pose)
    r=person(c,'BEN',x,y,t,d,k,**p)
    T.at(c,x+v*h*d,y-h*(.486+.48*z+3.1*v),k,d,1.57+v*3)
    poly(c,[(-35,207),(-22,-394),(18,-394),(34,207)],'86533b',5)
    for i in range(4):line(c,[(i*12-20,173),(i*10-17,-324)],'b4774b',4)
    oval(c,0,207,34,13,'f4c684',4)
    for i in range(9):
        X=111*sin(i*2.4);Y=-499+126*cos(i*2.4)
        oval(c,X,Y,121,108,('578748','78ad49','a1c64d')[i%3],4)
    c.restore()
    return grip(c,r) if not v else r

def bear(c,x,y,t=0,d=1,k=1,drop=0,who='BEN',move='idle',**pose):
    h=K.height(who,k);a,b=sides(d)
    p=M.pose(move,t,d,who);z=p.get('root_y',0)
    p.update(motion_yaw=.95*d,face_yaw=.61*d,emo='happy',
             reach={a:((.131 if who=='IDA' else .173)*d,z-.424),b:(.316*d,z-.498)})
    if drop:p['reach']={l:(X*(1-.74*drop),Y+(.047 if l==a else -.02)*drop) for l,(X,Y) in p['reach'].items()}
    p.update(pose)
    r=K.draw(c,who,x,y,p,t,k)
    T.bear(c,x+d*((.507 if who=='IDA' else .551)*h+64*k*drop),y+(z-.215)*h*(1-drop**2),k,d)
    M.redraw_arm(c,who,r,a)
    return r

def wrestle(c,x,y,t=0,d=1,k=1,u=0,ben=None,ida=None,released=False):
    """Table centre on floor. Ben sits on -d side."""
    rigs=[]
    z=T.ease(u)
    for who,j,dx,over in [('BEN',d,123,ben),('IDA',-d,144,ida)]:
        h=K.height(who);a,b=sides(j)
        X=x-dx*j*k
        T.at(c,X,y,k,j)
        sy=-M.seat_top(who)*h
        for i in (-47,37):box(c,i-7,sy,14,-sy,'874438',4)
        box(c,-63,sy-140,17,149,'a8503c',7)
        box(c,-70,sy,139,17,'d78740',5)
        c.restore()
        if released and who=="IDA":continue
        p=M.sit(t,j,who,yaw=1.39)
        p.update(emo='focused' if j==d else ('shock' if u>.5 else 'smile'),lean=j*(.23+.13*z*(1 if j==d else -1)),
                 face_yaw=.74*j,look=(j*.48,.53),arms_front=True,
                 reach={a:((dx*j+d*56*z-j*12)/h,(-222+47*z)/h),b:(j*61/h,-159/h)},
                 elbows={a:((dx-(40-16*z if j==d else 67+25*z))*j/h,(-171 if j==d else -189)/h)})
        p.update(over or {})
        r=K.draw(c,who,X,y,p,t,k)
        r.update(pose=p,seat=(X-70*k,X+69*k,y+k*sy))
        rigs.append((r,a,b))
    T.at(c,x,y,k)
    for i in (-85,85):box(c,i-9,-140,18,140,'8b4533',4)
    box(c,-107,-157,214,38,'af3435',8,4)
    box(c,-114,-162,228,16,'ffbf45',6,3)
    c.restore()
    for r,a,b in rigs:
        grip(c,r,b)
        M.redraw_arm(c,r['who'],r,a)
    grip(c,rigs[0][0],rigs[0][1])
    return tuple(r for r,a,b in rigs)

def brace(c,x,y,t=0,d=1,k=1,view='side',slide=0,uphill=False,**pose):
    """Side contact x+d*.433H. Tracks extend towards d when forced backwards."""
    h=K.height('BEN',k);a,b=sides(d)
    side=view=='side'
    p=M.pose('walk' if uphill else 'idle',t,d,'BEN')
    if not uphill:p.update(ankles={a:(-.215*d,-.039),b:(.12*d,-.039)})
    p.update(lean=d*(.425 if side else .09),root_y=p.get('root_y',0)+.059,
             motion_yaw=1.27*d if side else .08*d,face_yaw=.78*d if side else .18*d,
             emo='focused',arms_front=view!='back',look=(.45*d,-.38),
             reach={a:(.433*d,-.49),b:(.433*d,-.602)} if side else
                   {a:(-.23*d,-.65),b:(.23*d,-.65)})
    p.update(pose)
    if slide and not uphill:
        for j,l in enumerate((a,b)):
            X=x+h*p['ankles'][l][0];Y=y-(1+8*j)*k
            line(c,[(X,Y),(X+slide*d*h,Y)],'553645',10*k,.72)
            for i in range(11):
                oval(c,X+d*k*(14+i*6),Y-k*(6+21*abs(sin(i+13*t))),k*(6-i*.32),k*4,'f4d4a0',0,.65)
    r=K.draw(c,'BEN',x,y,p,t,k,view='back' if view=='back' else 'front')
    grip(c,r)
    return r

def rescue(c,x,y,t=0,d=1,k=1,u=0,ida=False,ben=None,rosie=None,iron=None):
    """Tower opening. Ben's foot origin. Caller paints ledge at y."""
    z=T.ease(u);a,b=sides(d)
    H=K.height('BEN');R=K.height('ROSIE');I=K.height('IDA')
    X=x-d*k*64*z
    Y=y
    rx=X+d*k*(328-77*z)
    gx=X+d*k*(208-66*z)
    gy=y+k*(-215-29*z+2*sin(t*29)*(1-z))
    if ben and 'lean' in ben:
        shift=max(0,.79-.48*z-ben['lean']*d)
        gx-=78*shift*d*k
        gy-=78*shift*k
    def reach(X,Y,h,l=0,v=0):return ((gx-X)/k/h+l*d/h,((gy-Y)/k+v)/h)
    q=dict(motion_yaw=-d*.69,face_yaw=-d*.62,emo='scared',look=(-d*.6,-.7),arms_front=True,
           reach={a:reach(rx,Y,R,6,3),b:(d*.244,-.429)},elbows={b:(d*.166,-.552)},
           ankles={a:(-.115*d,-.037),b:(.131*d,-.128-.061*(1-z))},no_shadow=True)
    q.update(rosie or {})
    rr=person(c,'ROSIE',rx,Y,t,-d,k,**q)
    # White sock on the ledge, the other shoe is still on.
    ax,ay=rr['ankles'][a]
    T.at(c,ax,ay,R*k/1000,-d)
    box(c,-33,-41,66,57,'fff4de',12,3)
    box(c,-45,-14,134,50,'fff4de',22,4)
    line(c,[(-29,-30),(29,-30)],'df608c',7)
    c.restore()
    p=dict(motion_yaw=d*1.19,face_yaw=d*.72,lean=d*(.79-.48*z),emo='focused',
           arms_front=True,look=(d*.6,.65),reach={b:reach(X,y,H,-6,-2),a:(-.089*d,-.445)},
           ankles={a:(-.195*d,-.039),b:(.123*d,-.039)})
    # A shot may start the reaching arm away from Rosie. Settle onto the shared
    # contact as soon as that hand enters the catch region.
    catch=p['reach'][b]
    p.update(ben or {})
    if ben and 'reach' in ben:
        tx,ty=p['reach'].get(b,catch)
        lock=T.ease((tx*d-.22)/.18)
        p['reach']={**p['reach'],b:(tx+(catch[0]-tx)*lock,ty+(catch[1]-ty)*lock)}

    ri=None
    if ida:
        ix=X-(61+40*z)*d*k
        q=dict(motion_yaw=1.24*d,face_yaw=.78*d,lean=(.575-.22*z)*d,head_x=-.069*d*z,emo='focused',arms_front=True,
               reach={b:reach(ix,y,I,-33,5),a:(.186*d,-.54)},
               ankles={a:(-.21*d,-.039),b:(.103*d,-.039)})
        q.update(iron or {})
        ri=person(c,'IDA',ix,y,t,d,k,**q)
    rb=person(c,'BEN',X,y,t,d,k,**p)
    if ri:
        grip(c,ri,b)
    grip(c,rb,b)
    return rb,rr,ri

def review(group):
    """Deterministic two-facing pose and contact strips, one group per invocation."""
    groups={
        'extra':[('kitty',.77,33),('rosie',1.1,0),('applause',.96,0)],
        'lift':[('pickup',.55,0),('auto',.57,0),('front',.66,0),('ida_bear',.96,182)],
        'cast':[(n,1,0) for n in PEOPLE],
        'small':[('jam',1.24,0),('lunch',1.24,0),('pockets',1.24,0),('clap',1.18,0)],
        'hold':[('mechanic',1.03,0),('fridge',1,90),('piano',1,-165),('bear',.99,153)],
        'big':[('truck',.54,-61),('car',.59,0),('throw',.62,145)],
        'action':[('wrestle',1.32,0),('rescue',1.12,147),('ida',1.06,67)],
        'push':[(v,1.18,41) for v in ('side','face','back','uphill')],
    }
    strip=group.endswith('_strip')
    items=groups[group.split('_')[0]]
    def paint(c,item,w,h):
        (n,k,off),d,u=item
        k*=(.49 if n in ("truck","car","throw","ida","rescue","pickup","auto","piano","ida_bear") else .63) if strip else 1
        X=w/2-off*d*k;Y=h-27
        if n in ('rescue','ida'):
            Y-=12*k
            rect(c,0,Y,w,8,'937561')
        args=(c,X,Y,.19+u*.37,d,k)
        if n=='kitty':truck(*args,reach=1,ball=False)
        elif n=='rosie':jam(*args,who='ROSIE',opened=u)
        elif n=='applause':person(c,'IDA',X,Y,u/3.8,d,k,move='clap')
        elif n=='pickup':truck(*args,lift=u,cat=False,ball=False)
        elif n=='auto':car(*args,lift=u)
        elif n=='front':car(*args,turn=.5)
        elif n=='ida_bear':bear(*args,who='IDA',move='walk')
        elif n in PEOPLE:person(c,n,*args[1:],bow=True)
        elif n=='clap':person(c,'BEN',X,Y,u/3.8,d,k,move='clap')
        elif n=='lunch':jam(*args,lunch=True)
        elif n=='jam':jam(*args)
        elif n=='bear':bear(*args,drop=u)
        elif n=='truck':truck(*args,reach=u)
        elif n=='car':car(*args,turn=u)
        elif n=='throw':throw(*args,u=u*.32)
        elif n in ('rescue','ida'):rescue(*args,u=u,ida=n=='ida')
        elif n in ('side','face','back','uphill'):brace(*args,view='side' if n=='uphill' else n,uphill=n=='uphill',slide=.3)
        elif n in ('pockets','wrestle'):globals()[n](*args,u=u)
        else:globals()[n](*args)
    vals=(0,.33,.66,1) if strip else (0,)
    rows=[(i,d,u if strip else (1 if i[0] in ('pockets','truck') else 0)) for i in items for d in (1,-1) for u in vals]
    sheet(rows,group,paint,4 if strip else 2,400 if strip else 790,420 if strip else 670)
if __name__=='__main__':
    import sys
    for name in sys.argv[1:]:review(name)
