"""TossJet unboxing POV 1080p: drops frames 215-220 (blurry jet flip) and raises the loudness."""
import subprocess
V,O='TossJet_unbox_pov_1080p_raw.mp4','TossJet_unbox_pov_1080p_NoMusic.mp4'
A,B=215/24,221/24
f=(f"[0:v]trim=end_frame=215,setpts=PTS-STARTPTS[v1];[0:v]trim=start_frame=221,setpts=PTS-STARTPTS[v2];[v1][v2]concat=n=2:v=1:a=0[v];"
   f"[0:a]atrim=0:{A+.015},asetpts=PTS-STARTPTS[a1];[0:a]atrim=start={B-.015},asetpts=PTS-STARTPTS[a2];"
   f"[a1][a2]acrossfade=d=0.03,volume=5.5dB,alimiter=limit=0.84:level=false[a]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',V,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',O],check=True)
