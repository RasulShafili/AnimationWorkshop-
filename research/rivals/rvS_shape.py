import csv,json,statistics as st
S={r['id']:r for r in json.load(open('sample.json'))}
# id|clock/ladder unit|close person pays|gives up power/prize/way home for someone|saves a person in danger|ends on a small human moment|final hint: another one / not over|question to viewer|real facts|named side person changes the outcome
D="""ric3a4rv54M|bigger stunts|1|1|1|1|1|1|1|1
6oZ9fdM0n50|years|0|0|0|0|0|1|1|0
d6_f4nmH01c|number over heads|1|0|0|1|0|1|1|1
_4UaoCZFXsQ|age|1|0|0|1|0|0|1|1
a5jgdh51Bkw|rank in the arena|0|0|1|1|1|0|0|1
-rNjWfe66oo|days|0|0|1|0|0|1|1|1
IVT3FcNtH1A|number of house rules|1|0|0|1|0|1|0|1
dH9ORC3_qtA|bigger asks|1|1|0|1|0|1|1|1
Yg_mebAr8tk|years|0|0|0|1|0|0|1|0
XsGxLAZHxaU|days|1|1|1|1|1|1|0|1
TNPPcgO_Jvo|days of a week|1|1|1|1|0|1|1|1
XbXiFizyGko|years|0|0|0|0|0|0|1|0
_DUSnKwbYyA|days|1|1|1|1|1|1|0|1
fFziW8Hgf84|years|0|0|0|1|0|1|1|1
ch7RZklvrjk|days and a sum of money|1|1|0|1|1|1|1|1
_cdV3kDj4tU|years|0|0|0|0|0|1|0|0
v-Omw961pb0|hours|0|0|1|0|0|1|1|1
KNRHZXJUcvQ|how long teachers last|0|1|0|1|0|1|0|1
tVv7Umimg6Q|days and a dial|1|0|0|1|1|1|0|1
297D7Xesn8Q|age|1|0|1|1|0|0|1|1
PdLevgvh3qs|pillows / nights|0|0|0|1|0|1|0|1
ggRf0ZYzrr8|minutes / hours|1|0|1|0|1|1|1|1
MroF1XmHOZw|harder sports|0|1|1|0|1|1|1|0
zllruWKN3Ks|age|1|0|0|1|0|1|0|1
i787gPRn38g|minutes / inches|0|0|0|1|0|1|0|1
qxW9VKPN2GQ|more sports|1|0|1|1|0|1|1|1
zVwIa2uZ5eE|days|0|0|0|1|0|0|0|1
s6OW4qFF6sg|age|1|1|1|1|0|1|0|1
6qIJI38aTmE|percent human|1|1|1|1|0|1|1|1
Nma7BRz1cp0|days / tests|0|1|1|1|1|1|1|1
Q0I9ITbx0x4|money per second|1|0|0|1|0|1|1|1
2TsZSQ77E9o|number over heads|1|0|0|1|0|1|1|1
i6uMvou3VYI|opponents|1|0|0|0|0|0|1|1
FXJO5fIHidQ|days|0|0|1|0|0|1|1|1
i7xw0ZRT-DI|number over heads|1|0|0|1|0|0|0|1
X_wiaDTxSho|days|0|0|1|0|1|1|1|1
JjM6StimdM4|opponents|1|0|0|0|0|0|0|1
pVUgJt1sDmI|age|1|0|1|0|0|1|0|1
oE5xwXs1Hps|age|1|0|0|1|0|1|0|1"""
K="id unit close_person_pays gives_up_for_someone rescue small_human_end not_over_hint question facts side_person_matters".split()
R=[dict(zip(K,l.split('|'))) for l in D.split('\n')]; assert all(len(r)==len(K) and S[r['id']]['kind']=='hit' for r in R)
csv.DictWriter(f:=open('storyshape.csv','w'),K).writeheader(); csv.DictWriter(f,K).writerows(R); f.close()
print(len(R)); [print(k,sum(r[k]=='1' for r in R),f"{100*sum(r[k]=='1' for r in R)/len(R):.0f}%") for k in K[2:]]
import glob
C=[json.load(open(f'meta/{r["id"]}.json')) for r in R if r['id'] in {x[5:-5] for x in glob.glob('meta/*.json')}]
M=[json.load(open(f)) for f in glob.glob('meta/*.json')]; X=[m for m in M if len(m['chapters'] or [])>=5]
g=[st.median(b['start_time']-a['start_time'] for a,b in zip(m['chapters'],m['chapters'][1:])) for m in X]
print('hits with >=5 chapters',len(X),'median chapter length s',[round(v) for v in st.quantiles(g,n=4)],'second chapter starts at s',[round(v) for v in st.quantiles([m['chapters'][1]['start_time'] for m in X],n=4)])
for k in('hit','flop'):
    d=[s['d']/60 for s in S.values() if s['kind']==k]; print(k,'length min',[round(v,1) for v in st.quantiles(d,n=4)])
