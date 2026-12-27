#!/bin/bash
# Check a 3-2-1 clip: timed contact sheet (4 frames per second) + loudness curve, so the counts can be matched to the teases.
# usage: check321.sh clip.mp4 outdir
set -e
V="$1"; O="$2"; mkdir -p "$O"
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 "$V"
ffmpeg -nostdin -v error -y -i "$V" -vf "fps=4,scale=270:-1,drawtext=text='%{pts\:flt}':x=8:y=8:fontsize=30:fontcolor=white:box=1:boxcolor=black,tile=8x4" -frames:v 1 "$O/sheet.jpg"
ffmpeg -nostdin -v error -y -i "$V" -filter_complex "[0:a]showwavespic=s=1600x300:split_channels=0[w]" -map "[w]" -frames:v 1 "$O/wave.png"
python3 -I - "$V" <<'P'
import subprocess,sys,array,math
r=16000; n=r//10
a=array.array('h',subprocess.run(['ffmpeg','-nostdin','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(r),'-f','s16le','-'],capture_output=True).stdout)
for i in range(0,len(a)-n,n):
    d=20*math.log10(max(1,math.sqrt(sum(x*x for x in a[i:i+n])/n))/32768)
    print(f"{i/r:4.1f}s {d:6.1f} dB "+'#'*max(0,int(d+60)))
P
