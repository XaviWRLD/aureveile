#!/usr/bin/env python3
"""edit_reel.py R1 [R2 ...] [--final]   (Reel Editing System, section 7)"""
import json, os, subprocess, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
sys.path.insert(0, HERE)
from specs import SONGS, SPECS, CTA
import caption
FPS = 60
def sh(cmd): subprocess.run(cmd, check=True)
def probe_frames(p):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                               "stream=nb_read_frames", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())
def lufs(p):
    o = subprocess.run(["ffmpeg", "-nostdin", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([l for l in o.splitlines() if l.strip().startswith("I:")][-1].split()[1])
def beat_grid(song):
    j = os.path.splitext(song["path"])[0] + ".beats.json"
    if not os.path.exists(j): sh(["python3", os.path.join(HERE, "song_scan.py"), song["path"]])
    return np.array(json.load(open(j))["beats"])
def beat_at(beats, x):  # fractional beat index -> time
    i = int(np.floor(x)); f = x - i
    return beats[i] + f * (beats[i + 1] - beats[i])
ZOOMS = {"in": (1.0, 1.15), "out": (1.15, 1.0), "push": (1.0, 1.30), "static": (1.0, 1.0), "hook": (1.0, 1.0)}  # hook static: no zooms (10 Dec 2026)

def render_seg(src, t_in, nframes, speed, zoom, focus, W, H, out, crf):
    key = json.dumps([os.path.realpath(src), round(t_in, 4), nframes, round(speed, 5), zoom, focus, W, H, crf, 2])
    if os.path.exists(out) and os.path.exists(out + ".key") and open(out + ".key").read() == key: return  # cached
    z0, z1 = ZOOMS[zoom]; fx, fy = focus; n1 = max(nframes - 1, 1)
    z = f"{z0}+({z1}-{z0})*on/{n1}"
    x = f"max(0,min(iw-iw/zoom,{fx}*iw-iw/zoom/2))"; y = f"max(0,min(ih-ih/zoom,{fy}*ih-ih/zoom/2))"
    vf = (f"setpts=(PTS-STARTPTS)/{speed},fps={FPS},tpad=stop_mode=clone:stop=3,"
          f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase:flags=lanczos,crop={2*W}:{2*H},"
          f"zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS},setsar=1,"
          f"eq=saturation=1.08,colorbalance=rm=0.02:bm=-0.02")
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t_in:.4f}", "-i", src, "-an", "-vf", vf, "-frames:v", str(nframes),
        "-c:v", "libx264", "-crf", str(crf), "-preset", "medium", "-pix_fmt", "yuv420p", out])
    open(out + ".key", "w").write(key)

def build(code, final=False):
    sp = SPECS[code]; song = SONGS[sp["song"]]; beats = beat_grid(song)
    W, H, crf, tag = (1080, 1920, 16, "final") if final else (720, 1280, 18, "preview")
    work = f"out/work_{code}"; os.makedirs(work, exist_ok=True)
    di = int(np.argmin(np.abs(beats - song["drop"]))); drop = beats[di]
    hook_end_f = round(sp["hook_end"] * FPS); hook_end = hook_end_f / FPS
    song_start = drop - hook_end
    if song_start < song.get("min_off", 0): sys.exit(f"{code}: song_start {song_start:.2f} < min_off")
    cuts = [0, hook_end_f]; cum = 0
    for s in sp["segs"]:
        cum += s[2]; cuts.append(round((beat_at(beats, di + cum) - song_start) * FPS))
    if beat_at(beats, di + cum) > beats[-1]: sys.exit("song too short")
    total_f = cuts[-1]; report = {"code": code, "song_start": round(song_start, 3), "drop": round(drop, 3), "cuts": cuts, "segs": []}
    parts = []
    # hook
    if not 4.0 <= hook_end <= 5.0: print(f"WARN {code}: hook {hook_end:.2f}s outside 4–5 s")
    p = f"{work}/s0.mp4"; render_seg(sp["src"], sp.get("hook_in", 0), hook_end_f, sp.get("hook_speed", 1.0), "hook", sp.get("hook_focus", (0.5, 0.5)), W, H, p, crf); parts.append(p)
    ok = True
    for k, s in enumerate(sp["segs"]):
        src, t_in, nb, zoom, focus, shot_end = s; src = src or sp["src"]
        if zoom != "static": print(f"WARN {code} seg{k+1}: zoom {zoom!r} but house rule is no zooms")
        n = cuts[k + 2] - cuts[k + 1]; need = n / FPS; avail = shot_end - t_in - 0.02
        speed = min(1.0, avail / need)
        if speed < 0.8: ok = False; print(f"FAIL {code} seg{k+1}: speed {speed:.2f}")
        p = f"{work}/s{k+1}.mp4"; render_seg(src, t_in, n, speed, zoom, focus, W, H, p, crf); parts.append(p)
        f = probe_frames(p)
        if f != n: ok = False; print(f"FAIL {code} seg{k+1}: {f} frames != {n}")
        report["segs"].append({"in": t_in, "out": round(t_in + need * speed, 3), "speed": round(speed, 3), "frames": n, "zoom": zoom})
    open(f"{work}/list.txt", "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-c", "copy", f"{work}/joined.mp4"])
    # captions: hook text(s) then CTA; every change on a cut frame
    caps = sp["texts"] + [sp.get("cta_caption", CTA)]; starts = [0, cuts[sp["cta"] + 1]]
    caption.CENTER_Y = sp.get("cap_y", 379)  # per-reel caption height (centre of the text block, px of 1920)
    pngs = []
    for i, c in enumerate(caps):
        png = f"captions/{code}_{i}.png"; caption.render(c["lines"], png); pngs.append(png)
        from PIL import Image
        bb = Image.open(png).getbbox(); wfrac = (bb[2] - bb[0]) / 1080
        if wfrac > 0.92: ok = False; print(f"FAIL caption {i} width {wfrac:.2f}")
        report.setdefault("caption_widths", []).append(round(wfrac, 3))
    ends = [starts[1] - 1, total_f - 1]
    # audio: countdown voice (hook sound) + song. Fixed gains (measured), no loudnorm filter: it shifts timing.
    vfile, words = sp["voice"] if sp.get("voice") else (os.path.join(ROOT, "songs", "vo_pixie.wav"), []); T = total_f / FPS; AF = "aformat=sample_rates=48000:channel_layouts=stereo"
    import soundfile as sf
    vo, vsr = sf.read(vfile, always_2d=True); SR = 48000
    if vsr != SR:
        import librosa; vo = librosa.resample(vo.T, orig_sr=vsr, target_sr=SR).T
    if vo.shape[1] == 1: vo = np.repeat(vo, 2, axis=1)
    buf = np.zeros((int(round(T * SR)), 2))
    for a, b, at in words:  # place each countdown word exactly
        seg = vo[int(a * SR):int(b * SR)]; i0 = int(at * SR); buf[i0:i0 + len(seg)] += seg[:len(buf) - i0]
    he = int(hook_end * SR); fl = int(0.04 * SR)
    buf[he - fl:he] *= np.linspace(1, 0, fl)[:, None]; buf[he:] = 0
    sf.write(f"{work}/voice.wav", buf, SR)
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{song_start:.4f}", "-i", song["path"], "-af", f"atrim=0:{T:.4f},asetpts=PTS-STARTPTS,{AF}", f"{work}/song.wav"])
    gv = -16 - lufs(f"{work}/voice.wav"); gs = -16 - lufs(f"{work}/song.wav")
    if sp.get("hook_duck") is not None:  # plain dip: song at hook_duck x during the countdown, full from the drop
        # level the song under the countdown to hook_duck x the song's level after the drop (the intro is much quieter)
        y, _ = sf.read(f"{work}/song.wav", always_2d=True); rms = lambda a, b: np.sqrt(np.mean(y[int(a * SR):int(b * SR)] ** 2)) + 1e-9
        k = round(min(sp["hook_duck"] * rms(hook_end, T) / rms(0, max(0.5, hook_end - 0.9)), 6.0), 3); r = 0.08
        print(f"  hook song gain x{k} (= {sp['hook_duck']} of post-drop level)")
        fa = [f"[0:a]volume={gv:.2f}dB[ha]",
              f"[1:a]volume={gs:.2f}dB,volume='{k}+(1-{k})*clip((t-{hook_end - r:.4f})/{r},0,1)':eval=frame[ma]",
              f"[ha][ma]amix=inputs=2:normalize=0:duration=longest,atrim=0:{T:.4f}[a]"]
    else:
        fa = [f"[0:a]volume={gv:.2f}dB,asplit[ha0][key]", "[ha0]volume=0.6[ha]", f"[1:a]volume={gs:.2f}dB[m0]",
              "[m0][key]sidechaincompress=threshold=0.02:ratio=8:attack=10:release=900[ma]",
              f"[ha][ma]amix=inputs=2:normalize=0:duration=longest,atrim=0:{T:.4f}[a]"]
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{work}/voice.wav", "-i", f"{work}/song.wav", "-filter_complex", ";".join(fa), "-map", "[a]", f"{work}/mix.wav"])
    gm = -14 - lufs(f"{work}/mix.wav")
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{work}/mix.wav", "-af",
        f"volume={gm:.2f}dB,alimiter=limit=0.84:level=false:latency=1,afade=t=out:st={T-0.25:.4f}:d=0.25,atrim=0:{T:.4f}", f"{work}/audio.wav"])
    fc = []; ins = ["-i", f"{work}/joined.mp4"] + sum([["-i", p] for p in pngs], []) + ["-i", f"{work}/audio.wav"]
    v = "[0:v]"
    for i, p in enumerate(pngs):
        fc.append(f"[{1+i}:v]scale={W}:{H}[c{i}]"); fc.append(f"{v}[c{i}]overlay=0:0:enable='between(n,{starts[i]},{ends[i]})'[v{i}]"); v = f"[v{i}]"
    fc.append(f"[{1+len(pngs)}:a]anull[a]")
    out = f"out/{tag}/{code}_{sp['name']}{'_EDIT' if final else '_720p'}.mp4"
    vargs = ["-c:v", "libx264", "-crf", str(crf), "-preset", "slow" if final else "medium", "-pix_fmt", "yuv420p", "-r", str(FPS)]
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", v, "-map", "[a]",
        "-frames:v", str(total_f), *vargs, "-c:a", "aac", "-b:a", "256k", "-map_metadata", "-1", "-movflags", "+faststart", out])
    report.update({"total_s": round(T, 3), "cta_start_pct": round(100 * starts[1] / total_f, 1), "caption_starts": starts, "out": out})
    if not 13 <= T <= 15.5: print(f"WARN {code}: total {T:.2f}s outside 13–15.5")
    if not 66 <= report["cta_start_pct"] <= 74: print(f"WARN {code}: CTA at {report['cta_start_pct']}%")
    json.dump(report, open(out.replace(".mp4", ".json"), "w"), indent=1)
    print(("OK " if ok else "CHECK ") + json.dumps({k: report[k] for k in ("code", "total_s", "cta_start_pct", "song_start", "caption_widths")}))

if __name__ == "__main__":
    final = "--final" in sys.argv
    for c in [a for a in sys.argv[1:] if not a.startswith("--")]: build(c, final)
