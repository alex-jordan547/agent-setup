# Postiz pour une campagne vidéo

## Périmètre et calendrier

- Une demande de sujets, de livraison, de consultation ou de contrôle autorise le travail correspondant.
  Attendre une demande de programmation ou publication pour envoyer les médias et créer des entrées.
  Une demande explicite couvrant déjà un lot et ses réseaux suffit. Ne pas rajouter de réseau, créer de compte,
  déplacer un post existant ni convertir un brouillon en publication publique sans instruction correspondante.
- Identifier la marque, le fichier retenu, la langue, le ratio, le mix et sa dernière empreinte. « Les trois »
  reprend les trois réseaux du projet dans l’échange. Les marques peuvent avoir des comptes différents.
  Vérifier la connexion active, l’identifiant d’intégration et le profil exact. Deux marques peuvent cohabiter
  et le nom du profil peut différer de la marque.
- Utiliser le connecteur Postiz disponible ou l’accès direct déjà configuré pour cette instance. Lire les outils
  exposés et les schémas actuels (`integrationList`, `integrationSchema`). Ne jamais copier les secrets dans
  les messages, plans, journaux ou sources. Conserver les réponses et aperçus privés dans le projet local.
- Lire `postsListTool` sur toute la période, avec les marges nécessaires aux fuseaux. Vérifier la pagination,
  les dimanches, les posts existants, les envois manuels et les heures limites. En cas de réponse incomplète,
  fractionner la plage et dédupliquer par identifiant. Un créneau vide pour une marque peut être pris pour une autre.
- Respecter les dates et la cadence convenues. Deux films par jour sur trois comptes donnent jusqu’à six entrées
  le même jour. Compter aussi les films déjà en file. Quand l’heure est libre de choix, prendre le prochain
  créneau de la série libre sur les comptes concernés et annoncer le choix. Préserver les horaires différents
  par réseau si le projet les utilise. Calculer avec `ZoneInfo("Europe/Paris")` ou le fuseau demandé et convertir
  chaque date en UTC. Reconvertir au retour pour contrôler le jour, l’heure et le passage heure d’été / hiver.

## Capacités à vérifier à chaque campagne

| Canal | Vérifications |
| --- | --- |
| TikTok | Vérifier les possibilités réelles du compte et de l’application Postiz, au-delà de la présence d’une option dans le schéma. Avec autorisation publique et accès direct fonctionnel, choisir `DIRECT_POST`. Si l’instance ne permet que l’envoi à l’application, reprendre le mode convenu `UPLOAD` et signaler la limite. L’utilisateur doit finaliser dans l’application sous 24 h. Fournir une légende copiable, rappeler de contrôler le son original, la visibilité et les mentions applicables. Ne pas présumer que les options et la légende sont reprises. |
| YouTube | Choisir le format demandé, Short vertical ou film horizontal. Vérifier la chaîne, le titre, la description, l’audience, les tags et la visibilité. Le réglage `type: public` concerne la visibilité, distincte du type de demande `schedule`. |
| Facebook | Vérifier la page et les types acceptés. Lorsque seuls `post` et `story` existent, annoncer une vidéo de page pour `post`. Ne pas garantir son classement en Reel. |
| X | Contrôler présence du compte, format, limites et éventuelle facturation. Si un coût nécessite un accord absent, avancer sur les autres canaux. Une copie 1280 × 720 ou 576 × 1024 a déjà servi, selon l’orientation approuvée. |

## Médias et contrôles

1. Préparer les [textes](livraison.md) dans la langue du film, la couverture et l’instant de vignette si le
   réseau l’accepte. Vérifier les noms, prix, limites, hashtags, URLs, droits des extraits et de la musique.
   Pour une contrainte non résolue, isoler l’épisode concerné et préciser ce qui reste à faire.
2. Pour un fichier local, utiliser l’envoi binaire de l’instance configurée si le connecteur n’accepte que des URL.
   Vérifier le retour, le domaine attendu, l’identifiant du média et, si possible, l’empreinte du fichier relu.
   Une reprise réutilise un média vérifié de même empreinte. Ne pas déposer le film sur un hébergeur public de transit.
3. En cas de HTTP 413, conserver le master, créer une **copie** adaptée à la limite observée, puis contrôler résolution,
   durée, lisibilité, audio et poids. Exemple pour un lancement H.264 de 30 s à 60 i/s avec audio AAC compatible.

```bash
ffmpeg -n -xerror -i master.mp4 -map 0:v:0 -map 0:a:0 -c:a copy \
  -c:v libx264 -preset fast -crf 15 -maxrate 24M -bufsize 26M -pix_fmt yuv420p \
  -movflags +faststart -map_metadata -1 copie-postiz.mp4
```

Le débit de cet exemple ne garantit aucun poids particulier. Vérifier la [copie encodée](rendu-et-controle.md)
puis comparer le fichier reçu à cette copie précise.

## Contrôle hors ligne et reprise

Préparer les requêtes `integrationSchedulePostTool` à partir du schéma de l’instance. Fichiers locaux privés,
un ou plusieurs objets JSON `{"socialPost":[…]}`, un seul post vidéo et une pièce jointe par entrée.
Un fichier de file contient `{"posts":[…]}`, la sortie fusionnée de `postsListTool` sur le périmètre.
L’outil [postiz_check.py](../tools/postiz_check.py) travaille uniquement sur ces fichiers, sans accès réseau.

```bash
python3 "$S/tools/postiz_check.py" before file-avant.json lot-*.json --expect 12
# Après envoi autorisé et nouvelle lecture de la file
python3 "$S/tools/postiz_check.py" after file-apres.json lot-*.json --expect 12
```

- Fournir le nombre d’entrées attendu d’après le brief. Dates des requêtes avec fuseau explicite.
  Les dates sans suffixe renvoyées par cette instance dans `publishDate` sont en UTC. Option `--zone` pour l’affichage.
  Avant envoi, seul un lot entièrement `FREE` retourne zéro. Ce résultat porte uniquement sur l’instantané fourni.
  Il ne valide ni le compte choisi, ni les droits, ni la cadence, ni la présence du bon média.
- Enregistrer le lot et les empreintes **avant** chaque soumission. Envoyer par petits groupes. Sauvegarder
  chaque reçu avec identifiant, compte, horaire et lien d’aperçu. En cas de timeout ou de succès partiel,
  ne pas rejouer le lot. Relire la file et les reçus, rapprocher les lignes déjà créées, examiner toute
  collision et ne préparer que les absentes confirmées. Si le résultat demeure ambigu, suspendre ces entrées.
- Après envoi, `MATCH` vérifie compte par identifiant, horaire, contenu, réglages demandés, état `QUEUE` et absence
  d’erreur. Un identifiant de post manquant ou répété produit `CHECK_ID`. Comparer les identifiants aux reçus, puis ouvrir chaque aperçu et y vérifier le bon
  média, le titre et la légende. Vérifier la préservation des publications antérieures. L’état en file ne prouve
  pas la diffusion. Pour un bilan après échéance, vérifier la publication effective et les liens publics.
- Livrer un calendrier par jour et réseau avec heures locales, aperçus et légendes TikTok faciles à copier.
  Distinguer programmé, envoi à finaliser, indisponible et échec. Conserver un récapitulatif privé hors Git.
