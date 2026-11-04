#!/bin/zsh
# variante.sh <film 16:9> <fr|916|fr-916> : un dossier frère qui partage tout le moteur et les images par liens.
#   fr      : <film>-fr     ; liens vers moteur, art, polices, logo, footage.json ; spec.js copié (textes à traduire),
#             audio/ propre (sfx et musique liés, vo/ vide pour vo_fr.py), vo.js à générer.
#   916     : <film>-916    ; tout en liens (audio, vo.js compris) et spec169.js -> ../<film>/spec.js ;
#             spec.js = enveloppe verticale (examples/vertical-916/spec.js) à ajuster. Rendu : FILM_H=3413 render.py --res 916.
#   fr-916  : <film>-fr-916 ; même chose à partir de <film>-fr (créer -fr d'abord).
set -e
S=${0:A:h:h}; src=${1:A}; kind=$2; base=${src:t}; root=${src:h}
link() { for f in "$@"; do [[ -e $from/$f ]] && ln -sfn ../${from:t}/$f $dst/$f; done; }
case $kind in
  fr)
    dst=$root/$base-fr; from=$src; mkdir -p $dst/audio/vo $dst/out
    link core.js compositor.js main.js blocks.js index.html captions.js fonts logo.svg art footage.json timeline.js package.json node_modules
    ln -sfn ../../$base/audio/sfx $dst/audio/sfx; ln -sfn ../../$base/audio/music.mp3 $dst/audio/music.mp3
    [[ -e $dst/spec.js ]] || cp $src/spec.js $dst/spec.js
    echo "$dst : traduire les textes de spec.js, écrire audio/vo/lines.json, puis vo_fr.py, vo_js.py" ;;
  916|fr-916)
    [[ $kind == fr-916 ]] && from=$root/$base-fr || from=$src
    [[ -d $from ]] || { echo "$from n'existe pas"; exit 1; }
    dst=$from-916; mkdir -p $dst/out
    link core.js compositor.js main.js blocks.js index.html captions.js fonts logo.svg art audio vo.js footage.json timeline.js lang.js package.json node_modules
    ln -sfn ../${from:t}/spec.js $dst/spec169.js
    [[ -e $dst/spec.js ]] || cp $S/examples/vertical-916/spec.js $dst/spec.js
    echo "$dst : ajuster spec.js (cadrage vertical), rendu : FILM_H=3413 python render.py $dst --res 916" ;;
  *) echo "usage: variante.sh <film> <fr|916|fr-916>"; exit 1 ;;
esac
