# snap.py <film dir> <out dir> <cols> b0 b1 ... : serve the film, take stills at beats/seconds, build a labelled contact sheet.
import sys, os, subprocess, glob
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'); sys.path.insert(0, K)
from filmserver import serve
film, out, cols, ts = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
url, srv = serve(film)
for f in glob.glob(os.path.join(out, 't_*.png')): os.remove(f)
r = subprocess.run(['node', os.path.join(K, 'snap.mjs'), out, '1', *ts], cwd=film, env={**os.environ, 'FILM_URL': url}, capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-2000:])
ims = sorted(glob.glob(os.path.join(out, 't_*.png')))
subprocess.run(['uv', 'run', '-q', '--no-project', '--with', 'numpy', '--with', 'opencv-python-headless', 'python', '-I', os.path.join(K, 'montage.py'), os.path.join(out, 'sheet.jpg'), cols, '480', *ims], check=True)
srv.shutdown()
