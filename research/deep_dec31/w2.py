"""same-topic pairs: hit >=20k vs miss <500, nearly the same title, different small channels"""
import json,re,random,os,subprocess,statistics as st,collections
from ages2 import R,now
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import b6
random.seed(5); W=b6.W; S=set("what if you were was a the an of and in to your with for is it that on but at had could yourself did".split())
tk=lambda t:frozenset(w[:6] for w in re.sub(r"[^a-z0-9 ]"," ",re.split(r"\||\(|#",t.lower())[0]).split() if w not in S)
A=[]
for r in R:
    if r['age']>62: continue
    ms=st.median(x['v'] for x in r['v'])
    for x in r['v']:
        if 4<=(now-x['ts'])/86400<=33 and x['t'].isascii() and not W.search(x['t']) and 240<=x['d']<=2000: A.append(dict(x,ch=r['id'],k=tk(x['t'])))
h=[a for a in A if a['v']>=2e4 and len(a['k'])>=2]; m=[a for a in A if a['v']<500 and len(a['k'])>=2]; P=[];uh=set();um=set(); random.shuffle(h)
for a in h:
    if a['ch'] in uh: continue
    c=[b for b in m if b['ch']!=a['ch'] and b['ch'] not in um and len(a['k']&b['k'])/len(a['k']|b['k'])>=.6]
    if c: b=max(c,key=lambda b:(len(a['k']&b['k'])/len(a['k']|b['k']),-abs(b['ts']-a['ts']))); P.append((a,b)); uh.add(a['ch']); um.add(b['ch'])
print("same-topic pairs",len(P)); f=lambda k,fn:(st.median(fn(a) for a,_ in P),st.median(fn(b) for _,b in P))
for n,fn in (("minutes",lambda x:x['d']/60),("words",lambda x:len(x['t'].split())),("CAPS words",lambda x:len(re.findall(r'\b[A-Z]{3,}\b',x['t']))),("age days",lambda x:(now-x['ts'])/86400)):
    w=sum(fn(a)>fn(b) for a,b in P); l=sum(fn(a)<fn(b) for a,b in P); print(f"  {n:10} hit %.1f miss %.1f | hit larger in {w}, smaller in {l}"%f(0,fn))
o=collections.defaultdict(list)
C={r['id']:r for r in R}
def rest(x): v=[y['v'] for y in C[x['ch']]['v'] if y['id']!=x['id']]; return st.median(v) if v else 0
print("  median of the channel's OTHER films: hit %.0f, miss %.0f; hit channel higher in %d of %d"%(st.median(rest(a) for a,_ in P),st.median(rest(b) for _,b in P),sum(rest(a)>rest(b) for a,b in P),len(P)))
[print("   ",int(a['v']),"|",a['t'][:62],"||",b['v'],"|",b['t'][:62]) for a,b in P[:14]]
json.dump([[{k:v for k,v in x.items() if k!='k'} for x in p] for p in P],open('twins.json','w'))
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
def g(x):
    p=f"th/{x['id']}.jpg"
    if not os.path.exists(p): subprocess.run(["curl","-sf","-m","20","-o",p,f"https://i.ytimg.com/vi/{x['id']}/mqdefault.jpg"])
with ThreadPoolExecutor(10) as p: list(p.map(g,[x for q in P for x in q]))
H=os.path.expanduser('~/blindlab/twins/'); os.makedirs(H,exist_ok=True); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); K={}
P=[p for p in P if all(os.path.exists(f"th/{x['id']}.jpg") for x in p)][:90]
for i in range(0,len(P),10):
    im=Image.new('RGB',(1420,1000),(15,15,15)); d=ImageDraw.Draw(im)
    for n,(a,b) in enumerate(P[i:i+10]):
        s=random.random()<.5; q=f"{i+n+1:02}"; K[q]=dict(ans='A' if s else 'B',hit=a['id'],miss=b['id'],t=a['t'],v=[a['v'],b['v']]); X=(n%2)*710;Y=(n//2)*200
        for e,z in enumerate((a,b) if s else (b,a)): im.paste(Image.open(f"th/{z['id']}.jpg").convert('RGB').resize((320,180)),(X+42+e*328,Y+8))
        d.text((X+4,Y+80),q,font=F,fill='yellow')
    im.save(H+f'{i+1:02}-{i+10:02}.jpg',quality=88)
json.dump(K,open('lead_only/twins_key.json','w')); print("thumb pairs",len(K))
