"""Mux the requested combinations of finished pictures and mixes. No rendering, no upload."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess as sp
from tempfile import TemporaryDirectory


def probe(path, kind):
    result = sp.check_output(['ffprobe', '-v', 'error', '-select_streams', kind + ':0',
                              '-show_streams', '-of', 'json', path])
    streams = json.loads(result)['streams']
    if not streams or 'duration' not in streams[0]:
        raise SystemExit(f'Missing {kind} track or duration in {path}')
    return streams[0]


def digest(path, kind):
    return sp.check_output(['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-i', path,
                            '-map', '0:' + kind + ':0', '-c', 'copy', '-f', 'hash', '-']).strip()


def loudness(path, duration):
    # Decode both streams. Measure the encoded sound, including any overshoot from AAC.
    log = sp.run(['ffmpeg', '-hide_banner', '-nostdin', '-nostats', '-xerror', '-i', path,
                  '-map', '0:v:0', '-map', '0:a:0', '-af', 'silencedetect=n=-43dB:d=0.6,ebur128=peak=true:framelog=verbose',
                  '-f', 'null', '-'], stderr=sp.PIPE, text=True)
    if log.returncode:
        raise SystemExit(log.stderr[-1500:])
    gaps = re.findall(r'silence_end: ([\d.]+)\s*\|\s*silence_duration: ([\d.]+)', log.stderr)
    if gaps and float(gaps[-1][0]) >= duration - .03:
        print(f'{path.name}  [review trailing silence: {float(gaps[-1][1]):.2f}s]')
    summary = log.stderr.rsplit('Summary:', 1)[-1]
    level = re.search(r'I:\s+(-?[\d.]+) LUFS', summary)
    peak = re.search(r'Peak:\s+(-?[\d.]+) dBFS', summary)
    if not level or not peak or float(level[1]) <= -70 or float(peak[1]) >= 0:
        raise SystemExit(f'Check silence, clipping or ebur128 support in {path}\n{summary}')
    return float(level[1]), float(peak[1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wide', type=Path, help='16:9 master')
    parser.add_argument('--tall', type=Path, help='9:16 master')
    parser.add_argument('--mix', action='append', required=True, metavar='LABEL=FILE')
    parser.add_argument('--name', required=True, help='output filename prefix')
    parser.add_argument('--out', type=Path, required=True, help='new directory')
    args = parser.parse_args()
    if args.out.exists() or not (args.tall or args.wide):
        parser.error('Choose a new output directory and supply at least one picture master')
    if not args.name or Path(args.name).name != args.name:
        parser.error('--name must be a filename prefix')
    videos = {}
    length = None
    for aspect, path in [('16x9', args.wide), ('9x16', args.tall)]:
        if path is None:
            continue
        v = probe(path, 'v')
        if (Fraction(v['width'], v['height']) != Fraction(aspect.replace('x', '/')) or v.get('is_avc') != 'true'
                or any(d.get('rotation', 0) for d in v.get('side_data_list', []))):
            parser.error(f'Expected {aspect} H.264 MP4: {path}')
        duration = float(v['duration'])
        if length is None:
            length = duration
        if abs(length - duration) > .001 or abs(float(v.get('start_time', 0))) > .001:
            parser.error(f'Picture timelines differ or do not start at zero: {path}')
        videos[aspect] = (path, v, digest(path, 'v'))
    mixes = {}
    for pair in args.mix:
        label, _, src = pair.partition('=')
        if not re.fullmatch(r'[A-Za-z0-9_-]+', label) or not src or label.lower() in {k.lower() for k in mixes}:
            parser.error('Use unique LABEL=FILE pairs (letters, digits, hyphens, underscores)')
        a = probe(src, 'a')
        if abs(float(a['duration']) - length) > .001 or abs(float(a.get('start_time', 0))) > .001:
            parser.error(f'Expected a mix starting at zero and lasting {length:g}s: {src}')
        mixes[label] = src

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out.parent) as temp:
        dest = Path(temp) / 'exports'
        dest.mkdir()
        hashes = {}
        ff = ['ffmpeg', '-v', 'error', '-nostdin', '-xerror', '-n']
        seen = set()
        for label, src in mixes.items():
            track = Path(temp) / (label + '.m4a')
            sp.run(ff + ['-i', src, '-map', '0:a:0', '-map_metadata', '-1', '-ar', '48000',
                         '-ac', '2', '-c:a', 'aac', '-b:a', '288k', track], check=True)
            audio_hash = digest(track, 'a')
            if audio_hash in seen:
                raise SystemExit(f'Identical mixes, check stems: {label}')
            seen.add(audio_hash)
            for aspect, (master, original, video_hash) in videos.items():
                target = dest / f'{args.name}-{aspect}-{label}.mp4'
                sp.run(ff + ['-i', master, '-i', track, '-map', '0:v:0', '-map', '1:a:0',
                             '-c', 'copy', '-map_metadata', '-1', '-movflags', '+faststart', target], check=True)
                v, a = probe(target, 'v'), probe(target, 'a')
                if (any(v.get(k) != original.get(k) for k in ('width', 'height', 'nb_frames', 'avg_frame_rate'))
                        or abs(float(v['duration']) - length) > .001 or abs(float(a['duration']) - length) > .001
                        or a['sample_rate'] != '48000' or a['channels'] != 2
                        or digest(target, 'v') != video_hash or digest(target, 'a') != audio_hash):
                    raise SystemExit(f'Check tracks and timing: {target}')
                lufs, peak = loudness(target, length)
                note = ' [review mix]' if peak > -1 or not -16 <= lufs <= -12 else ''
                print(f'{target.name}  {length:g}s  {lufs} LUFS  {peak} dBTP{note}', flush=True)
                h = hashlib.sha256()
                with target.open('rb') as f:
                    for part in iter(lambda: f.read(1024 * 1024), b''):
                        h.update(part)
                hashes[target.name] = h.hexdigest()
        (dest / 'SHA256SUMS').write_text(''.join(f'{hashes[k]}  {k}\n' for k in sorted(hashes)))
        dest.rename(args.out)


if __name__ == '__main__':
    main()
