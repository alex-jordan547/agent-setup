# Rendu et contrôle

```bash
P=~/.cache/films-pub/venv/bin/python; K=~/.agents/skills/films-pub/scripts
cd <film>
$P $K/mix.py .                                   # out/mix.wav, −14 LUFS ; lire la marge voix/fond par réplique
$P $K/render.py . --res 1080                     # out/video_1080.mp4 (6 Chrome en parallèle, ~0,47 s par image et par Chrome)
rm -rf out/parts
$P $K/finish.py . --video out/video_1080.mp4 --audio out/mix.wav --no-vertical   # out/final/*_1080p60.mp4 + contrôles
# 9:16
FILM_H=3413 $P $K/render.py ../<film>-916 --res 916
$P $K/finish.py ../<film>-916 --video ../<film>-916/out/video_916.mp4 --audio out/mix.wav --no-vertical
```

## Ce que `finish.py` vérifie (un film qui échoue n'est pas montré)

- Images fixes ≤ 40 % (cible), aucun arrêt > 0,6 s avant la carte du logo, mouvement médian ≥ 2,5.
- Nombre d'images, taille < 1 Go, H.264 niveau ≤ 5.2, décodage matériel macOS, loudness.
- `holds.py <vidéo> 0.6 <bpm>` liste les arrêts avec leur temps : corriger le plan (push, pan, coupe) et re-rendre.

## Pièges vus

- `finish.py` nomme `_4k60.mp4` un master vertical 1080×1920 et en fait une copie 16:9 écrasée `_1080p60.mp4` :
  en 9:16, livrer le `_4k60.mp4` (`livrer.sh` le fait).
- Ne pas modifier les fichiers du film pendant un rendu (les Chrome lisent spec.js et les images en continu).
- Les 6 Chrome peuvent se fermer ensemble : relancer, rien d'autre.
- Essayer sur un extrait : `render.py . --from F --to F` puis `holds.py`.
- 4K : 3 Chrome au plus (11 Go chacun) ; `render.py` règle le nombre sur la mémoire.
- Durée : ~20 min par langue pour un film de 2 min 40 en 9:16 avec finish.py ; ~4 min pour 40 s en 1080.
- `snap.py <film> <dossier> <colonnes> t1 t2 …` : planche de plans pour relire un brouillon (temps en secondes).
- Regarder en images le début et la fin de chaque extrait (tête baissée, demi-phrase avant le mot choisi).
- Les mesures de dynamisme concernent les plans d'interface aussi : un écran parqué fait échouer le contrôle.

## Vertical TikTok en HyperFrames (série PeerBeta, 12/2026)

- Tout texte à lire tient dans les bandes que `npx hyperframes check` contrôle : y 240-840 sur x 120-960, puis
  y 840-1260 sur x 120-780 (le reste est couvert par l'interface de TikTok).
- Volume : une musique Pixabay sort vers -10 LUFS et Kokoro vers -20 : musique à ~0,065, puis loudnorm en deux passes à
  -14 LUFS, crête vraie -2 dB (-3 si le rendu dépasse -1 dB), vérifié avec `ebur128=peak=true`.
- Captures de pages publiques : contexte de navigateur isolé, déconnecté. Les pages d'aide Google demandent un user-agent
  de bureau en 360×640 ×3, sinon Google sert la mise en page mobile à marges de 24 px. Le `clip` de
  `Page.captureScreenshot` est en coordonnées du document (ajouter `scrollY`).
