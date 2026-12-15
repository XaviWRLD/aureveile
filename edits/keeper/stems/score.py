"""KEEPER – Nolan-style score layer, synthesised (no third-party music).
Writes 48 kHz stereo stems: tick.wav, shepard.wav, drone.wav, plus duck.npy
(gain automation for the original mix). Everything is locked to master time.
"""
import numpy as np, wave
SR = 48000
DUR = 120.0
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(8)

def write(name, x):
    x = np.clip(x, -1, 1)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    w = wave.open(name, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()

def env(points):
    """piecewise-linear automation, points = [(sec, value), ...]"""
    p = np.array(points, float)
    return np.interp(t, p[:, 0], p[:, 1])

def db(x):
    return 10 ** (x / 20)

# ---------------------------------------------------------------- TICK
# A pocket-watch tick: a tiny metallic click (resonant bandpassed noise + two
# short inharmonic partials). Alternating tick / tock pitch.
def click(pitch):
    L = int(0.045 * SR); tt = np.arange(L) / SR
    n = rng.standard_normal(L) * np.exp(-tt * 900)
    # crude resonators
    out = n * 0.35
    for f, d, a in [(pitch, 160, 0.9), (pitch * 1.73, 220, 0.5), (pitch * 2.91, 300, 0.25)]:
        out += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * d)
    return out / np.abs(out).max()

TICK, TOCK = click(3100), click(2650)

# tempo map (ticks per second) – the clock is the film's pulse:
#  00–26  calm 1.0/s           (night, the call, the fault)
#  26–45  effort: 1.0 -> 2.0/s (crank / lens cross-cut accelerates)
#  45–60  answer: falls back to 1.0/s
#  60–68  the watch: 1.0/s, a touch louder (on screen)
#  68–86  hours pass: 1.0 -> 0.55/s (she tires)
#  86–88  THE SILENCE: no ticks
#  88–93  last push: 1.4 -> 2.4/s
#  93+    dawn: clock stops for good
rate = env([(0, 1.0), (26, 1.0), (45, 2.0), (47, 1.2), (60, 1.0), (68, 1.0),
            (86, 0.55), (88, 1.4), (93, 2.4), (120, 2.4)])
gate = np.ones(N)
gate[(t >= 85.9) & (t < 88.0)] = 0
gate[t >= 93.0] = 0
phase = np.cumsum(rate) / SR
idx = np.where(np.diff(np.floor(phase)) > 0)[0] + 1
tick = np.zeros(N)
for k, i in enumerate(idx):
    if not gate[i]:
        continue
    c = TICK if k % 2 == 0 else TOCK
    e = min(N, i + len(c)); tick[i:e] += c[:e - i]
tick_lvl = env([(0, -40), (3, -33), (26, -32), (45, -27), (47, -31), (60, -29),
                (68, -30), (86, -35), (88, -31), (93, -26), (120, -26)])
tick *= db(tick_lvl)
# slight stereo: tick L, tock R
tickL = tick.copy(); tickR = tick.copy()

# ---------------------------------------------------------------- SHEPARD
# Endlessly rising Shepard tone: octave-spaced sines under a fixed Gaussian
# spectral envelope; glide speed 1 octave / 12 s.
def shepard(rate_oct_per_s, base=55.0, n_oct=7):
    out = np.zeros(N)
    pos = np.cumsum(rate_oct_per_s) / SR  # octaves travelled
    center = np.log2(base) + n_oct / 2
    for k in range(n_oct):
        o = (k + pos) % n_oct
        f = base * 2 ** o
        amp = np.exp(-0.5 * ((np.log2(f) - center) / 1.1) ** 2)
        ph = 2 * np.pi * np.cumsum(f) / SR
        out += amp * np.sin(ph)
    return out / n_oct

sh = shepard(np.full(N, 1 / 12))
sh_lvl = env([(0, -90), (24, -90), (26.5, -40), (36, -33), (44.9, -28), (45.0, -90),
              (84, -90), (88.0, -36), (92.9, -26), (93.0, -90), (120, -90)])
sh *= db(sh_lvl)

# ---------------------------------------------------------------- DRONE
# Low organ-like drone on D (36.7 Hz + 73.4 + 110 fifths) with slow beating;
# at dawn it opens to a warm D-major voicing for the final hold.
def tone(f, det=0.15):
    return (np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * (f + det) * t)) / 2

dark = 0.6 * tone(36.71) + 0.45 * tone(73.42, 0.22) + 0.25 * tone(110.0, 0.3)
warm = (0.5 * tone(73.42) + 0.35 * tone(110.0, 0.2) + 0.3 * tone(146.83, 0.25)
        + 0.22 * tone(185.0, 0.3) + 0.12 * tone(220.0, 0.35))
# soft lowpass-ish breathing
breath = 0.85 + 0.15 * np.sin(2 * np.pi * t / 7.0)
dark_lvl = env([(0, -60), (4, -36), (13, -34), (26, -32), (45, -30), (47, -38),
                (60, -35), (68, -33), (85.8, -30), (86.0, -90), (88.0, -90), (88.5, -32),
                (93, -28), (98, -45), (103, -90), (120, -90)])
warm_lvl = env([(0, -90), (103, -90), (107, -40), (111.5, -34), (115, -27),
                (119.4, -25), (119.92, -25), (119.96, -90), (120, -90)])
drone = dark * breath * db(dark_lvl) + warm * breath * db(warm_lvl)
# hard cut to nothing on the last frame
drone[t >= 119.958] = 0

# ---------------------------------------------------------------- DUCK MAP for original mix (dB)
# Nolan dynamics: bed pulled down under the clock, a near-total vacuum at
# THE SILENCE, the knock and the latch left fully exposed, last frame dry.
duck = env([(0, 0), (85.7, 0), (86.0, -14), (87.9, -14), (88.2, 0),
            (119.92, 0), (119.958, -90), (120, -90)])

write('tick.wav', np.stack([tickL * 1.0, tickR * 0.8], 1))
write('shepard.wav', np.stack([sh, np.roll(sh, 240)], 1))
write('drone.wav', np.stack([drone, np.roll(drone, 96)], 1))
np.save('duck.npy', duck[::480])  # 100 Hz control rate
print('ok', len(idx), 'ticks')
