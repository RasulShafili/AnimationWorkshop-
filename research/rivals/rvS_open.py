import json,csv,statistics as st,collections
S={r['id']:r for r in json.load(open('sample.json'))}; O=json.load(open('rvS_words_all.json')); H=json.load(open('rvS_hold.json'))
# hand coded; id|first line (paraphrase)|premise s|problem s|address|cold|stakes|joke|number|question|promise|jump(first scene is from later, then rewind)
D="""-rNjWfe66oo|sirens; neighbour shuffles over the lawn in a bathrobe|10|2|you|1|1|1|1|1|0|0
18s-tDlc-Uw|every girl on Earth gets one date with you|1|19|you|1|1|1|1|1|1|0
297D7Xesn8Q|a heart monitor is the loudest thing in the room|36|9|you|1|1|1|0|1|0|0
2TsZSQ77E9o|the boy with the low number laughs at my test|2|7|I|1|0|1|1|0|0|1
6oZ9fdM0n50|Monday morning, and there is no sound outside|10|10|you|1|1|1|1|0|0|0
6qIJI38aTmE|your heart beats nine times a minute and you feel great|15|15|you|1|1|1|1|1|1|1
FXJO5fIHidQ|your school plane landed in the ocean last night|65|2|you|1|1|1|1|1|1|0
IVT3FcNtH1A|mom catches you watching a film on the ceiling|21|3|you|1|0|1|1|0|1|0
JjM6StimdM4|the strongest hero is about to crush you live on TV|33|0|you|1|1|1|1|0|0|1
KNRHZXJUcvQ|a class gets paid for every teacher who quits|5|9|you|1|1|1|1|0|0|0
MroF1XmHOZw|a fly passes your face; you catch it|29|47|you|1|0|0|1|1|0|0
Nma7BRz1cp0|six a.m., deep under water, no bubbles, you are fine|7|14|you|1|0|1|1|0|0|1
PdLevgvh3qs|six hours in a car with the girl who can't stand you|23|6|you|0|0|1|1|1|1|0
Q0I9ITbx0x4|teacher shouts: turn that phone off; you can't|5|25|you|1|0|1|1|0|0|0
TNPPcgO_Jvo|six floors of stairs, two at a time, not even warm|54|57|you|1|0|1|1|0|0|0
X_wiaDTxSho|ten years in prison for something you didn't do|8|2|you|1|1|1|1|0|1|0
XbXiFizyGko|every man disappears in the middle of a sentence|11|32|you|0|1|1|1|1|0|0
XsGxLAZHxaU|you yawn and forty kids scream|23|27|you|1|0|1|1|0|0|1
Yg_mebAr8tk|every army is hunting you|13|1|you|1|1|1|1|0|0|1
_4UaoCZFXsQ|born: somebody holds you upside down, the room cheers|3|31|you|1|0|1|1|1|0|0
_DUSnKwbYyA|you scratch your nose and fifty kids scream|33|24|you|1|1|1|1|0|1|1
_cdV3kDj4tU|100 rich fools against 100 poor geniuses, who wins|2|57|I|0|0|0|1|1|0|0
a5jgdh51Bkw|a king on the heaviest planet steals stars|10|60|you|0|1|0|1|0|0|0
ch7RZklvrjk|richer than everyone, but nobody sells you a sandwich|13|3|you|1|1|1|1|0|1|1
d6_f4nmH01c|a high number floats over the prettiest girl|3|34|you|1|0|1|1|0|1|1
dH9ORC3_qtA|you ask for a sports car for one dollar|5|25|you|1|1|1|1|1|1|1
fFziW8Hgf84|soon every woman but you will be gone|2|2|you|0|1|1|1|0|1|0
ggRf0ZYzrr8|you sink to the pool floor; people laugh, then stop|31|43|you|1|0|1|1|1|0|0
i6uMvou3VYI|400 pounds of steel come down on your neck|22|0|you|1|1|0|1|0|0|1
i787gPRn38g|night chairlift, your crush in the next seat|34|27|you|1|1|1|1|1|0|0
i7xw0ZRT-DI|my friend jokes about my height every day|19|3|I|1|0|1|1|0|0|0
oE5xwXs1Hps|you write your crush a yes/no note|15|22|you|1|0|1|0|1|0|0
pVUgJt1sDmI|you will be buried alive and dig yourself out|0|1|you|0|1|0|0|1|1|1
qxW9VKPN2GQ|a whole team lies on the grass; you don't sweat|51|65|you|1|0|1|1|1|0|1
ric3a4rv54M|a wasp near your sandwich; your hand is already there|29|49|you|1|0|1|1|1|0|0
s6OW4qFF6sg|the village locks its doors at a sound; you run to it|5|17|you|0|0|1|1|0|0|0
tVv7Umimg6Q|day one it flattened you; day 365 you are bored|3|10|you|1|0|1|1|0|0|1
v-Omw961pb0|the school bus drove into a blizzard|64|3|you|1|1|1|1|0|0|0
zVwIa2uZ5eE|you are not afraid of the most dangerous girl in town|13|16|you|0|0|1|0|0|0|0
zllruWKN3Ks|a wild man in a desert trailer; he is your dad|21|21|you|0|1|1|0|0|1|0"""
K="id first_line premise_s problem_s address cold_open stakes joke number question promise later_scene_first".split()
R=[dict(zip(K,l.split('|'))) for l in D.split('\n')]
for r in R: r['wpm']=sum(t<60 for t,w in O[r['id']]['w'])
w=csv.DictWriter(open('openings.csv','w'),K+['wpm']); w.writeheader(); w.writerows(R)
assert {r['id'] for r in R}==set(O)
X=[r for r in R if S[r['id']]['kind']=='hit']; print('hits',len(X),'flops',len(R)-len(X))
print('premise s quartiles',st.quantiles([int(r['premise_s']) for r in X],n=4),'<=15:',sum(int(r['premise_s'])<=15 for r in X),'| problem',st.quantiles([int(r['problem_s']) for r in X],n=4),'<=10:',sum(int(r['problem_s'])<=10 for r in X),'<=35:',sum(int(r['problem_s'])<=35 for r in X))
print('wpm',st.quantiles([r['wpm'] for r in X],n=4),'you',sum(r['address']=='you' for r in X))
full=[len(O[r['id']]['w'])/O[r['id']]['w'][-1][0]*60 for r in X]; print('whole film wpm',[round(x) for x in st.quantiles(full,n=4)])
for f in K[5:]:
    a=[r for r in X if r[f]=='1']; b=[r for r in X if r[f]=='0']; m=lambda L,k:round(st.median(H[k][r['id']] for r in L if r['id'] in H[k]),2) if L else None
    print(f"{f:18} {len(a)}/{len(X)} = {100*len(a)//len(X)}% | hold with {m(a,'hold')} without {m(b,'hold')} | late {m(a,'late')} / {m(b,'late')} | median x {st.median(S[r['id']]['x'] for r in a):.0f} / {st.median(S[r['id']]['x'] for r in b) if b else 0:.0f}")
for f in('premise_s','problem_s','wpm'):
    v=[(float(r[f]),H['hold'][r['id']]) for r in X if r['id'] in H['hold']]; print('corr',f,'hold',round(st.correlation(*zip(*v)),2),'n',len(v))
