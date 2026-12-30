"""New Year's Eve split tests D/E/F, beat-synced to the user's song. Own hook clip + shared plops + shared CTA.
usage: python3 build_nye.py <Montserrat.ttf> <song.mp3> <workdir> [res tag, default 480] [names...]   (run in edits/doxie)
Everything hangs on beats: each hook's event (plop / laugh / splash) = beat 0 = the chorus entry; plops on beats 7, 9, 11, 13; last drop + CTA on 14."""
import sys,subprocess,re
from PIL import Image,ImageDraw,ImageFont
FT,SONG,W=sys.argv[1:4]; R=sys.argv[4] if len(sys.argv)>4 else '480'
BEAT=0.45352; CHORUS=47.54; CX=510; ST=8; NOTO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
# name: file, start, event, end, (hook crop), text lines, text centre y, (screen time before the event), (beat the text leaves, default 6), (text size)
H={'E_nye_old':('E2_nye_old',.35,1.55,4.75,'eq=brightness=0.04:gamma=1.12:saturation=1.08',[('Our old man stayed up',None),('till midnight for this','\U0001F979')],400,1.2,3),
 'F_nye_party':('F2_nye_party',.1,1.12,4.2,None,[('12 wiener dogs just',None),('crashed our party','\U0001F389')],1045,1.02,4),
 # husband: the stare before the laugh runs 1.3x faster so the laugh lands after 5 beats
 'D_nye_husband':('D_nye_husband',.3,3.30,4.95,None,[('My husband said',None),('no more doxies.',None),('So I got 12','\U0001F602')],905,5*.45352,1)}
P=[1.18,2.10,2.98,3.74]; PIN=.75; CTAPLOP=.20; CTALEN=3.0; CTAIN=0
if R=='1080':   # the 1080p takes are new renders with their own timings and framing
    P=[.64,1.58,2.46,3.26]; PIN=.2; CTAIN=.18; CTAPLOP=.20
    H['D_nye_husband']=('D_nye_husband',.2,2.80,4.95,'crop=iw*.88:ih*.88:0:ih*.05',H['D_nye_husband'][5],835,5*.45352,1,56)
    H['E_nye_old']=('E2_nye_old',.7,1.88,4.75,None,H['E_nye_old'][5],400,1.18,3)
    H['F_nye_party']=('F2_nye_party',.45,1.48,4.2,None,H['F_nye_party'][5],1045,1.03,4)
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
    b=o.getchannel('A').getbbox(); print(name,'size',s,'bbox',b); assert b[0]>=120 and b[2]<=900 and b[1]>=320 and b[3]<=1440
    o.save(f'{W}/{name}.png')
def piece(src,a,b,dur,crop,out):
    k=(b-a)/dur; g=max(-12,min(9,-19-lufs(src))); n=round(dur*30)
    ff('-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',src,'-vf',(crop+',' if crop else '')+f'setpts=(PTS-STARTPTS)/{k:.5f},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration=0.3,setsar=1',
       '-af',f'atempo={k:.5f},volume={g}dB,alimiter=limit=0.8,aresample=48000,apad','-frames:v',str(n),'-t',f'{n/30:.5f}','-ac','2','-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',out)
fr=lambda t:round(t*30)/30
cap('cta',[('Comment DOXIE',None),('if you want one','\U0001F4AC')],1340)
for n in (sys.argv[5:] or list(H)):
    f,a,ev,end,crop,lines,cy=H[n][:7]; hook=f'{f}_{R}.mp4'; mid=f'S3_nye_plop_{R}.mp4'; cta=f'S4_nye_cta_{R}.mp4'; lead=H[n][7] if len(H[n])>7 else ev-a
    T=lambda b:fr(lead+b*BEAT)
    segs=[(hook,a,ev,0,T(0),crop),(hook,ev,end,T(0),T(6),crop),(mid,PIN,P[0],T(6),T(7),None)]
    segs+=[(mid,P[i],P[i+1],T(7+2*i),T(9+2*i),None) for i in range(3)]
    cut=fr(T(14)-CTAPLOP); segs+=[(mid,P[3],min(4.0,P[3]+cut-T(13)),T(13),cut,None),(cta,CTAIN,CTALEN,cut,T(20),None)]
    fs=[]
    for i,(s,x,y,t0,t1,c) in enumerate(segs): piece(s,x,y,t1-t0,c,f'{W}/{n}{i}.mov'); fs+=['-i',f'{W}/{n}{i}.mov']
    cap('h_'+n,lines,cy,*H[n][9:10]); D=T(20); C=T(14); k=len(segs); so=CHORUS-lead
    vis=''.join(f'[{i}:v][{i}:a]' for i in range(k))+f"concat=n={k}:v=1:a=1[v][a];[v][{k}:v]overlay=enable='lt(t,{T(H[n][8] if len(H[n])>8 else 6)}-0.001)'[h];[h][{k+1}:v]overlay=enable='gte(t,{C}-0.001)',format=yuv420p[o]"
    ff(*fs,'-i',f'{W}/h_{n}.png','-i',f'{W}/cta.png','-filter_complex',vis,'-map','[o]','-map','[a]','-c:v','libx264','-crf','17','-preset','fast','-c:a','pcm_s16le',f'{W}/{n}.mov')
    # clip sounds -21, song -15, then to -14 LUFS / -1.5 dBTP, measured on the result
    ff('-i',f'{W}/{n}.mov','-ss',f'{so:.3f}','-t',f'{D:.3f}','-i',SONG,'-filter_complex',f'[0:a]volume=0.8[c];[1:a]aresample=48000,volume=0.8,afade=t=in:d=0.03,afade=t=out:st={D-.6:.3f}:d=0.6[m];[c][m]amix=inputs=2:normalize=0[x]','-map','[x]',f'{W}/{n}_mix.wav')
    for tag,s in(('HappyNewYear',f'{W}/{n}_mix.wav'),('NoMusic',f'{W}/{n}.mov')):
        g=-14-lufs(s); o=f'NYE_{n}_{R}_{tag}.mp4'
        ff('-i',f'{W}/{n}.mov','-i',s,'-map','0:v','-map','1:a','-af',f'volume={g:.2f}dB,alimiter=limit=0.8:level=0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o)
        print(o,'length',round(D,2),'event',round(T(0),2),'CTA',round(C,2),'LUFS',lufs(o))
