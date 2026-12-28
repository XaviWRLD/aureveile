"""PS5 drop Reel: competitor's cut times, text style and sound with our clips.
usage: build_draft.py <hook.mp4> <hook_start_s> <competitor.mp4> <Montserrat_600SemiBold.ttf> <workdir> <out_prefix>
The "Not sold at Walmart" line must stay on the whole store shot."""
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
HK,H0,COMP,FT,W,OUT=sys.argv[1:7]; H0=float(H0)
EM='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
B='../broll10/%s_1080p_NoMusic.mp4'
# file, source start, source length, length in the Reel (competitor cuts: 3.23 5.27 6.53 7.87 9.13 10.5 12.03), gain
C=[(HK,H0,3.2333,3.2333,1.9),
('../unbox_pov/TossJet_unbox_pov_1080p_NoMusic.mp4',.15,3.5,2.0333,.7),
(B%'09_red_barn',.9,1.2667,1.2667,1.0),
(B%'06_missed_shot',2.5,1.3333,1.3333,.8),
(B%'07_snow_day',2.0,1.2667,1.2667,.9),
(B%'03_ball_drop',2.1,1.3667,1.3667,1.0),
(B%'08_sunglasses',2.45,1.5333,1.5333,1.0)]
T=sum(c[3] for c in C); STORE=C[0][3]; CTA=T-C[-1][3]-.9
def run(*c): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*c],check=True)
def emoji(ch,s):
    im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ImageFont.truetype(EM,109),embedded_color=True)
    return im.crop(im.getbbox()).resize((s,s),Image.LANCZOS)
def text(name,lines,cy,s,pill=False):
    out=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(out); F=ImageFont.truetype(FT,s); lh=round(s*1.12); y=cy-lh*(len(lines)-1)/2
    ws=[d.textlength(t,font=F)+len(e)*(s+4) for t,e in lines]
    if pill: d.rounded_rectangle((510-max(ws)/2-28,cy-lh*len(lines)/2-16,510+max(ws)/2+28,cy+lh*len(lines)/2+16),22,fill='white')
    for (t,e),w in zip(lines,ws):
        x=510-w/2; d.text((x,y),t,font=F,fill='black' if pill else 'white',stroke_width=0 if pill else 6,stroke_fill='black',anchor='lm'); x+=d.textlength(t,font=F)+6
        for ch in e: out.alpha_composite(emoji(ch,s),(round(x),round(y-s/2))); x+=s+4
        y+=lh
    bb=out.getchannel('A').getbbox(); print(name,bb); assert bb[0]>=120 and bb[2]<=900
    out.save(f'{W}/{name}.png')
text('hook',[('Every boy mom NEEDS this',''),('instead of more iPad','🤩✈')],352,54)
text('store',[('Not sold at Walmart.',''),('Only at tossjet.shop','')],1190,54,True)
text('cta',[('Comment “JET”',''),('for the link','💗⬇')],1190,72)
I=[];fc=''
for i,(f,a,l,o,g) in enumerate(C):
    I+=['-ss',str(a),'-t',str(l),'-i',f]; k=l/o
    fc+=f"[{i}:v]setpts=(PTS-STARTPTS)/{k},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=0:{o},setpts=PTS-STARTPTS[v{i}];"
    fc+=f"[{i}:a]asetpts=PTS-STARTPTS,atempo={k},aresample=48000,aformat=channel_layouts=stereo,volume={g},apad,atrim=0:{o},afade=t=in:d=0.02,afade=t=out:st={o-.03}:d=0.03[a{i}];"
n=len(C); fc+=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]'
run(*I,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','veryfast','-c:a','pcm_s16le',f'{W}/cut.mov')
run('-i',f'{W}/cut.mov','-i',f'{W}/hook.png','-i',f'{W}/store.png','-i',f'{W}/cta.png','-filter_complex',
f"[0:v][1:v]overlay[x];[x][2:v]overlay=enable='lt(t,{STORE-.005})'[y];[y][3:v]overlay=enable='gte(t,{CTA})',format=yuv420p[v]",'-map','[v]','-map','0:a','-c:v','libx264','-crf','18','-preset','medium','-c:a','copy',f'{W}/txt.mov')
L='alimiter=limit=0.8:level=false'
run('-i',f'{W}/txt.mov','-c:v','copy','-af',f'volume=5dB,{L}','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{OUT}_NoMusic.mp4')
# their boy's voice ends before the first cut, so their track only comes in after our hook
run('-i',f'{W}/txt.mov','-i',COMP,'-filter_complex',f"[0:a]volume='if(lt(t,{STORE}),1.6,0.5)':eval=frame[o];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume='if(lt(t,{STORE}),0,2.0)':eval=frame[m];[o][m]amix=inputs=2:normalize=0:duration=first,{L}[a]",'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{OUT}_TheirSound.mp4')
print('length',T,'cta from',CTA)
