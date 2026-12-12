#!/bin/zsh
# livrer.sh <film 16:9> <dossier iCloud> "<Nom>" [textes dir]
# Livre un film validé : une version AVEC SON par langue et par format (règle du 2026-11-03 : plus de « sans musique »
# ni « sans son », sauf demande explicite). Cherche <film>, variantes -fr et -es et leurs versions -916 ; prend la vidéo
# contrôlée par finish.py dans out/final (16:9 : *_1080p60.mp4 ; 9:16 : *_4k60.mp4, qui est en fait le 1080x1920,
# finish.py nommant ainsi un master vertical), la réencode une fois en H.264 20 Mb/s (VideoToolbox sur le Mac, NVENC sur
# le PC, sinon libx264 : le master pèse jusqu'à 1 Go) et y met le son du mix 16:9 de la même langue. Copie aussi les .md de [textes dir].
# Fichiers : "<Nom> 16x9 avec son.mp4", "<Nom> FR 9x16 avec son.mp4"...
# Dossier iCloud : ~/Library/Mobile Documents/com~apple~CloudDocs/Reseaux sociaux/<VODMORA|FARUT>/<série>/<n Nom>
# (sur le PC : /mnt/c/Users/admin/iCloudDrive/Reseaux sociaux/...)
set -e
src=${1:A}; D=$2; N=$3; L=$4
[[ -d $src && -n $D && -n $N ]] || { echo 'usage: livrer.sh <film 16:9> <dossier iCloud> "<Nom>" [textes dir]'; exit 1; }
mkdir -p "$D"; [[ -n $L ]] && cp "$L"/*.md "$D/"
if [[ $(uname) == Darwin ]]; then enc=(-c:v h264_videotoolbox)
elif ffmpeg -hide_banner -encoders 2>/dev/null | grep -q h264_nvenc; then enc=(-c:v h264_nvenc -preset p5 -rc vbr)
else enc=(-c:v libx264 -preset slow -bufsize 40M); fi
for lang in "" "-fr" "-es"; do
  parent=$src$lang; [[ -d $parent ]] || continue
  for fmt in 16x9 9x16; do
    if [[ $fmt == 9x16 ]]; then dir=$parent-916; want=1080,1920; pat='*_4k60.mp4'; else dir=$parent; want=1920,1080; pat='*_1080p60.mp4'; fi
    [[ -d $dir/out/final ]] || continue
    v=$(ls $dir/out/final/$~pat 2>/dev/null | head -1); [[ -n $v ]] || { echo "pas de rendu final dans $dir/out/final"; continue; }
    dims=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 $v)
    [[ $dims == $want ]] || { echo "mauvaise taille $dims : $v"; exit 1; }
    n="$N${lang:+ ${(U)lang#-}} $fmt"; tmp="$D/.$n video.mp4"
    ffmpeg -v error -y -i $v -map 0:v $enc -b:v 20M -maxrate 26M -profile:v high -an "$tmp"
    ffmpeg -v error -y -i "$tmp" -i $parent/out/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$D/$n avec son.mp4"
    rm -f "$tmp"; echo "$D/$n avec son.mp4"
  done
done
