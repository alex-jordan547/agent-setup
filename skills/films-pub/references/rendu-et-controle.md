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

## Relire la boucle

Sur le MP4 encodé d’un Short, regarder deux lectures d’affilée à taille téléphone. Commencer en muet,
puis écouter les huit dernières secondes et le retour au début en mono à vitesse normale.

- **Début.** Peut-on nommer le problème dès l’image initiale et le bénéfice après quelques secondes ?
- **Milieu.** Peut-on refaire le geste et distinguer un réglage, une simulation et un résultat observé ?
- **Fin.** La dernière phrase répond-elle à la première ? Le logo arrive-t-il sans cacher la preuve ?
  Si l’objectif est l’abonnement, la prochaine astuce annoncée justifie-t-elle de revenir ?
- **Raccord.** Le dernier mot reste entier. Les notes se résorbent avant la reprise. Vérifier que le
  regard retrouve le même objet sans saut involontaire, doublon de syllabe ou écran mort.

Si un point échoue, corriger la réplique, le plan ou le mix concerné et rejouer le raccord. Pour une
fin sèche, distinguer la phrase qui finit en dépannage, la coupure de musique et un éventuel gel
du lecteur. Sur Today et Price Alerts, l’ancien montage laissait environ 1,4 s de silence après l’impact.
`tools/versions.py` signale un silence terminal de 0,6 s ou plus sous −43 dB après encodage AAC.
Pour tout autre export, contrôler le fichier livré avec la même mesure.

```bash
ffmpeg -hide_banner -nostats -i "$mp4" -vn -af 'silencedetect=n=-43dB:d=0.6' -f null -
```

Un silence intérieur ou une pause voulue peut servir le récit. Si le logo reste seul par accident,
raccourcir la tenue ou reprendre la [fin musicale](musique-et-son.md#signature-farut). Vérifier chaque
variante, y compris celle sans musique. En cas d’écart sur le réseau, comparer la lecture publique
au master avant de juger la fin ou les résultats.

## Vérifier les fichiers effectivement livrés

Pour tout moteur, contrôler dimensions, orientation, cadence, durée image et son, première et dernière image
et décodage intégral. Pour un lancement de 30 s à 60 i/s, attendre 1 800 images dans chacun des deux cadres.
Viser environ −14 LUFS intégrés et au plus −1 dBTP après AAC pour les versions parlées. Relire les crêtes
avec `ffmpeg -i film.mp4 -af ebur128=peak=true -f null -`. Écouter aussi sur un haut-parleur mono.
Une piste d’effets seule peut être plus calme. Ne pas densifier les silences intentionnels pour atteindre une cible.

- Examiner les entrées, contacts, transitions et sorties de plans. Relire noms, montants, données privées et
  sous-titres sur l’image finale. Contrôler en mode muet puis avec le son. Examiner les arrêts signalés par
  les outils de mouvement. Respecter les temps de lecture et la signature au lieu de créer une agitation artificielle.
- Une empreinte identique du flux vidéo confirme une retouche purement audio. Pour une compression de transport,
  comparer la même chronologie avec `ffmpeg -i original.mp4 -i copie.mp4 -lavfi ssim -an -f null -`
  si les dimensions sont identiques. Relire les textes fins et les passages complexes. Comparer les pistes qui
  devaient rester identiques avec `ffmpeg -v error -i film.mp4 -map 0:a:0 -c copy -f hash -hash sha256 -`.
- Les versions avec et sans musique doivent différer à l’écoute. Croiser vertical et horizontal à son identique.
  Les contrôles de [versions.py](../tools/versions.py) complètent la relecture.
