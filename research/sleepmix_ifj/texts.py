import json,os
O=os.path.expanduser('~/Desktop/YouTube_uzun_videolar/sleepmix_3h_ifjitsu/')
J=json.load(open('plan.json')); ch=[]
for q in J['P']:
    s=int(q['start']+.999); ch.append(f"{s//3600}:{s//60%60:02d}:{s%60:02d} {q['t']}")
open(O+'title.txt','w').write('3 Hours of "What If" Videos to Fall Asleep To\n')
open(O+'description.txt','w').write(f'''Turn the screen down, get under the blanket and let the stories run. {len(J['P'])} animated "What If" stories, more than three hours, one after another, with the loud moments turned down for bedtime.

'''+'\n'.join(ch)+'''

Which story was the last one you remember? Tell us in the comments tomorrow.

All of these stories were written and animated by us and first came out one by one on IFJitsu. This is the long, quiet version for one night.

#WhatIf #FallAsleep #AnimatedStory #BedtimeStories #IFJitsu
''')
open(O+'tags.txt','w').write('what if videos to fall asleep to, what if, 3 hours of what if, fall asleep to, sleep stories, bedtime stories, animated story, animated stories to sleep to, what if compilation, what if stories, long videos to fall asleep to, IFJitsu\n')
open(O+'pinned_comment.txt','w').write('Which story was the last one you remember? 😴\n')
print(open(O+'description.txt').read())
