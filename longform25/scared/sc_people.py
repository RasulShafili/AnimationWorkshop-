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

register('BEN',1.74,'f8d0aa','ben','49291e','2879dc','hoodie',pants='393648',shoes='fffafa',iris='426fa1',loose=False)
register('MILO',1.22,light,'ben','d79950','f0c330','jacket','X9:kid:m',
         dict(head_scale=1,leg_len_ratio=.36,neck=.005,shoulder_w=.215,hip_w=.22,belly=.04,arm_thick=.066,leg_thick=.068),
         pants='f5e6c9',shoes='694936',iris='78532a')
register('JUNO',1.66,'ab7350','wavybob','261d27','7f8f4a','jacket','X17:teen:f',headphones='f0802a')
register('MAYOR',1.80,'ffddc4','sidep','a59c96','fffdfa','plain','X60:elder:m',dict(posture=.01),pants='fffdfa')
register('MOM',1.68,light,'sidep','492923','ce9031','jacket','X52:adult:f')
register('IVY',1.10,'79432e','puffs','281a22','f58fae','plain','X8:kid:f',pants='f58fae')
register('MOTHER',1.65,'935639','knot','34232a','a75a74','sweater','X32:adult:f')
register('FATHER',1.81,'75432f','curlytop','241e22','537758','stripe','X35:adult:m',wide)
register('BABY',.73,'a46345','curlytop','291c23','ffe0a5','sweater','X1:kid:m',pants='ffe0a5')
register('DRIVER',1.77,'bf794c','crew','412928','35654b','shirt','X51:adult:m',wide,hat='cap',hat_col='35583f')
register('BARBER',1.79,light,'slick','532925','f6eedf','shirt','X45:adult:m',dict(shoulder_w=.19,hip_w=.18))
register('DENTIST',1.73,'ae6d48','pony','342028','fff9ea','labcoat','X52:adult:f',glasses=True)
register('TEACHER',1.69,'edbd98','pixie','843f30','905599','blazer','X36:adult:f',glasses=True)
register('GOALKEEPER',1.72,'865439','afro','2f2328','dc5931','tee','X17:teen:m')
register('BAKER',1.71,'d79065','knot','512924','f4d5b3','shirt','X41:adult:f',hat='chef',hat_col='fff7ed')
register('DAD',1.83,'985939','crew','241b25','844353','coat','X46:adult:m',shoes='dda764')
register('GRANDPA',1.76,'deaa80','teacher','eee1cf','8e674d','jacket','X40:elder:m',hat='cap',hat_col='664532')
MAIN=PEOPLE[:]
KIDS=['KID%d'%i for i in range(24)]
TOWN=['TOWN%d'%i for i in range(40)]
for group in (KIDS,TOWN):
    for i,n in enumerate(group):
        town=group is TOWN
        sex='fm'[i%2]
        age=('adult','elder','teen','kid','adult')[i%5] if town else ('kid' if i%7<2 else 'teen')
        height={'adult':1.72,'elder':1.59,'kid':1.38,'teen':1.63}[age]+.032*((3*i)%9-4)+.01*(i%4)
        hair=(('pixie','knot','puffs','wavybob','pony') if sex=='f' else ('crew','afro','sidep','curlytop','omar'))[(i//2)%5]
        col=('a14756','a8784b','e8dfcb','9b5897','608554','cf7082','74465a','c05630','3c7656')[i%9]
        if town and i%4==0:hair='crew' if age!='elder' else 'teacher'
        if not town:col=('93523c','743b68','557241','b55662','c57344','a56a39','fce3c1')[i%7]
        register(n,round(height,3),('f3c69e','efbd92','d9a077','f6d3b3','a36142','efbd92','f3c69e','c98a5e','f6d3b3','875137')[(3*i+i//10)%10],
                 hair,'ded2c3' if age=='elder' else ('502728','26181a','af572e','6c3723','d8994c','332221','593628')[i%7],col,
                 ('stripe','hoodie','tee','shirt','sweater')[i%5],f'X{i+61}:{age}:{sex}',
                 male=sex=='m',gender=sex,age=age,hat=('cap' if i%3==0 else 'beanie') if town and i%4==0 else None,
                 hat_col=('8a2835','eadac0','4e3b34','965a96','376046')[i%5])
K._spec.cache_clear()

if not hasattr(K,'_sc_base'):
    K._sc_base=K._garment,K._anime_face,K._leg_shape,K._draw_hair
_coat,_face,_leg,_hair=K._sc_base

def rocket(c,x,y,s=1):
    with at(c,x,y,s,.55):
        poly(c,[(-10,0),(-17,14),(0,10),(17,14),(10,0)],'b52c37',1.5)
        poly(c,[(-6,12),(0,23),(6,12)],'ffb23c',0)
        oval(c,0,-5,10,17,'e43e42',1.6)
        oval(c,0,-8,5,5,'fff6cf',1)

def leg(c,thick,ch,hip,kn,an,Hs,lw,side,sit=False,shade=0):
    pj=ch.pants==K.C('9cc3ef')
    if pj:thick=.068
    bare=pj and ch.shoes==K.C('f8d0aa')
    c.save()
    if bare:
        c.rectangle(-3,-3,6,2.98);c.clip()
    _leg(c,thick,ch,hip,kn,an,Hs,lw,side,sit,shade)
    c.restore()
    with at(c,0,0,.001):
        if pj or ch.pants==K.C('f5e6c9'):
            for a,b in [(kn,hip),(an,kn)]:
                with at(c,a[0]*1000,a[1]*1000,1,atan2(b[0]-a[0],a[1]-b[1])):
                    h=hypot(a[0]-b[0],a[1]-b[1])*1000
                    if pj:rocket(c,0,-h*.54,.87)
                    else:
                        for u in (.34,.68):line(c,[(-27,-h*u),(27,-h*u)],'b4614f',11)
        if bare:
            with at(c,0,0,1,0,1 if side>=0 else -1):
                box(c,-26,-23,52,58,'f8d0aa',15,3)
                oval(c,29,23,46,15,'f8d0aa',3)
                oval(c,7,18,27,14,'f8d0aa',0)
                line(c,[(-34,-22),(34,-22)],'5880ae',6)

def garment(c,ch,p,b,f,w,v,top,bot):
    if p['_who']=='MILO' and p['_s']['top']=='f0c330':
        with at(c,-f*.078,top+.036,.001,-f*.33):
            oval(c,0,0,98,78,'dda022',4)
            oval(c,0,-18,92,52,'ffda49',4)
            oval(c,0,-20,72,31,'aa7021',3)
    if p.get('sleepwear') and p['_who']=='JUNO' and not p.get('sit'):
        bot+=.055
    _coat(c,ch,p,b,f,w,v,top,bot)
    n=p['_who']
    if p.get('sleepwear'):
        c.save();K._shirt_clip(c,b,f,w,v,top,bot);c.clip()
        for q in ((.37,) if n=='JUNO' else (.19,.4,.61,.82)):
            rect(c,-.35,top+(bot-top)*q,.7,.029 if n=='JUNO' else .014,'d66142' if n=='JUNO' else 'b4614f')
        c.restore()
        return
    with at(c,0,top,.001):
        h=(bot-top)*1000
        mid=f*w*470
        if p['_s']['top']=='9cc3ef':
            for j in range(3):
                for i in (-1,1):
                    if j or p['_back']:rocket(c,i*48,42+j*(h-75)/2)
            if not p['_back']:
                m=mid*.71
                line(c,[(m,58),(m,h-3)],'668cb7',4)
                poly(c,[(m-44,0),(m+44,0),(m,75)],'f8d0aa',2)
                for i in (-1,1):
                    poly(c,[(m+i*42,0),(m+i*70,38),(m+i*46,43),(m+i*57,63),(m,86)],'dbeeff',3)
                for j in range(3):oval(c,m,112+j*77,10,10,'fffdf8',2)
                px=m+(-1 if f>=0 else 1)*48
                box(c,px-28,93,56,59,'9cc3ef',9,3)
                line(c,[(px-25,103),(px+25,103)],'f0f7ff',6)
                rocket(c,px,131,.67)
        if n=='IVY' and not p.get('daywear'):
            for x,y in [(-46,54),(29,105),(-42,159),(40,211)]:
                for dx,dy,r in [(-14,0,12),(0,-6,16),(15,0,11)]:
                    oval(c,x+dx,y+dy,r,r,'fff9ec',0)
        if p['_back']:return
        if n=='JUNO':
            box(c,mid-34,0,68,h-32,'fffdf2',4,2)
            rect(c,mid-33,75,66,22,'d55b28')
            if p.get('listen'):
                line(c,[(mid-78,10),(mid,54),(mid+78,10)],'473139',19)
                for i in (-1,1):
                    oval(c,mid+i*74,29,38,49,'382d37',4)
                    oval(c,mid+i*74,29,31,40,'f0802a',3)
                    oval(c,mid+i*74-5,20,16,20,'ffa44a',0)
        if n=='MAYOR':
            for i in (-1,1):
                poly(c,[(mid+i*39,8),(mid+i*72,55),(mid+i*56,60),(mid+i*71,72),(mid,165)],'f6eff0',2)
            for j in range(2):oval(c,mid,175+j*49,6,6,'c3ac9f',2)
            mid*=.76
            for i in (-1,1):
                poly(c,[(mid,52),(mid+i*52,31),(mid+i*52,91),(mid,68)],'f584a8',4)
            box(c,mid-14,43,28,32,'df587b',8,3)
            if p.get('dusty'):
                for j in range(16):oval(c,78*sin(j*13),h-14-(j*19)%63,5+j%5,5,'948576',0,.7)
        if p.get('fish_apron'):
            for i in (-1,1):line(c,[(i*54,4),(i*40,71)],'386c56',17)
            box(c,-80,55,160,h-9,'386c56',12,4)
        if n in ('BARBER','BAKER'):
            col='fffae9'
            for i in (-1,1):line(c,[(i*54,4),(i*40,71)],col,16)
            box(c,-80,55,160,h-9,col,12,4)
            if n=='BARBER':
                for i in range(-3,4):rect(c,i*22-5,60,10,h-18,'b94747')
            else:box(c,-53,h-82,106,71,'e1b67b',10,3)
        if n=='DAD':
            line(c,[(mid-72,0),(mid,94),(mid+66,0)],'c38884',22)
            line(c,[(-88,h-66),(88,h-66)],'c38884',26)
            line(c,[(mid,h-66),(mid+27,h+46)],'b77076',20)
        if n=='MILO' and p['_s']['top']=='f0c330':
            poly(c,[(mid-45,0),(mid+45,0),(mid,91)],'fff7db',3)
            for j in range(3):
                a=31-9*j
                line(c,[(mid-a,22+19*j),(mid+a,22+19*j)],'b4614f',9)
                oval(c,mid,106+j*46,7,7,'83622a',2)
            for i in (-1,1):line(c,[(i*85,h-70),(i*53,h-44)],'9f691e',7)

def face(c,p,t):
    _face(c,p,t)
    n=p['_who']
    if n in ('DAD','DRIVER','GRANDPA','MAYOR'):
        f=K._theta(p)/.93
        with at(c,.77*sin(1.11*f),.354,.001,-.12*f):
            for i in (-1,1):
                with at(c,i*122,0,1,.22*i):
                    oval(c,0,0,151,70,'eee2d5' if n=='GRANDPA' else '8d8580' if n=='MAYOR' else '37252a',12)
    if 'holding_breath' in p:
        with at(c,0,0,.001):
            for side in (-1,1):
                cx=side*713
                oval(c,cx,424,181+81*p['holding_breath'],159+75*p['holding_breath'],p['_s']['skin'],0)
                oval(c,cx,436,150,88,'fa8781',0,.26)
                oval(c,cx-46,400,48,25,'ffe6cf',0,.71)
            oval(c,102,469,172,84,p['_s']['skin'],0)
            line(c,[(33,489),(108,466),(189,486)],'442431',32)
    if n=='MILO':
        for _,x,y,rx,ry,_ in K.I.eye_geom(p)[1]:
            K._taper(c,(x-rx*.76,y+ry+.05),(x,y+ry+.145),(x+rx*.74,y+ry+.05),.034,.009,K.C('b57960'))

def hair(c,p,layer,back=False):
    if p.get('crooked_fringe') and layer=='front':
        _hair(c,p,layer,back)
        with at(c,0,0,.001):
            poly(c,[(-931,-387),(-706,-767),(-342,-944),(32,-991),(421,-899),(783,-602),(803,-471),(292,-572),(289,-733),(111,-748),(96,-503),(-498,-283),(-510,-403)],'49291e',30)
            for x in (-540,-387,-247):
                line(c,[(x,-646),(x-63,-533)],'794a36',43)
        return
    if p['_who']=='BEN' and p.get('pj'):
        with at(c,0,0):
            # Smooth the pillow side while keeping the front tuft.
            c.arc(0,0,1.09,0,2*pi)
            c.rectangle(-.18,-1.7,2,3.4)
            c.clip()
            c.scale(.99,.96)
            _hair(c,p,layer,back)
    elif p['_who']=='MILO':
        with at(c,0,0):
            c.scale(.98,.94)
            _hair(c,p,layer,back)
    elif p['_who']=='JUNO':
        with at(c,0,0,.001):
            if p.get('sleepwear') and layer=='front':
                for d in (-1,1):
                    poly(c,[(d*320,-890),(d*480,-1170),(d*895,-1320),
                            (d*685,-1100),(d*910,-1130),(d*730,-880)],'261d27',8)
            if layer=='back' or back:
                box(c,-1090,-988,2180,1880,'261d27',850,26)
                for i in (-1,1):box(c,i*875-201,-270,402,1150,'261d27',120,0)
                if back:return
            else:
                c.move_to(-1050,370)
                c.curve_to(-1210,-1690,1190,-1690,1050,370)
                for x,y in [(878,-460),(660,-402),(610,-592),(582,-415),
                            (90,-398),(0,-602),(-23,-398),(-720,-414),(-887,-493)]:
                    c.line_to(x,y)
                K.I.fill_line(c,K.C('261d27'),27)
                for j in range(4):
                    line(c,[(-710+j*91,-675),(-657+j*91,-731)],'514256',41)
    elif p['_who']=='MOM' and back:
        if layer=='front':
            with at(c,0,0,.001):
                oval(c,0,-35,1050,1060,'492923',31)
                for d in (-1,1):
                    for j in range(3):
                        line(c,[(d*(570+121*j),-460),(d*(490+102*j),-30),(d*248,428+j*58)],'633c31',32)
                oval(c,0,615,524,456,'361f20',28)
                oval(c,-30,565,472,390,'573029',19)
                line(c,[(-329,486),(-164,342),(116,321)],'7e4d39',43)
    elif p['_who']=='MOM' and layer=='back':
        with at(c,0,0,.001):
            oval(c,-690 if p['motion_yaw']>=0 else 690,553,489,457,'492923',28)
    else:_hair(c,p,layer,back)

K._garment,K._anime_face,K._leg_shape,K._draw_hair=garment,face,leg,hair
BEATS=(.30,.60,.90)

def smooth(q):
    q=max(0,min(1,q))
    return q*q*(3-2*q)

@contextmanager
def open_collar(enabled):
    # Only the stock collar ellipse. Restore immediately, even on a failed frame.
    if not enabled:
        yield
        return
    original=K.I.ell
    def ellipse(c,x,y,rx,ry,rot=0):
        if ry==.038 and abs(rx-.1035)<1e-6:
            c.new_path()
        else:original(c,x,y,rx,ry,rot)
    K.I.ell=ellipse
    try:yield
    finally:K.I.ell=original

def person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose):
    k=pose.pop('s',k)
    if move in ('POLITE','FLAT','HAPPY','NORMAL','KNOCK','RUN','SCARED'):move=move.lower()
    view=pose.pop('view','front')
    front=view=='front' and pose.pop('front',False)
    if view=='side':
        view='front'
        pose.setdefault('motion_yaw',d*.98)
        pose.setdefault('face_yaw',d*.82)
    mood=pose.pop('mood',move).lower()
    if mood=='run':move='run'
    asleep=pose.pop('asleep',mood in ('sleepwalk','asleep','sit_asleep','knock') and (who=='BEN' or mood!='knock'))
    night=pose.pop('night',False)
    pj=pose.pop('pj',night or asleep or mood=='wake')
    coat=pose.pop('coat',True)
    hoodie=pose.pop('hoodie',False)
    day=pose.pop('day',False)
    knock=pose.pop('knock',0 if mood in ('knock','knock_with') else None)
    obj=pose.pop('knock_with',None)
    if obj and knock is None:knock=0
    if (mood=='knock_with' or move=='knock_with') and not obj:
        obj={'BARBER':'comb','IVY':'spoon','MOM':'pot','GRANDPA':'stick'}.get(who,
            ('stone','spoon','pot','sign')[PEOPLE.index(who)%4] if who in TOWN+KIDS else 'stone')
    a,b=M.lead(d)
    base={'sleepwalk':'walk','sit_asleep':'sofa','wake':'idle','asleep':'idle','knock':'idle',
          'knock_with':'idle','polite':'idle','flat':'idle','happy':'idle','scared':'idle','normal':'idle'}.get(move,move)
    p=M.pose(base,t*.57 if mood=='sleepwalk' else t,d,who)
    if mood=='sleepwalk':
        p.update(motion_yaw=d*1.08,face_yaw=d*.82)
        for key in ('la','ra'):p[key]=tuple(q*.66 for q in p[key])
        p['_vel']=(p['_vel'][0]*.57,0)
    if asleep and base=='walk':
        swing=.046*sin(2*pi*abs(p['travel'])/(.68*K.CAST[who]['body']['leg_len_ratio']/.36))
        p['reach']={a:(d*(.149+swing),-.37),b:(-d*(.136+swing),-.37)}
    if asleep:p.update(blink=1,emo='neutral',face_roll=.105*d,mouth=0)
    if mood=='wake':p.update(emo='surprise',mouth=.36,lean=-.085*d,motion_yaw=0,reach={'l':(-.25,-.58),'r':(.25,-.58)})
    if mood=='polite':p.update(emo='smile',fx={'sweat'},lean=-.15*d,reach={'l':(-.15,-.52),'r':(.15,-.52)})
    if mood in ('flat','scared'):p.update(emo='scared',motion_yaw=.04*d if mood=='flat' else .17*d,face_yaw=.45*d,
        arms_front=True,reach={'l':(-.31,-.53),'r':(.31,-.53)} if mood=='flat' else {'l':(-.087,-.595),'r':(.087,-.595)})
    if mood=='happy':p.update(emo='happy',motion_yaw=.12*d,face_yaw=.41*d,reach={'l':(-.24,-.66),'r':(.23,-.61)})
    if who=='JUNO' and pose.get('listen',pose.get('listening',False)):
        p.update(listen=True,headphones=False)
    if who=='MAYOR':
        if pose.get('dusty',pose.get('dust',False)):
            p.update(dusty=True,emo='sad',outfit=dict(sleeve='9f968b'))
        elif mood in ('idle','normal'):p['emo']='smile'
    if who=='GRANDPA' and pose.pop('sepia',False):
        p.update(top='89613d',pants='64472f',shoes='503521',hat_col='503622')
    if who=='BEN' and pj:
        p.update(pj=True,pants='9cc3ef')
        if not hoodie:p.update(outfit=dict(costume='plain',top='9cc3ef'),shoes='f8d0aa')
    if who=='MILO' and day:p.update(outfit=dict(costume='tee',top='559154'),pants='594336')
    torch=pose.pop('torch',who=='MILO' and knock is None)
    spoon=pose.pop('spoon',who=='IVY')
    if who=='BARBER' and pose.pop('comb',move=='idle' and mood=='idle' and 'reach' not in pose and knock is None):obj='comb'
    if (torch or spoon or obj=='comb') and 'reach' not in pose and mood not in ('flat','happy','scared','polite'):
        p['reach']=dict(p.get('reach',{}),**{a:(.205*d,-.49)})
    if knock is not None:
        lift=smooth(knock/.22)
        hit=max(smooth(1-abs(knock-u)/.095) for u in BEATS)
        p.update(motion_yaw=d*.97,face_yaw=d*.84,arms_front=True,root_y=0,
                 reach={a:(d*(.167+.061*lift+.105*hit),-.37-.232*lift),b:(-.13*d,-.37)})
    if base=='kneel':
        p.update(emo='smile',look=(d*.58,.14),knees={a:(.153*d,-.17),b:(-.028*d,-.031)},
                 ankles={a:(.132*d,-.0385),b:(-.19*d,-.0385)},foot_roll={})
    if front and base=='walk':
        p['ankles']={lab:(side*.064,p['ankles'][lab][1]) for lab,side in [('l',-1),('r',1)]}
    if front:p.update(motion_yaw=0,face_yaw=0,look=(0,0))
    p.update(pose)
    if who=='JUNO' and night:
        p.update(sleepwear=True,headphones=False,listen=False,pants='f5e6c9',
                 outfit=dict(costume='plain',top='fffdf5',sleeve='fffdf5'))
        p.pop('top',None)
    if who=='MILO' and not coat:
        p.update(sleepwear=True,pants='f5e6c9',shoes='f2c9a4',
                 outfit=dict(costume='plain',top='fff0d2',sleeve='fff0d2'))
        p.pop('top',None)
    p.pop('palms',None)
    wear={key:p.pop(key) for key in K.WEAR if key in p}
    with open_collar(who=='BEN' and pj and not hoodie):
        r=K.draw(c,who,x,y,p,t,k,outfit=p.pop('outfit',None),view=view,**wear)
    r['pose']=p; r['move']=base
    capture=speech_rigs.get()
    if capture is not None:capture[who]=r
    hx,hy=r['hand']=r['hands'][a]
    r['contact']=(hx+d*.035*K.hand_size(who)*r['h'],hy)
    if p.get('dusty') and who=='MAYOR':
        for i,lab in enumerate('lr'):
            sh,el,wr,visible=r['arms'][i]
            if not visible and abs(wr[0]-x)<.09*r['h']:continue
            LH.ball(c,*wr,r['h']*.035*K.hand_size(who),'b0a699')
            with at(c,*wr,r['h']/1000):
                for j in range(5):oval(c,17*sin(j*9),16*cos(j*7),4,4,'80796e',0)
    if torch or spoon or obj:
        tool(c,r,who,a,d,obj or ('torch' if torch else 'spoon'))
    if who=='MILO' and pose.get('string',True):
        with at(c,*r['hands'][b],r['h']/1000,0,d):
            line(c,[(-24,-16),(19,17),(9,61),(25,84)],'e03a3a',8)
    return r

def tool(c,r,who,a,d,obj):
    with at(c,*r['hands'][a],r['h']/1000,0,d):
        if obj=='torch':
            box(c,-60,-21,113,42,'49404a',8,4)
            poly(c,[(41,-20),(78,-39),(78,39),(41,20)],'6a5360',4)
            oval(c,79,0,11,39,'fff3ab',4)
            r['torch']=(r['hand'][0]+d*r['h']*.079,r['hand'][1])
        elif obj=='stone':
            poly(c,[(-25,-9),(0,-49),(32,-44),(54,-14),(47,16),(4,22)],'837a73',4)
            line(c,[(3,-40),(26,-36)],'cbc4ae',6)
            r['contact']=(r['hand'][0]+d*r['h']*.054,r['hand'][1]-.014*r['h'])
        else:
            import sc_things as T
            if callable(obj):obj(c,0,0,1000,1)
            else:
                rot,span,dy={'spoon':(.58,167,-191),'comb':(.54,140,-148),'pot':(0,370,0),
                             'stick':(.08,98,-245),'sign':(0,328,-450)}[obj]
                m=1000/K.CAST[who]['body']['height']
                if obj=='sign':
                    m*=.58
                    c.scale(d,1)  # keep the lettering readable
                getattr(T,obj)(c,0,0,m,1,rot)
                r['contact']=(r['hand'][0]+d*r['h']*span*m/1e6,r['hand'][1]+dy*r['h']*m/1e6)
    LH.grasp(c,who,r,a)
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


def hug(c,x,y,t=0,d=1,k=1,hold=1,approach=1):
    """c07_n19. x at the midpoint. Plant feet, rock back under impact, settle."""
    h=K.height('BEN',k)
    q=smooth(hold)
    rock=sin(pi*q)
    gap=.24*h
    bx=x-d*gap/2
    mx=x+d*gap/2
    a,b=M.lead(d)
    # Approach from the last running stride. Milo stays planted as the older boy bends.
    bend={}
    if approach<1:
        u=1-approach
        bx-=d*.04*h*u
        bend=dict(root_y=M.kneel(d,'BEN')['root_y']*approach,
                  knees={a:(d*(.153-.04*u),-.17-.05*u),b:(-d*(.028+.045*u),-.031-.17*u)},
                  ankles={a:(d*(.132+.04*u),-.0385),b:(-d*(.19-.04*u),-.0385)})
    rb=person(c,'BEN',bx,y,t,d,k,'kneel',pj=True,hoodie=True,blink=q,**bend,
              emo='sad',lean=d*(.02+.14*rock-.04*q+.2*(1-approach)),arms_back=True,
              reach={a:(d*(.272+.045*rock),-.411),b:(d*.21,-.342)})
    rm=person(c,'MILO',mx,y,t,-d,k,'idle',torch=False,blink=q,emo='cry',
              lean=d*(.30*rock+.025*q),arms_front=True,
              reach={b:((-.308+.102*rock)*d,-.458-.18*(1-approach)),a:((-.132+.115*rock)*d,-.49)})
    sh,el,wr,_=rb['arms']['lr'.index(a)]
    # Wrap the visible sleeve around the raincoat, leaving the other behind Milo.
    for col,width in [('243b5d',.065),('2879dc',.058)]:
        line(c,[sh,el,wr],col,width*h)
    LH.grasp(c,'BEN',rb,a)
    return rb,rm

def dog(c,x,y,k=1,hold=1):
    with at(c,x,y,k):
        oval(c,0,62,94,90,'d79f67',4)
        oval(c,0,0,85,75,'e5b67e',4)
        for i in (-1,1):
            with at(c,i*74,-15,1,-i*.32):
                oval(c,0,0,28,62,'925032',4)
            oval(c,i*31,-12,19,24,'fff9eb',3)
            oval(c,i*30,-9,11,17,'39262a',1)
            oval(c,i*30-4,-15,4,6,'ffffff',0)
            line(c,[(i*19,-45),(i*42,-39)],'633d2e',6)
            oval(c,i*25,31,31+10*hold,23+9*hold,'ffe1af',2)
            oval(c,i*45,29,9,5,'ee996d',0)
        oval(c,0,14,21,14,'39262a',3)
        oval(c,-6,9,7,3,'fff7de',0)
        line(c,[(-8,49),(8,49)],'39262a',3)

def family_sofa(c,x=1005,y=770,t=0,k=1,hold=1,sofa=True):
    """x,y centre of couch top. With sofa=False queue behind sc_living at z=1099."""
    q=smooth(hold)
    c.save();c.rectangle(x-518*k,y-400*k,1036*k,433*k);c.clip()
    rigs={}
    for n,dx,dy,d in [('FATHER',-322,-96,1),('MOTHER',-57,-109,1),
                      ('BABY',-182,-42,1),('IVY',146,-65,-1)]:
        scale=k*1.46
        H=K.height(n,scale)
        cy=y+k*(dy-24*(1-q)+2*sin(t*3+dx)*(1-q))
        rigs[n]=person(c,n,x+dx*k,cy+H*.84,t,d,scale,'idle',emo='surprise',
                       motion_yaw=d*.12,face_yaw=.12,look=(.65,-.12),fx={'sweat'},holding_breath=q,
                       mouth=0,spoon=False,no_shadow=True)
    dog(c,x+353*k,y-(74+16*(1-q))*k,k,q)
    c.restore()
    if sofa:
        with at(c,x,y,k):
            for i in (-1,1):box(c,i*430-21,300,42,70,'58323a')
            box(c,-520,0,1040,326,'8e4256',60,7)
            box(c,-480,27,960,180,'b75663',46,5)
            box(c,-520,235,1040,70,'d2706e',29,4)
    return rigs

def knock_with(obj,knock=0):
    return dict(move='knock_with',knock_with=obj,knock=knock)
