from math import sin,cos,atan2,pi,hypot
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect
PEOPLE=[]
def register(name,h,skin,hair,hc,top,kind='sweater',base='X18:adult:m',build=None,**kw):
    if name not in K.CAST: K.add(name,base)
    s=K.CAST[name]
    s.update(skin=skin,hair=hair,hair_col=hc,top=top,costume=kind,hat=None,glasses=False,
             skirt=None,scarf=None,pack=None,pants='4d5566',shoes='fff4e4',sleeve=None,
             brow_col='50322c',iris='694535')
    s.update(kw)
    s['body']=dict(s['body'],height=h,**(build or {}))
    K.HEIGHT[name]=K.M(h)
    PEOPLE.append(name)
light='f2c9a4'
wide=dict(shoulder_w=.31,hip_w=.29,belly=.56,arm_thick=.09,leg_thick=.086)
register('BEN',1.71,light,'ben','49291e','2879dc','hoodie',pants='413e52',shoes='fff9f2',iris='3b7ad8')
def _mix(a,b,q):return ''.join('%02x'%round(int(a[k:k+2],16)*(1-q)+int(b[k:k+2],16)*q) for k in(0,2,4))
for i_ in range(25):                                         # holding his breath: skin -> red -> purple in 24 small steps
    q_=i_/12;register('RB%d'%i_,1.71,_mix(light,'e8745e',q_) if q_<=1 else _mix('e8745e','bd86b6',q_-1),'ben','49291e','2879dc','hoodie',pants='413e52',shoes='fff9f2',iris='3b7ad8',is_ben=True)
register('OMAR',1.68,'a8714c','omar','231a17','3f9a55','hoodie',build=wide,glasses=True)
register('ROSIE',1.55,'f1c7a3','puffs','593024','ee7fb0','hoodie','X9:kid:f',
         dict(head_scale=1,leg_len_ratio=.37,neck=.005,shoulder_w=.205,hip_w=.215,belly=0,arm_thick=.064,leg_thick=.066))
register('COLE',1.62,'c98a62','granny','d9d3cc','8a4f6d','coat','X40:elder:f',dict(shoulder_w=.235,hip_w=.235,belly=.10),glasses=True,pants='4b4640',shoes='3a3230',hat='cap',hat_col='2f5d50')
register('VIC',1.80,'e3a882','crew','7a3b22','d8953a','vest','X51:adult:m',dict(wide,belly=.42),pants='5a4a44',shoes='3a3230')
register('HANK',1.96,'a8714c','curlytop','2a1c18','c2453f','tee','X51:adult:m',dict(shoulder_w=.37,hip_w=.29,belly=.22,arm_thick=.118,leg_thick=.092),pants='4a4f5a')
register('BAKER',1.75,'d79b70','crew','3a241c','fff8ec','sweater','X51:adult:m',wide,pants='7a8290',hat='chef',hat_col='fffdf6')
for a,b,h in(('LBEN','BEN',1.06),('LOMAR','OMAR',1.04)):
    o=K.CAST[b];register(a,h,o['skin'],o['hair'],o['hair_col'],o['top'],'hoodie','X9:kid:m',dict(head_scale=1,leg_len_ratio=.36,neck=.005,shoulder_w=.215,hip_w=.22,belly=.04 if b=='BEN' else .2,arm_thick=.066,leg_thick=.068),glasses=b=='OMAR',pants='4d5566',iris=o['iris'])
BAND=['DRUM','TRUMPET1','TRUMPET2']
FIFTY=['BIG%d'%i for i in range(50)]
TOWN=['TOWN%d'%i for i in range(40)]
for group in (BAND,FIFTY,TOWN):
    for i,n in enumerate(group):
        sex='fm'[i%2]
        age='adult' if group==FIFTY or False else 'teen' if group==BAND else ('adult','elder','teen','kid','adult')[i%5]
        base=f'X{i+61}:{age}:{sex}'
        h={'adult':1.72,'teen':1.57,'elder':1.59,'kid':1.41}[age]+.035*(i*3%5-2)
        hair=(('knot','pixie','puffs','granny') if sex=='f' else ('crew','afro','sidep','curlytop'))[(i//2)% (4 if sex=='m' else 3)]
        col=('4fa08f','b8895a','e8e0cc','9a5fa0','8fb04e','c96f8a','6d7f92')[i%7]
        if group==FIFTY:h=1.86+.045*(i*5%7);col=('cc2536','e03d35','b32732')[i%3]
        if group==BAND:col='e9483f'
        register(n,h,('aa6946','efbd92','d08b63','985737','f3c69e')[(i+i//5)%5],hair,
                 'ded2c3' if age=='elder' else ('502728','26181a','af572e','6c3723','d8994c','332221','593628')[i%7],col,
                 'blazer' if group==BAND else 'sweater' if group==FIFTY else ('stripe','tee','tee','shirt')[i%4],
                 base,dict(wide,shoulder_w=.35,arm_thick=.102) if group==FIFTY else None,male=sex=='m',gender=sex,age=age)
K._spec.cache_clear()
if not hasattr(K,'_be_base'):K._be_base=K._garment,K._anime_face
def face(c,p,t):K._be_base[1](c,p,t)
def garment(c,ch,p,b,f,w,v,top,bot):
    K._be_base[0](c,ch,p,b,f,w,v,top,bot)
    n=p['_who']
    if p['_back'] or n!='BAKER':return
    # flour apron: bib, belt, pocket
    c.save();c.translate(f*w*.30,top);c.scale(.001,.001)
    h=(bot-top)*1000
    box(c,-105,92,210,h-120,'fff3dc',26,5);line(c,[(-118,h*.58),(118,h*.58)],'e5b678',11)
    box(c,-46,h*.64,92,62,'ffe5bd',14,4)
    for q,(x,y) in enumerate(((-60,150),(38,190),(66,120))):oval(c,x,y,15+4*q,12,'ffffff',0)
    c.restore()
K._garment,K._anime_face=garment,face

def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    k=pose.pop('s',k)
    view=pose.pop('view','front')
    p=M.pose(move,t,d,who);p.update(pose)
    wear={key:p.pop(key) for key in K.WEAR if key in p}
    r=K.draw(c,who,x,y,p,t,k,outfit=p.pop('outfit',None),view=view,**wear)
    r['pose']=p
    return r

def hug(c,x,y,t=0,d=1,k=1,**kw):
    return A.pair(c,'hug',x,y,t,d,scale=k,who=('BEN','ROSIE'),**kw)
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

