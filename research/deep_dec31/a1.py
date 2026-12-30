"""first 125 s: words, cuts, silence, loudness, music bed. hits / flops / ours"""
import json,glob,os,re,subprocess,statistics as st
from concurrent.futures import ThreadPoolExecutor
S={x['id']:x for x in json.load(open('small_sample.json'))}
L=[(S[os.path.basename(f)[:-4]]['kind'],f) for f in glob.glob('small/*.mp4') if os.path.basename(f)[:-4] in S]+[('ours',f) for f in glob.glob('blind2/ours/*.mp4')]
def m(z):
    k,f=z; o=dict(kind=k,f=f)
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-t','125','-i',f,'-vn','-af','ebur128,silencedetect=n=-38dB:d=0.35','-f','null','-'],capture_output=True,text=True).stderr
    g=re.findall(r'I:\s+(-?[\d.]+) LUFS',e); r=re.findall(r'LRA:\s+(-?[\d.]+) LU',e); o['lufs']=float(g[-1]) if g else None; o['lra']=float(r[-1]) if r else None
    o['silence_s']=sum(map(float,re.findall(r'silence_duration: ([\d.]+)',e)))
    j=f[:-4]+'.json'
    if os.path.exists(j):
        d=json.load(open(j)); w=[x for x in d['words'] if x[0]<120]; t=' '.join(x[2] for x in w); n=max(1,len(w))
        sn=[s for s in re.split(r'(?<=[.!?])\s+',t) if s.strip()]
        o.update(wpm=n/2,cuts_min=len([c for c in d['cuts'] if (c if not isinstance(c,list) else c[0])<120])/2,words_sentence=n/max(1,len(sn)),questions=t.count('?'),you_per100=100*len(re.findall(r"\byou(r|'\w+)?\b",t,re.I))/n,he_she_per100=100*len(re.findall(r"\b(he|she|him|her|his|mom|dad|mother|father|sister|brother)\b",t,re.I))/n,numbers_per100=100*len(re.findall(r"\d+",t))/n,first_word_s=w[0][0] if w else None)
    return o
with ThreadPoolExecutor(3) as p: O=list(p.map(m,L))
json.dump(O,open('a1.json','w'))
ks=['lufs','lra','silence_s','wpm','cuts_min','words_sentence','questions','you_per100','he_she_per100','numbers_per100','first_word_s']
print(f"{'':16}"+''.join(f"{k:>22}" for k in ('shit','sflop','ours')))
for q in ks:
    r=''
    for k in ('shit','sflop','ours'):
        v=[o[q] for o in O if o['kind']==k and o.get(q) is not None]; r+=f"{st.median(v):8.1f} ({min(v):.1f}..{max(v):.1f}) n{len(v)}".rjust(22) if v else '-'.rjust(22)
    print(f"{q:16}{r}")
