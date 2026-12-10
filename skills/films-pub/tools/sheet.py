"""Planche horodatée d'une prise : sheet.py <video> <out.jpg> [fps=2] [start=0] [end=]"""
import sys, subprocess, tempfile, os, glob
from PIL import Image, ImageDraw, ImageFont
src, out = sys.argv[1], sys.argv[2]; fps = float(sys.argv[3]) if len(sys.argv) > 3 else 2
a = float(sys.argv[4]) if len(sys.argv) > 4 else 0; b = float(sys.argv[5]) if len(sys.argv) > 5 else None
d = tempfile.mkdtemp()
cmd = ['ffmpeg', '-v', 'error', '-ss', str(a)] + (['-to', str(b)] if b else []) + ['-i', src, '-vf', f'fps={fps},scale=480:-2', f'{d}/f%04d.jpg']
subprocess.run(cmd, check=True)
fs = sorted(glob.glob(f'{d}/f*.jpg')); ims = [Image.open(f) for f in fs]
w, h = ims[0].size; cols = 6; rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols, h * rows)); font = ImageFont.truetype(next(p for p in ('/System/Library/Fonts/SFNSMono.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf') if os.path.exists(p)), 24)
for i, im in enumerate(ims):
    dr = ImageDraw.Draw(im); t = a + i / fps; dr.rectangle([0, 0, 100, 32], fill='black'); dr.text((6, 3), f'{t:.1f}', fill=(255, 220, 0), font=font)
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=80); print(out, len(ims))
