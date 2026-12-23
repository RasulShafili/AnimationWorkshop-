from rvT_an import *
import subprocess,hashlib
# exact-ish within-channel permutation p + channel bootstrap + split half
print('unmixed channel hits',sum(r['hit'] for c,l in C.items() if c not in mix for r in l),'mixed base',sum(r['hit'] for l in mix.values() for r in l)/sum(map(len,mix.values())))
ps=sorted((within(f)[3],k) for k,f in F.items() if raw(f) and raw(f)[0]>=8);n=len(ps)
print('BH q:',[(k,round(p,4),round(min(ps[j][0]*n/(j+1) for j in range(i,n)),3)) for i,(p,k) in enumerate(ps[:14])])
def rd(chs,f):
    num=den=0
    for l in chs:
        n=len(l);m=sum(f(r) for r in l);H=sum(r['hit'] for r in l)
        num+=sum(f(r) for r in l if r['hit'])-m*H/n;den+=m*(n-m)/n
    return 100*num/den if den else 0
Ls=list(mix.values());half=Ls[:];random.shuffle(half);A,B=half[::2],half[1::2]
F['contrast&reaction']=lambda r:r['contrast']=='1' and r['other_reaction']=='1'
F['contrast no reaction']=lambda r:r['contrast']=='1' and r['other_reaction']=='0'
F['reaction no contrast']=lambda r:r['contrast']=='0' and r['other_reaction']=='1'
F['neither']=lambda r:r['contrast']=='0' and r['other_reaction']=='0'
F['contrast&number']=lambda r:r['contrast']=='1' and r['number']=='1'
F['contrast,no number']=lambda r:r['contrast']=='1' and r['number']=='0'
F['number,no contrast']=lambda r:r['contrast']=='0' and r['number']=='1'
F['calm&contrast']=lambda r:r['contrast']=='1' and r['hero_emotion']=='calm'
F['calm no contrast']=lambda r:r['contrast']=='0' and r['hero_emotion']=='calm'
F['calm|smug']=lambda r:r['hero_emotion'] in('calm','smug')
F['smug&reaction']=lambda r:r['hero_emotion']=='smug' and r['other_reaction']=='1'
F['calm&reaction']=lambda r:r['hero_emotion']=='calm' and r['other_reaction']=='1'
F['smug&huge']=lambda r:r['hero_emotion']=='smug' and r['hero_size']=='huge'
F['huge no contrast']=lambda r:r['contrast']=='0' and r['hero_size']=='huge'
F['blue main&bright']=lambda r:r['main_colour']=='blue' and r['bright']=='bright'
F['impossible&contrast']=lambda r:r['contrast']=='1' and r['impossible']=='1'
for k in ['contrast','number','text_role=number','other_reaction','hero_emotion=calm','setting=other','main_colour=brown','main_colour=pink','main_colour=green','main_colour=purple','style=flat','text_role=twist']+list(F)[-16:]:
    f=F[k];b=sorted(rd(random.choices(Ls,k=len(Ls)),f) for _ in range(2000));w=raw(f);i=within(f)
    print('%-22s n%4d raw %5.1f/%5.1f within %+6.1f p%.3f CI[%+.0f,%+.0f] halves %+.0f %+.0f'%(k,w[0],w[1],w[2],i[2],i[3],b[50],b[1949],rd(A,f),rd(B,f)))
for lab,q in(('k hits',1),('k flops',0)):
    z=sorted(r['k'] for r in R if r['hit']==q);print(lab,z[len(z)//2],'median dur',sorted(r['d'] for r in R if r['hit']==q)[len(z)//2])
h=defaultdict(list)
for r in R:h[hashlib.md5(open('thumbs/%s.jpg'%r['vid'],'rb').read()).hexdigest()].append((r['id'],r['hit'],r['chn']))
print('dupes',[v for v in h.values() if len(v)>1])
top=sorted((r for r in R if r['hit']),key=lambda r:-r['x'])[:25];bot=sorted((r for r in R if not r['hit']),key=lambda r:r['x'])[:25]
for nm,g in(('TOP',top),('BOT',bot)):
    print(nm)
    for r in g:print(r['id'],r['vid'],'x%s v%d med%d'%(r['x'],r['v'],r['med']),r['chn'],'|',r['t'],'| c%s n%s %s want%s %s'%(r['contrast'],r['number'],r['hero_emotion'],r['want'],r['text_role']))
for nm,g in(('top',top),('bot',bot)):
    for j in range(0,25,5):
        ids=[r['vid'] for r in g[j:j+5]];open('tmp/rvT_%s%d.txt'%(nm,j//5),'w').write(' '.join(ids))
    print(nm,{k:sum(F[k](r) for r in g) for k in('contrast','number','impossible','other_reaction','girl_romance','hero_size=huge','hero_emotion=calm','hero_emotion=smug','bright=dark','style=flat','power_visible')})
