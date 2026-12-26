#!/bin/bash
# waits for the downloads, measures everything with 2 workers, then makes the blind set
cd "$(dirname "$0")"; P=../../tools/whisper-venv/bin/python; export OPENBLAS_NUM_THREADS=1
while true; do F=0; grep -qE "^done|STOP" grab.log && F=1
  $P measure.py 0 2 & $P measure.py 1 2 & wait
  [ $F = 1 ] && break; done
python3 - <<'PY'
import csv,json,os,random,shutil
R=[r for r in csv.DictReader(open('pairs.csv')) if os.path.exists(f"rivals/{r['id']}.json")]
random.seed(26); random.shuffle(R); os.makedirs('blind',exist_ok=True); os.makedirs('lead_only',exist_ok=True); K={}
for n,r in enumerate(R,1):
    c=f'R{n:02}'; i=r['id']; d=json.load(open(f'rivals/{i}.json')); info=json.load(open(f'rivals/{i}.info.json'))
    K[c]=dict(id=i,kind=r['kind'],channel=r['channel'],title=info['title'],views=info.get('view_count'),date=info.get('upload_date'),subs=info.get('channel_follower_count'),dur=info.get('duration'))
    shutil.copy(f'rivals/{i}_sheet.jpg',f'blind/{c}.jpg'); w=d['words']; cuts=[x for x in d['cuts'] if x<=120]
    L=[];cur=[]
    for a,b,t in w:
        if cur and (a-cur[-1][1]>.55 or cur[-1][2][-1:] in '.?!'): L.append(cur);cur=[]
        cur.append((a,b,t))
    if cur:L.append(cur)
    open(f'blind/{c}.txt','w').write(f"title: {info['title']}\nwords in first 60 s: {sum(a<60 for a,_,_ in w)}   picture cuts 0-30 s: {sum(x<30 for x in cuts)}, 30-60 s: {sum(30<=x<60 for x in cuts)}, 60-120 s: {sum(x>=60 for x in cuts)}\n"+"\n".join(f"{l[0][0]:6.1f} {' '.join(x[2] for x in l)}" for l in L)+"\n")
json.dump(K,open('lead_only/key.json','w'),indent=1); print(len(K),'blind files',sum(k['kind']=='hit' for k in K.values()),'hits')
PY
echo PREP DONE
