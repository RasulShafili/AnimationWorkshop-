import json,re,io,contextlib,numpy as np
from ages2 import R,now
K=json.load(open('lead_only/pairs_key.json')); test={v[k]['id'] for v in K.values() for k in ('hit','miss')}
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline,make_union
F=[(r['id'],x) for r in R if not any(x['id'] in test for x in r['v']) for x in r['v'] if 3<=(now-x['ts'])/86400<=33]
m=make_pipeline(make_union(TfidfVectorizer(ngram_range=(1,2),min_df=4,sublinear_tf=True),TfidfVectorizer(analyzer='char_wb',ngram_range=(3,4),min_df=8,sublinear_tf=True,lowercase=False)),LogisticRegression(C=.3,max_iter=400,class_weight='balanced')).fit([x['t'] for _,x in F],[x['v']>=1e4 for _,x in F])
s=lambda x:m.predict_proba([x['t']])[0,1]; ok=[s(v['hit'])>s(v['miss']) for v in K.values()]; print('word model on the same pairs: %.0f%% of %d'%(100*np.mean(ok),len(ok)))
