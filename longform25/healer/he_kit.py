"""St Wren chapter helpers. All coordinates in plate pixels unless noted."""
from math import sin,cos,pi
from pathlib import Path
from functools import lru_cache
import cairo,json
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import rect,box,line,oval,poly,label,grad
import cast,sets,he_people as P,he_things as T

ROOT=Path(__file__).resolve().parent
MOVES={}
MEMORIES=set()
TINT=dict(night='6689c6',day='fff3de',dawn='ffbaad',dusk='ff956e',grey='708990',puppet='f7a38b')

def ramp(t,a=0,b=1):
    k=min(1,max(0,(t-a)/(b-a)))
    return k*k*(3-2*k)

def world(c,line_id,stage='',memory=False):
    light=cast.state(line_id,stage)['light']
    c.save()
    if light in ('night','puppet'):c.set_operator(cairo.OPERATOR_SCREEN)
    rect(c,0,0,1920,1080,TINT[light],.12 if light=='night' else .065)
    if memory:
        c.set_operator(cairo.OPERATOR_OVER)
        rect(c,0,0,1920,1080,'fff1e5',.1)
        for x,y,w,h in [(0,0,1920,24),(0,1056,1920,24),(0,0,24,1080),(1896,0,24,1080)]:
            rect(c,x,y,w,h,'fff7e9',.85)
    c.restore()

def transition(c,u):
    """Folded hospital curtain clears frame. Opt in only between scenes."""
    if not 0<=u<.38:return
    c.save()
    c.translate(-2010*ramp(u,0,.38),0)
    for i in range(18):
        x=i*110
        rect(c,x,0,111,1080,'82cabe')
        rect(c,x,0,24,1080,'619e9c')
        rect(c,x+35,0,26,1080,'b5ece0')
        rect(c,x,874,111,28,'fffdf4',.65)
    c.restore()

def cut(key,action,view='medium',size='medium',dlg=False,*,push=False,pan=None,transition=False,memory=False):
    from filmkit.chapters import beat
    key=sets.stage(key)
    MOVES[action]=(push,pan,transition)
    if memory:MEMORIES.add(action)
    return beat(key,view,action,size,dlg)

def frame(key,*people,size='medium'):
    key=sets.stage(key)
    bounds=[]
    for who,at in people:
        x,y=SL.marks(key)['stand'][at] if isinstance(at,str) else at
        h=K.height(who,SL.ppm(key,y)/K.PPM)
        half,top,foot={'full':(.39,1.15,-.1),'medium':(.43,1.16,.33),
                       'close':(.38,1.12,.54),'face':(.35,1.09,.61)}[size]
        bounds.append((x-half*h,x+half*h,y-top*h,y-foot*h))
    l,r,a,b=[fn(col) for fn,col in zip((min,max,min,max),zip(*bounds))]
    return (l+r)/2,(a+b)/2,min(1660/(r-l),965/(b-a))

def big_face(key,action,who,at='center',dlg=False):
    return cut(key,action,frame(key,(who,at),size='face'),'close',dlg,push=True)

def two_faces(key,action,left,right,dlg=False):
    return cut(key,action,frame(key,left,right,size='close'),'close',dlg,push=True)

@lru_cache(1)
def timing():
    # words.json is flat. global.json assigns those same triples to line IDs.
    words=json.loads((ROOT/'out/words.json').read_text())
    lines=json.loads((ROOT/'out/global.json').read_text())['lines']
    triples=set(map(tuple,words))
    return {l['id']:[w for w in l['words'] if tuple(w) in triples] for l in lines}

def word(lid,phrase,n=1):
    words=timing()[lid]
    clean=lambda w:w.lower().strip(".,?!…“”").replace('’',"'")
    tokens=[clean(w) for _,_,w in words]
    target=list(map(clean,phrase.split()))
    for i,w in enumerate(words):
        if tokens[i:i+len(target)]==target:
            n-=1
            if not n:return w[0]
    raise KeyError((lid,phrase,n))

def montage(f,first,*beats):
    """Callbacks take (f, elapsed_seconds). First picture holds until first cue."""
    fn,start=first,f.s.t-f.t
    for cue,picture in beats:
        t=word(f.id,*(cue if isinstance(cue,tuple) else (cue,)))
        if t>f.s.t:break
        fn,start=picture,t
    return fn(f,f.s.t-start)

def he_state(shot,clothes=None,**actual):
    return cast.check(shot.line,shot.stage,clothes,**actual)

class Frame:
    def __init__(self,s,*,set_live=True,**opts):
        self.s,self.t,self.id=s,s.u,s.shot.line['id']
        self.opts,self.set_live=opts,set_live
        self.key=SL.parse(s.stage)[0]
        self.data=he_state(s.shot)
        self.p=min(1,s.u/max(.01,s.length))
        if self.key=='he_valley':opts.setdefault('fall',int(self.data['broken'] or self.id=='c01_n7'))
        if self.key.startswith('he_bank'):
            if self.id in ('c01_n7','c07_n1'):opts.setdefault('layout',1)
            if self.id=='c01_n7' or cast.ORDER[self.id]<cast.ORDER['c07_o2']:opts.setdefault('join',0)
            elif self.id=='c07_o2':opts.setdefault('join',ramp(self.p))
            elif self.id=='c07_n12':opts.setdefault('wave',wave(s.t))
            elif self.id in ('c07_n13','c07_n14','c07_n15'):
                opts.setdefault('wave',1)
                opts.setdefault('glow',1-ramp(self.p) if self.id=='c07_n13' else 0)
    def __enter__(self):return self
    def __exit__(self,error,*args):
        if not error and self.set_live:sets.live(self.s,**self.opts)
    def put(self,y,fn,layer=0):self.s.put(y,fn,layer)
    def actor(self,who,y,fn):
        def draw(c):self.s.rigs[who]=fn(c)
        self.put(y,draw)
    def _args(self,who,d,move,kw):
        over=kw.pop('over',{})
        after=kw.pop('after',None)
        clothes=cast.clothes(who,self.id)
        fields={k:kw.pop(k) for k in list(kw) if k in (*clothes,'emo','stick','pull','mouth','look','face_roll','_wear')}
        seen={}
        def change(p):
            # Keep Scene's fitted walk/seat pose. Add only the film-specific fields.
            base=P.pose(who,self.t,d,line_id=self.id,**{**clothes,**fields})
            extra={k:base[k] for k in ('week','hospital','race','dino','gloves','new','casts','spoons','_wear') if k in base}
            extra.update({k:base[k] for k in ('emo','mouth','reach','elbows','arms_front','motion_yaw') if k in base and (k in fields or (who=='PIKE' and k in ('emo','mouth')) or 'pull' in fields)})
            extra.update(fields)
            if '_wear' in base:extra['_wear']=base['_wear']
            if move=='drum':extra.update(drumming=True,arms_front=True)
            extra.update(over(p) if callable(over) else over)
            seen.update(p,**extra)
            seen['d']=d
            if who in P.PEOPLE:
                actual={**extra,**(extra.get('_wear') or {}),**(kw.get('wear') or {})}
                if 'outfit' in kw:actual['outfit']=kw['outfit']
                he_state(self.s.shot,clothes={who:actual})
            return extra
        def finish(c,r):
            P.finish(c,r,seen,self.t)
            if after:after(c,r)
        return dict(kw,over=change,after=finish)
    def on(self,who,move='idle',at='center',d=1,**kw):
        self.s.on(who,move,at,d,**self._args(who,d,move,kw))
    def seat(self,who,seat,move='sofa',**kw):
        self.s.seat(who,move,seat,**self._args(who,kw.get('d',1),move,kw))
    def walk(self,who,start,end,**kw):
        d=1 if self.s.xy(end)[0]>self.s.xy(start)[0] else -1
        return self.s.walk(who,start,end,**self._args(who,d,'walk',kw))
    def enter(self,who,at='center',side=-1,**kw):
        return self.walk(who,(-120 if side<0 else 2520,self.s.xy(at)[1]),at,**kw)
    def leave(self,who,at='center',side=1,**kw):
        return self.walk(who,at,(-120 if side<0 else 2520,self.s.xy(at)[1]),**kw)
    def crowd(self,x0,x1,y0,y1,**kw):
        kw.setdefault('states',[(0,'watch'),(.6,'gasp')])
        self.s.crowd(x0,x1,y0,y1,**kw)
    def parallax(self,paint,dx=140,y=1900):
        def draw(c):
            c.save();c.translate(-dx*self.p,0);paint(c);c.restore()
        self.put(y,draw)

def insert(f,paint):
    def draw(c):
        c.save();c.translate(1200,675);paint(c,f.t);c.restore()
    f.put(3000,draw)

def phone(f,views=None,live=True):
    insert(f,lambda c,t:T.phone(c,0,145+4*sin(t*3),8,views,live))

def paper(f,title='ST. WREN’S',text='CLOSING IN 30 DAYS'):
    def paint(c,t):
        c.rotate(-.07+.014*sin(t*3))
        box(c,-436,-302,884,622,'34445a',8,0,.3)
        box(c,-450,-320,900,640,'fff9eb',8,5)
        for a,b in ((76,26),(26,76)):rect(c,-344-a/2,-209-b/2,a,b,'cc5154')
        label(c,title,4,-204,54,'246964')
        rect(c,-372,-133,744,6,'8bc7b6')
        label(c,text,0,-25,min(60,1140/max(1,len(text))),'493544')
        for i in range(3):rect(c,-360,90+i*38,650-i*95,9,'c0b9ad')
    insert(f,paint)
letter=paper

def review(start=0,stop=None):
    """Render the actual KIT snippets in an isolated process, without writing film output."""
    from filmkit import core,chapters
    from types import ModuleType
    from PIL import Image
    module=ModuleType('kit_examples')
    core.modules()
    for part in (ROOT/'KIT.md').read_text().split('```python')[1:]:
        exec(part.split('```')[0],module.__dict__)
    chapters.CH.insert(0,module)
    data=json.loads((ROOT/'out/global.json').read_text())
    lines={l['id']:l for l in data['lines']}
    for lid,(beat,) in module.CUTS[start:stop]:
        key,cam,size,action,dlg=beat
        l=lines[lid]
        a,b=round(l['t0']*core.FPS),round(l['t1']*core.FPS)
        shot=core.Shot(lid+'_01',l,a,b,key,cam,size,action,0,dlg)
        print(action,flush=True)
        sample={'solo':'drum','inhale':'breath','pike':'yawn','chain':'yawn','wavefront':'riverbank'}
        frame=round(word(lid,sample[action])*core.FPS) if action in sample else (a+b)//2
        im=core.render_frame(frame,shot)
        im.resize((1280,720),Image.Resampling.LANCZOS).save(ROOT/'assets'/('kit_'+action+'.jpg'),quality=93)
        SL.S.clear_cache()

VIEWS=dict(PLASTERS=(1200,675,1.09),TOUCH=(1200,675,1.09),NOTHING=(1200,675,1.09),HANDS=(1200,675,1.09),
           BEDS=(1200,675,.8),YAWN=(1200,675,.8),DRUM=(1200,675,.8),
           VEND=(370,585,1.91),CUPBOARD=(1910,608,1.78),LIFT=(1060,608,1.78),
           SOUP=(466,661,2.11),RACE=(1200,675,.8),BREATH=(1200,594,1.73),
           LINE=(1200,650,.83),YAWN_CLOSE=(1200,620,1.56))
def reprise(key,action,picture,dlg=False):
    name=picture if isinstance(picture,str) else picture.__name__
    wide=name in ('YAWN','BEDS','RACE','LINE','DRUM')
    return cut(key,action,VIEWS[name],'wide' if wide else 'close',dlg,push=True)

def TOUCH(f,who=None,t=None,**kw):
    who=who or {2:'PIKE',5:'IVY',7:'SHIN'}.get(f.data['ch'],'TEO')
    if t is None:
        t=f.t
        if f.id in ('c01_n2','c02_n3','c05_n5'):t=f.s.t-word(f.id,'Gold')
        if f.id=='c01_n1':t=0
    f.put(3000,lambda c:T.TOUCH(c,t,who,**kw))

def NOTHING(f,u=None,dino=None):
    f.put(3000,lambda c:T.NOTHING(c,f.p if u is None else u,dino=f.data['dino'] if dino is None else dino))

def HANDS(f,u=None,who=None,t=0):
    who=who or ('ROSIE3' if f.id=='c02_n8' else 'ROSIE')
    f.put(3000,lambda c:T.HANDS(c,ramp(f.p,0,.47) if u is None else u,who=who,t=t))

def BEDS(f,patients=None):
    count=f.data['beds'] if patients is None else patients
    if count is None:raise ValueError('Supply patients outside the four BEDS lines')
    if f.data['beds'] is not None:he_state(f.s.shot,beds=count)
    f.opts.update(patients=count)
    if f.id=='c06_n8':f.opts['cast']={1:'BEN'}

def wave(t):
    a,b,c=[word('c07_n12',w) for w in ('gold','down','candles')]
    return max(0,min(1,(t-a)/(3*(b-a)) if t<b else (1+2*(t-b)/(c-b))/3))

def _yawn(f):
    if f.id!='c07_n14':return sin(pi*f.p)**2
    return (ramp(f.s.t,word(f.id,'people'),word(f.id,'yawn'))*
            (1-ramp(f.s.t,word(f.id,'same'),timing()[f.id][-1][1])))

def PLASTERS(f,healed=None):
    active=f.data["dino"]
    if f.id=="c08_n6":
        active=f.s.t>=word(f.id,"sticks")
        if healed is None:healed=f.s.t>=word(f.id,"works")
    if not healed:return NOTHING(f,dino=active)
    def clean(c):
        T.NOTHING(c,f.p)
        with T.at(c,1200,675,3):
            rect(c,-62,42,104,66,T.light)
    f.put(3000,clean)

def YAWN(f,yawn=None):
    f.opts.update(join=1,wave=1,glow=0,yawn=_yawn(f) if yawn is None else yawn)

def hand(f,kind='TOUCH',**kw):
    return {'TOUCH':TOUCH,'HANDS':HANDS,'NOTHING':NOTHING}[kind](f,**kw)

def YAWN_CLOSE(f):
    f.opts.update(join=1,wave=1,glow=0,yawn=_yawn(f))
    def draw(c):
        for i,who in enumerate(('NIA','PIKE','OMAR')):
            u=_yawn(f)
            d=1 if i!=2 else -1
            r=P.draw(c,who,826+375*i,1190 if i==1 else 1180,
                     f.t,d,1.59,move='yawn',emo='surprise',line_id=f.id,stick=False,blink=u,mouth=u*.98,face_roll=-.12*d*u)
            if i==1:
                x,y=r['collar']
                T.parrot(c,x-79,y+39,.92,-1,f.t,u)
    f.put(1500,draw)

def BREATH(f,u=None):
    if u is None:
        u=ramp(f.s.t,word(f.id,'Ivy'),word(f.id,'life')) if f.id=='c05_n5' else ramp(f.p,.1,.75)
    def draw(c):
        r=P.draw(c,'IVY',1200,1190,f.t,1,2.53,line_id=f.id,emo='scared' if u<.55 else 'surprise',
                 blink=1-u,mouth=.67*u,shrug=u*.046,root_y=-.026*u,motion_yaw=.13)
        x,y,h=r['head'];x+=h*.13;y+=h*.42
        for side in (-1,1):line(c,[(x+side*.82*h,y-.24*h),(x+side*.44*h,y-.08*h)],'b6d7dc',7)
        line(c,[(x,y+.31*h),(x+11,y+.64*h),(x+160,y+1.2*h),(x+200,1010)],'8abfc1',18)
        oval(c,x,y,.46*h,.36*h,'c4f5fb',5,.42)
        oval(c,x,y+.04*h,.37*h,.24*h,'ffffff',0,.54*sin(pi*u))
        box(c,x-19,y+.28*h,38,28,'43888f',6,3)
        oval(c,x-.2*h,y-.17*h,17,7,'ffffff',0,.82)
    f.put(1400,draw)

def SLEEP(f,place='vend'):
    if place=='soup':
        dip=ramp(f.p,.06,.46)-.61*ramp(f.p,.67,.96)
        f.seat('BEN','diner','table',d=1,over=dict(blink=1,face_roll=.4+.55*dip,
               lean=.09+.9*dip,root_x=-.19*dip,head_x=-.06*dip,mouth=0,reach={'l':(-.16,-.18),'r':(.24,-.19)}))
        def splash(c):
            for i in range(7):
                k=ramp(f.p,.37,.64)
                oval(c,468+(i-3)*(14+17*k),728-4*k*(1-k)*(46+16*(i%3)),8,11,'f5ab4d',1,sin(pi*k))
        f.put(1201,splash)
        return
    x,y,d={'vend':(570,1010,-1),'cupboard':(1910,887,1),'lift':(1178,891,1)}[place]
    if place!='vend':f.opts[place]=ramp(f.p,0,.36)
    if place=='lift':
        def buttons(c):
            box(c,1258,408,71,280,'38516a',8,3)
            for i in range(6):
                oval(c,1294,435+45*i,16,16,'fc8b81' if f.p>=.08*i else 'afc7cb',2)
                label(c,str(6-i),1294,435+45*i,19,'fffafa')
        f.put(880,buttons)
    if place=='cupboard':
        def linen(c):
            for j in (1660,2012):
                for i in range(7):
                    box(c,j,846-i*55,149,54,'f6fbff' if i%2 else 'a2dfd6',23,3)
                    line(c,[(j+15,871-i*55),(j+111,871-i*55)],'7c9fab',4)
        f.put(908,linen)
    f.on('BEN',at=(x,y),d=d,over=dict(blink=1,face_roll=.32*d,lean=.15*d,
         mouth=.15+.12*sin(f.t*3),motion_yaw=d*.24,root_y=.042+.006*sin(f.t*3)))

def DRUM(f):
    # Rise from behind each quilt at a different point in the opening roll.
    f.opts.update(patients=0)
    start=word(f.id,"wakes") if f.id=="c01_n3" else f.s.t-f.t
    def wake(c):
        for i,x,y,k in sets.A.row('he_ward'):
            a=ramp(f.s.t-start,.077*i,.077*i+.21)
            who=K.extra(31+i,'teen')
            c.save();c.rectangle(x-130,y-464,260,244);c.clip()
            K.draw(c,who,x,y-348+K.height(who,.91)-45*a,
                   dict(emo='shock',blink=1-a,mouth=.65*a,face_roll=.04*sin(f.t*9+i)),f.t,.91,
                   top=('ef8465','75be9f','d58aa4')[i%3])
            c.restore()
    f.put(994,wake)
    def solo(c):
        c.save();c.translate(140,0)
        t=f.t
        for x in (1194,1555):
            line(c,[(x,973),(x,1220)],'425770',28)
            oval(c,x,1222,26,25,'384454',3)
        box(c,1169,960,417,37,'9ab8cc',12,5)
        box(c,1386,895,176,66,'688797',24,4)
        oval(c,1474,899,91,18,'c5e0e7',4)
        r=P.draw(c,'TEO',1050,1230,t,1,1.93,move='drum',line_id=f.id,spoons=False,
                 reach={'l':(.103,-.61),'r':(.335,-.585)},motion_yaw=.25)
        for i,lab in enumerate('lr'):
            x,y=r['hands'][lab]
            lift=.5-.5*cos(2*pi*t/.52+i*pi)
            target=(1302,946) if i==0 else (1420,884)
            dx,dy=target[0]-x,target[1]-y
            angle=lift*(1.19 if i else .86)
            a=x+dx*cos(angle)+dy*sin(angle);b=y+dy*cos(angle)-dx*sin(angle)
            for col,w in (('303347',17),('dce9ee',9)):line(c,[(x,y),(a,b)],col,w)
            oval(c,a,b,30,17,'e4f1f6',4)
            oval(c,a,b,19,8,'98b9ce',0)
            oval(c,x,y,17,16,'d79b72',2)
            if lift<.16:
                for j in (-1,0,1):
                    line(c,[(a+43+j*15,b-15),(a+63+j*37,b-54+18*j)],'fffaf1',8,1-lift/.16)
        c.restore()
    f.put(1230,solo)

def LINE(f):
    if f.key=='he_street':
        f.opts.update(queue=18,shift=8*sin(f.t*1.8))
        return
    # Follow the switchbacks painted on the valley and continue over the deck.
    path=[(2520,995),(2100,904),(2340,800),(1780,727),(765,727),(638,749),(195,621),(545,531),(302,400)]
    def draw(c):
        line(c,path[:4],'dcc8ad',38)
        for (x,y),(a,b) in zip(path,path[1:]):
            n=round(((x-a)**2+(y-b)**2)**.5/21)
            for i in range(n):
                u=(i+.48+.13*sin(f.t*2+i))/n
                X=x+u*(a-x);Y=y+u*(b-y)
                col=('da564f','86557d','368665','fa9440','fcf6e5')[i%5]
                skin=('f3c7a6','b87c5c','955336')[i%3]
                for d in (-1,1):line(c,[(X+d*3,Y-12),(X+d*4,Y)],'433a4c',4)
                box(c,X-7,Y-27,14,18,col,4,1)
                oval(c,X,Y-32+sin(f.t*3+i)*1.6,8,8,skin,1)
                oval(c,X,Y-37+sin(f.t*3+i)*1.6,8,4,('4b2e2b','663f30','fff3dc')[i%3],1)
    f.put(930,draw)

def RACE(f):
    f.opts['fall']=1
    def downhill(c):
        c.save();c.translate(1200,1055);c.rotate(.185)
        rect(c,-1600,-84,3200,850,'495268')
        rect(c,-1600,-84,3200,21,'e6ded6')
        travel=1570*f.t
        for i in range(-5,7):
            x=i*380-travel%380
            rect(c,x,144,193,17,'eeeae6')
            box(c,x,-237,24,162,'59627a',6,3)
            box(c,x-4,-230,32,43,'f5875c',6,2)
        x=-228+490*f.p
        c.translate(x,0)
        s=1.52
        g=T.rolling_bed(c,0,0,s,travel=travel+x,t=f.t,riders=('BEN',),sparks=True)
        P.draw(c,'OMAR',-188,g['top'][1],f.t,1,s,line_id=f.id,emo='shock',mouth=.8,
               lean=.05*sin(f.t*9),no_shadow=True,motion_yaw=.06,la=(-1.36,-.19),ra=(2.06,.26),reach={},
               ankles={'l':(-.13,-.039),'r':(.12,-.039)},root_y=.034)
        P.draw(c,'ROSIE',-780-70*f.p,0,f.t,1,1.34,move='run',line_id=f.id,emo='scared')
        c.restore()
    f.put(1600,downhill)
