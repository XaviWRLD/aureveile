"""480p drafts with text: TossJet batch 3 (A ice, B couch, C street) and the Doxie coffee tray Reel. No music.
usage: python3 build_batch3.py <Montserrat.ttf> <workdir> <names...>   (run in edits/doxie)"""
import sys,subprocess,re
from PIL import Image,ImageDraw,ImageFont
FT,W=sys.argv[1:3]; CX=510; ST=8; NOTO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'; TJ='../tossjet/batch3/'
JET=[('Comment JET',None),('for the link','\u2708\ufe0f')]; DOX=[('Comment DOXIE',None),('if you want one','\U0001F4AC')]
# segments: (file, from, to, speed); texts: (lines, centre y, from, to) in finished seconds, to=None -> end
R={'TossJet_A_frozen_phone':([(TJ+'A_ice_480.mp4',0,8.75,1),(TJ+'A_ice_480.mp4',9.3,12,1)],
   [([('Boy moms, he gets it',None),('back when it melts','\U0001F9CA')],935,0,3.9),(JET,780,8.95,None)]),
 'TossJet_B_fake_husband':([(TJ+'B_couch_480.mp4',0,12,1)],[([('Wives, I talked to him',None),('for 20 minutes','\U0001F62D')],400,0,3.3),(JET,935,9.75,None)]),
 'TossJet_C_frozen_street':([(TJ+'C_street_480.mp4',0,12,1)],[([('Our whole street',None),('just stopped','\U0001F440')],400,0,4.4),(JET,1330,9.4,None)]),
 'Doxie_coffee_tray':([('T1_twin_480.mp4',.25,3.9,1),('T2_tray_480.mp4',1.1,2.36,.85),('T3_milk_480.mp4',.1,5,1)],
   [([('I froze my coffee',None),('into 9 of him','\U0001F62D')],400,0,3.6),(DOX,735,8.2,None)])}
def ff(*c):
    r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-y',*c],capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[-1500:])
    return r.stderr
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',ff('-vn','-i',f,'-af','ebur128','-f','null','-'))[-1])
def emoji(ch,s):
    im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ImageFont.truetype(NOTO,109),embedded_color=True)
    return im.crop(im.getbbox()).resize((s,s),Image.LANCZOS)
def cap(name,lines,cy,s=68):
    L=lambda t,s:ImageFont.truetype(FT,s).getlength(t); w=lambda t,e,s:L(t,s)+2*ST+((s+12) if e else 0)
    while max(w(t,e,s) for t,e in lines)>750 and s>56: s-=2
    F=ImageFont.truetype(FT,s); lh=round(82*s/68); o=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(o); y=cy-lh*(len(lines)-1)/2
    for t,e in lines:
        x=CX-w(t,e,s)/2+ST; d.text((x,y),t,font=F,fill='white',stroke_width=ST,stroke_fill='black',anchor='lm')
        if e: o.alpha_composite(emoji(e,s),(round(x+L(t,s)+ST+4),round(y-s/2)))
        y+=lh
    b=o.getchannel('A').getbbox(); print(name,s,b); assert b[0]>=120 and b[2]<=900 and b[1]>=320 and b[3]<=1440
    o.save(f'{W}/{name}.png')
for n in sys.argv[3:]:
    segs,txt=R[n]; ins=[]; f=''; k=len(segs)
    for i,(s,a,b,v) in enumerate(segs):
        ins+=['-ss',str(a),'-t',str(b-a),'-i',s]; d=round((b-a)/v*30)/30
        f+=f'[{i}:v]setpts=(PTS-STARTPTS)/{v},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=0.3,trim=duration={d}[v{i}];[{i}:a]asetpts=PTS-STARTPTS,atempo={v},aresample=48000,apad,atrim=duration={d},afade=t=in:d=0.02,afade=t=out:st={d-.03}:d=0.03[a{i}];'
    f+=''.join(f'[v{i}][a{i}]' for i in range(k))+f'concat=n={k}:v=1:a=1[b0][a]'
    for j,(l,y,a,b) in enumerate(txt):
        cap(f'{n}{j}',l,y); ins+=['-i',f'{W}/{n}{j}.png']; f+=f";[b{j}][{k+j}:v]overlay=enable='between(t,{a},{b or 99})'[b{j+1}]"
    m=f'{W}/{n}.mov'; o=f'DRAFT_{n}.mp4'
    ff(*ins,'-filter_complex',f+f';[b{len(txt)}]format=yuv420p[o]','-map','[o]','-map','[a]','-c:v','libx264','-crf','18','-preset','fast','-c:a','pcm_s16le',m)
    ff('-i',m,'-af',f'volume={-14-lufs(m):.2f}dB,alimiter=limit=0.8:level=0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o); print(o,lufs(o))
