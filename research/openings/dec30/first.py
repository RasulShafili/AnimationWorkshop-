"""first.py : words of the FINISHED package film (out/words.json, or out/recut/words.txt) with seconds, first 150 s, for each film"""
import json,os,re
for f in 'lastplace giants lunchchef gullrock tensec wrongkid weakest lend believe'.split():
    p=f'{f}/out/recut/words.txt'
    w=None
    if os.path.exists(p):
        t=open(p).read(); print(f'##### {f} (recut words.txt)'); print(t[:2600]); continue
    w=json.load(open(f'{f}/out/words.json')); print(f'##### {f}')
    line=[];st=None
    for a,b,x in w:
        if a>150: break
        if st is None: st=a
        line.append(x)
        if x[-1] in '.?!': print(f'{st:6.1f} '+' '.join(line)); line=[];st=None
