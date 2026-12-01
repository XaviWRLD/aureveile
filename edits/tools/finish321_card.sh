#!/bin/bash
# like finish321.sh, plus an end card in the last 1.8 s
# usage: finish321_card.sh in_1080.mp4 out.mp4 "hook" "end card|line2" song.mp3 song_start
T=/home/user/aureveile/edits/tools; C=/home/user/aureveile/edits/gloves_321/clips
S=/tmp/claude-0/-home-user-aureveile/36f44319-1f84-532a-991c-8803b39245c5/scratchpad/fin2; mkdir -p $S
D=$(python3 -c "print(round($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")-0.05,2))")
E=$(python3 -c "print(round($D-1.8,2))")
LOOK=vivid python3 $T/cut_reel.py "$1" $S/t.mp4 "0-$D" "$3@0@$E;$4@$E@end" 300 >/dev/null || exit 1
ffmpeg -nostdin -v error -y -i $S/t.mp4 -ss "$6" -i "$5" -i $C/vo_daisy.wav -filter_complex "[1:a]atrim=0:$D,asetpts=PTS-STARTPTS,volume='if(lt(t\,3.32)\,0.7\,1.0)':eval=frame,afade=t=out:st=$(python3 -c "print($D-0.9)"):d=0.9[m];[2:a]atrim=0.45:1.05,asetpts=PTS-STARTPTS,volume=1.5,adelay=200|200[w0];[2:a]atrim=2.19:2.89,asetpts=PTS-STARTPTS,volume=1.5,adelay=1100|1100[w1];[2:a]atrim=3.95:4.60,asetpts=PTS-STARTPTS,volume=1.5,adelay=2000|2000[w2];[m][w0][w1][w2]amix=inputs=4:duration=first:normalize=0,loudnorm=I=-12:TP=-1.0:LRA=9,volume=2dB,alimiter=limit=0.89:level=false[a]" -map 0:v -map "[a]" -t $D -map_metadata -1 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$2" && echo "OK $2 $D"
