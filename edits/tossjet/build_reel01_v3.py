"""TossJet Reel 01 v3, per edits/REEL_EDITING_FRAMEWORK.md. usage: build_reel01_v3.py <song.mp3> <emoji_dir> <workdir>"""
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
SONG,EM,W=sys.argv[1:4]
T=15.0; REV=2.42; DROP=130.72; SS=DROP-REV; CTA=10.5; X=3.2   # X = start of zoomin transition
def run(*c): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*c],check=True)
def cap(name,line,emo,cy,size):
    F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',size); im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=d.textlength(line,font=F); g=16 if emo else 0; tw=w+(g+size if emo else 0); x=540-tw/2
    d.text((x,cy),line,font=F,fill='white',anchor='lm')
    if emo: im.alpha_composite(Image.open(f'{EM}/{emo}.png').convert('RGBA').resize((size,size),Image.LANCZOS),(int(x+w+g),int(cy-size/2)))
    im.save(f'{W}/{name}.png')
def shade(name,top):  # soft darkening of the picture behind the text, not a text shadow
    im=Image.new('L',(1,1920)); n=640
    for y in range(1920):
        k=(1-y/n)*1.6 if top else (y-1150)/260; im.putpixel((0,y),int(max(0,min(1,k))*(120 if top else 165)))
    o=Image.new('RGBA',(1080,1920),(0,0,0,0)); o.putalpha(im.resize((1080,1920))); o.save(f'{W}/{name}.png')
cap('h1','Do NOT let a boy mom',None,230,88); cap('h2','see this','1f60d',336,88)
cap('c1','Comment “JET”',None,1440,92); cap('c2','and I’ll send you the link','2708-fe0f',1552,68); shade('st',1); shade('sb',0)
import os; SKIP=os.environ.get('SKIP')  # SKIP=1 reuses the rendered segments
B='draft_B.mp4'; C='rc_C.mp4'
SEG=[(B,.3583,.9583,.6),(B,.9583,1.7083,1.82),(B,1.7083,2.7917,1.08),(B,3.2083,4.4167,1.2083),(B,4.4167,5.7083,1.2917),(C,0,3.7,3.7),(C,4.70,5.80,1.1),(B,9.8333,12.5333,2.7),(B,13.1667,14.9667,1.8)]
G='scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,eq=saturation=1.08,colorbalance=rm=0.02:bm=-0.02,unsharp=5:5:0.5'
for i,(f,a,b,d) in enumerate([] if SKIP else SEG):
    k=d/(b-a); slow=k>1.2
    vf=f'trim={a}:{b},setpts=(PTS-STARTPTS)*{k:.5f},'+('minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if slow else 'fps=30,')+f'tpad=stop_mode=clone:stop_duration=0.3,{G},trim=0:{d},setpts=PTS-STARTPTS'
    r=(1/k)**.5; af=f'atrim={a}:{b},asetpts=PTS-STARTPTS,'+(f'atempo={r:.4f},atempo={r:.4f},' if slow else '')+f'aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={d-.03}:d=0.03'
    run('-i',f,'-filter_complex',f'[0:v]{vf}[v];[0:a]{af}[a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','pcm_s16le',f'{W}/s{i}.mov')
n=len(SEG); inp=[x for i in range(n) for x in('-i',f'{W}/s{i}.mov')]
fc=''.join(f'[{i}:v][{i}:a]' for i in range(3))+'concat=n=3:v=1:a=1[v1][a1];'+''.join(f'[{i}:v][{i}:a]' for i in range(3,n))+f'concat=n={n-3}:v=1:a=1[v2][a2];'
fc+=f'[v1]settb=1/30,fps=30[p1];[v2]settb=1/30,fps=30[p2];[p1][p2]xfade=transition=zoomin:duration=0.3:offset={X}[v];[a1][a2]acrossfade=d=0.3[a]'
if not SKIP: run(*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',f'{W}/base.mov')
Z=f'(1.05-0.05*min(t/{X},1))'
caps=[('st',0,X),('h1',0,X),('h2',0,X),('sb',CTA,T+1),('c1',CTA,T+1),('c2',CTA+.3,T+1)]
v=f"[0:v]scale=w='2*trunc(1080*{Z}/2)':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,drawbox=c=white@0.45:t=fill:enable='between(t,{REV},{REV+.06})',drawbox=c=white@0.2:t=fill:enable='between(t,{REV+.061},{REV+.13})'[x0];"
for i,(c,a,b) in enumerate(caps): v+=f"[x{i}][{i+1}:v]overlay=enable='gte(t,{a})*lt(t,{b})'[x{i+1}];"
v+=f'[x{len(caps)}]trim=0:{T},format=yuv420p[v];'
ci=[y for c,*_ in caps for y in('-i',f'{W}/{c}.png')]; m=len(caps)+1
vol=f"if(lt(t,{REV-.02}),0.55,if(between(t,6.2,7.35),0.16,if(between(t,13.2,14.7),0.2,0.6)))"
ONLY=os.environ.get('ONLY')  # 1 = music, 0 = NoMusic
for music,out in((1,'reel01_v3_BeMyBaby.mp4'),(0,'reel01_v3_NoMusic.mp4')):
    if ONLY and int(ONLY)!=music: continue
    if music: a=f"[0:a]volume='if(between(t,6.2,7.35)+between(t,13.2,14.9),1.15,1.8)':eval=frame[am];[{m}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume='{vol}':eval=frame[mu];[am][mu]amix=inputs=2:normalize=0:duration=first,"
    else: a="[0:a]volume='if(between(t,6.2,7.35)+between(t,13.2,14.9),1.15,1.8)':eval=frame,"
    a+=f'afade=t=out:st={T-.6}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{T},aresample=48000[a]'
    run('-i',f'{W}/base.mov',*ci,*(['-ss',str(SS),'-t','16','-i',SONG] if music else []),'-filter_complex',v+a,'-map','[v]','-map','[a]','-t',str(T),'-c:v','libx264','-crf','17','-preset','fast','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart',out)
