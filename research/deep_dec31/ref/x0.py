import json,glob,collections,datetime,statistics as st,time
C=[json.load(open(f)) for f in glob.glob('chn/*.json')]
print(len(C),collections.Counter(min(200,len(c['v'])//10*10) for c in C))
print('null v',sum(x['v'] is None for c in C for x in c['v']),'null ts',sum(not x['ts'] for c in C for x in c['v']),'null d',sum(not x['d'] for c in C for x in c['v']),'all',sum(len(c['v']) for c in C))
now=1798657200
ag=collections.Counter(round((now-x['ts'])/86400,2) for c in C for x in c['v'] if x['ts']); print(sorted(ag.items())[:45]); print(sorted(ag.items())[-12:])
D=json.load(open('disc.json')); print(len(D),D[0].keys(),collections.Counter(min(9,c['n']) for c in D)); ids={c['id'] for c in C}; print('disc in chn',sum(d['id'] in ids for d in D),'chn not in disc',len(ids-{d['id'] for d in D}))
print(collections.Counter(len(set(t[0] for t in d['vid'])) for d in D).most_common(9))
u=json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json')); print(len(u['v']),[(round((now-x['ts'])/86400,1),x['v'],x['d'],x['t'][:60]) for x in u['v']])
print('us in chn','UC_xu2znsq6bMu4XTtijAuuw' in ids)
