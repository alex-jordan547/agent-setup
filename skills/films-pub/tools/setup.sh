#!/bin/zsh
# setup.sh : prépare tout ce que les films demandent, hors de /tmp (qui se vide au redémarrage).
#   ~/.cache/films-pub/venv : Python 3.12 avec numpy, opencv, pillow, soundfile (scripts du moteur, finish.py)
#                             et kokoro-onnx 0.6.1 + onnx + onnxruntime (voix anglaise, tools/vo_en.py)
#   ~/.cache/films-pub/node : Playwright (rendu image par image dans Chrome), lié dans chaque dossier de film
# Vérifie aussi ffmpeg, ffprobe, node, espeak-ng, le modèle Kokoro et les clés Gemini / ElevenLabs.
# Sans danger à relancer : ne refait que ce qui manque.
set -e
C=~/.cache/films-pub; mkdir -p $C
ok() { print -P "%F{green}ok%f  $1"; }; ko() { print -P "%F{red}manque%f  $1"; }

if [[ ! -x $C/venv/bin/python ]]; then uv venv -q --python 3.12 $C/venv; fi
uv pip install -q --python $C/venv/bin/python numpy opencv-python-headless pillow soundfile 'kokoro-onnx==0.6.1' onnx onnxruntime
ok "venv $C/venv ($($C/venv/bin/python -c 'import sys;print(sys.version.split()[0])'))"

if [[ ! -d $C/node/node_modules/playwright ]]; then
  mkdir -p $C/node && (cd $C/node && npm init -y >/dev/null && npm install -s playwright >/dev/null)
fi
ok "playwright $C/node/node_modules"
if [[ -d "/Applications/Google Chrome.app" ]] || command -v google-chrome >/dev/null; then ok "Google Chrome (canal utilisé par le rendu)"
else (cd $C/node && npx playwright install chromium >/dev/null); ok "chromium de Playwright"; fi

for b in ffmpeg ffprobe node; do command -v $b >/dev/null && ok $b || ko "$b (Mac : brew install ffmpeg / node ; PC : sudo apt install ffmpeg)"; done
[[ -f /opt/homebrew/lib/libespeak-ng.dylib || -f /usr/lib/x86_64-linux-gnu/libespeak-ng.so.1 ]] && ok espeak-ng || ko "espeak-ng (Mac : brew install espeak-ng ; PC : sudo apt install espeak-ng)"
M=~/.cache/hyperframes/tts
[[ -f $M/models/kokoro-v1.0.onnx && -f $M/voices/voices-v1.0.bin ]] && ok "modèle Kokoro ($M)" || ko "modèle Kokoro : kokoro-v1.0.onnx et voices-v1.0.bin dans $M/models et $M/voices (github.com/thewh1teagle/kokoro-onnx, releases model-files-v1.0)"
for k in gemini-api-key elevenlabs-api-key; do [[ -s ~/.config/extracteur/$k ]] && ok "clé $k" || ko "clé ~/.config/extracteur/$k (voix française)"; done
