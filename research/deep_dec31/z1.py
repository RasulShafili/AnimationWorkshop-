"""How big is the wave effect in views? + do big channels also ride waves (lifts our idea of the market)? + does speed of making matter: sister topics per week"""
import io,contextlib,statistics as st,random
with contextlib.redirect_stdout(io.StringIO()):
    import v4
G=v4.G; h=v4.h; random.seed(3)
import collections
C=collections.defaultdict(list); [C[x['c']].append(x) for x in G]; ids=list(C)
def r(f,s,t=1e4): q=[x for c in s for x in C[c] if f(x)]; return st.mean(x['v']>=t for x in q)
a=lambda x:h(x,-.6,2.5); b=lambda x:not h(x,-.6,25)
for t in (1e3,1e4):
    B=sorted(r(a,s,t)-r(b,s,t) for s in ([random.choice(ids) for _ in ids] for _ in range(300))); print(f">= {t:.0f}: fresh {100*r(a,ids,t):.1f}% vs none {100*r(b,ids,t):.1f}%  difference 95%: [{100*B[7]:.1f}..{100*B[292]:.1f}] points")
L=[]
p1,p0=r(a,ids),r(b,ids); print("20 films: at least one 10k film, fresh %.0f%% vs normal %.0f%%"%(100*(1-(1-p1)**20),100*(1-(1-p0)**20)))
