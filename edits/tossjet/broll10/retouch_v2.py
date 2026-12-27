"""Free retouches: 04 = remove controller branding and wing letters; 07 = jet scaled to true size (head height)."""
import cv2, numpy as np
a=cv2.imread('04_controller_swap_v2.png'); K=a.shape[1]/1620
m=np.zeros(a.shape[:2],np.uint8)
c=lambda x,y,r: cv2.circle(m,(int(((x-800)/2.143+60)*K),int((y/2.143+1740)*K)),int(r/2.143*K),255,-1)
for x,y,r in [(937,163,25),(988,161,25),(915,195,25),(967,196,25),(960,274,29),(996,226,18),(1046,232,17),(1033,267,18)]: c(x,y,r)
def poly(p): cv2.fillPoly(m,[np.array([[((x-800)/1.731+1090)*K,((y-686)/1.731+1690)*K] for x,y in p],np.int32)],255)
poly([(1140,805),(1170,810),(1172,878),(1144,878)]); poly([(1392,1008),(1520,1035),(1516,1056),(1388,1036)])
s=cv2.resize(a,None,fx=1/K,fy=1/K,interpolation=cv2.INTER_AREA); ms=cv2.resize(m,(s.shape[1],s.shape[0]))
f=cv2.inpaint(s,(ms>20).astype(np.uint8)*255,4,cv2.INPAINT_TELEA)
f=np.clip(f.astype(np.float32)+(np.random.default_rng(1).normal(0,2.5,f.shape)*(ms[:,:,None]>20)),0,255).astype(np.uint8)
cv2.imwrite('04_controller_swap_v2.jpg',f,[1,92])
b=cv2.resize(cv2.imread('07_snow_day_v2.png'),(1620,2880),interpolation=cv2.INTER_AREA)
x0,x1,y0,y1=330,825,760,1085
roi=b[y0:y1,x0:x1]; 
bg=np.zeros_like(roi,np.float32); h,w=roi.shape[:2]                      # smooth sky from the borders
X,Y=np.meshgrid(np.linspace(-1,1,w),np.linspace(-1,1,h)); e=np.zeros((h,w),bool); e[:22]=e[-22:]=True; e[:,:22]=e[:,-22:]=True
F=lambda X,Y: np.stack([np.ones_like(X),X,Y,X*Y,X*X,Y*Y,X**3,Y**3],-1)
for i in range(3):
    q,*_=np.linalg.lstsq(F(X[e],Y[e]),roi[:,:,i][e].astype(np.float32),rcond=None); bg[:,:,i]=F(X,Y)@q
d=np.abs(roi-bg).max(2); al=cv2.morphologyEx((d>16).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15)))
n,l,st,_=cv2.connectedComponentsWithStats(al); al=(l==1+st[1:,4].argmax()).astype(np.uint8)
al=cv2.GaussianBlur(al.astype(np.float32),(0,0),1.2)
hole=cv2.GaussianBlur(cv2.dilate((al>.01).astype(np.uint8),np.ones((31,31))).astype(np.float32),(0,0),9)[:,:,None]
clean=roi*(1-hole)+(bg+np.random.default_rng(2).normal(0,.5,bg.shape))*hole
k=.6; j=cv2.resize(roi,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32); A=cv2.resize(al,(j.shape[1],j.shape[0]))[:,:,None]
oy,ox=(h-j.shape[0])//2,(w-j.shape[1])//2; r=clean[oy:oy+j.shape[0],ox:ox+j.shape[1]]
clean[oy:oy+j.shape[0],ox:ox+j.shape[1]]=r*(1-A)+j*A
b[y0:y1,x0:x1]=np.clip(clean,0,255); cv2.imwrite('07_snow_day_v2.jpg',b,[1,92])
