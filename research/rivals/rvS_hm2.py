"""Are the sharp peaks story or artefact? + robust curve with lone spikes removed + wide bumps"""
import json,glob,statistics as st,collections,random
random.seed(1)
S={r['id']:r for r in json.load(open('sample.json'))}; F={}
for f in glob.glob('meta/*.json'):
    m=json.load(open(f))
    if m.get('heatmap'): F[m['id']]=(m,[p['value'] for p in m['heatmap']])
q=lambda v:[round(x,2) for x in st.quantiles(v,n=4)]
top=[];lone=wide=0;asym=[];cnt=[]
E=[];Er=[]
for i,(m,h) in F.items():
    j=max(range(10,97),key=lambda k:h[k]); nb=sorted([h[j-2],h[j-1],h[j+1],h[j+2]]); top.append(j)
    if h[j]>4*st.median(nb): lone+=1
    if h[j-1]>2*h[j+1]: asym.append('L')
    elif h[j+1]>2*h[j-1]: asym.append('R')
    else: asym.append('=')
    cnt.append(sum(h[k]>.3 and h[k]>3*st.median([h[k-3],h[k-2],h[k+2],h[k+3]]) and h[k]>=max(h[k-1],h[k+1]) for k in range(10,96)))
    C=[c['start_time'] for c in m['chapters'] or [] if c['start_time']>0]
    if len(C)>=5:
        w=m['duration']/100; E.append(min(abs(c-(j+.5)*w) for c in C)<=8)
        for _ in range(50): jj=random.choice(top[-1:]+list(range(40,71))); Er.append(min(abs(c-(jj+.5)*w) for c in C)<=8)
print('films',len(F),'top peak (10-97%) is a lone spike (>4x neighbours):',lone,'| position quartiles %',q(top),'| 40-70%:',sum(40<=j<=70 for j in top),'(chance would be ~36% of films)')
print('high neighbour side',collections.Counter(asym),'| lone spikes per film',collections.Counter(cnt))
print('within 8 s of a chapter start: real',round(sum(E)/len(E),2),'random spot',round(sum(Er)/len(Er),2),'n',len(E))
def mf(h): return [st.median(h[max(0,k-2):k+3]) for k in range(100)]
A={i:mf(h) for i,(m,h) in F.items()}
R={i:[x/ (sum(h[5:95])/90) for x in h] for i,h in A.items()}   # relative to own body level
print('smoothed, relative to own film level (median film), every 5 %:',[round(st.median(st.mean(r[k:k+5]) for r in R.values()),2) for k in range(0,100,5)])
raw=[(h[0],h[1],h[2],h[4],st.median(h[5:10]),st.median(h[10:30]),st.median(h[30:60]),st.median(h[60:90]),h[99]) for m,h in F.values()]
print('raw medians: bin0,1,2,4 | 5-10 | 10-30 | 30-60 | 60-90 | last:',[round(st.median(c),2) for c in zip(*raw)])
print('share of films whose first 1% is their max or within 10% of it:',round(sum(h[0]>=.9*max(h) for m,h in F.values())/len(F),2))
# end: last 3 % vs 85-95
print('last 3% / 85-95% median ratio',q([st.mean(h[97:])/max(.01,st.median(h[85:95])) for m,h in F.values()]))
# hold = level 5-20% / first 2%, late hold = 60-90 / 5-20
hold={i:st.median(h[5:20])/st.mean(h[:2]) for i,(m,h) in F.items()}; late={i:st.median(h[60:90])/max(.01,st.median(h[5:20])) for i,(m,h) in F.items()}
print('hold quartiles',q(list(hold.values())),'late',q(list(late.values())))
json.dump(dict(hold=hold,late=late),open('rvS_hold.json','w'))
# duration effect
for lo,hi in((0,480),(480,600),(600,780),(780,3000)):
    I=[i for i,(m,h) in F.items() if lo<=m['duration']<hi]; print(f'dur {lo}-{hi} n{len(I)} hold {st.median(hold[i] for i in I):.2f} late {st.median(late[i] for i in I):.2f}')
# wide bumps: smoothed local maxima at least 1.6x of level 6-12 bins away on both sides
B=[]
for i,h in A.items():
    for k in range(12,94):
        l=min(h[max(6,k-12):k-3] or [9]); r=min(h[k+4:k+13] or [9]); 
        if h[k]>=max(h[k-5:k+6]) and h[k]>.15: B.append((h[k]/max(.03,max(l,r)),h[k],i,k))
B.sort(reverse=True); seen=set(); print('WIDE BUMPS')
for b in B:
    if b[2] in seen: continue
    seen.add(b[2]); m=F[b[2]][0]; t=(b[3]+.5)*m['duration']/100
    ch=next((c['title'] for c in reversed(m['chapters'] or []) if c['start_time']<=t),'-')
    print(f"{b[0]:.1f}x lvl{b[1]:.2f} {b[2]} {b[3]}% {int(t)}s | {m['title'][:58]} | {ch[:48]}")
    if len(seen)>=34: break
