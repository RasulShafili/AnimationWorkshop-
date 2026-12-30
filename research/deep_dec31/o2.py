"""our 19 films (Studio lifetime to 29 Dec): does YouTube show more what we hold better?"""
import statistics as st
D="""hidden 33622 5.7 148 26.6 13|nevermiss 5457 5.9 103 19.8 15|lastplace 4009 6.7 162 28.1 6|language 4154 6.9 135 30.2 15|sayno 5830 4.0 110 19.1 4|loser 5046 4.4 153 26.6 9|youtuber 3464 5.4 139 36.6 18|heavier 3530 4.7 93 15.8 1|sister 2511 6.2 129 22.2 1|copypower 1164 7.5 151 26.8 11|rankzero 1399 6.9 173 31.2 7|heavyhouse 243 11.5 287 50.4 13|nolook 1920 3.4 124 21.8 5|backpack 2245 3.3 84 20.9 17|strongmom 1679 2.9 129 23.6 2|island 142 3.5 264 50.8 8|ninjavalley 206 1.9 141 20.1 12|luck 50 2.0 151 30.4 16"""
R=[l.split() for l in D.split('|')]; R=[(a,*map(float,b)) for a,*b in R]
def rk(v): s=sorted(v); return [s.index(x)+(s.count(x)-1)/2 for x in v]
def sp(a,b):
    a,b=rk(a),rk(b); ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
for nm,S in (("all 18",R),("with 1,000+ impressions",[r for r in R if r[1]>=1000])):
    i=[r[1] for r in S]; print(nm,"n",len(S),"| rank corr. impressions with CTR %.2f, watch seconds %.2f, CTR x seconds %.2f"%(sp(i,[r[2] for r in S]),sp(i,[r[3] for r in S]),sp(i,[r[2]*r[3] for r in S])))
i=sorted(r[1] for r in R); print("impressions median",st.median(i),"without hidden the most is",i[-2])
S=[r for r in R if r[1]>=1000]; print("weighted CTR %.1f"%(sum(r[1]*r[2] for r in S)/sum(r[1] for r in S))," first 9 films by date vs last 6: CTR",round(st.mean(r[2] for r in S if r[5]>=6),1),round(st.mean(r[2] for r in S if r[5]<6),1)," seconds",round(st.mean(r[3] for r in S if r[5]>=6)),round(st.mean(r[3] for r in S if r[5]<6)))
print("views needed: 10k views at 5.5% CTR =",round(1e4/.055),"impressions; we get median",st.median(i))
