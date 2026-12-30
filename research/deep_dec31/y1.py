import glob,json,statistics as st
from ages2 import R,now
A=[(x['v'] or 0,(now-x['ts'])/86400,x['t'],r['age']<=62,x['d']/60) for r in R for x in r['v'] if x['ts'] and x['d'] and x['d']>=240]
B=A+[(x['v'] or 0,(now-x['ts'])/86400,x['t'],False,x['d']/60) for f in glob.glob('ch/*.json') for x in json.load(open(f))['v'] if x.get('ts') and x.get('d') and x['d']>=240]
b=[x for x in B if x[0]>=3e5 and x[1]<30]; print("films over 300K, last 30 days: n",len(b),"median minutes",round(st.median(x[4] for x in b),1),"| under 10 min %d %%, 15+ min %d %%"%(100*st.mean(x[4]<10 for x in b),100*st.mean(x[4]>=15 for x in b)))
for n,f in (("small 10k+",lambda x:x[0]>=1e4),("small all",lambda x:1)): s=[x for x in A if x[3] and f(x) and x[1]<30]; print(n,len(s),"median minutes",round(st.median(x[4] for x in s),1))
