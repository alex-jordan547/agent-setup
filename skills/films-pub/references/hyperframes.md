# Films en scènes HTML (HyperFrames) : quand et leçons

Le moteur de ce skill (typo cinétique, une page = une fonction du temps) sert les films par public et l'explicatif.
Deux films ont été faits avec HyperFrames (skills `hyperframes`, `hyperframes-cli`, `media-use`), à reprendre pour
un film à scènes composées et à vraies interactions filmées :

- **Film de présentation Vodmora** (30-31/10, 74 s, 16:9 + 9:16 « montage pub ») :
  `~/Documents/Developer/Extracteur-Buts-Twitch/.data/motion-presentation-vodmora-2026-10-30/` (brief, style_guide,
  shotlist, voiceover, `film/`, `film916/`, `tools/`). DA Onmoon. Portes avec l'article seeco.
- **Speed vs Cole Palmer** (« match N only », 40,6 s, sans voix) : `.data/video-speed-palmer-2026-10-30/`,
  `tools/variant.py <2|3>` décline les matchs, `tools/deliver.py`.

## Leçons (chacune a coûté une reprise)

- Décliner un film validé avec un générateur paramétré plutôt qu'à la main ; vérifier par diff que l'original reste
  identique.
- Captures Playwright : enregistrer la cible de chaque clic (`clicks.json`, boîte × DPR) ; faire défiler les listes
  avant les choix ; un appui long filmé image par image (horloge de Playwright, une capture toutes les 16 ms).
- Son : le rendu HyperFrames normalise chaque mix séparément (crête vers −1,6 dBTP) : caler deux versions en mesurant le
  gain entre leurs rendus bruts ; `render --quality delivery` baisse le son de 1,1 dB : remplacer la piste par la
  bande-son (`ffmpeg -c copy`).
- Lire le moment du ballon image par image ; les sections yt-dlp démarrent sur une frontière de segment : les recaler.
- Recalculer cadrage et ancre du zoom à chaque match ; regarder le début et la fin de chaque extrait en images.
- Rythme : mesurer les changements de plan par seconde (référence des films de lancement : 0,31 à 1,42) ; le 16:9 à
  0,28 était jugé lent, le 9:16 « montage pub » à 0,84.
- Voix Kokoro : débuts de mots lus dans le modèle (`kokoro_words.py`), jamais par whisper.
