import json,subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as TP
O=sys.argv[1]; F=json.load(open('films.json'))
def pcm(p,ss,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p,'-t',str(d),'-vn','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
def px(p,ss): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',p,'-frames:v','1','-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).astype(float)
T=0; J=[]
for k,p,t in F:
    n=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',p],text=True).strip().strip(',')); J.append((k,p,T,n/30)); T+=n/30+1
def one(a):
    k,p,T,D=a; r=[]
    for f in (.1,.9):
        s=D*f; x=pcm(p,s,12); y=pcm(O,T+s,12); m=min(len(x),len(y)); x=x[:m]-x[:m].mean(); y=y[:m]-y[:m].mean()
        c=np.fft.irfft(np.fft.rfft(x,2*m).conj()*np.fft.rfft(y,2*m)); i=int(np.argmax(c)); i=i-2*m if i>m else i
        r.append(f'{i/8:.1f}ms'); r.append(f'pic{np.abs(px(p,s+.01)-px(O,T+s+.01)).mean():.1f}')
    return f'{k:12s} start {T:8.1f} '+' '.join(r)+f' black {px(O,T+D+.5).mean():.1f}'
with TP(4) as e: print('\n'.join(e.map(one,J)))
