# Livraison

## Fichiers

```bash
zsh tools/livrer.sh <film 16:9> "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Reseaux sociaux/FARUT/Films par cible/4 Nom" "Nom" <dossier des textes>
```
- **Une version avec son** par langue et par format (règle du 2026-11-03) : « Nom 16x9 avec son.mp4 », « Nom FR 9x16 avec
  son.mp4 »… Pas de « sans musique » ni « sans son » sauf demande explicite.
- Sur le PC, le même iCloud est dans `/mnt/c/Users/admin/iCloudDrive/Reseaux sociaux/` (iCloud pour Windows).
- iCloud : `Reseaux sociaux/VODMORA/` ou `Reseaux sociaux/FARUT/`, puis `Films par cible/<n Nom>/` ou `Film explicatif/`.
- Tenir à jour `Reseaux sociaux/VODMORA/CHECKLIST.md` (calendrier X, ligne par vidéo avec la date proposée).
- Copies pour les pubs Meta : `tools/pub_meta.sh <vidéo livrée> <sortie>.mp4` + une vignette JPEG ; Vodmora dans
  `~/Documents/Developer/Extracteur-Buts-Twitch/.data/meta-ads/videos/`. Les pubs se créent par API (skill
  `facebook-meta-ads`, mémoire meta-ads-api) ; jamais de dépense sans accord.

## Textes de publication (toujours dans la même passe, sans attendre qu'il les demande)

Un fichier par langue à côté des vidéos : `Textes de publication.md` (anglais) et `Textes de publication FR.md`.
En tête : date, ce que montre le film (images, chiffres et d'où ils viennent), mises en garde (ce qu'il ne faut pas
écrire), prix et mentions, lien. Puis une section par réseau, chaque texte dans un bloc à copier :

- **X** (anglais) : 280 caractères au plus, le lien compte pour 23 ; vidéo 16:9. Un compte sans abonnement est limité à
  2 min 20.
- **TikTok et Instagram Reels** (FR et EN) : vidéo 9:16 ; 5 hashtags au plus (limite Instagram) ; « lien en bio ».
- **YouTube Shorts** : titre + description, vidéo 9:16.
- **YouTube** (16:9) : titre + description (le lien YouTube sert aussi à la galerie Product Hunt).
- **Reddit** (anglais) : seulement les subreddits permis (r/SideProject, r/IMadeThis ; les autres avec l'accord des modos
  ou interdits : voir la mémoire reddit-regles-subreddits).

Liens : Vodmora `vodmora.com/en` pour l'anglais (la racine sert le français), liens suivis de iCloud
`LIENS-SUIVIS.md` ; Farut la page de l'outil (`farut.app/fr/solveur-dce/`…). Chiffres : `SPEED` (Vodmora) ou la prise.
Modèle complet : `~/farut/films/livraison-2026-11-02/1 Joueurs de DCE/Textes de publication FR.md`.

## Réponse à l'utilisateur

Lister les fichiers livrés (chemin iCloud), la durée, ce qui a changé depuis sa dernière remarque, et donner les textes
dans la réponse. Proposer les créneaux libres de la marque si une programmation est souhaitée. Demander son accord avant tout envoi ou programmation dans Postiz. Consulter les paramètres locaux dans `prive.md` quand ce fichier existe. Vérifier la file et le lien de chaque publication autorisée.
