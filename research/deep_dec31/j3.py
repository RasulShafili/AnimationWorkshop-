import json,glob,collections,statistics as st
M=[json.load(open(f)) for f in glob.glob('../rivals/meta/*.json')]; M=[m for m in M if m.get('view_count')]
print(collections.Counter((m['categories'] or ['-'])[0] for m in M).most_common(6)); L=[100*m['like_count']/m['view_count'] for m in M if m.get('like_count')]; Cc=[1000*m['comment_count']/m['view_count'] for m in M if m.get('comment_count')]
print('rival hits: like % q',[round(q,2) for q in st.quantiles(L,n=4)],'comments per 1000',[round(q,2) for q in st.quantiles(Cc,n=4)])
