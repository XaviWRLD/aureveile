import cv2,numpy as np,sys
S=sys.argv[1]; im=cv2.imread('storyboard_v4_truesize_raw.png'); k=im.shape[1]/1100; P=lambda *v:[int(a*k) for a in v]
def clean(box,poly=None,yellow_ok=True,red=False):
    x0,y0,x1,y1=P(*box); r=im[y0:y1,x0:x1]; b,g,rd=[r[...,i].astype(int) for i in range(3)]
    m=(rd>b-25)
    if yellow_ok: m&=~((g>rd*.68)&(b<g*.75))
    if red: m=(rd>g+18)&(rd>70)
    m=m.astype(np.uint8)*255
    if poly:
        q=np.zeros_like(m); cv2.fillPoly(q,[np.array([[int(x*k)-x0,int(y*k)-y0] for x,y in poly])],255); m&=q
    m=cv2.dilate(m,np.ones((9,9),np.uint8)); im[y0:y1,x0:x1]=cv2.inpaint(r,m,7,cv2.INPAINT_TELEA)
clean((490,274,548,322),[(494,281),(500,276),(546,313),(540,321)])
clean((490,386,548,434),[(494,425),(540,386),(547,391),(500,433)])
clean((574,338,604,349),red=True); clean((574,360,606,371),red=True)
clean((156,296,184,320),[(158,301),(163,297),(183,313),(179,319)])
clean((152,384,184,412),[(153,406),(177,385),(183,390),(160,411)])
clean((211,336,241,348),red=True); clean((210,357,243,369),red=True)
clean((121,1152,129,1158),red=True); clean((849,1028,855,1038)); clean((851,1048,860,1057),red=True)
# stray wheel in the yard photo
src=im[slice(*P(845,877)),slice(*P(664,690))].copy(); im=cv2.seamlessClone(src,im,np.full(src.shape[:2],255,np.uint8),tuple(P(650.5,861)),cv2.NORMAL_CLONE)
# boop jet to true size, anchored at the nose
fx0,fy0,fx1,fy1=P(890,245,1040,320); f=im[fy0:fy1,fx0:fx1].copy(); a,b,c,d=[int(v*k) for v in(22,16,124,60)]
m=np.zeros(f.shape[:2],np.uint8); cv2.grabCut(f,m,(a,b,c-a,d-b),np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_RECT)
fg=((m==1)|(m==3)).astype(np.uint8)*255
dark=(f.max(axis=2)<105).astype(np.uint8)*255
for X0,Y0,X1,Y1 in [(926,262,954,276),(930,276,946,294),(966,280,984,304)]:
    A,B,C,D=int((X0-890)*k),int((Y0-245)*k),int((X1-890)*k),int((Y1-245)*k); fg[B:D,A:C]|=dark[B:D,A:C]
fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); cv2.imwrite(S+'/m.png',fg)
s=.82; nx,ny=int(23*k),int(27*k); M=np.float32([[s,0,nx*(1-s)],[0,s,ny*(1-s)]]); sz=(f.shape[1],f.shape[0])
bg=cv2.inpaint(f,cv2.dilate(fg,np.ones((19,19),np.uint8)),7,cv2.INPAINT_TELEA)
q=cv2.GaussianBlur(cv2.warpAffine(fg,M,sz),(3,3),0)[...,None]/255.; im[fy0:fy1,fx0:fx1]=(cv2.warpAffine(f,M,sz,flags=cv2.INTER_AREA)*q+bg*(1-q)).astype(np.uint8)
cv2.imwrite('storyboard_v5_truesize_clean.png',im)
