"""KEEPER v3 mix: v2 mix chain + sound for the three new inserts.
usage: python3 audio3.py <turn_flash_frame_1> <turn_flash_frame_2> <turn_shove_frame>
"""
import sys, numpy as np, wave
from scipy.signal import butter, sosfilt
SR = 48000; N = SR * 120
rng = np.random.default_rng(11)
def S(t): return int(round(t * SR))
def rd(n):
    w = wave.open(n); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    return np.pad(x, ((0, max(0, N - len(x))), (0, 0)))[:N]
def wr(n, x):
    w = wave.open(n, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'bandpass', fs=SR, output='sos'), x, axis=0)
def env(points, n=N):
    p = np.array(points, float); return np.interp(np.arange(n) / SR, p[:, 0], p[:, 1])

base = rd('nolan_mix_v2.wav')      # v2 mix (radio call, light passes, score) – built on original timing
f1, f2, shove = [int(a) for a in sys.argv[1:4]]

# ---- 1. RADIO INSERT 7.0–10.0: pull the boat sea out, put the lamp-room radio in
g = 10 ** (env([(0, 0), (6.98, 0), (7.06, -20), (9.9, -20), (10.0, 0), (120, 0)]) / 20)
base *= g[:, None]
t = np.arange(N) / SR
on = env([(0, 0), (7.55, 0), (7.68, 1), (10.05, 1), (10.25, 0.0), (120, 0)])       # dial lights ~7.6 s
hum = (0.6 * np.sin(2 * np.pi * 50 * t) + 0.3 * np.sin(2 * np.pi * 100 * t) + 0.15 * np.sin(2 * np.pi * 150 * t)) * 0.006
hiss = bp(rng.standard_normal(N), 900, 5200) * 0.022
warm = env([(0, 0), (7.6, 0), (8.2, 0.35), (9.9, 1.0), (120, 1.0)])               # volume knob turning up
crack = np.zeros(N); idx = rng.choice(np.arange(S(7.6), S(10.1)), 90, replace=False)
crack[idx] = rng.uniform(-0.3, 0.3, 90); crack = sosfilt(butter(2, 2200, 'highpass', fs=SR, output='sos'), crack)
radio = (hum + (hiss + crack) * warm) * on
click = np.zeros(N); c0 = S(7.42); L = S(0.03)
click[c0:c0 + L] = bp(rng.standard_normal(L), 1500, 6000) * np.exp(-np.linspace(0, 8, L)) * 0.25   # knob detent
base += (radio + click)[:, None] * np.array([1.0, 0.92])

# ---- 2. ROCKS 12.0–13.0: add low surf boom under the existing splash (radio cut stays)
boom = bp(rng.standard_normal(N), 40, 400, 3) * env([(0, 0), (12.0, 0), (12.25, 0.22), (12.78, 0.12), (12.95, 0), (120, 0)])
base += boom[:, None]

# ---- 3. THE TURN 91.0–93.0: sea, wind, the shove, two light passes
g = 10 ** (env([(0, 0), (90.96, 0), (91.04, -9), (92.96, -9), (93.04, 0), (120, 0)]) / 20)
base *= g[:, None]
wind = bp(rng.standard_normal(N), 150, 2400) * env([(0, 0), (90.95, 0), (91.05, 0.06), (92.9, 0.06), (93.0, 0), (120, 0)])
ts = shove / 24
spray = bp(rng.standard_normal(N), 600, 7000) * env([(0, 0), (ts - 0.05, 0), (ts + 0.08, 0.16), (ts + 0.7, 0.0), (120, 0)])
creak_t = np.arange(S(0.45)) / SR
creak = (np.sin(2 * np.pi * (180 + 60 * creak_t / creak_t[-1]) * creak_t) * (1 + 0.6 * np.sign(np.sin(2 * np.pi * 31 * creak_t)))
         * np.exp(-creak_t * 4) * 0.05)
cr = np.zeros(N); i0 = S(ts); cr[i0:i0 + len(creak)] = bp(creak, 150, 2500)
lp = np.zeros((N, 2)); L = S(0.9); e = np.exp(-((np.linspace(-1, 1, L)) / 0.38) ** 2); pan = np.linspace(0.25, 0.75, L)
for f in (f1, f2):
    s0 = S(f / 24) - L // 2; x = bp(rng.standard_normal(L), 180, 1400) * e * 0.09 * 0.5
    lp[s0:s0 + L, 0] += x * (1 - pan); lp[s0:s0 + L, 1] += x * pan
base += (wind + spray + cr)[:, None] + lp

pk = np.abs(base).max(); base /= max(pk / 0.89, 1.0)
wr('nolan_mix_v3.wav', base); print('peak', round(float(pk), 3))
