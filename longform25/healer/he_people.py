"""Healer cast. Import once per worker before constructing the height table."""
from math import sin,cos,atan2,pi,hypot
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect
PEOPLE=[]
def register(name,h,skin,hair,hc,top,kind='sweater',base='X18:adult:m',build=None,**kw):
    if name not in K.CAST: K.add(name,base)
    s=K.CAST[name]
    s.update(skin=skin,hair=hair,hair_col=hc,top=top,costume=kind,hat=None,glasses=False,
             skirt=None,scarf=None,pack=None,pants='514048',shoes='503839',sleeve=None,
             brow_col='50322c',iris='694535')
    s.update(kw)
    s['body']=dict(s['body'],height=h,**(build or {}))
    K.HEIGHT[name]=K.M(h)
    PEOPLE.append(name)
light='f2c9a4'
wide=dict(shoulder_w=.31,hip_w=.29,belly=.56,arm_thick=.09,leg_thick=.086)
register('BEN',1.71,light,'ben','49291e','2879dc','hoodie',pants='413e52',shoes='fff9f2',iris='3b7ad8')
register('OMAR',1.68,'a8714c','omar','231a17','3f9a55','hoodie',glasses=True)
for n,h in [('ROSIE',1.53),('ROSIE3',.95),('ROSIE7',1.2)]:
    proportions={
        'ROSIE3':dict(head_scale=1.37,leg_len_ratio=.268,neck=.004,shoulder_w=.211,
                      belly=.54,hip_w=.225,arm_thick=.074,leg_thick=.074),
        'ROSIE7':dict(head_scale=1.18,leg_len_ratio=.324,neck=.008,shoulder_w=.198,
                      belly=.31,hip_w=.2,arm_thick=.063,leg_thick=.061),
        'ROSIE':dict(head_scale=1)
    }
    register(n,h,'f1c7a3','puffs','593024','ee7fb0','pyjama' if n=='ROSIE3' else 'hoodie','X9:kid:f',proportions[n])
    if n=='ROSIE3':K.CAST[n]['pants']='ee7fb0'
register('BEN6',1.17,light,'ben','49291e','8fd0c0','pyjama','X7:kid:m',dict(head_scale=1.2,leg_len_ratio=.318,neck=.006,shoulder_w=.2,belly=.3,hip_w=.2,arm_thick=.064,leg_thick=.062),pants='8fd0c0',iris='3b7ad8')
register('AMARA',1.66,'a8714c','knot','302125','73d4b4','scrubs','X24:adult:f',pants='53af99')
register('PIKE',1.64,'f5cbaa','ben','fffaf0','946243','cardigan','X45:elder:m',brow_col='efe8dc')
register('VOSS',1.83,'cf9066','teacher','514846','77757b','suit',build=dict(shoulder_w=.19,hip_w=.16,belly=.01),pants='605f64')
register('IVY',1.08,'955635','afro','311d25','ffe16c','pyjama','X9:kid:f',pants='f8bc49')
register('TEO',1.22,'d79b72','curlytop','462420','e74445','stripe','X7:kid:m',pants='d44d49')
register('NIA',1.72,'8e5036','puffs','211b20','fa692b','track','X24:adult:f',pants='c14529',shoes='fff9ec')
register('COOK',1.86,'c58960','crew','3c2423','fffaf0','apron',build=wide,hat='chef')
register('WIFE',1.53,'edbb91','granny','fffaf2','ae5473','cardigan','X34:elder:f',glasses=True)
register('HUSBAND',1.69,'b37350','sidep','ddd8d2','639858','sweater','X45:elder:m')
register('HICCUP',1.74,'e7b38e','pixie','9a482d','aa5881','shirt')
K._spec.cache_clear()
SETS={'rosie_room':'bedroom:night','old_bedroom':'kids_room','track':'stadium_ground'}
def small_set(key,**kw): return SL.paint(SETS[key],**kw)
def runner(i):
    return 'X%d:adult:%s'%(100+i,'mf'[i%2]),dict(outfit='track',top=('ee6537','9d4875','479367','c73444','7b599b')[i%5],pants='493947',shoes='fffaf0')

def plaster(c,x,y,w,angle=-.23,dino=False):
    c.save(); c.translate(x,y); c.rotate(angle); c.scale(w/100,w/100)
    box(c,-50,-19,100,38,'83d781' if dino else 'e7aa78',12,2)
    box(c,-20,-17,40,34,'e5ffbc' if dino else 'ffdbab',5,0)
    for d in (-1,1):
        for X in (29,39):
            for Y in (-6,6): oval(c,X*d,Y,2,2,'47865a' if dino else 'b57b55',0)
    if dino:
        poly(c,[(-17,-4),(-9,0),(-5,-8),(0,-4),(6,-13),(16,-12),(16,-5),(9,-4),(7,11),(3,11),(2,6),(-6,6),(-7,11),(-11,11),(-11,3)],'289254',1)
        oval(c,10,-10,1.5,1.5,'211c25',0)
    c.restore()

if not hasattr(K,'_he_base'): K._he_base=K._marks,K._garment
_marks,_garment=K._he_base
def marks(c,p,t):
    _marks(c,p,t)
    who=p['_who']
    d=1 if K._theta(p)>=0 else -1
    if who=='BEN':
        week=p.get('week',0)
        plaster(c,-.46*d,.43-.09*(week%2),.43,d*(-.34 if week%2 else .26))
        plaster(c,d*(.26 if week%3 else -.12),.79,.34,-d*.27)
    if who=='COOK':
        for q in (-1,1):
            c.save();c.translate(.54*sin(K._theta(p)),.36);c.scale(q,1)
            poly(c,[(0,-.03),(.13,-.08),(.31,.04),(.42,.01),(.32,.15),(.13,.13),(0,.06)],'40232a',.018);c.restore()
def garment(c,ch,p,b,f,w,v,top,bot):
    _garment(c,ch,p,b,f,w,v,top,bot)
    if p['_back']:return
    c.save();c.translate(f*w*.4,top);c.scale(.001,.001)
    if p.get('hospital'):
        h=1000*(bot-top)
        poly(c,[(-34,0),(34,0),(59,h+34),(-59,h+34)],'fffdf4',3)
        for y in range(50,int(h),44):
            for x in (-19,17): oval(c,x,y,3,3,'a9c8bf',0)
    if p['_who']=='AMARA' or p.get('race'):
        race=p.get('race')
        box(c,-39,68,78,48,'fffef2',5,3)
        if race: label(c,'204',0,93,34)
        else:
            label(c,'20',0,82,24,'286358');label(c,'YEARS',0,103,15,'286358')
    c.restore()
K._marks,K._garment=marks,garment

def pose(who,t=0,d=1,emo=None,move='idle',line_id='',**kw):
    p=M.pose(move,t,d,who)
    if move=="drum":p.update(drumming=True,arms_front=True)
    chapter=int(line_id[1:3]) if line_id.startswith('c') else 0
    p.update(week=chapter,hospital=who=='BEN' and chapter in (6,7),race=who=='VOSS' and chapter==7,
             d=d,dino=who=='BEN' and line_id in ("c08_n6","c08_n7","c08_r2","c08_n8"))
    if who=='PIKE':p['mouth']=.78
    if emo or who=='PIKE':p['emo']=emo or 'shout'
    if who=='OMAR' and (chapter==7 or chapter==3 and line_id in ['c03_n'+str(i) for i in range(7,15)]):p['_wear']={'pack':'ee6927'}
    if who=="TEO" and chapter>1:p.update(casts="",spoons=False)
    if who=="BEN":
        p["gloves"]="lr" if chapter in (2,3,4,5) else ""
        if line_id in ("c05_n5","c05_n6","c05_r1","c05_n7","c05_r2","c05_b1"):p["gloves"]="r"
        if line_id in ("c05_n8","c05_n9"):p["gloves"]=""
        p["new"]=line_id in ("c08_n7","c08_r2","c08_n8")
        if "pull" in kw:
            u=kw["pull"];p.update(arms_front=True,elbows={"l":(-.135,-.53+.10*u)},gloves="r",motion_yaw=.32 if d>0 else -.16,mouth=.45,reach={"l":(.05 if d>0 else .026,-.67+.16*u),"r":(.165,-.37)})
    p.update(kw)
    if p['hospital']:p['_wear']=dict(p.get('_wear',{}),pants=light,shoes='96bdb0')
    if p['race']:p['_wear']=dict(p.get('_wear',{}),shoes='fff9ee')
    return p

def draw(c,who,x,floor,t=0,d=1,scale=1,pose_data=None,**kw):
    p=pose(who,t,d,**kw) if pose_data is None else pose_data
    r=K.draw(c,who,x,floor,p,t,scale)
    finish(c,r,p,t)
    return r

def cast(c,r,lab):
    _,(x,y),(u,v),_=r["arms"]["lr".index(lab)]
    h=r["h"];c.save();c.translate(x,y);c.rotate(atan2(v-y,u-x))
    K.tiny_cast(c,-.022*h,0,hypot(u-x,v-y),.046*h,False);c.restore()
    oval(c,u,v,.029*h,.029*h,K.CAST[r["who"]]["skin"],.003*h)

def finish(c,r,p,t=0):
    who=r['who'];h=r['h'];d=p.get('d',1)
    if who=="BEN":
        import he_things as T
        T.worn(c,r,p.get("gloves",""),p.get("new",False))
        if "pull" in p:T.teeth(c,r,p["pull"])
    if who=='BEN' and p.get('dino'):plaster(c,*r['knees']['l'],h*.072,-.33,True)
    if who=='PIKE' and p.get('stick',True):
        x,y=r['hands']['r' if d>0 else 'l']
        for width,col in ((.023,'412c29'),(.012,'b57948')):
            line(c,[(x,y),(x+d*h*.046,y),(x+d*h*.058,r['floor']-.012*h)],col,h*width)
        box(c,x+d*h*.058-.017*h,r['floor']-.026*h,.034*h,.026*h,'40353a',.005*h,1)
        oval(c,x,y,.03*h,.029*h,K.CAST[who]['skin'],.003*h)
    if who=='TEO':
        for lab in 'lr':
            if lab in p.get('casts','lr'): cast(c,r,lab)
            if p.get('spoons',True):
                x,y=r['hands'][lab];q=1 if lab=='r' else -1
                c.save();c.translate(x,y);c.rotate(d*(1.94+.52*cos(2*pi*t/.6+(0 if q==d else pi))) if p.get("drumming") else q*(.42+.35*sin(t*14*q)));c.scale(h/350,h/350)
                box(c,-4,-56,8,69,'bdc6c4',4,2);oval(c,0,-63,11,16,'f4fffd',2)
                oval(c,2,-61,6,10,'b9c9cb',0);oval(c,0,2,9,7,K.CAST[who]['skin'],1);c.restore()

def sheet(items,name,paint,cols=4,w=390,h=520):
    import cairo
    from PIL import Image
    W,H=w*cols,h*((len(items)+cols-1)//cols)
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s)
    for i,item in enumerate(items):
        c.save();c.translate(i%cols*w,i//cols*h);c.rectangle(0,0,w,h);c.clip()
        rect(c,0,0,w,h,'e3ede7' if i%2 else 'f5e5d9')
        paint(c,item,w,h);c.restore()
    Image.frombytes('RGB',(W,H),bytes(s.get_data()),'raw','BGRX').save('assets/cast_'+name+'.jpg',quality=93)
if __name__=='__main__':
    for j in range(0,len(PEOPLE),6):
        sheet([(n,d) for n in PEOPLE[j:j+6] for d in (1,-1)],str(j),lambda c,a,w,h:draw(c,a[0],w/2,h-18,.4,a[1],(380 if a[0]=='COOK' else 435)/K.height(a[0]),line_id='c07_n2'),cols=2 if j==12 else 4)
