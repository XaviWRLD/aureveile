"""Four 480p draft Reels: own hook clip + shared plop clip + shared CTA clip. Text per edits/REEL_ON_SCREEN_TEXT.md.
usage: python3 build_drafts.py <Montserrat.ttf> <workdir>   (run in edits/doxie)"""
import sys,subprocess,re
from PIL import Image,ImageDraw,ImageFont
FT,W=sys.argv[1:3]; CX=510; ST=8; NOTO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
def ff(*c): return subprocess.run(['ffmpeg','-nostdin','-hide_banner','-y',*c],capture_output=True,text=True)
def ok(r):
    if r.returncode: sys.exit(r.stderr[-1500:])
def emoji(ch,s):
    im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ImageFont.truetype(NOTO,109),embedded_color=True)
    return im.crop(im.getbbox()).resize((s,s),Image.LANCZOS)
def cap(name,lines,cy):
    s=68; im0=lambda t,s:ImageFont.truetype(FT,s).getlength(t)
    w=lambda t,e,s:im0(t,s)+2*ST+((s+12) if e else 0)
    while max(w(t,e,s) for t,e in lines)>740 and s>56: s-=2
    F=ImageFont.truetype(FT,s); lh=round(82*s/68); out=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(out)
    y=cy-lh*(len(lines)-1)/2
    for t,e in lines:
        x=CX-w(t,e,s)/2+ST; d.text((x,y),t,font=F,fill='white',stroke_width=ST,stroke_fill='black',anchor='lm')
        if e: out.alpha_composite(emoji(e,s),(round(x+im0(t,s)+ST+4),round(y-s/2)))
        y+=lh
    b=out.getchannel('A').getbbox(); print(name,'size',s,'bbox',b); assert b[0]>=120 and b[2]<=900 and b[1]>=320 and b[3]<=1440
    out.save(f'{W}/{name}.png')
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',ff('-i',f,'-af','ebur128','-f','null','-').stderr)[-1])
def seg(src,ss,t,crop,out):
    g=max(-12,min(9,-19-lufs(src)))  # quiet rooms: no more than +9 dB, so hiss stays low
    vf=(crop+',' if crop else '')+'scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1'
    ok(ff('-ss',str(ss),'-t',str(t),'-i',src,'-vf',vf,'-af',f'volume={g}dB,alimiter=limit=0.8,afade=t=in:d=0.02,afade=t=out:st={t-.03}:d=0.03,aresample=48000','-ac','2','-c:v','libx264','-crf','16','-preset','fast','-c:a','pcm_s16le',out))
H={ # name: src, start, length, crop, hook lines, text centre
 'Main_press':('Main_press_v3_480.mp4',.4,4.4,'crop=iw*.8:ih*.8:iw*.07:ih*.14',[('He\u2019s been waiting',None),('for this all day','\U0001F62D')],800),
 'A_babies':('A_babies_480.mp4',0,4.8,None,[('He thinks these',None),('are his babies','\U0001F979')],400),
 'B_race':('B_race_480.mp4',0,4.9,None,[('Our dachshund takes',None),('the Sunday wiener race',None),('very seriously','\U0001F3C1')],0),
 'C_mom':('C_mom_480.mp4',0,4.8,None,[('We made mom 12 tiny',None),('versions of her',None),('favorite child','\U0001F415')],0)}
CY={'B_race':1240,'C_mom':1325}
END={'B_race':2.8,'C_mom':3.4}  # hook text leaves before the ice passes under it; default: end of the hook clip
only=sys.argv[3:] or list(H)
seg('S1_plop_480.mp4',0,4,None,f'{W}/s1.mov'); seg('S2_cta_480.mp4',0,3,None,f'{W}/s2.mov')
cap('cta',[('Comment DOXIE',None),('if you want one','\U0001F4AC')],1340)
for n in only:
    src,ss,t,crop,lines,cy=H[n]; seg(src,ss,t,crop,f'{W}/{n}.mov'); cap('h_'+n,lines,CY.get(n,cy))
    T=t+7; C=round(T*.8*30)/30
    ok(ff('-i',f'{W}/{n}.mov','-i',f'{W}/s1.mov','-i',f'{W}/s2.mov','-i',f'{W}/h_{n}.png','-i',f'{W}/cta.png','-filter_complex',
     f"[0:v][0:a][1:v][1:a][2:v][2:a]concat=n=3:v=1:a=1[v][a];[v][3:v]overlay=enable='lt(t,{END.get(n,t)}-0.001)'[h];[h][4:v]overlay=enable='gte(t,{C}-0.001)',format=yuv420p[o]",
     '-map','[o]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-c:a','aac','-b:a','192k','-movflags','+faststart',f'DRAFT_{n}.mp4'))
    print(n,'length',T,'CTA at',C,'LUFS',lufs(f'DRAFT_{n}.mp4'))
