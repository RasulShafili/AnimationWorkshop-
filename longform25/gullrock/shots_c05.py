from math import sin,pi
import gr_kit as q
from gr_kit import T,M,K,C,Frame,ramp,box,line,oval
CUTS=[]
def sequence(lid,words,*shots):
    beats=[]
    for stage,view in shots:
        i=sum(len(b) for _,b,_ in CUTS)+len(beats)+1
        name=f'{chapter}_{i}'
        globals()[name]=lambda s,n=i:play_scene(s,n)
        beats.append(q.reprise(stage,name,view) if isinstance(view,str) else
                     q.cut(stage,name,view,dlg=not lid.startswith('n'),push=True))
    cues=[(w,(j+1)/len(shots)) for j,w in enumerate(words.split('|') if words else [])]
    CUTS.append((chapter+'_'+lid,beats,cues))

S='gr_sea+moon'
H='gr_hall'
B=H+'+breakfast'

WAIVE={
    'HEAD_EDGE':{'c05_1'}, # hall rows intentionally continue offscreen on both sides
    'SEAT_MISSING':{'c05_1'}, # long continuous hall bench painted by gr_prison
    'FEET_OFF_FLOOR':{'c05_13'}, # guard stands in front of near bedpost outside central aisle
    # Kit stair cycle plants each foot on a separate tread above the depth plane.
    'FLOATING':{'c05_4'}, 'WALK_IN_PLACE':{'c05_4'}}
chapter='c05'
R='gr_cell:day'
D=R+'+reverse'
G='gr_corridor:day'
sequence('n1',"she's",(H,(1200,706,.82)),(B,(810,1050,4.9)))
sequence('n2','stairs|peas|she\'s',(H,(1220,813,3.42)),(H+'+stairs',(584,511,1.01)),(B,(1200,920,3.77)),(H,(1190,634,2.64)))
sequence('w1','',(B,(1040,701,1.36)))
sequence('b1','',(B,(794,666,2.73)))
sequence('w2','',(B,(1260,553,2.76)))
sequence('n3','there|under',(G,(1180,718,1.02)),(R,(420,865,2.32)),(D,(1170,568,2)))
sequence('n5',"and|they ask|he says",(R,(930,746,1.1)),(R,(384,875,2.75)),(R,(1335,764,1.15)),(R,(1520,631,3)))
sequence('n6',"he's|it rustles",(G,(1070,741,1.42)),(G,(1330,755,2.15)),(G,(1530,878,4.3)))
sequence('f1','',(G,(1520,650,2.35)))
sequence('n7',"he's practicing for|he's practicing how",(H,'BOARD'),(D,(873,677,2.7)),(D,(1310,736,1.05)))
sequence('n8','for|then|and he tries',(D,'DOOR'),(D,(1370,526,4.1)),(D,(925,677,3.48)),(D,(1200,745,1.56)))
sequence('a1','',(D,(1350,602,1.99)))
sequence('b2','',(D,(1650,628,2.9)))
sequence('a2','',(D,(1120,637,3)))
sequence('n9','and tonight',(D,(1380,649,1.96)),(S,(1200,708,1.95)))

def play_scene(s,n):
    with Frame(s) as f:
        p=f.p
        def on(w,x,d=1,e='worried',y=1110,**kw):
            f.on(w,at=(x,y),d=d,emo=e,**kw)
        if n==12 or 22<=n<=31:
            def handle(c):
                # The lower rail travels with the panel, within Arthur's reach.
                X=1245-528*f.opts.get('door_open',0)
                T.rect(c,X-12,638,24,139,6,'d49648','3c291e',6)
            f.put(311,handle)
        if n==1:
            f.crowd('read')
            on('WARDEN',1250,-1,'angry',1190,over=dict(look=(-.65,.84)))
        elif n in (2,7,8,9):
            stroke=.5-.5*sin(f.t*4)
            arms=dict(reach=dict(l=(-.12-.15*stroke,-.48),r=(.12+.15*stroke,-.48))) if n==8 else {}
            f.seat('BEN','bench_l',emo='worried',over=dict(look=(.7,-.5),**arms))
            on('WARDEN',1270,-1,'angry',1150,over=dict(look=(-.85,.44)))
        elif n==3:
            def keys(c):
                T.click_hand(c,1110,837,27 if p>=.32 else 26,sin(pi*ramp(p,.1,.55)),2.25)
                T.place(c,1330,746,2.32,-1.64)
                T.palm(c,T.HOLT,'203b32');T.grip(c,T.HOLT);c.restore()
                T.prop(c,'keys',1330,788,2.3,angle=.19*sin(6*f.t))
            f.put(1200,keys)
        elif n==4:f.stairs('WARDEN',seconds=s.length/9,emo='focused')
        elif n==5:
            def peas(c):
                oval(c,1200,926,210,87,'fff4db',6)
                for i in range(6):
                    oval(c,1080+i*46,920+(47*(1-ramp(p)) if i==5 else 0),18,17,'79a743',3)
                y=942+47*(1-ramp(p))
                for i in (-1,0,1):line(c,[(1310+11*i,y),(1310+11*i,y+40)],'a3bcca',6)
                line(c,[(1299,y+40),(1321,y+40),(1310,y+40),(1310,y+235)],'a3bcca',10)
            f.put(1220,peas)
        elif n==6:f.carry('WARDEN','clicker',(1110,1110),emo='focused',n=212,press=abs(sin(f.t*6)))
        elif n==10:
            f.opts.update(open=ramp(p,.59,1))
            for i,w in enumerate(C.GUARDS):
                if not i:f.carry(w,'bread',(490+110*p,1180),emo='smile')
                else:f.walk(w,(300+i*450,1080),(640+i*260,1080),emo='focused')
        elif n in (11,13,14,15,16):
            lift=122*(ramp(p) if n==13 else 1)
            def bed(c):
                T.rect(c,22,812,672,103,5,'563c30')
                for j in range(9):T.rect(c,42+j*72,828,54,72,5,'ac7958')
                if n==11:
                    for j in range(6):T.letters(c,80+j*92,851,1.02,10)
                    T.prop(c,'letter',630,849,1)
                else:
                    oval(c,345,865,63,22,'795541',5)
                    oval(c,345,865,56,17,'b4825e',0)
                h=60+42*ramp(p,0,.42) if n==11 else 48+lift
                T.rect(c,24,805-h,680,98,24,'eadab5','433831',7)
                for i in range(7):T.rect(c,50+92*i,828-h,56,12,5,'c8b593',None)
            f.put(996,bed)
            if n>=13:
                for w,x,d,y in [('GUARD2',182,1,1040),('GUARD3',742,-1,1060),('GUARD4',1130,-1,1130),('GUARD1',2190,-1,1150)]:
                    reach={}
                    if w in ('GUARD2','GUARD3'):
                        h=K.height(w,s.scale(y))
                        reach['r' if d==1 else 'l']=(.21*d,max(-.62,(794-lift-y)/h))
                    on(w,x,d,'focused',y,over=dict(arms_front=bool(reach),reach=reach,look=((.8,-.32) if n>=15 and w in ('GUARD3','GUARD4') else (.5*d,.63))))
                on('ARTHUR',1520,-1,'holding',1060)
                f.put(939,lambda c:T.scarf_pile(c,1920,899,1,1.55))
        elif n==12:
            on('BEN',935,1,'scared',1030)
            on('ARTHUR',1550,-1,'focused',1030)
            f.opts.update(door_open=.22*ramp(p))
        elif 17<=n<=20:
            f.opts.update(open=1)
            x={17:805+425*p,18:1230+224*p,19:1454+66*p,20:1520}[n]
            def rustle(c,r):
                X,Y,H=r['head']
                if n in (18,19,20):
                    T.prop(c,'letter',X+H*.78,Y+H*2.38,.62,angle=.23+.055*sin(s.t*14),view='back')
            on('FINCH',x,1,'confident',1100,move='walk' if n<20 else 'idle',
               travel=False,after=rustle,t=s.t if n==20 else (x-805)/(M.pose('walk',1,1,'FINCH')['travel']*K.height('FINCH',s.scale(1100))),over=dict(look=(-.84,0),ra=(22+51*ramp(p,.51,.82),32-24*ramp(p,.51,.82))) if n==20 else dict(look=(.9,.1)))
        elif n==21:q.BOARD(f)
        elif n==24:
            # Match the kit's root curve to the walk cycle in distance.
            v=M.pose('walk',1,1,'ARTHUR')['travel']*K.height('ARTHUR',1.13)
            f.t=198*ramp(p,0,.42)/v
            q.DOOR(f)
            on('BEN',1640,-1,'worried',1040,over=dict(look=(-.88,.05)))
        elif n==25:
            def sleeve(c):
                T.place(c,1398-22*ramp(p),527,1.98)
                T.palm(c,'ba8057' if p<.5 else 'ffd3ad','785032' if p<.5 else 'af8041')
                T.grip(c,'ba8057' if p<.5 else 'ffd3ad')
                c.restore()
            f.put(1110,sleeve)
        elif n==32:
            def list_work(c,x,y,t,k):
                q.S.rider(c,'BEN',x,y,t,k)
                h=106+15*ramp(p)
                T.rect(c,x+32,y-163,169,h,4,'ffe8bd','553c31',4)
                for i in range(5):line(c,[(x+58,y-142+16*i),(x+167,y-142+16*i)],'98765c',4)
                T.text(c,x+99,y-195+h,'43',85,48)
            f.opts.update(boat='swan',ride=dict(crew=[list_work,'OMAR']))
        else:
            
            x={22:860,23:732,26:930,27:930+156*sin(pi*p)}.get(n,1110)
            arms={}
            if n==27:
                # A second approach. Reach, slide toward the jamb and release.
                x=930+203*ramp(p,0,.27)-203*ramp(p,.74,1)
                slide=.137*sin(pi*ramp(p,.27,.74))**2
                f.opts.update(door_open=slide)
                h=K.height('ARTHUR',s.scale(1012))
                u=ramp(p,.07,.27)-ramp(p,.74,.9)
                arms=dict(reach=dict(r=((112-528*slide)/h,-.37-.22*u)),arms_front=True)

            gait={}
            if n==27 and (p<.27 or p>.74):
                gait=dict(move='walk',travel=False,t=(x-930)/(M.pose('walk',1,1,'ARTHUR')['travel']*K.height('ARTHUR',s.scale(1012))))
            on('ARTHUR',x,1,'laugh' if n==26 and p>.3 else 'smile',1012,over=dict(look=(.8,0),**arms),**gait)
            on('BEN',1640,-1,'worried',1040,over=dict(look=(-.88,.05)))
