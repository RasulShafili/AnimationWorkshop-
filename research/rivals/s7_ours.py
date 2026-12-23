"""same measures as in the browser (75 s), for our own films"""
import subprocess,numpy as np,glob,os,json
B=os.path.expanduser("~/Desktop/YouTube_uzun_videolar/")
for k in ("hidden","loser","island","rankzero","nolook","sayno"):
    f=max(glob.glob(B+k+"/*.mp4"),key=os.path.getsize); sr=48000
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-t","75","-i",f,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)/32768
    F=[];D=[]
    for i in range(0,len(x)-4096,4096):
        y=x[i:i+4096]; r=np.sqrt((y**2).mean()); D.append(20*np.log10(r+1e-6))
        if r>.03:
            a=y[:2048]; ks=np.arange(150,738,2); z=[2*(a[::2]*y[k:k+2048:2]).sum()/np.sqrt((a*a).sum()*2*(y[k:k+2048:2]**2).sum()+1e-9) for k in ks]; j=int(np.argmax(z))
            if z[j]>.6: F.append(sr/ks[j])
    v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-t","75","-i",f,"-vf","fps=4,scale=48:27","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout,np.uint8).reshape(-1,27*48*3).astype(int)
    c=(abs(np.diff(v,axis=0)).mean(1)>28).sum(); D=np.array(D)
    print(f"{k:9} pitch {np.median(F):.0f} (q25-75 {np.percentile(F,25):.0f}-{np.percentile(F,75):.0f}) big changes/min {c*60/75:.0f} loud p50 {np.percentile(D,50):.0f} quiet p10 {np.percentile(D,10):.0f} gap {np.percentile(D,90)-np.percentile(D,10):.0f} near-silent {100*(D<-45).mean():.0f}%")
