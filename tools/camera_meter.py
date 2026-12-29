# camera motion without OpenCV: phase correlation on a 4x3 grid between frames 0.33 s apart; median field = pan, divergence = zoom
import sys,site; sys.path.append(site.getusersitepackages())
import numpy as np,subprocess as sp
name,p,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); W,H,fps,lag=640,384,6,2
raw=sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',p,'-vf',f'fps={fps},scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(np.float32); B=128; win=np.outer(np.hanning(B),np.hanning(B))
P=[(y,x) for y in (0,128,256) for x in (0,128,256,384,512)]
ft=[[np.fft.rfft2((f[y:y+B,x:x+B]-f[y:y+B,x:x+B].mean())*win) for y,x in P] for f in F]
sd=[[f[y:y+B,x:x+B].std() for y,x in P] for f in F]
def pk(A,C):
    R=A*np.conj(C); r=np.fft.irfft2(R/(np.abs(R)+1e-3),s=(B,B)); i=np.unravel_index(r.argmax(),r.shape); v=r.max(); d=[]
    for k,n in enumerate(i):
        g=lambda o:r[tuple((i[q]+(o if q==k else 0))%B for q in (0,1))]; l,m,h=g(-1),g(0),g(1); den=l-2*m+h; o=.5*(l-h)/den if den else 0
        n=n+o; d.append(n-B if n>B/2 else n)
    return d,v
mv=[];cuts=0
for i in range(len(F)-lag):
    if max(np.abs(F[j]-F[j+1]).mean() for j in range(i,i+lag))>25: cuts+=1; continue
    pts=[]
    for q,(y,x) in enumerate(P):
        if min(sd[i][q],sd[i+lag][q])<6: continue
        (dy,dx),v=pk(ft[i+lag][q],ft[i][q])
        if v>.06: pts.append((x+64-W/2,y+64-H/2,dx,dy))
    if len(pts)<5: continue
    q=np.array(pts); A=np.zeros((2*len(q),3)); A[::2,0]=q[:,0];A[::2,1]=1;A[1::2,0]=q[:,1];A[1::2,2]=1; y=q[:,2:].reshape(-1); w=np.ones(len(y))
    for _ in range(8):
        s=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0]; w=1/np.sqrt(np.abs(A@s-y)+.3)
    k=fps/lag; mv.append((abs(s[0])*100*k,np.hypot(s[1],s[2])/W*100*k))
m=np.array(mv); z=m.max(1)
print(f'{name:18s} n={len(m):3d}/{len(F)}  zoom med {np.median(m[:,0]):4.1f}  pan med {np.median(m[:,1]):4.1f} (%/s)  | nearly still <2: {100*(z<2).mean():3.0f}%  gentle 2-10: {100*((z>=2)&(z<10)).mean():3.0f}%  strong >10: {100*(z>=10).mean():3.0f}%')
