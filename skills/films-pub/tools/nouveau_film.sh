#!/bin/zsh
# nouveau_film.sh <dossier> <vodmora|farut|spotxi> [musique] : un dossier de film prêt à écrire.
#   copie le moteur (core, compositor, main, blocks, index.html, captions, polices), le logo de la marque,
#   le kit de sons (audio/sfx), la musique choisie (audio/music.mp3), lie Playwright, crée audio/vo et art/foot.
#   musique : adrenaline (138,99 BPM), sport (120 BPM, défaut), phonk (114 BPM), sport-phonk, brazilian-phonk (130),
#   rage-beat (145), active-sport (160), action-trailer (88) : voir references/musique-et-son.md
# Ensuite : écrire spec.js (partir d'un exemple de examples/), audio/vo/lines.json, puis suivre SKILL.md.
set -e
S=${0:A:h:h}; D=$1; B=$2; M=${3:-sport}
[[ -n $D && ( $B == vodmora || $B == farut || $B == spotxi ) ]] || { echo "usage: nouveau_film.sh <dossier> <vodmora|farut|spotxi> [adrenaline|sport|phonk]"; exit 1; }
[[ -e $D/spec.js ]] && { echo "$D a déjà un spec.js : rien n'est écrasé"; exit 1; }
ls $S/assets/sfx/*.wav >/dev/null 2>&1 && ls $S/assets/music/*.mp3 >/dev/null 2>&1 || { echo "sons ou musiques absents de $S/assets (hors git) : voir $S/assets/README.md"; exit 1; }
mkdir -p $D/{audio/sfx,audio/vo,art/foot,fonts,out}
cp $S/engine/{core.js,compositor.js,main.js,blocks.js,index.html,captions.js,package.json} $D/
cp $S/engine/fonts/* $D/fonts/
cp $S/brands/$B/logo.svg $D/logo.svg
cp $S/assets/sfx/*.wav $D/audio/sfx/
# le nom exact d'abord (sport -> sport_sub-clair…, pas sport-phonk_…), puis le début du nom, puis n'importe où dedans
m=($S/assets/music/${M}_*.mp3(N) $S/assets/music/${M}*.mp3(N) $S/assets/music/*${M}*.mp3(N)); (( $#m )) || { echo "musique introuvable : $M"; exit 1; }
cp $m[1] $D/audio/music.mp3
[[ -d ~/.cache/films-pub/node/node_modules ]] || zsh $S/tools/setup.sh
ln -sfn ~/.cache/films-pub/node/node_modules $D/node_modules
cp $S/examples/starter/spec.js $D/spec.js
echo "film prêt : $D (marque $B, musique $M). Remplacer spec.js en partant de $S/examples/, aperçu : cd $D && python3 -m http.server 5671"
