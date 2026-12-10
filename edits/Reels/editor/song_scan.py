#!/usr/bin/env python3
"""song_scan.py song.mp3 -> bpm, beat grid (cached .beats.json), top drop candidates (RMS jump over one beat)."""
import sys, json, os, numpy as np, librosa
p = sys.argv[1]; y, sr = librosa.load(p, sr=22050, mono=True)
tempo, bf = librosa.beat.beat_track(y=y, sr=sr); beats = librosa.frames_to_time(bf, sr=sr)
bpm = float(np.atleast_1d(tempo)[0]); g = np.median(np.diff(beats))
if g > 1.5 * 60 / bpm:  # half-time fix
    beats = np.sort(np.concatenate([beats, (beats[:-1] + beats[1:]) / 2])); g = np.median(np.diff(beats))
dur = len(y) / sr
while beats[-1] + g < dur: beats = np.append(beats, beats[-1] + g)
rms = librosa.feature.rms(y=y, hop_length=512)[0]; rt = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=512)
def e(a, b): m = (rt >= a) & (rt < b); return float(rms[m].mean()) if m.any() else 0
cands = []
for i in range(4, len(beats) - 4):
    pre = e(beats[i - 2], beats[i]); post = e(beats[i], beats[i + 2])
    cands.append((post / max(pre, 1e-4), i, beats[i], pre, post))
cands.sort(reverse=True)
json.dump({"bpm": bpm, "beats": [float(b) for b in beats]}, open(os.path.splitext(p)[0] + ".beats.json", "w"))
print(os.path.basename(p), "bpm %.1f grid %.3f dur %.1f" % (bpm, g, dur))
for r, i, t, a, b in cands[:6]: print("  drop? %.2f s (beat %d) jump x%.2f  rms %.3f->%.3f" % (t, i, r, a, b))
