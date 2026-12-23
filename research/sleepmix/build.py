import json,subprocess,os
os.chdir('/home/rasul/Desktop/Animations/research/sleepmix')
P='/home/rasul/Desktop/YouTube_uzun_videolar/sleepmix_2h/'
F=json.load(open('films.json')); T=0; ch=[]
for i,(k,p,t) in enumerate(F,1):
    n=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p],text=True).strip().strip(','))
    s=int(T+.999); ch.append(f'{s//3600}:{s//60%60:02d}:{s%60:02d} {t.replace(" ?","?")}'); T+=n/30+1
print('total',T); json.dump({'total':T},open('total.json','w'))
open(P+'title.txt','w').write('2 Hours of "What If" Videos to Fall Asleep To\n')
open(P+'description.txt','w').write('''Get comfortable, turn the screen down and let the stories run. 14 full "What If" stories about strange powers that never work quite the way you would want. Two hours, one after another, with the loud moments turned down for bedtime.

'''+'\n'.join(ch)+'''

Which story were you on when you fell asleep? Tell us in the comments tomorrow.

These are 14 full episodes from WhatIfVille, put together for one long night.

#WhatIf #FallAsleep #AnimatedStory #BedtimeStories #WhatIfVille
''')
open(P+'tags.txt','w').write('what if videos to fall asleep to, what if, 2 hours of what if, fall asleep to, sleep stories, bedtime stories, animated story, animated stories to sleep to, what if compilation, superpowers, long videos to fall asleep to, WhatIfVille\n')
open(P+'pinned_comment.txt','w').write('Which story were you on when you fell asleep? (Nobody ever remembers the last one.)\n')
open('v.txt','w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(1,15)))
open('a.txt','w').write(''.join(f"file 'seg/{i:02d}.wav'\n" for i in range(1,15)))
