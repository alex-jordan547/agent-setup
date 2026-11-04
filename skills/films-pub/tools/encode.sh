#!/bin/zsh
# encode.sh <dir> <out.mp4> : frames à cadence variable -> mp4 30 i/s
d=$1; o=$2
python3 -I - "$d" <<'PY'
import json, sys, os
d=sys.argv[1]; fr=json.load(open(os.path.join(d,"frames.json")))
with open(os.path.join(d,"list.txt"),"w") as f:
    for a,b in zip(fr, fr[1:]+[None]):
        f.write(f"file '{a['f']}'\n"); f.write(f"duration {max(0.001,(b['t']-a['t']) if b else 0.5):.4f}\n")
    f.write(f"file '{fr[-1]['f']}'\n")
PY
ffmpeg -loglevel error -y -f concat -safe 0 -i "$d/list.txt" -vf "fps=30,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p" -c:v libx264 -crf 16 -preset slow "$o" && ffprobe -v error -show_entries format=duration:stream=width,height -of csv=p=0 "$o"
