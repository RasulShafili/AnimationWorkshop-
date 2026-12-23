"""all captions we have -> rvS_words_all.json {id:{src,lang,w:[(t,word)]}}"""
import re,json,glob,os
def ts(s): h,m,x=s.split(':'); return int(h)*3600+int(m)*60+float(x)
def vtt(p):
    W=[]; last=[]; ALL=open(p,encoding='utf8').read()
    for b in re.split(r'\n\s*\n',ALL):
        m=re.search(r'([\d:.]+) --> ([\d:.]+)',b)
        if not m: continue
        a,e=ts(m[1]),ts(m[2]); L=[l for l in b[b.index(m[0]):].split('\n')[1:] if l.strip()]
        tim=[l for l in L if '<c>' in l]
        if tim or any('<c>' in x for x in [ALL]) and e-a>.05:
            for l in L:
                if '<c>' not in l and (l.strip() in last or not l.strip()): continue
                t=a
                for q in re.split(r'(<[\d:.]+>)',l):
                    if re.fullmatch(r'<[\d:.]+>',q): t=ts(q[1:-1]); continue
                    for w in re.sub(r'<[^>]+>','',q).split(): W.append((round(t,1),w))
        elif e-a>.05:
            t=' '.join(re.sub(r'<[^>]+>','',l) for l in L).split()
            if ' '.join(t) in last: continue
            new=[l for l in L if re.sub(r'<[^>]+>','',l).strip() not in last]
            t=' '.join(re.sub(r'<[^>]+>','',l) for l in new).split()
            for k,w in enumerate(t): W.append((round(a+(e-a)*k/max(1,len(t)),1),w))
        last=[re.sub(r'<[^>]+>','',l).strip() for l in L]
    return W
O={}
for p in glob.glob('meta/*.vtt'): O[os.path.basename(p)[:11]]=dict(src='yt captions',w=vtt(p))
for p in glob.glob('words/*.json'):
    i=os.path.basename(p)[:-5]; j=json.load(open(p))
    if i in O: continue
    W=[]
    for a,e,t in j['seg']:
        t=t.split(); W+=[(round(a+(e-a)*k/max(1,len(t)),1),w) for k,w in enumerate(t)]
    O[i]=dict(src='whisper 180 s '+j['lang'],w=W)
W=[]
for l in open('../../refs_watch/oE5xwXs1Hps/transcript.txt'):
    m=re.match(r'\[(\d+):(\d+)\] (.*)',l)
    if m: W+=[(int(m[1])*60+int(m[2]),w) for w in m[3].split()]
O['oE5xwXs1Hps']=dict(src='refs_watch',w=W)
for o in O.values(): o['w']=[(t,w) for t,w in o['w'] if w not in('[music]','&gt;&gt;','[laughter]')]
json.dump(O,open('rvS_words_all.json','w'))
import sys
for i,o in sorted(O.items()) if len(sys.argv)<2 else []:
    W=o['w']; s=[w for t,w in W if t<60]; print(f"## {i} words {len(W)} last {W[-1][0] if W else 0}s wpm60 {len(s)}\n ",' '.join((f'[{int(t)}]' if k%12==0 else '')+w for k,(t,w) in enumerate(W) if t<66))
