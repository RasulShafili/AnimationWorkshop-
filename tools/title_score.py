#!/usr/bin/env python3
"""Score titles by REAL results, not by AI taste: word model trained on ~9,000 films of 1,500 what-if channels (Dec 2026).
  tools/demucs-venv/bin/python tools/title_score.py "Title 1" "Title 2"
Number = percentile among real titles (100 = words like those of 10k+ films). Tested: right in 76 % of hit/miss pairs of other
channels, but on OUR 19 films the relation was weak (rank corr. 0.16) -> use it to drop bad titles, not to promise views."""
import os,sys,io,contextlib
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','research','deep_dec31'); os.chdir(D); sys.path.insert(0,'.'); os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
T=sys.argv[1:]; sys.argv=sys.argv[:1]
import numpy as np
exec(open('i1.py').read().split('q=np.sort')[0]); q=np.sort(m.predict_proba([x['t'] for x in F])[:,1])
for t in sorted(T,key=lambda t:-m.predict_proba([t])[0,1]): print(f"{100*np.searchsorted(q,m.predict_proba([t])[0,1])/len(q):3.0f}  {t}")
