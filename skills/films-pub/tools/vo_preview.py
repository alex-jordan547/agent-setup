# vo_preview.py <film> <out.m4a> [bpm offset stopBeat beats]: use 0 for a musical fade.
import json, subprocess, sys, os, tempfile
import numpy as np, soundfile as sf
film, out = sys.argv[1], sys.argv[2]
bpm, OFF, STOP, BEATS = (float(x) for x in (sys.argv[3:7] if len(sys.argv) > 6 else (138.99, 90.393, 0, 99)))
SR, BEAT = 48000, 60 / bpm; DUR = BEATS * BEAT
N = int(DUR * SR)
def load(path, ss=0, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, 2)
mus = np.zeros((N, 2), np.float32); m = load(f'{film}/audio/music.mp3', OFF, DUR); mus[:len(m)] = m[:N]
if STOP:
    stop = min(N, int(STOP * BEAT * SR))
    mus[stop:] *= np.exp(-np.arange(N - stop) / (.08 * SR))[:, None]
else:
    fade = min(N, int(1.2 * SR))
    mus[-fade:] *= np.linspace(1, 0, fade)[:, None]
vo = np.zeros((N, 2), np.float32)
for lid, text, start, *opt in json.load(open(f'{film}/audio/vo/lines.json')):
    a = load(f'{film}/audio/vo/{lid}.wav'); s = int(start * SR); vo[s:s + len(a)] += a[:N - s]
env = np.convolve((np.abs(vo[:, 0]) > 1e-3).astype(np.float32), np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
duck = 10 ** (-9 * np.clip(env * 3, 0, 1) / 20)
mix = mus * 10 ** (-5.5 / 20) * duck[:, None] + vo * 10 ** (2 / 20)
mix /= max(1, np.abs(mix).max() / .89)
tmpw = os.path.join(tempfile.mkdtemp(), 'vo_preview.wav'); sf.write(tmpw, mix, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmpw, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', out], check=True)
