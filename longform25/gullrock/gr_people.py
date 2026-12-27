"""Gullrock wardrobe and character drawing extensions. Import in every worker."""
import math
import cairo
from filmkit.lib import K, M, A, SL, FX, OB
import ifnlib as I

L,P=K._line,K._poly
def oval(c,x,y,w,h,col,edge=None,lw=.025,a=1):
    I.ell(c,x,y,w,h)
    K._rgb(c,col,a)
    c.fill_preserve()
    if edge:
        K._rgb(c,edge)
        c.set_line_width(lw)
        c.stroke()
    c.new_path()

def body(name,h,**kw):
    s=K.CAST[name]
    s['body']=dict(s['body'],height=h,**kw)
    K.HEIGHT[name]=K.M(h)
    K._spec.cache_clear()

INK='383137'
CREAM='efe3c7'
COAL='47464a'
PEOPLE=[]
wide=dict(shoulder_w=.306,hip_w=.296,belly=.54,arm_thick=.095,leg_thick=.089)
thin=dict(shoulder_w=.19,hip_w=.165,belly=.02,arm_thick=.052,leg_thick=.049)

def person(name,h,skin,hair,hc,top=COAL,kind='sweater',base='X18:adult:m',build=None,**kw):
    if name not in ('BEN','OMAR','ROSIE','MOM'):
        K.add(name,base)
    s=K.CAST[name]
    s.update(costume=kind,skin=skin,hair=hair,hair_col=hc,top=top,glasses=False,
             hat=None,skirt=None,scarf=None,pack=None,pants='474147',shoes='463535',
             sleeve=None,iris='694535',brow_col='573934')
    s.update(kw)
    body(name,h,**(build or {}))
    PEOPLE.append(name)

woman='X24:adult:f'
person('BEN',1.71,'f2c9a4','ben','49291e','2879dc','hoodie',pants='716f69',shoes='f7f4ef',iris='3b7ad8')
person('ARTHUR',1.64,'f5cbaa','sidep','fff9ef',base='X45:elder:m',build=thin)
person('WARDEN',1.88,'a66a48','pixie','d6d3cc','203b32','coat',woman,dict(thin,posture=0),pants='27352e')
person('TINA',2.06,'d79a70','knot','241c23',base=woman,build=dict(wide,shoulder_w=.354),sleeve='d79a70')
person('FINCH',1.50,'ffcea5','curlytop','d96524',build=thin,hat='cap',hat_col='816044')
person('BORIS',1.91,'915433','teacher+beard','211b20',build=dict(wide,neck=0),glasses=True)
person('BOY',1.12,'995a38','afro','271920','9dcc8b','pyjama','X9:kid:m',pants='78a772')
person('ELSIE',1.49,'ffd3b4','granny','fffaf2','498250','cardigan','X34:elder:f',glasses=True)
person('ROSIE',1.53,'f1c7a3','puffs','593024','ee7fb0','hoodie')
person('OMAR',1.68,'a8714c','omar','231a17','3f9a55','hoodie',glasses=True)
person('MOM',1.66,'f3bf98','wavybob','633827','328577','cardigan')
person('JUDGE',1.7,'daa078','teacher','fff9ed','322933','coat','X45:elder:m',wide)
person('BAKER',1.73,'bc8058','crew','372029','c89e57','apron')
GUARDS=['GUARD1','GUARD2','GUARD3','GUARD4']
for name,h,skin,hair,shape in zip(GUARDS,[1.62,1.94,1.76,1.67],['f5bc8e','905639','c78656','fbd4ac'],['crew','flattop','sidep','pony'],[wide,thin,None,None]):
    person(name,h,skin,hair,'432920','ad7935','jacket',woman if name=='GUARD4' else 'X18:adult:m',shape,hat='cap',hat_col='856029',pants='62503b')
TRAM=[]
CROWD=[]
for i in range(211):
    tram=i>=207
    name=f'TRAM{i-206}' if tram else f'GR{i+1:03}'
    K.add(name,f'X{107+i}:'+('elder' if i%7==2 else 'adult')+':'+('f' if i%3==1 else 'm'))
    s=K.CAST[name]
    s.update(costume='sweater',top=['bd8632','695571','388263','94775a'][i-207] if tram else COAL,
             pants='4d4743',hat=None,sleeve=None,skirt=None,pack=None,glasses=i%5==1)
    body(name,1.53+((i*23+11)%41)/100)
    (TRAM if tram else CROWD).append(name)
PEOPLE.extend(TRAM)
LINE=['ARTHUR','TINA','FINCH','BORIS']+CROWD+['BEN']
STRIPES=set(LINE[:-1])
VERSIONS={
 ('WARDEN','gown'):dict(costume='coat',top='8e8888',shoes='b9aaa2'),
 ('MOM','gown'):dict(costume='coat',top='b693b8',shoes='ffe7cd'),
 ('ELSIE','coat'):dict(costume='coat',top='d82832'),
 ('ROSIE','coat'):dict(costume='coat',top='ed79aa',pants='ffbfce'),
 ('OMAR','rain'):dict(costume='windbreaker',top='c1ce34'),
 ('JUDGE','gown'):dict(costume='coat',pants='cdb9aa',shoes='af8157')}
def wardrobe(who,version=None,state='dry'):
    o=VERSIONS.get((who,version),{}).copy()
    s=K.CAST[who]
    if state in ('wet','muddy'):
        for k in ('top','pants','shoes','hair_col'):
            col=o.get(k,s.get(k,'484144'))
            o[k]=''.join('%02x'%int(int(col[i:i+2],16)*.75) for i in (0,2,4))
        if state=='muddy':o['shoes']='775036'
    elif state=='morning':o['shoes']='aebbb8'
    return dict(_outfit=o,_state=state,_version=version)

FACES=('neutral','laugh','worried','holding','soft smile','cry')
K.EMOS.update((*FACES,'holding tears back','crying'))
def face(emo,t=0):
    return dict(emo={'holding tears back':'holding','crying':'cry','soft smile':'smile'}.get(emo,emo))
def pose(who,t=0,d=1,emo='neutral',version=None,move='idle',state='dry'):
    p=M.pose(move,t,d,who)
    p.update(face(emo),**wardrobe(who,version,state))
    if who=='FINCH':p['look']=(.78*d,0)
    return p

if not hasattr(K,'_gr_base'):
    K._gr_base=K._emo_info,K._anime_face,K._head_wear,K._garment,K._leg_shape,K._render
_info,_face,_hat,_shirt,_leg,_render=K._gr_base

def info(p):
    emo,fx,e=_info(p)
    if emo in ('holding','holding tears back','worried'):
        e.update(lid=.23 if emo!='worried' else .05,brow_up=.06,slant=-.17,brow_tilt=-.15)
        emo='sad'
    if p.get('_who')=='ARTHUR':e.update(ry=.82)
    if p.get('_who')=='WARDEN' and emo=='neutral':e.update(lid=.21,brow_tilt=.04)
    return emo,fx,e

def anime(c,p,t):
    who=p['_who']
    mood=p.get('emo','neutral')
    f=K._theta(p)/.93
    mx=.85*math.sin(f*1.11)
    special=abs(f)<=.94 and p.get('mouth',0)<=.05 and mood in ('holding','cry','laugh')
    c.save()
    if special:
        # Exclude the standard mouth while retaining eye geometry and QA hooks.
        c.rectangle(-2,-2,4,4)
        c.rectangle(mx-.23,.305,.46,.4)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.clip()
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
    _face(c,p,t)
    c.restore()
    if abs(f)>.94:return
    if who in PEOPLE or p.get("_weep"):
        for side,ex,ey,rx,ry,tilt in I.eye_geom(p)[1]:
            if mood in ('holding','holding tears back','cry','sob'):
                if mood=='cry':
                    L(c,[(ex,ey+ry*.7),(ex+side*.025,ey+ry*1.55),(ex+side*.019,ey+ry*2.42)],"9de5ff",.058,.86)
                y=ey+ry*(.6 if mood=='sob' else .92)
                oval(c,ex+side*.045,y,.105,.035,'a6e7ff',a=.85)
                oval(c,ex+side*.08,y-.012,.04,.016,'ffffff')
    c.save()
    c.translate(mx,.47)
    c.rotate(-.12*f)
    c.scale(1-.32*abs(f),1)
    if special:
        if mood in ('laugh','cry','sob'):
            laugh=mood=='laugh'
            w=.34 if laugh else .28 if mood=='sob' else .22
            h=.31 if laugh else (.24 if mood=='sob' else .14)+.034*math.sin(t*34)
            c.move_to(-w,0)
            u=.04 if laugh else -.16
            c.curve_to(-w*.45,u,w*.45,u,w,0)
            c.curve_to(.78*w,h,-.78*w,h,-w,0)
            K._rgb(c,'691c32');c.fill_preserve()
            K._rgb(c,'301927');c.set_line_width(.032);c.stroke_preserve()
            c.save();c.clip()
            oval(c,0,h*.76,w*.7,h*.35,'ef7886')
            if laugh:oval(c,0,0,w,.09,'fffefa')
            c.restore()
        elif mood.startswith('holding'):
            L(c,[(-.17,.04),(-.09,-.02),(0,.006),(.09,-.02),(.17,.04)],'49222a',.04)
    if who in ('ARTHUR','GUARD3'):
        for d in (-1,1):
            c.save();c.scale(d,1);c.rotate(.19)
            oval(c,.123,-.176,.154,.067,'fffaf1' if who=='ARTHUR' else '472620','76564a',.014)
            c.restore()
    if who=='FINCH':
        for d in (-1,1):
            for i in range(4):oval(c,d*(.34+.077*i),-.16+.05*(i%2),.024,.021,'af5128')
    c.restore()

def hats(c,p,layer):
    who=p['_who']
    c.save()
    if who=='FINCH':c.scale(1.17,1.1);c.translate(0,-.08);c.rotate(.12)
    _hat(c,p,layer)
    c.restore()
    if layer!='front':return
    if who=='ARTHUR':
        oval(c,0,-.79,1.13,.52,'8f8983',INK,.045)
        oval(c,.17*math.sin(K._theta(p)),-.48,1.08,.153,'686565',INK,.04)
        L(c,[(-.65,-1.17),(-.4,-1),(-.27,-.65)],'bdb7ab',.032)
    if who=='TINA':
        oval(c,-.97,-.59,.32,.16,'772e60',INK,.045)
        oval(c,-.98,-.77,.17,.32,'913c76',INK,.045)
        L(c,[(-.98,-.38),(-.61,-.61),(0,-.7),(.61,-.61),(.98,-.38)],'78305f',.29)
        for i in range(-3,4):oval(c,i*.26,-.7+.21*(i/3)**2,.05,.05,'f9ceac')
    if who=='JUDGE':
        for d in (-1,1):oval(c,.91*d,.12,.109,.365,'fff7eb','896c58',.021)
    if p.get('_state') in ('wet','muddy'):
        for x,y in [(-.73,-.27),(.8,.38),(-.55,.57)]:
            L(c,[(x,y),(x-.01,y+.12)],'c5f5fa',.037,.8)
            oval(c,x-.01,y+.13,.031,.05,'e0ffff',a=.84)

def garment(c,ch,p,b,f,w,v,top,bot):
    who=p['_who']
    if who=='FINCH':bot+=.064
    _shirt(c,ch,p,b,f,w,v,top,bot)
    c.save()
    mid=K._shirt_clip(c,b,f,w,v,top,bot)
    c.clip()
    if who in STRIPES:
        for j in range(7):L(c,[(-.4,top+.038+j*.074),(.4,top+.038+j*.074)],CREAM if p.get('_state','dry')=='dry' else 'c8bda4',.036)
        L(c,[(mid,top),(mid,bot)],INK,.007)
        if who=='ARTHUR':
            for d in [-1,1]:
                L(c,[(mid+.066*d,top),(mid+.041*d,bot)],'785133',.02)
                oval(c,mid+.05*d,bot-.075,.012,.014,'d9a74f',INK,.003)
    if p['_back']:c.restore();return
    c.translate(mid,top)
    if who=='BEN':
        I.rrect(c,-.046,.091,.092,.047,.007);K._rgb(c,'ffffff');c.fill()
        K._rgb(c,INK);c.select_font_face('DejaVu Sans',0,1);c.set_font_size(.034);c.move_to(-.036,.127);c.show_text('212')
    if who=='WARDEN' and p.get('_version')!='gown':
        for j in range(4):
            for d in (-1,1):oval(c,d*.029,.08+j*.052,.008,.008,'e7e9e6',INK,.002)
        L(c,[(.028,.135),(.051,.21),(.08,.226)],'d5dbd3',.004)
        oval(c,.071,.222,.022,.025,'b7c1be',INK,.004)
        L(c,[(.057,.216),(.085,.216)],INK,.011)
    if who in ('WARDEN','MOM') and p.get('_version')=='gown':
        L(c,[(-.26,.178),(.26,.178)],'665967',.033)
        for d in [-1,1]:L(c,[(0,.18),(.049*d,.25)],'766573',.024)
    if who=='BOY':
        oval(c,0,.13,.061,.043,'538346')
        L(c,[(.03,.13),(.056,.061),(.079,.06)],'538346',.033)
        oval(c,.071,.055,.006,.006,INK)
        P(c,[(-.04,.13),(-.09,.1),(-.048,.15)],'538346')
        for i in (-1,0,1):P(c,[(i*.024-.01,.096),(i*.024,.072),(i*.024+.01,.096)],'eabb39')
    if who=='FINCH':
        oval(c,-.042,.196,.028,.03,'ffcb54',INK,.004)
        L(c,[(-.042,.18),(-.042,.196),(-.03,.2)],INK,.004)
        P(c,[(-.08,.2),(-.007,.2),(-.01,.258),(-.071,.258)],COAL,INK)
    if who=='TINA':
        P(c,[(-.11,.077),(-.033,.07),(-.03,.154),(-.106,.16)],'fff8e3',INK)
        oval(c,-.07,.113,.03,.027,'e58b38')
        for x in [-.083,-.057]:oval(c,x,.112,.006,.004,INK)
    c.restore()

from contextvars import ContextVar
weather=ContextVar('gr_weather',default='dry')
def render(c,ch,x,y,h,p,t):
    token=weather.set(p.get('_state','dry'))
    try:return _render(c,ch,x,y,h,p,t)
    finally:weather.reset(token)

def leg(c,thick,ch,hip,kn,an,Hs,lw,side,sit=False,shade=0):
    _leg(c,thick,ch,hip,kn,an,Hs,lw,side,sit,shade)
    if ch.name=='BEN':
        for a,b in [(hip,kn),(kn,an)]:
            for i in range(3):
                L(c,[I._between(a,b,(i+u)/3) for u in (.16,.48)],'e5dbc2',thick*.97)
    if weather.get()!='dry':
        L(c,[I._between(kn,an,.73),an],'855332' if weather.get()=='muddy' else '273a42',thick,.59)
        for i in range(3):oval(c,.013*i-.016,-.016*(i+1),.005,.009,'ac8251' if weather.get()=='muddy' else 'dffaff',a=.85)

K._emo_info,K._anime_face,K._head_wear,K._garment,K._leg_shape,K._render=info,anime,hats,garment,leg,render
