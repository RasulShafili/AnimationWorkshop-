"""Monday and the night count."""
from filmkit import core
import gr_kit as q
from gr_kit import Frame,T,P,S,box,oval,line,ramp,sin,pi
CUTS=[]
B,A,W='BEN','ARTHUR','WARDEN'
H,C,D='gr_hall+breakfast','gr_cell:night','gr_corridor:night'
V=C+'+window'
R='gr_sea+moon'
def seq(lid,keys,views,*words):
    beats=[]
    for i,(key,v) in enumerate(zip(keys,views)):
        name='c08_'+lid+'_%02d'%(i+1)
        globals()[name]=play
        dlg=lid[0]!='n'
        if isinstance(v,str):b=q.reprise(key,name,v)
        else:b=q.cut(key,name,v,'close' if dlg else 'medium',dlg and len(keys)==1,push=True)
        beats.append(b)
    CUTS.append(('c08_'+lid,beats,[(w,(i+1)/len(beats)) for i,w in enumerate(words)]))

def hatch(c):
    for y in (165,799):
        box(c,300,y,1830,274,'283442',12,9)
        for x in range(430,2150,138):oval(c,x,y+(246 if y<400 else 26),10,10,'647581',4)

def sleepers(f):
    def bed(c):
        for j,w in enumerate((B,A)):
            x=865+670*j
            box(c,x-314,747,624,234,'593e36',17,7)
            box(c,x-298,605,590,225,'ffebd3',75,6)
            c.save();c.rectangle(x-200,437,400,353);c.clip()
            p=f.pose(w,1 if not j else -1,'holding')
            p.update(no_shadow=True,blink=j,look=(1,-.3))
            q.K.draw(c,w,x,1100,p,f.t,1.23)
            c.restore()
            box(c,x-309,755,618,345,'507d74',36,9)
            box(c,x-308,746,616,72,'b5d0bd',24,6)
        P.clock(c,1210,649,94,3,0)
    f.put(1400,bed)

def memory(f,z):
    def draw(c):
        box(c,460,77,1580,1050,'996448',22)
        box(c,520,128,1460,942,'384c60',13)
        for x in range(550,1900,176):
            box(c,x,620,154,349,'293343')
            for y in (662,778):box(c,x+35,y,37,62,'ffc879',4)
        box(c,1200,107,40,1060,'714639')
        box(c,467,872,1580,100,'b87c4f')
        for j in range(9):
            k=ramp(z*9-j)
            if k:line(c,[(1220+13*j,540),(1220+13*j-12*k,540+58*k)],'fff1d3',9)
        p=dict(emo='worried',look=(1,-.2),_outfit=dict(hair='pixie',hair_col='362323',skin='a66a48',top='cf8352',costume='sweater'),
               reach=dict(r=(.25+.18*z,-.81+.06*(z*9%1))))
        q.K.draw(c,'BOY',1080,975,p,f.t,1.94)
    f.put(1550,draw)

def play(s):
    with Frame(s,suitcase=False) as f:
        i=int(s.shot.action[-2:]);l=f.id[4:];u=f.p
        if l=='n1':
            if i==4:
                f.on(B,at=(1040,1040),emo='holding',over=dict(look=(1,-1)))
                return
            f.seat(B,'bench_l',emo='holding',over=dict(look=(1,-.35 if i==3 else .35),reach=dict(r=(.33,-.41))))
            def meal(c):
                oval(c,850,892,107,31,'e5d9b9',5)
                oval(c,850,886,89,19,'b3773e',3)
                if i==1:
                    x=1450-940*u
                    box(c,x,874,174,66,'fff1dd',4,6)
                    line(c,[(x,874),(x+87,926),(x+174,874)],'865943',5)
            f.put(1182,meal)
            if i==2:f.walk('TINA',(1920,1040),(1420,1040),t0=0,emo='worried')
            if i==3:f.on('TINA',at=(1420,1040),d=-1,emo='worried',over=dict(look=(-1,.4),lean=-.13*ramp(u),reach=dict(l=(-.24,-.66),r=(-.15,-.64))))
        elif l=='n3':q.BARS(f,ramp(u,.12,.9),False)
        elif l=='n4' and i==1:
            q.LAMP(f);f.opts.update(open=1)
        elif l in ('b1','n4','a1','b2','a2'):
            f.opts.update(open=1)
            f.on(B,at=(1010,1040),emo='worried' if l!='b2' else 'holding',
                 over=dict(look=(1,-.3),lean=.16*(1-u) if l=='b1' else 0))
            def rail(c,r):
                x,y=r['hands']['r']
                line(c,[(x,884),(x,y),(1718,y),(1718,824)],'333946',24)
                line(c,[(x,884),(x,y),(1718,y),(1718,824)],'879398',15)
                oval(c,x,y,19,16,'efbe9a',3)
                for j in range(3):line(c,[(x-10+j*8,y),(x-10+j*8,y+12)],'bb8262',2)
            f.on(A,at=(1450,1020),d=-1,emo='holding' if l!='a2' or u<.55 else 'soft smile',
                 after=rail,over=dict(look=(-1,-.72 if l=='n4' else .05),reach=dict(l=(-.35,-.76),r=(.35,-.47))))
        elif l=='n6':
            if i==1:q.BARS(f,1-ramp(u,.04,.72),False)
            else:
                def omar(c,x,y,t,k):
                    v=u*2%1
                    bite=ramp(v,.02,.45)-ramp(v,.59,.96) if i==3 else 0
                    r=q.M.draw(c,'sit','OMAR',x,y+110*k,t,1,k,seat=(x,y),
                               over=dict(emo='worried',face_yaw=.48,reach=dict(r=(.24-.11*bite,-.43-.23*bite)),look=(-.8,.2)))
                    if i==3:
                        a,b=r['hands']['r']
                        if v<.69:T.toast(c,a,b-24,.94-.65*ramp(v,.44,.68))
                        if u<.5:T.toast(c,x-95,y-90,.92)
                f.opts.update(x=1200+680*ramp(u) if i==4 else 1200)
                q.SWAN(f,(None,omar),rate=6 if i==4 else 0,wake=.55 if i==4 else 0)
                f.put(803,lambda c:P.crag(c,490,1032,760,537))
        elif l=='n7':
            if i==2:
                n,p=q.count_at(f.id,s.t)
                def counter(c,t):
                    T.place(c,0,0,8)
                    T.palm(c,T.HOLT,'8e8888')
                    T.clicker(c,0,0,n,p)
                    T.grip(c,T.HOLT,-16,10)
                    T.finger(c,[(26,3),(21,-15),(9,-25+4*p),(-7,-23+4*p)],11,T.HOLT)
                    c.restore()
                q.insert(f,counter)
            elif i==3:f.walk(W,(1790,1090),(1200,1090),emo='holding',t0=0)
            else:
                sleepers(f)
                if i==4:f.put(1500,hatch)
        elif l in ('b3','b4','n9'):
            f.on(B,at=(1000,1060),emo='worried' if l=='b3' else 'holding',over=dict(look=(1,-.45)))
            if l!='n9':f.put(1500,hatch)
        elif l=='w1' and i==2 and u>.55:
            memory(f,(u-.55)/.45)
        else:
            f.lantern(880,560)
            f.on(W,at=(1200,1090),d=-1,emo='soft smile' if l=='w1' and i==1 and u>.35 else 'holding',
                 over=dict(look=(-1,-.57 if l=='w3' and i==1 else .23+.22*u),lean=-.04*sin(pi*u),
                           mouth=core.speaking(s.shot,s.t)))

seq('n1',[H,H,H,'gr_cell'],[(915,862,3.84),(1200,694,.97),(1100,590,1.54),(1200,488,1.24)],'nobody sits','they think','but then')
seq('n3',[V],['BARS'])
seq('b1',[C],[(1180,638,2.05)])
seq('n4',[V,C],['LAMP',(1270,646,1.93)],"he's got")
seq('a1',[C],[(1430,567,3.38)])
seq('b2',[C],[(965,587,3.36)])
seq('a2',[C],[(1430,573,3.44)])
seq('n6',[V,R,R,R],['BARS',(1200,669,.87),(1320,682,2.43),(1370,722,.95)],'behind the','he eats','then he')
seq('n7',[C,D,D,C],[(1000,653,2.52),'CLICK',(1470,963,1.87),(1200,633,1.32)],'click','warden',"she's counting")
seq('b3',[C+'+reverse'],[(965,621,2.84)])
seq('w1',[D,D],[(1200,640,2.03),(1215,568,3.12)],'he said')
seq('b4',[C+'+reverse'],[(970,615,3.25)])
seq('w2',[D],[(1080,575,2.77)])
seq('n9',[C],[(1180,458,1.25)])
seq('w3',[D,D],[(1170,610,2.17),(1190,584,3.43)],"it isn't")

WAIVE={
    # A deliberate overhead crop on Ben's open hand, letter and bowl.
    'HEAD_EDGE':{'c08_n1_01'},
    # Arthur looks left to Ben but refuses to let go of the bed on his right.
    'ARM_DIR':{'c08_b1_01','c08_n4_02','c08_a1_01','c08_a2_01'},
    # Hard cut on "counted" to Holt aged nine. BOY supplies the child rig.
    'POP':{'c08_w1_02'},
}
