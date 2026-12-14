# mix.py <film folder> [--out out/mix.wav] [--lufs -14] [--no-music] [--no-voice] [--timeline film.json]
# The film's soundtrack: the music bed from spec.music, plus a sound effect on every cue the blocks registered
# (whips, slams, typing, pops...), placed from the film's own cue list. Sounds come from <film>/audio/sfx/:
# one file per kit name (whoosh.wav, impact.mp3, key_1.wav, key_2.wav... variants rotate). The core kit is 12 sounds;
# every other cue name falls back to one of them. Custom sounds (stomp.wav, bell.wav...) play on cues of the same
# name from spec.cues, at the level set in spec.sounds. Music ducks under the big hits; two-pass loudness to the target.
import sys, os, json, glob, subprocess, argparse, wave, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from filmserver import serve
here = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('film'); ap.add_argument('--out'); ap.add_argument('--lufs', type=float, default=-14)
ap.add_argument('--no-music', action='store_true'); ap.add_argument('--kit')
ap.add_argument('--no-voice', action='store_true', help='omit narration and its ducking')
ap.add_argument('--timeline', help='local JSON from the edit instead of a browser spec')
ap.add_argument('--gain', type=float, help='apply this gain (dB) instead of normalising: a --no-music mix at the full mix\'s gain, so voice and effects keep their level')
a = ap.parse_args()
if a.timeline:
    with open(a.timeline) as timeline:
        info = json.load(timeline)
    info.setdefault('cues', [])
else:
    url, srv = serve(a.film)
    try:
        info = json.loads(subprocess.check_output(['node', os.path.join(here, 'info.mjs')], env={**os.environ, 'FILM_URL': url}))
    finally:
        srv.shutdown()
SR = 48000; BEAT = 60 / info['bpm']; dur = info['dur'] + .6
kit = a.kit or os.path.join(a.film, 'audio', 'sfx')
out = a.out or os.path.join(a.film, 'out', 'mix.wav'); os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
AUDIO = ('.wav', '.mp3', '.m4a', '.aif', '.aiff', '.flac')

def decode(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
cache = {}
def sound(name):
    # every file for a kit name: name.ext or name_N.ext, peak-normalised to -1 dBFS so the level table means something
    if name not in cache:
        xs = []
        for f in sorted(glob.glob(os.path.join(kit, name + '*'))):
            stem, ext = os.path.splitext(os.path.basename(f))
            if ext.lower() not in AUDIO or not (stem == name or (stem.startswith(name + '_') and stem[len(name) + 1:].isdigit())): continue
            x = decode(f); pk = np.abs(x).max() or 1; xs.append(x / pk * 10 ** (-1 / 20))
        cache[name] = xs
    return cache[name]
def pick(names):
    for n in names.split('|'):
        if sound(n): return n
    return None
onset = lambda x: int(np.argmax(np.abs(x).max(1) > .2 * np.abs(x).max()))
peak = lambda x: int(np.argmax(np.abs(x).max(1)))

# cue name: list of (kit names, first that exists | align: onset, peak, end or loop | offset s | level dB)
MAP = {
    'key': [('key', 'onset', 0, -19)], 'tick': [('tick', 'onset', 0, -15)], 'pop': [('pop', 'onset', 0, -15)],
    'thock': [('thock|pop', 'onset', 0, -9)], 'whoosh': [('whoosh', 'peak', .12, -12)], 'whoosh_big': [('whoosh_big|whoosh', 'peak', .14, -5)],
    'impact': [('impact', 'onset', 0, -2)], 'impact_big': [('impact_big|impact', 'onset', 0, -3)], 'hit': [('hit|impact', 'onset', 0, -2)],
    'slash': [('slash|whoosh', 'peak', .05, -3.5)], 'sparkle': [('sparkle|tick', 'onset', 0, -19)], 'glitch': [('glitch', 'onset', 0, -13)],
    'power_down': [('power_down|glitch', 'onset', 0, -12)], 'draw': [('draw|whoosh', 'onset', 0, -14)], 'riser': [('riser', 'end', 0, -9)],
    'drop': [('drop|impact_big|impact', 'onset', 0, -4)], 'stretch': [('stretch|whoosh', 'onset', 0, -12)], 'squeeze': [('stretch|whoosh', 'onset', 0, -15)],
    'send': [('send|key', 'onset', 0, -3), ('whoosh', 'peak', .1, -14)], 'click': [('click|key', 'onset', 0, -1.5), ('impact', 'onset', 0, -10)],
    'scroll': [('scroll', 'onset', 0, -17)], 'tick_run': [('tick_run|tick', 'loop', 0, -21)], 'ding': [('ding|tick', 'onset', 0, -15)],
    'rewind': [('rewind|whoosh_big|whoosh', 'onset', 0, -11)], 'suck': [('suck|riser', 'end', 0, -9)],
    'logo_hit': [('logo_hit|impact_big|impact', 'onset', 0, -3)],
}
m = info.get('music') or {}
signature = m.get('farutSignatureHz')
levels = info.get('sounds') or {}
if signature is not None:
    if not m.get('file') or m.get('stopBeat'):
        raise SystemExit('Farut signature needs a music file and no stopBeat.')
    if not isinstance(signature, (int, float)) or not 200 <= signature <= 1000:
        raise SystemExit('Use the landing note in Hz (200 to 1000) for farutSignatureHz.')
    levels.setdefault('logo_hit', None)
N = int(dur * SR); sfx = np.zeros((N, 2), np.float32)
def place(x, start, g):
    s = int(round(start * SR)); lo, hi = max(0, s), min(N, s + len(x))
    if hi > lo: sfx[lo:hi] += x[lo - s:hi - s] * g
if info.get('effects'):
    place(decode(os.path.join(a.film, info['effects'])), 0, 10 ** (info.get('effectsGain', 0) / 20))
count, missing = {}, set()
for c in info['cues']:
    name, t, gain = c['name'], c['t'], c.get('gain', 1)
    if name in levels and levels[name] is None: continue   # spec.sounds.<name>: null mutes that sound everywhere
    i = count.get(name, 0); count[name] = i + 1
    for names, align, off, db in MAP.get(name, [(name, 'onset', 0, -8)]):
        if name in levels: db = levels[name]
        k = pick(names)
        if not k: missing.add(names.split('|')[0]); continue
        xs = sound(k); x = xs[i % len(xs)]; g = gain * 10 ** (db / 20)
        if align == 'loop':
            L = c.get('dur', 1); step = len(x) / SR if k == 'tick_run' else .075; q = 0
            while q * step < L: place(x if k == 'tick_run' else x[:int(step * SR * 1.5)], t + q * step, g); q += 1
            continue
        if align == 'end': start = c.get('end', t) - len(x) / SR
        elif align == 'peak': start = t + off - peak(x) / SR
        else: start = t + off - onset(x) / SR
        if 'dur' in c and align == 'onset':
            L = int(c['dur'] * SR); x = x[:L].copy(); fl = min(len(x), int(.25 * SR)); x[-fl:] *= np.linspace(1, 0, fl)[:, None]
        place(x, start, g)

def farut_ending(bed, hz):
    # Keep the rising fourth and timbre of the two trials, transposed to the final chord.
    beat = max(0, round((info['dur'] - 1) / BEAT)) * BEAT
    if info['dur'] - beat - BEAT / 2 < .42:
        beat -= BEAT
    start, end = round(beat * SR), round(info['dur'] * SR)
    if start < 0 or len(bed) < start + round(.4 * SR):
        raise SystemExit('Leave room for both Farut notes and extend the music through the final beat.')
    print(f'Farut signature: {beat:.3f}s and {beat + BEAT / 2:.3f}s')
    t = np.arange(end - start) / SR
    # Ease the drums down before the first note. Keep the voice and effects independent.
    fade_start = max(0, start - round(.27 * SR))
    fade_end = start + round(.4 * SR)
    ramp = (np.arange(fade_start, fade_end) - start) / SR
    bed[fade_start:fade_end] *= np.interp(ramp, [-.27, 0, .16, .4], [1, .32, .19, 0])[:, None]
    bed = np.pad(bed[:fade_end], ((0, end - fade_end), (0, 0)))
    tail = np.zeros(len(t))
    for delay, freq, level, decay in [(0, hz * .75, .26, .165), (BEAT / 2, hz, .29, .23),
                                     (BEAT / 2, hz / 4, .17, .24)]:
        u = np.maximum(0, t - delay)
        phase = 2 * np.pi * freq * u
        note = np.sin(phase) + .24 * np.sin(2.002 * phase) * np.exp(-15 * u)
        amp = level * (1 - np.exp(-240 * u)) * np.exp(-u / decay)
        tail += note * amp
    tail *= np.clip((info['dur'] - beat - t) / .16, 0, 1)
    bed[start:] += tail[:, None]
    return bed

music = np.zeros((N, 2), np.float32)
if m.get('file'):   # decoded even with --no-music: the voice is levelled against it, then it is dropped
    stop = m.get('stopBeat'); st = (stop * BEAT if stop else info['dur']) + .03
    mus = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(m.get('offset', 0)), '-t', f'{st:.4f}', '-i', os.path.join(a.film, m['file']), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], check=True, stdout=subprocess.PIPE).stdout
    mus = np.frombuffer(mus, np.float32).reshape(-1, 2).copy()
    fi = min(len(mus), int(.012 * SR)); mus[:fi] *= np.linspace(0, 1, fi)[:, None]
    if signature is not None:
        mus = farut_ending(mus, signature)
    elif stop:   # intentional hard cut in an existing edit
        e = int((stop * BEAT + .015) * SR); mus = mus[:e]; fo = int(.02 * SR); mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
    else:
        fo = min(len(mus), int(1.2 * SR)); mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
    music[:min(N, len(mus))] = mus[:N] * 10 ** (m.get('gain', -3.5) / 20)
duck = np.ones(N, np.float32)
for c in info['cues']:
    if levels.get(c['name'], 0) is None: continue
    if c['name'] in ('impact_big', 'drop', 'hit', 'impact', 'slash', 'click', 'logo_hit') or c['name'] in levels:
        s = int(c['t'] * SR); dd = .5 if c['name'] in ('impact_big', 'drop', 'logo_hit') else .62
        env = np.concatenate([np.linspace(1, dd, int(.03 * SR)), np.linspace(dd, 1, int(.35 * SR))])
        seg = duck[s:s + len(env)]; duck[s:s + len(env)] = np.minimum(seg, env[:len(seg)])
def db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
# voice-over (spec.vo: { dir, lines: [[id, start s], ...], over: dB above the ducked music }): music and effects duck under it
vo = np.zeros((N, 2), np.float32); vact = np.zeros(N, np.float32)
v = {} if a.no_voice else (info.get('vo') or {})
takes = []
for lid, st in v.get('lines', []):
    x = decode(os.path.join(a.film, v.get('dir', 'audio/vo'), lid + '.wav'))
    s0 = int(round(st * SR))
    end = round(info['dur'] * SR)
    if not 0 <= s0 < end or np.any(np.abs(x[end - s0:]) > 10 ** (-45 / 20)):
        raise SystemExit(f'Voice outside picture duration: {lid}')
    n = min(len(x), end - s0)
    if not np.any(np.abs(x[:n]) > 10 ** (-45 / 20)):
        raise SystemExit(f'Silent voice take: {lid}')
    vo[s0:s0 + n] += x[:n]; vact[s0:s0 + n] = 1
    takes.append((lid, s0, s0 + n))
if v.get('lines'):
    # Centred moving average in linear time, with the same alignment as convolve(..., 'same').
    k = int(.2 * SR)
    integral = np.cumsum(np.pad(vact, (k // 2 + 1, (k - 1) // 2)), dtype=np.float64)
    sm = np.clip((integral[k:] - integral[:-k]) * (1.6 / k), 0, 1)
    music = music * 10 ** (-v.get('duckMusic', 7) * sm / 20)[:, None]; sfx = sfx * 10 ** (-v.get('duckSfx', 3) * sm / 20)[:, None]
    on = vact > 0; act = np.abs(vo).max(1) > 10 ** (-45 / 20)
    bed_level = db((music * duck[:, None])[on])
    # With an effects-only bed, using the RMS of silence would erase the voice.
    target = bed_level + v.get('over', 9) if bed_level > -60 else -18
    gv = 10 ** ((target - db(vo[on & act])) / 20)
    vo *= gv
    bed = sfx if a.no_music else music * duck[:, None] + sfx
    marg = []
    for lid, s0, s1 in takes:
        m = act[s0:s1]; marg.append((round(db(vo[s0:s1][m]) - db(bed[s0:s1][m]), 1), lid))
    print('voice over the bed per line (dB):', ' '.join(f'{l}:{d:+.1f}' for d, l in marg))
    print(f"voice: {len(takes)} lines, {20 * np.log10(gv):+.1f} dB, target RMS {target:.1f} dBFS")
if a.no_music: music[:] = 0   # same voice and effect gains as the full mix
mix = (music * duck[:, None] + sfx + vo) * 10 ** (-6 / 20)
if not np.any(np.abs(mix[:round(info['dur'] * SR)]) > 1e-6):
    raise SystemExit('Empty mix. Check the selected stems and cue files.')
weak = []
for c in info['cues']:
    if levels.get(c['name'], 0) is None: continue
    if c['name'] in ('impact', 'impact_big', 'hit', 'drop', 'slash', 'logo_hit', 'click') or c['name'] in levels:
        s0 = int(c['t'] * SR); s1 = s0 + int(.15 * SR); d = db(sfx[s0:s1]) - db(music[s0:s1] * duck[s0:s1, None])
        if d < 0: weak.append(f"{c['name']}@{c['t']:.2f}s {d:+.1f} dB")
tmp = out + '.raw.wav'
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())
r = subprocess.run(['ffmpeg', '-v', 'info', '-i', tmp, '-af', f'loudnorm=I={a.lufs}:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
print(f"raw mix: {js['input_i']} LUFS, normalising gain {a.lufs - float(js['input_i']):+.2f} dB")
af = f"loudnorm=I={a.lufs}:TP=-1:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true"
if a.gain is not None: af = f'volume={a.gain}dB,aresample=192000,alimiter=limit=0.891:level=false,aresample={SR}'   # true peaks limited at 192 kHz
# Trim after resampling. An output -t can truncate the last loudnorm block between whole seconds.
af += f",aresample={SR},atrim=end_sample={round(info['dur'] * SR)}"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', af, '-ar', str(SR), out], check=True)
os.remove(tmp)
print(f"{out}: {sum(count.values())} cues, loudness target {a.lufs} LUFS")
if missing: print('no file for these sounds (their cues are silent):', ', '.join(sorted(missing)))
if weak: print('hits quieter than the music (raise them in spec.sounds or lower music.gain):', '; '.join(weak[:12]))
