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
