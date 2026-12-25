"""Strongmom process-local wardrobe."""
from filmkit.lib import K
from lines import L
LEADS=('BEN','MOM','OMAR','ROSIE')
K.CAST['MOM'].update(top='fff1ce',costume='cardigan',pants='423848',shoes='854839')
K.CAST['BEN']['body'].update(height=1.59)
K.CAST['ROSIE']['body'].update(height=1.41)
K.CAST['LBEN']['body'].update(height=.94)
for who in ('BEN','ROSIE','LBEN'):K.HEIGHT[who]=K.M(K.CAST[who]['body']['height'])
# Shoulder-length hair for THIS film: the stock 'mom' locks stop at the cheek, so with her arms up she looked like a man.
def _long_mom():
    lk=[K._dr(a,74,47-(2 if a<-20 else 0),.30,.0,lam2=a+(28 if a>-20 else -22),bulge=.07) for a in (-46,-30,-10,8,24)]
    for s in (-1,1):
        lk+=[K._hg(s*78,26,1.40,.30,.02,.06),K._hg(s*96,20,1.52,.42,.02,.13),
             K._hg(s*118,14,1.46,.50,.02,.14),K._hg(s*142,8,1.40,.52,.02,.08)]
    lk+=[K._hg(a,6,1.40,.56,.02,.05) for a in (162,180,198)]
    return dict(cap=(1.07,[(0,56),(35,51),(75,22),(105,-6),(180,-28)]),locks=lk,bald=False)
K._MODELS['momlong']=_long_mom()
K.CAST['MOM']['hair']='momlong'
K._spec.cache_clear()
K.add('MOM10','MOM',age='kid',pants='39756a',hair='braid',top='f4c14f',costume='shirt')
K.CAST['MOM10']['body']=dict(K.CAST['LROSIE']['body'],height=1.26)
K.add('MOMICE','MOM')
K.add('MOMSEA','MOM',shoes='eec09a')
K.add('GRANDMA','GRANNY')
for i,(w,col) in enumerate(zip(('MAYOR','PIANO','SOFA','LATE','DRIVER','FISHER'),
                              ('81365a','da604b','977337','65635a','427962','d99d28'))):
    K.add(w,K.extra(437+i,'adult','f' if i<2 else 'm'),costume='jacket' if i in (0,3) else 'shirt',
          top=col,hat=None,skirt=None)
QUEUE=tuple(K.add('Q'+str(i+1),K.extra(156+i,'adult'),costume='shirt',skirt=None,top=col) for i,col in enumerate(
    ('d16933','a43651','669542','f8b638','914576','246a53')))
K.CAST['Q1'].update(hair='pixie',hair_col='f4cb69')
K._spec.cache_clear()
FIRE=tuple(K.add('FIRE'+str(i+1),K.extra(312+i,'adult'),'worker',top='cd412b',hat='hardhat',hat_col='ffce42') for i in range(4))
CROWD=tuple(K.crowd(48,seed=57,ages=('adult','teen','elder')))
HEIGHT={w:K.height(w) for w in K.CAST}

# Decorate the normal shirt before arms and head, including in Scene and P.live.
_original=getattr(K._costume,'original',K._costume)
def costume(c,ch,p,b,f,w,v,top,bot):
    _original(c,ch,p,b,f,w,v,top,bot)
    name=p['_who']
    if name not in ('MOM','MOMICE','MOMSEA','MOM10','MAYOR'):return
    c.save()
    mid=K._shirt_clip(c,b,f,w,v,top,bot)
    c.clip()
    def at(x,y):return mid*(.55+.45*y)+x*w*(1-.25*abs(f)),top+y*(bot-top)
    if name=='MAYOR':
        for j in range(17):
            x=j/8-1
            K.I.ell(c,*at(x,.6-.51*x*x),.022,.018)
            K._rgb(c,'ffc648');c.fill()
        K.I.ell(c,*at(0,.65),.046,.05)
        K._rgb(c,'ffe182');c.fill()
    else:
        if name!='MOM10':K._poly(c,[at(-.39,0),at(.39,0),at(.31,1.1),at(-.31,1.1)],'19877f')
        if name=='MOM10':
            for d in (-1,1):K._line(c,[at(.53*d,0),at(.48*d,.55)],'39756a',.035)
            K._poly(c,[at(-.72,.36),at(.72,.36),at(.85,1),at(-.85,1)],'39756a')
    c.restore()
costume.original=_original
K._costume=costume

ORDER={lid:i for i,(_,lid,_,_) in enumerate(L)}
LOOKS=dict(BEN='blue',MOM='cream',ROSIE='pink',OMAR='green')
SIGNS={'c04_n4':(1,9,30),'c04_n5':(31,32),'c04_n6':(106,),'c04_n7':(200,),'c05_n1':(412,)}
TABLE={}
for ch,lid,_,_ in L:
    i=ORDER[lid]
    tower='before'
    for start,value in [('c05_n3',('before','moved')),('c05_n4','moved'),
                        ('c07_n2',('moved','open')),('c07_n3','open'),
                        ('c07_n15',('open','cranes')),('c07_n16','cranes')]:
        if i>=ORDER[start]:tower=value
    if lid=='c01_n5':tower='open'
    jar='sealed'
    for start,value in [('c02_n1',('sealed','open')),('c02_n2','open'),
                        ('c04_n8','sealed'),('c04_n9',('sealed','open')),('c05_n1','open'),
                        ('c06_n7',('sealed','open')),('c08_n1','sealed'),('c08_n4',('sealed','open')),('c08_n5','open'),
                        ('c08_n8',('sealed','loosened')),('c08_m3',('loosened','open'))]:
        if i>=ORDER[start]:jar=value
    TABLE[lid]=dict(LOOKS,car='red',sign=SIGNS.get(lid,(None,)),tower=tower,jar=jar)
def state(line,stage=''):
    return TABLE[line].copy()
