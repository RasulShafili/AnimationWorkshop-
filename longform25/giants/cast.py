"""Giants wardrobe. Mom, Dad and Rosie are giants, but on their own they are drawn like normal people."""
from filmkit.lib import K
from lines import L
import math
LEADS=('BEN','OMAR','MOM','DAD','ROSIE')
K.CAST['BEN']['body'].update(height=1.59)
K.CAST['LBEN']['body'].update(height=.94)
K.CAST['OMAR']['body'].update(height=1.56)          # the story: Ben and Omar are the same height
K.CAST['MOM'].update(top='4f9f5d',costume='dress',skirt='4f9f5d',pants='eec09a',shoes='7a4a38')
K.CAST['DAD'].update(top='d2553f',costume='shirt',pants='46557a',shoes='5a3a26')
_r=K.CAST['LROSIE']
K.CAST['ROSIE'].update({k:v for k,v in _r.items() if k not in ('ch','label','group','cape')},top='f7c63d',costume='dress',skirt='f7c63d',pants='f1c7a3',shoes='e0566a')
K.CAST['ROSIE'].pop('cape',None);K.CAST['ROSIE'].pop('cape_on',None)
K.CAST['ROSIE']['body']=dict(_r['body'],height=1.02)
for who in ('BEN','LBEN','ROSIE','OMAR'):K.HEIGHT[who]=K.M(K.CAST[who]['body']['height'])
K._spec.cache_clear()
K.add('BAKER',K.extra(312,'adult','m'),'chef')
K.add('MAYOR',K.extra(437,'adult','f'),costume='jacket',top='6d4a7c',hat=None,skirt=None)
K.add('OMARMOM',K.extra(156,'adult','f'),costume='dress',top='c8683f',skirt='c8683f',hat=None)
K.CAST['OMARMOM'].update(skin='a8714c');K.add('KEEPER',K.extra(161,'teen','m'),costume='jersey',top='f0953a',hat=None)
K.add('PIANO',K.extra(170,'elder','f'),costume='cardigan',top='c98bb5',hat=None)
K.add('BOY',K.extra(203,'kid','m'),costume='tee',top='c8453f',hat=None)
K._spec.cache_clear()
CROWD=tuple(K.crowd(40,seed=23,ages=('adult','teen','elder','kid')))
HEIGHT={w:K.height(w) for w in K.CAST}

_original=getattr(K._costume,'original',K._costume)
def costume(c,ch,p,b,f,w,v,top,bot):
    _original(c,ch,p,b,f,w,v,top,bot)
    name=p['_who'];kind=p['_s'].get('costume')
    if name not in ('DAD','ROSIE'):return
    c.save();mid=K._shirt_clip(c,b,f,w,v,top,bot);c.clip()
    def at(x,y):return mid*(.55+.45*y)+x*w*(1-.25*abs(f)),top+y*(bot-top)
    if name=='DAD':
        for i in range(-4,5):K._line(c,[at(i*.25,0),at(i*.25,1.1)],'8e2f2a',.014)
        for i in range(8):K._line(c,[at(-1.1,i*.14),at(1.1,i*.14)],'f3c08a',.007)
        K._line(c,[at(0,0),at(0,1.1)],'5e2320',.006)
    elif kind=='pyjama':
        for x,y in ((-.5,.3),(.42,.26),(-.05,.56),(-.58,.82),(.5,.78)):
            a,b0=at(x,y)
            K.I.ell(c,a,b0,.022,.015);K._rgb(c,'ffd23f');c.fill()
            K.I.ell(c,a+.016,b0-.015,.011,.011);K._rgb(c,'ffd23f');c.fill()
            K._line(c,[(a+.026,b0-.014),(a+.038,b0-.013)],'f07f2e',.007)
    c.restore()
costume.original=_original
K._costume=costume
ORDER={lid:i for i,(_,lid,_,_) in enumerate(L)}
