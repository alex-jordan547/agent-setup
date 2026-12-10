# Numbered reel of the scored goals (11 s before to 3 s after the recorded instant), for the user to pick.
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont
TMP = tempfile.mkdtemp(); os.chdir(sys.argv[1]); SRC = sys.argv[2] if len(sys.argv) > 2 else 'clips'; OUT = sys.argv[3] if len(sys.argv) > 3 else 'bobine-buts-marques.mp4'
font = ImageFont.truetype(next(p for p in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(p)), 64)
parts = []
for f in sorted(os.listdir(SRC)):
    n = f[:2]
    png = f'{TMP}/{n}.png'
    im = Image.new('RGBA', (200, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 199, 109), 18, fill=(214, 26, 87, 235) if SRC == 'clips' else (250, 250, 250, 235)); d.text((100, 55), f'#{int(n)}', font=font, fill='white' if SRC == 'clips' else 'black', anchor='mm')
    im.save(png)
    out = f'{TMP}/p{n}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '4.5', '-t', '14', '-i', f'{SRC}/{f}', '-i', png, '-filter_complex',
        '[0:v]scale=1280:720,fps=30[v];[v][1:v]overlay=24:24', '-an', '-c:v', 'libx264', '-crf', '24', '-preset', 'veryfast', out], check=True)
    parts.append(out)
open(f'{TMP}/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt', '-c', 'copy', '-movflags', '+faststart', OUT], check=True)
