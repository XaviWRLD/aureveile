#!/bin/bash
# join an upscaled 1080p Genjutsu 3-2-1 opening (dead pause 2.35–3.25 s removed) with an upscaled Seedance middle, 1080x1920
# usage: join321_1080.sh open.mp4 mid.mp4 out.mp4
ffmpeg -nostdin -v error -y -i "$1" -i "$2" -filter_complex "[0:v]trim=0:2.35,setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[a];[0:v]trim=3.25:5.6,setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[b];[1:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[v]" -map "[v]" -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p "$3"
