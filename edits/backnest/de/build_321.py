"""German 3-2-1 tease openings for the three pillow Reels: words slid onto the lifts, pauses sped up, ABBA chorus on the reveal.
usage (in edits/backnest/de): python3 build_321.py Metropolis-SemiBold.ttf <song.mp3> <workdir> <1|2|3> [en]   (en = English voice and text)"""
import os,copy,sys
EN='en' in sys.argv
import build_de as D
from build_de import ff,B,W,K
# all times in seconds of the clip {K}t_1080.mp4. v: (from, to, speed) up to the reveal; words: (from, to, new start, gain dB)
T={'1':dict(v=[(.30,1.45,1),(1.45,2.2,3),(2.2,3.5,1.05),(3.5,4.1,3),(4.1,4.875,1)],end=5.85,words=[(.76,1.42,.45,6),(2.70,3.40,2.35,6),(4.875,5.62,4.18,0)],whoosh=(4.30,4.87)),
   '2':dict(v=[(.50,1.45,1),(1.45,2.2,3),(2.2,3.1,1),(3.1,3.7,2.5),(3.7,4.4,1)],end=5.5,words=[(.74,1.36,.66,6),(2.30,3.05,2.24,6),(3.82,4.18,3.80,0)],whoosh=(4.19,4.60)),
   '3':dict(v=[(.08,.85,.85),(.85,1.5,3),(1.5,2.3,.9),(2.3,3.4,3.5),(3.4,4.1,.9)],end=5.3,words=[(.46,.90,.22,5),(1.78,2.30,1.60,5),(3.06,3.60,3.50,0)],whoosh=(3.66,4.10))}[K]
def m(x):   # clip time -> finished time
    t=0
    for a,b,s in T['v']:
        if x<b: return t+max(0,x-a)/s
        t+=(b-a)/s
    return t+(x-T['v'][-1][1])
src=f'{K}t_1080.mp4'; DROP=round(m(T['v'][-1][1])*30)/30; H=2*B; L=DROP+H
f=''; n=len(T['v'])
for i,(a,b,s) in enumerate(T['v']+[(T['v'][-1][1],T['end'],(T['end']-T['v'][-1][1])/H)]):
    f+=f'[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{s:.5f}[v{i}];'
f+=''.join(f'[v{i}]' for i in range(n+1))+f'concat=n={n+1}:v=1:a=0,fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=duration={L:.4f}[v];'
# English words in voice_en/{K}.wav (from, to); they replace the German ones at the same moments
V={'1':[(.33,.97),(2.43,3.06),(4.80,5.45)],'2':[(.25,.72),(3.94,4.47),(5.80,6.32)],'3':[(.43,.95),(1.91,2.40),(3.36,3.78)]}[K]
ch=[(a,b,m(x),g,0) for a,b,x,g in T['words']]+[(*T['whoosh'],m(T['whoosh'][0]),0,0)]
if EN: ch=[(a,b,m(w[2]),(-4,-4,-1)[i],1) for i,((a,b),w) in enumerate(zip(V,T['words']))]+ch[-1:]
for i,(a,b,o,g,q) in enumerate(ch): f+=f'[{q}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,afade=t=in:d=0.015,afade=t=out:st={b-a-.04:.3f}:d=0.04,adelay={int(o*1000)}:all=1[a{i}];'
f+=f'anoisesrc=r=48000:a=0.002:c=pink:d={L:.3f},aformat=channel_layouts=stereo[z];[z]'+''.join(f'[a{i}]' for i in range(len(ch)))+f'amix=inputs={len(ch)+1}:normalize=0:duration=first[a]'
p=f'{W}/tease{K}{"en" if EN else ""}.mov'; ff('-i',src,*(['-i',f'voice_en/{K}.wav'] if EN else []),'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-c:a','pcm_s16le',p)
r=copy.deepcopy(D.R[K]); CN=('Drei...','Zwei...','EINS!')
if EN:
    CN=('Three...','Two...','ONE!'); bed='\U0001F6CF\uFE0F'
    HOOK={'1':[('His back hurts again?','\U0001F629'),('GET HIM THIS','\U0001F381')],'2':[("He can't lie flat?",'\U0001F623'),('Send him this',None)],'3':[('Wives, do NOT show','\U0001F92B'),('him this pillow',None)]}[K]
    mid=[('He always falls',None),('asleep sitting up','\U0001F634')] if K=='3' else [('He falls asleep on',None),('the couch every night','\U0001F634')]
    L2=[HOOK,mid,[('So I got him',None),('this pillow',bed)]]+([[('His face','\U0001F979')]] if K=='2' else [])+[[('Comment BACK','\U0001F4AC'),('for the link','\U0001F447')]]
    assert len(L2)==len(r['txt']); r['txt']=[(a,*b[1:]) for a,b in zip(L2,r['txt'])]
T0=L+4*B
r['segs']=[(p,0,L,L)]+[s for s in r['segs'] if not (s[0]=='h' and s[1]==0)]
sh=lambda x:None if x is None else x-4+T0
# couch clip (he sleeps on the sofa) carries the sofa line for 4 beats, then the bed scene starts with the pillow line
CO={'1':(.2,2.2),'2':(.1,2.1),'3':(.2,2.2)}[K]; Q=4*B
cp=f'{W}/couch{K}{"en" if EN else ""}.mov'; ff('-i',f'{K}e_1080.mp4','-c:v','copy','-af','volume=13dB,alimiter=limit=0.6:level=0','-c:a','pcm_s16le',cp)   # louder snoring
i=next(i for i,s in enumerate(r['segs']) if s[0]=='c'); r['segs'].insert(i,(cp,*CO,Q))
if K=='2': r['segs'][-1]=('c',7.08,10.1,6*B)   # shorter ending keeps it near 17 s
h,c1,c2,*rest=r['txt']; mv=lambda x:None if x is None else x+Q
r['txt']=[h,(c1[0],c1[1],4,4+Q),(c2[0],c2[1],4+Q,mv(c2[3]))]+[(l,y,mv(a),mv(e)) for l,y,a,e in rest]
w=[m(x[2]) for x in T['words']]; eye='\U0001F440'
r['txt']=[(r['txt'][0][0],r['txt'][0][1],0,T0)]+[(l,y,sh(a),sh(e)) for l,y,a,e in r['txt'][1:]]+[([(CN[0],eye)],625,w[0],w[1]-.1,104),([(CN[1],eye)],625,w[1],w[2]-.1,104),([(CN[2],'\U0001F381')],625,w[2],DROP+.35,104)]
print('reveal',DROP,'words',[round(x,2) for x in w],'couple',round(T0,2))
D.render(r,r['name'],DROP,duck=.35,out='BACKNEST_EN_321' if EN else 'BACKNEST_321',flash=True)
