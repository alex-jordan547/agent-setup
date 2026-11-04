"""French voice-over: Gemini TTS, voices Charon and Orus one line each in turn (the user's choice, 2026-11-01),
word timings from ElevenLabs forced alignment (the exact text, no transcription guesses).

Usage: python3 vo_fr.py <film>/audio/vo [--redo Charon,Orus]
Reads lines.json ([id, text, start_s, tempo?], start_s = where the line's take starts in the film; odd lines Charon, even Orus;
tempo > 1 speeds a line up with ffmpeg atempo, the words' times scaled to match).
The free Gemini key allows 10 requests a day per model, so each voice reads all its lines in ONE request
(gemini-3.1-flash-tts-preview), and the take is cut into one wav per line at the aligned word boundaries.
Writes <id>.wav (24 kHz) and words.json in tools/vo.py's format. "vodmora.com" is spoken "vodmora point com", shown as one word.
A voice's take is kept while its lines are unchanged (takes.json); --redo forces a new take.
"""
import json, sys, os, base64, wave, subprocess, urllib.request, time
import numpy as np
from pathlib import Path
vo = Path(sys.argv[1]); args = sys.argv[2:]
redo = set(args[args.index('--redo') + 1].split(',')) if '--redo' in args else set()
MODEL = os.environ.get('VO_FR_MODEL', 'gemini-3.1-flash-tts-preview')   # another TTS model has its own daily quota
GK = open(os.path.expanduser('~/.config/extracteur/gemini-api-key')).read().strip()
EK = open(os.path.expanduser('~/.config/extracteur/elevenlabs-api-key')).read().strip()
say = lambda t: t.replace('vodmora.com', 'vodmora point com')
cuts = json.loads((vo / 'cuts.json').read_text()) if (vo / 'cuts.json').exists() else {}
takes = json.loads((vo / 'takes.json').read_text()) if (vo / 'takes.json').exists() else {}

def tts(text, voice):
    body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": GK})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    if 'content' not in r['candidates'][0]: raise SystemExit(f"TTS {voice}: {json.dumps(r)[:600]}")
    return np.frombuffer(base64.b64decode(r['candidates'][0]['content']['parts'][0]['inlineData']['data']), np.int16)

def align(pcm, text):
    tmp = str(vo / '.align_tmp.wav')
    with wave.open(tmp, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm.tobytes())
    out = subprocess.run(['curl', '-s', '-X', 'POST', 'https://api.elevenlabs.io/v1/forced-alignment', '-H', '@-', '-F', f'file=@{tmp}', '-F', f'text={text}'],
                         input=f'xi-api-key: {EK}\n', capture_output=True, text=True).stdout
    return [w for w in json.loads(out)['words'] if w['text'].strip()]

lines = json.loads((vo / 'lines.json').read_text())
tempo = {r[0]: (r[3] if len(r) > 3 else 1.0) for r in lines}
groups = {}
for i, (lid, text, start, *_) in enumerate(lines): groups.setdefault('Charon' if i % 2 == 0 else 'Orus', []).append((lid, text, start))
out = json.loads((vo / 'words.json').read_text()) if (vo / 'words.json').exists() else {}
for voice, g in groups.items():
    key = '\n'.join(say(t) for _, t, _ in g)
    if takes.get(voice, {}).get('key') == key and voice not in redo and (vo / f'take_{voice}.npy').exists():
        pcm = np.load(vo / f'take_{voice}.npy'); print(voice, 'take kept')
    else:
        pcm = tts('\n\n'.join(say(t) for _, t, _ in g), voice); np.save(vo / f'take_{voice}.npy', pcm)
        (vo / f'align_{voice}.json').unlink(missing_ok=True); print(voice, 'new take', round(len(pcm) / 24000, 1), 's', flush=True)
    if (vo / f'align_{voice}.json').exists(): ws = json.loads((vo / f'align_{voice}.json').read_text())
    else: ws = align(pcm, ' '.join(say(t) for _, t, _ in g)); (vo / f'align_{voice}.json').write_text(json.dumps(ws, ensure_ascii=False))
    k, spans = 0, []
    for lid, text, start in g:
        n = len(say(text).split()); spans.append((lid, text, start, ws[k:k + n])); k += n
    assert k == len(ws), (voice, k, len(ws))
    for j, (lid, text, start, lw) in enumerate(spans):
        nxt = spans[j + 1][3][0]['start'] if j + 1 < len(spans) else len(pcm) / 24000
        a = max(0, lw[0]['start'] - .15); b = min(lw[-1]['end'] + .3, nxt - .06)
        seg = pcm[int(a * 24000):int(b * 24000)].astype(np.float32)
        f = min(len(seg), int(.03 * 24000)); seg[-f:] *= np.linspace(1, 0, f); seg[:int(.005 * 24000)] *= np.linspace(0, 1, int(.005 * 24000))
        # words cut out of the take after the fact (cuts.json: {line: [word, ...]}): the word and the pause after it go,
        # so a line can lose a word without a new take (the daily TTS quota is small)
        toks = text.split()
        for i in sorted((i for i, x in enumerate(lw) if x['text'].strip('.,;:!?') in cuts.get(lid, [])), reverse=True):
            k0, k1 = int((lw[i]['start'] - a) * 24000), int((lw[i + 1]['start'] - a) * 24000); d = (k1 - k0) / 24000
            r = min(120, k0, len(seg) - k1); seg[k0 - r:k0] *= np.linspace(1, 0, r); seg[k1:k1 + r] *= np.linspace(0, 1, r)
            seg = np.concatenate([seg[:k0], seg[k1:]])
            lw = lw[:i] + [{**x, 'start': x['start'] - d, 'end': x['end'] - d} for x in lw[i + 1:]]; toks = toks[:i] + toks[i + 1:]
        text = ' '.join(toks)
        tp = tempo[lid]
        with wave.open(str(vo / f'{lid}.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(seg.astype(np.int16).tobytes())
        if tp != 1:
            tmp = str(vo / f'{lid}.tmp.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(vo / f'{lid}.wav'), '-af', f'atempo={tp}', '-ar', '24000', '-ac', '1', tmp], check=True)
            os.replace(tmp, vo / f'{lid}.wav')
            with wave.open(str(vo / f'{lid}.wav')) as w: seg = np.zeros(w.getnframes())
        rel = [{'text': x['text'], 'start': round((x['start'] - a) / tp, 3), 'end': round((x['end'] - a) / tp, 3)} for x in lw]
        shown, m = [], 0
        for tok in text.split():
            c = 3 if tok.lower().startswith('vodmora.com') else 1
            grp = rel[m:m + c]; m += c
            if tok in (':', '?', '!', ';') and shown: shown[-1]['text'] += '\u00a0' + tok; shown[-1]['end'] = grp[-1]['end']; continue
            shown.append({'text': tok, 'start': grp[0]['start'], 'end': grp[-1]['end']})
        out[lid] = {'text': text, 'start': start, 'len': round(len(seg) / 24000, 3), 'voice': voice, 'tempo': tp, 'phonemes': '', 'words': shown}
    takes[voice] = {'key': key, 'model': MODEL}
out = {r[0]: out[r[0]] for r in lines}
for lid, v in out.items(): print(lid, v['voice'], f"{v['len']:.2f} s", f"speech {v['words'][0]['start']:.2f}-{v['words'][-1]['end']:.2f}")
(vo / 'words.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
(vo / 'takes.json').write_text(json.dumps(takes, ensure_ascii=False, indent=1))
