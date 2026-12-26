# Usage: put full.png (supplier screenshot crop) and Rubik_800ExtraBold.ttf next to this file
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('full.png'); S=4
z=np.array([[20,760],[30,730],[130,620],[190,520],[300,460],[380,405],[414,372],[418,106],[427,92],[478,51],[529,59],[551,72],[581,108],[611,148],[618,142],[640,132],[706,200],[700,60],[700,30],[790,15],[890,55],[895,130],[970,140],[1025,205],[1025,250],[1100,255],[1168,330],[1165,375],[1125,448],[1040,440],[965,420],[970,480],[1052,548],[1000,632],[915,642],[545,555],[320,700],[160,730],[60,765]],float)
poly=z/2+[80,220]
crop=im[200:640,70:690]; off=np.array([70,200])
big=cv2.resize(crop,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
P=((poly-off)*S).astype(np.int32)
m=np.zeros(big.shape[:2],np.uint8); cv2.fillPoly(m,[P],255)
wh=(cv2.GaussianBlur(big,(0,0),2).min(2)>212).astype(np.uint8)
free=((m==0)|(wh==1)).astype(np.uint8)
n,l=cv2.connectedComponents(free,connectivity=4)
bg=(l==l[0,0])
fg=(~bg).astype(np.uint8)*255
fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(fg); fg=np.where(l==1+st[1:,4].argmax(),255,0).astype(np.uint8)
fg=cv2.erode(fg,np.ones((3,3),np.uint8),iterations=2)
a=cv2.GaussianBlur(fg,(0,0),2.2)
den=cv2.bilateralFilter(big,7,18,5)
sh=cv2.addWeighted(den,1.45,cv2.GaussianBlur(den,(0,0),3),-0.45,0)
rgba=np.dstack([cv2.cvtColor(sh,cv2.COLOR_BGR2RGB),a])
jet=Image.fromarray(rgba); jet=jet.crop(jet.getbbox()); jet.save('tossjet-jet-cutout.png'); print(jet.size)
def shadow(c,w,cy):
    s=Image.new('L',c.size,0); d=ImageDraw.Draw(s); x=c.size[0]//2
    d.ellipse([x-w//2,cy-38,x+w//2,cy+38],fill=70)
    from PIL import ImageFilter
    s=s.filter(ImageFilter.GaussianBlur(28)); c.paste((27,31,75),(0,0),s)
def fit(w): return jet.resize((w,int(jet.height*w/jet.width)),Image.LANCZOS)
N=2000; BG=(238,246,252)
c=Image.new('RGB',(N,N),BG); shadow(c,1000,1690); j=fit(1720); c.paste(j,((N-j.width)//2,430),j); c.save('tossjet-foam-rc-jet.png')
F="Rubik_800ExtraBold.ttf"  # @expo-google-fonts/rubik
from PIL import ImageFilter
import math
NAVY=(27,31,75);OR=(255,90,31);YE=(255,203,31)
c=Image.new('RGB',(N,N),BG); shadow(c,1000,1880); j=fit(1180); c.paste(j,(740,110),j); c.paste(j,(80,1000),j); c.save('tossjet-two-jets.png')
# size image: measurement bars
c=Image.new('RGB',(N,N),(255,255,255)); d=ImageDraw.Draw(c); j=fit(1300); c.paste(j,(200,420),j)
f=ImageFont.truetype(F,92); f2=ImageFont.truetype(F,50)
def bar(p,q,lab,sub,lp):
    d.line([p,q],fill=OR,width=12); a=math.atan2(q[1]-p[1],q[0]-p[0])+math.pi/2
    for r in(p,q): d.line([(r[0]-42*math.cos(a),r[1]-42*math.sin(a)),(r[0]+42*math.cos(a),r[1]+42*math.sin(a))],fill=OR,width=12)
    d.text(lp,lab,font=f,fill=NAVY); d.text((lp[0]+4,lp[1]+104),sub,font=f2,fill=(80,86,120))
bar((300,1660),(1580,1010),'10.4 in long','26.5 cm',(1080,1420))
bar((1050,270),(1640,790),'8.1 in wide','20.5 cm',(1370,310))
c.save('tossjet-foam-rc-jet-size.png')
def hero(w,h,jw,pos,ang,name,trails):
    c=Image.new('RGB',(w,h),OR)
    t=Image.new('RGBA',(w,h),(0,0,0,0)); td=ImageDraw.Draw(t)
    j=fit(jw).rotate(ang,expand=True,resample=Image.BICUBIC)
    for (x1,y1,x2,y2,wd,al) in trails:
        L=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/L,(x2-x1)/L
        td.polygon([(x1+nx*wd*.4,y1+ny*wd*.4),(x2+nx*wd*1.6,y2+ny*wd*1.6),(x2-nx*wd*1.6,y2-ny*wd*1.6),(x1-nx*wd*.4,y1-ny*wd*.4)],fill=(255,255,255,int(al*.6)))
    t=t.filter(ImageFilter.GaussianBlur(5)); c.paste(t,(0,0),t)
    al2=Image.new('L',(w,h),0); al2.paste(j.getchannel('A').point(lambda v:int(v*.28)),(pos[0]+40,pos[1]+90)); al2=al2.filter(ImageFilter.GaussianBlur(24)); c.paste((120,30,0),(0,0),al2); c.paste(j,pos,j); c.save(name,quality=90)
hero(2880,1440,1640,(1130,190),0,'tossjet-hero.jpg',[(2380,470,2880,190,26,235),(2470,560,2880,330,26,235)])
hero(1170,1900,1090,(50,1000),0,'tossjet-hero-mobile.jpg',[(900,1190,1170,1040,16,235),(945,1245,1170,1120,16,235)])
