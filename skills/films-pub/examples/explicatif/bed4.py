"""bed4.py <film> [track] : la musique du film explicatif, taillée dans « Sport » (Sub_Clair, 120 BPM) à la mesure près.
Intro calme jusqu'à la chute (audio/bed.json: drop), puis le corps du morceau (mesures 8 à 55, reprises au besoin)
jusqu'au logo ; pendant chaque « problème » (lows: [début, solution]) la musique passe derrière un passe-bas
(étouffée), et elle s'ouvre d'un coup sur la solution. Écrit <film>/audio/music.wav (48 kHz)."""
import json, subprocess, sys, numpy as np, wave
film = sys.argv[1]; src = sys.argv[2] if len(sys.argv) > 2 else f'{film}/../film1-dce/audio/music.mp3'
SR = 48000; BAR = 2.0; P0 = 0.458   # bar k of the track starts at P0 + 2k s
cfg = json.load(open(f'{film}/audio/bed.json'))
dec = lambda p, af=None: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p] + (['-af', af] if af else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
x = dec(src)
n_in = int(round(cfg['drop'] / BAR)); n_main = int(round((cfg['logo'] - cfg['drop']) / BAR)) + 2
bars = list(range(8 - n_in, 8)); body = list(range(8, 56))
while len(bars) < n_in + n_main: bars += body[:n_in + n_main - len(bars)]
L = int(BAR * SR); X = int(.02 * SR); out = np.zeros(((len(bars)) * L + X, 2), np.float32)
fade = np.sin(np.linspace(0, np.pi / 2, X))[:, None] ** 2
for i, b in enumerate(bars):
    s = int((P0 + BAR * b) * SR); seg = x[s:s + L + X].copy()
    if len(seg) < L + X: seg = np.pad(seg, ((0, L + X - len(seg)), (0, 0)))
    joined = i == 0 or bars[i - 1] != b - 1   # a jump in the track: crossfade over 20 ms
    if joined and i: seg[:X] *= fade; out[i * L:i * L + X] *= fade[::-1]
    if joined and i: out[i * L:i * L + L + X] += seg
    else: out[i * L:i * L + L + X] = seg if i == 0 else np.concatenate([out[i * L:i * L + X] if False else seg[:X], seg[X:]])
tmp = f'{film}/audio/.bed_full.wav'
def write(p, a):
    with wave.open(p, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype('<i2').tobytes())
write(tmp, out)
mu = dec(tmp, 'lowpass=f=420,lowpass=f=420,volume=1.5dB')[:len(out)]
env = np.zeros(len(out), np.float32)   # 1 = muffled
for a, h in cfg['lows']:
    i0, i1 = int(a * SR), int(h * SR); r0 = int(.12 * SR)
    env[i0:i1] = 1; env[i0:i0 + r0] = np.linspace(0, 1, r0)
out = out * (1 - env[:, None]) + mu * env[:, None]
write(f'{film}/audio/music.wav', out)
import os; os.remove(tmp)
print(f'{film}/audio/music.wav', f'{len(out) / SR:.1f} s', f'{len(bars)} bars, jumps at', [i * 2 for i in range(1, len(bars)) if bars[i] != bars[i - 1] + 1])
