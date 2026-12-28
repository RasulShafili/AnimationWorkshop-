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

# Set-owned furniture has no rig record. Sill hides Elsie's seat.
# Breakfast uses gr_prison's long bench under the entire front rank.
# Wide establishing shot looks down the whole hall. Outer seats run off both edges.
# New morning replaces the single Boris insert with the smaller front row.
WAIVE={'HEAD_EDGE':{'c04_8'},'EDGE_CUT':{'c04_5','c04_8'},'CUT_SIZE':{'c04_8'},
       'SEAT_MISSING':{'c04_8','c04_22','c04_25'},
       # Pillow insert cuts off the sleeping child's legs. He sleeps through delivery.
       'FROZEN':{'c04_5'}}
chapter='c04'
N='gr_night:night+bedroom'
E='gr_elsie+window'
I='gr_elsie+tea'
R='gr_cell:night'
sequence('n1','wednesday',(S,(1100,731,1.94)),(S,(1230,736,2.2)))
sequence('n4','little|every|morning|the dragon should',(H,(1160,616,2.05)),(N,(1130,746,2.03)),(N,(884,753,3.28)),('gr_night:day+bedroom',(930,770,3)),(H,(1150,612,2.16)))
sequence('n5','sitting|nobody|guards',(H,(1200,710,.82)),(B,(1190,771,1.53)),(B,(1200,925,3.6)),(H,(1220,525,1.96)))
sequence('n6',"that's|quick|run|everybody|nobody",(B,(1220,850,1.35)),(B,(1570,758,2.18)),(H,(1000,1090,5)),(B,(1510,748,2.55)),(H,(1200,676,1.86)),(B,(1190,831,1.1)))
sequence('f1','',(B,(1550,745,2.3)))
sequence('n8','so',(H,(1160,685,2.25)),(R,(1210,746,1.94)))
sequence('a1','',(R,(1220,550,1.55)))
sequence('n9','through|you stand',(E,(1080,704,1)),(I,'CUPS'),(E,(1430,638,3.8)))
sequence('e1','',(E,(1020,721,1.5)))
sequence('n10','she goes|scarf',(S,(1200,680,1)),(I,(1250,721,1.22)),(I,(942,796,2.66)))
sequence('n11',"she's|sixty|on",(I,(1200,803,1.16)),(I,(953,812,2.66)),(E,(1180,820,.89)),(S,(1200,700,1.81)))
sequence('n12','he|then|rest|both',(R,(1226,771,3.6)),(R,(1050,746,1.71)),(R,(1080,738,1.69)),(R,(1840,875,1.79)),(R,(1200,770,.87)))

def sailor(who,count):
    def draw(c,x,y,t,k):
        if who=='wool':
            T.buried_omar(c,x+22,y+18,1.04)
            return
        q.S.rider(c,who,x,y,t,k)
        if count:
            x,y=-20,-225
            q.poly(c,[(x-88,y),(x+88,y),(x+108,y+109),(x-101,y+108)],'ba8151',5)
            oval(c,x,y,90,23,'563529',5)
            for j in range(7):
                T.prop(c,'letter',x-58+19*j,y-12-8*(j%3),.76,.19*(j-3),view='back')
            q.poly(c,[(x-91,y),(x,y+13),(x+91,y),(x+102,y+92),(x-102,y+92)],'dba766',4)
            line(c,[(x-90,y+10),(x,y+24),(x+90,y+10)],'87512f',7)
            for j in range(2):
                u=(t*.66+j*.5)%1
                T.prop(c,'letter',x-21+42*u,y-23-159*sin(pi*u),.81,2*u-1,view='back')
    return draw

def play_scene(s,n):
    with Frame(s) as f:
        p=f.p
        def on(w,x,d=1,e='worried',y=1110,**kw):
            f.on(w,at=(x,y),d=d,emo=e,**kw)
        if n in (1,2,26,32):
            f.opts.update(boat='swan',ride=dict(crew=[sailor('BEN',0),sailor('wool' if n==32 else 'OMAR',20 if n==2 else 9 if n==1 else 0)]))
            if n==26:
                f.opts.update(x=440+1440*(1-abs(2*p-1)))
                f.opts['ride'].update(d=1 if p<.5 else -1,scale=.72)
        elif n in (3,7):
            def read(c):
                off=n==7 and p>.55
                pose=f.pose('BORIS',1,'smile' if off else 'focused')
                pose.update(look=(.6,.8),glasses=not off,reach=dict(l=(-.22,-.48 if off else -.42)))
                r=T.carry(c,'BORIS','page',1110,1110,f.t,scale=s.scale(1110),p=pose,reply=n==7)
                if off:
                    x,y=r['hands']['l']
                    for d in (-1,1):oval(c,x+21*d,y+25,18,18,'adcacb',4)
                    line(c,[(x-4,y+25),(x+4,y+25)],'433730',4)
                return r
            f.actor('BORIS',1110,read)
        elif n in (4,5,6):
            f.opts.update(pillow=sin(pi*p) if n==5 else 0,reply=n==6,page=n==4)
            f.actor('BOY',1038,lambda c:M.draw(c,'lie' if n==6 else 'sleep','BOY',seat=(1110,820),scale=1.49,t=f.t,over=C.wardrobe('BOY','base','dry')))
            f.put(1041,lambda c:box(c,1080,739,588,119,'7bb8ab',43,5))
            if n==5:
                def deliver(c):
                    x=602+296*ramp(p,0,.69)
                    c.save();c.translate(x,816);c.scale(1,.5)
                    T.page(c,0,0,2.1);c.restore()
                    gx=x-55-390*ramp(p,.69,1)
                    T.place(c,gx,833,1.78,2.23)
                    T.palm(c);T.grip(c);c.restore()
                f.put(1034,deliver)
            if n==6:
                def reply(c):
                    T.page(c,769,760,3,True)
                    T.place(c,664,790,1.44,1.47);T.palm(c,'995a38','9dcc8b');T.grip(c,'995a38');c.restore()
                    line(c,[(745,725),(755,698),(774,719),(792,698),(800,726)],'cc872c',6)
                f.put(1170,reply)
        elif n in (8,11):
            f.crowd('read')
            if n==11:
                on('GUARD2',1090,y=1220)
                on('GUARD4',1370,-1,y=1220)
        elif n in (9,10):
            for w,a in [('BORIS','bench_l'),('TINA','bench_r')]:
                f.seat(w,a,emo='smile',over=dict(look=(0,.7)))
            def share(c):
                x=1200-89*ramp(p,.2,.8) if n==10 else 1200
                T.prop(c,'letter',x,911,2.42,open=1)
                if n==10:
                    T.place(c,x+114,944,1.63,-.47)
                    line(c,[(67,77),(223,229)],'504538',40)
                    T.palm(c,'eab284','504538')
                    for j in range(3):
                        T.finger(c,[(7,8+j*6),(-11,4+j*7),(-7,9+j*7)],8,'eab284')
                    T.finger(c,[(4,-5),(-21,-16),(-44,-28)],10,'eab284')
                    c.restore()
            f.put(1220,share)
        elif n in (12,13,15,17,18):
            if n==12:f.carry('BEN','letters',(1030,1110),count=9,emo='smile')
            def lace(c,r):
                x,y,h=r['head']
                if n==12:return
                X,Y=r['hands']['l']
                T.finger(c,[(X,Y),(X-4,Y-32)],13)
                px,py=x+20,y+1.61*h
                q.poly(c,[(px-20,py),(px+18,py),(px+16,py+29),(px,py+37),(px-18,py+30)],'544b46',3)
                line(c,[(px-17,py+5),(px+15,py+5)],'dad2bc',4)
                a=f.t*8
                for pts in [[(X+5,Y-19),(X,Y-15),(X-11,Y-16),(X-12,Y-20)]+[(X-9-j*3+sin(a+j*.21)*j*2,Y-22-j*3+sin(a+1.57+j*.21)*j*2) for j in range(25)],
                            [(px+49*sin(j*.092)+5*sin(a)*j/20,py+3+j*3-22*sin(j*.17)) for j in range(21)]]:
                    for col,w in [('422f24',11),('fff5da',7)]:line(c,pts,col,w)
            pose=dict(lean=.048*sin(f.t*3))
            if n!=12:pose.update(reach={'l':(-.235,-.52+.03*sin(f.t*8))},arms_front=True)
            f.seat('FINCH','bench_r',emo='confident',after=lace,over=pose)
        elif n==14:
            def wet(c,r):
                for X in (957,1042):
                    oval(c,X,1106,35,5,'789ea6',2)
                    box(c,X-17,1069,34,32,'515356',8,2)
                    for j in range(3):
                        for d in (-1,1):oval(c,X+d*13,1076+j*8,2,2,'dedace')
                    q.poly(c,[(X-8,1095),(X-9,1077),(X-25,1067),(X-12,1061),(X+7,1073),(X+8,1094)],'99928a',2)
                    oval(c,X+20,1092+14*((p*3)%1),2,4,'b4f1ff')
            on('BEN',1000,after=wet)
        elif n==16:
            def chalk(c):
                T.rect(c,800,420,800,530,14,'344c48','9c6238',26)
                u=min(5.999,p*6)
                T.text(c,1200,675,'365' if u%1<.72 or u>=5 else '364',465,210+45*max(0,1-4*(u%1)),'f6ead4')
                for j in range(int(u)+1):
                    line(c,[(1010+j*74,822),(998+j*74,822+73*ramp(u-j,0,.29))],'fff5dc',12)
            f.put(1210,chalk)
        elif n==19:f.carry('ARTHUR','letter',(1120,1110),emo='focused')
        elif n in (20,21):
            f.carry('BEN','letter',(830 if n==21 else 1030,1110),emo='smile',open=1)
            on('ARTHUR',1610 if n==21 else 1400,-1,'focused',over=dict(look=(-.6,-.5*ramp(p))))
        elif n==23:q.CUPS(f)
        elif n in (22,24,25,31):
            on('BEN',1430,-1,'worried',1054)
            if n!=31:
                f.actor('ELSIE',920,lambda c:M.draw(c,'sit','ELSIE',seat=(649,730),scale=.78,t=f.t,over={**C.wardrobe('ELSIE'),'emo':'smile',**s._face('ELSIE',{})({})}))
            else:
                for i in range(6):
                    f.put(1250,lambda c,i=i:T.scarf_line(c,270+38*i,980+49*i,2090-42*i,987+49*i,34,0,1.22))
                    if i<5:
                        x=2090-42*i if i%2 else 270+38*i
                        f.put(1251,lambda c,i=i,x=x:T.scarf_line(c,x,983+49*i,x+(38 if i%2==0 else -42),1032+49*i,0,0,1.2))
        elif 27<=n<=30:
            def cabinet(c):
                T.rect(c,1050,691,464,405,14,'97553b','493124',8)
                T.rect(c,1074,718,416,334,8,'50322a')
                for j in range(3):
                    T.rect(c,1089,758+89*j,376,74,13,('cc9542','fff1c8','833f5c')[j])
                a=ramp(p,0,.71) if n==27 else 1
                w=419-380*a
                T.rect(c,1492-w,715,w,357,6,'af6c49','583c27',7)
                oval(c,1517-w,887,13,13,'ebbc59',3)
            f.put(1155,cabinet)
            u={27:.05,28:.19,29:.4+.6*p,30:1}[n]
            def wool(c,r):
                x,y=r['hands']['r']
                if n==27 and p<.59:return
                T.scarf_line(c,x,y,1120,982,30,0,1.4)
                if n==30:
                    line(c,[(x-39,y-30),(x+44,y+35)],'63452a',11)
                    line(c,[(x+12,y+46),(x+68,y-104+26*sin(f.t*6))],'f4d599',9)
                for j in range(3):T.scarf_pile(c,1120+216*j,1150,u if n!=30 else .34,1.3)
            on('ELSIE',850,1,'smile',1185,after=wool,over=dict(reach=dict(r=(.24,-.54+.07*sin(7*f.t)))))
            on('BEN',1760,-1,'worried',1185)
        else:
            u={33:0,34:.22*ramp(p),35:.22+.78*ramp(p,0,max(.25,1-1.5/s.length)),36:1,37:1}[n]
            q.scarf_turns(f,u)
            def support(c,r):
                a=s.rigs['ARTHUR']['hands']['l']
                b=r['hands']['r']
                T.scarf_line(c,*b,*a,43,0,1.3)
                for x,y in (a,b):oval(c,x,y,12,10,T.BEN,2)
            on('BEN',850,1,'soft smile',1141,after=support)
            if n==36:
                f.put(1130,lambda c:T.scarf_line(c,1990,821,2200,710+279*ramp(p,0,.75),48,0,1.55))
