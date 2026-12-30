"""Common loading. Age classes: YouTube only says '1 month ago' for 30-59 days, so listed age 29.8 d = 30-59 d real age."""
import json,glob,os,re,collections,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/../'
NOW=1798660000
K=re.compile(r"\bwhat if\b|\bif you\b",re.I)
SEEN=collections.defaultdict(set); NQ={}
for c in json.load(open(H+'disc.json')):
    SEEN[c['id']]={t[0] for t in c['vid']}; NQ[c['id']]=c['n']
FOR=re.compile(r"\b(que|você|si tu|und|wenn|der|les|une|dans|kalau|jika|yang|kya|agar|hota|hindi|telugu|tamil|urdu|para|como|los|del|nếu|bạn)\b",re.I)
def eng(t): return sum(ord(a)>0x24f and a.isalpha() for a in t)==0 and not re.search('[à-öø-ÿ]',t) and not FOR.search(t)
def load(folder='chn',minwi=.5):
    R=[]
    for f in sorted(glob.glob(H+folder+'/*.json')):
        c=json.load(open(f)); n=len(c['v'])
        A=[dict(x) for x in c['v'] if (x['d'] or 0)>=200 and x['v'] is not None and x['ts']]
        if not A or sum(bool(K.search(x['t'])) for x in A)/len(A)<minwi: continue
        A=A[::-1]                      # list is newest first -> oldest first
        for i,x in enumerate(A,1):
            x['age']=(NOW-x['ts'])/86400; x['i']=i; x['seen']=x['t'] in SEEN[c['id']]; x['c']=c['id']; x['en']=eng(x['t'])
        R.append(dict(id=c['id'],name=c['name'],v=A,k=len(A),old=max(x['age'] for x in A),mx=max(x['v'] for x in A),tot=sum(x['v'] for x in A),cap=n>=200,nq=NQ.get(c['id'],0)))
    return R
rng=np.random.default_rng(1)
def boot(num,den,B=2000):
    """ratio of sums, resampling channels"""
    num=np.asarray(num,float);den=np.asarray(den,float);n=len(num)
    if n==0 or den.sum()==0: return (np.nan,)*3
    W=rng.multinomial(n,np.ones(n)/n,size=B); r=(W@num)/np.maximum(W@den,1e-9)
    return num.sum()/den.sum(),*np.percentile(r,[2.5,97.5])
def s(t): return f"{100*t[0]:.1f}% [{100*t[1]:.1f}-{100*t[2]:.1f}]"
