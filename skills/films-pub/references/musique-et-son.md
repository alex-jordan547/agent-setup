# Musique et son

## Musiques déjà utilisées (Pixabay, licence libre, **pas enregistrées dans Content ID**)

| Fichier (`assets/music/`) | Morceau | BPM | Réglage connu (`spec.music`) | Drop |
| --- | --- | --- | --- | --- |
| `adrenaline-sport_kulakovka_138.99bpm.mp3` | « Adrenaline Sport », Kulakovka (Pixabay 620584) | 138,99 | `offset: 90.393` | morceau 99,03 s = temps 20 du film |
| `sport_sub-clair_120bpm.mp3` | « Sport », Sub_Clair | 120 | `offset: 60.458` → drop au temps 16 ; `offset: 58.458` → temps 20 | morceau 68,46 s ; mesure k à 0,458 + 2k s |
| `phonk-reel_kulakovka_114bpm.mp3` | « Phonk Reel », Kulakovka (Pixabay 614877) | 114 | `offset: 6.277` | morceau 16,80 s = temps 20 |
| `brazilian-phonk_sub-clair_130bpm.mp3` | « Brazilian Phonk », Sub_Clair (Pixabay 571897), film 5 Gauntlet | 130 | `offset: 31.807` (drop au temps 28) | morceau 44,73 s, creux de 30 à 44 s avant |
| `sport-phonk_sub-clair_130bpm.mp3` | « Sport Phonk », Sub_Clair (Pixabay 571905), aimée, gardée pour un prochain film | 130 | `offset: 3.187` (drop au temps 28) | morceau 16,11 s, intro calme avant |
| `rage-beat_kulakovka_145bpm.mp3` | « Rage Beat », Kulakovka (Pixabay 620530) | 145 | drop au temps 32 : `offset: 57.059` | morceau 70,30 s |
| `active-sport_kulakovka_160bpm.mp3` | « Active Sport », Kulakovka (Pixabay 618585) | 160 | énergie constante, pas de vrai drop ; 40,46 s au temps 36 : `offset: 26.96` | — |
| `action-trailer_kulakovka_88bpm.mp3` | « Action Trailer », Kulakovka (Pixabay 620551) | 88 | grille faible (0,53), coups toutes les ~11 s ; 30,54 s au temps 20 : `offset: 16.904` | style bande-annonce |

Les 5 dernières sont sans Content ID (vérifié page par page le 2026-11-15) ; l'utilisateur les garde pour d'autres films.
Maquettes voix + musique pour choisir : `film5-gauntlet/layout.py` (drop sur un mot) + `vo_preview.py` (fermer
l'entrée standard de ffmpeg dans une boucle `while read` : `</dev/null`).

Partir de `gain: -5.5` et placer le drop sur le geste qui résout (« paste », le clic « Farut SBC »,
« go »), avec `cues: [[k, 'riser', .9], [k, 'drop', 1]]`. Par défaut, laisser la musique accompagner
la révélation du logo. Sans option de fin, le mixeur termine en fondu. Réserver `stopBeat` à une
coupure franche choisie, par exemple pour reproduire un montage validé.

Nouvelle musique : Pixabay, vérifier sur la page du morceau l'absence du bouclier « Content ID Registered » (sinon
YouTube et Instagram réclament la vidéo). Électro propre ou phonk, 110 à 140 BPM. Mesurer le tempo et le drop :
`python scripts/beat_grid.py audio/music.mp3 --bpm <bpm> --window 40`. Lyria (Gemini) : 3 et 3.5 refusés sur la clé
gratuite, le lit RealTime a été jugé « merdique » : ne pas y revenir sans le lui demander.

## Signature Farut

Pour les nouveaux tutos Farut avec musique, reprendre le motif des essais Today et Price Alerts.
Deux notes montent d’une quarte, à un demi-temps d’intervalle. La percussion s’efface puis la seconde
note résonne avec une basse douce. Donner à chaque autre marque sa propre conclusion.

1. Sur la dernière phrase, faire apparaître la marque pendant que le résultat reste lisible.
   Réserver environ une seconde après le dernier mot pour les notes. Ne pas ajouter de carton silencieux.
2. Dans `spec.music` ou l’objet `music` du JSON local, retirer `stopBeat` et régler `farutSignatureHz`
   sur la fréquence de la **note d’arrivée** adaptée au dernier accord. Les essais utilisent 392 Hz
   (ré–sol) et 659,25 Hz (si–mi). Vérifier l’accord à l’oreille sur la portion réellement utilisée.
   Le générateur Farut propose 392 Hz, à réaccorder après un changement de musique ou de durée.
3. `scripts/mix.py` synthétise les notes sur la piste musicale et affiche leurs instants. La première
   tombe sur un temps à environ une seconde de la fin. Vérifier que la voix est terminée
   et caler le geste final sur ces repères. Fournir de la musique jusqu’à la fin du film. Le mixeur
   désactive par défaut `logo_hit` pour ce motif. Écarter aussi les impacts déjà intégrés aux pistes.
4. `--no-music` enlève le motif et sa résonance. Conserver les sons du geste et la voix demandée.
   Pour une composition qui contient déjà sa signature, omettre `farutSignatureHz`. Pour un ancien
   projet, exporter la chronologie et employer le mixeur actuel. Les copies locales de `mix-offline.py`
   peuvent encore couper la musique au logo et ignorer la signature.

Exemple pour le moteur web ou la valeur de `music` dans le JSON d’un film Farut avec une piste calée à zéro.

```json
{"file": "audio/music.mp3", "offset": 0, "gain": -5.5, "farutSignatureHz": 392}
```

Pour juger une fin sèche, comparer les dernières secondes à volume égal, avec la même voix.
Écouter le dernier mot, la décroissance et le redémarrage. Vérifier le [MP4 encodé](rendu-et-controle.md#relire-la-boucle).

## Film long : la musique taillée à la mesure

`examples/explicatif/bed4.py` recompose « Sport » mesure par mesure jusqu'à la durée voulue (fondus de 20 ms aux
sauts), étouffe la musique (passe-bas 420 Hz) pendant chaque problème et l'ouvre d'un coup sur la solution, d'après
`audio/bed.json` écrit par la mise en page. `spec.music.file` pointe alors sur `audio/music.wav`, `offset: 0`.

## Kit de sons (`assets/sfx/`, copié par `nouveau_film.sh`)

Produit avec **earshot** (github.com/Leonxlnx/earshot, MIT ; clone local `~/Documents/Developer/earshot`, binaire
`~/Documents/Developer/earshot/.venv/bin/earshot`, skill `earshot` dans son dossier `skills/`). Banque de 252 sons faits
en code, rendus par identifiant en quelques secondes, sans réseau :

```bash
earshot sfx list --kind whoosh                                     # identifiants, durées, instants de crête
earshot sfx render whoosh_fast/crisp -o audio/sfx/whoosh_3.wav --dur 0.8 --apex 0.32   # visé sur un mouvement
earshot sfx check audio/sfx/whoosh_3.wav                           # clics, queues coupées, saturation
earshot kit init --preset launch -o audio/kit.json                 # calm | crisp | minimal | launch
earshot kit render audio/kit.json --out audio/kit                  # prises + mesures (attaque, crête, fin)
earshot timeline out/final/<film>.mp4                              # écouter le rendu : événements, synchro, loudness
```
Un nouveau son garde le nom d'un rôle du kit (`whoosh_3.wav`, `impact_3.wav`…) : `mix.py` fait tourner les variantes.
Avant de dire qu'un son « va bien », le mesurer avec earshot (je n'entends pas).


25 sons : whoosh, whoosh_big, slash, impact, impact_big, hit, drop, riser, logo_hit, key, tick, tick_run, thock, pop,
ding, sparkle, suck, glitch, power_down. Les blocs posent leurs propres repères ; `spec.sounds` règle le niveau par nom.
**`hit: null` dans toute la série** : l'utilisateur trouvait ce son gênant (« comme des coups de katana » sur les mots
qui apparaissent vite). `slash` n'est pas en cause.

## Niveaux et livraison

- `mix.py` vise −14 LUFS en deux passes ; une version sans musique se fait au gain du mix complet
  (`mix.py . --no-music --gain <gain affiché> --out out/mix_nomusic.wav`, sans `--out` elle écrase `out/mix.wav`).
  Plus livrée par défaut depuis le 2026-11-03.
- Limiteur de crête vraie à 192 kHz (à 48 kHz une forte remontée sortait à +0,2 dBTP).
- Mesurer chaque extrait de jeu (ebur128) pour garder les volumes égaux d'un film à l'autre.

## Mixage sur une chronologie locale

Sur le moteur web, régler `spec.music` sur le tempo mesuré. Avec une composition originale, décommenter
par exemple `music: { file: 'audio/original.wav', offset: 0, gain: -5.5 },` une fois la piste créée.
Le modèle de démarrage a 42 temps à 168 BPM. Adapter ensemble son tempo, ses scènes et la durée de la musique.

Pour un montage par code hors du moteur web, exporter un JSON au lieu d’ouvrir le navigateur.
Le champ `dur` est en secondes, comme les débuts de prises. Les chemins sont relatifs au dossier du film.
Fournir musique et effets isolés, prêts à partir de zéro, et les WAV des prises dans `audio/vo/`.
Pour une pause réservée aux effets, placer le silence dans la musique et ne pas y caler de réplique.

```json
{
  "bpm": 120, "dur": 30,
  "music": {"file": "audio/music.wav", "gain": -2.5},
  "effects": "audio/effects.wav", "effectsGain": -3,
  "vo": {"lines": [["intro", 0.25], ["demo", 3.05]], "over": 10, "duckMusic": 8, "duckSfx": 7}
}
```

```bash
"$P" "$S/scripts/mix.py" "$film" --timeline "$film/son.json" --out "$film/out/vo-music.wav"
"$P" "$S/scripts/mix.py" "$film" --timeline "$film/son.json" --no-music --out "$film/out/vo-sfx.wav"
```

Pour la musique et les effets sans voix, utiliser `--no-voice`. Pour les effets seuls, combiner les deux options.
Donner à chaque variante son propre `--out`. Si aucune musique n’existe, omettre `music` du JSON. Écouter les marges
les plus faibles et corriger à la source l’effet qui masque une syllabe. Le mixeur signale une voix muette ou coupée.
