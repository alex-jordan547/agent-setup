"""footage_rush.py <film> <spec.json> [--rushes DIR ...] [--patch w,h,from_y,to_y] [--crop W,H]
Séquences JPEG tirées des prises d'écran (rec.mjs + encode.sh) pour le bloc Footage : <film>/art/foot/<nom>/f%04d.jpg
et <film>/art/foot/manifest.json ({nom: {n, step, t0, rush}}).

spec.json : {nom: [prise, début s, fin s, y0, fps (30 par défaut)]}
  prise : nom du fichier sans .mp4, cherché dans les dossiers --rushes (le premier qui l'a) ;
  y0    : haut du recadrage 16:9 dans la prise (la fenêtre filmée est souvent plus haute que 16:9).
--crop  : taille du recadrage 16:9 (défaut 2888,1624 : fenêtre Dia de 2888 px de large).
--patch : recouvre une zone par une autre de la même image avant recadrage (w,h,y source,y cible, à gauche de l'image) :
          sert à cacher une entrée de menu qui ne doit pas apparaître (references/prive.md) par un morceau vide du même menu.
          Mesures connues : fenêtre 2888x1966 -> 190,95,1450,1230 ; fenêtre 2888x1654 -> 160,100,1200,1030.
          À remesurer sur une planche (sheet.py) dès que la taille de la fenêtre change."""
import argparse, json, os, shutil, subprocess
ap = argparse.ArgumentParser(); ap.add_argument('film'); ap.add_argument('spec')
ap.add_argument('--rushes', nargs='+', default=['.']); ap.add_argument('--patch'); ap.add_argument('--crop', default='2888,1624')
a = ap.parse_args()
spec = json.load(open(a.spec)); cw, ch = a.crop.split(',')
out = f'{a.film}/art/foot'; os.makedirs(out, exist_ok=True)
man = json.load(open(f'{out}/manifest.json')) if os.path.exists(f'{out}/manifest.json') else {}
for name, (rush, t0, t1, y0, *rest) in spec.items():
    fps = rest[0] if rest else 30
    src = next((os.path.join(os.path.expanduser(d), f'{rush}.mp4') for d in a.rushes if os.path.exists(os.path.join(os.path.expanduser(d), f'{rush}.mp4'))), None)
    if not src: raise SystemExit(f'prise introuvable : {rush}.mp4 dans {a.rushes}')
    if a.patch:
        pw, ph, py, ty = a.patch.split(',')
        vf = f'[0:v]split[a][b];[b]crop={pw}:{ph}:0:{py}[p];[a][p]overlay=0:{ty},crop={cw}:{ch}:0:{y0},fps={fps}'
    else:
        vf = f'[0:v]crop={cw}:{ch}:0:{y0},fps={fps}'
    d = f'{out}/{name}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-t', f'{t1 - t0:.3f}', '-i', src, '-filter_complex', vf,
                    '-q:v', '3', '-start_number', '0', f'{d}/f%04d.jpg'], check=True)
    man[name] = {'n': len(os.listdir(d)), 'step': 1 / fps, 't0': t0, 'rush': rush}
json.dump(man, open(f'{out}/manifest.json', 'w'), indent=1)
print(json.dumps({k: v['n'] for k, v in man.items()}))
