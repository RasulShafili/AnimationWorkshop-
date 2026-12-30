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
register('ROSIE',1.55,'f1c7a3','puffs','593024','ee7fb0','hoodie','X9:kid:f',
         dict(head_scale=1,leg_len_ratio=.37,neck=.005,shoulder_w=.205,hip_w=.215,belly=0,arm_thick=.064,leg_thick=.066))
register('MAYOR',1.68,'945536','knot','523437','ffbf25','coat','X24:adult:f',wide,male=False)
register('PIP',1.10,'efbe92','pip','b84d23','ffba36','stripe',cape=dict(col='e83439',len=.51,clasp=None,towel=True),cape_on=True)
register('LUND',1.56,light,'sidep','eee1ce','8c5847','cardigan','X34:elder:f',hat='cap',hat_col='834025',glasses=True)
register('CHAMPION',2.15,'ca8359','crew','48211c','692f44','suit',build=dict(wide,shoulder_w=.43,arm_thick=.135,leg_thick=.105,hip_w=.33,belly=.25),pants='532637')
register('DRIVER',1.73,'b47251','crew','432625','f28a36','vest',hat='hardhat',hat_col='ffbf32')
BAND=['DRUM','TRUMPET1','TRUMPET2','TUBA','TEACHER']
FIFTY=['BIG%d'%i for i in range(50)]
TOWN=['TOWN%d'%i for i in range(36)]
for group in (BAND,FIFTY,TOWN):
    for i,n in enumerate(group):
        sex='fm'[i%2]
        age='adult' if group==FIFTY or n=='TEACHER' else 'teen' if group==BAND else ('adult','elder','teen','kid','adult')[i%5]
        base=f'X{i+23}:{age}:{sex}'
        h={'adult':1.72,'teen':1.57,'elder':1.59,'kid':1.41}[age]+.035*(i*3%5-2)
        hair=(('knot','pixie','puffs','granny') if sex=='f' else ('crew','afro','sidep','curlytop'))[(i//2)% (4 if sex=='m' else 3)]
        col=('3f9c98','437c57','cd5052','c0578a','924755','9053af','ee9158')[i%7]
        if group==FIFTY:h=1.86+.045*(i*5%7);col=('cc2536','e03d35','b32732')[i%3]
        if group==BAND:col='823ba3'
        register(n,h,('aa6946','efbd92','d08b63','985737','f3c69e')[(i+i//5)%5],hair,
                 'ded2c3' if age=='elder' else ('502728','26181a','af572e','6c3723','d8994c','332221','593628')[i%7],col,
                 'blazer' if group==BAND else 'sweater' if group==FIFTY else ('stripe','coat','tee','jacket')[i%4],
                 base,dict(wide,shoulder_w=.35,arm_thick=.102) if group==FIFTY else None,male=sex=='m',gender=sex,age=age)
K._spec.cache_clear()
if not hasattr(K,'_we_base'):K._we_base=K._garment,K._anime_face
def face(c,p,t):
    K._we_base[1](c,p,t)
    if p.get('yawn',0)>.08:
        u=p['yawn'];f=K._theta(p)/.93
        c.save();c.translate(sin(f*1.11)*.85,.48);c.scale(.001,.001)
        oval(c,0,0,79+52*u,29+141*u,'692337',17)
        oval(c,0,88*u,67*u,44*u,'ed8993',0)
        c.restore()
    if p['_who']=='PIP':
        for side,x,y,*_ in K.I.eye_geom(p)[1]:
            for u,v in ((-.07,.342),(.022,.297),(.092,.367)):
                if hypot(x+side*u,y+v)<.91:
                    c.save();c.scale(.001,.001);oval(c,1000*(x+side*u),1000*(y+v),25,23,'a45231',0);c.restore()
def garment(c,ch,p,b,f,w,v,top,bot):
    K._we_base[0](c,ch,p,b,f,w,v,top,bot)
    n=p['_who']
    if p['_back'] or n not in ('OMAR','MAYOR','CHAMPION'):return
    c.save();c.translate(f*w*.44,top);c.scale(.001,.001)
    if n=='MAYOR':
        chain=[(i*7,136-i*i*.98) for i in range(-10,11)]
        line(c,chain,'814c22',17);line(c,chain,'ffea89',11)
        oval(c,0,139,32,32,'fca52c',4);oval(c,0,139,23,23,'ffe67b',3)
        label(c,'K',0,150,30,'904025')
    elif n=='CHAMPION':
        for i in (-1,1):
            for j in (68,91,114):
                line(c,[(i*j,77),(i*(j-13),225)],'eaada5',4)
    else:
        c.translate(-f*w*260,(bot-top)*1000-39)
        box(c,-122,-19,244,39,'603320',8,4)
        box(c,-22,-21,44,42,'fbc55a',5,4)
        if p.get('tool',True):
            line(c,[(-74,-81),(-74,91)],'cbd2cd',13)
            box(c,-94,-124,40,91,'f74b31',12,5)
            line(c,[(-83,-107),(-83,-55)],'ffc86c',6)
        box(c,-105,-17,59,68,'a6522f',9,4)
    c.restore()
K._garment,K._anime_face=garment,face

def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    k=pose.pop('s',k)
    view=pose.pop('view','front')
    p=M.pose(move,t,d,who);p.update(pose)
    wear={key:p.pop(key) for key in K.WEAR if key in p}
    if wear.get('scarf') is True:wear['scarf']='ff7228'
    r=K.draw(c,who,x,y,p,t,k,outfit=p.pop('outfit',None),view=view,**wear)
    r['pose']=p
    return r

def hug(c,x,y,t=0,d=1,k=1,**kw):
    return A.pair(c,'hug',x,y,t,d,scale=k,who=('BEN','ROSIE'),wear={'BEN':dict(scarf='ff7228')},**kw)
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

