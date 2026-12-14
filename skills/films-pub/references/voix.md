# Voix off

Les répliques s'écrivent dans `audio/vo/lines.json` : `[[id, texte, début s], ...]` (début = où la prise commence dans
le film ; le 4e champ optionnel `tempo` accélère une réplique française). `words.json` donne le début de chaque mot dit,
`tools/vo_js.py <film> <bpm>` en tire `vo.js` (`VO_LINES` pour le mixage, `VO_CAPTIONS` : chaque mot sous-titré sur le
temps où il est dit).

## Anglais : Kokoro am_michael (gratuit, usage commercial permis)

```bash
~/.cache/films-pub/venv/bin/python tools/vo_en.py <film>/audio/vo     # VO_SPEED=1.05 pour accélérer
```
- Débuts de mots exacts tirés du modèle (copie ONNX qui sort `/encoder/Gather_output_0`) : pas de transcription
  (whisper se trompait jusqu'à 1 s). Synthèse déterministe : une réplique inchangée redonne le même fichier au bit près.
- Prononciations corrigées par phonèmes dans `FIXES` : « analyses » (nom, pas verbe), « vodmora.com » avec « dot »,
  « FUT » dit « foot ». Ajouter une entrée quand un mot sonne faux (écouter chaque prise).
- ElevenLabs gratuit = **pas d'usage commercial** : ne pas l'utiliser pour une voix publique sans passer en Starter.

## Français : Gemini Charon et Orus en alternance (choix de l'utilisateur, 2026-11-01)

```bash
python3 tools/vo_fr.py <film>-fr/audio/vo [--redo Charon,Orus]     # VO_FR_MODEL=gemini-3.8-flash-tts en secours
```
- Une réplique sur deux : impaires Charon, paires Orus. Kokoro n'a qu'une voix française (femme, Siwis).
- Clé Gemini gratuite = **10 requêtes par jour et par modèle TTS**, remises à zéro à 9 h (Paris) : chaque voix lit
  toutes ses répliques en UNE requête, la prise est gardée tant que ses répliques ne changent pas (`takes.json`).
- Alignement des mots : ElevenLabs `/v1/forced-alignment` sur le texte exact.
- **Jamais de consigne de style dans le texte** : Gemini la lit à voix haute.
- Retirer un mot sans nouvelle prise : `cuts.json` `{ "v07": ["vraiment"] }`.
- « vodmora.com » est dit « vodmora point com » et affiché en un mot.

## Sous-titres différents de la parole

`audio/vo/map.json` : `{ "v01": [0, 1, 2, null, 3] }` (mot écrit → indice du mot dit, null = collé au précédent) ou
`{ "v08": { "text": "1 260 POINTS", "map": [0, 1] } }` pour écrire des chiffres là où la voix dit des mots.
`captions.js` `chunk(VO_CAPTIONS, max)` coupe les longues phrases en lignes courtes (film explicatif, 9:16).

## Maquette à faire écouter avant le montage

Utiliser `0` pour `stopBeat` afin de terminer la maquette en fondu. Pour juger la [signature Farut](musique-et-son.md#signature-farut),
écouter le mix réel de `scripts/mix.py` avec la dernière phrase et le début suivant.

```bash
~/.cache/films-pub/venv/bin/python tools/vo_preview.py <film> revue/voix-off-maquette.m4a <bpm> <offset> <stopBeat> <beats>
```

## Mixage de la voix (`spec.vo`)

`over` : dB de voix au-dessus de la musique abaissée (9 à 11) ; `duckMusic` (7 à 8 dB) et `duckSfx` (3 à 7 dB) :
musique et effets baissent sous la voix. `mix.py` affiche la marge voix/fond de chaque réplique : la relire.

## Minutage piloté par la voix (film long)

Pour un film long, ne pas placer les répliques à la main : un script de mise en page (`examples/explicatif/layout4.py`)
pose chaque chapitre sur une mesure et chaque solution sur un temps à partir des durées réelles des prises, écrit
`lines.json`/`words.json` (débuts), `timeline.js` (repères et temps de chaque mot) et `audio/bed.json`. Le spec lit
`timeline.js` et `lang.js` ([réplique, indice du mot, décalage] de chaque mot claqué) : la même spec sert l'anglais et le
français. Ordre après une retouche : `layout4.py` → `vo_js.py` → `bed4.py` → `mix.py` → rendu.
Une mise en page maison doit écrire les débuts **aussi dans `words.json`** (champ `start` de chaque réplique) :
`vo_js.py` les lit là, pas dans `lines.json` ; sinon voix et sous-titres partent tous à 0 s (la maquette, elle, lit
`lines.json` et paraît juste). `chunk(VO_CAPTIONS, max)` : `max` est un nombre de caractères (44 à 60), pas de mots.

## Vérifier la prononciation à l'oreille de Whisper (série TikTok PeerBeta, 12/2026)

Kokoro avale ou déforme des noms et des groupes courts sans que le texte le montre. Faire écouter chaque réplique à
Whisper medium (transcriber d'OpenMontage) sur un extrait de 4 s en mono 16 kHz : ce que Whisper comprend, un
spectateur le comprend. Une passe sur le fichier entier laisse tomber la réplique qui finit juste avant 30 s (fin de
fenêtre) : pour la fin d'un film, repartir d'un point plus tardif.
- Corrections déjà dans `FIXES` (`tools/vo_en.py`) : « Peerbeta » avec une coupure après « peer » (sinon « Pure Beta »),
  aussi dans « peerbeta.com » ; « closed test » avec un d doublé (sinon « close test » : 8 variantes essayées, seule
  celle-ci passe) ; « Link in bio » avec « in » accentué (sinon « Lincoln Bio ») ; « POV » épelé.
- Vitesse par réplique : 4e champ de `lines.json` (`["v5", "…", 7.3, 0.95]`). À 1,0, « Peerbeta » donnait « Pierre Beta ».
- Pas d'impact sonore juste sous un nom de marque ou la dernière réplique : un coup de logo de 2,6 s faisait entendre
  « Lincoln Bio » ; coupé à 0,3 s au volume 0,35, la phrase revient.
- Modèle de film vertical faceless (voix + vraies pages + sous-titres mot à mot) en HyperFrames :
  `peerbeta-films/build/tiktok01-more-testing-en` (`~/Developer/peerbeta-films` sur le PC).

## Choisir une voix et reprendre une seule réplique

```bash
VO_VOICE=af_heart "$P" "$S/tools/vo_en.py" "$film/audio/vo"
# Après modification de la ligne fin dans lines.json
VO_VOICE=af_heart "$P" "$S/tools/vo_en.py" "$film/audio/vo" --only fin
"$P" "$S/tools/vo_js.py" "$film" 120
```

La voix américaine par défaut est `am_michael`. `af_heart` a été retenue pour SpotXI. Conserver le même
timbre sur la série, sauf consigne différente. Écrire « Spot eleven » pour la marque, « slash Spot X I »
pour la commande, « S B C » pour le sigle. Garder les graphies visuelles exactes avec `map.json`.
La prononciation courte de Farut est intégrée. Réécouter les noms sur les fichiers encodés.

- `--only` réutilise les prises existantes, relit les débuts de toutes les lignes et conserve leur ordre.
  Garder les paramètres de voix et de vitesse, en particulier sur les anciens fichiers sans métadonnées.
  Regénérer les sous-titres, écouter les raccords et vérifier les chevauchements après un changement de durée.
- Si une devise en trois groupes sonne avalée, enregistrer les groupes séparément. Égaliser leur niveau,
  placer les respirations, puis vérifier ensemble les huit dernières secondes avec la musique et le logo.
  La correction doit se retrouver aussi dans les copies destinées aux réseaux et les archives.
- Pour une voix ajoutée après montage, repérer la première syllabe audible et le dernier son utile de chaque
  prise. Aligner le mot d’action sur l’image, anticiper de quelques images si l’impact masque la consonne.
  Laisser les passages réservés aux bruitages libres. Une indication de jeu ne doit jamais être synthétisée.
