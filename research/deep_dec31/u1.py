import random,statistics as st
# id, order of publishing, suggested views, avd s, impressions, ctr, minutes  (Studio 31 Dec 00:15, Suggested videos only)
D=[("hidden",5,3133,167,21758,8.4,9.3),("nevermiss",4,487,104,5310,6.1,8.7),("lastplace",12,467,165,3827,6.9,9.7),("language",3,451,135,4025,7.2,7.5),("sayno",15,365,114,5623,4.1,9.7),("loser",10,292,148,4341,4.5,9.6),("heavier",17,274,97,4110,4.3,10),("youtuber",1,260,141,3349,5.3,6.3),("sister",18,228,125,2416,6.4,9),("copypower",9,163,151,1101,7.8,9.4),("rankzero",13,144,164,1309,7.0,9.5),("giants",19,117,115,1745,4.1,9),("nolook",14,99,127,1853,3.5,9.5),("backpack",2,93,83,2075,3.3,6.7),("strongmom",16,73,123,1647,2.6,9.1)]
def rk(v): s=sorted(v); return [s.index(x)+(s.count(x)-1)/2 for x in v]
def sp(a,b): a,b=rk(a),rk(b); return st.correlation(a,b)
def p(a,b,n=20000): r=sp(a,b); random.seed(0); b=list(b); c=0
def pv(a,b):
    r=sp(a,b); random.seed(0); b=list(b); c=0
    for _ in range(4000): random.shuffle(b); c+=abs(sp(a,b))>=abs(r)
    return f"{r:+.2f} (p {c/4000:.2f})"
I=[d[4] for d in D]
print("n",len(D),"impressions vs CTR",pv(I,[d[5] for d in D]),"| vs watch s",pv(I,[d[3] for d in D]),"| vs CTR x watch",pv(I,[d[5]*d[3] for d in D]))
print("without hidden: vs CTR x watch",pv(I[1:],[d[5]*d[3] for d in D[1:]]))
print("publishing order vs CTR",pv([d[1] for d in D],[d[5] for d in D]),"| vs watch",pv([d[1] for d in D],[d[3] for d in D]))
for n,a,b in (("films 1-10",0,10),("films 12-19",11,19)):
    q=[d for d in D if a<d[1]<=b]; i=sum(d[4] for d in q); print(n,"suggested CTR %.1f%%"%(sum(d[4]*d[5] for d in q)/i),"without hidden %.1f%%"%(sum(d[4]*d[5] for d in q if d[0]!='hidden')/sum(d[4] for d in q if d[0]!='hidden')),"watch %.0f s"%(sum(d[2]*d[3] for d in q)/sum(d[2] for d in q)))
for d in sorted(D,key=lambda d:-d[5]*d[3]): print(f"  {d[0]:10} seconds watched per 100 shows {d[5]*d[3]:5.0f}  shown {d[4]}")
