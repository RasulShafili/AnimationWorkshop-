#!/bin/bash
cd /home/rasul/Desktop/Animations/research/sleepmix
python3 - <<'P' > list0
import json,subprocess
for i,(k,p,t) in enumerate(json.load(open('films.json')),1):
    n=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p],text=True).strip().strip(',')
    print(f'{i:02d}',p,n,sep='\0',end='\0')
P
xargs -0 -n3 -P2 bash -c 'bash seg.sh "$0" "$1" "$2"' < list0
touch segs.done
