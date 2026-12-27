"""Tighten the 3-2-1 draft: cut still frames so each hand move lands on its word. Frame numbers at 24 fps."""
import subprocess
S='TossJet_321_draft1_480p.mp4'; O='TossJet_321_draft1_synced.mp4'
V=[(0,11),(24,47),(62,65),(71,96),(104,114),(118,193)]
A=[(0,34),(61,89),(101,120),(127,193)]
n=sum(b-a for a,b in V); assert n==sum(b-a for a,b in A),(n,sum(b-a for a,b in A))
f=''.join(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];" for i,(a,b) in enumerate(V))
f+=''.join(f"[v{i}]" for i in range(len(V)))+f"concat=n={len(V)}:v=1:a=0,fps=24[v];"
for i,(a,b) in enumerate(A):
    d=(b-a)/24
    f+=f"[0:a]atrim={a/24:.5f}:{b/24:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.4f}:d=0.012[a{i}];"
f+=''.join(f"[a{i}]" for i in range(len(A)))+f"concat=n={len(A)}:v=0:a=1[a]"
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',S,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],check=True)
print(n/24)
