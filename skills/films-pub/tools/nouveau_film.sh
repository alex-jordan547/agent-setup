#!/bin/zsh
# nouveau_film.sh <dossier> <marque> [musique|-]  (- for an original score)
set -e
S=${0:A:h:h}; D=$1; B=$2; M=${3:-sport}
[[ -n $D && ( $B == vodmora || $B == farut || $B == spotxi || $B == peerbeta ) ]] || {
  echo "usage: nouveau_film.sh <dossier> <vodmora|farut|spotxi|peerbeta> [sport|phonk|…|-]"; exit 1
}
[[ -e $D/spec.js || -e $D/logo.svg ]] && { echo "Film existant dans $D, choisir un dossier neuf"; exit 1; }
logo=${FILM_LOGO:-$S/brands/$B/logo.svg}
if [[ $B == peerbeta && -z $FILM_LOGO ]]; then
  for root in ~/Developer ~/Documents/Developer; do
    for candidate in "$root/peerbeta/apps/android/store/assets/peerbeta-logo-horizontal-color-on-dark.svg" "$root/peerbeta-films/build/launch-en/logo.svg"; do
      if [[ -s $candidate ]]; then logo=$candidate; break 2; fi
    done
  done
fi
[[ -s $logo ]] || { echo "Logo $B introuvable. Indiquer FILM_LOGO=/chemin/logo.svg"; exit 1; }
sounds=($S/assets/sfx/*.wav(N))
(( $#sounds )) || { echo "Effets absents de $S/assets/sfx"; exit 1; }
if [[ $M != - ]]; then
  m=($S/assets/music/${M}_*.mp3(N) $S/assets/music/${M}*.mp3(N) $S/assets/music/*${M}*.mp3(N))
  (( $#m )) || { echo "Musique introuvable ($M). Voir assets/README.md ou utiliser - pour une composition originale."; exit 1; }
fi
[[ -d ~/.cache/films-pub/node/node_modules ]] || zsh $S/tools/setup.sh
mkdir -p $D/{audio/sfx,audio/vo,art/foot,fonts,out}
cp $S/engine/{core.js,compositor.js,main.js,blocks.js,index.html,captions.js,package.json} $D/
cp $S/engine/fonts/* $D/fonts/
cp $logo $D/logo.svg
cp $sounds $D/audio/sfx/
if [[ $M != - ]]; then cp $m[1] $D/audio/music.mp3; fi
ln -sfn ~/.cache/films-pub/node/node_modules $D/node_modules
case $B in
  farut)    brand=Farut;    accent=E8C062; hot=F4C968 ;;
  vodmora)  brand=Vodmora;  accent=FF5187; hot=FF588E ;;
  spotxi)   brand=SpotXI;   accent=FF5B37; hot=F2F0E8 ;;
  peerbeta) brand=Peerbeta; accent=FF7E36; hot=FF8740 ;;
esac
music='s|// music:|music:|'
if [[ $M == - ]]; then music='s|audio/music.mp3|audio/original.wav|'; fi
if [[ $B == farut ]]; then music+='; s|offset: 0,|offset: 0, farutSignatureHz: 392,|'; fi
sed -e "s/Product/$brand/g" -e "s/PRODUCT/${(U)brand}/g" \
    -e "s/3D7BFF/$accent/g" -e "s/1F5BFF/$hot/g" -e "$music" $S/examples/starter/spec.js > $D/spec.js
echo "Film prêt dans $D ($B). Adapter spec.js, le tempo et la palette avant le rendu."
if [[ $B == farut ]]; then echo "Accorder farutSignatureHz à la dernière mesure et finir la voix avant les deux notes."; fi
