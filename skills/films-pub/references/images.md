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

## Captures dans Dia sur le MacBook Pro

Réutiliser les prises réelles disponibles si elles montrent déjà la bonne version, la bonne langue et les plans demandés.
Pour toute nouvelle prise nécessitant la session connectée dans Dia, appliquer ce déroulé.

1. **Identifier la machine.** Sur le MacBook Pro de l'utilisateur, capturer localement. Depuis toute autre machine,
   y compris un autre Mac, repérer le MacBook Pro avec `t3_environment_links` et son projet avec `t3_project_list`
   sur cet environnement. Consulter `orchestrator_capabilities` avant la première délégation du fil. Lancer
   `delegate_task` en mode asynchrone avec les `target.environmentId` et `target.projectId` du MacBook Pro.
   Ne pas transférer le fil principal avec `t3_thread_handoff`.
2. **Donner une mission de capture autonome.** Préciser le produit, les plans dans l'ordre, la langue, le format,
   les détails à rendre lisibles, les gestes permis, le point d'arrêt et les chemins de retour. Demander au Mac
   de lire les consignes de confidentialité de `references/prive.md`, de masquer les identifiants avant la prise
   et de rapporter les libellés, chiffres visibles et plans manquants. Ne transmettre aucun secret de session.
3. **Récupérer les originaux.** Demander les PNG ou vidéos à résolution native dans le sous-dossier
   `Sources/Dia-captures` du film sur iCloud et une copie directe dans le dossier des rushes de la machine de départ
   si un accès SSH est déjà configuré. Préparer le montage et le son en parallèle. À réception, comparer les empreintes
   SHA-256 et inspecter les images avant de caler les zooms, les chiffres et les textes sur les prises.
4. **En cas de blocage**, signaler précisément la prise manquante et la cause (Mac indisponible, session déconnectée,
   action risquée). Continuer les parties indépendantes. Ne pas présenter un plan simulé comme une capture réelle.

## Tournage d'une app web dans Dia (Farut sur la Web App EA FC 27)

Pour Farut, inclure ces consignes dans la mission du Mac. Utiliser l'onglet FUT déjà connecté dans Dia, sans le
recharger ni modifier les réglages. Vérifier l'effet réel d'un clic avant de le filmer. Si la confirmation est
désactivée, un clic sur un prix peut acheter immédiatement. Pour une prise sans achat, s'arrêter avant ce clic.
Si possible, afficher le vrai dialogue dans la Web App avec les données de l'offre et l'action d'achat neutralisée,
puis fermer avec Annuler. Signaler cet aperçu au montage et préciser dans le film si le parcours dépend d'un réglage.

```zsh
T=31ED6EC7 OUT=~/farut/films/rushes-$(date +%F) source tools/rec-lib.sh   # T = préfixe de l'onglet (cdp.mjs list)
front && mask && rec_start dce1     # ... gestes (tclk 'Texte', btn 'Regex') ...
rec_stop dce1 && unmask             # -> $OUT/dce1.mp4 (30 i/s, taille de la fenêtre)
```
- L'onglet doit rester **visible** au premier plan dans Dia (en arrière-plan, le screencast n'envoie aucune image).
- Ne jamais recharger l'onglet FUT ni l'extension de l'utilisateur. Espacer les actions EA ; arrêter au premier
  ralentissement. Ne procéder à un geste irréversible que si l’autorisation déjà donnée couvre précisément
  ce geste et ce tournage. Sinon utiliser un plan sans engagement. Respecter les exclusions de `references/prive.md`.
  Rétablir la vue initiale sans effacer l’équipe, les choix ou les réglages de l’utilisateur.
- Masque CSS : `.view-navbar-clubinfo-name` (club) et `.tileContent .username` (pseudo).
- Séquences : `python tools/footage_rush.py <film> footage.json --rushes <dossiers> --patch <w,h,y,y>`
  (`{nom: [prise, début, fin, y0, fps]}` ; le patch recouvre l'entrée de menu à cacher ; mesures dans `references/prive.md`, à refaire si la fenêtre change).
- Planche horodatée d'une prise pour choisir début et fin : `sheet.py <prise> planche.jpg 2`.

- **Fenêtre sur un écran 1080p (densité 1)** (film Gauntlet du 15/11) : le screencast sort à la densité RÉELLE de l'écran,
  pas à celle émulée (1600×900 et non 3200×1800). Filmer par captures enchaînées : `REC_SHOTS=1 REC_W=1600 REC_H=900
  REC_DPR=2 REC_MOBILE=0 node tools/phone.mjs <onglet> <rushes> <prise.mjs>` (~25 i/s, 4 i/s quand la page calcule) ;
  `a.tap` met les captures en pause, sinon EA prend l'appui pour un appui long et l'ignore. Défilement par
  `a.scroll` (la molette fait ignorer l'appui suivant), appui sur `.tileHeader` d'une tuile EA, flèche retour
  `.ut-navigation-button-control` (l'onglet du menu ne remonte pas la pile). Entrée de menu à cacher : `visibility:hidden`
  par CSS pendant la prise (pas de patch). EA renumérote les équipes après une suppression : relire la liste avant
  chaque suppression.
- **La Web App EA refuse toute fenêtre téléphone ou portrait sur ordinateur** (« Resize Window », de 432×768 à
  1012×1800) : le 9:16 se tire des prises bureau 3200×1800 (une colonne pleine hauteur = 1012×1800 px, nette en
  1080×1920), voir `VFootage` dans blocs-ajoutes.md.

## Captures du site en prod (Vodmora)

- Par Dia et `chrome-cdp` (Aside a bloqué le 1/11) : émulation 1440×900 ×2 (bureau) et 390×844 ×4 (téléphone), onglet
  au premier plan sinon la vidéo ne charge pas.
- Langue : la langue du compte prime sur `north.locale` : la changer dans Préférences, puis remettre « Français ».
- Masquer le compteur d'analyses ; titres des montages affichés dans la langue du film sans les enregistrer.
- Un export identique est servi depuis le cache, sans état « Creating… » : pour le refilmer, mettre de côté le
  rendu du montage (voir la mémoire Speed vs Palmer). Ne jamais supprimer une capture avant d'être sûr de la refaire.
- Remettre le compte comme avant (langue, format 16:9 des montages).
- **Prises filmées (screencast) de l'app** (tutoriel du 6/11) : `rec.mjs` sort à la taille réelle de la fenêtre Dia
  (1636×948 ce jour-là), car l'émulation posée par une autre connexion ne s'applique pas à son screencast : agrandir la
  vraie fenêtre avant de filmer, et recadrer en 16:9 avec `footage_rush.py --crop <largeur>,<largeur×9/16>`.
- **App en taille téléphone pour le 9:16** : `tools/phone.mjs` tient émulation, screencast et gestes sur une même
  connexion, et les images sortent à 864×1536 (émulation 432×768, 9:16 exact). Le recadrage d'une prise bureau en 9:16
  ne garde qu'un tiers de la largeur et coupe les formulaires : refilmer l'app en téléphone (l'app mobile tient chaque
  étape sur un écran). Les clics et l'appui long passent par la souris (émulation `mobile: true`). Relâcher l'appui
  « 3 s » avant la fin (2,5 s) pour ne pas relancer d'analyse. Défilement par `setTimeout`, pas `requestAnimationFrame`
  (onglet caché = promesse jamais tenue) ; `a.guard()` avant chaque geste. `video.play()` sans geste reste bloqué : taper
  le bouton lecture du lecteur. Pages publiques : Playwright 432×768 ×2,5, refus des cookies, image fixe → mp4 de 8 s. Un onglet passé en arrière-plan coupe le
  screencast **et** le bouton « maintenir 3 s » (il tourne sur requestAnimationFrame) : `front` avant chaque geste,
  vérifier `document.visibilityState`. Masques : `.vq-notice`, `.notification-count`, `.vq-app-quota`, l'entrée
  Admin, l'historique de l'espace (anciens échecs), le résumé « sans cache » des options avancées ; les réappliquer
  après chaque navigation.
- **La progression d'une analyse montre des détails privés** (liste dans `references/prive.md`) : zoomer sur le haut du
  panneau et repeindre ces zones dans les images (couleur du panneau prise à côté), en vérifiant une image patchée.

## Preuves de tournage et cas limites

- Joindre au lot un relevé des plans (fichier, langue, résolution native, intervalle utile, libellé, chiffres,
  provenance et éventuelle limite). Noter les masques et l’état initial à rétablir. Vérifier le premier et le
  dernier plan après recadrage. Un changement de vue, une infobulle ou un indicateur survolé peut révéler un nom.
- Pour un mouvement, demander une prise continue avec un peu de marge avant et après le geste, si possible
  à 60 i/s sans barre de navigateur. Pour un prix ou un bouton, préférer un PNG natif avec une vue de contexte.
  Livrer aussi sur la machine de montage quand la synchronisation iCloud est incertaine.
- Dans la Web App, ouvrir un défi peut déclencher un calcul et « New » peut enregistrer immédiatement.
  En l’absence de packs, un panneau de règles commun ne prouve pas une ouverture. Préciser le statut de la
  prise dans le relevé et adapter la formulation. Pour les dialogues, aucun gestionnaire d’achat actif.
- Sur mobile, une reproduction est possible si l’utilisateur l’a autorisée pour ce projet ou cet écran.
  S’appuyer sur l’interface et les libellés existants, identifier l’illustration et ne jamais lui attribuer une
  opération réelle. Cette exception ne s’étend pas à la Web App connectée.
