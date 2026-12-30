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

register('BEN',1.58,'f8d0aa','ben','49291e','2879dc','hoodie',pants='393648',shoes='fffafa',iris='426fa1')
register('GRETA',1.88,'f0d3bd','pixie','201c29','2a2833','sweater','X17:teen:f',
         dict(shoulder_w=.211,hip_w=.203,leg_len_ratio=.422,arm_thick=.061,leg_thick=.065,posture=0),
         pants='393643',shoes='16151e',iris='818794',brow_col='231e2b',male=False)
register('TOBY',1.16,light,'sidep','d79950','d8433c','jacket','X9:kid:m',
         dict(head_scale=1,leg_len_ratio=.36,neck=.005,shoulder_w=.215,hip_w=.22,belly=.04,arm_thick=.066,leg_thick=.068),
         pants='466446',shoes='54362e',hat='beanie',hat_col='f2c23e')
register('ZADIE',1.66,'7d4e35','puffs','271923','e0a02e','jacket','X12:teen:f',male=False)
register('BROCK',1.84,light,'flattop','ecbb62','2f7a55','letterman','X17:teen:m',dict(wide,belly=.14),sleeve='fff5de')
register('OTIS',1.32,'a8714c','curlytop','211c22','e8793a','sweater','X9:kid:m')
register('GRANDPA',1.48,'cb9062','teacher','fff8ed','8a5a3c','jacket','X40:elder:m',glasses=False,brow_col='fff8ed')
register('WEBB',1.75,'d99868','teacher','50312a','706f76','blazer','X51:adult:m',dict(belly=.12))
register('MATHS',1.69,'ac724e','knot','41232c','9552a1','blazer','X52:adult:f',glasses=True)
register('HEAD',1.94,'edb58b','sidep','ae9b90','54454d','coat','X60:elder:m',dict(posture=.01),hat='cap',hat_col='211f29')
register('TUBA',1.72,'ae724f','crew','412329','f1dbb8','coat','X51:adult:m',dict(wide,belly=.9))
MAIN=PEOPLE[:]
KIDS=['KID%d'%i for i in range(40)]
TOWN=['TOWN%d'%i for i in range(40)]
for group in (KIDS,TOWN):
    for i,n in enumerate(group):
        town=group is TOWN
        sex='fm'[i%2]
        age=('adult','elder','teen','kid','adult')[i%5] if town else ('kid' if i%7<2 else 'teen')
        height={'adult':1.72,'elder':1.59,'kid':1.38,'teen':1.63}[age]+.032*((3*i)%9-4)+.01*(i%4)
        hair=(('pixie','knot','puffs','wavybob','pony') if sex=='f' else ('crew','afro','sidep','curlytop','omar'))[(i//2)%5]
        col=('a14756','a8784b','e8dfcb','9b5897','608554','cf7082','74465a','c05630','3c7656')[i%9]
        register(n,round(height,3),('a36142','efbd92','d08b63','875137','f3c69e')[(i+i//5)%5],
                 'sidep' if town else hair,'ded2c3' if age=='elder' else ('502728','26181a','af572e','6c3723','d8994c','332221','593628')[i%7],col,
                 'coat' if town else ('stripe','hoodie','tee','shirt','sweater')[i%5],f'X{i+61}:{age}:{sex}',
                 male=sex=='m',gender=sex,age=age,hat=('cap' if i%3==0 else 'beanie') if town else None,
                 hat_col=('8a2835','eadac0','4e3b34','965a96','376046')[i%5])
K._spec.cache_clear()
if not hasattr(K,'_bg_base'):
    K._bg_base=K._garment,K._anime_face,K._draw_hair,K._emo_info
_basecoat,_baseface,_basehair,_baseemo=K._bg_base

def hair(c,p,layer,back=False):
    if p['_who']!='GRETA':return _basehair(c,p,layer,back)
    wind=60*sin(2.8*p['_t'])-160*sin(p['motion_yaw'])
    with at(c,0,0,.001):
        if layer=='back' or back:
            c.rotate(-p.get('face_roll',0))
            if p.get('prone'):c.scale(.69,.84)
            c.move_to(-1080,0)
            c.curve_to(-1100,-1530,1050,-1460,1080,-40)
            c.curve_to(1120,690,920+wind,1960,1140+wind,2660)
            for x,y in [(930,2560),(950,2740),(510,2640),(340,2760),(-790,2670),(-1010,2790),(-980,2520),(-1180,2690)]:
                c.line_to(x+wind,y)
            c.curve_to(-1010+wind,1850,-1110,850,-1080,0)
            K.I.fill_line(c,K.C('211e2b'),38)
            for j in (-1,1):
                line(c,[(j*972,400),(j*923+.55*wind,1760),(j*980+wind,2500)],'393448',25)
            if back:return
        else:
            import cairo
            c.new_path()
            c.rectangle(-1500,-1500,3000,3000)
            for ex,ey,rx,ry in K._eye_zones(p):
                c.new_sub_path()
                with at(c,1000*ex,1000*ey):
                    c.scale(rx,ry)
                    c.arc(0,0,1040,0,2*pi)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.clip()
            c.set_fill_rule(cairo.FILL_RULE_WINDING)
            # A centre-right part, two swept locks. Leave both eye zones clear.
            lift=110 if p.get('emo') in ('sad','shame','cry','scared','surprise') else 15
            c.move_to(-1030,530)
            c.curve_to(-1250,-530,-785,-1250,205,-1120)
            c.curve_to(804,-1190,1230,-545,987,540)
            c.curve_to(975,20,915,-647-lift,292,-789)
            c.curve_to(104,-623-lift,-190,-512-lift,-575,-411-lift)
            c.line_to(-390,-576-lift)
            c.curve_to(-954,-561-lift,-975,-185,-1030,530)
            K.I.fill_line(c,K.C('25212f'),34)
            for j in range(3):
                c.move_to(-868+110*j,-477-68*j)
                c.curve_to(-676,-815-55*j,-208,-873-40*j,135,-939)
                c.set_source_rgb(*K.C('443e51'));c.set_line_width(26);c.stroke()

GLARE=False   # bg_kit sets it: on in c01-c04 (the feared girl), off when we know her. pose glare=False/True overrides
def emotion(p):
    emo,fx,e=_baseemo(p)
    if p.get('_who')=='GRETA' and emo in ('neutral','smile'):
        e.update(brow_up=-.033,brow_tilt=-.018)
        if emo=='neutral' and p.get('glare',GLARE):e.update(lid=.34,slant=.05,brow_up=-.075,brow_tilt=.055)   # lead 01:45: the look everybody fears
    if p.get('_who')=='GRETA' and emo in ('sad','shame','cry','scared','surprise'):
        e.update(brow_up=-.039,brow_tilt=-.084 if emo!='surprise' else -.024)
    return emo,fx,e

def face(c,p,t):
    _baseface(c,p,t)
    f=K._theta(p)/.93
    n=p['_who']
    if n=='GRETA':
        emo,fx,e=emotion(p)
        for side,ex,ey,rx,ry,tilt in K.I.eye_geom(p)[1]:
            rx*=K.eye_k(False)[0]
            ry*=K.eye_k(False)[1]*e['ry']/(1.226 if emo in ('scared','shock') else 1)
            y=ey-ry-.12-e['brow_up']
            a=(ex-side*rx*.78,y+e['brow_tilt'])
            b=(ex+side*rx*.86,y-.02-e['brow_tilt']*.35)
            K._taper(c,a,((a[0]+b[0])/2,min(a[1],b[1])-.05),b,.071,.029,K.C('221d29'))
    if n=='TOBY' and p.get('emo') in ('smile','happy','laugh','laughcry','blush'):
        with at(c,.85*sin(1.11*f),.47,.001,-.12*f):
            c.scale(1-.32*abs(f),1)
            c.move_to(-142,-28)
            c.curve_to(-78,-16,78,-16,142,-28)
            bottom=108+104*p.get('mouth',0)
            c.curve_to(120,bottom,-120,bottom,-142,-28)
            K.I.fill_line(c,K.C('633039'),15)
            box(c,-109,-17,218,49,'fffef4',21,0)
            rect(c,-48,-19,49,59,'633039')
    if n=='GRANDPA':
        eyes=K.I.eye_geom(p)[1]
        eyes=sorted(eyes,key=lambda e:e[1])
        if len(eyes)==2:K._stroke(c,[(eyes[0][1]+eyes[0][3]*1.4,eyes[0][2]),(eyes[1][1]-eyes[1][3]*1.4,eyes[1][2])],K.C('343038'),.04)
        for side,x,y,rx,ry,_ in eyes:
            c.save();c.translate(x,y);c.scale(rx*1.44,ry*1.27);c.arc(0,0,1,0,2*pi);c.set_source_rgb(*K.C('343038'));c.set_line_width(.126);c.stroke();c.restore()
    if n in ('GRANDPA','WEBB'):
        with at(c,.74*sin(1.11*f),.365,.001,-.12*f):
            col='fff6ea' if n=='GRANDPA' else '4a3129'
            if n=='WEBB':poly(c,[(-550,-130),(-430,380),(-70,650),(380,495),(515,-110),(260,232),(-220,238)],col,18)
            for j in (-1,1):oval(c,j*143,0,165,72,col,12)

def badge(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-134,-74,268,148,'ffe168',8,6)
        line(c,[(-44,-65),(44,-65)],'76737c',8)
        oval(c,-43,-65,6,6,'dddbe4',2)
        box(c,31,-72,18,14,'e4e0d8',5,2)
        label(c,'BODYGUARD',0,-9,34,'392032',font='DejaVu Sans Mono')
        label(c,'$4.35',0,51,61,'7e272c',font='DejaVu Sans Mono')

def garment(c,ch,p,b,f,w,v,top,bot):
    n=p['_who']
    _basecoat(c,ch,p,b,f,w,v,top,bot)
    with at(c,0,top,.001):
        h=(bot-top)*1000
        mid=f*w*470
        if n=='GRETA' and not p.get('coat_off'):
            end=h+(0 if p.get('seat_contact') or p.get('sit') or p.get('root_y',0)>.1 else 81)
            width=max(w,v)*1000
            box(c,-width,10,2*width,end-10,'2a2833',9,4)
            line(c,[(-width+13,42),(-width+13,end-9)],'3c394a',11)
            if p['_back']:return
            box(c,-91,-12,182,73,'393544',9,4)
            opened=p.get('opened') or p['_s'].get('scarf')=='d99a2b'
            if opened:poly(c,[(mid-17,16),(mid+14,16),(mid+30,end),(mid-36,end)],'e1c7a6',4)
            else:line(c,[(mid-11,35),(mid-11,end)],'524959',4)
            for j in range(4):
                x=mid-(34+j*5 if opened else 0)
                oval(c,x,68+j*51,8,8,'a32f40',2)
                oval(c,x-2,65+j*51,3,2,'ed8590',0)
            for j in (-1,1):
                line(c,[(j*(width-12),end-86),(j*(width-34),end-52)],'474252',5)
            if p.get('badge'):badge(c,f*34,138,439,-.087)
        elif n=='BROCK' and not p['_back']:
            line(c,[(mid,4),(mid,h-4)],'214435',6)
            for j in range(4):oval(c,mid+7,67+48*j,6,6,'fff6de',1.5)
            line(c,[(-v*940,h-18),(v*940,h-18)],'fff6de',11)
            label(c,'K',mid-49,103,68,'fff6de',font='DejaVu Serif')

K._garment,K._anime_face,K._draw_hair,K._emo_info=garment,face,hair,emotion
def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    k=pose.pop('s',k)
    view=pose.pop('view','front')
    p=M.pose(move,t,d,who);p.update(pose)
    p.pop('palms',None)
    if who=='BEN' and p.pop('outside',False):p.setdefault('scarf','f1ede4')
    if who=='GRETA' and p.get('coat_off'):p.update(top='70606a',outfit=dict(costume='sweater',top='70606a'))
    if who=='GRETA' and (p.pop('later',False) or p.get('opened')):p['scarf']='d99a2b'
    if who=='GRETA' and move=='idle' and 'reach' not in pose:
        p['reach']={'l':(-.145,-.39),'r':(.145,-.39)}
    if who=='BROCK' and 'emo' not in pose and move=='idle':p['emo']='surprise'
    wear={key:p.pop(key) for key in K.WEAR if key in p}
    r=K.draw(c,who,x,y,p,t,k,outfit=p.pop('outfit',None),view=view,**wear)
    if who=='GRETA' and not p.get('_rot') and not p.get('prone'):
        for lab,(ax,ay) in r['ankles'].items():
            kx,ky=r['knees'][lab]
            with at(c,ax,ay,r['h']/1000,atan2(kx-ax,ay-ky)):
                box(c,-36,-90,72,101,'211f29',11,4)
                box(c,-39,-91,78,20,'393646',5,4)
                line(c,[(-21,-62),(-21,-19)],'51495c',5)
    r['pose']=p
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

