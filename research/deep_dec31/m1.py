"""Title model from real results: random young channels; can words predict >=10k better than AI judges? 5-fold CV grouped by channel."""
import json,re,numpy as np,sys
from ages2 import R,now
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold,cross_val_predict
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline,make_union
F=[(r['id'],x) for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33 and not re.search('hours|sleep',x['t'],re.I)]
T=[x['t'] for _,x in F]; y=np.array([x['v']>=1e4 for _,x in F]); g=np.array([c for c,_ in F]); print(len(T),y.mean())
n={c:(g==c).sum() for c in set(g)}; w=np.array([1/n[c]**.5 for c in g])
def mk(C): return make_pipeline(make_union(TfidfVectorizer(ngram_range=(1,2),min_df=4,sublinear_tf=True),TfidfVectorizer(analyzer='char_wb',ngram_range=(3,4),min_df=8,sublinear_tf=True,lowercase=False)),LogisticRegression(C=C,max_iter=400,class_weight='balanced'))
for C in (.3,1.):
    p=cross_val_predict(mk(C),T,y,groups=g,cv=GroupKFold(5),method='predict_proba',n_jobs=2)[:,1]; print("C",C,"AUC",round(roc_auc_score(y,p),3))
m=mk(1.).fit(T,y); K=json.load(open('lead_only/panels_key.json')); import os
O=[x for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v']]; q=np.sort(p)
print("\nour titles: percentile among all titles (100 = most like the ones that pass 10k), real views")
for s,x in sorted(((100*np.searchsorted(q,m.predict_proba([x['t']])[0,1])/len(q),x) for x in O),key=lambda z:-z[0]): print(f"{s:4.0f} {x['v']:6} {x['t']}")
