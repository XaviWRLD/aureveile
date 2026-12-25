import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
FONT,T=sys.argv[1:3]
def F(s,w=800):
    f=ImageFont.truetype(FONT,s); f.set_variation_by_axes([w]); return f
H="Do NOT let boy\nmoms see this"
C=[(0,3.21,H,None),(3.21,4.42,"He figured it out\nin 10 seconds",None),(4.42,6.42,"Wait for what he\ndoes to Dad...",None),(6.42,7.46,"\"Not now buddy,\nI'm in a meeting\"",100),(7.46,7.75,"Uh oh...",60),(7.75,8.79,"Soft foam nose",10),(8.79,9.79,"...",0),(9.79,10.45,"5 minutes later...",None),(12.96,15.1,"Comment \"JET\"\nif you want one",None)]
inp=[];fc=[]
for i,(a,b,t,bar) in enumerate(C):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); y=250
    for l in t.split('\n'):
        d.text((540,y),l,font=F(80),fill='white',stroke_width=9,stroke_fill='#111',anchor='mm'); y+=100
    if bar is not None:
        y-=8; d.rounded_rectangle((190,y,890,y+106),28,fill=(20,22,46,235)); d.text((225,y+34),"DAD'S PATIENCE",font=F(34),fill='white',anchor='lm'); d.text((855,y+34),f"{bar}%",font=F(34),fill='white',anchor='rm')
        d.rounded_rectangle((225,y+66,855,y+86),10,fill='#444866')
        if bar: d.rounded_rectangle((225,y+66,225+6.3*bar,y+86),10,fill='#3DDC84' if bar>50 else '#FF3B30')
    im.save(f'{T}/{i}.png'); inp+=['-i',f'{T}/{i}.png']
seg=[(1,0,6.4167),(0,6.4583,9.8333),(1,9.8333,15.04)]
f=''.join(f"[{s}:v]trim={a}:{b},setpts=PTS-STARTPTS[v{n}];[{s}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-.03}:d=0.03[a{n}];" for n,(s,a,b) in enumerate(seg))
f+="[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a];[v]scale=1080:1920:flags=lanczos,setsar=1,eq=saturation=1.05[base];[a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aud];"
def run(out,cap):
    g=f; l='base'
    if cap:
        for i,(a,b,*_) in enumerate(C): g+=f"[{l}][{i+2}:v]overlay=enable='gte(t,{a})*lt(t,{b})'[o{i}];"; l=f'o{i}'
    g+=f"[{l}]format=yuv420p[out]"
    subprocess.run(['ffmpeg','-y','-v','error','-i','draft_A.mp4','-i','draft_B.mp4']+(inp if cap else [])+['-filter_complex',g,'-map','[out]','-map','[aud]','-c:v','libx264','-crf','18','-preset','fast','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
run('reel01_draft_captions_NoMusic.mp4',1); run('reel01_draft_clean_NoMusic.mp4',0)
