import json,csv,random,math
from collections import defaultdict,Counter
key=json.load(open('KEY_do_not_open.json'));S={s['id']:s for s in json.load(open('sample.json'))}
R=list(csv.DictReader(open('thumbs_coded_locked.csv')))
for r in R:
    s=S[key[r['id']]];r.update(vid=s['id'],hit=int(s['kind']=='hit'),x=s['x'],ch=s['cid'],chn=s['ch'],t=s['t'],v=s['v'],med=s['med'],d=s['d'],k=s['k'])
random.seed(7)
C=defaultdict(list)
for r in R:C[r['ch']].append(r)
mix={c:l for c,l in C.items() if 0<sum(r['hit'] for r in l)<len(l)}
def within(f):
    # MH risk difference: each channel weighted n1*n0/n over feature split ; exact stratified variance
    a=b=0;num=den=var=0;chs=0
    for l in mix.values():
        n=len(l);h=[r for r in l if r['hit']];fl=[r for r in l if not r['hit']]
        hp=sum(f(r) for r in h);fp=sum(f(r) for r in fl);m=hp+fp
        a+=hp*(len(fl)-fp);b+=fp*(len(h)-hp)
        if 0<m<n:
            chs+=1;num+=hp-m*len(h)/n;den+=m*(n-m)/n
            var+=len(h)*len(fl)*m*(n-m)/(n*n*(n-1))
    rd=100*num/den if den else 0;z=num/math.sqrt(var) if var else 0
    return a,b,rd,math.erfc(abs(z)/2**.5),chs
def raw(f):
    A=[r['hit'] for r in R if f(r)];B=[r['hit'] for r in R if not f(r)];n,m=len(A),len(B)
    if not n or not m:return None
    p,q=sum(A)/n,sum(B)/m;P=(sum(A)+sum(B))/(n+m);z=(p-q)/math.sqrt(P*(1-P)*(1/n+1/m))
    return n,100*p,100*q,math.erfc(abs(z)/2**.5)
F={}
for k in 'contrast number impossible power_visible other_reaction girl_romance question'.split():F[k]=lambda r,k=k:r[k]=='1'
for k in 'text_role hero_size hero_emotion setting bright main_colour head style'.split():
    for v,_ in Counter(r[k] for r in R).most_common():F[k+'='+v]=lambda r,k=k,v=v:r[k]==v
W=lambda r:int(r['words'])
F.update({'words=0':lambda r:W(r)==0,'words 1-2':lambda r:1<=W(r)<=2,'words 3-4':lambda r:3<=W(r)<=4,'words 5+':lambda r:W(r)>=5,'words 7+':lambda r:W(r)>=7})
for i in range(4):F['faces=%d'%i]=lambda r,i=i:int(r['faces'])==i
F['faces 4+']=lambda r:int(r['faces'])>=4
F['instant=5']=lambda r:r['instant']=='5';F['instant<=3']=lambda r:int(r['instant'])<=3
for w in '2345':F['want=%s'%w]=lambda r,w=w:r['want']==w
F['want>=4']=lambda r:int(r['want'])>=4
if __name__=='__main__':
    print('videos',len(R),'hits',sum(r['hit'] for r in R),'channels',len(C),'mixed',len(mix),'videos in mixed',sum(map(len,mix.values())),'hits there',sum(r['hit'] for l in mix.values() for r in l))
    print('%-24s %4s %6s %6s %6s %6s | %5s %5s %6s %6s %3s'%('feature','n','with','wout','diff','p','H>F','F>H','rd','p','ch'))
    o=[]
    for k,f in F.items():
        w=raw(f)
        if w and w[0]>=8:o.append((k,w,within(f)))
    for k,w,i in o:
        fl=('SOLID' if w[0]>=30 and abs(w[1]-w[2])>=10 else '')+(' +within' if w[0]>=30 and abs(w[1]-w[2])>=10 and i[2]*(w[1]-w[2])>0 and i[3]<.05 else '')
        print('%-24s %4d %6.1f %6.1f %+6.1f %6.3f | %5d %5d %+6.1f %6.3f %3d %s'%(k,w[0],w[1],w[2],w[1]-w[2],w[3],i[0],i[1],i[2],i[3],i[4],fl))
    print('tests',len(o))
    def auc(k):
        H=[int(r[k]) for r in R if r['hit']];L=[int(r[k]) for r in R if not r['hit']]
        a=sum((h>l)+.5*(h==l) for h in H for l in L)/len(H)/len(L)
        w=t=q=0
        for l in mix.values():
            for h in l:
                for g in l:
                    if h['hit'] and not g['hit']:
                        q+=1;w+=int(h[k])>int(g[k]);t+=int(h[k])==int(g[k])
        return a,(w,t,q-w-t,q,(w+.5*t)/q)
    for k in('want','instant','words','faces'):print(k,'AUC %.3f'%auc(k)[0],'within win/tie/lose/pairs/auc',auc(k)[1])
    print({k:Counter(r['hit'] for r in R if r['want']==k) for k in '12345'})
