"""KEEPER – immersion VFX pass. Reads the v1 master as raw RGB from stdin,
writes processed raw RGB to stdout. Picture timing untouched (2,880 frames).
"""
import sys, numpy as np
from PIL import Image, ImageFilter

W, H = 1920, 1080
FS = W * H * 3
rng = np.random.default_rng(1958)

# ---------------- events
FLASHES = [12, 30, 1086, 1104, 1278, 1296, 1470, 1488, 1662, 1680, 1854, 1872,
           2046, 2224, 2238, 2256, 2622, 2640, 2814, 2832]
# boat tap frames to echo over the door taps
BOAT_ECHO = {2652: 14, 2670: 32}   # door tap frame -> boat frame where the echo starts (4 f before contact)
ECHO_PRE, ECHO_LEN = 4, 12
JOIN = range(1534, 1539)
RADIO = (240, 312)                 # call: 10.0–13.0 s
DROPS = [(10.95, 11.05, 0.6), (12.04, 12.12, 0.7), (12.78, 13.0, 1.0)]
DOZE = (1800, 1968)                # eyes close … handle slowing
STARTLE = 1968
SILENCE = (2052, 2112)             # after the lone flash: the missing one

xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
AMBER = np.array([1.0, 0.80, 0.55], np.float32)
vign = (1 - 0.9 * (((xx - 0.5) * 1.15) ** 2 + ((yy - 0.5) * 1.4) ** 2)).clip(0, 1)

def beam(img, k):
    """k = frames relative to flash peak (-7..7). Soft amber band sweeping L->R."""
    I = 0.38 * np.exp(-(k / 3.2) ** 2)
    if I < 0.01:
        return img
    cx = 0.5 + k * 0.12                     # sweep across ~14 frames
    tilt = (yy - 0.5) * 0.18
    band = np.exp(-(((xx - cx - tilt) / 0.22) ** 2))
    glow = (band * I + 0.10 * I)[..., None] * AMBER
    return 1 - (1 - img) * (1 - glow)       # screen

def tear(img, s):
    """analog radio interference, strength s (0..1)."""
    out = img.copy()
    nb = int(3 + 6 * s)
    for _ in range(nb):
        y0 = rng.integers(0, H - 10); h = int(rng.integers(8, 60 + 120 * s))
        dx = int(rng.integers(-1, 2) * rng.integers(4, 10 + 50 * s))
        out[y0:y0 + h] = np.roll(out[y0:y0 + h], dx, axis=1)
    # scan lines + flicker + slight chroma slip
    out *= (1 - 0.10 * s * (np.arange(H) % 3 == 0))[:, None, None].astype(np.float32)
    out *= np.float32(1 + rng.uniform(-0.25, 0.12) * s)
    out[..., 0] = np.roll(out[..., 0], int(3 * s) + 1, axis=1)
    out[..., 2] = np.roll(out[..., 2], -int(3 * s) - 1, axis=1)
    return out

def blur(img, r):
    if r < 0.3:
        return img
    p = Image.fromarray((img.clip(0, 1) * 255).astype(np.uint8))
    small = p.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(float(r) / 4))
    return np.asarray(small.resize((W, H), Image.BILINEAR)).astype(np.float32) / 255

def desat(img, a):
    g = img.mean(2, keepdims=True)
    return img * (1 - a) + g * a

# ---------------- preload boat frames for the echo (from master file passed as argv[1])
import subprocess
def grab(frames):
    out = {}
    for f in frames:
        b = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', f'select=eq(n\\,{f})',
                            '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                           capture_output=True, stdin=subprocess.DEVNULL).stdout
        out[f] = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
    return out
need = sorted({b + i for b in BOAT_ECHO.values() for i in range(ECHO_LEN)})
BOAT = grab(need)

prev = None; cur = None
inp = sys.stdin.buffer; outp = sys.stdout.buffer
buf = []
n = int(sys.argv[2]) if len(sys.argv) > 2 else 0
nxt = inp.read(FS)
while nxt and len(nxt) == FS:
    fr = nxt
    nxt = inp.read(FS)
    t = n / 24
    touched = False
    img = None
    a = np.frombuffer(fr, np.uint8).reshape(H, W, 3)

    def get():
        return a.astype(np.float32) / 255

    # join blend 14A->14B
    if n in JOIN and prev is not None and nxt and len(nxt) == FS:
        b = np.frombuffer(nxt, np.uint8).reshape(H, W, 3)
        img = (prev.astype(np.float32) + a + b) / (3 * 255); touched = True

    # beam sweeps
    for f in FLASHES:
        k = n - f
        if -7 <= k <= 7:
            img = beam(img if touched else get(), k); touched = True

    # radio interference
    if RADIO[0] <= n < RADIO[1]:
        for a0, a1, s in DROPS:
            if a0 - 2 / 24 <= t < a1:
                ss = s if t >= a0 else 0.3 * s
                img = tear(img if touched else get(), ss); touched = True
                break

    # doze: breathing blur + closing vignette + desat
    if DOZE[0] <= n < DOZE[1]:
        p = (n - DOZE[0]) / (DOZE[1] - DOZE[0])
        breath = 0.5 - 0.5 * np.cos(2 * np.pi * (n - DOZE[0]) / 34)
        r = (2 + 10 * p) * breath
        im = img if touched else get()
        im = blur(im, r)
        dark = 1 - (0.15 + 0.45 * p) * (1 - vign)[..., None] * (0.6 + 0.4 * breath)
        img = desat(im * dark, 0.25 * p); touched = True
    if STARTLE <= n < STARTLE + 3:
        img = (img if touched else get()) * np.float32(1.18 - 0.06 * (n - STARTLE)); touched = True

    # the missing flash: frame drains
    if SILENCE[0] <= n < SILENCE[1]:
        p = (n - SILENCE[0]) / (SILENCE[1] - SILENCE[0])
        im = img if touched else get()
        img = desat(im, 0.45 * p) * np.float32(1 - 0.28 * p) * (1 - 0.35 * p * (1 - vign))[..., None]
        touched = True

    # memory echo of the rail taps over the door taps
    for d, b0 in BOAT_ECHO.items():
        k = n - (d - ECHO_PRE)
        if 0 <= k < ECHO_LEN:
            op = 0.30 * np.exp(-((k - ECHO_PRE) / 3.5) ** 2) if k <= ECHO_PRE else 0.30 * np.exp(-(k - ECHO_PRE) / 3.0)
            im = img if touched else get()
            img = im * (1 - op) + BOAT[b0 + k] * op; touched = True

    if touched:
        outp.write((img.clip(0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    else:
        outp.write(fr)
    prev = a
    n += 1
sys.stderr.write(f'frames {n}\n')
