"""Continuity in narration order, including dialogue and out-of-order line IDs."""
import warnings
from filmkit.lib import K
import he_people as P
from lines import L

LEADS=tuple(P.PEOPLE)
HEIGHT={who:K.height(who) for who in K.CAST}
ORDER={lid:i for i,(_,lid,_,_) in enumerate(L)}
FIRST={ch:next(l for c,l,*_ in L if c==ch) for ch,*_ in L}

def state(line,stage=''):
    lid=line if isinstance(line,str) else line['id']
    i=ORDER[lid]
    ch=int(lid[1:3])
    def since(key):return i>=ORDER[key]
    def span(a,b):return since(a) and not since(b)
    light=['','night','day','day','grey','puppet','day','day','dusk'][ch]
    if lid=='c01_n7':light='day'
    if span('c02_r1','c02_n8') or span('c07_n12','c08_n1'):light='dusk'
    if lid=='c02_n8' or span('c06_n4','c06_n10'):light='night'
    if lid=='c05_n9':light='dawn'
    if ':' in stage:
        tod=stage.split(':')[1].split('+')[0]
        if tod=='night' and light!='puppet':light='night'
        elif tod in ('sunrise','dawn'):light='dawn'
        elif tod=='dusk':light='dusk'
        elif tod=='day' and light!='grey':light='day'
    gloves='l' if ch==1 else 'lr' if ch in (2,3,4,5) else ''
    if span('c02_n8','c02_n10') or span('c05_n8','c07_n1'):gloves=''
    if lid in ('c03_n4','c03_n8','c03_n10'):gloves='l'
    if span('c05_n5','c05_n8'):gloves='r'
    if span('c07_n1','c07_b1'):gloves='lr'
    return dict(line=lid,ch=ch,light=light,gloves=gloves,hospital=span('c06_n7','c08_n1'),
                pack=span('c03_n7','c04_n5') or ch==7,race=ch==7,
                new=since('c08_n7'),dino=since('c08_n6'),rain=span('c04_n9','c05_n8'),
                broken=since('c07_n1'),beds={'c03_n13':0,'c04_n8':6,'c06_n8':1,'c08_n2':0}.get(lid))

def clothes(who,line,stage=''):
    a=state(line,stage)
    if who=='BEN':return dict(week=a['ch'],**{k:a[k] for k in ('hospital','gloves','new','dino')})
    if who=='TEO':return dict(casts='lr' if a['ch']==1 else '',spoons=a['ch']==1)
    if who=='VOSS':return dict(race=a['race'])
    if who=='OMAR':return dict(_wear=dict(pack='ee6927' if a['pack'] else False))
    return {}

def check(line,stage='',clothes_seen=None,**actual):
    expected=state(line,stage)
    def compare(name,want,got):
        for k,v in got.items():
            if k not in want:continue
            if isinstance(v,dict):compare(name,want[k],v)
            elif want[k]!=v:
                warnings.warn(f"{expected['line']} {name} {k}={v!r}, expected {want[k]!r}",stacklevel=3)
    compare('state',expected,actual)
    for who,seen in (clothes_seen or {}).items():
        compare(who,dict(clothes(who,line,stage),top=K.CAST[who]['top'],outfit=K.CAST[who]['costume']),seen)
    return expected
