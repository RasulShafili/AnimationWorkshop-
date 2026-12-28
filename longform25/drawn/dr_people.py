"""Drawn cast. Import before resolving speaker names."""

from filmkit.lib import K, M, OB
import dr_ink as I

K.add('MAYOR','DAD','coat',hair='dad',hair_col='fffaf0',age='elder',top='783d94')
K.CAST['MAYOR']['body']=dict(K.CAST['DAD']['body'],belly=.86,hip_w=.29,shoulder_w=.30)
K.add('BELL','GRANNY','apron',skin='955532',hair='pixie',hair_col='fff9ed',
      glasses=False,top='9f4739',skirt=None)
K.add('HOST','MOM','suit',hair='wavybob',skin='c98860',top='ec7059')
K.CAST['HOST']['body']=dict(K.CAST['MOM']['body'],belly=.14)
K.CAST['ROSIE']['hair']='puffs'
K.CAST['BEN']['hair_col']='40251e'
K._spec.cache_clear()
COLORS=('ecab2c','bc3d57','7b4898','559649','f37747')


def details(c,r,m,t,ch=1,prop=None,lab='r'):
    who=r['who']
    h=r['h']
    def at(x,y):
        c.save()
        c.translate(x,y)
        c.scale(m,m)
        return OB.Pen(c,m,1,0)
    if who=='BEN':
        for _,(ex,ey),(x,y),behind in r['arms']:
            if behind and abs(x-r['hip'][0])<h*.09:
                continue
            p=at(x,y)
            dx,dy=(ex-x)/m,(y-ey)/m
            for u,v,size in [(0,.009,.026),(.05,-.018,.014),(.12,.006,.01)]+(
                    [(.23,.01,.027),(.46,-.009,.018),(.69,.016,.021),(.89,-.008,.011)] if ch>=3 else []):
                p.oval(dx*u+v,dy*u,size,size*.84,'211b2a',0)
            c.restore()
    if who=='MAYOR' and abs(r['yaw'])<1.4:
        p=at(*r['collar'])
        for i in range(-7,8):
            p.oval(.026*i,.0029*i*i-.23,.018,.019,'ffd76a',.46)
        p.oval(0,-.264,.055,.057,'fab335')
        p.oval(0,-.26,.033,.033,'ffea92',0)
        c.restore()
    if who=='OMAR' and 4<=ch<=7:
        for a in r['ankles'].values():
            p=at(*a)
            p.oval(.008,-.021,.062,.019,'837975',0,.72)
            p.oval(.021,-.016,.019,.006,'fffde9',0)
            c.restore()
    if not prop:
        return
    x,y=r['hands'][lab]
    p=at(x,y)
    if prop in ('kit','mop'):
        p.line([(-.11,-.12),(-.06,0),(.06,0),(.11,-.12)],'623b2a',.025,edge=True)
        if prop=='mop':
            p.line([(.15,-.2),(.32,.74)],'a36533',.036,edge=True)
            for i in range(-4,5):
                p.line([(.32,.72),(.32+.028*i,.58+.005*i)],'fff1ce',.031,edge=True)
        p.box(-.226,-.34,.226,-.10,'8b4c2f',.052)
        p.box(-.228,-.21,.228,-.098,'bf743f',.03)
        p.box(-.04,-.25,.04,-.175,'ffce50',.01)
    elif prop=='broom':
        b=(y-r['floor'])/m
        p.line([(0,b+.10),(0,.61)],'a06135',.034,edge=True)
        p.poly([(-.05,b+.22),(.05,b+.22),(.16,b),(-.16,b)],'db9630')
        for i in range(-3,4):
            p.line([(.012*i,b+.15),(.04*i,b)],'97501f',.009)
        p.box(-.063,b+.16,.063,b+.21,'b3342f')
    elif prop=='umbrella':
        c.scale(1/m,1/m)
        OB.umbrella(c,0,0,1.28*m,col=COLORS[0])
        c.scale(m,m)
    else:
        c.restore()
        raise ValueError(prop)
    p.oval(0,0,.045,.038,K.CAST[who]['skin'],.6)
    c.restore()


def draw(c,who,x,y,m,t=0.,move='idle',d=1,ch=1,outside=False,prop=None,lab='r',**kw):
    if who=='OMAR2':
        return I.omar_two(c,x,y,m,t,move,d,**kw)
    wear=dict(
              TEACHER=dict(scarf='bb3836')).get(who,{})
    if outside and who=='ROSIE':
        kw.setdefault('outfit','coat')
        wear.update(top='ffcc28')
    if who=='OMAR' and 4<=ch<=7:
        wear.update(shoes='aca49c')
    wear.update(kw.pop('wear',{}))
    over=kw.pop('over',{})
    if who=='HOST' and isinstance(over,dict):
        over=dict({'emo':'happy','mouth':.94},**over)
    if prop and isinstance(over,dict):
        over.setdefault('reach',{lab:((1 if lab=='r' else -1)*.238,-(.365 if prop in ('kit','mop') else .56))})
    r=M.draw(c,move,who,x,y,t,d,m/K.PPM,wear=wear,over=over,**kw)
    details(c,r,m,t,ch,prop,lab)
    return r


def rosie(c,x,hip,m,t):
    return draw(c,'ROSIE',x,hip,m,t,'sit',seat=(x,hip+.035*K.height('ROSIE',m/K.PPM)),
                outside=True,ch=7,over=dict(emo='shock',no_shadow=True))


def crowd(c,x,y,m,t,n=5,seed=7):
    for i,who in enumerate(K.crowd(n,seed,ages=('adult','teen','elder'))):
        xx=x+(i-(n-1)/2)*1.27*m
        r=draw(c,who,xx,y,m,t+.27*i,over=dict(reach={'r':(.25,-.64)},look=(0,-.9)))
        OB.umbrella(c,*r['hands']['r'],1.22*m,col=COLORS[i%len(COLORS)])
