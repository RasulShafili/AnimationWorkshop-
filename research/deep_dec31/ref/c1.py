from base import *
R=load(); us=[r for r in load('ch',0) if r['id']=='UC_xu2znsq6bMu4XTtijAuuw'][0]
print('what-if channels',len(R),'capped',sum(r['cap'] for r in R),'non-order ts',sum(any(a['ts']>b['ts']+90000 for a,b in zip(r['v'],r['v'][1:])) for r in R))
def sh(B,l,mx=lambda r:r['mx']): print(f"{l:52} n {len(B):4}  10k {s(boot([mx(r)>=1e4 for r in B],[1]*len(B)))}  100k {s(boot([mx(r)>=1e5 for r in B],[1]*len(B)))}")
Y=[r for r in R if r['old']<32 and r['k']>=10]; sh(Y,'LEAD: listed age<32, 10+ films')
sh([r for r in Y if r['old']<28.5],' really <30 d'); sh([r for r in Y if r['old']>=28.5],' really 30-59 d'); sh([r for r in Y if r['old']<14.5],' really <21 d')
sh([r for r in Y if r['nq']==1],' found by 1 search hit'); sh([r for r in Y if r['nq']>1],' found by 2+')
w=np.array([1/max(1,r['nq']) for r in Y]); print(' 1/n weighted: 10k %.3f 100k %.3f'%tuple((w*[r['mx']>=t for r in Y]).sum()/w.sum() for t in(1e4,1e5)))
U=lambda r:max([x['v'] for x in r['v'] if not x['seen']] or [0]); sh(Y,' best film NOT among those that found it',U)
sh([r for r in Y if not any(x['seen'] and x['v']>=1e4 for x in r['v'])],' drop channels found through a 10k film')
sh([r for r in Y if np.mean([x['en'] for x in r['v']])>.8],' English')
sh([r for r in R if r['old']<32],' no 10-film rule'); 
O=[r for r in load('ch') if r['old']<32 and r['k']>=10]; print('young channels sitting in ch/ (excluded from discovery):',len(O),'10k',sum(r['mx']>=1e4 for r in O),'100k',sum(r['mx']>=1e5 for r in O)); sh(Y+O,' upper bound: add them all')
print('US k',us['k'],'tot',us['tot'],'mx',us['mx'],'med',np.median([x['v'] for x in us['v']]),'old',us['old'])
P=lambda B,l:print(f"{l} n {len(B)} our pctile: total {100*np.mean([r['tot']<us['tot'] for r in B]):.0f} best {100*np.mean([r['mx']<us['mx'] for r in B]):.0f} median {100*np.mean([np.median([x['v'] for x in r['v']])<np.median([x['v'] for x in us['v']]) for r in B]):.0f} | median tot {np.median([r['tot'] for r in B]):.0f}")
P(Y,'lead group'); P([r for r in Y if 13<r['old']<15],'same start (14-20 d)'); P([r for r in Y if 13<r['old']<22 and 14<=r['k']<=30],'14-27 d & 14-30 films'); P([r for r in Y if 13<r['old']<22 and r['mx']<1e4],'same age, no breakout')
