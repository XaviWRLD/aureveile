"""German Backnest Reels. ABBA chorus lands on the cut where the blanket hook ends.
usage (in edits/backnest/de): python3 build_de.py <Montserrat 700.ttf> <song.mp3> <workdir> <1|2|3> [480]"""
import sys,os
sys.path.insert(0,os.path.abspath('../../doxie'))
FONT,SONG,W,K=sys.argv[1:5]; TAG='_480' if '480' in sys.argv[5:] else ''
sys.argv=[sys.argv[0],FONT,W]
from build_batch3 import ff,lufs
from PIL import Image,ImageDraw,ImageFont
def cap(name,lines,cy,s=70,ST=5,CX=510):
    """Look of the competitor captions: Metropolis SemiBold (free twin of Proxima Nova), thin black outline, iPhone emojis (emoji/, from iamcal/emoji-data)."""
    ws=lambda s:.05*s
    def w(t,e,s): return ImageFont.truetype(FONT,s).getlength(t)+ws(s)*t.count(' ')+2*ST+((round(s*1.02)+.24*s) if e else 0)
    while max(w(t,e,s) for t,e in lines)>764 and s>56: s-=1
    F=ImageFont.truetype(FONT,s); lh=round(s*1.1); y=cy-lh*(len(lines)-1)/2
    o=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(o)
    for t,e in lines:
        x=CX-w(t,e,s)/2+ST; words=t.split(' ')
        for q in (0,1):
            xx=x
            for i,wd in enumerate(words):
                d.text((xx,y+.35*s),wd,font=F,fill='white',stroke_width=0 if q else ST,stroke_fill='black',anchor='ls'); xx+=F.getlength(wd+' ')+ws(s)
        if e:
            k=round(s*1.02); im=Image.open(f"emoji/{'-'.join(f'{ord(c):x}' for c in e)}.png").convert('RGBA').resize((k,k),Image.LANCZOS); o.alpha_composite(im,(round(CX+w(t,e,s)/2-ST-k),round(y-k/2)))
        y+=lh
    b=o.getchannel('A').getbbox(); print(name,s,b); assert b[0]>=120 and b[2]<=900 and b[1]>=320 and b[3]<=1440
    o.save(f'{W}/{name}.png')
B=.4535; DROP=4.0; CH=47.54   # beat, hook end, chorus in the song file
CTA=[('Kommentiere RÜCKEN','\U0001F4AC'),('für den Link','\U0001F447')]
# segs: (h=hook clip | c=couple clip, in, out, seconds). txt: lines, y, from, to
R={'1':dict(name='1_Berlin',segs=[('h',0,2.2,4-4*B),('h',2.27,4.65,4*B),('c',0,2.27,5*B),('c',2.36,3.64,3*B),('c',3.7,6.95,7*B)],
     txt=[([('Dein Mann hat Rücken?','\U0001F629'),('HOL IHM DAS','\U0001F381')],440,0,4),([('Er schläft jeden Abend',None),('auf dem Sofa ein','\U0001F634')],1350,4,4+5*B),
          ([('Also hab ich ihm',None),('dieses Kissen geholt','\U0001F6CF\uFE0F')],1350,4+5*B,4+10*B),(CTA,398,4+10*B,None)]),
   '2':dict(name='2_Bayern',segs=[('h',0,2.2,4-4*B),('h',2.27,4.65,4*B),('c',0,2.42,5*B),('c',2.49,3.64,3*B),('c',3.7,7.0,7*B),('c',7.08,11,8*B)],
     txt=[([('Kann er nicht flach',None),('liegen? Schick ihm das','\U0001F623')],440,0,4),([('Er schläft jeden Abend',None),('auf dem Sofa ein','\U0001F634')],1350,4,4+5*B),
          ([('Also hab ich ihm',None),('dieses Kissen geholt','\U0001F6CF\uFE0F')],1350,4+5*B,4+10*B),([('Sein Gesicht','\U0001F979')],380,4+10*B,4+15*B),(CTA,1350,4+15*B,None)]),
   '3':dict(name='3_Reihenhaus',segs=[('h',0,2.2,4-4*B),('h',2.27,4.65,4*B),('c',0,2.27,5*B),('c',2.36,3.64,3*B),('c',3.7,6.95,7*B)],
     txt=[([('Dein Mann hat Rücken?',None),('Zeig ihm das NICHT','\U0001F92B')],440,0,4),([('Er schläft ständig',None),('im Sitzen ein','\U0001F634')],1350,4,4+5*B),
          ([('Also hab ich ihm',None),('dieses Kissen geholt','\U0001F6CF\uFE0F')],1350,4+5*B,4+10*B),(CTA,398,4+10*B,None)])}
def render(r,n,DROP,duck=.6,out='BACKNEST_DE',flash=False):
    ins=[]; f=''; k=len(r['segs']); t=0
    for i,(s,a,e,d,*c) in enumerate(r['segs']):
        d=round((t+d)*30)/30-round(t*30)/30; t+=d; v=(e-a)/d
        ins+=['-ss',f'{a:.3f}','-t',f'{e-a:.3f}','-i',s if '/' in s else f'{K}{s}{TAG or "_1080"}.mp4']
        f+=f'[{i}:v]setpts=(PTS-STARTPTS)/{v:.5f},{c[0] if c else ""}scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=0.3,trim=duration={d:.5f}[v{i}];[{i}:a]asetpts=PTS-STARTPTS,atempo={v:.5f},aresample=48000,apad,atrim=duration={d:.5f},afade=t=in:d=0.01,afade=t=out:st={d-.02:.4f}:d=0.02[a{i}];'
    f+=''.join(f'[v{i}][a{i}]' for i in range(k))+f'concat=n={k}:v=1:a=1[b0][a]'
    fl=f"drawbox=color=white@0.5:t=fill:enable='between(t,{DROP-.001:.3f},{DROP+.05:.3f})',drawbox=color=white@0.2:t=fill:enable='between(t,{DROP+.06:.3f},{DROP+.12:.3f})'" if flash else 'null'
    f+=f';[b0]{fl}[bf]'
    for j,(l,y,a,e,*z) in enumerate(r['txt']):
        cap(f'{n}{j}',l,y,*z); ins+=['-i',f'{W}/{n}{j}.png']; f+=f";[{'bf' if j==0 else f'b{j}'}][{k+j}:v]overlay=enable='between(t,{a-.001:.3f},{(e or 99)-.002:.3f})'[b{j+1}]"
    m=f'{W}/{n}.mov'; ff(*ins,'-filter_complex',f+f";[b{len(r['txt'])}]format=yuv420p[o]",'-map','[o]','-map','[a]','-c:v','libx264','-crf','17','-preset','veryfast','-threads','4','-c:a','pcm_s16le',m)
    so=CH-DROP; g=max(-15,min(15,-18-lufs(m)))
    raw=f'{W}/{n}_s.wav'; ff('-ss',f'{so:.3f}','-t',f'{t:.3f}','-i',SONG,'-ar','48000','-ac','2',raw); sg=-15-lufs(raw)
    mix=f'{W}/{n}_m.wav'; ff('-i',m,'-i',raw,'-filter_complex',f"[0:a]volume={g:.2f}dB,alimiter=limit=0.7:level=0[c];[1:a]volume={sg:.2f}dB,volume={duck}:enable='lt(t,{DROP-.03})',afade=t=in:d=0.05,afade=t=out:st={t-.5:.3f}:d=0.5[m];[c][m]amix=inputs=2:normalize=0[x]",'-map','[x]',mix)
    for tag,s in(('Song',mix),('NoMusic',m)):
        o=f'{out}_{n}_{tag}.mp4'; ff('-i',m,'-i',s,'-map','0:v','-map','1:a','-af',f'volume={-14-lufs(s):.2f}dB,alimiter=limit=0.8:level=0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o); print(o,round(t,2),'song from',round(so,2),'LUFS',lufs(o))

if __name__=='__main__': render(R[K],R[K]['name']+TAG,DROP)
