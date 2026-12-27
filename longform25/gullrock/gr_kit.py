"""Shared Gull Rock staging. See KIT.md for executable examples."""
from math import sin,cos,pi,hypot
from functools import lru_cache
from pathlib import Path
import json,warnings,cairo
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import line,oval,box,rect,grad,halo,poly
import cast,sets,gr_people as C,gr_things as T
from sets import prison as P,coast as S
ROOT=Path(__file__).resolve().parent
SHUTTERS,PUSH,GRADES,RHYMES=set(),set(),{},{}

def ramp(t,a=0,b=1):
    k=max(0,min(1,(t-a)/(b-a)))
    return k*k*(3-2*k)

def gr_state(shot,**actual):
    a=cast.state(shot.line,shot.stage)
    obs={**GRADES.get(getattr(shot,'action',''),{}),**getattr(shot,'gr',{}),**actual}
    for k in (*a,'clothes'):
        if k!='line' and hasattr(shot,k):obs.setdefault(k,getattr(shot,k))
    for who,v in obs.pop('clothes',{}).items():
        want=cast.clothes(who,shot.line,shot.stage)
        if not isinstance(v,dict):v={'version':v}
        for k,val in v.items():
            if val!=want[k]:warnings.warn(f'{shot.id} {who} {k}={val}, expected {want[k]}')
    for k,v in obs.items():
        if k in a and v!=a[k]:
            warnings.warn(f'{shot.id} {k}={v}, expected {a[k]}',stacklevel=2)
    return a

TINT=dict(sunrise='f8a29b',dawn='f9b4bc',autumn='ffac51',night='4786ab',storm='377fa1',
          breakfast='ffde85',dust='ffc36a',lamp='ffab48',grey='99a2ab',slate='648099',
          gold='ffbc53',sun='ffdf8d',fog='ffefe9',day='fff8d7')
def world(c,line_id,stage='',**opts):
    light=opts.get('light',cast.state(line_id,stage)['light'])
    c.save()
    dark=light in ('night','storm','lamp')
    if dark:c.set_operator(cairo.OPERATOR_SCREEN)
    rect(c,0,0,1920,1080,TINT[light],.105 if dark or light in ('fog','grey') else .055)
    if dark:halo(c,220,0,1280,1080,'ffe4b6',.12)
    c.restore()

def shutter(c,u,opening=False,previous=None):
    if not 0<=u<.4:return
    c.save()
    offset=1920*(ramp(u,0,.4) if opening else 2*ramp(u,0,.4)-1)
    if previous is not None:
        c.save();c.rectangle(offset+1920,0,1920,1080);c.clip()
        c.set_source_surface(previous,0,0);c.paint();c.restore()
    c.translate(offset,0)
    grad(c,0,0,1920,1080,'738692','243947')
    for x in range(0,1920,320):
        rect(c,x,0,8,1080,P.ink)
        for y in (35,1045):oval(c,x+26,y,10,10,P.light)
    for y in (94,822):box(c,0,y,1920,65,P.iron,2,7)
    box(c,618,212,684,321,P.ink,18,9)
    for x in range(680,1300,120):box(c,x,205,34,335,P.light,5,6)
    box(c,1580,598,221,102,P.ink)
    box(c,1600,625,175,29,P.gold)
    c.restore()

def cut(key,action,view='medium',size='medium',dlg=False,*,transition=False,push=False,**grade):
    from filmkit.chapters import beat
    if transition:SHUTTERS.add(action)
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

def two_faces(key,action,left,right,dlg=False):
    return cut(key,action,frame(key,left,right,size='close'),'close',dlg,push=True)

def drops(c,r,t):
    x,y,h=r['head']
    for i in range(7):
        a=-2.6+i*.35
        u=(t*1.3+i*.37)%1
        X=x+h*.86*cos(a);Y=y+h*(.84*sin(a)+.15*u)
        line(c,[(X,Y),(X-h*.035,Y+h*.12)],'dbffff',h*.032,.62)
    for d in (-1,1):
        u=(t*1.8+.23*d)%1
        oval(c,x+d*h*.85,y+h*(.1+u*.83),h*.032,h*.072,'baecfc',0,.8*(1-u))

def finish(c,r,a,t):
    x,y,h=r['head']
    if a['state'] in ('wet','muddy','blanket'):drops(c,r,t)
    if a['state']=='blanket':
        poly(c,[(x-h,y+h*.85),(x,y+h*1.18),(x+h,y+h*.85),(x+1.34*h,y+3.9*h),(x-1.34*h,y+3.9*h)],'c5ada1',5)
        for i in range(3):line(c,[(x-h,y+h*(1+i*.16)),(x+h,y+h*(2.1+i*.16))],'ffebca',h*.1)
    if a['scarf']:T.scarf_wear(c,r)
    return r

# The face transform already contains camera zoom and any local actor scale.
from contextvars import ContextVar
_mouth_mode=ContextVar('gr_wide_neutral',default=None)

def _close_face(c,p,t):
    mode=_mouth_mode.get()
    radius=hypot(*c.user_to_device_distance(1,0))
    if (mode is False or (mode is None and radius<=150) or
            p.get('mouth',0)>.05 or p.get('emo','neutral')!='neutral'):
        return C.anime(c,p,t)
    f=K._theta(p)/.93
    mx=.85*sin(f*1.11)
    width=.113*(1-.32*abs(f))*(.8 if p['_s']['male'] else 1)
    c.save()
    c.rectangle(-2,-2,4,4)
    c.rectangle(mx-.12,.417,.24,.11)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip();c.set_fill_rule(cairo.FILL_RULE_WINDING)
    C.anime(c,p,t)
    c.restore()
    c.save();c.translate(mx,.47);c.rotate(-.12*f)
    c.move_to(-width,-.004)
    c.curve_to(-width*.35,.009,width*.35,.009,width,-.004)
    K._rgb(c,'49222a');c.set_line_width(.028);c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.stroke();c.restore()

K._anime_face=_close_face

class Frame:
    def __init__(self,s,*,set_live=True,wide_neutral=None,**opts):
        if wide_neutral is not None:
            flush=s.flush
            def draw_queue():
                token=_mouth_mode.set(wide_neutral)
                try:return flush()
                finally:
                    _mouth_mode.reset(token)
                    s.flush=flush
            s.flush=draw_queue
        self.s,self.t,self.id=s,s.u,s.shot.line['id']
        self.opts,self.set_live=opts,set_live
        self.key,tod,v=SL.parse(s.stage)[:3]
        self.data=a=gr_state(s.shot)
        self.p=min(1,s.u/max(.01,s.shot.duration))
        if self.id=='c07_n9' and s.shot.line.get('words'):
            strike=next(t for t,_,w in s.shot.line['words'] if w.startswith('seven'))
            if s.t<strike:a['clock']=419
        h,m=divmod(a['clock'],60)
        if self.key=='gr_yard':
            h,m=divmod(opts.get('clock',P.yard_minutes(a)),60)
        defaults={}
        if self.key in ('gr_yard','gr_hall'):
            defaults.update(hour=h,minute=m,state=a['state'],scarf=a['scarf'])
            if self.key=='gr_hall':defaults.update(days=a['board'])
            else:defaults.update(wet=a['rain'] or a['ch']==12,fall=int(v in ('hole','fog') or cast.ORDER[a['line']]>cast.ORDER['c10_n5']),fog=int(v=='fog'))
        if self.key in ('gr_cell','gr_rock','gr_yard'):
            defaults.update(weather=a['rain'],lamp_on=a['lamp_on'])
        if self.key in S.places:
            defaults.update(rain=a['rain'],t=s.t)
        if self.key=='gr_corridor' and a['ch']>=10:defaults.update(doors=False)
        if self.key=='gr_pier':defaults.update(rain=float(a['rain']) if 'storm' in s.stage else .15*int(a['rain']))
        if self.key=='gr_home':
            defaults.update(minutes=a['clock'])
            if a['ch']==6:defaults.update(sun=max(0,(a['clock']-375)/26),lamp=int(self.id!='c06_n1'))
        if a['beam']:
            if self.key in ('gr_yard','gr_rock'):defaults.update(beam=True)
            elif self.key in S.places:defaults.update(beam=True,light=dict(period=3))
            else:self.beam()
        for k,val in defaults.items():opts.setdefault(k,val)
    def __enter__(self):return self
    def __exit__(self,error,*args):
        if error or not self.set_live:return
        o=self.opts
        check={k:o[k] for k in ('scarf','light','clicker','board','clock') if k in o and not isinstance(o[k],dict)}
        if 'state' in o:check['state']=o['state']
        if 'days' in o:check['board']=o['days']
        if 'hour' in o:check['clock']=60*o['hour']+o['minute']
        if 'minutes' in o:check['clock']=o['minutes']
        if 'rain' in o or 'weather' in o:check['rain']=bool(o.get('rain',o.get('weather')))
        if self.key=='gr_yard' and check.get('clock')==P.yard_minutes(self.data):
            check.pop('clock')
        if self.id=='c07_n9' and check.get('clock')==self.data['clock']:check.pop('clock')
        gr_state(self.s.shot,**check)
        sets.live(self.s,**o)
    def clothes(self,who,kw):
        a=cast.clothes(who,self.id,self.s.stage)
        for k in a:a[k]=kw.pop(k,a[k])
        gr_state(self.s.shot,clothes={who:a})
        return a
    def _args(self,who,kw):
        a=self.clothes(who,kw)
        base=C.wardrobe(who,a['version'],a['state'])
        if a['version']=='pillowcase':base.update(head_overlay=C.pillowcase)
        if 'emo' in kw:base.update(C.face(kw.pop('emo'),self.t))
        over,after=kw.pop('over',{}),kw.pop('after',None)
        def decorate(c,r):
            if self.data['light'] in ('night','storm','lamp'):
                x,y,h=r['head']
                line(c,[(x+h*.96*cos(i*.08),y+h*.96*sin(i*.08)) for i in range(-32,-23)],'ffe1a4',h*.048,.55)
            finish(c,r,a,self.t)
            if after:after(c,r)
        return dict(kw,over=lambda p:{**base,**(over(p) if callable(over) else over)},after=decorate)
    def on(self,who,move='idle',at='center',d=1,**kw):
        self.s.on(who,move,at,d,**self._args(who,kw))
    def seat(self,who,seat,move='sofa',**kw):
        self.s.seat(who,move,seat,**self._args(who,kw))
    def walk(self,who,start,end,**kw):
        return self.s.walk(who,start,end,**self._args(who,kw))
    def put(self,y,fn,layer=0):self.s.put(y,fn,layer)
    def actor(self,who,y,fn):
        def paint(c):self.s.rigs[who]=fn(c)
        self.put(y,paint)
    def pose(self,who,d=1,emo='neutral',move='idle'):
        a=cast.clothes(who,self.id,self.s.stage)
        p=C.pose(who,self.t,d,emo,a['version'],move,a['state'])
        p.update(self.s._face(who,{})(p))
        return p
    def carry(self,who,kind,at='center',d=1,emo='neutral',**kw):
        x,y=self.s.xy(at)
        a=self.clothes(who,kw)
        p=C.pose(who,self.t,d,emo,a['version'],state=a['state'])
        p.update(self.s._face(who,{})(p))
        self.actor(who,y,lambda c:finish(c,T.carry(c,who,kind,x,y,self.t,d,self.s.scale(y),p=p,**kw),a,self.t))
    def crowd(self,mood='line',hide=()):self.opts.update(mood=mood,hide=hide)
    def beam(self,**kw):self.put(1450,S.beam(self.s.t,**dict({'period':3},**kw)))
    def lantern(self,x,y,r=420):
        self.put(1440,lambda c:halo(c,x,y,r,r,'ffc55c',.38+.04*sin(self.t*7)))
    def stairs(self,who,reverse=False,seconds=.36,path=None,**kw):
        path=list(path or [(182+i*51,555+i*41) for i in range(9)]+[(656,942)])
        if reverse:path.reverse()
        t=min(self.t/seconds,len(path)-1)
        i=min(int(t),len(path)-2)
        x,y=path[i];X,Y=path[i+1];u=t-i
        scale=self.s.scale(942)
        def draw(c):
            # Support foot stays planted while the other clears the riser.
            h=K.height(who,scale)
            bx=x+(X-x)*ramp(u);by=y+(Y-y)*ramp(u)+16*sin(pi*u)
            old=path[max(0,i-1)]
            swing=(old[0]+(X-old[0])*ramp(u),old[1]+(Y-old[1])*ramp(u)-56*sin(pi*u))
            ankles={k:((a-bx)/h,(b-by)/h-.0385) for k,(a,b) in zip('lr' if i%2 else 'rl',[(x,y),swing])}
            p=M.pose('walk',t*.4,1 if X>x else -1,who)
            p.update(ankles=ankles,no_shadow=True,root_y=.035)
            p.update(self.s._face(who,args['over'])(p))
            return K.draw(c,who,bx,by,p,self.t,scale)
        args=self._args(who,kw)
        def paint(c):
            r=draw(c);args['after'](c,r);return r
        self.actor(who,960,paint)

INSERT=(1200,675,1.7)
def insert(f,paint):
    def draw(c):
        c.save();c.translate(1200,675)
        paint(c,f.t)
        c.restore()
    f.put(2000,draw)

def hand(f,kind='oil',**opts):
    insert(f,lambda c,t:T.hold_hand(c,0,15,kind,6,**opts))

def letter(f,name='ELSIE',opened=0):
    def draw(c,t):
        grad(c,-850,-480,1700,960,'965638','d29764')
        for j in range(-4,5):line(c,[(-850,132*j),(850,132*j+33)],'61382f',6,.4)
        T.prop(c,'letter',0,0,7,-.09,name=name,open=opened)
    insert(f,draw)

def examples():
    from types import ModuleType
    from filmkit import film,core
    import sys
    film.load(ROOT)
    from filmkit import chapters
    demo=ModuleType('kit_examples')
    exec((ROOT/'KIT.md').read_text().split('```python')[1].split('```')[0],vars(demo))
    chapters.CH.insert(0,demo)
    data={l['id']:l for l in json.loads((ROOT/'out/global.json').read_text())['lines']}
    qa='--check' in sys.argv
    names=[v for v in sys.argv[1:] if v!='--check']
    findings=total=0
    if qa:
        import motionqa as mq,motionqa_cfg as cfg
        mq.install(cfg)
    for lid,beats,*_ in demo.CUTS:
        for key,cam,size,name,dlg in beats:
            if names and name not in names:continue
            if not qa:print(name,flush=True)
            l=data[lid]
            start=round(l['t0']*30)
            sh=core.Shot(lid+'_01',l,start,max(start+30,round(l['t1']*30)),key,cam,size,name,0,dlg)
            for p in getattr(demo,'samples',{}).get(name,[.52]):
                sample=start+int(p*(sh.stop-start))
                if qa:
                    records=[]
                    for i in range(max(start,sample-3),min(sh.stop,sample+4)):
                        mq.begin(i,sh)
                        core.render_frame(i,sh,qa_preview=True)
                        records.append(mq.end())
                    hits=mq.analyse(records,[sh],cfg,stride=1)
                    total+=len(records)
                    if hits:print(name,p,hits[-1],{h['check'] for h in hits},flush=True)
                    findings+=len(hits)
                    continue
                im=core.render_frame(sample,sh)
                suffix='' if p==.52 else '_%02d'%round(100*p)
                im.resize((960,540)).save(ROOT/f'assets/kit_{name}{suffix}.jpg',quality=93)
            core.background.cache_clear()
            SL.S.clear_cache()
    if qa:
        print(total,'preview frames,',findings,'findings')
        if findings:raise SystemExit(1)

# Last word of each count, in recorded order. Repeated words consume one cue each.
COUNTS={'c01_w1':[('ten',210),('eleven',211),('twelve',212)],
        'c07_w1':[('ten',210),('eleven',211)],'c07_w2':[('eleven',211)],
        'c08_n7':[('click',41),('click',42),('click',43)],
        'c12_w1':[('one',1)],'c12_w2':[('ten',210),('eleven',211)],
        'c12_n13':[('again',0),('one',1)],'c12_n15':[('fifty',150),('eighty',180)],
        'c12_w3':[('twelve',212)],'c12_a3':[('thirteen',213)]}

@lru_cache(1)
def ticks():
    words=json.loads((ROOT/'out/words.json').read_text())
    out={}
    for row in json.loads((ROOT/'out/global.json').read_text())['lines']:
        lid=row['id']
        if lid not in COUNTS:continue
        seq=iter((t,w.lower().strip('.,?!')) for t,end,w in words if row['t0']-.001<=t<row['t1'])
        out[lid]=[(next(t for t,w in seq if w==word),n) for word,n in COUNTS[lid]]
    return out

def count_at(lid,t):
    seq=ticks().get(lid,())
    if not seq:return cast.state(lid)['clicker'],0
    n=211 if lid=='c12_n13' else seq[0][1]-1
    for ts,value in seq:
        if t>=ts:n=value
    return n,max(0,1-min(abs(t-ts) for ts,_ in seq)/.135)

def CLICK(f,state=None):
    n,p=count_at(f.id,f.s.t)
    if state is not None and state!=n:warnings.warn(f'{f.id} clicker={state}, timed count={n}')
    if n is None:raise ValueError('No clicker in this scene')
    def draw(c,t):
        if f.id!='c12_a3':return T.click_hand(c,0,0,n,p,8)
        T.place(c,0,0,8)
        T.palm(c,T.BEN,C.COAL);T.clicker(c,0,0,n,p);T.grip(c,T.BEN,-16,10)
        T.finger(c,[(26,3),(21,-15),(9,-25+4*p),(-7,-23+4*p)],11)
        c.restore()
    insert(f,draw)

def BOARD(f,state=None,wipe=0):
    value=f.data['board'] if state is None else state
    f.opts.update(wipe=1)
    if not isinstance(value,float) and value!='blank' and not (value==365 and f.id=='c04_n6'):gr_state(f.s.shot,board=value)
    f.put(102,lambda c:T.board(c,655,68,arthur='blank' if value is None else value,wipe=wipe))

def LAMP(f,state=None):
    if state is None and f.id=='c09_n5':
        state=f.s.t<next(t for t,_,w in f.s.shot.line['words'] if w.startswith("isn"))
    f.opts.update(lamp_on=f.data['lamp_on'] if state is None else state)

def LINE(f,state=None):
    f.crowd('line',() if state is None else state)

def GAP(f,state=None):
    # Translate by one complete mark. Every footprint is exactly 116 px apart.
    i=state if state is not None else (211 if f.data['ch']==7 else 2)
    def draw(c):
        c.save()
        if i==211:
            # Repaint the continuous hall floor before shifting the entire marks layer.
            P.floor(c,'day',925)
        c.translate(P.spot(2)[0]-P.spot(i)[0],0)
        if i==211:P.prints(c)
        P.crowd(c,'line',[i],f.t,f.data['state'],f.data['scarf'])
        c.restore()
    f.opts['mood']=None
    f.put(1130,draw)

def DOOR(f,state=None):
    p=f.p if state is None else state
    home=f.key=='gr_elsie'
    x=(1653 if home else 1200)-270-198*(1-ramp(p,0,.42))
    y=1012
    pose=f.pose('ARTHUR',1,'neutral','walk' if p<.42 else 'idle')
    hand=ramp(p,.52,.82)
    pose.update(face_yaw=.86,look=(.8,.15),arms_front=True,
                reach=dict(l=(-.092,-.33),r=(.125+.12*hand,-.34-.14*hand)))
    def draw(c):
        r=K.draw(c,'ARTHUR',x,y,pose,f.t,1.13)
        T.scarf_wear(c,r)
        if home:T.suitcase(c,*r['hands']['l'],s=1.6)
        return r
    f.actor('ARTHUR',y,draw)

def TOAST(f,state=None):
    f.opts.update(toast=None,jam=False)
    def table(c,t):
        grad(c,-760,-440,1520,880,'bb7542','e2a86b')
        for i in range(-3,4):line(c,[(-760,i*150),(760,i*150-55)],'8d5738',6,.45)
        T.butter_hand(c,0,-42,f.p if state is None else state,4.35)
    insert(f,table)

def CUPS(f,state=None):
    both=f.data['ch']==13 if state is None else state
    f.opts.update(visible=(False,not both))
    def tea(who,d,u):
        # Keep the saucer at its baked mark. The handle follows the solved wrist.
        x0=1043 if d==1 else 1338
        lift=ramp(u,.06,.4)-ramp(u,.63,.97)
        pos=A.on_seat(SL,f.s.stage,who.lower(),who,d)
        k=pos['scale']
        x,y=M.seated_at('table',who,*pos['seat'],d,k)
        h=K.height(who,k)
        hand=M.lead(d)[0]
        target=(x0-d*(47-14*lift),877-84*lift)
        def reach(p):
            return dict(motion_yaw=.12*d,face_yaw=.68*d,arms_front=True,reach={**p['reach'],hand:((target[0]-x)/h,(target[1]-y)/h)})
        f.seat(who,who.lower(),'table',d=d,emo='soft smile' if both else 'holding',over=reach)
        def cup(c):
            a,b=f.s.rigs[who]['hands'][hand]
            oval(c,x0,909,75,11,'fff0c9',4)
            c.save();c.translate(a,b);c.scale(-d,1);c.rotate(.17*lift)
            oval(c,-3,0,24,20,'fff6d8',5)
            oval(c,-1,0,13,10,'af7247',3)
            box(c,-91,-29,88,60,'fffee7',19,5)
            oval(c,-47,-25,43,9,'995239',4)
            line(c,[(-86,8),(-8,8)],'588c7a',7)
            C.oval(c,5,0,12,14,K.CAST[who]['skin'],'754e3e',2)
            for j in range(2):
                line(c,[(-59+j*26+8*sin(f.t*3+i*.44+j),-43-6*i) for i in range(14)],'fffbe8',5,.51)
            c.restore()
        f.put(1142,cup)
    tea('ELSIE',1,f.p)
    if both:tea('ARTHUR',-1,max(0,f.p-.16))

def boat(f,kind='row',crew=('FINCH',),**ride):
    def rider(who,row):
        def paint(c,x,y,t,k):
            a=cast.clothes(who,f.id,f.s.stage)
            p=C.wardrobe(who,a['version'],a['state'])
            r=M.draw(c,'row' if row else 'sit',who,x,y+110*k,t,1,k,seat=(x,y),over=p)
            finish(c,r,a,t)
            if row:
                def shaft(ctx):
                    opts=f.opts
                    sw={k:opts.get(k,v) for k,v in dict(height=16,phase=0,wind=1).items()}
                    X,Y,a=S.afloat(opts.get('x',1200),opts.get('y',982),t,sw,180*ride.get('scale',1))
                    ctx.save();ctx.translate(X,Y);ctx.rotate(a)
                    z=ride.get('scale',1)
                    ctx.scale(z*ride.get('d',1),z);M.oar_prop(ctx,r,who,1);ctx.restore()
                oars.append(shaft)
        return paint
    oars=[]
    if kind=="row":f.put(820,lambda c:[fn(c) for fn in oars])
    crew=[rider(w,kind=='row' and i==0) if isinstance(w,str) else w for i,w in enumerate(crew)]
    if "fog" in f.s.stage:f.opts.setdefault("fog",.19)
    f.opts.update(boat=kind,ride=dict(crew=crew,**ride))

def SWAN(f,state=None,**ride):
    if state is None:state=('BEN' if f.data['ch']==12 else None,'OMAR')
    boat(f,'swan',state,**ride)

def BARS(f,state=None,jar=True):
    bend=.33+.67*ramp(f.p) if state is None else state
    f.opts.update(open=bend,bar_z=700)
    x,y,k=P.windows[SL.parse(f.s.stage)[2]]
    x+=400*k;y+=250*k
    h=755*k
    floor=y+h*.675
    span=(80+160*bend)*k
    p=f.pose('BEN')
    p.update(motion_yaw=0,face_yaw=.08,look=(.18,.29),no_shadow=True,
             reach={lab:(d*span/h,-.675) for lab,d in zip('lr',(-1,1))})
    def draw(c):
        r=K.draw(c,'BEN',x,floor,p,f.t,h/430)
        if jar:
            T.prop(c,'jam',x+51*k,y+137*k,2.45*k,-.15)
            poly(c,[(x-76*k,y+153*k),(x+77*k,y+153*k),(x+75*k,y+206*k),(x-75*k,y+206*k)],'266acd',5)
            line(c,[(x-76*k,y+153*k),(x+77*k,y+153*k)],'174582',7*k)
        return r
    f.actor('BEN',600,draw)
    def hands(c):
        for d in (-1,1):
            c.save();c.translate(x+d*span,y);c.scale(d*k*2.35,k*2.35)
            C.oval(c,-6,5,14,15,T.BEN,'663d38',1)
            for j in range(3):T.finger(c,[(-10,1+j*6),(2,j*6),(10,j*6-1)],6)
            T.finger(c,[(-13,9),(-11,-4),(-5,-15),(1,-19)],11)
            c.restore()
    f.put(710,hands)

VIEWS=dict(BARS=(1200,632,1.02),LAMP=(1200,675,.84),CLICK=INSERT,LINE=(1200,675,.805),
           GAP=(2186,1095,5.8),BOARD=(1195,348,1.63),SWAN=(1200,704,1.35),
           DOOR=(1090,737,1.39),TOAST=INSERT,CUPS=(1200,762,1.62))
def reprise(key,action,picture,dlg=False):
    name=picture if isinstance(picture,str) else picture.__name__
    view=VIEWS[name]
    if name=='DOOR' and key.startswith('gr_elsie'):view=(1543,*view[1:])
    RHYMES[action]=name
    return cut(key,action,view,'close' if name in ('CLICK','BARS','TOAST') else 'medium',dlg,push=True)

def climb(f,p=None,*,out=False,jar=True):
    """p runs from ledge to cell. Reverse the same path for an escape."""
    u=f.p if p is None else p
    if out:u=1-u
    v=SL.parse(f.s.stage)[2]
    outside=v=='outside'
    x0,y0,k=P.windows[v]
    cx=x0+400*k
    # The shelf is below the opening. The cell table is the first indoor step.
    low=(1100-y0)/k if outside else (756-y0)/k
    phase=u if outside else 1-u
    rise=ramp(phase,.04,.49)
    floor=low+(500-low)*rise
    h=513
    bend=.32+.39*ramp(phase,.08,.48)
    f.opts.update(open=bend,bar_z=700)
    # Hands follow the precise sine-squared profile of the prison grille.
    grip_y=465-189*rise
    span=80+160*bend*sin(pi*grip_y/500)**2
    release=ramp(.26-phase,0,.18)
    step=ramp(phase,.24,.54)
    tuck=ramp(phase,.4,.67)
    p=f.pose('BEN')
    away=ramp(phase,.56,1)
    floor+=away*518
    release=max(release,ramp(phase,.56,.66))
    p.update(no_shadow=True,_mq_air=True,motion_yaw=0,face_yaw=-.53 if outside else .36,
             root_y=.076,look=(.13,.48),lean=.024,arms_front=True,
             ankles=dict(l=(-.077,-.0385-.08*tuck),r=(.082,-.0385-min(.305,(floor-500)/h*step+.17*sin(pi*step)))),
             reach={a:(d*((1-release)*span/h+.13*release),(grip_y-floor)/h*(1-release)-.34*release)
                    for a,d in zip('lr',(-1,1))})
    def draw(c):
        c.save()
        if phase>.55:
            edge=500
            c.rectangle(0,0,2400,y0+edge*k);c.clip()
        r=K.draw(c,'BEN',cx,y0+floor*k,p,f.t,h*k/430)
        if jar:
            y=y0+(floor-174)*k
            T.prop(c,'jam',cx+34*k,y,1.8*k,-.12)
            poly(c,[(cx-49*k,y+14*k),(cx+58*k,y+14*k),(cx+49*k,y+49*k),(cx-50*k,y+49*k)],'2776ca',4)
        c.restore()
        return r
    f.actor('BEN',710 if phase<.55 else 610,draw)
    def hands(c):
        if release:return
        for d in (-1,1):
            c.save();c.translate(cx+d*k*span,y0+k*grip_y);c.scale(d*k,k)
            C.oval(c,0,0,21,20,T.BEN,'714535',2)
            for i in (-1,0,1):T.finger(c,[(-4,i*9),(9,i*9),(16,i*9+1)],8)
            T.finger(c,[(-13,8),(-11,-9),(0,-17)],12)
            c.restore()
    f.put(730,hands)

def _edge(c,x):
    P.masonry(c,x,0,2400-x,1015,'storm',114)
    for y in range(0,1000,114):
        line(c,[(x+3,y+4),(x+3,y+108)],'afc9cb',7)
        line(c,[(x+6,y+3),(x+83,y+3)],'afc9cb',4,.45)
    line(c,[(x,0),(x,1016)],P.ink,5)

def push_wall(f,p=None,fall=None,view='side',emo='holding'):
    u=f.p if p is None else p
    if fall is not None:f.opts['fall']=fall
    amount=ramp(u,.1,.8)
    if view in ('back','behind'):
        f.actor('BEN',1010,lambda c:brace(c,'BEN',1200,1010,1.16,f.t,amount,36*amount,state=f.data['state']))
        return
    edge=1328
    f.put(901,lambda c:_edge(c,edge))
    f.actor('BEN',1002,lambda c:brace(c,'BEN',edge,1002,1.17,f.t,amount,58*amount,view='side',state=f.data['state'],emo=emo))

def brace(c,who,x,y,k,t,amount=1,slip=0,mom=False,view='back',state='muddy',emo='holding'):
    h=K.height(who,k)
    p=C.pose(who,t,1,emo,'gown' if mom else None,state=state)
    side=view=='side'
    p.update(root_y=.067+.015*amount,look=(.64,-.32))
    if side:
        x-=.595*h
        p.update(motion_yaw=1.24,face_yaw=1.06,lean=.54+.08*amount,
                 ankles=dict(l=(-.22-slip/h,-.0385),r=(.025-slip/h,-.0385)),
                 reach=dict(l=(.575,-.57),r=(.575,-.455)))
        for dx in (-.22,.025):
            line(c,[(x+h*dx-slip,y),(x+h*dx,y)],'ac9674',5,.82)
    else:
        p.update(lean=.026*sin(t*3),ankles=dict(l=(-.14-slip/h,-.0385),r=(.16,-.0385)),
                 reach=dict(l=(-.225,-.72),r=(.225,-.735)))
    spec=K.spec(who,p["_outfit"])
    spec["_ch"].hair=spec["hair"]
    r=K.draw(c,who,x,y,p,t,k,view='front' if side else 'back')
    skin=K.CAST[who]['skin']
    for lab,(a,b) in r['hands'].items():
        sign=1 if lab=='l' else -1
        if not side:
            C.oval(c,a,b-.012*h,.026*h,.03*h,skin,'78453b',max(.5,.004*h))
        for j in range(4):
            dx=h*(.014-j*.007 if side else (j-1.5)*.012)
            T.finger(c,[(a+dx,b-.01*h),(a+dx*(1 if side else 1.3),b-h*(.068-.006*abs(j-1)))],h*.011,skin)
        if not side:
            T.finger(c,[(a,b),(a+sign*h*.033,b-.028*h)],h*.014,skin)
    drops(c,r,t)
    return r

# Preserve the same close faces, then choose distinct silhouettes in the distance.
_NEAR=['BEN','MOM','TINA','BORIS',*C.CROWD[:15]]
_HAIR={K.CAST[n]['hair'] for n in _NEAR+['FINCH','ARTHUR']}
_WALL=_NEAR+[n for n in C.CROWD if K.CAST[n]['hair'] not in _HAIR]

def backs(f,p=None,many=False,mom=False,view='back'):
    u=f.p if p is None else p
    amount=ramp(u,.08,.64)
    if view=='side' and many:
        def ranks(c):
            S.pavement(c,580)
            def joint(x,j):
                return x,1080+(x-1390)*.105-j*(60+x*.052)
            poly(c,[(0,-10),(2400,-10),joint(2400,0),joint(0,0)],'496273',6)
            for j in range(13):
                line(c,[joint(0,j),joint(2400,j)],P.ink,6)
                for x in range(110*(j%2),2400,220):
                    line(c,[joint(x,j),joint(x,j+1)],P.ink,5)
            line(c,[(1480,0),joint(1480,0)],P.ink,8)
            line(c,[(1486,0),joint(1486,0)],"9ebabc",4)
            for i in reversed(range(9)):
                k=1.08-.089*i
                x=1480-i*150
                c.save();c.translate(x,joint(x,0)[1]+38*k)
                brace(c,_WALL[i],0,0,k,f.t,amount,45*amount,i==1,"side")
                c.restore()
        f.opts.update(pusher=lambda *args:None)
        f.put(830,ranks)
        return
    if view=='side':
        f.put(901,lambda c:_edge(c,1380))
        f.actor('BEN',1010,lambda c:brace(c,'BEN',1380,1010,1.16,f.t,amount,48*amount,view='side'))
        return
    if many:
        def row(c,i,k,t):
            who=_WALL[i]
            brace(c,who,0,0,k,t,amount+.13*sin(i+t*3),mom=who=='MOM')
        f.opts.update(pusher=row)
        return
    f.opts.update(slide=16*amount)
    f.actor('BEN',1020,lambda c:brace(c,'BEN',1050,1020,1.16,f.t,amount,48*amount))
    if mom:
        f.actor('MOM',1027,lambda c:brace(c,'MOM',1350,1027,1.18,f.t,amount,mom=True))

def slipper(f,p=None):
    u=f.p if p is None else p
    skid=112*ramp(u,0,.64)
    land=ramp(u,.22,.57)
    def feet(c,t):
        grad(c,-780,-450,1560,900,'444c55','85766b')
        line(c,[(-135,-440),(192,440)],'c6b797',20)
        for i in range(20):
            oval(c,(i*319)%1400-700,(i*71)%460-180,27+i*4,8,'88a4ae',0,.36)
        x=-259+skid
        def foot(x,y,flip,slipper):
            c.save();c.translate(x,y);c.scale(flip,1)
            box(c,-80,-590,157,570,'b6928d' if slipper else '46434a',15,9)
            if not slipper:
                for i in range(5):rect(c,-74+i*32,-560,15,501,'d6c7a5')
                box(c,-95,-131,186,83,'685643',9,7)
            box(c,-96,-74,209,102,'aa7455' if slipper else 'ece4d7',38,8)
            box(c,-108,-36,321,111,'f0d6bb' if slipper else 'b7b6b3',39,9)
            box(c,-111,44,329,42,'7d5247' if slipper else '746151',12,7)
            if slipper:
                for i in range(6):oval(c,64+i*21,-34-13*sin(i*.6),24,23,'fff0d0',3)
                line(c,[(89,6),(123,26),(160,4)],'bf8280',8)
            else:
                for i in range(3):line(c,[(37+24*i,-36),(57+24*i,-7)],'fffcec',10)
                for i in range(8):oval(c,-71+i*36,35+11*sin(i*4),13,12,'79634a',0)
            c.restore()
        foot(x,55,1,False)
        foot(287+102*(1-land),55-206*(1-land),-1,True)
        for i in range(9):
            a=ramp(u,.48,.88)
            oval(c,61+(i-4)*a*47,133-55*sin(pi*a)*(i%3+1),7,6,'87654b',0,1-a)
    insert(f,feet)

def scarf_turns(f,p=None):
    u=min(1,f.t/max(.15,f.s.length-1.5)) if p is None else p
    count=12*u**1.65
    x,y=1200,1140
    pose=f.pose('ARTHUR',1,'holding')
    phase=count%1
    pose.update(motion_yaw=.03,face_yaw=.03,look=(0,-.2),
                reach=dict(l=(-.24,-.49),r=(.23*cos(phase*pi),-.56-.09*sin(pi*phase))))
    def draw(c):
        r=K.draw(c,'ARTHUR',x,y,pose,f.t,1.22)
        a,b,h=r['head']
        T.place(c,a,b,h/65)
        for i in range(12):
            frac=min(1,count-i)
            if frac<=0:break
            w=74+4*min(i,7)
            Y=73+min(i,6)*21 if i<7 else 70-(i-6)*9
            T.scarf_line(c,-w,Y,-w+2*w*frac,Y+4*sin(i),10,0,.8)
        c.restore()
        return r
    f.actor('ARTHUR',y,draw)
    for xbed in (439,1961):
        f.put(906,lambda c,x=xbed:T.scarf_pile(c,x,898,.54+.46*u,1.53))

def unhinge(f,p=None,index=2):
    u=f.p if p is None else p
    lift=ramp(u,.04,.33)
    travel=ramp(u,.33,1)
    base=220+index*390
    x=base+512*travel
    y=931-89*lift+6*sin(8*pi*travel)
    f.opts['removed']=sorted(set(f.opts.get('removed',()))|{index})
    def panel(c):
        for Y in (444,803):
            box(c,base-161,Y,31,59,P.gold,5,4)
            box(c,base-152,Y-47,14,49,P.light,2,3)
        P.door(c,x-138,y-617,276,617)
        for Y in (444,803):box(c,x-158,Y-39+y-931,32,37,P.light,6,4)
    f.put(932,panel)
    bx=x-153;by=1020-45*lift
    pose=f.pose('BEN',1,'holding','walk' if 0<travel<1 else 'idle')
    pose.update(motion_yaw=.87,face_yaw=.84,arms_front=True,
                reach=dict(l=((x-80-bx)/460,(y-182-by)/460),r=((x-38-bx)/460,(y-125-by)/460)))
    def carry(c):
        r=K.draw(c,'BEN',bx,by,pose,f.t,460/430)
        for side,(a,b) in r['hands'].items():
            # The inset cross-grips travel with the panel and stay inside its edge.
            box(c,a-19,b-25,45,50,P.ink,6,3)
            box(c,a-6,b-27,13,54,P.light,4,2)
            C.oval(c,a-12,b,13,17,T.BEN,'70412b',2)
            for j in range(3):
                T.finger(c,[(a-14,b-8+j*8),(a+3,b-9+j*8),(a+9,b-7+j*8)],7)
        return r
    f.actor('BEN',by,carry)

def finch_run(f,p=None):
    u=f.p if p is None else p
    t=f.opts.get('t',f.s.t)
    sw=dict(height=14,wind=1,phase=0)
    dip=32*sin(pi*ramp(u,.68,.86))
    f.opts.update(piano=True,x=1170,y=1030+dip,**sw)
    X,Y,tilt=S.afloat(1170,1030+dip,t,sw)
    def lid(dx):
        return X+dx*cos(tilt-.07)+312*sin(tilt-.07),Y+dx*sin(tilt-.07)-312*cos(tilt-.07)
    path=[(0,105,915,0),(.12,248,915,0),(.33,414,536,92),(.44,594,536,0),
          (.72,*lid(-154),177),(.88,*lid(146),0),(1,1580,532,66)]
    for (a,x,y,_),(b,X,Y,h) in zip(path,path[1:]):
        if u<=b:break
    v=(u-a)/(b-a)
    x+=v*(X-x);y+=v*(Y-y)-4*h*v*(1-v)
    def run(c):
        p=f.pose('FINCH',1,'worried','run')
        p.update(no_shadow=True)
        if h:p.update(_mq_air=True,ankles=dict(l=(-.19,-.18*sin(pi*v)-.0385),r=(.14,-.0385)),root_y=.035)
        else:
            angle=tilt-.07 if a==.72 else 0
            p.update(ankles={side:(dx,-.0385+dx*sin(angle)-lift) for side,dx,lift in
                     [('l',-.105,.08*max(0,sin(4*pi*v))),('r',.105,.08*max(0,-sin(4*pi*v)))]})
        r=K.draw(c,'FINCH',x,y,p,f.t,.86)
        H=r['h']
        T.scarf_line(c,-20,928,x-20,y-.41*H,54,0,.48)
        T.scarf_line(c,x-.135*H,y-.41*H,x+.12*H,y-.41*H,7,0,.52)
        drops(c,r,t)
        return r
    f.actor('FINCH',990,run)

def race(f,p=None):
    u=f.p if p is None else p
    t=f.opts.get('t',f.s.t)
    fly=ramp(u,.55,.79)-ramp(u,.79,.96)
    lift=125*fly
    x=1220+124*fly+100*ramp(u,.84,1)
    y=983
    sw=dict(height=16,wind=1,phase=0)
    f.opts.update(x=x,y=y,**sw)
    def ben(c,sx,sy,now,k):
        jump=ramp(u,.18,.36)
        land=ramp(u,.79,.96)
        stretch=jump-land
        if stretch<=0:
            return M.draw(c,'sit','BEN',t=now,d=1,scale=k,seat=(sx,sy),
                          over=f.pose('BEN',move='sit'))
        h=K.height('BEN',k)
        seated=M.sit(now,1,'BEN')
        kick=sin(15*now)*stretch
        angle=stretch*(pi*.5-.13*fly)
        hx=sx+.07*h
        hy=sy-.035*h
        px=hx+(-646-hx)*stretch
        py=hy+(-76-hy)*stretch-316*sin(pi*jump)-321*sin(pi*land)
        c.save();c.translate(px,py);c.rotate(angle)
        p=f.pose('BEN',1,'holding')
        def blend(a,b):return a+(b-a)*stretch
        hip=blend(M.seat_top('BEN')+.035,M.legs('BEN')['hip'])
        p.update(no_shadow=True,_mq_air=True,motion_yaw=1.04,face_yaw=.87,face_roll=-angle*.94,
                 head_x=-.095*stretch,root_y=M.legs('BEN')['hip']-hip,lean=.03*(1-stretch),
                 look=(.88,0),arms_back=True,ankles={},reach={})
        for lab,d in [('l',-1),('r',1)]:
            ax,ay=seated['ankles'][lab]
            p['ankles'][lab]=(blend(ax,d*.045)+d*.11*kick,blend(ay,-.045-.03*d*kick))
            rx,ry=seated['reach'][lab]
            # Two points along the raked stern, expressed in the swimmer's axes.
            p['reach'][lab]=(blend(rx,(8+d*27+41*fly)/h),blend(ry,-hip-(311+d*19-5*fly)/h))
        r=K.draw(c,'BEN',0,hip*h,p,now,k)
        if stretch>.88:
            for a,b in r["hands"].values():
                C.oval(c,a,b,11,11,T.BEN,"78453b",2)
            drops(c,r,now)
        c.restore()
    SWAN(f,(ben,'OMAR'),rate=16,pedals=u<.105,lift=lift,wake=1.2-fly)
    _,v,a=S.afloat(x,y,t,sw,180)
    def loose(c):
        if not .105<=u<.29:return
        z=(u-.105)/.185
        c.save();c.translate(x,v);c.rotate(a)
        for d in (-1,1):
            c.save();c.translate(127-415*z+d*(51*cos(16*t)+92*z),-95+d*51*sin(16*t)-156*z+422*z*z)
            c.rotate(12*d*z)
            box(c,-25,-10,50,20,'efad3c',4,4)
            c.restore()
        c.restore()
    f.put(840,loose)
    def swimmer(c):
        if .33<u<.66:
            S.spray(c,x-780,v,t,2,.75*(1-fly))
        if u>.91:
            for j in range(4):S.spray(c,x+190*j-270,v,t,j,1.3*sin(pi*(u-.91)/.09))
    if u>=.18:f.put(845,swimmer)

if __name__=='__main__':examples()
