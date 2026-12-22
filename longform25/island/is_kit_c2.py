"""Shared staging helpers for the second half."""
from math import sin,cos,pi
import is_kit as K
from is_kit import B,F,M,box,oval,line,poly,lerp,seg,ease,clamp,sc_at,mv,act,H,PPM

def register(ch,rows,draw):
    cuts=[]; actions={}
    for lid,stage,views,words in rows:
        beats=[]
        for i,(name,x,y,z,*override) in enumerate(views):
            key=ch+'_'+name
            actions[key]=lambda k,n=name:draw(k,n)
            beats.append(B(override[0] if override else stage,x,y,z,key,
                           'wide' if z<=1 else 'medium' if z>=2 else 'full',lid[0]!='n' and len(views)==1))
        cuts.append((ch+'_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))
    return cuts,actions

def person(k,w,x,d=1,m='idle',e='neutral',y=1150,s=None,**kw):
    return mv(k,m,w,x,y,d,s or sc_at(k.shot.stage,y),over=dict(emo=e,**kw))

def travel(k,w,x,d,y=1150,e='sad',stop=None):
    s=sc_at(k.shot.stage,y)
    xx,go=K.walk_from(k,w,s,x,d,t1=stop)
    return K.walker(k,w,xx,y,d,go,s,emo=e)

def school(k,mood='cheer',y=1140):
    K.crowd(k,[370,590,810,1030,1250,1470,1690,1910],y,sc_at(k.shot.stage,y),mood=mood)

def table(c,x=1200,y=965):
    for i in (-210,210):box(c,x+i-19,y,38,245,'955028')
    box(c,x-270,y-15,540,50,'ce8641')
    box(c,x-280,y-25,560,23,'fbd486')

def cake(c,x,y,n):
    box(c,x-62,y-58,124,58,'ef9934',15)
    oval(c,x,y-54,62,16,'ffda61')
    box(c,x-5,y-108,10,53,'fff3da',3)
    line(c,[(x,y-108),(x+2,y-116)],'492b20',4)
    K.text(c,str(n),x,y-30,28,'713529')

def grasp(k,w,x,d,y=1150,emo='sad',height=.55):
    r=person(k,w,x,d,e=emo,y=y,reach={a:(d*b,-height) for a,b in zip(M.lead(d),(.25,.08))})
    return r,lerp(*[r['hands'][a] for a in M.lead(d)],.5)

def rehand(k,w,r):
    for a in 'lr':M._hand(k.c,w,r,a)

def beach_surf(k):
    """Follow the beach plate's sloping foam line in every light."""
    import is_kit_c1 as K1
    # BH_SHORE extends behind both palms. Fade at the exposed water's edges.
    c=k.c
    c.save()
    c.push_group()
    K1.shore(k,k.shot.stage)
    c.pop_group_to_source()
    mask=F.cairo.LinearGradient(0,0,2400,0)
    for x,a in ((815,0),(935,1),(2140,1),(2240,0)):
        mask.add_color_stop_rgba(x/2400,1,1,1,a)
    c.mask(mask)
    c.restore()
