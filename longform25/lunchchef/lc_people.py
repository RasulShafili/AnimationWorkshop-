"""Lunchchef wardrobe and character drawing extensions. Import in every worker."""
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

PEOPLE=['BEN','OMAR','ROSIE']
def body(name,h,**kw):
    s=K.CAST[name]
    s['body']=dict(s['body'],height=h,**kw)
    K.HEIGHT[name]=K.M(h)
    K._spec.cache_clear()

body('BEN',1.71)
body('OMAR',1.68)
body('ROSIE',1.52)
def person(name,base,h,skin,hair,color,top,kind,build=None,**kw):
    K.add(name,base)
    s=K.CAST[name]
    s.update(costume=kind,skin=skin,hair=hair,hair_col=color,top=top,iris='634130',
             glasses=False,hat=None,skirt=None,scarf=None,pack=None,pants='423945',shoes='523930')
    s.update(kw)
    body(name,h,**(build or {}))
    PEOPLE.append(name)

wide=dict(shoulder_w=.286,hip_w=.303,belly=.72,arm_thick=.08,leg_thick=.078)
thin=dict(shoulder_w=.19,hip_w=.16,belly=.01,arm_thick=.05,leg_thick=.046)
person('GRUBB','X34:elder:f',1.57,'dba37a','curlytop','c2bfc2','94739f','apron',wide,glasses=True,net=True,brow_col='604a4e')
person('CRUMB','X18:adult:m',1.93,'efc49c','teacher','80726c','807e82','suit',thin,tie='40363c',pants='534f55')
person('VANCE','X24:adult:f',1.77,'efb18e','vale','9c3924','10815b','suit',tie='ffe6b4',pants='11563e')
person('NIA','X36:teen:f',1.56,'925738','puffs','291c22','e9ab31','sweater')
person('DEX','X68:teen:m',1.89,'f6c59f','flattop','df8542','902d44','track',dict(wide,belly=.35))
person('GRANDMA','X64:elder:f',1.96,'f6cba8','granny','fffdf8','a24361','coat',dict(wide,shoulder_w=.31,hip_w=.34),brow_col='68443c')
person('GUS','X56:adult:m',1.76,'ce8658','crew','312220','6b7966','jacket',hat='cap',hat_col='292939')
person('BELL','X66:adult:f',1.66,'edbd96','knot','251b21','884654','coat',scarf='ff745c')
person('HEADMASTER','X32:elder:m',1.72,'ae6947','slick','9a8881','554240','suit',glasses=True,tie='a02440')
person('MATH','X70:adult:m',1.82,'f0c497','curlytop','c27639','b67931','shirt',glasses=True)
person('NEIGHBOR1','X40:adult:m',1.88,'ebba91','longm','674331','627341','coat',thin)
person('NEIGHBOR2','X48:adult:f',1.48,'a76541','wavybob','39232a','c76439','puffer',wide)
person('POLICEMAN','X26:adult:m',1.8,'e4ab81','crew','6a4225','49494e','police',hat='police',hat_col='39373d',pack='ff81b1')
person('WALTER','X54:elder:m',1.65,'e5ad85','sidep','fff7e6','8e704e','jacket',brow_col='766254')
person('FRANK','X68:elder:m',1.7,'edbd96','curlytop','71615a','fff9eb','chef',wide,hat='chef',hat_col='fffdf6')
person('NEWBOY','X52:kid:m',1.23,'f1c59f','bowl','69371d','bd4834','puffer',scarf='ffc850')
CROWD=tuple(K.crowd(48,seed=311))
VERSIONS={
 ('BEN','kitchen'):dict(costume='apron',net=True),
 ('GRUBB','disguise'):dict(costume='coat',top='6d493e',glasses=False,shades=True,fur=True,net=False),
 ('BELL','wedding'):dict(costume='dress',top='fff3db',skirt='fff3db',scarf=None,pants='fff3db'),
 ('GUS','wedding'):dict(costume='suit',top='574849',hat=None)}
def wardrobe(who,version=None):
    if not version: return {}
    if version=='winter':
        return dict(_outfit=dict(costume='puffer',scarf={'ROSIE':'ffbad0','OMAR':'9ed783','BEN':'eee8da'}.get(who,'c95541')))
    return dict(_outfit=VERSIONS[who,version])

NUMB='numb'
FACES=('neutral','laugh','cry','hurt','numb','surprise','sob','holding','proud','furious','shouting')
def face(emo,t=0):
    return dict(emo={'hurt smile':'hurt','surprised':'surprise','NUMB':'numb','holding tears back':'holding'}.get(emo,emo))
def pose(who,t=0,d=1,emo='neutral',version=None,move='idle'):
    return dict(M.pose(move,t,d,who),**{**face(emo,t),**wardrobe(who,version)})

def net(c):
    c.save()
    c.new_path()
    c.move_to(-1.1,-.27)
    c.curve_to(-1.36,-1.66,1.36,-1.66,1.1,-.27)
    c.curve_to(.4,-.6,-.4,-.6,-1.1,-.27)
    c.close_path()
    K._rgb(c,'ffffff',.64)
    c.fill_preserve()
    K._rgb(c,'878394')
    c.set_line_width(.026)
    c.stroke_preserve()
    c.clip()
    for i in range(-9,10):
        for d in (-1,1):
            L(c,[(i*.24,0),(i*.24+d*1.4,-1.4)],'ffffff',.019,.88)
    c.restore()

def headset(c,d=1):
    c.save()
    c.scale(d,1)
    L(c,[(-.98,.02),(-.97,-.59),(-.7,-.94),(-.25,-1.12),(.33,-1.1),(.79,-.81),(.98,-.33)],'302632',.08)
    oval(c,-.98,.04,.17,.31,'514556','231e29',.05)
    oval(c,-1.02,.04,.064,.17,'dbc6af')
    L(c,[(-.96,.21),(-.83,.53),(-.44,.6)],'26222c',.047)
    oval(c,-.42,.59,.115,.067,'352a36')
    c.restore()

# Process-local hooks keep details attached inside the original layer transforms, including pairs.
if not hasattr(K,'_lc_base'):
    K._lc_base=K._emo_info,K._anime_face,K._draw_hair,K._head_wear,K._garment
_info,_face,_hair,_hat,_shirt=K._lc_base
K.EMOS.update((*FACES,'surprised','holding tears back'))

def floor_look(drop=1):
    """Ben on the word Cool. Preserve the live mouth envelope."""
    return dict(look=(1-drop,drop),tilt=.09*drop,_floor_look=drop,face_yaw=.27-.17*drop)

def info(p):
    emo,fx,e=_info(p)
    if emo=='numb':
        e.update(lid=.52,brow_up=-.012)
        emo='focused'
    if emo=='hurt':
        e.update(lid=.16,brow_tilt=-.113,slant=-.12)
        emo='smile'
    if emo in ('surprise','surprised'):
        e.update(ry=1.24,brow_up=.122)
        emo='shock'
    if emo in ('cry','sob','holding','holding tears back'):
        e.update(lid=.19,slant=-.21,brow_tilt=-.17,tears=True,closed=emo=='sob')
        emo='sad' if emo.startswith('holding') else 'cry'
    if emo in ('furious','shouting','shout'):
        e.update(lid=.26,slant=.29,brow_tilt=.16,brow_up=-.05)
        emo='angry'
    if emo=='proud':
        e.update(lid=.43,brow_up=.045)
        emo='confident'
    if p.get('_who')=='CRUMB':
        if emo=='shock': e.update(ry=.95,brow_up=.19)
        emo='focused'
    if p.get('_floor_look'):
        drop=p['_floor_look']
        e.update(lid=.55*drop,look_down=drop>.45,slant=-.085*drop,brow_tilt=-.06*drop)
    if p.get('_quiet'):
        e.update(brow_up=.109,brow_tilt=-.12,lid=.08)
    return emo,fx,e

def anime(c,p,t):
    who=p['_who']
    if p.get('emo')=='numb':
        p=dict(p,blink=max(0,1-abs((t+.85)%4.6-2.3)/.29))
    if who=='CRUMB':
        p=dict(p,mouth=0)
    mood=p.get('emo','neutral')
    f=K._theta(p)/.93
    mx=.85*math.sin(f*1.11)
    bite=p.get('_bite',0)
    speech=p.get('mouth',0)
    speaking=speech>.05 and mood in ("numb","hurt","holding","holding tears back","proud","furious")
    special=(who in PEOPLE or p.get("_weep")) and abs(f)<=.94 and who!="CRUMB" and not speaking and (
        bite or mood in (*FACES[1:],'surprised','holding tears back','shout'))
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
            if mood in ('surprise','surprised') and p.get('blink',0)<.2:
                oval(c,ex,ey,rx*1.11,rx*1.16,'fffefa','31212b',.036)
                px=ex+rx*.32*p.get('look',(0,0))[0]
                oval(c,px,ey,rx*.34,rx*.4,'37212a')
                oval(c,px-.018,ey-.022,.017,.017,'ffffff')
            if mood in ('holding','holding tears back','cry','sob'):
                if p.get("_weep"):
                    L(c,[(ex,ey+ry*.7),(ex+side*.025,ey+ry*1.55),(ex+side*.019,ey+ry*2.42)],"9de5ff",.058,.86)
                y=ey+ry*(.6 if mood=='sob' else .92)
                oval(c,ex+side*.045,y,.105,.035,'a6e7ff',a=.85)
                oval(c,ex+side*.08,y-.012,.04,.016,'ffffff')
    c.save()
    c.translate(mx,.47)
    c.rotate(-.12*f)
    c.scale(1-.32*abs(f),1)
    if special:
        if bite or mood in ('surprise','surprised','shouting','shout'):
            w,h=(.245,.15*bite) if bite else ((.14,.17) if mood.startswith('surpris') else (.29,.19))
            oval(c,0,0,w,h,'602036','351a2a',.033)
            oval(c,0,.54*h,w*.59,h*.31,'ed7980')
        elif mood in ('laugh','cry','sob'):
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
        elif mood=='furious':
            P(c,[(-.24,.05),(-.16,-.05),(.18,-.06),(.23,.052)],'fff9ea','41212a',.032)
            L(c,[(-.19,.004),(.2,0)],'642e32',.016)
        elif mood.startswith('holding'):
            L(c,[(-.17,.04),(-.09,-.02),(0,.006),(.09,-.02),(.17,.04)],'49222a',.04)
        else:
            bend={'proud':.18,'hurt':.092}.get(mood,0)
            c.move_to(-.18,0);c.curve_to(-.07,bend,.11,bend,.2,-bend*.28)
            K._rgb(c,'44212a');c.set_line_width(.038);c.stroke()
    if p.get('_chew') and who!='CRUMB':
        k=p['_chew']
        oval(c,0,.025,.09+.07*k,.028+.047*k,'56242b')
    if who in ('GUS','WALTER'):
        for d in (-1,1):
            c.save()
            c.scale(d,1)
            c.rotate(.26)
            oval(c,.13,-.108,.175,.085,p['_s']['hair_col'],'63443d',.014)
            c.restore()
    if who=="VANCE" and speech<=.05 and not (bite or p.get('_chew')) and p.get('emo','neutral') in ('neutral','smile','happy'):
        P(c,[(-.29,-.035),(0,0),(.29,-.035),(.16,.136),(0,.17),(-.16,.136)],'fff9ea','a52c40',.036)
    c.restore()

def hair(c,p,layer,back=False):
    if p['_who']=='VANCE' and layer=='back':
        for d in (-1,1):
            P(c,[(d*.25,-.91),(d*.98,-.55),(d*1.13,.86),(d*.35,.75)],'852d24','41202a',.04)
    if p['_who']=='GRUBB' and layer=='back' and not p['_s'].get('fur'):
        for d in (-1,1):
            for j in range(4):
                oval(c,d*(.99-.04*j),-.04-.18*j,.16,.17,'c6c1c6','776972',.018)
    if p['_who']!='CRUMB': _hair(c,p,layer,back)

def hats(c,p,layer):
    s=p['_s']
    c.save()
    if p['_who'] in ('GUS','POLICEMAN'): c.translate(0,-.145)
    if p['_who']=='FRANK': c.rotate(-.19)
    _hat(c,p,layer)
    c.restore()
    if layer!='front': return
    if s.get('net'): net(c)
    if s.get('fur'):
        oval(c,0,-.94,1.18,.72,'69432f','412735',.05)
        for i in range(13):
            oval(c,(i-6)*.177,-.56+.005*(i-6)**2,.225,.247,'906143' if i%2 else '98694a')
    if p['_who']=='VANCE': headset(c,1 if K._theta(p)>=0 else -1)

def football(number,colour='db662a'):
    """Pose override for a numbered field strip. Use after=gloves on the keeper."""
    return dict(_outfit=dict(costume='tee',top=colour,pants='skin',hat=None,
                             shoes='342739',scarf=None),_team=str(number))

def gloves(c,r):
    a=r['h']
    for x,y in r['hands'].values():
        oval(c,x,y,.049*a,.053*a,'fff7d9','372635',.005*a)
        for j in (-1,0,1):
            L(c,[(x-.024*a,y+j*.015*a),(x+.024*a,y+j*.015*a)],'d68c39',.006*a)

def garment(c,ch,p,b,f,w,v,top,bot):
    if p.get('_team'):
        hip=bot-.02
        for side,lab in [(-1,'l'),(1,'r')]:
            spread=.277*b['hip_w']*math.cos(p['motion_yaw'])
            start=(side*spread,hip)
            foot=p.get('ankles',{}).get(lab,(side*(spread+.042*abs(f))+f*.17*bool(p.get('sit')),-I._SOLE))
            knee=p.get('knees',{}).get(lab,(foot[0],hip) if p.get('sit') else
                I._joint(start,foot,(b['leg_len_ratio']-I._SOLE)*.5,f+side*(1-abs(f))*.3))
            end=I._between(start,knee,.62)
            L(c,[start,end],'302638',b['leg_thick']*1.35)
            L(c,[start,end],'504052',b['leg_thick']*1.21)
    _shirt(c,ch,p,b,f,w,v,top,bot)
    if p.get('_team'):
        c.save()
        K._shirt_clip(c,b,f,w,v,top,bot)
        c.clip()
        c.translate(.51*f*w,top)
        L(c,[(-w,.007),(0,.051),(w,.007)],'fff2cc',.014)
        c.select_font_face('DejaVu Sans',0,1)
        c.set_font_size(.115)
        c.move_to(-c.text_extents(p['_team'])[4]/2,(bot-top)*.69)
        K._rgb(c,'fff8e7')
        c.show_text(p['_team'])
        c.restore()
        return
    who=p['_who']
    if p['_back'] or who not in ('HEADMASTER','GRANDMA','GRUBB','WALTER','BEN'): return
    c.save()
    K._shirt_clip(c,b,f,w,v,top,bot)
    c.clip()
    c.translate(f*w*.56,top)
    if who=='BEN' and p['_s'].get('net'):
        P(c,[(-.047,.066),(.047,.066),(.096,bot-top),(-.096,bot-top)],'fffdf9','ccc9c8',.003)
        L(c,[(-.048,.19),(-.04,.24),(.04,.24),(.048,.19),(-.048,.19)],'d7d4d5',.004)
    if who=='GRUBB' and p['_s'].get('net'):
        L(c,[(-.115,0),(-.077,.084),(0,.16),(.077,.084),(.115,0)],'513442',.005)
        oval(c,0,.16,.011,.012,'eeb84f')
    if who=='HEADMASTER':
        # white shirt, collar points, striped tie, lapels (dark cool jacket: the old brown read as bare skin)
        P(c,[(-.085,-.02),(.085,-.02),(0,.2)],'fffdf6','8f8684',.004)
        tie=[(-.016,.03),(.016,.03),(.026,.145),(0,.178),(-.026,.145)]
        P(c,tie,'a02440','491832',.004)
        for j in range(3):L(c,[(-.018,.085+.032*j),(.018,.068+.032*j)],'f3d9a0',.007)
        for d in (-1,1):
            P(c,[(d*.085,-.02),(d*.135,.04),(d*.075,.115),(0,.215)],'6d5753','2e2226',.004)
            P(c,[(0,.028),(d*.075,-.02),(d*.07,.062)],'fffdf6','8f8684',.004)
    if who=='GRANDMA':
        for x,y in ((-.09,.1),(.067,.153),(-.05,.223),(.105,.28)):
            for j in range(5):
                oval(c,x+.019*math.cos(j*1.257),y+.019*math.sin(j*1.257),.013,.013,'ffcfb2')
            oval(c,x,y,.01,.01,'ffb231')
    if who=='WALTER':
        for i in range(-8,9):
            L(c,[(i*.04,0),(i*.04,.4)],'ffdfae',.003,.35)
            L(c,[(-.3,i*.04),(.3,i*.04)],'ffdfae',.003,.35)
    c.restore()

K._emo_info,K._anime_face,K._draw_hair,K._head_wear,K._garment=info,anime,hair,hats,garment
