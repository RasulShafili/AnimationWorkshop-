"""Saltby shot vocabulary. See KIT.md."""
from math import sin, cos, pi
import warnings, cairo
from filmkit.lib import K,M,A,SL,FX,OB,X,XF
from la_core import rect,grad,poly,line,oval,halo
import sets,cast,dr_people as P,dr_things as T,dr_ink as I
from sets import H,B
MOVES={}
TURNS=set()

def ramp(t,a=0,b=1):
    v=max(0,min(1,(t-a)/(b-a)))
    return v*v*(3-2*v)

def check(shot,clothes=None,**actual):
    a=cast.state(shot.line,shot.stage)
    def compare(who,expected,seen):
        for k,v in seen.items():
            if k in expected and v!=expected[k]:
                warnings.warn(f'{shot.id} {who} {k}={v}, expected {expected[k]}',stacklevel=3)
    compare('state',a,actual)
    for who,v in (clothes or {}).items():
        compare(who,cast.clothes(who,shot.line,shot.stage),v if isinstance(v,dict) else dict(version=v))
    return a

def world(c,lid,stage=''):
    light=cast.state(lid,stage)['light']
    tint=dict(lamp='ffae55',rain='96b2cd',night='5989c8',storm='578baf',grey='a1afbf',
              gold='ffba47',sun='ffdf84',studio='ffdb76',dusk='ffa883',day='fff2bf')
    c.save()
    if light in ('night','storm','lamp'):
        c.set_operator(cairo.OPERATOR_SCREEN)
        halo(c,320,20,1300,1000,'ffe6ad',.115)
    rect(c,0,0,1920,1080,tint[light],.065)
    c.restore()

def turn(c,u):
    if 0<=u<.4:
        x=2070*ramp(u,0,.4)-80
        poly(c,[(x-180,0),(x+80,0),(x-60,1080),(x-320,1080)],'fffae9')
        poly(c,[(x-180,0),(x-80,0),(x-320,1080)],'d6bc9d')
        for i in range(11):oval(c,x+47-13*i,40+i*100,12,14,'593b34')

def cut(key,action,view='medium',size='medium',dlg=False,*,push=.025,pan=(0,0),transition=False):
    from filmkit.chapters import beat
    MOVES[action]=(pan,push)
    if transition:TURNS.add(action)
    return beat(sets.stage(key),view,action,size,dlg)

def frame(key,*people,size='face'):
    bounds=[]
    for who,at in people:
        x,y=SL.marks(key)['stand'][at] if isinstance(at,str) else at
        h=K.height(who,SL.ppm(key,y)/K.PPM)
        half,top,foot={'full':(.39,1.15,-.1),'medium':(.43,1.16,.33),
                       'close':(.37,1.15,.52),'face':(.38,1.10,.59)}[size]
        bounds.append((x-half*h,x+half*h,y-top*h,y-foot*h))
    l,r,a,b=[fn(col) for fn,col in zip((min,max,min,max),zip(*bounds))]
    return (l+r)/2,(a+b)/2,min(1580/(r-l),930/(b-a))

def big_face(key,action,who,at='center',dlg=False):
    return cut(key,action,frame(key,(who,at)),'close',dlg)

def two_faces(key,action,left,right,dlg=False):
    return cut(key,action,frame(key,left,right,size='close'),'close',dlg)

def reprise(key,action,dlg=False):
    return cut(key,action,(1200,675,1),'close',dlg,push=.02)

class Frame:
    def __init__(self,s,*,set_live=True,**opts):
        self.s,self.id,self.t,self.p=s,s.shot.line['id'],s.u,min(1,s.u/s.length)
        self.key=SL.parse(s.stage)[0]
        self.put,self.opts,self.set_live=s.put,opts,set_live
        self.data=a=check(s.shot)
        if self.key in ('dr_cafe','dr_street'):
            opts.setdefault('state',a[self.key[3:]])
        if self.key=="dr_pier" and self.id=="c01_n7":opts.setdefault("down",1)
        if self.key=='dr_roof':opts.setdefault('moon',a['moon'])
        if self.key=='dr_mayor':opts.setdefault('page',a['moon']>0)
    def __enter__(self):return self
    def __exit__(self,error,*args):
        if not error and self.set_live:
            seen={k:self.opts[k] for k in ('dragon','whale','festival','sky') if k in self.opts}
            if 'state' in self.opts:seen[self.key[3:]]=self.opts['state']
            check(self.s.shot,**seen)
            sets.live(self.s,**self.opts)
    def _args(self,who,kw):
        a=cast.clothes(who,self.id,self.s.stage)
        seen={k:kw.pop(k) for k in a if k in kw}
        top=kw.get('wear',{}).get('top')
        if top and top!=('ffcc28' if a['version']=='yellow' else K.CAST[who]['top']):
            seen['version']=top
        check(self.s.shot,{who:seen})
        if 'emo' in kw:kw.setdefault('over',{})['emo']=kw.pop('emo')
        if 'outfit' in kw and who=='ROSIE' and (kw['outfit']=='coat')!=a['outside']:
            check(self.s.shot,{who:{'outside':not a['outside']}})
        if a['tape']:kw.update(tape=1,outfit='apron')
        return a
    def on(self,who,move='idle',at='center',d=1,**kw):
        s=self.s
        x,y=s.xy(at)
        m=kw.pop('m',SL.ppm(s.stage,y))
        z=kw.pop('z',y)
        t=kw.pop('t',self.t)
        a=self._args(who,kw)
        over=kw.pop('over',None)
        if callable(over):
            over=over(kw.get('p') or M.pose(move,t,d,who))
        face=s._face(who,over)({})
        def paint():
            return P.draw(s.c,who,x,y,m,t,move,d,a['ch'],a['outside'],over=face,**kw)
        s.q.at(z,s._keep(who,paint,kw.pop('hold',None),kw.pop('after',None),m))
    def seat(self,who,seat,move='sofa',**kw):
        q=A.on_seat(SL,self.s.stage,seat,who,kw.pop('d',None))
        self.on(who,move,q['seat'],q['d'],m=q['scale']*K.PPM,z=A.seat_y(who,q),seat=q['seat'],**kw)
    def walk(self,who,start,end,**kw):
        a=self._args(who,kw)
        wear=kw.setdefault('wear',{})
        if a['version']=='yellow':
            kw.update(outfit='coat')
            wear.update(top='ffcc28')
        if a['wet']:wear.update(shoes='aca49c')
        if who=='TEACHER':wear.update(scarf='bb3836')
        m=SL.ppm(self.s.stage,self.s.xy(end)[1])
        after=kw.pop('after',None)
        def details(c,r):
            P.details(c,r,m,self.t,a['ch'])
            if after:after(c,r)
        return self.s.walk(who,start,end,after=details,**kw)
    def enter(self,who,at='center',side=-1,**kw):
        return self.walk(who,(1200+side*1370,0),at,**kw)
    def exit(self,who,at='center',side=1,**kw):
        return self.walk(who,at,(1200+side*1370,self.s.xy(at)[1]),**kw)
    def parallax(self,y,paint,dx=-140):
        def draw(c):
            c.save()
            c.translate(dx*(self.p-.5),0)
            paint(c,self.t)
            c.restore()
        self.put(y,draw)

def reaction(f,x=1200,y=1140,n=5,seed=7):
    m=SL.ppm(f.s.stage,y)
    people=[(w,x+(i-(n-1)/2)*1.27*m,y,P.COLORS[i%len(P.COLORS)])
            for i,w in enumerate(K.crowd(n,seed,ages=('adult','teen','elder')))]
    f.put(y,lambda c:X.umbrella_crowd(c,people,f.t,m/K.PPM))

def insert(f,paint):
    f.set_live=False
    def draw(c):
        c.save()
        c.translate(240,135)
        paint(c,f.t)
        c.restore()
    f.put(3000,draw)

def hand(f,col='24212c'):
    def paint(c,t):
        c.scale(2,2)
        p=OB.Pen(c,230,1,0)
        T.book(p)
        x=285+225*f.p
        line(c,[(285,302),(x,302)],col,8)
        T.nib(c,p,x,302,col)
    insert(f,paint)

def paper(f,kind='paper',**kw):
    def paint(c,t):
        grad(c,0,0,1920,1080,'965638','d29764')
        for j in range(8):line(c,[(0,132*j),(1920,132*j+33)],'61382f',6,.4)
        if kind=='phone':kw.setdefault('screen',lambda q,w,h:OB.phone_home(q,w,h,t))
        m=dict(phone=5100,letter=4800,paper=2930)[kind]
        h=m*OB.REG[kind]['size_m'][1]
        getattr(OB,kind)(c,985,540+.5*h,m/(1+kw.get('open',0)),at='base',rot=-.06,**kw)
    insert(f,paint)

def phone(f,**kw):paper(f,'phone',**kw)
def letter(f,**kw):paper(f,'letter',**kw)

def memory(f,paint):
    def draw(c,t):
        paint(c,t)
        rect(c,0,0,1920,1080,'ffc066',.12)
        c.rectangle(0,0,1920,1080)
        c.set_source_rgb(1,.94,.81)
        c.set_line_width(122)
        c.stroke()
    insert(f,draw)

def montage(f,first,*beats):
    """(word, fallback fraction of shot, callback(f)) after first(f)."""
    fn=first
    words=f.s.shot.line.get('words',())
    tokens=[w.lower().strip('.,!?…') for _,_,w in words]
    cursor=0
    for word,fallback,paint in beats:
        phrase=word.lower().split()
        index=next((i for i in range(cursor,len(words)) if tokens[i:i+len(phrase)]==phrase),None)
        when=None
        if index is not None:
            when=words[index][0]
            cursor=index+len(phrase)
        if (f.p>=fallback if when is None else f.s.t>=when):fn=paint
    fn(f)

from functools import lru_cache

def _subject(c,name,m,t,options):
    kw=dict(options)
    if name=='dragon':kw.setdefault('r',2.3)
    if name=='cat':kw.setdefault('view','wave')
    if name=='omar2':
        I.omar_two(c,0,0,m,t,over={'no_shadow':True},**kw)
    else:I.draw(c,name,0,0,m,t,**kw)

@lru_cache(24)
def _page_scale(name,options):
    # Measure the live asset, including mistakes outside the nominal width.
    m=187 if name=='omar2' else 150 if name=='small' else min(575/I.WIDTH[name],394/dict(
        fish=.29,study=.32,cat=.54,sandwich=.25,knight=1.9,moon=9,head=3.7,
        small=3,dragon=44,hands=2.3,statue=2).get(name,.1))
    surface=cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA,None)
    _subject(cairo.Context(surface),name,m,0,options)
    x,y,w,h=surface.ink_extents()
    return m*min(1,282/max(1,-x),395/max(1,-y),368/max(1,x+w),38/max(1,y+h))

def _page(c,t,name,options,hand=False,peel=None):
    if not name:return T.PAGE(c,t,None,hand=hand)
    m=_page_scale(name,options)
    def art(q):_subject(q,name,m,t if peel and peel>.78 else 0,options)
    if peel is None:return T.PAGE(c,t,None,artist=art,hand=hand)
    T.PAGE(c,t,None,hand=False)
    c.save()
    c.scale(2,2)
    XF.peel(c,art,peel*XF.PEEL_T,510,460,page=(444,463,1),tilt=1,d=0,lift=22)
    c.restore()

@lru_cache(16)
def _strokes(name,options):
    """Follow connected dark marks on a coarse grid. Cache only coordinates."""
    import numpy as np
    def sample(subject):
        surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,960,540)
        c=cairo.Context(surface)
        c.scale(.5,.5)
        _page(c,0,subject,options)
        return np.frombuffer(surface.get_data(),dtype='uint8').reshape(540,960,4)[:,:,2].copy()
    art=sample(name)
    marks=(art<150)&(art!=sample(None))
    cells={}
    for j,i in zip(*np.where(marks.reshape(90,6,160,6).any(axis=(1,3)))):
        yy,xx=np.where(marks[j*6:j*6+6,i*6:i*6+6])
        cells[int(i),int(j)]=(float(6*i+xx.mean()),float(6*j+yy.mean()))
    path=[]
    x,y=80,0
    while cells:
        near=[(x+i,y+j) for i,j in ((1,0),(0,1),(-1,0),(0,-1),(1,1),(-1,1),(-1,-1),(1,-1)) if (x+i,y+j) in cells]
        x,y=near[0] if near else min(cells,key=lambda z:(z[0]-x)**2+(z[1]-y)**2)
        path.append(cells.pop((x,y)))
    if name=='cat':path.sort(key=lambda pt:pt[0]>610 and pt[1]<275)
    return path

def PAGE(f,name='cat',draw=1,peel=None,hand=None,zoom=1,center=(480,270),**opts):
    """draw and peel are separate fractions. A blank page uses name=None."""
    def paint(c,t):
        c.translate(960,540)
        c.scale(zoom,zoom)
        c.translate(-2*center[0],-2*center[1])
        options=tuple(sorted(opts.items()))
        if peel is not None:
            _page(c,t,name,options,peel=peel)
            return
        if name and draw<1:
            T.PAGE(c,t,None,hand=False)
            path=_strokes(name,tuple(sorted(opts.items())))
            n=int(max(0,draw)*len(path))
            c.save()
            for x,y in path[:n]:c.rectangle(2*x-16,2*y-16,32,32)
            c.clip()
            c.push_group()
            _page(c,t,name,options)
            c.pop_group_to_source()
            c.set_operator(cairo.OPERATOR_DARKEN)
            c.paint()
            c.restore()
            if path and hand is not False:
                c.scale(2,2)
                T.nib(c,OB.Pen(c,230,1,0),*path[max(0,n-1)])
        else:_page(c,t,name,options,hand=bool(hand))
    insert(f,paint)

def peel_world(f,name,page,landing,m,p=None,**kw):
    """page=(x,base,relative scale), landing=(x,floor). Paint over a sheet."""
    u=f.p if p is None else p
    def paint(c):
        def art(q):
            _subject(q,name,m,f.t if u>.8 else 0,kw)
        XF.peel(c,art,u*XF.PEEL_T,*landing,page=page,lift=m*.26)
    f.put(max(landing[1],page[1])+1,paint)

def SEAT(f,state=None):
    insert(f,lambda c,t:T.SEAT(c,t,state or f.data['seat']))

def FAMILY(f,state=None,**opts):
    insert(f,lambda c,t:T.FAMILY(c,t,state or f.data['family'],**opts))

def EYEBROWS(f,fix=None,pen=None):
    if fix is None:fix=ramp(f.p) if f.id=='c07_n12' else int(f.data['brow']>0)
    if pen is None and f.id=='c07_n11':pen='left' if f.p<.5 else 'right'
    def paint(c,t):
        grips=T.EYEBROWS(c,t,fix,False)
        if not pen:return
        right=pen=='right'
        v=2*f.p-int(right) if f.id=='c07_n11' else f.p
        c.scale(2,2)
        x,y=grips['brow_r' if right else 'brow_l']
        dx=(1 if right else -1)*(22-65*ramp(v,.06,.84))
        dy=(.62*dx if right else -.62*dx)
        tip=x/2+dx,y/2+dy
        line(c,[(x/2,y/2),tip],'191827',14)
        T.nib(c,OB.Pen(c,230,1,0),*tip,col='ffca20')
    insert(f,paint)

def CAFE(f,state=None,**opts):
    f.opts.update(state=state or f.data['cafe'],**opts)
    f.on('BELL',at='bell',prop='broom',emo='smile')

def CHAIR(f,vote=True):
    f.seat('BEN','ben',d=1)
    f.seat('OMAR2','omar',d=-1,emo='happy')
    if vote:cat_life(f,'vote',1165,963,240,z=1250)

def cat_life(f,kind='sit',x=1200,y=1180,m=None,z=None,d=1):
    if kind=='door':
        f.opts['opening']=ramp(f.p,.25,1)
        f.put(1160,lambda c:I.door_cat(c,f.t,f.opts['opening']))
        return
    m=m or SL.ppm(f.s.stage,y)
    def paint(c):
        view={'sell':'wave','vote':'wave','queue':'sit','sleep':'sit','direct':'wave'}.get(kind,kind)
        if kind=='sell':
            rect(c,x-.49*m,y,.98*m,.99*m,'863c36')
            for j in range(7):rect(c,x+(-.47+.14*j)*m,y,.12*m,.96*m,'ae5841')
            rect(c,x-.48*m,y+.15*m,.96*m,.22*m,'ffe7ae')
            B.label(c,'TICKETS',x,y+.31*m,.14*m,'67302a')
            rect(c,x-.52*m,y,1.04*m,.05*m,'f7bb57')
            for j in range(4):rect(c,x-.42*m,y-.018*m*(j+1),.17*m,.016*m,'fff4b8')
        xx=x+(.25*m*f.t*d if kind=='walk' else 0)
        I.draw(c,'cat',xx,y,m,f.t,view,d,blink=float(kind=='sleep'),look=.6*sin(f.t))
    f.put(y if z is None else z,paint)

def scribble(f,p=None):
    u=f.p if p is None else p
    def paint(c,t):
        T.FAMILY(c,t,'old',black=ramp(u,0,.55),hand=u<.55)
        eyes=ramp(u,.55,.83)
        if eyes:
            for d in (-1,1):
                x=970+d*235
                oval(c,x,535,103,86*eyes,'fffdf2')
                oval(c,x+18*d,535,29,58*eyes,'161320')
                oval(c,x+18*d+7,512,9,10*eyes,'ffffff')
                line(c,[(x-117*d,453),(x+123*d,354)],'fffdf2',25)
        if u>.84:
            c.push_group()
            T.EYEBROWS(c,t)
            c.pop_group_to_source()
            c.paint_with_alpha(ramp(u,.84,1))
    insert(f,paint)

def bike_chase(f,catch=False,y=1220):
    m=SL.ppm(f.s.stage,y)
    x=50+f.p*(1260 if catch else 1060)
    gap=(1.78-.72*ramp(f.p) if catch else 1.32+.32*f.p)*m
    pace=M.pose('run',1,1,'BEN')['travel']-M.pose('run',0,1,'BEN')['travel']
    t=(x+150)/(pace*K.height('BEN',m/K.PPM))
    f.on('BEN','run',(x,y),t=t,travel=False,emo='focused')
    f.put(y+1,lambda c:I.draw(c,'bike',x+gap,y,m,f.t))

def FIX(f,p=None):
    u=f.p if p is None else p
    def paint(c,t):
        x,y,m=-460,1660,2070
        grad(c,0,0,1920,1080,'566378','bdb3a3')
        for j in range(5):line(c,[(0,210*j),(1920,210*j+80)],'374354',7,.35)
        I.draw(c,'bike',x,y,m,t,speed=0,brake=u)
        if 0<u<1:
            a,b=(.44+.26*u,.665) if u<=.5 else (.62+.26*(u-.5),.62)
            c.scale(2,2)
            T.nib(c,OB.Pen(c,230,1,0),(x+a*m)/2,(y-b*m)/2)
    insert(f,paint)

def beach_roll(f,p=None,kneel=False):
    u=f.p if p is None else p
    f.opts.update(roll=1)
    def ink(c):
        c.save()
        c.rectangle(0,1095,163+1780*u,196)
        c.clip()
        c.translate(1055,1270)
        c.scale(1,.40)
        I.draw(c,'bridge',0,0,32,0)
        c.restore()
    f.put(1291,ink)
    # Invert the broom rig so the bristles stay at the end of the arch.
    x=163+1780*u
    v=(x-1055)/32
    y=1270-12.8*(8-3.8*(v/27)**2+2.8*max(0,1-abs(v-12)/3))
    if kneel:
        # Park on one section of the sheet while the nib finishes a short mark.
        m=130
        h=K.height('BEN',m/K.PPM)
        bx=x-.33*h
        gx,gy=OB.where('pen',x,y,m,at='tip',rot=-.55)['grip']
        def nib(c,r):OB.pen(c,*r['hands']['r'],m,rot=-.55)
        f.on('BEN','kneel',(bx,y+16),m=m,z=1292,after=nib,
             over=dict(reach={'r':((gx-bx)/h,(gy-y-16)/h)}))
        return
    pose=X.broom_draw(f.t)
    (a,b),(r,s)=[pose['reach'][lab] for lab in M.lead(1)]
    offset=(a-(a-r)/(b-s)*(b+.064))*K.height('BEN',123/K.PPM)
    stride=M.pose('walk',1,1,'BEN')['travel']*K.height('BEN',123/K.PPM)
    legs=M.pose('walk',(x-offset)/stride,1,'BEN')
    pose.update({k:legs[k] for k in ('ankles','stance','root_y')})
    f.on('BEN','broom_draw',(x-offset,y),m=123,z=1292,props=True,p=pose)

def bridge_rise(f,p=None):
    u=f.p if p is None else p
    if f.key=='dr_harbour':
        f.opts.update(bridge=ramp(u))
        return
    f.opts.update(roll=1)
    def rise(c):
        XF.peel(c,lambda q:I.draw(q,'bridge',0,0,32,f.t,proud=ramp(u,.72,1)),
                u*XF.PEEL_T,1160,681,page=(1055,1270,1),tilt=.40,lift=97)
    f.put(1291,rise)

def ladder(f,climb=None,stroke=None):
    """One braced ladder. Wide covers first contact, cut to EYEBROWS for reverse."""
    if climb is None:climb=ramp(f.p) if f.id=='c07_n9' else 1
    if stroke is None:stroke=f.p if f.id=='c07_n11' else 0
    m=SL.ppm(f.s.stage,1210)
    h=K.height('BEN',m/K.PPM)
    rail=1080
    y=1210
    top=1.43*h
    pose=M.climb(5*climb/.7,1,'BEN')
    bx=rail-M.LADDER_X*h
    by=y-pose['_climb']*h
    def support(c):
        line(c,[(rail,y-top),(rail+262,y)],'352935',29)
        line(c,[(rail,y-top),(rail+262,y)],'ec983c',18)
        line(c,[(rail,y-top*.42),(rail+154,y-top*.42)],'ffd16a',13)
        M.ladder(c,rail,y,h,top=1.43)
    f.put(1205,support)
    om=K.height('OMAR',m/K.PPM)
    reach={k:((rail+262*(1-j*om/top)-1380)/om,-j) for k,j in [('r',.55),('l',.65)]}
    f.on('OMAR',at=(1380,y),d=-1,over=dict(reach=reach,look=(-.6,-.8),emo='focused'))
    f.on('ROSIE',at='rosie',d=-1,over=dict(look=(-.7,-.85),emo='scared'))
    a=dict(hx=1290,hy=939,hm=244,down=.49+.51*climb)
    f.opts.update(a,ladder=False,dragon=True)
    def pen(c,r):
        OB.pen(c,*r['hands']['r'],m,rot=-2.15,col='ffca20')
    if climb>=1:
        x0,y0=H.grips(**a)['brow_l']
        delta=45*(ramp(stroke)-.5)
        gx,gy=OB.where('pen',x0+delta,y0+.55*delta,m,at='tip',rot=-2.15)['grip']
        if not stroke:gx,gy=rail+30,by-.48*h
        pose['reach']['r']=((gx-bx)/h,(gy-by)/h)
        pose.update(look=(1,0),emo='sad')
    f.on('BEN',at=(bx,by),m=m,z=1209,p=pose,after=pen if climb>=1 else None)

def rescue(f,p=None):
    u=f.p if p is None else p
    f.opts.update(hx=1080,hy=720,hm=202,down=1,brow=1,wet=1,dragon=True)
    m=226
    def lift(c):
        def sister(q,x,y,m,t):
            q.save()
            q.translate(x,y)
            q.scale(-1,1)
            P.rosie(q,0,0,m,t)
            q.restore()
        y=1250-m*(1.35*ramp(u)+.045*sin(2*f.t))
        for d in (-1,1):
            arm=[(1450+d*425,y-103),(1450+d*570,y+10),(1450+d*760,1450)]
            line(c,arm,'171520',156)
            line(c,arm,'fffef8',137)
        I.cradle(c,1450,1250,m,f.t,sister,lift=1.35*ramp(u))
    f.put(1240,lift)
