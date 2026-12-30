"""does the title model (trained only on other small channels) rank OUR films? both channels, long films"""
import re,json,numpy as np,runpy,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('m1.py')
m=g['m'];q=g['q']
from scipy.stats import spearmanr
W=[(x['t'],x['v']) for x in g['O'] if 'Hours' not in x['t'] and x['v']>0]
I="""Gained Unlimited Discipline?|436;Woke Up When Your Parents Were Kids?|533;Could Shapeshift Into Anything?|272;r Grandma Woke Up 12 Years Old?|257;r Reaction Time Was 10x Faster?|481;Were Reborn as the Mafia Boss's Baby?|275;Every Adult Disappeared?|154;Could Never Forget Anything?|62;Could See Everyone's IQ?|220;Were Frozen for 1,000 Years?|191;Were Born With Unlimited Aura?|204;Were Elected Mayor at 12?|168;A Zombie Virus Started In The US?|122;Time Became Money?|145;Gravity Turned Off for 5 Seconds Every Day?|78;Could See Everyone's Stats?|109;Teleported Every Time You Thought of a Place?|49;Everyone Fell Asleep Except You?|72;Had Infinite IQ During an Alien Invasion?|104;Were Invisible to Your Own Family?|87;Woke Up 30,000 Years Ago?|58;r Hearing Was 100x Better?|71;Could See How Much Everyone Likes You?|74;Could Hear Everyone's Thoughts?|33;It Rained for 365 Days Straight?|45;AI Turned Against Us? (Day 1 to Day 30)|14;r Money Doubled Every Day?|44"""
J=[]
for s in I.split(';'):
    t,v=s.split('|'); t='What If '+('' if re.match(r'Every Adult|A Zombie|Time B|Gravity|Everyone F|It R|AI T',t) else 'You' if t.startswith('r ') else 'You ')+t; J.append((t,int(v)))
for n,L in (('WhatIfVille',W),('IFJitsu',J)):
    p=[m.predict_proba([t])[0,1] for t,_ in L]; r=spearmanr(p,[v for _,v in L]); print(n,len(L),'Spearman model vs real views %.2f (p %.2f)'%(r.statistic,r.pvalue))
N={'tensec':0}
import glob,os
print('\nfilms waiting:')
for f in ('gullrock','lunchchef','tensec','weakest','lend','wrongkid','believe'):
    t=open(os.path.expanduser(f'~/Desktop/YouTube_uzun_videolar/{f}/title.txt')).read().strip().split('\n')[0]; print(f"{100*np.searchsorted(q,m.predict_proba([t])[0,1])/len(q):4.0f}",f,t)
