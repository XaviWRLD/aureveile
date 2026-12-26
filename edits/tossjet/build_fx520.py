"""TossJet FX520 Reels: beat-synced cut, text in the user's example style, song + NoMusic exports.
Song: All I Want for Christmas Is You, 152 bpm, lift 50.0 s, big drop DROP. Shot lengths are whole beats (0.4 s) before/after the drop.
usage: build_fx520.py <clips_dir> <song.mp3> <Montserrat_600SemiBold.ttf> <emoji160_dir> <workdir> <out_dir>"""
import sys,subprocess,json,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
CL,SONG,FT,EM,W,OUT=sys.argv[1:7]; CX=510; ST=7; DROP=54.88; BEAT=0.4
H,D='1f497','2b07-fe0f'; CTA=([('Comment “JET”',[]),('for the link',[H,D])])
# shots: (file, in, out, length); caps: (first shot, last shot, lines, center y); drop = shot index that starts on the drop
R={
'1_cookie_jar':dict(drop=3,shots=[('5',0,2.583,2.583),('5',2.6,4.58,2.0),('5',4.6,6.58,2.0),('5',6.6,9.4,2.8),('5',9.56,11.16,1.6),('5',11.27,14.03,2.75)],
 caps=[(0,0,[('Boy moms, I took',[]),('his phone today',['1f440'])],420),(1,1,[('He was NOT happy',['1f62d'])],1200),(2,2,[('Then he tried it',['1f440'])],1360),(3,3,[('Now he won’t',[]),('come inside',['1f602'])],1340),(4,4,[('Now he won’t',[]),('come inside',['1f602'])],420),(5,5,CTA,1060)]),
'2_paper_planes':dict(drop=4,shots=[('1',0,2.44,2.44),('1',2.52,4.14,1.6),('1',4.18,5.78,1.6),('1',5.8,7.32,1.6),('1',7.35,10.86,3.6),('1',10.9,13.6,2.71)],
 caps=[(0,1,[('Boy moms, 100 planes.',[]),('Not ONE flew',['1f62d'])],1340),(2,3,[('So I got him this',['1f381'])],1360),(4,4,[('Wait... it actually',[]),('FLIES',['1f631'])],420),(5,5,CTA,1340)]),
'3_kitchen_blinds':dict(drop=3,shots=[('3',0,2.57,2.57),('3',2.6,4.57,2.0),('3',4.6,6.49,2.0),('3',6.52,9.32,2.8),('3',9.56,11.16,1.6),('3',11.28,14.03,2.74)],
 caps=[(0,0,[('Wives, do NOT buy',[]),('your husband this',['1f62d'])],420),(1,2,[('It was for our SON',['1f602'])],1360),(3,3,[('He’s been out',[]),('there ALL day',['1f62d'])],880),(4,4,[('He’s been out',[]),('there ALL day',['1f62d'])],1340),(5,5,CTA,1350)]),
'4_tossjet_wrap':dict(drop=5,shots=[('h',0,1.12,1.12),('h',1.13,2.24,1.12),('h',2.26,4.03,2.0),('b',0.25,2.23,2.0),('b',2.6,3.4,0.8),('b',4.14,6.94,2.8),('b',7.55,9.15,1.6),('b',9.18,12.03,2.85)],
 caps=[(0,2,[('Boy moms, this beats',[]),('another video game',['1f3ae'])],405),(3,4,[('Just throw it',[]),('and steer',['1f680'])],1340),(5,5,[('Look at it GO',['1f631'])],420),(6,6,[('Look at it GO',['1f631'])],880),(7,7,CTA,425)])}
def line(t,es,s):
    F=ImageFont.truetype(FT,s); im=Image.new('RGBA',(1700,320),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.text((200,160),t,font=F,fill='white',stroke_width=ST,stroke_fill='black',anchor='ls'); x=200+d.textlength(t,font=F)+ST+12
    for e in es: im.alpha_composite(Image.open(f'{EM}/{e}.png').convert('RGBA').resize((s,s),Image.LANCZOS),(int(x),int(160-s*.86))); x+=s+4
    return im,im.getchannel('A').getbbox()
def cap(name,lines,cy):
    s=72
    while True:
        L=[line(t,e,s) for t,e in lines]
        if max(b[2]-b[0] for _,b in L)<=760 or s<=56: break
        s-=2
    lh=round(s*1.2); ys=[i*lh for i in range(len(L))]; top=min(y+b[1]-160 for y,(_,b) in zip(ys,L)); bot=max(y+b[3]-160 for y,(_,b) in zip(ys,L)); off=round(cy-(top+bot)/2)
    out=Image.new('RGBA',(1080,1920),(0,0,0,0))
    for y,(im,b) in zip(ys,L): out.alpha_composite(im.crop(b),(round(CX-(b[2]-b[0])/2),y+off+b[1]-160))
    bb=out.getchannel('A').getbbox(); assert bb[0]>=120 and bb[2]<=900 and bb[1]>=320 and bb[3]<=1440,(name,bb); out.save(f'{W}/{name}.png'); return s
def meas(f):
    e=subprocess.run(['ffmpeg','-nostdin','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
def build(k):
    r=R[k]; S=r['shots']; st=[0]
    for x in S: st.append(st[-1]+round(x[3]*30))
    T=st[-1]/30; dt=st[r['drop']]/30; I=[]; fc=''
    for i,(f,a,b,n) in enumerate(S):
        I+=['-ss',str(a),'-t',str(b-a+.05),'-i',f'{CL}/{f}.mp4']; sp=(b-a)/n; nf=st[i+1]-st[i]
        fc+=f"[{i}:v]setpts=(PTS-STARTPTS)/{sp:.5f},fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame={nf},setpts=PTS-STARTPTS,setsar=1,eq=saturation=1.05[v{i}];"
        fc+=f"[{i}:a]aresample=48000,atempo={sp:.5f},apad,atrim=0:{nf/30:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={nf/30-.02:.4f}:d=0.02[a{i}];"
    n=len(S); fc+=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[p0][amb];'
    log=[]
    for j,(a,b,l,y) in enumerate(r['caps']):
        s=cap(f'{k}_{j}',l,y); I+=['-i',f'{W}/{k}_{j}.png']; log.append((round(st[a]/30,2),round(st[b+1]/30,2),l[0][0],s))
        fc+=f"[p{j}][{n+j}:v]overlay=enable='gte(n,{st[a]})*lt(n,{st[b+1]})'[p{j+1}];"
    fc+=f"[p{len(r['caps'])}]format=yuv420p[v]"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*I,'-filter_complex',fc,'-map','[v]','-map','[amb]','-c:v','libx264','-crf','17','-preset','fast','-r','30','-c:a','pcm_s16le',f'{W}/{k}.mov'],check=True)
    ss=DROP-dt
    mix=(f"[0:a]asplit[c][key];[1:a]aresample=48000,volume='if(lt(t,{dt:.3f}),0.45,0.8)':eval=frame,afade=t=in:d=0.05,afade=t=out:st={T-.6:.3f}:d=0.6[m];"
         f"[key]highpass=f=250,lowpass=f=3500[k];[m][k]sidechaincompress=threshold=0.06:ratio=5:attack=15:release=250[md];[c]volume=1.15[cc];[cc][md]amix=inputs=2:normalize=0[o]")
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{W}/{k}.mov','-ss',f'{ss:.3f}','-t',f'{T:.3f}','-i',SONG,'-filter_complex',mix,'-map','[o]',f'{W}/{k}_Song.wav'],check=True)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{W}/{k}.mov','-vn',f'{W}/{k}_NoMusic.wav'],check=True)
    res=[]
    for m in('Song','NoMusic'):
        i,_=meas(f'{W}/{k}_{m}.wav'); g=-14-i; o=f'{OUT}/{k}_{m}.mp4'
        for _ in range(3):
            subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'{W}/{k}.mov','-i',f'{W}/{k}_{m}.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={g:.2f}dB,alimiter=limit=0.8:level=false','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o],check=True)
            L=meas(o)
            if abs(L[0]+14)<.5: break
            g+=-14-L[0]
        res.append((m,*L))
    return k,dict(T=round(T,2),drop_at=round(dt,2),song_start=round(ss,2),cta_pct=round(st[r['caps'][-1][0]]/st[-1]*100,1),caps=log,loud=res)
ONLY=sys.argv[7:] or list(R)
with ThreadPoolExecutor(4) as p:
    for k,v in p.map(build,ONLY): print(k,json.dumps(v,ensure_ascii=False))
