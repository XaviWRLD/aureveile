#!/usr/bin/env python3
"""IG carousel 'people who NEED heated gloves' – 1080x1350 (4:5), photos + silent video slides."""
import os, subprocess, sys
from PIL import Image, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(E, "Reels", "editor"))
W, H = 1080, 1350; OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
def cap(lines, png, y=190, px=66):
    os.environ["CAPTION_Y"] = str(y); os.environ["CAPTION_PX"] = str(px)
    import importlib, caption; importlib.reload(caption)
    tmp = png + ".full.png"; caption.render(lines, tmp)
    Image.open(tmp).crop((0, 0, W, H)).save(png); os.remove(tmp)
def photo(src, box, lines, out, y=190, lines2=None, y2=1180, px2=54, dark=1.0):
    im = Image.open(src).convert("RGB").crop(box).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(dark)
    cap(lines, out + ".t.png", y); im.paste(t := Image.open(out + ".t.png"), (0, 0), t)
    if lines2: cap(lines2, out + ".t2.png", y2, px2); im.paste(t2 := Image.open(out + ".t2.png"), (0, 0), t2); os.remove(out + ".t2.png")
    os.remove(out + ".t.png"); im.save(out, quality=95)
def video(src, ss, dur, lines, out, yoff=190):
    png = out + ".t.png"; cap(lines, png)
    vf = f"[0:v]crop=720:900:0:{yoff},scale={W}:{H}:flags=lanczos,eq=saturation=1.08,colorbalance=rm=0.02:bm=-0.02,fps=30[v];[v][1:v]overlay=0:0,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", src, "-i", png,
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                    "-movflags", "+faststart", "-map_metadata", "-1", out], check=True); os.remove(png)
R = os.path.join(E, "gloves_321", "refs"); C = os.path.join(E, "gloves_321", "clips")
# 1 cover – the hook (list + curiosity + "swipe")
photo(f"{R}/glove_flatlay.jpg", (531, 498, 2831, 3373), ["4 people who NEED", "heated gloves this winter 🥶"],
      f"{OUT}/01_cover.jpg", lines2=["swipe 👉"], y2=1230)
video(f"{C}/C3_alwayscold.mp4", 1.0, 7.0, ["1. Your friend who's", "ALWAYS cold 🥶"], f"{OUT}/02_alwayscold.mp4", 150)
video(f"{C}/C1_grandma.mp4", 1.5, 7.5, ["2. Grandma who \"doesn't", "need anything\" 🥹"], f"{OUT}/03_grandma.mp4", 230)
video(f"{C}/C2_worker.mp4", 2.5, 7.0, ["3. The guy who works", "outside all winter 👷"], f"{OUT}/04_worker.mp4", 230)
video(f"{C}/C4_hockeymom.mp4", 1.0, 7.0, ["4. Every hockey mom", "at 5am practice 🏒"], f"{OUT}/05_hockeymom.mp4", 300)
# 6 product proof
photo(f"{R}/glove_pair_closeup.jpg", (346, 0, 2299, 2442), ["One click = warm hands 🔥"], f"{OUT}/06_product.jpg",
      lines2=["3 heat levels · runs on AA batteries", "buckle strap + zipped cuff"], y2=1190)
# 7 share CTA (sends = reach)
photo(f"{R}/glove_flatlay.jpg", (0, 0, 2301, 2876), ["Send this to the one", "who's always cold ❤️"], f"{OUT}/07_cta.jpg",
      lines2=["Cold days. Warm hands.", "Link in bio 🧤"], y2=1180, dark=0.75)
print("done")
