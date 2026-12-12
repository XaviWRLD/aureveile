#!/usr/bin/env python3
"""Re-score 10 myHeatedGloves motion-graphic videos: replace the stock beat with a tempo-matched song,
a strong beat landing on the first scene change. Video stream is copied untouched."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
U = "/root/.claude/uploads/36f44319-1f84-532a-991c-8803b39245c5"
SONGS = "/home/user/aureveile/edits/Reels/songs"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); os.makedirs(OUT, exist_ok=True)
VIDS = {"01": "ceb56034-Gloves_01", "02": "ea954df1-Gloves_02", "03": "3f66e75d-Gloves_03", "04": "6d098447-Gloves_04",
        "05": "c6103b09-Gloves_05", "06": "8ba5bf28-Gloves_06", "07": "943eb284-Gloves_07", "08": "94cb7f98-Gloves_08",
        "09": "33aadad3-Gloves_09", "10": "2adc9e78-Gloves_10"}
# per video: (song, first scene change, scene period = 4 beats)
PLAN = {"01": ("Christmas_Baby_Please_Come_Home", 1.90, 1.867), "02": ("Last_Christmas", 2.30, 2.267),
        "03": ("Training_Season_Live_from_the_Royal_Albert_Hall", 1.867, 1.867), "04": ("Housewife", 1.70, 1.717),
        "05": ("Last_Christmas_-_Pudding_Mix", 2.43, 2.40), "06": ("Be_My_Baby", 1.90, 1.867),
        "07": ("Training_Season_Live_from_the_Royal_Albert_Hall", 2.30, 2.03), "08": ("Somebodys_Watching_Me", 1.93, 2.00),
        "09": ("Christmas_Baby_Please_Come_Home", 1.80, 1.867), "10": ("Be_My_Baby", 1.867, 1.867)}
used = {}
def sh(a): subprocess.run(a, check=True)
report = {}
for code, (song, c, P) in PLAN.items():
    src = f"{U}/{VIDS[code]}.mp4"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    b = json.load(open(f"{SONGS}/{song}.beats.json")); beats = np.array(b["beats"]); bt = 60 / b["bpm"]
    k = max(1, round(P / 4 / bt)) if P / 4 > bt else 1  # song beats per video beat
    r = (4 * bt) / P  # >1 = speed song up
    while r < 0.85: r *= 2
    while r > 1.25: r /= 2
    y, sr = sf.read(f"{SONGS}/{song}.wav") if os.path.exists(f"{SONGS}/{song}.wav") else (None, None)
    if y is None:
        sh(["ffmpeg", "-v", "error", "-y", "-i", f"{SONGS}/{song}.mp3", "-ac", "1", "-ar", "22050", f"{OUT}/_{song}.wav"]); y, sr = sf.read(f"{OUT}/_{song}.wav")
    if y.ndim > 1: y = y.mean(1)
    need = dur * r
    best = None
    for s0 in beats[::2]:
        a = s0 - c * r
        if a < 0 or a + need > len(y) / sr: continue
        if any(abs(a - u) < 20 for u in used.get(song, [])): continue
        seg = y[int(a * sr):int((a + need) * sr)]; head = y[int(s0 * sr):int((s0 + 1.5) * sr)]; pre = y[int((s0 - 0.6) * sr):int(s0 * sr)]
        score = np.sqrt(np.mean(seg ** 2)) * (1 + 0.5 * np.sqrt(np.mean(head ** 2)) / (np.sqrt(np.mean(pre ** 2)) + 1e-4)) * min(1.0, np.percentile(np.abs(seg), 10) * 50 + 0.3)
        if best is None or score > best[0]: best = (score, a, s0)
    _, a, s0 = best; used.setdefault(song, []).append(a)
    out = f"{OUT}/Gloves_{code}_SOUND.mp4"
    af = (f"atrim=start={a:.4f}:duration={need + 0.2:.4f},asetpts=PTS-STARTPTS,atempo={r:.5f},"
          f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={dur - 0.35:.3f}:d=0.35,atrim=0:{dur:.4f}")
    sh(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", f"{SONGS}/{song}.mp3", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
        "-c:a", "aac", "-b:a", "256k", "-shortest", "-map_metadata", "-1", "-movflags", "+faststart", out])
    report[code] = {"song": song, "tempo_x": round(r, 3), "song_from_s": round(float(a), 2), "beat_on_first_cut_s": round(float(s0), 2)}
    print(code, report[code])
json.dump(report, open(f"{OUT}/report.json", "w"), indent=1)
