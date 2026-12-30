"""1080p finals with songs: TossJet frozen phone + fake husband, Doxie coffee tray. Song drop = the key cut.
usage: python3 build_final3.py <Montserrat.ttf> <songs dir> <workdir> <A|B|D>   (run in edits/doxie)"""
import sys,subprocess,glob
sys.argv,av=[sys.argv[0],sys.argv[1],sys.argv[3]],sys.argv
from build_batch3 import ff,cap,lufs,JET,DOX
U,W,K=av[2],av[3],av[4]; TJ='../tossjet/batch3/'; A=TJ+'A_ice_1080.mp4'; B=TJ+'B_couch_1080.mp4'; T='T3_milk_1080.mp4'; b=60/129
# segs: file, in, out, seconds on screen. drop: finished second where the song's drop lands. duck: (from,to,volume) under speech
R={'A':dict(name='TossJet_frozen_phone',segs=[(A,0,12,12)],song=('*Thunderstruck.mp3',162.18),drop=5.29,duck=[(0,4.0,.42),(7.2,8.9,.6)],
     txt=[([('Boy moms, he gets it',None),('back when it melts','\U0001F9CA')],935,0,4.0),(JET,770,9.4,None)]),
   'B':dict(name='TossJet_fake_husband',segs=[(B,0.05,6.333,6.283),(B,7.02,8.17,1.55,'crop=955:1698:125:60,'),(B,9.36,12,2.64)],song=('*Can_Can__Offenbach.mp3',106.04),drop=4.783,duck=[(0,4.78,.4),(7.83,11,.55)],
     txt=[([('Wives, I talked to him',None),('for 20 minutes','\U0001F62D')],400,0,3.3),(JET,1360,8.15,None)]),
   'D':dict(name='Doxie_coffee_tray',segs=[('T1_twin_1080.mp4',.35,3.95,3.6),('T2_tray_1080.mp4',.55,1.74,3*b),(T,.17,.64,b),(T,.64,1.47,2*b),(T,1.47,2.30,2*b),(T,2.30,3.08,2*b),(T,3.08,5.0,5*b)],
     song=('ec42acf4*Ronettes.mp3',130.48),drop=3.6,duck=[],
     txt=[([('I froze my coffee',None),('into 9 of him','\U0001F62D')],400,0,3.6),(DOX,650,3.6+10*b,None)])}
if __name__=='__main__':
    r=R[K]; n=r['name']; ins=[]; f=''; k=len(r['segs']); t=0; last={}
    for i,(s,a,e,d,*c) in enumerate(r['segs']):
        d=round((t+d)*30)/30-round(t*30)/30; t+=d; v=(e-a)/d
        ins+=['-ss',f'{a:.3f}','-t',f'{e-a:.3f}','-i',s]
        f+=f'[{i}:v]setpts=(PTS-STARTPTS)/{v:.5f},{c[0] if c else ""}scale=1080:1920:flags=lanczos,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=0.3,trim=duration={d:.5f}[v{i}];[{i}:a]asetpts=PTS-STARTPTS,atempo={v:.5f},aresample=48000,apad,atrim=duration={d:.5f},afade=t=in:d=0.01,afade=t=out:st={d-.02:.4f}:d=0.02[a{i}];'
    f+=''.join(f'[v{i}][a{i}]' for i in range(k))+f'concat=n={k}:v=1:a=1[b0][a]'
    for j,(l,y,a,e) in enumerate(r['txt']):
        cap(f'{n}{j}',l,y); ins+=['-i',f'{W}/{n}{j}.png']; f+=f";[b{j}][{k+j}:v]overlay=enable='between(t,{a:.3f},{(e or 99)-.001:.3f})'[b{j+1}]"
    m=f'{W}/{n}.mov'; ff(*ins,'-filter_complex',f+f";[b{len(r['txt'])}]format=yuv420p[o]",'-map','[o]','-map','[a]','-c:v','libx264','-crf','17','-preset','veryfast','-threads','4','-c:a','pcm_s16le',m)
    song=glob.glob(U+'/'+r['song'][0])[0]; so=r['song'][1]-r['drop']; g=max(-15,min(15,-17-lufs(m)))
    raw=f'{W}/{n}_s.wav'; ff('-ss',f'{so:.3f}','-t',f'{t:.3f}','-i',song,'-ar','48000','-ac','2',raw); sg=-15-lufs(raw)
    dk=''.join(f"volume={v}:enable='between(t,{a},{e})'," for a,e,v in r['duck'])
    mix=f'{W}/{n}_m.wav'; ff('-i',m,'-i',raw,'-filter_complex',f'[0:a]volume={g:.2f}dB,alimiter=limit=0.7:level=0[c];[1:a]volume={sg:.2f}dB,{dk}afade=t=in:d=0.03,afade=t=out:st={t-.5:.3f}:d=0.5[m];[c][m]amix=inputs=2:normalize=0[x]','-map','[x]',mix)
    for tag,s in(('Song',mix),('NoMusic',m)):
        o=f'FINAL_{n}_{tag}.mp4'; ff('-i',m,'-i',s,'-map','0:v','-map','1:a','-af',f'volume={-14-lufs(s):.2f}dB,alimiter=limit=0.8:level=0','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',o); print(o,round(t,2),'song starts',round(so,2),'LUFS',lufs(o))
