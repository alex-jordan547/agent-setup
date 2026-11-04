# Méthode : du sujet au film validé

## Ce que l'utilisateur attend (appris sur 9 films, 30/10 au 3/11/2026)

- **Problème → solution.** Chaque film part du problème d'un public précis, puis montre comment le produit le résout.
  Montée de la musique = le problème ; drop = la solution ; puis la preuve chiffrée et l'appel (site, gratuit).
  Un film qui mélange deux publics dilue le message en 40 s : **un film par public**.
- **Montrer le vrai produit et le vrai jeu.** Le premier film Vodmora vendait des clips de buts sans jamais montrer un
  but : refusé (« il manque un truc, pas trop cohérent, on s'est focus sur les cinématiques »). Toujours de vraies images :
  vrais buts de vraies VOD, vraie Web App filmée, vraies captures du site en prod.
- **Une voix off porte l'histoire.** Les mots à l'écran sont les mots dits, posés sur le temps où ils sont dits.
- **Cohérence des chiffres.** Pas « YOU SCORED » puis 32 buts dont 11 encaissés ; pas « 4 h » puis « 2 h → 33 s » sans lien.
  Relire le script comme un spectateur qui vérifie chaque phrase.
- **Expliquer, pas seulement montrer** (coachs) : « pourquoi chaque but est encaissé » → bloc Breakdown, raison figée
  sur l'image qui la prouve. La raison vient de l'utilisateur ou se lit sur les images ; la faire confirmer.

## Formats déjà faits (à reproduire)

| Format | Durée | Structure | Exemple |
| --- | --- | --- | --- |
| Film par public | 40 à 60 s, 70 à 100 temps | accroche (vrai but ou vrai écran) → problème en 3-4 répliques → drop sur le geste qui résout → preuve mesurée → logo + URL | `examples/par-cible-vodmora` (coachs, Breakdown), `examples/par-cible-farut` (DCE) |
| Film explicatif | 2 min 30-40 | intro (5 min → 1 h) → « STOP CLICKING » → « Farut est une extension » → 7 chapitres (carte PROBLEM 0n/07, problème en gris + musique étouffée, solution en couleur sur le temps) → « and more » → fin | `examples/explicatif` |
| Déclinaison FR | même durée | même spec, textes traduits, voix française à deux voix | `examples/par-cible-farut-fr` |
| Déclinaison 9:16 | même durée | même son, scène haute (3413 px), cadrage par plan | `examples/vertical-916` |

Publics déjà couverts : Vodmora créateurs/streamers, coachs Club Pro, coachs 1v1 (FUT Champions, Rivals) ;
Farut joueurs de DCE, achat et vente en lot, Album, film explicatif. Restent pour Vodmora : joueurs qui veulent
progresser, gardiens Club Pro (ne pas promettre « tous les arrêts » ni un montage des arrêts).

## Les portes (ne pas construire ni rendre sans l'accord de l'utilisateur, sauf s'il dit « gère tout »)

1. **Sujet et angle** : public, problème, solution, preuve (chiffres de `SPEED` côté Vodmora, mesurés sur la prise côté
   Farut). Proposer le script de la voix off en clair (FR ou EN) avec les répliques numérotées.
2. **Images** : bobine numérotée des buts (il choisit les numéros), ou liste des prises à filmer avec les gestes
   irréversibles signalés (valider une DCE, acheter, mettre en vente : son accord, ou une autorisation déjà donnée).
3. **Maquette son** : `vo_preview.py` (musique + voix placées) → il écoute avant le montage.
4. **Brouillon** : planches de plans (`snap.py`) puis rendu 1080 du 16:9. Retours → corriger → re-rendre.
5. **Validation** du 16:9 anglais, puis FR et 9:16 (il valide chaque nouveau format au moins une fois).
6. **Livraison** iCloud avec les textes de publication (voir `livraison.md`).

Quand il dit « gère tout sans ma validation », aller jusqu'aux versions complètes demandées, puis lui montrer.

## Règles de contenu

- **Vodmora** :
  - chiffres seulement depuis `SPEED` (dépôt Extracteur) ; jamais la méthode (pas de modèle, d'OCR ni de pipeline) ;
  - écarter les penalties seuls ;
  - je ne sais pas juger un beau but sur images fixes : bobine numérotée, il choisit ;
  - captures du site en prod dans la langue du film (la langue du compte prime, la remettre après) ; masquer le compteur
    d'analyses et « Unlimited (dev) ».
- **Farut** :
  - jamais à l'écran ce que liste `references/prive.md` (hors git, à lire avant tout tournage Farut) ;
  - flouter le nom du club et le pseudo pendant la prise ;
  - ne jamais dire « avec tes seuls joueurs » si la solution contient des concepts ;
  - chiffres lus sur la prise : 1 260 points, pas 1 300 ;
  - l'app Android est citée, pas filmée ;
  - mentions : « indépendant, non affilié à Electronic Arts ».
- **Pubs Meta** : rien de ce que liste `references/prive.md`, pas de nom de club ni de pseudo ; pas de promesse que le produit ne tient pas.
- **Textes animés** en anglais en majuscules, une idée par temps ; en français mêmes règles, espaces insécables
  avant « : ? ! ; » (vo_fr.py les colle déjà dans les sous-titres).

## Dossiers des films existants (à rouvrir plutôt que repartir de zéro)

- Vodmora : `~/Documents/Developer/Extracteur-Buts-Twitch/.data/films-cibles-2026-10-31/` (film1 à film3, `-fr`, `-916`,
  `goals*/`, `captures*/`, `revue/`).
- Farut : `~/farut/films/build/` (film1-dce, film2-bulk, film3-album, film4-explainer, chacun `-fr`, `-916`, `-fr-916`),
  prises dans `~/farut/films/rushes-2026-11-0x/`, textes dans `~/farut/films/livraison-2026-11-0x/`.
- Film de présentation Vodmora et films Speed vs Palmer : HyperFrames, voir `hyperframes.md`.
