#!/bin/zsh
# pub_meta.sh <vidéo livrée> <sortie.mp4> : copie légère d'un film pour une pub Meta (Facebook, Instagram).
# H.264 CRF 20, débit plafonné à 9 Mb/s, AAC 192k, faststart : passe l'envoi par l'API sans perte visible.
# Faire aussi la vignette : ffmpeg -ss <s> -i <sortie.mp4> -frames:v 1 <sortie.jpg> (un plan lisible, pas le noir du début).
set -e
ffmpeg -nostdin -loglevel error -y -i "$1" -c:v libx264 -preset medium -crf 20 -maxrate 9M -bufsize 18M -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "$2"
ls -l "$2" | awk '{print $5, $9}'
