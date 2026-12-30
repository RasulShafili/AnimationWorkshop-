"""usable rule: only what is visible on the upload day: big film already out d days ago; and how big; and how many small copies already"""
import io,contextlib,statistics as st,collections,math,random
with contextlib.redirect_stdout(io.StringIO()):
    import v2
v1=v2.v1; G=v2.G; random.seed(1)
def row(n,f):
    q=[x for x in G if f(x)]; D=collections.defaultdict(lambda:([],[])); [D[x['c']][0 if f(x) else 1].append(math.log2(1+x['v'])) for x in G]; L=[st.mean(a)-st.mean(b) for a,b in D.values() if a and b]
    print(f"{n:44} films {len(q):5} >=10k {100*st.mean(x['v']>=1e4 for x in q):4.1f}% >=1k {100*st.mean(x['v']>=1e3 for x in q):4.1f}% median {st.median(x['v'] for x in q):4.0f} | inside channel x{2**st.mean(L):.2f} (se {st.stdev(L)/len(L)**.5:.2f}, n {len(L)})")
h=v1.has
for a,b in ((-.6,1.5),(1.5,3.5),(3.5,6.5),(6.5,10.5),(10.5,16),(16,25)): row(f"big film came {max(0,a):.0f}-{b:.0f} days before",lambda x:h(x,a,b) and not (h(x,-.6,a) if a>0 else False))
row("only AFTER us (cannot know)",lambda x:h(x,-3.5,-.6) and not h(x,-.6,25)); row("nothing before",lambda x:not h(x,-.6,25))
print("near-copy or loose, 0-3 days before:"); row("  similar .3-.5",lambda x:h(x,-.6,3.5) and not h(x,-.6,3.5,.5)); row("  similar .5-.8",lambda x:h(x,-.6,3.5,.5) and not h(x,-.6,3.5,.8)); row("  almost same title .8+",lambda x:h(x,-.6,3.5,.8))
p=st.mean(x['v']>=1e4 for x in G); print(f"chance per film for a channel without a hit: {100*p:.1f}%; nobody hits in 21 films by luck alone: {100*(1-p)**21:.0f}%")
import statistics
