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
    run(*export)
    assert len(list(Path('final').glob('*.mp4'))) == 4
    run(*export, expected=2)  # Existing exports must survive a retry.
    assert len(Path('final/SHA256SUMS').read_text().splitlines()) == 4


with tempfile.TemporaryDirectory() as work:
    os.chdir(work)
    queue_test()
    audio_video_test()
print('PASS: offline schedule, voice without music, isolated effects, four checked exports')
