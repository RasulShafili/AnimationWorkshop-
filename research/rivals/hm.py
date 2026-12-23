import json,glob,statistics as st,collections
S={r['id']:r for r in json.load(open('sample.json'))}
C={}
for f in glob.glob('meta/*.json'):
    m=json.load(open(f)); h=m.get('heatmap')
    if h and m['id'] in S and len(h)==100: C[m['id']]=([p['value'] for p in h],m['duration'])
av=lambda L:sum(L)/len(L)
for k in('hit','flop'):
    A=[c for i,(c,d) in C.items() if S[i]['kind']==k]; print(k,'n',len(A))
    if not A: continue
    mean=[av([a[j] for a in A]) for j in range(100)]; med=[st.median(a[j] for a in A) for j in range(100)]
    print(' mean per 5%',[round(av(mean[j:j+5]),2) for j in range(0,100,5)]); print(' first 12 mean',[round(x,2) for x in mean[:12]]); print(' first 12 med ',[round(x,2) for x in med[:12]]); print(' last 6',[round(x,2) for x in mean[-6:]])
    print(' argmax at bin',collections.Counter(min(a.index(max(a))//5*5,95) for a in A).most_common())
    r=[av(a[5:10])/max(av(a[:2]),1e-6) for a in A]; print(' ratio(5-10%)/(0-2%) quartiles',[round(q,2) for q in st.quantiles(r,n=4)])
    r=[av(a[45:55])/max(av(a[5:10]),1e-6) for a in A]; print(' ratio mid/(5-10%)',[round(q,2) for q in st.quantiles(r,n=4)])
P=[]
for i,(c,d) in C.items():
    for j in range(10,97):
        if c[j]==max(c[max(0,j-4):j+5]):
            loc=c[max(5,j-8):j-2]+c[j+3:j+9]; base=st.median(loc)
            P.append((c[j]-base,c[j],i,j,j*d/100))
P.sort(reverse=True); seen=collections.Counter(); out=[]
for p in P:
    if seen[p[2]]>=1: continue
    seen[p[2]]+=1; out.append(p)
json.dump(out,open('peaks.json','w'))
big=[p for p in P if p[0]>.12]
print('peaks >.12 above neighbours:',len(big),'films',len({p[2] for p in big}),'pos hist',sorted(collections.Counter(p[3]//10*10 for p in big).items()))
for p in out[:45]: print(f"{p[0]:.2f} v{p[1]:.2f} {p[2]} {p[3]}% {int(p[4])}s d{C[p[2]][1]} | {S[p[2]]['ch'][:14]} | {S[p[2]]['t'][:70]}")
