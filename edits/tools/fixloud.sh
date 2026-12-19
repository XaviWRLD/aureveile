#!/bin/bash
# usage: fixloud.sh file.mp4 target
f="$1"; tgt="$2"
I=$(ffmpeg -i "$f" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
g=$(python3 -c "print(round($tgt-($I),2))")
ffmpeg -loglevel error -y -i "$f" -c:v copy -af "volume=${g}dB,alimiter=limit=0.89" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "${f%.mp4}.tmp.mp4" && mv "${f%.mp4}.tmp.mp4" "$f"
I2=$(ffmpeg -i "$f" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
echo "$(basename $f) $I -> $I2"
