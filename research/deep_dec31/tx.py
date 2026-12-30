import json,os,random
random.seed(77); H=os.path.expanduser('~/blindlab/'); P=[(h,m) for h,m in json.load(open('twins.json')) if all(os.path.exists(f"twc/{x['id']}.json") for x in (h,m))]
w=lambda f:' '.join(x[2] for x in json.load(open(f))['words'] if x[0]<118)
S=[('hit',f"twc/{h['id']}.json",h['t']) for h,_ in P]+[('miss',f"twc/{m['id']}.json",m['t']) for _,m in P]
import glob
S+=[('ours',f,os.path.basename(f)[:-5]) for f in sorted(glob.glob('blind2/ours/*.json'))]; random.shuffle(S); K={}; T=[]
for i,(k,f,t) in enumerate(S,1): q=f"S{i:02}"; K[q]=dict(kind=k,f=f,t=t); T.append(f"== {q}\n{w(f)}")
json.dump(K,open('lead_only/text_key.json','w')); open(H+'texts.txt','w').write('\n\n'.join(T)); print(len(P),'pairs',len(K),'texts',len(' '.join(T))//1000,'K chars')
