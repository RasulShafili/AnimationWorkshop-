"""Wrongkid cast. Import once per worker before constructing the height table."""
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
         dict(head_scale=1,leg_len_ratio=.37,neck=.005,shoulder_w=.205,hip_w=.215,belly=0,arm_thick=.064,leg_thick=.066),
         cape=dict(col='d92b39',len=.6,clasp='ffd34a',towel=True),cape_on=False)
register('MOM',1.65,'ce936b','knot','372228','f9bf43','cardigan','X24:adult:f')
register('DAD',1.8,light,'sidep','583425','ee9b55','apron',build=wide)
register('GRANDMA',1.48,light,'granny','fff7ee','be90d8','cardigan','X34:elder:f',glasses=True)
register('YGRANDMA',1.59,'f0caa8','granny','7a4a2c','b79ad8','dress','X24:adult:f',skirt='8a6ab0')
register('WALTER',1.67,light,'crew+beard','fff8ea','427369','stripe','X45:elder:m',wide,hat='cap',hat_col='234947')
register('HOST',1.79,'eeb088','sidep','47262a','c5c6cd','suit',pants='797885')
HOCKEY=[]
TOWN=[]
for i in range(24):
    hockey=i>=18
    n='HOCKEY%d'%(i-17) if hockey else 'TOWN%d'%(i+1)
    (HOCKEY if hockey else TOWN).append(n)
    age='teen' if hockey else ['adult','elder','kid','teen','adult'][i%5]
    register(n,1.23 if age=='kid' else 1.54+.047*(i%7),('cc9167','f1c598','a66845','e9ac82')[i%4],
        ('crew','afro','sidep','knot','curlytop','pixie')[i%6],'e4d9cf' if age=='elder' else ('4e2920','251b1d','ac522d')[i%3],
        'c53e36' if hockey else ('ffc43c','df553e','86ba64','aa70ac','fb9454','479781','f77a88')[i%7],
        'jersey' if hockey else ('stripe','sweater','cardigan')[i%3],f'X{i+5}:{age}:{"fm"[i%2]}',
        hat='beanie' if i%3==0 else None,hat_col='ac383e',number=str(i-10))
K._spec.cache_clear()

def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    k=pose.pop('s',k)
    p=M.pose(move,t,d,who)
    view=pose.pop('view','front')
    if pose.pop('outside',False) and who=='BEN':pose.setdefault('scarf','e96034')
    wear={n:pose.pop(n) for n in K.WEAR if n in pose}
    if who=='HOST':
        p.update(emo='smile',mouth=.55)
        def grin(ctx):
            f=K._theta(p)/.93
            if abs(f)>.89 or p.get('emo') in ('sad','scared','shock'):return
            ctx.save();ctx.translate(sin(f*1.11)*.85,.47);ctx.rotate(-.12*f)
            ctx.scale(.01*(1-.32*abs(f)),.01)
            h=14+7*(p.get('mouth') or 0)
            poly(ctx,[(-29,-6),(0,-3),(29,-6),(21,h*.65),(10,h),(-10,h),(-21,h*.65)],'fffef8',2)
            for j in range(-15,16,6):line(ctx,[(j,-3),(j,8)],'d4b8a3',1)
            ctx.restore()
        if view=='front':p['head_overlay']=grin
    p.update(pose)
    if who=='OMAR':p['glow']=0
    r=K.draw(c,who,x,y,p,t,k,view=view,**wear)
    if view=='back' and who=='ROSIE' and 'cape' in r:
        row=r['cape'][len(r['cape'])//2]
        a,b=row[0],row[-1]
        c.save();c.translate(*row[len(row)//2]);c.rotate((atan2(b[1]-a[1],b[0]-a[0])+pi/2)%pi-pi/2)
        label(c,'BEN',0,0,.33*hypot(b[0]-a[0],b[1]-a[1]),'ffffff')
        c.restore()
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

