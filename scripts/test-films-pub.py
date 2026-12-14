#!/usr/bin/env python3
"""Offline regression checks for films-pub. Use its Python environment with FFmpeg on PATH."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

skill = Path(__file__).resolve().parents[1] / 'skills' / 'films-pub'


def run(*args, expected=0):
    p = subprocess.run(args, capture_output=True, text=True, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    assert p.returncode == expected, (args, p.stdout, p.stderr)
    return p.stdout + p.stderr


def queue_test():
    plan, rows = [], []
    for i, channel in enumerate(('a', 'b', 'c')):
        plan.append(dict(type='schedule', date='2099-07-14T12:30:00+02:00', integrationId=channel,
                         postsAndComments=[dict(content='Clip', attachments=['sample.mp4'])],
                         settings=[dict(key='title', value='Intro')]))
        rows.append(dict(id=f'post{i}', platform='demo', state='QUEUE', content='Clip',
                         publishDate='2099-07-14T10:30:00', integrationId=channel, settings=dict(title='Intro')))

    def verify(phase, posts, status, expected):
        Path('queue.json').write_text(json.dumps({'posts': posts}))
        Path('plan.json').write_text(json.dumps({'socialPost': plan}))
        log = run(sys.executable, skill / 'tools/postiz_check.py', phase, 'queue.json', 'plan.json',
                  '--expect', '3', expected=expected)
        assert status in log, log

    verify('before', [], 'FREE', 0)
    verify('before', rows[:1], 'ALREADY_QUEUED', 1)
    verify('after', rows[:1], 'MISSING', 1)
    verify('after', rows, 'MATCH', 0)
    verify('after', [dict(p, id='same') for p in rows], 'CHECK_ID', 1)
    verify('after', rows + [rows[1]], 'DUPLICATE_SLOT', 1)
    verify('after', [dict(p, settings={}) for p in rows], 'SETTINGS_CHANGED', 1)


def signature_test():
    import numpy as np
    import soundfile as sf

    rate = 48000
    t = np.arange(3 * rate) / rate
    sf.write('bed.wav', .1 * np.sin(2 * np.pi * 160 * t), rate)
    sf.write('word.wav', .1 * np.sin(2 * np.pi * 240 * t[:rate]), rate)
    config = dict(dur=3, bpm=120, music=dict(file='bed.wav', farutSignatureHz=400),
                  vo=dict(dir='.', lines=[['word', .25]]))
    path = Path('ending.json')
    path.write_text(json.dumps(config))
    mix = [sys.executable, skill / 'scripts/mix.py', '.', '--timeline', path, '--gain', '0']
    run(*mix, '--out', 'full.wav')
    run(*mix, '--no-music', '--out', 'dry.wav')
    full, sr = sf.read('full.wav')
    dry, _ = sf.read('dry.wav')
    assert sr == rate and full.shape == dry.shape == (3 * rate, 2)
    assert abs(dry[:rate]).max() > .01 and abs(dry[2 * rate:]).max() < .0001

    def amplitude(start, hz):
        i = round(start * rate)
        window = full[i:i + rate // 5, 0]
        return abs(np.fft.rfft(window)[hz // 5]) * 2 / len(window)

    # Two notes a fourth apart, half a beat between attacks. The bed outlasts the first attack.
    assert amplitude(1.75, 300) < .001 < amplitude(2, 300)
    assert amplitude(2, 400) < .001 < amplitude(2.25, 400)
    assert amplitude(2, 160) > .005 and amplitude(2.6, 160) < .001
    assert abs(full[-rate // 4:]).max() > .001 and abs(full[-240:]).max() < .001
    # 181 frames at 60 fps. Test the actual two-pass loudness path between whole seconds.
    config['dur'] = 181 / 60
    path.write_text(json.dumps(config))
    run(sys.executable, skill / 'scripts/mix.py', '.', '--timeline', path, '--out', 'fractional.wav')
    assert sf.info('fractional.wav').frames == 181 * 800
    config['music']['stopBeat'] = 4
    path.write_text(json.dumps(config))
    assert 'stopBeat' in run(*mix, '--out', 'invalid.wav', expected=1)
    del config['music']['farutSignatureHz']
    path.write_text(json.dumps(config))
    run(*mix, '--out', 'cut.wav')
    cut, _ = sf.read('cut.wav')
    assert abs(cut[-rate // 2:]).max() < .0001


def audio_video_test():
    import numpy as np
    import soundfile as sf

    # Place the voice and the effect in disjoint windows to test the actual sound.
    freq = 48000
    tone = .18 * np.sin(2 * np.pi * 440 * np.arange(freq) / freq)
    sf.write('line.wav', tone, freq)
    sf.write('effect.wav', np.concatenate((np.zeros(freq), tone)), freq)
    timeline = dict(dur=2, bpm=120, effects='effect.wav', vo=dict(dir='.', lines=[['line', 0]]))
    Path('timeline.json').write_text(json.dumps(timeline))
    mix = [sys.executable, skill / 'scripts/mix.py', '.', '--timeline', 'timeline.json', '--no-music']
    run(*mix, '--out', 'spoken.wav')
    run(*mix, '--no-voice', '--out', 'effects.wav')
    for file, spoken in [('spoken.wav', True), ('effects.wav', False)]:
        x, rate = sf.read(file)
        assert rate == freq and x.shape == (2 * freq, 2)
        assert bool(abs(x[:freq // 2]).max() > .01) == spoken
        assert abs(x[3 * freq // 2:]).max() > .01
    for size in ('320x180', '180x320'):
        run('ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'testsrc2=size={size}:rate=60:duration=2',
            '-c:v', 'libx264', f'{size}.mp4')
    export = [sys.executable, skill / 'tools/versions.py', '--wide', '320x180.mp4', '--tall', '180x320.mp4',
              '--mix', 'VO=spoken.wav', '--mix', 'FX=effects.wav', '--name', 'Launch', '--out', 'final']
    assert 'trailing silence' not in run(*export)
    sf.write('quiet-end.wav', np.concatenate((tone, np.zeros(freq))), freq)
    review = run(sys.executable, skill / 'tools/versions.py', '--tall', '180x320.mp4',
                 '--mix', 'Quiet=quiet-end.wav', '--name', 'Demo', '--out', 'test-end')
    assert 'trailing silence' in review
    assert len(list(Path('final').glob('*.mp4'))) == 4
    run(*export, expected=2)  # Existing exports must survive a retry.
    assert len(Path('final/SHA256SUMS').read_text().splitlines()) == 4


with tempfile.TemporaryDirectory() as work:
    os.chdir(work)
    queue_test()
    signature_test()
    audio_video_test()
print('PASS: offline schedule, Farut signature, voice without music, isolated effects, AAC endings, four checked exports')
