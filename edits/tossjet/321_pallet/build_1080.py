"""1080p 3-2-1: words moved onto the lifts, boxes hidden on both teases, dead time cut. Frame numbers at 24 fps."""
import subprocess,cv2,numpy as np
from cover import cover
R='TossJet_321_1080p_raw.mp4'; O='TossJet_321_1080p_v2_NoMusic.mp4'; SR=48000
SEG=[(9,37),(64,79),(87,95),(110,193)]; COVER=set(range(14,95))-{71}
cap=cv2.VideoCapture(R); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
idx=[i for a,b in SEG for i in range(a,b)]
raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',R,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
A=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); s=lambda t:int(round(t*SR))
def clip(a,b,g=1.,fi=.02,fo=.05):
    c=A[s(a):s(b)].copy()*g; n=len(c); e=np.minimum(np.minimum(np.arange(n)/(fi*SR),(n-1-np.arange(n))/(fo*SR)),1); return c*e[:,None]
three,two,one=clip(1.69,2.16,2.2),clip(4.0,4.56,1.1),clip(5.70,6.27,1.15)
# take the late "One!" out of the bed and fill it with room tone
a,b=s(5.70),s(6.27); tone=A[s(4.56):s(4.56)+(b-a)].copy(); n=b-a
e=np.minimum(np.minimum(np.arange(n)/(.02*SR),(n-1-np.arange(n))/(.03*SR)),1)[:,None]; A[a:b]=A[a:b]*(1-e)+tone*e
bed=[]
for a,b in SEG:
    c=A[s(a/24):s(a/24)+s((b-a)/24)].copy(); k=s(.008); r=np.linspace(0,1,k)[:,None]; c[:k]*=r; c[-k:]*=r[::-1]; bed.append(c)
mix=np.concatenate(bed); total=len(idx)/24; mix=np.pad(mix,((0,max(0,s(total)-len(mix))),(0,0)))[:s(total)]
at=lambda f:idx.index(f)/24
for w,t in ((three,at(10)-.02),(two,at(66)-.03),(one,at(121)-.05)):
    i=s(max(0,t)); m=min(len(w),len(mix)-i); mix[i:i+m]+=w[:m]
mix[-s(.15):]*=np.linspace(1,0,s(.15))[:,None]; mix*=min(1,.89/np.abs(mix).max()); mix.astype(np.float32).tofile('/tmp/mix321.f32')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','pipe:0','-f','f32le','-ar',str(SR),'-ac','2','-i','/tmp/mix321.f32','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p','-af','volume=3.5dB,alimiter=limit=0.84:level=false','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
G=lambda i: cover(F[i]) if i in COVER else F[i]
for i in idx: p.stdin.write((cv2.addWeighted(G(78),.45,G(87),.55,0) if i==87 else cv2.addWeighted(G(70),.5,G(72),.5,0) if i==71 else G(i)).tobytes())
p.stdin.close(); p.wait(); print(total,'three',at(10),'two',at(66),'one',at(121),'reveal',at(131))
