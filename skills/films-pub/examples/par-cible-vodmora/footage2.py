"""Frames of the conceded goals for film 2 (JPEG sequences at 60 fps, one per output frame).

Usage: python3 footage2.py <films-cibles dir>
Clips: goals/clips_c/NN.mp4 (20.5 s, 1920x1080 60 fps). Moments read on frame sheets (revue/f2sheets):
11: ball lost in midfield ~9.0, ball in ~15.7 | 12: keeper's clearance 8.3, duel 11.1, middle 13.5, gap 14.2, ball in ~14.85
16: foul in the box ~0.6, referee 2.2, penalty saved 13.0, rebound in ~14.85 (score 2 at 15.2) | 18: ball in ~14.9, celebration 18.9
"""
import json, os, subprocess, sys, shutil
root = sys.argv[1]; clips = f'{root}/goals/clips_c'; out = f'{root}/film2-coachs-club/art/foot'
os.makedirs(out, exist_ok=True)
def ext(name, clip, a, b, fps=60, q=3):
    d = f'{out}/{name}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', f'{clips}/{clip}.mp4', '-vf', f'fps={fps}',
                    '-q:v', str(q), '-start_number', '0', f'{d}/f%04d.jpg'], check=True)
    return {'n': len(os.listdir(d)), 't0': a}
man = {
    'c11': ext('c11', '11', 0, 20.5),
    'c12': ext('c12', '12', 6.4, 15.6),
    'c16a': ext('c16a', '16', 0, 2.9),
    'c16b': ext('c16b', '16', 11.9, 15.3),
    'c18a': ext('c18a', '18', 12.6, 15.5),
    'c18b': ext('c18b', '18', 18.7, 20.1),
}
json.dump(man, open(f'{out}/manifest.json', 'w'), indent=1)
print(json.dumps(man))
