"""twins: films of other SMALL channels with nearly our title. Same topic, so what is left is us."""
import json,re,statistics as st
from ages2 import R,now
S=set("what if you were was a the an of and in to your with for is it that on but at had could yourself everyone".split())
def tk(t): return frozenset(w[:6] for w in re.sub(r"[^a-z0-9 ]"," ",t.lower()).split() if w not in S)
EX={"mfeaB8zGN9w":r"(strongest|strong).*(pretend|hid|weak)","u0jBddHechk":r"never miss","DnfHaTQeyCQ":r"(every|all|any).{0,12}language","7eQARRD7XS8":r"fastest|super ?speed","V_b7T_c5At8":r"say no|said yes|say yes|says yes","o7D1UpWG9TI":r"stronger (every|each) time","8j0gHM4bc8s":r"reborn.*(youtuber|famous|celebrity|mrbeast)","7AZx1vmvG8o":r"heavier|weighed","e3tugbZFnEw":r"(sister|brother|grandma|mom|dad|grandpa).*secretly.*train|secretly.*train.*(sister|brother|grandma|mom|dad|grandpa)|(sister|brother|grandma|mom|dad|grandpa).*train(ed|ing) you","w3T_1EubAGw":r"copy any|copy (every|any|all)|copied (every|any)","O_ipmvlMQGU":r"(rank|weakest).*(hero|school)|school for heroes","seXmUh_yY6s":r"gravity","IaS6Cjbh-v8":r"could fly|able to fly","MAde5ZmsIos":r"heavier every|weights? for|1,?000[- ]pound","xILdEtWSnYI":r"(mom|mother).*(strong|secretly)","DBJVCp0Qr8M":r"island","DaHXVhhdxmI":r"trained? .*1,?000 years","TdiCyWO9Wko":r"\bluck","sD-ac6CaXQU":r"giants?\b"}
A=[x for r in R for x in r['v'] if 3<=(now-x['ts'])/86400<=33]; O={x['id']:x for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v']}; pc=[];tot=0
print(f"{'ours':>6} {'twins':>5} {'median':>7} {'>=10k':>6}  we beat | title")
for i,p in EX.items():
    v=[x['v'] for x in A if re.search(p,x['t'],re.I)]; o=O[i]
    if len(v)<4: print(o['v'],len(v),'few',o['t'][:50]); continue
    b=st.mean(o['v']>y for y in v); pc.append(b); print(f"{o['v']:6} {len(v):5} {st.median(v):7.0f} {100*st.mean(y>=1e4 for y in v):5.0f}%  {100*b:4.0f}%  | {o['t'][:66]}")
print("average place among twins: we beat %.0f%% (50 = like everybody), topics %d"%(100*st.mean(pc),len(pc)))
