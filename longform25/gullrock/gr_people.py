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
person('ARTHUR',1.64,'f5cbaa','sidep','fff9ef',base='X45:elder:m',build=thin,brow_col='fff9ef')
person('WARDEN',1.88,'a66a48','pixie','d6d3cc','203b32','coat',woman,dict(thin,posture=0),pants='27352e')
person('TINA',2.06,'d79a70','knot','241c23',base=woman,build=dict(wide,shoulder_w=.354),sleeve='d79a70')
person('FINCH',1.50,'ffcea5','curlytop','d96524',build=thin,hat='cap',hat_col='816044')
person('BORIS',1.91,'915433','teacher+beard','211b20',build=dict(wide,neck=0),glasses=True)
person('BOY',1.12,'995a38','afro','271920','9dcc8b','pyjama','X9:kid:m',pants='78a772')
person('ELSIE',1.49,'ffd3b4','granny','fffaf2','498250','cardigan','X34:elder:f',glasses=True)
person('ROSIE',1.53,'f1c7a3','puffs','593024','ee7fb0','hoodie')
person('OMAR',1.68,'a8714c','omar','231a17','3f9a55','hoodie',glasses=True)
person('MOM',1.66,'f3bf98','wavybob','633827','328577','cardigan')
person('JUDGE',1.7,'daa078','teacher','fff9ed','322933','coat','X45:elder:m',wide,brow_col='fffaf0')
person('BAKER',1.73,'bc8058','crew','372029','c89e57','apron')
GUARDS=['GUARD1','GUARD2','GUARD3','GUARD4']
for name,h,skin,hair,shape in zip(GUARDS,[1.62,1.94,1.76,1.67],['f5bc8e','905639','c78656','fbd4ac'],['crew','flattop','sidep','pony'],[wide,thin,None,None]):
    person(name,h,skin,hair,'432920','ad7935','sweater',woman if name=='GUARD4' else 'X18:adult:m',shape,hat='cap',hat_col='856029',pants='ad7935')
TRAM=[]
CROWD=[]
for i in range(211):
    tram=i>=207
    name=f'TRAM{i-206}' if tram else f'GR{i+1:03}'
    K.add(name,f'X{107+i}:'+('elder' if i%7==2 else 'adult')+':'+('f' if i%3==1 else 'm'))
    s=K.CAST[name]
    s.update(costume='sweater',top=['bd8632','695571','388263','94775a'][i-207] if tram else COAL,
             pants='4d4743',hat=None,sleeve=None,skirt=None,pack=None,glasses=i%5==1)
    if i%9==0 and s['male']:s['hair']='crew+beard'
    if i in (2,7,11,18):s['sleeve']=s['skin']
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
RELIEF=('relieved','relieved, tears and smile')
K.EMOS.update((*FACES,*RELIEF,'holding tears back','crying'))
def face(emo,t=0):
    return dict(emo={'holding tears back':'holding','crying':'cry','soft smile':'smile'}.get(emo,emo))
def pose(who,t=0,d=1,emo='neutral',version=None,move='idle',state='dry'):
    p=M.pose(move,t,d,who)
    p.update(face(emo),**wardrobe(who,version,state))
    if version=='haul':p.update(la=(-.41,.18),ra=(.41,-.18))
    if who=='FINCH':p['look']=(.78*d,0)
    if version=='pillowcase':p['head_overlay']=pillowcase
    return p

if not hasattr(K,'_gr_base'):
    K._gr_base=K._emo_info,K._anime_face,K._head_wear,K._garment,K._leg_shape,K._render
_info,_face,_hat,_shirt,_leg,_render=K._gr_base

def info(p):
    emo,fx,e=_info(p)
    if emo in RELIEF:
        emo='smile'
        e.update(closed=True,brow_tilt=-.08,brow_up=.04)
    if emo in ('holding','holding tears back','worried'):
        e.update(lid=.23 if emo!='worried' else .05,brow_up=.06,slant=-.17,brow_tilt=-.15)
        emo='sad'
    if p.get('_who')=='ARTHUR':e.update(ry=e["ry"]*.75)
    if p.get('_who') in ('WARDEN','JUDGE','ELSIE'):
        e.update(ry=e['ry']*.77)
    if p.get('_who')=='WARDEN' and emo=='neutral':e.update(lid=.24,brow_tilt=.075)
    return emo,fx,e

def finish(c,col,edge,lw=.022):
    c.close_path()
    K._rgb(c,col);c.fill_preserve()
    K._rgb(c,edge);c.set_line_width(lw);c.stroke()

def age(c,p,mx):
    c.save()
    c.arc(0,0,.96,0,math.tau);c.clip()
    for d,x,y,rx,ry,_ in I.eye_geom(p)[1]:
        for j in range(2):
            L(c,[(x+d*.22,y+.04+j*.04),(x+d*.33,y+.01+j*.10)],'814633',.017,.58)
        L(c,[(x-.12,y+.19),(x,y+.215),(x+.12,y+.19)],'94513d',.016,.5)
        if p['_who']=='ELSIE':
            oval(c,x+d*.10,y+.32,.18,.09,'f66468',a=.42)
        if p['_who']!='ARTHUR':
            L(c,[(mx+d*.20,.35),(mx+d*.265,.45),(mx+d*.27,.54)],'683228',.018,.5)
    for y in (-.51,-.45):
        L(c,[(mx*.65+x,y-.03*(x/.24)**2) for x in (-.24,-.12,0,.12,.24)],'824732',.015,.46)
    c.restore()

def anime(c,p,t):
    who=p['_who']
    mood=p.get('emo','neutral')
    if mood in RELIEF:mood='relieved'
    if mood=='holding tears back':mood='holding'
    f=K._theta(p)/.93
    mx=.85*math.sin(f*1.11)
    special=abs(f)<=.94 and p.get('mouth',0)<=.05 and mood in ('holding','cry','laugh','relieved')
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
    if abs(f)>1.25:return
    c.save()
    c.arc(0,0,.99,0,math.tau);c.clip()
    if who in ('ARTHUR','WARDEN','ELSIE','JUDGE'):age(c,p,mx)
    if who in PEOPLE or p.get("_weep"):
        for side,ex,ey,rx,ry,tilt in I.eye_geom(p)[1]:
            if mood in ('holding','relieved'):
                joy=mood=='relieved'
                x=ex+side*.084
                y=ey+(.068 if joy else .14)
                if joy:
                    end=y+.34+.025*math.sin(t*6+side)
                    L(c,[(x,y),(x+side*.036,y+.15),(x+side*.022,end)],'70cde9',.065,.94)
                    oval(c,x+side*.022,end,.042,.065,'91dff9')
                    L(c,[(x,y+.05),(x+side*.026,y+.19)],'efffff',.016)
                oval(c,x,y,.116,.047,'82d8f6','47899e',.012,.94)
                oval(c,x-side*.025,y-.014,.052,.017,'ffffff')
            if mood in ('cry','sob'):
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
        if mood in ('laugh','cry','sob','relieved'):
            laugh=mood in ('laugh','relieved')
            w=.24 if mood=='relieved' else .34 if laugh else .28 if mood=='sob' else .22
            h=.21 if mood=='relieved' else .31 if laugh else (.24 if mood=='sob' else .14)+.034*math.sin(t*34)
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
    if who=='ARTHUR':
        c.translate(0,-.045*abs(f)-(.05 if special or p.get('mouth',0)>.05 else 0))
        for d in (-1,1):
            c.save();c.scale(d*max(.35,1-.56*d*f),1)
            c.move_to(-.01,-.21)
            c.curve_to(.19,-.34,.34,-.12,.51,-.16)
            c.curve_to(.46,-.04,.37,-.04,.31,-.045)
            c.line_to(.35,.003)
            c.curve_to(.19,.008,.06,-.086,-.01,-.13)
            finish(c,'fffdf2','987965')
            L(c,[(.11,-.19),(.24,-.12),(.34,-.10)],'e6d9cc',.028)
            c.restore()
    if who=='GUARD3':
        for d in (-1,1):
            c.save();c.scale(d,1);c.rotate(.19)
            oval(c,.123,-.176,.154,.067,'472620','76564a',.014)
            c.restore()
    if who=='FINCH':
        for d in (-1,1):
            for i in range(4):oval(c,d*(.34+.077*i),-.16+.05*(i%2),.024,.021,'af5128')
    c.restore()
    c.restore()

if not hasattr(K,'_gr_hair'):K._gr_hair=K._draw_hair
def hair(c,p,layer,back=False):
    if p['_who']=='BORIS':
        if layer=='front' and not back:
            c.save()
            I.ell(c,.85*math.sin(K._theta(p)*1.11/.93),.47,.36,.26)
            c.rectangle(-2,-2,4,4)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip()
            c.move_to(-.95,.14)
            c.curve_to(-.59,.74,-.35,.45,0,.43)
            c.curve_to(.35,.45,.59,.74,.95,.14)
            c.curve_to(.94,.68,.63,1.1,.18,1.08)
            c.line_to(.06,1.16);c.line_to(-.05,1.09)
            c.curve_to(-.61,1.16,-.99,.63,-.95,.14)
            finish(c,'211b20','181419',.025)
            c.restore()
        return
    if p['_who']=='FINCH':
        if back and layer=='front':
            oval(c,0,-.15,1.04,.93,p['_s']['hair_col'],'74311e',.035)
        return
    if p['_who']!='WARDEN':
        return K._gr_hair(c,p,layer,back)
    if layer!='front':return
    c.move_to(-1,.12)
    c.curve_to(-1.38,-1.16,-.38,-1.19,.33,-1.32)
    c.line_to(.22,-1.22)
    c.curve_to(1.01,-1.22,1.26,-.52,1,.14)
    if back:c.curve_to(.94,1.26,-.93,1.26,-1,.12)
    else:
        c.curve_to(.81,.04,.99,-.67,.58,-.76)
        c.curve_to(.22,-.88,-.08,-.55,-.47,-.68)
        c.curve_to(-.84,-.77,-.8,.03,-1,.12)
    finish(c,p['_s']['hair_col'],'544e50',.04)
    for i in range(4):
        x=-.96+.19*i
        c.move_to(x,-.42-.35*math.sin(i*.55))
        c.curve_to(x+.04,-.93,x+.32,-.98,x+.59,-1.11)
        K._rgb(c,'fffdf7',.78);c.set_line_width(.036);c.stroke()
K._draw_hair=hair

def hats(c,p,layer):
    who=p['_who']
    c.save()
    if who=='FINCH':c.scale(1.17,1.1);c.translate(0,-.08);c.rotate(.12)
    if who=='FINCH' and layer=='front':
        col=p['_s']['hair_col']
        for d in (-1,1):
            c.save();c.scale(d,1)
            c.move_to(.55,-.68)
            c.curve_to(.67,-.46,.61,-.22,.72,-.1)
            for pt in [(.77,-.29),(.91,.05),(.94,-.14),(1.12,-.04),(.99,-.25),(1.13,-.22),(.91,-.66)]:
                c.line_to(*pt)
            finish(c,col,'74311e',.028)
            L(c,[(.76,-.5),(.85,-.32),(.98,-.21)],'ffae52',.037)
            c.restore()
        if not p['_back']:
            c.move_to(-.32,-.69)
            c.curve_to(.21,-.68,.35,-.31,.014,-.21)
            c.curve_to(.17,-.47,-.32,-.32,-.32,-.69)
            finish(c,col,'74311e')
    if who not in GUARDS:_hat(c,p,layer)
    c.restore()
    if layer!='front':return

    if who in GUARDS:
        c.save();c.translate(*p.get("_cap_shift",(0,0)))
        oval(c,0,-.94,1.11,.42,'ad7935',INK,.045)
        L(c,[(-.97,-.68),(0,-.58),(.97,-.68)],'4d3526',.17)
        oval(c,.24*math.sin(K._theta(p)),-.52,.94,.12,'513625',INK,.036)
        if not p['_back']:
            P(c,[(-.18,-1.06),(.18,-1.06),(.15,-.79),(0,-.68),(-.15,-.79)],'ffd467',INK,.035)
            oval(c,0,-.89,.077,.077,'975d29')
        c.restore()
    if who=='GUARD4':oval(c,-1.01,-.05,.224,.47,'45271e',INK,.03)
    if who=='ARTHUR':
        c.save();c.translate(0,-.22)
        oval(c,0,-.79,1.13,.52,'8f8983',INK,.045)
        oval(c,.17*math.sin(K._theta(p)),-.48,1.08,.153,'686565',INK,.04)
        L(c,[(-.65,-1.17),(-.4,-1),(-.27,-.65)],'bdb7ab',.032)
        c.restore()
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
    if who in GUARDS:
        K._rgb(c,ch.top);c.paint()
        belt=bot-.066
        if not p['_back']:
            L(c,[(mid,top),(mid,belt)],'674328',.006)
            for d in (-1,1):
                P(c,[(mid,top+.026),(mid+d*.064,top),(mid+d*.046,top+.067)],'d39942',INK,.004)
            for j in range(4):
                oval(c,mid,top+.06+j*(belt-top-.09)/3,.009,.009,'ffdb7a',INK,.003)
        L(c,[(-.3,belt),(.3,belt)],'483126',.043)
        if not p['_back']:
            L(c,[(mid-.024,belt),(mid+.024,belt)],'f2b949',.029)
            x=mid-.055 if mid>=0 else mid+.055
            c.arc(x,belt+.022,.017,0,math.tau)
            K._rgb(c,'eee4ce');c.set_line_width(.006);c.stroke()
            for d in (-1,1):
                a=x+d*.014
                L(c,[(x+d*.007,belt+.036),(a,belt+.059),(a+.008*d,belt+.059)],'f9ecd3',.006)
    if who in STRIPES:
        K._rgb(c,ch.top);c.paint()
        for j in range(7):L(c,[(-.4,top+.038+j*.074),(.4,top+.038+j*.074)],CREAM if p.get('_state','dry')=='dry' else 'c8bda4',.036)
        L(c,[(mid,top),(mid,bot)],INK,.007)
        if who=='ARTHUR':
            for d in [-1,1]:
                L(c,[(mid+.066*d,top),(mid+.041*d,bot)],'785133',.02)
                oval(c,mid+.05*d,bot-.075,.012,.014,'d9a74f',INK,.003)
    if who=='FINCH' and p.get('_version')=='haul':
        c.restore();haul(c,f,top,p['_t']);return
    if p['_back']:c.restore();return
    c.translate(mid,top)
    if who=='BEN':
        I.rrect(c,-.046,.091,.092,.047,.007);K._rgb(c,'ffffff');c.fill()
        K._rgb(c,INK);c.select_font_face('DejaVu Sans',0,1);c.set_font_size(.034);c.move_to(-.036,.127);c.show_text('212')
    if who=='WARDEN' and p.get('_version')!='gown':
        for j in range(4):
            for d in (-1,1):oval(c,d*.029,.08+j*.052,.008,.008,'e7e9e6',INK,.002)
        if p.get('_held')!='clicker':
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
    c.restore()
    if p.get('_under_arm'):p['_under_arm'](c,bot)

from contextvars import ContextVar
weather=ContextVar('gr_weather',default='dry')
carried_photo=ContextVar('gr_photo',default=False)
def render(c,ch,x,y,h,p,t):
    token=weather.set(p.get('_state','dry'))
    photo=carried_photo.set(p.get('_held')=='photo')
    try:return _render(c,ch,x,y,h,p,t)
    finally:weather.reset(token);carried_photo.reset(photo)

def leg(c,thick,ch,hip,kn,an,Hs,lw,side,sit=False,shade=0):
    _leg(c,thick,ch,hip,kn,an,Hs,lw,side,sit,shade)
    if ch.name=="TINA" and not carried_photo.get() and (side>0 or abs(side)>.5):
        carried_photo.set(True)
        x,y=I._between(kn,an,.74)
        P(c,[(x-.033,y-.037),(x+.024,y-.046),(x+.03,y+.007),(x-.028,y+.014)],"fff8e3",INK)
        oval(c,x,y-.018,.019,.016,"e58b38")
        for dx in (-.008,.008):oval(c,x+dx,y-.018,.004,.003,INK)
        L(c,[(x-.036,y+.009),(x+.036,y+.009)],COAL,.012)
    if ch.name=='BEN':
        for a,b in [(hip,kn),(kn,an)]:
            for i in range(3):
                band(c,a,b,i,3,thick*.97,'e5dbc2')
    if weather.get()!='dry':
        L(c,[I._between(kn,an,.73),an],'855332' if weather.get()=='muddy' else '273a42',thick,.59)
        for i in range(3):oval(c,.013*i-.016,-.016*(i+1),.005,.009,'ac8251' if weather.get()=='muddy' else 'dffaff',a=.85)

K._emo_info,K._anime_face,K._head_wear,K._garment,K._leg_shape,K._render=info,anime,hats,garment,leg,render

def band(c,a,b,i,count,w,col):
    c.new_path();c.move_to(*I._between(a,b,(i+.14)/count))
    c.line_to(*I._between(a,b,(i+.61)/count))
    K._rgb(c,col);c.set_line_cap(cairo.LINE_CAP_BUTT);c.set_line_width(w);c.stroke()

if not hasattr(K,'_gr_detail'):K._gr_detail=I._sleeve,K._glasses
_sleeve,_glasses=K._gr_detail
def sleeves(c,ch,sh,el,wr,Hs,lw,front):
    _sleeve(c,ch,sh,el,wr,Hs,lw,front)
    if ch.name in STRIPES and ch.name not in ('TINA','GR003','GR008','GR012','GR019'):
        for a,b,w in [(sh,el,.072),(el,wr,.057)]:
            for i in range(2):band(c,a,b,i,2,w*Hs,CREAM if front and weather.get()=='dry' else 'b8af98')
    if ch.name in ('GR003','GR008','GR012','GR019'):
        x,y=I._between(el,wr,.53)
        oval(c,x,y,.019,.019,'42554a')
        P(c,[(x-.013,y),(x,y-.013),(x+.013,y),(x,y+.013)],'cfaa79')

def glasses(c,p,dark=False):
    if p['_who'] not in ('ELSIE','BORIS'):return _glasses(c,p,dark)
    pts=[]
    for d,x,y,rx,ry,tilt in I.eye_geom(p)[1]:
        r=.31 if p['_who']=='ELSIE' else .224
        y+=.02 if r>.3 else .109
        oval(c,x,y,r,r,'ffffff',INK,.041,.13)
        L(c,[(x-r*.6,y-r*.38),(x-r*.38,y-r*.58)],'fffdfa',.033,.85)
        pts.append((x-d*r,y-.03))
    if len(pts)==2:L(c,pts,INK,.045)
I._sleeve,K._glasses=sleeves,glasses

def pillowcase(c):
    P(c,[(-1.2,-1.39),(-.43,-1.32),(.86,-1.32),(1.4,-1.45),(1.22,-.62),(1.18,.58),(.36,.74),(-.67,.51),(-1.25,.71),(-1.22,-.45)],'fffbea',INK,.042)
    L(c,[(-1.16,.58),(-.67,.4),(.4,.62),(1.11,.48)],'c4bdb6',.055)
    for d in (-1,1):L(c,[(d*1.05,-.97),(d*.78,-.54),(d*.89,.25)],'e6dfd4',.09)

def haul(c,f,top,t):
    x=f*.077
    y=top+.24+.005*math.sin(29*t)
    oval(c,x,y,.184,.141,COAL,INK,.006)
    c.save();I.ell(c,x,y,.181,.138);c.clip()
    for j in range(-2,3):
        L(c,[(x+i*.03,y+.069*j-.0014*i*i+.006*math.sin(i+23*t)) for i in range(-6,7)],CREAM,.033)
    c.restore()
    P(c,[(x-.056,y-.12),(x-.048,y-.165),(x+.022,y-.147),(x+.01,y-.121)],'fff6de',INK,.004)
