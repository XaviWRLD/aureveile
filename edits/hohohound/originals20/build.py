import subprocess, sys, os, glob, json
B="/tmp/claude-0/s/394140077769/scratchpad/"; D=B+"r20/"
OUT="/home/user/aureveile/edits/hohohound/originals20/"; os.makedirs(OUT,exist_ok=True); os.makedirs(D+"work",exist_ok=True)
S={"aiw":(B+"hm2/songs/aiw.mp3",50.03),"cancan":(B+"hm2/songs/cancan.mp3",106.037),"bmb":(B+"hm2/songs/bmb.mp3",130.48),
   "lastx":(B+"hm2/songs/lastx.mp3",7.709),"nk44":(B+"hm2/songs/nk.mp3",44.582),"nk12":(B+"hm2/songs/nk.mp3",12.75),
   "xmas":(B+"hm/xmas.mp3",6.15),"music":(B+"pop/music.wav",6.87),
   "thunder":("/home/user/aureveile/edits/travel_mom/DIY_kit/3_extras/Thunderstruck.mp3",162.18)}
def src(n): return glob.glob(D+f"src/{n:02d}_*.mp4")[0]
# (name, product, segments[(clip,a,b)], hook_end_index (segments covering the hook), REV, sound, CTA)
R={
1:("SantaRagdoll_OneGift","Projector",[(30,0,5.05),(30,5.1,6.4),(42,1.8,4.3),(30,7.2,9.9),(47,0.4,2.35)],1,4.6,"aiw","PAW"),
2:("SantaDIY_OrangeCat","Ball",[(38,0,3.05),(38,3.1,6.05),(38,6.1,8.5),(31,9.0,11.6),(38,8.6,11.1)],1,3.08,"cancan","BALL"),
3:("PuppyFirstGift","Projector",[(41,0,5.0),(43,0,2.25),(43,2.4,4.9),(45,4.2,6.4),(47,2.4,4.0)],1,4.17,"bmb","HUNT"),
4:("SantaCloseup_Ragdoll","Projector",[(35,0,5.35),(35,5.4,6.4),(35,7.0,9.6),(43,5.0,7.4),(35,9.8,12.0)],1,4.9,"music","CAT"),
5:("Grandpa_Ragdolls","Projector",[(37,0,5.2),(37,5.25,6.95),(37,7.05,9.8),(30,11.0,12.4),(35,7.2,9.65)],1,4.2,"nk44","MOUSE"),
6:("SantaDIY_GreyCat","Ball",[(11,0,3.05),(11,3.1,6.0),(39,6.2,8.45),(38,11.2,12.9),(31,9.0,12.45)],1,3.08,"xmas","POP"),
7:("LazyGolden_Button","Projector",[(33,0,2.05),(33,2.1,4.9),(33,4.95,9.3),(34,8.9,10.6),(42,2.4,3.5),(33,12.5,14.0)],2,4.92,"thunder","HUNT"),
8:("Puppy_BlanketStare","Projector",[(40,0,4.0),(43,0,2.25),(43,2.4,5.2),(42,1.8,5.0),(47,0,1.3)],1,3.15,"lastx","PAW"),
9:("Grandma_Dachshund","Ball",[(13,0,3.05),(13,3.1,6.0),(31,6.1,8.5),(39,0.1,2.9),(38,6.3,8.5)],1,3.08,"nk12","BALL"),
10:("Beagle_NotReady","Projector",[(34,0,2.0),(34,2.05,3.95),(34,4.0,7.3),(34,8.85,10.65),(33,9.35,12.4),(34,12.7,13.9)],2,3.96,"aiw","BIO"),
11:("PuppyAndCat","Projector",[(47,0,4.8),(45,1.0,4.0),(42,2.0,5.0),(30,12.4,14.0),(43,6.0,7.1)],1,4.8,"music","CAT"),
12:("SantaDIY_RedDog","Ball",[(10,0,3.05),(10,3.1,6.0),(31,6.1,8.5),(39,11.2,13.0),(38,8.6,11.9)],1,3.08,"cancan","POP"),
13:("POV_WalkAway","Projector",[(45,0,4.6),(45,4.7,7.9),(42,1.6,4.0),(47,1.5,4.8)],1,4.67,"bmb","MOUSE"),
14:("Golden_WaitedAllYear","Ball",[(12,0,3.05),(12,3.1,6.0),(38,6.3,8.5),(31,9.0,12.45),(39,8.6,10.5)],1,3.08,"xmas","BALL"),
15:("Puppy_GiftFirst","Projector",[(43,0,2.25),(43,2.3,4.8),(42,2.0,5.0),(45,5.0,7.9),(47,0.5,3.3)],1,2.29,"thunder","PAW"),
16:("SantaWrap_BlackLabs","Ball",[(14,0,3.05),(14,3.1,6.0),(31,6.1,8.5),(38,8.6,11.0),(39,6.2,8.45)],1,3.08,"lastx","GIFT"),
17:("Cat_Hunting3Hours","Projector",[(30,7.0,9.4),(35,11.0,12.3),(37,5.25,6.95),(30,10.7,12.35),(35,7.0,9.6),(37,7.05,9.8),(42,3.0,4.1)],1,2.4,"nk44","HUNT"),
18:("OneButton","Projector",[(42,0,5.0),(45,4.7,7.0),(43,6.0,9.0),(47,2.0,5.2)],1,1.33,"xmas","PAW"),
19:("Cat_RefusesToShare","Ball",[(39,0,3.05),(39,6.1,8.45),(38,8.6,11.0),(31,9.0,11.6),(39,11.2,13.0),(38,6.3,7.6)],1,3.08,"nk12","CAT"),
20:("SantaDIY_vs_Real","Ball",[(31,0,3.05),(31,3.1,6.0),(38,11.2,12.9),(39,6.2,8.45),(31,9.0,12.5)],1,3.08,"bmb","BALL")}
G="fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
def build(k):
    name,prod,segs,hk,rv,snd,cta=R[k]
    T=round(sum(b-a for _,a,b in segs),3); HE=sum(b-a for _,a,b in segs[:hk]); CTA=round(0.7*T,2)
    ins=[];fc=[];au=[]
    for i,(c,a,b) in enumerate(segs):
        ins+=["-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i",src(c)]
        fc.append(f"[{i}:v]{G},trim=0:{b-a:.4f},setpts=PTS-STARTPTS[s{i}]")
        has=subprocess.run(["ffprobe","-v","error","-select_streams","a","-show_entries","stream=index","-of","csv=p=0",src(c)],capture_output=True,text=True).stdout.strip()
        au.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{b-a:.4f},apad=whole_dur={b-a:.4f},asetpts=PTS-STARTPTS[n{i}]" if has else f"anullsrc=r=48000:cl=stereo,atrim=0:{b-a:.4f}[n{i}]")
    n=len(segs)
    fc.append("".join(f"[s{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0,eq=saturation=1.08,colorbalance=rm=0.02:bm=-0.02,unsharp=5:5:0.5:5:5:0[v]")
    fc+= au; fc.append("".join(f"[n{i}]" for i in range(n))+f"concat=n={n}:v=0:a=1[na]")
    subprocess.run(["ffmpeg","-loglevel","error","-y",*ins,"-filter_complex",";".join(fc),"-map","[v]","-map","[na]","-c:v","libx264","-crf","14","-pix_fmt","yuv420p","-c:a","pcm_s16le",D+f"work/b{k}.mov"],check=True)
    Z=f"(1.05-0.05*t/{T})*(1+0.06*max(0,1-(t-{rv})/0.3)*gte(t,{rv}))"
    sp,drop=S[snd]; st=drop-rv
    for music in (True,False):
        ins=["-i",D+f"work/b{k}.mov","-loop","1","-i",D+f"cap/hook{k}.png","-loop","1","-i",D+f"cap/cta_{cta}_1.png","-loop","1","-i",D+f"cap/cta_{cta}_2.png"]
        v=[f"[0:v]scale=w='2*trunc(1080*({Z})/2)':h=-2:eval=frame:flags=bicubic,crop=1080:1920,setsar=1,"
           f"drawbox=c=white@0.45:t=fill:enable='between(t,{rv},{rv+0.066:.3f})',drawbox=c=white@0.18:t=fill:enable='between(t,{rv+0.067:.3f},{rv+0.133:.3f})'[x]",
           f"[x][1:v]overlay=0:0:enable='lt(t,{max(HE,3.0):.3f})':shortest=1[x1]",
           f"[x1][2:v]overlay=0:0:enable='gte(t,{CTA:.3f})':shortest=1[x2]",
           f"[x2][3:v]overlay=0:0:enable='gte(t,{CTA+0.3:.3f})':shortest=1,trim=0:{T},setpts=PTS-STARTPTS,format=yuv420p[v]"]
        if music:
            ins+=["-ss",f"{st:.3f}","-i",sp]
            a=[f"[4:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{T},asetpts=PTS-STARTPTS,volume='if(lt(t,{rv-0.03:.3f}),0.6,1.0)':eval=frame,afade=t=out:st={T-0.6:.3f}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89,aresample=48000[a]"]
        else:
            a=[f"[0:a]afade=t=out:st={T-0.5:.3f}:d=0.5,loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.89,aresample=48000[a]"]
        out=OUT+f"{k:02d}_{prod}_{name}{'' if music else '_NoMusic'}.mp4"
        subprocess.run(["ffmpeg","-loglevel","error","-y",*ins,"-filter_complex",";".join(v+a),"-map","[v]","-map","[a]","-t",str(T),"-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out],check=True)
    print(k,name,f"T={T} hookEnd={HE:.2f} REV={rv} CTA={CTA} sound={snd} cta={cta}",flush=True)
json.dump({k:{"name":v[0],"product":v[1],"sound":v[5],"cta":v[6]} for k,v in R.items()},open(D+"plan.json","w"),indent=1)
for k in ([int(x) for x in sys.argv[1:]] or sorted(R)): build(k)
