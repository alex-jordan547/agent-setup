# Lancements et séries en animation par code

## Reprendre le bon projet

Commencer par le master livré, son scénario et le code du rendu final. Examiner les plans en mouvement,
écouter le mix et identifier les moments qui rendent la preuve lisible. Les chemins ci-dessous sont des repères
locaux sur le PC. Vérifier les fichiers présents. Si le projet manque, chercher son archive de montage sous
`livraison-*` ou repartir du moteur du skill. Les sources et les vidéos restent hors du dépôt du skill.

| Projet | Racine locale | Série dans `build/` | Ce qui vaut la peine d’être repris |
| --- | --- | --- | --- |
| Farut | `~/farut/films` | `reels-2026-12-14` | Noir et or, vrais écrans Dia, avant/après sur le même DCE, un prix ou un solde en gros plan. |
| Vodmora | `~/vodmora/films` | `shorts-cam-extension` | Rose, action de jeu en premier, réaction au-dessus du match. Dans la démo du son par clip on entend la foule disparaître, la musique continuer, puis la foule revenir. |
| SpotXI | `~/spotxi/films` | `shorts-dec26` | Orange, noir, terrain tactique, chiffres en relief, voix féminine. Faire deviner le poste avant de retourner la carte. |
| Peerbeta | `~/Developer/peerbeta-films` | `mini-en-2026-12` | Ondes violettes, orange, texte sans sérif et italique. Un test à essayer immédiatement, par exemple quitter un brouillon puis vérifier le curseur au retour. |

Chaque racine comporte un `build/launch30`. Lire les modules utiles, travailler dans un nouveau dossier.
Ne pas relancer à l’aveugle de vieux scripts de livraison, de capture ou de publication. Les traitements de
référence restent adaptables. Relever les actifs de marque, couleurs, polices, CTA et slogans dans le produit actuel.

## Film de lancement

Pour « comme Farut », le montage de référence dure 30 s à 120 BPM. À 60 i/s et 48 kHz, un temps représente
30 images et 24 000 échantillons par canal. Dériver image, voix, musique et effets d’une seule horloge.
Calculer chaque index depuis le temps absolu pour éviter la dérive. Adapter le scénario au produit et au brief.

| Temps | Mise en scène | Critère de relecture |
| --- | --- | --- |
| 0–3 s | Tracés du logo animés séparément, matériaux propres à chaque lettre, assemblage puis mur de vidéos en mouvement. En vertical, ouvrir aussi sur le problème si l’action est plus forte. | Identifier le sujet ou le bénéfice dès la première seconde, même en mode muet. |
| 3–7 s | Une question, deux titres brefs, icônes avec inertie et plongée à travers celle du prochain geste. | La direction du mouvement annonce le plan suivant. |
| 7–11 s | Séparer les mots pour dévoiler le produit, isoler la zone utile de la capture. | Le contrôle est lisible à taille téléphone avant l’interaction. |
| 11–16 s | Clic, onde lumineuse, comparaison synchronisée puis retour au logo par une spirale de cartes ou de plans. | Même objet, même état initial, même instant de jeu. Entendre le dernier mot avant l’impact. |
| 16–19 s | Mot en fleurs, eau et pierre ou matériaux liés à la marque. Quatre touches à 17, 17,5, 18 et 18,5 s. | Chaque approche, contact, enfoncement, rebond et son appartient à la même tuile. Réserver la pause vocale ou musicale demandée. |
| 19–27 s | Quatre démonstrations de deux secondes, chacune avec un verbe, un geste et un résultat. | Limiter les détails. Ralentir ou enlever une fonction si elle oblige à lire trop vite. |
| 27–30 s | Slogan officiel, signature animée et URL. | Garder la fin de phrase intelligible et l’adresse assez longtemps pour la lire. |

**Moteur des lancements.** Sous Linux avec GPU compatible, partir du `README.md` et du `requirements.txt`
du film concerné. Dans `build/launch30`, `edit.py` pilote les scènes, `video.py` projette les textures,
`film.cu` calcule matériaux et composition, `score.py` synthétise musique et bruitages. Côté portrait,
regarder `portrait/` ou `tiktok/`. Vérifier CUDA, CuPy, NVRTC et FFmpeg dans un environnement isolé.
Échantillonner le mouvement à plusieurs instants par image pendant les transitions rapides, réduire le flou
sur les mots et les écrans. Prévisualiser d’abord à petite taille et rendre un extrait à vitesse réelle.
Si le GPU manque, conserver le découpage avec les [blocs du moteur web](blocs-ajoutes.md)
ou [HyperFrames](hyperframes.md). Garder les gestes, la profondeur et l’éclairage cohérents.

## Rythme des tutos Farut

Préparer la première et la dernière image côte à côte. Partir d’un [problème du joueur](accroches.md#tutos-courts-farut)
et réserver le même objet pour la réponse. Voici un découpage de travail pour 28 s. Ajuster les temps aux
prises et à la parole. Un épisode plus simple peut se passer du deuxième détail.

| Temps | Décision de montage |
| --- | --- |
| 0–2 s | Afficher le mot clé en grand sur la vraie carte, le prix ou les deux choix. Faire comprendre l’enjeu sans son. |
| 2–5 s | Révéler le bénéfice qui surprend. Pour une alerte, le joueur peut quitter la Web App. |
| 5–12 s | Suivre un seul geste dans l’interface et garder son résultat lisible. Signaler les conditions d’accès. |
| 12–17 s | Relancer l’intérêt avec un détail qui change la décision. Par exemple, la carte surveillée peut manquer au club. Montrer la preuve disponible. |
| 17–23 s | Laisser vérifier le résultat ou le réglage final. Régler ici les prérequis, exceptions et conseils de dépannage. |
| 23–26 s | Répondre dans les mots du joueur. Faire apparaître le logo progressivement à côté de la preuve. Proposer une seule suite utile, éventuellement à l’écran pendant la voix. |
| 26–28 s | Laisser finir la phrase et la [signature musicale](musique-et-son.md#signature-farut). Ramener l’objet au cadrage initial pour la relecture. |

Pour une série, annoncer le prochain geste concret une fois la réponse donnée. Par exemple, afficher
“Follow for the SBC template setup” si ce tuto est bien prévu. Si la phrase déborde, raccourcir le texte
ou déplacer l’appel dans la légende. Garder la dernière syllabe entière et le temps de lire la réponse.
Le film doit aussi se comprendre après une seule lecture. [Vérifier le raccord](rendu-et-controle.md#relire-la-boucle).

## Série de Shorts

1. Créer un manifeste local avec un identifiant stable par sujet. Pour chacun, lier angle, source, fenêtre de
   validité, script, prises, voix, durée prévue, formats et légendes. Ajouter les chemins et empreintes des
   exports contrôlés avant la programmation. Garder les reçus privés séparés du pack créatif.
2. Choisir la durée d’après la démonstration. Un quiz peut tenir en 14 s et un test ciblé en 14 à 18 s.
   Une navigation expliquée mérite souvent 25 à 30 s. Pour Farut, montrer le chemin, laisser lire le réglage
   et montrer son effet. Mesurer les prises avant de verrouiller la grille. Ne pas étirer un logo pour durer.
3. Avant les voix, aligner dans le manifeste [les ouvertures retenues](accroches.md) dans l’ordre prévu.
   Comparer la situation du public, le mot lisible dès la première image, la réplique, le geste, la réponse
   et le raccord final. Pour les tutos Farut, préparer les animations en 60 i/s dès le départ.
   Si deux épisodes restent interchangeables en changeant le nom du produit, reprendre le moins précis.
   Pour une série qui vise les abonnements, noter la raison de revenir et l’épisode qui la concrétise.
   Tester le pilote le plus contraignant et préparer en parallèle les ressources des autres épisodes.
4. Mettre les ressources communes en lecture seule pendant les rendus. Un dossier de travail, une chronologie
   et des pistes par épisode. Paralléliser préparation, synthèse et contrôles indépendants. Mesurer un premier
   rendu, puis limiter les rendus concurrents à la mémoire GPU/CPU et à l’espace disponibles. Si une délégation
   est demandée, répartir les épisodes ou métiers sans écrivains concurrents. Centraliser les envois.
5. Contrôler chaque épisode jusqu’à sa fin. Relire le lot sur une planche de couvertures et dans l’ordre prévu.
   Si un épisode annonce le suivant, vérifier que le calendrier et son contenu tiennent cette promesse,
   notamment après une permutation.
   Produire couvertures, SRT, textes et calendrier selon les besoins. Une correction invalide les dérivés concernés,
   leur empreinte et toute copie distante antérieure. Refaire le contrôle avant de réutiliser un média.
   Tester la réouverture de l’archive depuis un dossier vierge.
6. Après publication, [relier les résultats au montage](accroches.md#vérifier-et-apprendre) quand les
   statistiques sont accessibles. Relire le dernier bilan avant de choisir l’ouverture du prochain épisode.

## Déclinaisons

- Dessiner le 9:16 comme une composition dédiée. Replacer l’écran, agrandir une colonne, empiler les cartes,
  adapter les trajectoires et les gestes. Garder les titres dans les [zones utiles](rendu-et-controle.md).
  Vérifier la lisibilité sur un aperçu de 360 × 640. En horizontal, exploiter la largeur pour une comparaison.
- Conserver des pistes isolées de musique, bruitages et narration. Dans un générateur, séparer aussi les
  retours de réverbération et d’écho pour éviter les fuites. Garder la graine et les événements identiques.
  Avec le moteur web, `scripts/mix.py <film> --no-music --out <fichier.wav>` laisse la voix et les effets.
  Le moteur réserve 0,6 s en interne puis coupe à la durée du film. Pour les compositions indépendantes
  du navigateur voir [le mixage depuis une chronologie](musique-et-son.md#mixage-sur-une-chronologie-locale).
- « Sans musique » conserve les effets et toute voix demandée. « Sans voix » conserve la musique et les effets.
  « Muet » retire tout le son. « Les quatre » reprend la matrice convenue, par exemple deux cadrages et deux
  mixages avec voix. Pour une simple retouche audio, reprendre l’image validée sans réencodage.
- Si les deux cadrages ont exactement les mêmes temps de coupe, utiliser l’outil suivant avec les mixages
  stéréo finis, de préférence des WAV à 48 kHz. Sinon, recaler les voix et appeler l’outil par cadrage.

```bash
python3 "$S/tools/versions.py" --name Launch --out exports-v2 \
  --wide paysage.mp4 --tall vertical.mp4 \
  --mix VO-Music=vo-musique-effets.wav --mix VO-SFX=vo-effets.wav
```

Accepte un seul cadrage ou un seul mix. Fournir des MP4 H.264 sans rotation, un répertoire de sortie neuf
et des pistes commençant à zéro, de même durée. Le programme conserve les flux vidéo, encode chaque mix une
seule fois en AAC, compare les empreintes des flux, décode, mesure et écrit `SHA256SUMS`. Écouter les sorties
et confirmer que chaque piste contient les éléments annoncés. Le contrôle numérique ne peut pas les reconnaître.
