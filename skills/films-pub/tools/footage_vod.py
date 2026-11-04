"""footage_vod.py <film> <clips dir> <spec.json> [--fps 60]
Séquences JPEG tirées de clips de jeu (buts coupés par Vodmora, 1920x1080 60 i/s) pour les blocs Footage, Breakdown,
Buried : <film>/art/foot/<nom>/f%04d.jpg et manifest.json ({nom: {n, t0}} ; step = 1/fps).

spec.json : {nom: [clip, début s, fin s]}  (clip = nom du fichier sans .mp4 dans <clips dir>, ex. "13")
Lire d'abord les instants sur une planche (sheet.py <clip> planche.jpg 5) : passe, ligne, frappe, ballon au fond.
Le minutage de l'analyse peut être décalé de plusieurs secondes (penalty) : se fier aux images, pas au chiffre.
Noter les instants lus en tête du spec.js du film (exemple : examples/par-cible-vodmora/footage2.py)."""
import argparse, json, os, shutil, subprocess
ap = argparse.ArgumentParser(); ap.add_argument('film'); ap.add_argument('clips'); ap.add_argument('spec'); ap.add_argument('--fps', type=int, default=60)
a = ap.parse_args()
out = f'{a.film}/art/foot'; os.makedirs(out, exist_ok=True)
man = json.load(open(f'{out}/manifest.json')) if os.path.exists(f'{out}/manifest.json') else {}
for name, (clip, t0, t1) in json.load(open(a.spec)).items():
    d = f'{out}/{name}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', f'{a.clips}/{clip}.mp4',
                    '-vf', f'fps={a.fps}', '-q:v', '3', '-start_number', '0', f'{d}/f%04d.jpg'], check=True)
    man[name] = {'n': len(os.listdir(d)), 't0': t0, **({} if a.fps == 60 else {'step': 1 / a.fps})}
json.dump(man, open(f'{out}/manifest.json', 'w'), indent=1)
print(json.dumps({k: v['n'] for k, v in man.items()}))
