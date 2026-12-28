"""Sister cast. Import once per worker before constructing the height table."""
from math import sin,cos,atan2,pi,hypot
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect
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
register('LBEN',1.14,light,'ben','49291e','2879dc','tee',build=dict(head_scale=1.21,leg_len_ratio=.315,shoulder_w=.237,hip_w=.21,arm_thick=.067,leg_thick=.052,neck=.005),shoes='fff9f2',iris='3b7ad8')
for n,h,k,l in [('ROSIE4',.885,1.35,.27),('ROSIE7',1.21,1.18,.32),('ROSIE10',1.38,1.1,.343),('ROSIE',1.55,1,.37)]:
    register(n,h,'f1c7a3','puffs','593024','ee7fb0','overalls' if h<1 else 'hoodie','X9:kid:f',
             dict(head_scale=k,leg_len_ratio=l,neck=.005,shoulder_w=.205,hip_w=.215,belly=k-1,arm_thick=.064,leg_thick=.066),pants='994664' if h<1 else '514048')
register('MAYOR',1.69,'a56545','sidep','eee4ce','fffaf0','suit','X45:elder:m',wide,pants='eee6db')
register('PIANO',1.8,light,'granny','eee6df','c092ca','dress','X34:elder:f',glasses=True)
register('UNCLE',1.74,'b67149','crew','43312b','eca94c','stripe',build=wide)
register('STRONG',2.04,'cb8962','crew','412228','d34447','stripe',build=dict(wide,shoulder_w=.415,arm_thick=.137,belly=.18))
register('BAKER',1.76,'ce8e61','curlytop','4b3026','fbebce','apron',build=wide,hat='chef')
register('TEACHER',1.65,'b57455','knot','402627','bd4b68','dress','X24:adult:f')
register('POLICEMAN',1.8,'efbc8d','crew','562e20','495948','shirt',hat='police',hat_col='495948')
KIDS=tuple('KID%d'%i for i in range(1,12))
for i,n in enumerate(KIDS):
    register(n,1.02+.044*((i*7)%11),('cc9167','f1c598','a66845','e9ac82')[i%4],
        ('crew','afro','sidep','knot','curlytop','pixie')[i%6],('4e2920','251b1d','ac522d')[i%3],
        ('ffc43c','df553e','86ba64','aa70ac','fb9454','479781','f77a88')[i%7],
        ('stripe','tee','overalls')[i%3],f'X{i+5}:kid:{"fm"[i%2]}',dict(head_scale=1.17,leg_len_ratio=.316),red_nose=i==10)
K._spec.cache_clear()
TOWN=K.crowd(18,64,ages=('adult','elder','teen'))
def ages(age=17):
    b,s,r={7:('LBEN',1,'ROSIE4'),10:('LBEN',1.14,'ROSIE7'),12:('BEN',.86,'ROSIE10'),13:('BEN',.896,'ROSIE10'),17:('BEN',1,'ROSIE')}[age]
    return b,s,r

def whistle(c,x,y,w=36,d=1):
    c.save();c.translate(x,y);c.scale(d*w/40,w/40)
    box(c,-10,-6,32,13,'f4a52a',3,2)
    oval(c,-7,1,12,12,'ffce44',2);oval(c,-7,1,6,6,'c5712b',1)
    line(c,[(-12,-6),(-7,-8)],'fffada',3);rect(c,8,-6,5,5,'5c3626')
    c.restore()

if not hasattr(K,'_si_original'): K._si_original=K._garment
def garment(c,ch,p,b,f,w,v,top,bot):
    K._si_original(c,ch,p,b,f,w,v,top,bot)
    if p['_back']:return
    n=p['_who']
    c.save();c.translate(f*w*.44,top);c.scale(.001,.001)
    if p.get('cord',n.startswith('ROSIE')):
        z=130+14*sin(p['_t']*6)
        line(c,[(-46,20),(7,z),(47,20)],'985525',12)
        line(c,[(-46,20),(7,z),(47,20)],'ffdd47',7)
        whistle(c,7,z,126 if n=='ROSIE4' else 82,1 if f>=0 else -1)
    if n=='MAYOR':
        c.translate(0,139);c.rotate(1.06)
        box(c,-139,-27,278,54,'ac3047',6,3)
        label(c,'GLADYS 100',0,0,34,'ffe6a2')
    c.restore()
K._garment=garment

def person(c,who,x,y,t=0,d=1,s=1,move='idle',**over):
    p=M.pose(move,t,d,who);p.update(over)
    if who=='PIANO':p.update(emo='neutral',mouth=0)
    return finish(c,K.draw(c,who,x,y,p,t,s),p)

def piggyback(c,x,y,t=0,d=1,s=1,age=17,rider=None,move='walk',pose=None,ben=None,girl=None):
    """World feet supplied by caller. Returns (carrier, passenger)."""
    b,k,r=ages(age);r=rider or r
    if r in ('two','five','family','eleven'):return load(c,x,y,t,d,s,r,move)
    H=K.height(b,s*k);R=K.height(r,s)
    p=dict(pose) if pose is not None else M.pose('walk' if move=='steps' else move,t,d,b)
    if move=='steps':
        p['ankles']={a:(u,v-1.1*max(0,-v-.039)) for a,(u,v) in p['ankles'].items()}
    z=p.get('root_y',0)
    p.update(lean=.28*d,motion_yaw=1.22*d,face_yaw=.67*d,emo='focused')
    p.update(ben or {})
    # Lock the two knees to the palms and hug the collar on both sides.
    dx=-.104*d;hy=z-.475
    X=x+dx*H;Y=y+hy*H+R*K.CAST[r]['body']['leg_len_ratio']
    def local(u,v):return ((u*d-dx)*H/R,(z+v-hy)*H/R-K.CAST[r]['body']['leg_len_ratio'])
    a='lr' if d==1 else 'rl'
    knee={a[0]:-.048,a[1]:.046}
    p['reach']={l:(d*u,z-.384) for l,u in knee.items()}
    q=dict(motion_yaw=1.36*d,face_yaw=.62*d,lean=(-.51 if r=='PIANO' else -.31)*d,no_shadow=True,_mq_air=True,
           emo='neutral' if r=='PIANO' else 'smile',knees={l:local(u,-.418) for l,u in knee.items()},
           ankles={l:local(u-.108+.022*sin(t*8),-.251) for l,u in knee.items()},
           reach={a[0]:local(.118,-.59),a[1]:local(.109,-.599)})
    if ben and 'reach' in ben:p['reach']=ben['reach']
    q.update(girl or {})
    rr=K.draw(c,r,X,Y,q,t,s)
    rb=K.draw(c,b,x,y,p,t,s*k)
    if not (ben and 'reach' in ben):
        M.redraw_leg(c,r,rr,a[0],d*.9)
        A.redraw_arm(c,b,rb,a[0])
    finish(c,rb,p)
    A.redraw_arm(c,r,rr,a[0])
    return rb,rr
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

def finish(c,r,p):
    if p.get('summer') or r['who']=='LBEN':
        H=r['h']
        for _,e,w,front in r['arms']:
            if not front:continue
            a=tuple(.88*i+.12*j for i,j in zip(e,w))
            line(c,[a,w],'59332e',.052*H);line(c,[a,w],light,.046*H)
            line(c,[e,a],'1d478a',.067*H);line(c,[e,a],'5296ea',.058*H)
    return r

def clamp(u):return max(0,min(1,u))
def smooth(u):
    u=clamp(u);return u*u*(3-2*u)

def lava(c,u,x=640,end=1680,y=855,s=1,age=17,rider=None,miss=False,rise=0,runup=525,**kw):
    """Normalized action. x/end are platform edges. Move camera with returned rigs."""
    d=1 if end>x else -1
    b,k,_=ages(age);H=K.height(b,s*k)
    u=clamp(u);a=clamp((u-.32)/.53);land=clamp((u-.85)/.15)
    dist=runup*(1-(u/.32)**1.45) if u<.32 else 0
    t=3.56-dist/(H*1.84423)
    p=M.pose('run',t,d,b)
    X=x-d*(dist+.04*H)
    Y=y-rise*a
    if u>=.32:
        # Keep the planted ankle still while weight rolls forward over it.
        toe=end+d*H*(-.205 if miss else .142)
        sweep=.145*(1-smooth(land))
        X=(1-a)*X+a*(toe-d*sweep*H)
        Y-=4*a*(1-a)*min(.68*H,abs(end-x)*.26)
        k0=smooth(a*5)
        near,far=('l','r') if d>0 else ('r','l')
        if k0<1 and not rider:
            start=A.probe(b,0,0,p,t,s*k)['hands']
        for lab,dx,dy in [(near,sweep+.099*sin(pi*a),-.0385-.155*sin(pi*a)),(far,-.195,-.18-.062*sin(pi*a))]:
            ox,oy=p['ankles'][lab]
            p['ankles'][lab]=(ox*(1-k0)+d*dx*k0,oy*(1-k0)+dy*k0)
        p.update(root_y=p['root_y']*(1-k0)+.087*sin(pi*land),foot_roll={far:d*.64*k0},
                 _mq_air=a<1,no_shadow=a<1,stance=() if a<1 else (near,),
                 reach={near:(d*.338,-.693+.21*land),far:(-d*.245,-.47)},emo='focused')
        if k0<1 and not rider:
            for lab,goal in p['reach'].items():
                p['reach'][lab]=tuple((1-k0)*v/H+k0*w for v,w in zip(start[lab],goal))
        t+=a*.8+land*.23
    if rider:return piggyback(c,X,Y,t,d,s,age,rider,pose=p,**kw)
    p.update(kw.get('ben',{}))
    return finish(c,K.draw(c,b,X,Y,p,t,s*k),p),None

def load(c,x,y,t=0,d=1,s=1,kind='two',move='run'):
    H=K.height('BEN',s);p=M.pose(move,t,d,'BEN')
    z=p.get('root_y',0)-1.095
    p.update(reach={'l':(-.155,z),'r':(.21,z)},motion_yaw=.48*d,lean=.04*d,emo='focused')
    deck=y+H*(z-.052)
    crew={'two':TOWN[:2],'five':TOWN[:5],'family':[TOWN[6],'X53:kid:f',TOWN[9]],'eleven':KIDS}[kind]
    sofa=kind=='family'
    pitch=(.302 if kind=='eleven' else .384)*H
    W=len(crew)*pitch+.12*H
    def board(y0,h,col):
        box(c,x-W/2,deck+y0*H,W,h*H,col,.026*H,.007*H)
    for side in (-1,1):
        X=x+side*(W/2-.11*H)
        oval(c,X,deck+.087*H,.077*H,.077*H,'503747',2)
        oval(c,X,deck+.087*H,.037*H,.037*H,'edac54',2)
    board(0,.084,'ac553e');board(.01,.027,'f4bb6b')
    if sofa:
        board(-.57,.56,'984055');board(-.29,.27,'db675c');board(-.29,.089,'ff9980')
    rigs=[]
    for i,n in enumerate(crew):
        X=x+pitch*(i-(len(crew)-1)/2)
        q=M.pose('sofa' if sofa else 'idle',t+i*.31,d,n)
        q.update(no_shadow=True,_mq_air=True,emo=('scared','surprise','focused')[i%3],motion_yaw=(-.26 if i%3 else .36)*d,face_roll=.095*sin(i*8+t),reach={'l':(-.115,-.29),'r':(.106,-.29-.32*(i%3==1))})
        Y=deck
        if sofa:
            q.pop('reach',None)
            Y=deck-.29*H-K.hip_of(n,0,0,K.height(n,s),q)[1]
            q["ankles"]={l:(u,(deck-Y)/K.height(n,s)-.0385 if i!=1 else v) for l,(u,v) in q['ankles'].items()}
        rigs.append(K.draw(c,n,X,Y,q,t,s))
    if not sofa:
        for side in (-1,1):
            X=x+side*(W/2-.025*H)
            line(c,[(X,deck),(X,deck-.28*H)],'6c4036',.032*H)
        board(-.28,.038,'ce7951')
    else:
        for side in (-1,1):
            X=x+side*(W/2-.03*H)
            oval(c,X,deck+.08*H,.045*H,.086*H,'edb273',2)
            box(c,X-.079*H,deck+.1*H,.158*H,.193*H,'dd9649',9,2)
    return K.draw(c,'BEN',x,y,p,t,s),rigs

def stairs(c,step,d=1,s=1,age=17,x=1685,y=1007,dx=70,dy=-30,**kw):
    """si_steps+side. Step 1..9, one interval per footfall, x/y at tread zero."""
    b,k,_=ages(age);H=K.height(b,k*s)
    n=int(step);u=step-n
    hub=step-.5
    X=x+d*hub*dx;Y=y+hub*dy
    p=M.pose('walk',step*.545,d,b)
    plant,swing=('l','r') if n%2 else ('r','l')
    def ankle(j,lift=0):
        return d*(j-hub)*dx/H,(j-hub)*dy/H-.0385-lift/H
    p.update(ankles={plant:ankle(n),swing:ankle(n-1+2*smooth(u),abs(dy)*1.48*sin(pi*u))},
             no_shadow=True,foot_roll={},root_y=.052-.022*sin(pi*u),stance=(plant,),travel=d*hub*dx/H)
    oval(c,x+d*n*dx,y+n*dy,.07*H,.01*H,"412638",0,.23)
    return piggyback(c,X,Y,step*.545,d,s,age,pose=p,**kw)

def _growth():
    def row(c,d,w,h):
        line(c,[(0,h-18),(w,h-18)],'997877',2)
        for i,a in enumerate((7,10,13,17)):
            b,k,r=ages(a)
            x=195+i*395
            person(c,b,x-91*d,h-18,0,d,k)
            person(c,r,x+91*d,h-18,0,d)
    sheet([1,-1],'growth',row,1,1580,480)
    sheet([(a,d) for d in [1,-1] for a in (7,10,13,17)],'pair',lambda c,i,w,h:piggyback(c,w/2,h-20,.28,i[1],1,i[0],move='steps'),4,395,560)

if __name__=='__main__':
    sheet([(n,d) for n in PEOPLE for d in (1,-1)],'all',lambda c,i,w,h:person(c,i[0],w*.5,h-13,.3,i[1],273/K.height(i[0])),8,200,337)
    _growth()
    sheet([(n,d) for n in ['two','five','family','eleven'] for d in [1,-1]],'cart',lambda c,i,w,h:load(c,w/2,h-11,.21,i[1],.41,i[0]),2,795,448)
    def jump(c,i,w,h):
        u,d,r=i
        c.push_group()
        # tracked close view
        x=120 if d>0 else 590
        a=clamp((u-.32)/.53)
        X=x+d*(470*a-140*max(0,1-(u/.32)**1.45))
        c.translate(w/2-X,h-30-510+4*a*(1-a)*122)
        rb,_=lava(c,u,x,x+d*470,510,.62,rider=r,runup=140)
        if u>=.85:assert abs(min(abs(v-510+.0385*rb['h']) for _,v in rb['ankles'].values()))<.01
        c.pop_group_to_source();c.paint()
    sheet([(u,d,r) for r in [None,'ROSIE'] for d in (1,-1) for u in [.18,.32,.58,.85,.93]],'jump',jump,5,318,370)
    import cairo
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,4,4))
    for d in (-1,1):
        for age in (7,10,13,17):
            for move in ('walk','steps','run'):
                for t in (.02,.19,.36,.53):
                    r,g=piggyback(c,0,0,t,d,1,age,move=move)
                    for lab,(X,Y) in g['knees'].items():
                        u,v=r['hands'][lab]
                        assert abs(X-u)<.001 and abs(v-Y-.034*r['h'])<.001
            for u in (.85,.88,.93,1):
                r,_=lava(c,u,0,1040*d,855,1,age,miss=age<17)
                X,Y=r['ankles']['l' if d>0 else 'r']
                assert abs(X*d-1040-r['h']*(-.205 if age<17 else .142))<.001
                assert abs(Y+.0385*r['h']-855)<.001
    print('96 passenger poses and 32 landings passed')
    def tread(c,i,w,h):
        a,d,u=i
        X=w/2-d*(u-.5)*70
        for j in range(-3,6):
            box(c,X+d*70*j-35, h-60-30*j,70,360,'b46d61',1,1)
        rb,rr=stairs(c,u,d,1,a,x=X,y=h-60)
        n=int(u)
        px,py=rb['ankles']['l' if n%2 else 'r']
        assert abs(px-X-d*n*70)<.01 and abs(py+.0385*rb['h']-(h-60-30*n))<.01
    sheet([(a,d,u) for a in (7,17) for d in (1,-1) for u in (1,1.32,1.66,2)],'stairs',tread,4,396,656)
