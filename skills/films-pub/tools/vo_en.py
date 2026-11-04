"""Voice-over takes with Kokoro am_michael (Apache 2.0, free for commercial use), with each word's start.

Usage: ~/.cache/films-pub/venv/bin/python vo_en.py <film>/audio/vo
Reads lines.json ([id, text, start_s] where start_s is when the first word lands in the film),
writes <id>.wav (24 kHz) and words.json (word starts in seconds from the start of each take).
Word timings come from the model's own phoneme durations: a copy of the graph that also
outputs /encoder/Gather_output_0 (same method as the presentation film's kokoro_words.py).
"""
import json, sys
from pathlib import Path
import kokoro_onnx, onnx, soundfile as sf
from kokoro_onnx.config import EspeakConfig

MODEL = Path.home() / '.cache' / 'hyperframes' / 'tts'
TIMED = Path.home() / '.cache' / 'films-pub' / 'kokoro-v1.0-timed.onnx'
# espeak reads "analyses" as the verb, "vodmora.com" without "dot" and spells out "FUT".
FIXES = {'ˈænɐlˌaɪzᵻz': 'ɐnˈæləsˌiːz', 'vˈɑːdmɔːɹə.kˈɑːm': 'vˈɑːdmɔːɹə dˈɑːt kˈɑːm', 'ˌɛfjˌuːtˈiː': 'fˈʊt'}
MARKS = set('.,!?…;:—"')
VOICE = 'am_michael'

if not TIMED.exists():
    m = onnx.load(str(MODEL / 'models' / 'kokoro-v1.0.onnx'))
    m.graph.node.append(onnx.helper.make_node('Identity', ['/encoder/Gather_output_0'], ['duration']))
    m.graph.output.append(onnx.helper.make_tensor_value_info('duration', onnx.TensorProto.INT64, None))
    onnx.save(m, str(TIMED))
cfg = EspeakConfig(lib_path='/opt/homebrew/lib/libespeak-ng.dylib', data_path='/opt/homebrew/share/espeak-ng-data')
k = kokoro_onnx.Kokoro(str(TIMED), str(MODEL / 'voices' / 'voices-v1.0.bin'), espeak_config=cfg)
assert k.has_timings
vo = Path(sys.argv[1])
out = {}
for lid, text, start in json.loads((vo / 'lines.json').read_text()):
    ph = k.tokenizer.phonemize(text, 'en-us')
    for a, b in FIXES.items():
        ph = ph.replace(a, b)
    audio, rate, spoken = k.create_timed(ph, VOICE, float(__import__('os').environ.get('VO_SPEED', '1.0')), 'en-us', True, True, .25, .1, False)
    sf.write(vo / f'{lid}.wav', audio, rate)
    words, cur = [], None
    for t in spoken:
        if t.phoneme == ' ':
            cur = None; continue
        if cur is None:
            cur = {'ph': '', 'start': None, 'end': None}; words.append(cur)
        cur['ph'] += t.phoneme
        if t.phoneme not in MARKS:
            cur['start'] = cur['start'] if cur['start'] is not None else round(t.start, 3)
            cur['end'] = round(t.end, 3)
    words = [w for w in words if w['start'] is not None]
    tw = text.split()
    for i, w in enumerate(words):
        w['text'] = tw[i] if len(tw) == len(words) else None
    out[lid] = {'text': text, 'start': start, 'len': round(len(audio) / rate, 3), 'phonemes': ph, 'words': words}
    print(lid, f'{len(audio)/rate:.2f} s', ph, flush=True)
(vo / 'words.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
