"""Hide the strip of boxes that peeks out during the teases: stretch the blanket down (and out) over it."""
import cv2,numpy as np
from scipy.ndimage import minimum_filter1d,maximum_filter1d,gaussian_filter1d
def masks(im):
    h,s,v=cv2.split(cv2.cvtColor(im,cv2.COLOR_BGR2HSV)); b,g,r=[c.astype(int) for c in cv2.split(im)]
    blanket=(h>=104)&(h<=116)&(s>95)&(b-r>22)
    box=(((h<=25)|(h>=172))&(s>165)&(v>105)&(r-b>90))|((h>=117)&(h<=135)&(s>85)&(v<130))
    return blanket,box
def cover(im,dbg=False):
    H,W=im.shape[:2]; bl,bx=masks(im)
    k=np.ones((5,5),np.uint8); bx=cv2.morphologyEx(bx.astype(np.uint8),cv2.MORPH_OPEN,k)
    roi=np.zeros_like(bx); roi[1250:1580,90:1000]=1; bx=bx*roi
    cols=np.where(bx.sum(0)>8)[0]
    if len(cols)<25: return im
    ys=np.where(bx.sum(1)>15)[0]
    if len(ys)==0: return im
    P=int(ys.max())+4                      # pallet top
    x0,x1=int(cols.min()),int(cols.max())
    out=im.astype(np.float32)
    # 1. sides: where a box pokes out left/right of the blanket, push the blanket edge out
    c=(x0+x1)//2; mx,my=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    solid=cv2.morphologyEx(bl.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,25),np.uint8))
    for side in (0,1):
        need=np.zeros(H); edge=np.full(H,np.nan)
        for y in range(1150,P+1):
            row=np.where(solid[y])[0]
            if len(row)<200: continue
            e=row.min() if side==0 else row.max()
            edge[y]=e; b=np.where(bx[y])[0]
            if len(b): need[y]=max(0,e-x0+9) if side==0 else max(0,x1-e+9)
            if len(b) and ((side==0 and b.min()>e-5) or (side==1 and b.max()<e+5)): need[y]=0
        need[need>110]=0
        if need.max()==0: continue
        ok=~np.isnan(edge); edge=np.interp(np.arange(H),np.where(ok)[0],edge[ok])
        need=gaussian_filter1d(maximum_filter1d(need,91),14); need[P+1:]=0
        for y in np.where(need>0.5)[0]:
            n=need[y]; e=edge[y]
            if side==0:
                a=e+260; o=e-n; x=np.arange(int(o),int(a)); mx[y,x]=e+3+(x-o)*(a-e-3)/(a-o)
            else:
                a=e-260; o=e+n; x=np.arange(int(a),int(o)+1); mx[y,x]=a+(x-a)*(e-3-a)/(o-a)
    im2=cv2.remap(im,mx,my,cv2.INTER_LINEAR)
    # 2. bottom: stretch each column down to the pallet
    _,bx2=masks(im2); bx2=cv2.morphologyEx(bx2.astype(np.uint8),cv2.MORPH_OPEN,k)*roi
    hem=np.full(W,float(P+9))
    for x in range(W):
        y=np.where(bx2[:P+2,x])[0]
        if len(y)>3: hem[x]=y.min()-7
    act=hem<P+9
    if act.any():
        hem=minimum_filter1d(hem,91); hem=gaussian_filter1d(hem,20)
        T=P+9; Y0=850.; mx,my=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
        for x in range(W):
            if hem[x]<T-1.5:
                y=np.arange(int(Y0),T); my[y,x]=Y0+(y-Y0)*(hem[x]-Y0)/(T-Y0)
        o=cv2.remap(im2,mx,my,cv2.INTER_LINEAR).astype(np.float32)
        s2=masks(im2)[0]; a=(hem<T-1.5)&(s2[T+2:T+14].mean(0)<0.4); col=np.arange(W); a&=(col>x0-6)&(col<x1+6)
        for i in range(9): o[T-9+i,a]*=1-0.05*(i+1)      # rolled hem shade
        for i in range(8): o[T+i,a]*=0.55+0.05*i         # soft shadow on the pallet
        im2=np.clip(o,0,255).astype(np.uint8)
    return im2
