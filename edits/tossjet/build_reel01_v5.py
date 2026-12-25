"""TossJet Reel 01 v5 = v4 cut and audio with text per edits/REEL_ON_SCREEN_TEXT.md.
Run build_reel01_v4.py first (uses its segments and audio). usage: build_reel01_v5.py <Montserrat.ttf> <emoji_dir> <v4 workdir>"""
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
FT,EM,W=sys.argv[1:4]; T=14.0; REV=3.0; CTA=round(T*.8*30)/30; CX=510; ST=8
def run(*c): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*c],check=True)
def line(t,emo,s):
    F=ImageFont.truetype(FT,s)
    try: F.set_variation_by_axes([700])
    except OSError: pass
    im=Image.new('RGBA',(1600,300),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((200,150),t,font=F,fill='white',stroke_width=ST,stroke_fill='black',anchor='ls')
    if emo: im.alpha_composite(Image.open(f'{EM}/{emo}.png').convert('RGBA').resize((s,s),Image.LANCZOS),(int(200+d.textlength(t,font=F)+ST+10),int(150-s*.86)))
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
    bb=out.getchannel('A').getbbox(); print(name,'size',s,'bbox',bb,'width',bb[2]-bb[0])
    assert bb[0]>=120 and bb[2]<=900 and bb[1]>=320 and bb[3]<=1440 and bb[2]-bb[0]<=780
    out.save(f'{W}/{name}.png')
cap('hook5',[('Do NOT let a',None),('boy mom see this','1f60d')],440)
cap('cta5',[('Comment JET',None),('if you want one','1f4ac')],1180)
n=9; I=[x for i in range(n) for x in('-i',f'{W}/s{i}.mov')]+['-i',f'{W}/hook5.png','-i',f'{W}/cta5.png']
# concat with audio so every cut lands exactly where v4's does (video-only concat drifts)
fc=''.join(f'[{i}:v][{i}:a]' for i in range(n))+f"concat=n={n}:v=1:a=1[c][x];[x]anullsink;[c]fps=30,tpad=stop_mode=clone:stop_duration=0.5[j];"
fc+=f"[j][{n}:v]overlay=enable='lt(t,{REV}-0.001)'[h];[h][{n+1}:v]overlay=enable='gte(t,{CTA}-0.001)',trim=0:{T},format=yuv420p[v]"
run(*I,'-filter_complex',fc,'-map','[v]','-t',str(T),'-c:v','libx264','-crf','17','-preset','fast','-r','30',f'{W}/v5.mp4')
for k in('BeMyBaby','NoMusic'): run('-i',f'{W}/v5.mp4','-i',f'reel01_v4_{k}.mp4','-map','0:v','-map','1:a','-c','copy','-t',str(T),'-movflags','+faststart',f'reel01_v5_{k}.mp4')
