"""Lunchchef shared staging. Coordinates in plate pixels, time in shot seconds."""
from math import sin, cos, pi
import warnings
import cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,grad,label,poly
import cast, sets, lc_people as C, lc_things as T

def ramp(t,a=0,b=1):
    k=max(0,min(1,(t-a)/(b-a)))
    return k*k*(3-2*k)

def lc_state(shot,**actual):
    """Compare declared properties without guessing what was painted in custom callbacks."""
    lid=shot.line['id']
    expected=cast.state(lid,shot.stage)
    observed={**getattr(shot,'lc',{}),**actual}
    if 'count' in observed:observed['lunches']=observed.pop('count')
    if 'colour' in observed:observed['world']=observed.pop('colour')
    for attr in expected:
        if hasattr(shot,attr):observed.setdefault(attr,getattr(shot,attr))
    if hasattr(shot,'clothes'):observed.setdefault('clothes',shot.clothes)
    for who,version in observed.pop('clothes',{}).items():
        expected[who]=cast.clothes(who,lid,shot.stage)
        observed[who]=version
    for k,v in observed.items():
        if k in expected and v!=expected[k]:
            warnings.warn(f'{shot.id} {k}={v!r}, expected {expected[k]!r}',stacklevel=2)
    return expected

TINT=dict(amber=('ffaf42',.045),blue=('3b6eab',.13),drained=('708298',.06),
          steel=('497aa2',.16),lamp=('ff9c34',.08),stadium=('344789',.07),spring=('fff499',.045))

def world(c,line_id,stage='',**override):
    a={**cast.state(line_id,stage),**override}
    if a['saturation']<1:
        import numpy as np
        surf=c.get_target()
        surf.flush()
        pixels=np.ndarray((surf.get_height(),surf.get_width(),4),np.uint8,
                          buffer=surf.get_data(),strides=(surf.get_stride(),4,1))
        # Work in strips. Key on the two costume colours, including their shaded folds.
        for y in range(0,len(pixels),96):
            strip=pixels[y:y+96,:,:3]
            b,g,r=strip.astype('int16').transpose(2,0,1)
            keep=((g-r>37)&(g-b>28)&(g<200))|((r-g>50)&(b-g>26)&(r>b))
            gray=(19*b+183*g+54*r).astype('uint16')>>8
            weight=np.where(keep,256,round(a['saturation']*256)).astype('uint16')
            # Peach through umber, including cel shadows. Preserve the stronger costume keys.
            skin=(r>107)&(r-g>21)&(r-g<91)&(g-b>12)&(g-b<58)&(r-g<3*(g-b))
            np.maximum(weight,192,out=weight,where=skin)
            for j,ch in enumerate((b,g,r)):
                strip[:,:,j]=(gray*(256-weight)+ch.astype('uint16')*weight)>>8
        surf.mark_dirty()
    col,alpha=TINT[a['world']]
    c.save()
    K._rgb(c,col,alpha)
    c.paint()
    c.restore()

def shutter(c,u,previous=None):
    if not 0<=u<.4:return
    c.save()
    if previous is not None and u<.2:
        c.set_source_surface(previous,0,0)
        c.paint()
    c.translate(0,1120*ramp(.2-abs(.2-u),0,.2)-1120)
    for y in range(0,1120,80):
        grad(c,0,y,1920,80,'edf5f3','85949f')
        line(c,[(0,y+75),(1920,y+75)],'43525f',10)
        for x in (34,1886): oval(c,x,y+36,7,7,'596875',2)
    box(c,0,1062,1920,58,'475661',2)
    box(c,804,1020,312,63,'273440',14)
    box(c,822,1032,276,24,'cedcdf',9)
    c.restore()

SHUTTERS,LOCKED,PUSH,GRADES=set(),set(),set(),{}

def cut(key,action,view='medium',size='medium',dlg=False,*,transition=False,lock=False,push=False,**grade):
    from filmkit.chapters import beat
    if transition:SHUTTERS.add(action)
    if lock:LOCKED.add(action)
    if push:PUSH.add(action)
    if grade:GRADES[action]=grade
    return beat(sets.stage(key),view,action,size,dlg)

def frame(key,*people,size='medium'):
    bounds=[]
    for who,at in people:
        x,y=SL.marks(key)['stand'][at] if isinstance(at,str) else at
        h=K.height(who,SL.ppm(key,y)/K.PPM)
        half,top,foot={'full':(.39,1.15,-.1),'medium':(.43,1.16,.33),
                       'close':(.42,1.15,.56),'face':(.38,1.09,.64)}[size]
        bounds.append((x-half*h,x+half*h,y-top*h,y-foot*h))
    l,r,a,b=[fn(col) for fn,col in zip((min,max,min,max),zip(*bounds))]
    return (l+r)/2,(a+b)/2,min(1580/(r-l),930/(b-a))

def big_face(key,action,who,at='center',dlg=False):
    return cut(key,action,frame(key,(who,at),size='face'),'close',dlg,push=True)

class Frame:
    def __init__(self,s,*,set_live=True,**opts):
        self.s,self.t,self.id=s,s.u,s.shot.line['id']
        self.set_live,self.opts=set_live,opts
        self.key=SL.parse(s.stage)[0]
        self.data=lc_state(s.shot,**GRADES.get(s.shot.action,{}))
        if self.key in ('lc_kitchen','lc_cafeteria','lc_gate','lc_field'):
            _,tod,variant,flags,*_=SL.parse(s.stage)
            if variant in ('snow','cold','fog','mud') or flags.get('snow'):
                lc_state(s.shot,snow=variant not in ('mud','fog'))
        if self.key=='lc_cafeteria':
            opts.setdefault('count',self.data['lunches'] or 600)
            if self.data['world']=='drained':opts.setdefault('mood','still')
        if self.key=='lc_town' and self.data['days'] is not None:
            opts.setdefault('days',self.data['days'])
        if self.key in ('lc_bus','lc_stadium','lc_train','lc_station'):
            opts.setdefault('snow',int(self.data['snow']))

    def __enter__(self):return self
    def __exit__(self,error,*args):
        if not error and self.set_live:
            obs={('lunches' if k=='count' else k):v for k,v in self.opts.items() if k in ('days','count','snow')}
            lc_state(self.s.shot,**obs)
            sets.live(self.s,**self.opts)

    def version(self,who):return cast.clothes(who,self.id,self.s.stage)
    def _args(self,who,kw):
        ver=kw.pop('version',self.version(who))
        lc_state(self.s.shot,clothes={who:ver})
        over=kw.pop('over',{})
        base=C.wardrobe(who,ver)
        if 'emo' in kw:base.update(C.face(kw.pop('emo'),self.t))
        return dict(kw,over=lambda p:{**base,**(over(p) if callable(over) else over)})
    def on(self,who,move='idle',at='center',d=1,**kw):
        self.s.on(who,move,at,d,**self._args(who,kw))
    def seat(self,who,seat,move='sofa',**kw):
        self.s.seat(who,move,seat,**self._args(who,kw))
    def walk(self,who,start,end,**kw):
        self.s.walk(who,start,end,**self._args(who,kw))
    def put(self,y,fn,layer=0):self.s.put(y,fn,layer)
    def actor(self,who,y,fn):
        def paint(c):self.s.rigs[who]=fn(c)
        self.put(y,paint)
    def carry(self,who,kind,at='center',d=1,emo='neutral',**kw):
        x,y=self.s.xy(at)
        p=C.pose(who,self.t,d,emo,self.version(who))
        p.update(self.s._face(who,{})(p))
        if kind=='spoon':lc_state(self.s.shot,spoon=who)
        if kind=='box' and 'label' in kw and self.data['box']:lc_state(self.s.shot,box=kw['label'])
        self.actor(who,y,lambda c:T.carry(c,who,kind,x,y,self.t,d,self.s.scale(y),p=p,**kw))
    def taste(self,who,feeling,at='center',d=1,start=0,**kw):
        x,y=self.s.xy(at)
        scale=self.s.scale(y)
        if isinstance(kw.get('seat'),str):
            place=A.on_seat(SL,self.s.stage,kw['seat'],who)
            y=A.seat_y(who,place)
            kw['seat'],scale,d=place['seat'],place['scale'],place['d']
        self.actor(who,y,lambda c:T.taste(c,who,x,y,feeling,max(.22,self.t-start),d,
                   scale,version=self.version(who),**kw))
    def crowd(self,mood,amount=1):
        if self.key=='lc_stadium':
            if mood!='wait':self.opts[mood]=amount
        else:self.opts.update(mood=mood,crowd=True)
    def feed(self,fn):self.opts['screen']=fn
    def stairs(self,who,reverse=False,seconds=.44,**kw):
        if self.key=='lc_station':
            self.opts['view']='stairs'
            path=[(258+78*i,1062-30*i) for i in range(10)]
        elif self.key=='lc_stadium':
            self.opts['view']='steps'
            path=[(690+100*i,730+37*i) for i in range(12)]
        else:path=[self.s.xy(p) for p in ('top','middle','last','bottom')]
        if reverse:path.reverse()
        t=min(self.t/seconds,len(path)-1)
        i=min(int(t),len(path)-2)
        x,y=path[i]; X,Y=path[i+1]
        a=t-i
        self.on(who,'walk' if t<len(path)-1 else 'idle',
                (x+(X-x)*ramp(a),y+(Y-y)*ramp(a)-13*sin(pi*a)),1 if X>x else -1,
                travel=False,t=t*.4,**kw)

INSERT=(1200,675,2)
INK='302838'
def insert(f,paint):
    def draw(c):
        c.save()
        c.translate(1200,675)
        paint(c,f.t)
        c.restore()
    f.put(2000,draw)

def sign(f,words,col='fff0d2'):
    def draw(c,t):
        box(c,-425,-144,850,288,'763e2c',18,7)
        box(c,-402,-123,804,246,col,12,4)
        for x in (-378,378):
            for y in (-94,94):
                oval(c,x,y,8,8,'909799')
                line(c,[(x-4,y+4),(x+4,y-4)],INK,2)
        T.text(c,0,0,words,708,82)
    insert(f,draw)

def finger(c,x,y,angle=0,skin='ffd3aa',sleeve='225cbd',s=1):
    """Index fingertip at x,y. Sleeve arrives from the right."""
    c.save();c.translate(x,y);c.rotate(angle);c.scale(s,s)
    box(c,135,-24,940,116,sleeve,24,6)
    box(c,56,-23,129,110,skin,36,5)
    box(c,0,-23,132,47,skin,23,5)
    for j in range(3):
        box(c,54+12*j,18+21*j,64,30,skin,14,4)
    oval(c,23,0,13,9,'ffe1cb',2)
    box(c,174,-33,44,136,sleeve,11,5)
    c.restore()

def hand(f,kind,**opts):
    def paint(c,t):
        T.prop(c,kind,0,0,4,**opts)
        finger(c,151 if kind=='box' else 20,-55 if kind=='box' else 0,.3,s=1.5)
    insert(f,paint)

def printing(f,words):
    def draw(c,t):
        grad(c,-630,-380,1260,760,'92abb0','edf4eb')
        T.prop(c,'box',160,97,4)
        p=ramp(t,.15,.95);a=ramp(t,1,1.85)
        T.prop(c,'maker',-245,-95,4,label=words,printing=p if t<1 else 0)
        w=max(44,len(words)*8+10)*4
        x=-117+w*.5
        if t>=1:
            x+=(160-x)*a
            c.save();c.scale(4,4)
            T.tape(c,x/4,(-123+236*a)/4,words,(w+(264-w)*a)/4)
            c.restore()
        finger(c,(-136+w*p)*(1-a)+278*a+560*ramp(t,1.95,2.45),-125+235*a,.32,skin='b8714d',sleeve='438855')
    insert(f,draw)

def phone(f,left='BEN',right='OMAR',speaker='BEN'):
    def paint(c,t):
        for d,who in ((1,left),(-1,right)):
            c.save();c.rectangle(-820 if d==1 else 0,-460,820,920);c.clip()
            grad(c,-820,-460,1640,920,*(['805741','ffd181'] if d==1 else ['243950','9babbc']))
            for j in range(4):
                box(c,-d*300+120*j-180,-350,113,520,'ad9070' if d==1 else '4d647c',3,5)
            M.draw(c,'phone_call',who,-d*240,864,t,d,2.25,props=True,
                   over={**C.wardrobe(who,f.version(who)),'mouth':.5*abs(sin(t*10)) if who==speaker else 0})
            c.restore()
        line(c,[(0,-450),(0,450)],INK,9)
    insert(f,paint)

def SWANS(f):
    for j,who in enumerate(C.CROWD[:6]):
        f.on(who,'walk',(120+211*j+min(300,99*f.t),1110),travel=False,over={'look':(1,-.3),'tilt':-.09})

def CHAIR(f,who='NIA',taken=False,friend=None):
    f.opts['chair']=not taken
    if taken:f.on(who,at='wall')
    else:f.seat(who,'left','table',eat=False)
    if friend:f.seat(friend,'right','table',eat=False)

def HATCH(f,cook=''):
    f.opts.update(cook=cook or ('SAD' if f.id=='c13_n9' else 'NERVOUS' if f.id=='c13_n5' else ''),count=f.data['lunches'])
    f.on(C.CROWD[4],at=(870,1065),over={'look':(1,-1)})

def WINDOW(f):
    wedding=f.id=='c13_n2'
    f.opts.update(view='outside',riders=('GUS',),state='wedding' if wedding else 'normal',distance=0)
    f.on('BELL',at=(1730,1080),d=-1)

def HEDGE(f):
    if f.id.startswith('c13'):
        f.opts.update(state='bench')
        f.seat('NEIGHBOR1','left');f.seat('NEIGHBOR2','neighbour')
    else:
        f.opts.update(state='hedge')
        f.on('NEIGHBOR1');f.on('NEIGHBOR2',at='right',d=-1)

def RING(f):
    def paint(c,t):
        bag=f.id.startswith('c11')
        grad(c,-650,-370,1300,740,*(['482c34','1f1928'] if bag else ['874831','3d2428']))
        for j in range(25):
            y=-340+29*j
            line(c,[(x,y+8*sin(x/124+j)) for x in range(-650,700,38)],'f1b074',3,.12)
        if bag:
            for x in range(-600,620,35):line(c,[(x,164),(x+21,164)],'d09866',5)
            box(c,290,-308,350,195,'ffedc9')
            label(c,'NOV 24',402,-171,40)
        for y,col,w in [(21,INK,43),(18,'a65c23',34),(0,INK,38),(0,'ffc74b',29),(-6,'fff4ae',8)]:
            c.save();c.translate(0,y);c.scale(1,.66)
            c.arc(0,0,156,0,2*pi);K._rgb(c,col);c.set_line_width(w);c.stroke();c.restore()
        line(c,[(-118,-59),(-91,-76)],'ffffff',12)
        line(c,[(-119,65),(-115,74)],'894b29',4)
    insert(f,paint)

def SACK(f):
    def parcel(c,r):
        x,y=[sum(axis)/2 for axis in zip(*r['hands'].values())]
        T.prop(c,'box',x,y-9,r['h']/390,label=cast.EMPTY,opened=True)
        M._hands(c,dict(who='BEN',r=r))
    ben=f.id.startswith('c09')
    f.seat('BEN' if ben else 'GRUBB','sack','sit',hands='lap',slump=.18,emo='cry' if ben else 'neutral',over={} if ben else {'blink':1},after=parcel if ben else None)

def BOWL(f):
    f.opts.update(view='mic',mic=False,cry=float(f.id.startswith(('c01','c11'))),screen='19:00' if f.id=='c10_n1' else '')
    def rim(c):
        for y,col in [(1402,'61768d'),(1460,'d3e2ee'),(1520,'735240'),(1554,'ca7138')]:
            oval(c,1200,y,1870,572,col,7)
        for i in range(45):
            oval(c,1200+1120*sin(i*4),1170+88*cos(i*7+f.t*.17),15,7,'f8c866',2)
    f.put(1300,rim)

def HOT(f):
    if '_g' in f.id:f.carry('GRUBB','spoon',d=-1,emo='cry' if f.id.startswith('c11') else 'neutral')
    else:f.on('BEN',over={'look':(1,-.2)})

def MOP(f):
    if f.id.startswith('c13'):
        def rack(c):
            box(c,1434,723,72,44,'575f66',9)
            T.prop(c,'mop',1470,806,1)
            box(c,1458,733,24,20,'d1e1e4',3)
        f.put(930,rack)
        f.walk('BEN','left','right')
    else:f.carry('BEN','mop','left')

def BEANS(f):
    def paint(c,t):
        grad(c,-700,-350,1400,700,'556579','adbcc2')
        box(c,-450,-138,900,327,'c6d4d5',60,8)
        box(c,-424,-115,848,275,'859799',42,5)
        T.dish(c,'beans',-90,95,'sad' if f.id.startswith('c13') else 'joy',t,4)
        line(c,[(264,-41),(346,118)],INK,27)
        line(c,[(264,-41),(346,118)],'dae6ef',17)
        if f.id.startswith('c13'):
            for j in (-1,0,1):line(c,[(265,-40),(233+j*19,-102)],'dae6ef',12)
        else:oval(c,249,-58,39,52,'dce4e9',5)
    insert(f,paint)

def CALL(f):
    def paint(c,t):
        T.prop(c,'phone',0,0,7,label='GRANDMA')
        c.save();c.arc(0,-105,65,0,2*pi);c.clip()
        rect(c,-70,-180,140,150,'ffd99c')
        M.draw(c,'idle','GRANDMA',0,134,t,1,.65,over={'emo':'laugh'})
        c.restore()
        tap=ramp(t,.3,1) if f.id!='c07_n3' else 0
        finger(c,41+148*(1-tap),121,.29,sleeve='82394a',s=1.15)
    insert(f,paint)

def DANCE(f):f.crowd('dance')

def stroke(c,pts,col,w):
    line(c,pts,INK,w+7)
    line(c,pts,col,w)

def WORM(f):
    DANCE(f)
    def paint(c):
        t=f.t; a=2*pi*t
        c.save();c.translate(1020+70*t,1240)
        oval(c,0,0,258,17,'573936',0,.36,False)
        def wave(x):return -36-78*(.5+.5*cos(a-.018*x))**2
        hip=wave(-33); neck=wave(109)-24
        for j in (1,-1):
            foot=wave(-238)+13
            stroke(c,[(-31,hip+8*j),(-134,wave(-134)),(-223,foot)],'4c3540',32)
            stroke(c,[(-226,foot-16),(-226,foot+10)],'2c2631',23)
        stroke(c,[(-38,hip),(40,wave(40)-14),(106,neck)],'80513c',76)
        line(c,[(-8,hip-15),(79,neck-8),(98,neck-26)],'ad7651',6)
        for j in (1,-1):
            x=96+58*j-65*sin(2*pi*t)*.5
            stroke(c,[(87,neck),(56+47*j,neck*.54),(x,-16)],'80513c',27)
            oval(c,x+8,-10,23,12,'ae6947',4)
        # Reuse the actual head and spectacles above the articulated suit.
        c.save();c.translate(155,neck-48)
        c.rectangle(-102,-115,204,190);c.clip()
        K.draw(c,'HEADMASTER',-30,349,C.pose('HEADMASTER',t,1,'laugh'),t)
        c.restore()
        for j in (-1,1):poly(c,[(124,neck+8),(124+18*j,neck-3),(124+18*j,neck+20)],'982335')
        oval(c,124,neck+8,6,6,'d95d42')
        c.restore()
    f.put(1170,paint)

def OAR(f):
    f.opts.update(view='high',blue=.38)
    def draw(c):
        t=f.t
        x=1000+50*sin(t*2)
        p=C.pose('BEN',t,-1,'hurt','kitchen')
        scale=f.s.scale(1170)
        origin=(1110,1170)
        # Match the shaft to the actual reachable grips.
        p=A.touch(p,'BEN',*origin,scale,l=(x-23,895),r=(x+52,788))
        r=K.draw(c,'BEN',*origin,p,t,scale)
        f.s.rigs['BEN']=r
        from math import atan2
        (x,y),(u,v)=sorted(r['hands'].values(),key=lambda a:a[1])
        bx=x+(u-x)*(1090-y)/max(60,v-y)
        oval(c,1200,1295,1420,312,'c7d8ea',8)
        oval(c,1200,1320,1420,303,'c6793e',7)
        c.save();c.rectangle(0,0,2400,1090);c.clip()
        c.translate(x,y);c.rotate(atan2(x-u,v-y))
        stroke(c,[(0,-92),(0,430)],'99542d',20)
        line(c,[(-4,-90),(-4,408)],'f9b45c',5)
        box(c,-39,240,78,184,'bf7738',26,6)
        line(c,[(0,247),(0,499)],'fbd080',6)
        c.restore()
        M._hands(c,dict(who='BEN',r=r))
        for j in range(21):
            oval(c,1160+600*sin(j*2.1+t*.14),1120+54*cos(j*3+t),16,8,'ffbf65',2)
        oval(c,bx,1090,91,19,'f1a152',3)
        T.steam(c,bx,1082,'sad',.86,t,scale=1.5)
    f.put(1170,draw)

def SWIM(f):
    def paint(c,t):
        grad(c,-680,-390,1360,780,'a3f3de','136997')
        for j in range(12):
            x=-580+j*105
            poly(c,[(x,-360),(x+80,-360),(x-113,350)],'e8fff9',0,.11,False)
        for j in range(33):
            x=430*sin(17*j);y=275-((j*73+38*t)%580)
            oval(c,x,y,3+j%7,4+j%7,'d8ffff',1,.53,False)
        for d,skin,suit in [(-1,'ffd3a6','2654aa'),(1,'b57049','3b844b')]:
            stroke(c,[(d*345,-339),(d*211,-31),(d*44,62)],skin,65)
            stroke(c,[(d*128,18),(d*106,31)],suit,72)      # bare arms in the pool, a coloured band says who is who
            oval(c,d*36,65,55,46,skin,5)
        for j in range(4):
            box(c,-28+j*11,65+j*11,56,18,'b57049' if j%2 else 'ffd3a6',9,3)
        stroke(c,[(-44,42),(5,61)],'ffd3a6',21)
        stroke(c,[(47,41),(12,52)],'b57049',22)
        h=164 if f.id.startswith('c05') else -205
        for i in range(4):
            line(c,[(x,h+i*9+9*sin(x/48+t)) for x in range(-640,660,16)],'f4ffff',5,.7)
        if h>0:
            grad(c,-640,-400,1280,550,'ffe6b9','b4eee5')
            for j in range(-6,7):box(c,j*100,10,100,72,'75b6ce',1,2)
            for d,who,col in [(-1,'BEN','285bb8'),(1,'OMAR','348657')]:
                x=d*172
                c.save();c.rectangle(x-162,-256,324,416);c.clip()
                M.draw(c,'idle',who,x,672,0,-d,2,over={'emo':'laugh','_outfit':{'costume':'tee','hair':'slick'}})
                c.restore()
                oval(c,x,-162,148,70,col,6)
                line(c,[(x-134,-147),(x,-116),(x+134,-147)],'fffce4',9)
            grad(c,-630,153,1260,239,'61cfda','3484ae')
            for j in range(6):
                line(c,[(x,160+39*j+8*sin(x/48)) for x in range(-630,650,20)],'e8ffff',6,.6)
    insert(f,paint)

def CHEESE(f):
    def paint(c,t):
        grad(c,-650,-380,1300,760,'493035','916140')
        box(c,-421,-236,842,472,'c47a42',53,8)
        box(c,-390,-205,780,410,'ebac64',40,4)
        for j in range(17):
            y=-178+j*22
            line(c,[(-368,y),(356,y+14*sin(j))],'945137',3,.24)
        def bread(x,y):
            box(c,x-150,y-128,300,256,'ac542c',49,6)
            box(c,x-141,y-129,282,239,'ffcf77',45,4)
            box(c,x-128,y-117,256,215,'fff0bc',36,0)
            for j in range(19):
                oval(c,x+101*sin(j*5),y+79*cos(j*7),5+j%4,4,'e9c381',0,1,False)
        bread(-38,34)
        p=ramp(t,0,.9);a=ramp(t,1.1,2.55)
        x=-38-420*(1-p)
        poly(c,[(x-126,-112),(x+170,-82),(x+119,169),(x-168,134)],'ffb721',6)
        for dx,dy in [(82,-68),(112,8),(-96,90)]:oval(c,x+dx,dy,14,12,'df8424',0,1,False)
        finger(c,x-80-600*ramp(t,.91,1.52),41,pi-.25)
        x=710-748*a
        bread(x,14)
        finger(c,x+75+550*ramp(t,2.6,3.2),4,.21,s=1.4)
        T.steam(c,-51,-90,'sad',ramp(t,2.45,3.35),t,scale=2)
    insert(f,paint)

# Camera matches are independent of the size of the set's native marks.
LENSES={'SWANS':(1090,830,1.01),'CHAIR':(1880,936,1.83),'HATCH':(1190,394,1.48),
        'WINDOW':(1600,665,2),'HEDGE':(1200,675,.8),'SACK':(388,548,1.85),
        'BOWL':(1200,675,.8),'MOP':(950,779,1.3),'WORM':(1170,961,1.39)}
def reprise(key,action,picture,dlg=False,**opts):
    if picture=='HOT':
        return big_face(key,action,'GRUBB' if '_g' in action else 'BEN',dlg=dlg)
    view=LENSES.get(picture,INSERT)
    return cut(key,action,view,'close' if view==INSERT else 'medium',dlg,
               push=True,lock=picture=='RING',**opts)

def examples():
    from pathlib import Path
    from types import ModuleType
    from filmkit import film,core
    import sys
    root=Path(__file__).resolve().parent
    film.load(root)
    from filmkit import chapters
    demo=ModuleType('kit_examples')
    exec((root/'KIT.md').read_text().split('```python')[1].split('```')[0],vars(demo))
    chapters.CH.append(demo)
    times=dict(ripple=.72,dance=.6,beans=1,hot=.7,bite=2.05,tape=1.27,chair=.8,
               ring=1,pool=1,bread=2.28,stir=1.12,truth=1)
    for lid,beats,*_ in demo.CUTS:
        for key,cam,size,name,dlg in beats:
            if sys.argv[1:] and name not in sys.argv[1:]:continue
            print(name,flush=True)
            sh=core.Shot(lid+'_01',dict(id=lid,who='N'),0,120,key,cam,size,name,0,dlg)
            im=core.render_frame(round(times[name]*30),sh)
            im.resize((1024,576)).save(root/f'assets/kit_{name}.jpg',quality=93)
            core.background.cache_clear()
if __name__=='__main__':examples()
