"""PS5 drop Reel v2: song drop on the first cut, cuts on the beat, second text corrects the Walmart scene.
usage: build_v2.py <hook.mp4> <hook_start_s> <song.mp3> <Montserrat_600SemiBold.ttf> <workdir> <out_prefix>
Text 2 (Walmart does not sell it, we do) must follow the store shot at once and stay until the CTA replaces it at 7 s."""
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont
HK,H0,SONG,FT,W,OUT=sys.argv[1:7]; H0=float(H0)
EM='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
B='../broll10/%s_1080p_NoMusic.mp4'
DROP=181.48; BEAT=60/124.95; HOOK=97/30
r=lambda x:round(x*30)/30
# file, source start, source length (None = real speed), beats, gain, zoom (keeps the bottom, cuts the top so logo and jet stay clear of the text)
C=[(HK,H0,None,0,1.9,1),
('../unbox_pov/TossJet_unbox_pov_1080p_NoMusic.mp4',.15,3.4,4,.7,1.25),
(B%'09_red_barn',.9,None,3,1.0,1),
(B%'06_missed_shot',2.5,None,3,.8,1),
(B%'07_snow_day',2.0,None,2,.9,1),
(B%'03_ball_drop',2.1,None,3,1.0,1.07),
(B%'08_sunglasses',2.1,None,4,1.0,1)]
cuts=[0,HOOK]; b=0
for c in C[1:]: b+=c[3]; cuts.append(r(HOOK+b*BEAT))
T=cuts[-1]; CTA=7.0
def run(*c): subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*c],check=True)
def emoji(ch,s):
    im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ImageFont.truetype(EM,109),embedded_color=True)
    return im.crop(im.getbbox()).resize((s,s),Image.LANCZOS)
def text(name,lines,cy,s):
    out=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(out); F=ImageFont.truetype(FT,s); lh=round(s*1.12); y=cy-lh*(len(lines)-1)/2
    for t,e in lines:
        x=510-(d.textlength(t,font=F)+(6+len(e)*(s+4) if e else 0))/2; d.text((x,y),t,font=F,fill='white',stroke_width=6,stroke_fill='black',anchor='lm'); x+=d.textlength(t,font=F)+10
        for ch in e: out.alpha_composite(emoji(ch,s),(round(x),round(y-s/2))); x+=s+4
        y+=lh
    bb=out.getchannel('A').getbbox(); print(name,bb); assert bb[0]>=120 and bb[2]<=900
    out.save(f'{W}/{name}.png')
text('hook',[('Every boy mom NEEDS this',''),('instead of more iPad','🤩✈')],352,54)
text('after',[('Actually, Walmart doesn’t',''),('sell it. We do','😉✈')],352,54)
text('cta',[('Comment “JET”',''),('for the link','💗⬇')],352,68)
I=[];fc=''
for i,(f,a,l,_,g,z) in enumerate(C):
    o=cuts[i+1]-cuts[i]; l=l or o; k=l/o; I+=['-ss',str(a),'-t',str(l+.05),'-i',f]
    fc+=f"[{i}:v]setpts=(PTS-STARTPTS)/{k},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,crop=iw/{z}:ih/{z}:(iw-ow)/2:ih-oh,scale=1080:1920:flags=lanczos,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=0:{o},setpts=PTS-STARTPTS[v{i}];"
    fc+=f"[{i}:a]asetpts=PTS-STARTPTS,atempo={k},aresample=48000,aformat=channel_layouts=stereo,volume={g},apad,atrim=0:{o},afade=t=in:d=0.02,afade=t=out:st={o-.03}:d=0.03[a{i}];"
n=len(C); fc+=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a]'
run(*I,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','veryfast','-c:a','pcm_s16le',f'{W}/cut.mov')
e=HOOK-.005
run('-i',f'{W}/cut.mov','-i',f'{W}/hook.png','-i',f'{W}/after.png','-i',f'{W}/cta.png','-filter_complex',
f"[0:v][1:v]overlay=enable='lt(t,{e})'[x];[x][2:v]overlay=enable='between(t,{e},{CTA-.01})'[y];[y][3:v]overlay=enable='gte(t,{CTA-.005})',format=yuv420p[v]",'-map','[v]','-map','0:a','-c:v','libx264','-crf','17','-preset','medium','-c:a','copy',f'{W}/txt.mov')
L='alimiter=limit=0.8:level=false'; E=['-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart']
run('-i',f'{W}/txt.mov','-af',f'volume=5dB,{L}',*E,f'{OUT}_NoMusic.mp4')
run('-i',f'{W}/txt.mov','-ss',str(DROP-HOOK),'-t',str(T),'-i',SONG,'-filter_complex',
f"[0:a]volume='if(lt(t,{HOOK}),1.6,0.35)':eval=frame[o];[1:a]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume='if(lt(t,{HOOK-.04}),0.28,0.95)':eval=frame,afade=t=out:st={T-.35}:d=0.35[m];[o][m]amix=inputs=2:normalize=0:duration=first,{L}[a]",'-map','0:v','-map','[a]',*E,f'{OUT}_Opalite.mp4')
print('cuts',[round(c,2) for c in cuts],'cta',CTA)
