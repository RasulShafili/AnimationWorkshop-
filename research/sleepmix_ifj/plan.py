import json,subprocess
CUT=dict(reaction=516.7,discipline=541.5,shift=610.5,mafia_baby=483.35,aura=477.75,timecoin=471.1,adults_gone=476.3,stats=513.5,iq_alien=538.8,never_forget=426.8,ice_age=481.5,asleep=550.35)
T=0; P=[]
for i,(k,p,t) in enumerate(json.load(open('films.json')),1):
    n=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p],text=True).strip().strip(','))
    if k in CUT: n=min(n,round(CUT[k]*30))
    P.append(dict(i=i,k=k,p=p,t=t,n=n,start=T)); T+=n/30+1
json.dump(dict(total=T,P=P),open('plan.json','w'),indent=1)
open('list0','w').write(''.join(f"{q['i']:02d}\0{q['p']}\0{q['n']}\0" for q in P))
print(len(P),'films',f'{int(T//3600)}:{int(T//60%60):02d}:{T%60:04.1f}')
