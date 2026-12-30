import json,os,re,numpy as np
from ages2 import R,now
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import b6
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline,make_union
F=[x for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33 and not b6.W.search(x['t'])]
m=make_pipeline(make_union(TfidfVectorizer(ngram_range=(1,2),min_df=4,sublinear_tf=True),TfidfVectorizer(analyzer='char_wb',ngram_range=(3,4),min_df=8,sublinear_tf=True)),LogisticRegression(C=.3,max_iter=400,class_weight='balanced')).fit([x['t'] for x in F],[x['v']>=1e4 for x in F])
q=np.sort(m.predict_proba([x['t'] for x in F])[:,1]); I=[]
for k in (1,2,3): I+=[dict(x,src=k) for x in json.load(open(os.path.expanduser(f'~/blindlab/out/I{k}.json')))]
for x in I: x['p']=100*np.searchsorted(q,m.predict_proba([x['title']])[0,1])/len(q)
I.sort(key=lambda x:-x['p']); json.dump(I,open('ideas.json','w'),indent=0)
for x in I[:45]: print(f"{x['p']:3.0f} {x['title']}  [{x['group']}] -> {x['turn'][:110]}")
