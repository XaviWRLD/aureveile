import cv2,numpy as np
im=cv2.imread('../store/tossjet-jet-cutout.png',-1); b0,a=im[:,:,:3],im[:,:,3]; b=b0.copy()
def clone(poly,sx,sy):  # cover the printed model mark with clean foam taken from (x+sx,y+sy)
    m=np.zeros(a.shape,np.uint8); cv2.fillPoly(m,[np.array(poly)],255); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),5)[...,None]/255.
    b[:]=(b*(1-m)+np.roll(b0,(-sy,-sx),(0,1))*m).astype(np.uint8)
clone([(965,255),(1040,255),(1040,430),(965,430)],60,190)
clone([(1410,860),(1700,920),(1700,965),(1410,905)],-300,-100)
cv2.imwrite('jet_clean.png',np.dstack([b,a]))
