---
name: films-pub
description: "Créer ou adapter les films de lancement, démos produit, TikToks, Reels et Shorts de Farut, Vodmora, SpotXI et Peerbeta. Décortiquer une référence, travailler accroches, fins et rétention, monter avec captures Dia, animations par code, voix et musique. Produire des séries en parallèle, exporter en 9:16 ou 16:9 et gérer Postiz sur demande."
---

# Films de lancement et contenus sociaux

Repartir du film validé ou du projet de la marque. Conserver la vraie interface, le ton et le niveau de finition.
Identifier ce que l’utilisateur demande maintenant. Une retouche sonore peut se faire sans rouvrir le montage visuel.
Un avis sur des vidéos existantes se donne en regardant les plans et en écoutant le son.

## Choisir le parcours

Lire les règles de marque dans `references/prive.md` si présent (local, hors Git). Pour une création, lire
[la méthode](references/methode.md). Quand l’ouverture reste à écrire, [comparer trois accroches](references/accroches.md)
par film avant de fixer le script, la voix et le montage. Respecter les ouvertures déjà validées.

Pour un tuto court Farut, écrire ensemble [l’accroche et sa réponse](references/accroches.md#tutos-courts-farut).
Nommer en grand le problème du joueur dès la première image, même sans son. Prévoir [la démonstration et le retour au début](references/creation.md#rythme-des-tutos-farut)
avant la voix. Pour gagner des abonnés, donner une raison de revenir après la preuve. Faire entrer le logo pendant la dernière
phrase, puis laisser résonner [les deux notes Farut](references/musique-et-son.md#signature-farut) dans les
versions musicales. [Relire la boucle](references/rendu-et-controle.md#relire-la-boucle) sur le fichier livré.

| Demande | Point de départ |
| --- | --- |
| « Qu’est-ce qu’on a sorti et jamais montré ? » | [Repérage et preuves](references/methode.md#repérage) |
| Décortiquer une vidéo, trouver une accroche ou renforcer un début | [Écriture, mise en scène et psychologie de l’attention](references/accroches.md) |
| Fin sèche, logo, musique coupée ou raccord au premier plan | [Signature et mixage](references/musique-et-son.md#signature-farut), [contrôle de la fin](references/rendu-et-controle.md#relire-la-boucle) |
| Comparer deux versions ou suivre les vues et les abonnements | [Vérifier et apprendre](references/accroches.md#vérifier-et-apprendre) |
| « Comme le lancement Farut » ou « fais toute la série en parallèle » | [Découpage, quatre directions artistiques, moteurs et production par lots](references/creation.md) |
| Filmer l’interface ou récupérer des clips | [Sources et captures](references/images.md) |
| Corriger une réplique, ajouter une voix, sous-titrer | [Prises et alignement](references/voix.md), [musique et bruitages](references/musique-et-son.md) |
| Vertical, horizontal, avec ou sans musique | [Recomposition et variantes](references/creation.md#déclinaisons), [contrôles](references/rendu-et-controle.md) |
| Livrer, préparer les textes ou reprendre une livraison | [Livraison](references/livraison.md) |
| Vérifier le calendrier, programmer ou reprendre un lot interrompu | [Postiz](references/postiz.md) |

## Décisions communes

- Garder le fil, le montage, la voix, les rendus et la livraison sur la machine de départ. Pour une nouvelle prise
  dans une session Dia connectée, hors du MacBook Pro, déléguer automatiquement **les captures seules** au MacBook Pro
  [selon ce protocole](references/images.md#captures-dans-dia-sur-le-macbook-pro). Sur celui-ci, filmer directement.
- Conserver les originaux. Masquer les identifiants avant capture. Vérifier les conséquences d’un clic.
  Aucune transaction, soumission ou modification de compte sur la seule foi d’une demande de démonstration.
- Suivre les choix déjà exprimés, y compris les validations et le degré d’autonomie. « Fais les huit » couvre la
  production des huit. « Programme-les » couvre les réseaux et versions convenus. Une validation créative seule
  ne commande aucun envoi. Un nouveau fil n’hérite pas d’une autorisation de publier. Dépense publicitaire distincte.
- En série, identifier chaque épisode de la première preuve au dernier aperçu. Compter séparément films,
  déclinaisons, publications automatiques et envois à finaliser. Répondre dans la langue de l’utilisateur.

## Atelier local

```bash
S="$HOME/.agents/skills/films-pub"
P="$HOME/.cache/films-pub/venv/bin/python"
# Si la machine n’est pas encore équipée
zsh "$S/tools/setup.sh"
# Pour le moteur spec.js, remplacer le dossier et la marque. "-" laisse la place à une musique originale.
zsh "$S/tools/nouveau_film.sh" "$HOME/farut/films/build/nouveau" farut -
```

Le générateur accepte `farut`, `vodmora`, `spotxi`, `peerbeta`. Pour ce dernier il cherche le logo du projet local.
`FILM_LOGO=/chemin/logo.svg` sélectionne un logo fourni. Pour une musique existante, passer `sport` ou un autre
nom du [catalogue](references/musique-et-son.md) à la place de `-`. Les musiques restent [hors Git](assets/README.md).

- Sur le PC WSL, rendre sous le répertoire personnel Linux. Vérifier l’espace du volume Windows qui héberge WSL
  avant un gros lot. Le moteur CUDA des lancements utilise l’environnement du projet, indépendant du Python des voix.
- Pour les films par public et les explicatifs, partir de `examples/par-cible-*`, `examples/explicatif` ou
  `examples/vertical-916`. Voir [blocs](references/blocs-ajoutes.md), [animation](references/base-craft.md)
  et [HyperFrames](references/hyperframes.md). Le moteur historique reste dans `engine/` et `scripts/`.
- La source du skill est `agent-setup/skills/films-pub` sous `~/Developer/` ou `~/Documents/Developer/`.
  Modifier cette source, contrôler puis synchroniser les copies locales.
