---
name: films-pub
description: "Créer ou adapter les films promotionnels de Vodmora, Farut, SpotXI et Peerbeta. Utiliser les profils de marque, le moteur vidéo, les voix, les contrôles de rendu et les livraisons horizontales et verticales."
---

# Films pub Vodmora et Farut

Méthode et outils de 9 films livrés entre le 30/10 et le 3/11/2026 (6 films par public, 1 explicatif, 2 en HyperFrames).
Un film est un `spec.js` : des blocs posés sur la grille de temps de la musique ; le moteur (`engine/`) en fait une page
web où chaque image est une fonction du temps, rendue image par image dans Chrome avec flou de mouvement, puis contrôlée
(`finish.py` refuse un film qui s'arrête). `$S` = `~/.agents/skills/films-pub` (source : `agent-setup/skills/films-pub`, dans `~/Documents/Developer/` sur le Mac et `~/Developer/` sur le PC, à
modifier là puis `scripts/sync.sh`).

**Lire avant de commencer** : `references/methode.md` (ce que l'utilisateur attend, portes, règles de contenu),
`references/prive.md` s'il existe (hors git : interdits à l'écran, VOD utilisables, emplacement des clips), puis la
référence de l'étape en cours. Le moteur de base est décrit en anglais dans `references/base-*.md`.

**Captures de la vraie app.** Pour toute démonstration de Farut dans la Web App FUT et toute autre prise nécessitant
une session connectée dans Dia, suivre [le protocole de capture](references/images.md#captures-dans-dia-sur-le-macbook-pro).
Hors du MacBook Pro, déléguer automatiquement **uniquement les captures** au MacBook Pro via T3.
Garder le fil principal, la voix, la musique, le montage, le rendu et la livraison sur la machine de départ.
Sur le MacBook Pro, filmer directement dans Dia.
Ne jamais remplacer une prise manquante par une interface reconstituée ou des données de test.

## Mise en route (une fois par machine, sans danger à relancer)

```bash
zsh $S/tools/setup.sh      # venv ~/.cache/films-pub/venv, Playwright, contrôle ffmpeg, espeak-ng, Kokoro, clés
```
Machine de montage depuis le 10/12/2026 : le PC (Ubuntu sous WSL, RTX 3090). Il lui faut `sudo apt install zsh espeak-ng`
(les outils sont en zsh) ; travailler et rendre dans `~`. Ce disque Linux est un fichier sur `V:` (`V:\WSL\Ubuntu-24.04`) :
sa vraie place libre est celle de `V:` (pas celle de `df`), à regarder avant une grosse copie ou un rendu 4K.
Whisper tourne sur la carte.
Plus rien dans `/tmp` : les anciens environnements `/tmp/films-cv` et `/tmp/motion-vodmora-work/kvenv` sont remplacés.

## Déroulé

| # | Étape | Outils | Référence |
| --- | --- | --- | --- |
| 0 | Sujet : public, problème, solution, preuve, format (par public ~45 s ou explicatif ~2 min 30) | | methode.md |
| 1 | Script de la voix off, répliques numérotées → **accord** | | methode.md, voix.md |
| 2 | Bobine numérotée des buts → **il choisit** ou prises de l'app dans Dia sur le MacBook Pro (gestes irréversibles avec accord) | `goal_reel.py`, `sheet.py`, `rec-lib.sh` | images.md |
| 3 | Dossier du film | `tools/nouveau_film.sh <dossier> <vodmora\|farut> [adrenaline\|sport\|phonk]` | musique-et-son.md |
| 4 | Séquences d'images | `footage_vod.py` (buts) ou `footage_rush.py` (prises, entrée de menu masquée) | images.md |
| 5 | Voix et sous-titres | `vo_en.py` (Kokoro) / `vo_fr.py` (Gemini Charon + Orus), puis `vo_js.py <film> <bpm>` | voix.md |
| 6 | Maquette son → **il écoute** | `vo_preview.py` | voix.md |
| 7 | `spec.js` en partant d'un exemple, planches de relecture | `examples/`, `snap.py` | blocs-ajoutes.md, base-craft.md |
| 8 | Mix, rendu 1080, contrôle → **brouillon montré** | `scripts/mix.py`, `render.py`, `finish.py`, `holds.py` | rendu-et-controle.md |
| 9 | Versions FR et 9:16 (après accord du 16:9 anglais) | `tools/variante.sh <film> fr\|916\|fr-916` | blocs-ajoutes.md |
| 10 | Livraison iCloud (avec son seulement) + textes de publication + CHECKLIST + copies pubs Meta | `livrer.sh`, `pub_meta.sh` | livraison.md |

Si l'utilisateur dit « gère tout », enchaîner sans s'arrêter aux portes jusqu'aux versions demandées, puis montrer.

## Commandes

```bash
P=~/.cache/films-pub/venv/bin/python; K=$S/scripts; T=$S/tools
zsh $T/nouveau_film.sh ~/farut/films/build/film5-x farut sport
$P $T/footage_rush.py <film> footage.json --rushes ~/farut/films/rushes-2026-11-02 --patch 190,95,1450,1230
$P $T/vo_en.py <film>/audio/vo && $P $T/vo_js.py <film> 120
cd <film> && python3 -m http.server 5671           # aperçu : espace = lecture, flèches = un temps
$P $T/snap.py <film> <film>/revue 4 1 5 10 20 30    # planche de plans (secondes)
$P $K/mix.py . && $P $K/render.py . --res 1080 && rm -rf out/parts && $P $K/finish.py . --video out/video_1080.mp4 --audio out/mix.wav --no-vertical
zsh $T/variante.sh <film> fr ; zsh $T/variante.sh <film> 916 ; zsh $T/variante.sh <film> fr-916
FILM_H=3413 $P $K/render.py <film>-916 --res 916
zsh $T/livrer.sh <film> "<dossier iCloud>" "Nom" <dossier des textes>
```

## Règles qui ont coûté une reprise

| Règle | Pourquoi |
| --- | --- |
| Problème → solution, un public par film, de vraies images (vrai but, vraie app, vrai site) | film 1 refusé : il vendait des clips de buts sans montrer un but |
| Les mots à l'écran sont les mots dits, sur le temps où ils sont dits | la voix porte l'histoire ; les textes la ponctuent |
| Chiffres vrais et cohérents : `SPEED` (Vodmora), lus sur la prise (Farut : 1 260 points, pas 1 300) | un spectateur vérifie |
| Jamais la méthode de Vodmora ; rien de ce que liste `references/prive.md` à l'écran ; club et pseudo floutés | positionnement public, refus Meta |
| Pas de penalty seul ; je ne choisis pas les beaux buts : bobine numérotée | je ne juge pas un but sur images fixes |
| Chaque plan bouge (push + pan), même un écran d'interface | `finish.py` refuse au-delà de 40 % d'images fixes ou 0,6 s d'arrêt |
| Son `hit` muet (`sounds: { hit: null }`) | « coups de katana » sur les mots rapides |
| Musique Pixabay sans Content ID ; arrêt net sur le logo | réclamations YouTube et Instagram |
| Voix anglaise Kokoro, française Gemini Charon/Orus en alternance ; jamais ElevenLabs gratuit pour une voix publique | droits commerciaux, choix de l'utilisateur |
| Gemini TTS : 10 requêtes par jour et par modèle ; une requête par voix ; pas de consigne de style dans le texte | quota ; Gemini lit la consigne à voix haute |
| Une seule version livrée : avec son, par langue et par format | « laisse tomber les autres générations sans son » (3/11) |
| Les textes de publication partent avec la vidéo, dans iCloud et dans la réponse | il publie lui-même depuis iCloud |
| Ne pas modifier le film pendant un rendu ; ne pas supprimer une capture avant de pouvoir la refaire | rendus faux, captures perdues |
| Ne jamais publier, envoyer, ni dépenser en pub sans accord | consigne permanente |

## Exemples (`examples/`)

- `starter/` : spec minimal du moteur de base.
- `par-cible-vodmora/` : film 2 « coachs Club Pro » (Breakdown, 13 répliques, buts encaissés expliqués) + `footage2.py`.
- `par-cible-farut/` : film 1 « joueurs de DCE » (Footage, chrono incrusté, `footage.json`, `map.json`, `lines.json`).
- `par-cible-farut-fr/` : sa version française (`spec.js`, `lines.json`).
- `vertical-916/` : l'enveloppe 9:16 qui reprend un spec 16:9.
- `explicatif/` : film explicatif (spec + `lang.js` anglais et français, `layout4.py`, `bed4.py`).

Les films complets (images, voix, rendus) restent dans leurs dossiers, à rouvrir pour une retouche :
`~/Documents/Developer/Extracteur-Buts-Twitch/.data/films-cibles-2026-10-31/` et `~/farut/films/build/`.

## Contenu du skill

`engine/` moteur (blocs ajoutés : Footage, Buried, Phone, Breakdown, Chapter ; polices Geist et Instrument Serif) ·
`scripts/` rendu, mixage, contrôle (moteur de base modifié : 9:16, voix, file d'attente) · `tools/` nos outils ·
`assets/sfx` kit de 25 sons faits avec earshot (MIT) · `assets/music` 3 musiques Pixabay (hors git : `assets/README.md`) · `brands/` logos Vodmora et Farut ·
`references/` méthode et pièges.
