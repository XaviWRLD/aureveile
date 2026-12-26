"""Hook + CTA text for the FX520 Reels, per edits/REEL_ON_SCREEN_TEXT.md. CTA starts at 80% and holds to the end.
usage: caption_fx520.py <Montserrat_700Bold.ttf> <emoji_dir> <workdir> <src_dir> <out_dir>"""
import sys,subprocess,json
from PIL import Image,ImageDraw,ImageFont
FT,EM,W,SRC,OUT=sys.argv[1:6]; CX=510; ST=8
JOBS={ # file: (hook lines, hook y, hook end s, CTA y)
 '5_cookie_jar':([('Boy moms, try the',None),('phone jar trick','1f440')],1180,4.54,1180),
 '1_paper_planes':([('Boy moms, paper',None),('planes are OVER','2708-fe0f')],1180,4.04,1180),
 '3_kitchen_blinds':([('Wives, do NOT buy',None),('your husband this','1f62d')],1340,4.54,1340)}
CTA=[('Comment JET',None),('for the link','1f4ac')]
def line(t,e,s):
    F=ImageFont.truetype(FT,s); im=Image.new('RGBA',(1600,300),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((200,150),t,font=F,fill='white',stroke_width=ST,stroke_fill='black',anchor='ls')
    if e: im.alpha_composite(Image.open(f'{EM}/{e}.png').convert('RGBA').resize((s,s),Image.LANCZOS),(int(200+d.textlength(t,font=F)+ST+10),int(150-s*.86)))
    b=im.getchannel('A').getbbox(); assert b[0]>0 and b[1]>0 and b[2]<1600 and b[3]<300; return im,b
def cap(name,lines,cy):
    s=68
    while True:
        L=[line(t,e,s) for t,e in lines]
        if max(b[2]-b[0] for _,b in L)<=740 or s<=56: break
        s-=2
    lh=round(82*s/68); out=Image.new('RGBA',(1080,1920),(0,0,0,0)); base=[i*lh for i in range(len(L))]
    top=min(y+b[1]-150 for y,(_,b) in zip(base,L)); bot=max(y+b[3]-150 for y,(_,b) in zip(base,L)); off=round(cy-(top+bot)/2)
    for y,(im,b) in zip(base,L): out.alpha_composite(im.crop(b),(round(CX-(b[2]-b[0])/2),y+off+b[1]-150))
    bb=out.getchannel('A').getbbox(); print(name,'size',s,'bbox',bb)
    assert bb[0]>=120 and bb[2]<=900 and bb[1]>=320 and bb[3]<=1440 and bb[2]-bb[0]<=780
    out.save(f'{W}/{name}.png')
P=[]
for k,(h,hy,he,cy) in JOBS.items():
    cap(k+'_h',h,hy); cap(k+'_c',CTA,cy); src=f'{SRC}/draft_{k}.mp4'
    T=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src])); c=T*.8; print(k,'CTA at',round(c,2),'of',round(T,2))
    P.append(subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-i',f'{W}/{k}_h.png','-i',f'{W}/{k}_c.png','-filter_complex',
     f"[0:v]scale=1080:1920:flags=lanczos,setsar=1[v];[v][1:v]overlay=enable='lt(t,{he})'[a];[a][2:v]overlay=enable='gte(t,{c:.3f})',format=yuv420p[o]",
     '-map','[o]','-map','0:a','-c:v','libx264','-crf','20','-preset','fast','-c:a','copy','-movflags','+faststart',f'{OUT}/preview_{k}.mp4']))
assert all(p.wait()==0 for p in P)
