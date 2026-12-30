# sync, picture and gap check of the joined film against every source, honours plan.json cuts
import json,subprocess,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as TP
O=sys.argv[1]; J=json.load(open('plan.json'))['P']
def pcm(p,ss,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',p,'-t',str(d),'-vn','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
def px(p,ss): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',p,'-frames:v','1','-vf','scale=160:90,format=gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).astype(float)
def one(q):
    p,T,D=q['p'],q['start'],q['n']/30; r=[]; bad=False
    for f in (.1,.5,.9):
        s=D*f; x=pcm(p,s,12); y=pcm(O,T+s,12); m=min(len(x),len(y)); x=x[:m]-x[:m].mean(); y=y[:m]-y[:m].mean()
        c=np.fft.irfft(np.fft.rfft(x,2*m).conj()*np.fft.rfft(y,2*m)); i=int(np.argmax(c)); i=i-2*m if i>m else i
        d=np.abs(px(p,s+.01)-px(O,T+s+.01)).mean(); bad|=abs(i/8)>40 or d>4; r.append(f'{i/8:.1f}ms pic{d:.1f}')
    b=px(O,T+D+.5).mean(); z=np.abs(pcm(O,T+D+.1,.8)); g=z.max() if len(z) else 0; bad|=b>4 or g>60
    return f"{q['i']:02d} {q['k']:13s} {T:8.1f} "+' | '.join(r)+f' | gap black {b:.1f} sound {g:.0f} '+('BAD' if bad else 'ok')
with TP(6) as e: print('\n'.join(e.map(one,J)))
