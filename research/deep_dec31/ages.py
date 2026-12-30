"""Rough look (approximate dates, rounded DOWN by YouTube text): how young is the niche, how do young channels do?"""
import json,glob,time,statistics as st
now=time.time();C=[json.load(open(f)) for f in glob.glob('ch/*.json')]
R=[]
for c in C:
    v=[x for x in c['v'] if (x['d'] or 0)>=200 and x['v'] is not None and x['ts']]
    if len(v)<5 or len(c['v'])>=400: continue
    old=max((now-x['ts'])/86400 for x in v); vs=sorted(x['v'] for x in v)
    R.append((c['name'],round(old),len(v),st.median(vs),vs[-1],sum(vs)))
for lo,hi in ((0,15),(15,31),(31,62),(62,999)):
    B=[r for r in R if lo<=r[1]<hi]
    if B: print(lo,hi,"n",len(B),"median of channel medians",st.median(r[3] for r in B),"best video median",st.median(r[4] for r in B),"channels with a 100k+ film %",round(100*sum(r[4]>=1e5 for r in B)/len(B)),"10k+ %",round(100*sum(r[4]>=1e4 for r in B)/len(B)))
o=[r for r in R if r[0]=='WhatIfVille'];print(o)
if o: print("channels with a lower median than ours: %d of %d"%(sum(r[3]<o[0][3] for r in R),len(R)),"| lower best film:",sum(r[4]<o[0][4] for r in R))
