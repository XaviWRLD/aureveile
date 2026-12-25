"""TossJet Reel 01 v4: strictly the user's attached framework (25 Dec 2026): CTA last 2 s, no zoom/flash/transitions, song 0.45.
usage: build_reel01_v4.py <song.mp3> <emoji_dir> <workdir>   env SKIP=1 reuses segments, CTAY=center y"""
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw,ImageFont
SONG,EM,W=sys.argv[1:4]; T=14.0; REV=3.0; DROP=130.72; CTA=12.0; CY=int(os.environ.get('CTAY',1480))
def run(*c): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*c],check=True)
def cap(name,lines,cy):
    # soft darkening of the picture behind the text (not a text shadow or box)
    m=Image.new('L',(1,1920))
    for y in range(1920): m.putpixel((0,y),int(max(0,min(1,(620-y)/300))*115) if cy<960 else int(max(0,min(1,(y-1130)/230))*160))
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); im.putalpha(m.resize((1080,1920))); d=ImageDraw.Draw(im); H=[int(s*1.25) for _,_,s in lines]; y=cy-sum(H)/2
    for (t,e,s),h in zip(lines,H):
        F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s); w=d.textlength(t,font=F); x=540-(w+(16+s if e else 0))/2
        d.text((x,y+h/2),t,font=F,fill='white',anchor='lm')
        if e: im.alpha_composite(Image.open(f'{EM}/{e}.png').convert('RGBA').resize((s,s),Image.LANCZOS),(int(x+w+16),int(y+h/2-s/2)))
        y+=h
    im.save(f'{W}/{name}.png')
cap('hook',[('Do NOT let a boy mom',None,88),('see this','1f60d',88)],230)
cap('cta',[('50% OFF today',None,84),('Comment “JET” for the link','1f4ac',66)],CY)
B='draft_B.mp4'; C='rc_C.mp4'
SEG=[(B,0,.9583,1.2),(B,.9583,1.7083,1.8),(B,1.7083,2.7917,1.0834),(B,3.2083,4.2083,1.0),(B,4.4167,5.4167,1.0),(C,0,3.5,3.5),(C,4.70,5.65,.95),(B,9.8333,11.5,1.6666),(B,13.1667,14.9667,1.8)]
G='scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,eq=saturation=1.08,colorbalance=rm=0.02:bm=-0.02'
def seg(i):
    f,a,b,d=SEG[i]; k=d/(b-a); slow=k>1.1
    vf=f'trim={a}:{b},setpts=(PTS-STARTPTS)*{k:.5f},'+('minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if slow else 'fps=30,')+f'tpad=stop_mode=clone:stop_duration=0.3,{G},trim=0:{d},setpts=PTS-STARTPTS'
    r=(1/k)**.5; af=f'atrim={a}:{b},asetpts=PTS-STARTPTS,'+(f'atempo={r:.4f},atempo={r:.4f},' if slow else '')+f'aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d},afade=t=in:d=0.02,afade=t=out:st={d-.03}:d=0.03'
    run('-i',f,'-filter_complex',f'[0:v]{vf}[v];[0:a]{af}[a]','-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','pcm_s16le',f'{W}/s{i}.mov')
n=len(SEG)
if not os.environ.get('SKIP'):
    with P(3) as p: list(p.map(seg,range(n)))
starts=[round(sum(s[3] for s in SEG[:i]),2) for i in range(n+1)]; print('cuts',starts)
DUCK=[(starts[5]+.55,starts[5]+1.6),(starts[8]+.1,starts[8]+1.4)]
vol='0.45'
for a,b in DUCK: vol=f'if(between(t,{a:.2f},{b:.2f}),0.2,{vol})'
def out(m):
    o=f"reel01_v4_{'BeMyBaby' if m else 'NoMusic'}.mp4"; I=[x for i in range(n) for x in('-i',f'{W}/s{i}.mov')]+['-i',f'{W}/hook.png','-i',f'{W}/cta.png']
    fc=''.join(f'[{i}:v][{i}:a]' for i in range(n))+f"concat=n={n}:v=1:a=1[j][am];[j][{n}:v]overlay=enable='lt(t,{REV})'[h];[h][{n+1}:v]overlay=enable='gte(t,{CTA})',trim=0:{T},format=yuv420p[v];"
    if m: I+=['-ss',str(DROP-REV),'-t','15','-i',SONG]; fc+=f"[{n+2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume='{vol}':eval=frame[mu];[am][mu]amix=inputs=2:normalize=0:duration=first,"
    else: fc+='[am]'
    fc+=f'afade=t=out:st={T-.6}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:{T},aresample=48000[a]'
    t=f'{W}/m{m}.mp4'
    run(*I,'-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(T),'-c:v','libx264','-crf','17','-preset','fast','-r','30','-c:a','aac','-b:a','192k',t)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',t,'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    L=float([l for l in r.splitlines() if l.strip().startswith('I:')][-1].split()[1])
    run('-i',t,'-c:v','copy','-af',f'volume={-14-L}dB,alimiter=limit=0.8:level=0','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o)
with P(2) as p: list(p.map(out,(1,0)))
