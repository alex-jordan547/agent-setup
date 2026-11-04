# Images : vrais buts, vraie app, vrai site

## Buts d'une VOD (Vodmora)

1. Analyser la VOD en prod sur vodmora.com (compte admin), ou reprendre un job existant, puis copier ses clips
   depuis le serveur de prod (rétention 7 jours). Seulement des VOD dont on a les droits. Liste des VOD utilisables
   et emplacement des clips : `references/prive.md` (hors git).
2. Bobine numérotée : `python tools/goal_reel.py <dossier> clips bobine-buts-marques.mp4` (clips_c pour les encaissés ;
   extraits de 11 s avant à 3 s après l'instant, numéro incrusté par PIL car ffmpeg n'a pas `drawtext`). L'utilisateur
   choisit les numéros. Pas de penalty seul.
3. Lire les instants sur une planche : `python tools/sheet.py <clip>.mp4 planche.jpg 5 8 16` (5 i/s, de 8 à 16 s) :
   passe, ligne défensive, course, frappe, ballon au fond. Le minutage de l'analyse peut être décalé de plusieurs
   secondes ; les noter en tête du spec.
4. Séquences : `python tools/footage_vod.py <film> <clips> spec.json` (`{nom: [clip, début, fin]}`, 60 i/s).
5. Identifier l'action par ses repères (point de penalty, mur, drapeau de corner, étoile du joueur) ; ne pas affirmer
   un buteur ou un type d'action sans preuve.

## Tournage d'une app web dans Dia (Farut sur la Web App EA FC 27)

```zsh
T=31ED6EC7 OUT=~/farut/films/rushes-$(date +%F) source tools/rec-lib.sh   # T = préfixe de l'onglet (cdp.mjs list)
front && mask && rec_start dce1     # ... gestes (tclk 'Texte', btn 'Regex') ...
rec_stop dce1 && unmask             # -> $OUT/dce1.mp4 (30 i/s, taille de la fenêtre)
```
- L'onglet doit rester **visible** au premier plan dans Dia (en arrière-plan, le screencast n'envoie aucune image).
- Ne jamais recharger l'onglet FUT ni l'extension de l'utilisateur. Espacer les actions EA ; arrêter au premier
  ralentissement. Gestes irréversibles (valider une DCE, acheter des cartes, mettre en vente) : demander pour chaque
  tournage. Le 2026-11-02, il avait autorisé ce tournage-là seulement : valider des DCE parmi les moins chères et
  quelques achats d'Album. Jamais de mise en vente sans accord ; rien de ce que liste `references/prive.md` à l'écran. Remettre l'état du club après chaque
  prise (DCE vidée, rien laissé en vente).
- Masque CSS : `.view-navbar-clubinfo-name` (club) et `.tileContent .username` (pseudo).
- Séquences : `python tools/footage_rush.py <film> footage.json --rushes <dossiers> --patch <w,h,y,y>`
  (`{nom: [prise, début, fin, y0, fps]}` ; le patch recouvre l'entrée de menu à cacher ; mesures dans `references/prive.md`, à refaire si la fenêtre change).
- Planche horodatée d'une prise pour choisir début et fin : `sheet.py <prise> planche.jpg 2`.

## Captures du site en prod (Vodmora)

- Par Dia et `chrome-cdp` (Aside a bloqué le 1/11) : émulation 1440×900 ×2 (bureau) et 390×844 ×4 (téléphone), onglet
  au premier plan sinon la vidéo ne charge pas.
- Langue : la langue du compte prime sur `north.locale` : la changer dans Préférences, puis remettre « Français ».
- Masquer le compteur d'analyses ; titres des montages affichés dans la langue du film sans les enregistrer.
- Un export identique est servi depuis le cache, sans état « Creating… » : pour le refilmer, mettre de côté le
  rendu du montage (voir la mémoire Speed vs Palmer). Ne jamais supprimer une capture avant d'être sûr de la refaire.
- Remettre le compte comme avant (langue, format 16:9 des montages).
