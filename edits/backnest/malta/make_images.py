import sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
G=Image.open(sys.argv[1]).convert('RGB');B=Image.open(sys.argv[2]).convert('RGB')
d=ImageDraw.Draw(G);d.rectangle((560,0,910,325),fill='white');d.rectangle((90,644,300,744),fill='white')
def bbox(im,box,t):
    a=np.asarray(im.crop(box)).astype(int);m=a.min(2)<t;ys,xs=np.where(m);return xs.min()+box[0],ys.min()+box[1],xs.max()+box[0],ys.max()+box[1]
gb=(143,197,772,632);bb=(67,247,1018,908)
k=((bb[2]-bb[0])/(gb[2]-gb[0])+(bb[3]-bb[1])/(gb[3]-gb[1]))/2
# search the best alignment on the upper, undamaged part
g=np.asarray(G.convert('L')).astype(float);best=None
bl=np.asarray(B.convert('L')).astype(float)
yy,xx=np.mgrid[330:560:4,160:740:4]
for s in np.arange(k-.03,k+.03,.005):
  for ox in range(-168,-130,2):
    for oy in range(-70,-34,2):
      X=(xx*s+ox).astype(int);Y=(yy*s+oy).astype(int)
      if X.min()<0 or Y.min()<0 or X.max()>=bl.shape[1]:continue
      c=np.corrcoef(np.gradient(g[330:560:4,160:740:4])[0].ravel(),np.gradient(bl[Y,X])[0].ravel())[0,1]
      if best is None or c>best[0]:best=(c,s,ox,oy)
print(best);_,s,ox,oy=best
W,H=G.size;Bw=B.transform((W*2,H*2),Image.AFFINE,(s/2,0,ox,0,s/2,oy),Image.BICUBIC,fillcolor='white')
G2=G.resize((W*2,H*2),Image.LANCZOS)
ga=np.asarray(G2).astype(float);ba=np.asarray(Bw).astype(float);L=ga.mean(2)
YY,XX=np.mgrid[0:H*2,0:W*2];Xs=XX/2*s+ox;Ys=YY/2*s+oy
ok=(Ys>420)&(Ys<750)&(Xs>80)&(Xs<1000)
base=ok&(L<120);
out=np.empty_like(ba)
p=[np.polyfit(L[base],ba[...,c][base],1) for c in range(3)]
rec=np.stack([np.polyval(p[c],L) for c in range(3)],2)
light=L>205;rec[light]=ga[light]
t=np.clip((L-135)/70,0,1)[...,None];rec=rec*(1-t)+ga*t
# keep the real blue photo where it is undamaged
keep=((Ys>240)&(Ys<755)&(Xs>55)&~((Xs>720)&(Ys<400)))|((Xs>520)&(Ys>=755)&(Ys<925)&(Ys<760+(Xs-505)*0.55))
m=np.asarray(Image.fromarray((keep*255).astype('uint8')).filter(ImageFilter.GaussianBlur(6)))[...,None]/255
dark=L<118;hb=np.where(dark.any(0),dark.shape[0]-1-dark[::-1].argmax(0),-1)
prod=((L<245)&(YY<=hb[None,:]-1))
prod=np.asarray(Image.fromarray((prod*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))[...,None]/255
o=(ba*m+rec*(1-m))*prod+ga*(1-prod)
G2=Image.fromarray(np.clip(ga*255/247,0,255).astype('uint8'));o=np.where(prod<.02,o*255/247,o);O=Image.fromarray(np.clip(o,0,255).astype('uint8'))
for im,n in((G2,'gray'),(O,'blue')):
    c=Image.new('RGB',(1500,1500),'white');c.paste(im.crop((180,320,1640,1488)),(20,170));c.resize((1200,1200),Image.LANCZOS).save(n+'.jpg',quality=88)
