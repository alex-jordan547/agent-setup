# Blocs et options ajoutés au moteur

Le moteur de base (`base-blocks.md`) a Words, Strike, Graph, Hero, Prompt, Stretch, Fly, Notes, Counters, KW, Progress,
Chain, Rewind, Logo, Picture. Nos films ont ajouté ce qui suit (tout est dans `engine/blocks.js`, commentaires en tête
de chaque bloc). Les images viennent de séquences JPEG `art/foot/<nom>/f0000.jpg` décrites par `art/foot/manifest.json`
(`{nom: {n, step?, t0}}`, `step` = 1/60 par défaut) : `tools/footage_vod.py` et `tools/footage_rush.py` les écrivent.
Un seek attend le décodage de chaque image (`window.__pend`) : chaque capture est exacte à l'image près.

## Footage : vraies images coupées sur le temps, mots claqués par-dessus

```js
[Footage, k0, k1, {
  segs: [{ at: 20, name: 'fill', from: .35, rate: 1, fx: .8, z: 1.7, f: [.8, .66], hit: 20.05, push: .3, pan: 300, gray: false, zv: 1.04, panV: 340 }],
  words: [[22.52, '2 SECONDS.'], [24.5, null]],    // [temps, texte, couleur ('accent'…), taille] ; null retire le mot
  tint: .15,                                        // assombrit pour lire le texte (.45 sur un écran chargé)
  tc: a => `FARUT SBC ${a.toFixed(1)} S`, tcY: 990, // chrono incrusté (a = secondes dans la séquence)
  push: .12, pan: 300,                              // défauts pour chaque seg (le pan alterne de sens)
  gray: true, live: '✕  PROBLEM 03', liveColor: '#FF4D4D', liveAt: [1500, 116],  // problème en gris + étiquette
  exit: 'flash', panV: 340 }]
```
- `from` = secondes dans la séquence ; `rate` < 1 ralenti, 0 arrêt sur image ; `f` = centre du zoom (0-1) ;
  `fx` = centre du recadrage vertical (9:16) ; `hit` = temps où le ballon entre (flash et son).
- Un écran d'interface immobile fait échouer `finish.py` : **chaque plan bouge** (push + pan), et les plans fixes
  (compteur, réglages) glissent ou sont lus de près (`zv` en 9:16).

## Breakdown : but encaissé rejoué, raisons figées (coachs)

```js
[Breakdown, k0, k1, { segs: [{ at, name, from, rate /* 0 = arrêt, <0 = rembobinage */, fx /* ou [a, b] : suit le jeu en 9:16 */ }],
  goal: 14.35, hit: 46,                     // seconde du but dans le clip, temps où il entre (décompte « −xx S TO THE GOAL »)
  tag: 'CONCEDED 1/4 · 52’', tagAt: 30,
  calls: [[34, 'LOST IN MIDFIELD']],        // raison claquée au centre sur l'arrêt en gris, puis rangée dans la liste à gauche
  words: [[k, text, color, size]], listAt, callAt, cdY, cdScale,
  labels: { goal: 'BUT', conceded: 'ENCAISSÉ', to: 'AVANT LE BUT' } }]   // décompte dans une autre langue
```

## Buried : le but figé rapetisse dans la VOD de 4 h d'où il vient

`{ name, sec, pos: 0-1 sur la frise, endS: durée de la VOD (s), fromS: instant du but (s), end: '4:07:40', words, tcAt, land }`

## Phone : l'écran téléphone du produit avec le clip vertical qu'il a fait (cadre 8:13)

`{ src, size: [w, h] de la capture, rect: [x, y, w, h] de la vidéo dedans, name, from, rate, x, y, h, words, wx, wy, size, mark: 'vodmora.com', hit, rot }`
En 9:16, la scène téléphone devient le clip vertical plein cadre.

## Chapter : carte « PROBLEM 03 / 07 » du film explicatif

`{ n: 3, of: 7, kicker: 'PROBLEM', title: 'POINTS SBCs.', color: '#FF4D4D' }` ; barre des 7 étapes.

## Options ajoutées aux blocs de base

- `Progress` : `second` (délai de la 2e ligne), `run` ([début, fin] du défilement), `wipe`, `camEase: 'out'`.
- `Hero` : `land` (temps d'arrivée), `bg: { name, from, rate, fx, z, push, pan, tint }` (une séquence en fond du titre 3D).
- `Picture` en 9:16 : `cutIns` = [temps, échelle, point en coordonnées du cadre] et `focus` = position de l'image en
  cover : une capture téléphone trop haute sort du cadre.

## Spec : champs utilisés par nos films

```js
export default {
  title, bpm, beats, fps: 60,
  palette: { bg, paper, accent, hot, ink },          // Vodmora : rouge-rose #d61a57 ; Farut : or #E8C062 ou orange #FF5B2E
  hud: 'FARUT  ·  SBC SOLVER', hudOut: [78, 80], camDrift: [.06, 1.2, 24], logo: 'logo.svg',
  music: { file: 'audio/music.mp3', offset, farutSignatureHz: 392, gain: -5.5 },   // Farut uniquement, accorder au morceau
  vo: { dir: 'audio/vo', lines: VO_LINES, over: 11, duckMusic: 8, duckSfx: 7 },
  captions: VO_CAPTIONS (ou chunk(VO_CAPTIONS, max) de captions.js pour des lignes courtes),
  sounds: { slash: 4, hit: null, impact: 1 },        // hit MUET dans toute la série (« coups de katana »)
  cues: [[20, 'riser', .9], [20, 'drop', 1]],
  height: 3413,                                       // film vertical (9:16), voir vertical-916
  scenes: [[Bloc, k0, k1, options], ...] }
```

## Vertical 9:16

- Dossier `<film>-916` (`tools/variante.sh <film> 916`) : tout en liens, `spec169.js` → le 16:9, `spec.js` enveloppe
  (`examples/vertical-916/spec.js`) : `height: 3413`, recadrage de chaque seg centré sur son point `f`, logo tenu 4,4 s
  au plus (finish.py exclut 4,5 s).
- Le moteur ignore le zoom des plans en vertical (1,04) sauf `zv` ; `panV` se règle par plan.
- Rendu : `FILM_H=3413 python render.py <film>-916 --res 916` → 1080x1920. Son : le `mix.wav` du 16:9.
- Prises bureau en 9:16 (film Gauntlet, `~/farut/films/build/film5-gauntlet-916/spec.js`) : sous-classe `VFootage` qui
  centre chaque plan sur un point `v: { f: [x, y], z }` dans les deux sens (crop horizontal + zoom et décalage vertical
  bornés aux bords de l'image) ; table `V[scène][seg]` dans l'enveloppe, le spec 16:9 reste intact. Version française :
  copier le même spec.js dans `<film>-fr-916` (mêmes scènes).
  Une colonne 9:16 ne montre qu'un tiers de l'écran : un plan gris ou une fenêtre presque vide « s'arrête » pour
  `holds.py` (pixels qui changent de plus de 24 niveaux, image réduite à 320×180) même avec un glissement rapide. Ce qui
  marche : `pan` par seg en objectPosition (420 px/s par défaut, 800 à 1000 sur les plans difficiles) et des coupes sur
  le temps vers une zone contrastée de l'interface (boutons blancs, panneau de droite, colonne des réglages), table
  `CUTS[scène] = [[temps, cadrage]]` qui reprend la prise en temps réel ; un trou de plus de 0,9 s entre deux mots en
  appelle une. Pas de mot blanc sur un bouton blanc : décaler `f[1]`. Tester un extrait (`render.py --from 0 --to 240
  --out …` puis `holds.py <extrait> .4 <bpm>`) avant le rendu complet.
- Film d'app (tutoriel du 6/11, `films-tuto-2026-11-06/tuto-en-916/spec.js`) : les scènes Footage reçoivent des segs
  propres au 9:16 (prises téléphone `m-*`, même minutage par mot que le 16:9) et une sous-classe de Footage à caméra
  douce (1,2 % de poussée, 0,3° de roulis) : les marges de l'app font 4 % de la largeur, au-delà de 1,06 de zoom le texte
  est coupé (`zv: 1`, `push: .005`). Un plan bureau restant se recadre sur la colonne utile (`fx`, `pan: 0`). Sous-titres
  sur l'écran de l'app : halo sombre (`.vertical .capw { text-shadow }` dans index.html).
- Film d'app refait en code (lancement SpotXI du 23/11, `SPOTXI/.data/films-2026-11/build/film5-lancement-916/spec.js`) :
  pas de Footage, l'enveloppe ne fait que surcharger `cam()` par une sous-classe (`wide(S, K, dx)`) : cartes Chapter
  réduites à 0,9 et décalées de 40 px (le titre touchait le bord droit), logo et badges des stores × 1,6. Dans `ui.js`, le
  haut du téléphone zoomé est borné sous les mots claqués (y ≥ -190) et la messagerie est centrée, jamais plus large que
  le cadre. `variante.sh` ne lie pas `ui.js`, `ui.css` ni `tools` : les lier à la main. Espagnol : `-es-916` à la main
  (mêmes liens que `-fr-916`).
  Mouvement en 9:16 (premier rendu : 63 % d'images fixes, le haut et le bas restaient noirs) : rangées de fond sur toute
  la hauteur (9 rangées, 820 px/s, `bgRows` de ui.js), zoom du téléphone plafonné à 1,25 (il part de 1,95 et couvrait le
  cadre), flottement plein (±95 px, vertical × 2,2), cartes Chapter complétées de 8 rangées au-dessus et en dessous
  (`TallChapter` de l'enveloppe), héros posé sur les mêmes rangées. Résultat : 4 à 6 % d'images fixes, aucun arrêt.
  Tester par extraits de 25 s (`render.py --from --to`, `holds.py <extrait> .5 <bpm>`) avant chaque rendu complet.
- Hero : le kicker glissait de 90 px/s sans borne et sortait par la gauche sur un plan de plus de 3 s ; glissement à 90 px/s depuis 250 px à droite, borné
  à 520 px, largeur 1200 (moteur corrigé le 23/11 ; un glissement plus lent fait échouer holds.py au début du héros).
