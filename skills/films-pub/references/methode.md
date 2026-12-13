# Du sujet au film validé

## Repérage

1. Délimiter la marque, le public, la période, la langue et le format à partir de la demande et du travail en cours.
   Pour une nouveauté, croiser notes de version, état effectivement livré et plan montrant la fonctionnalité.
   Un commit seul ne confirme ni la mise en ligne ni l’accès gratuit.
2. Comparer aux publications du compte, aux brouillons, à la file Postiz et aux films locaux. Chercher aussi
   les synonymes (DCE / SBC), le geste montré et le résultat. Une publication d’ensemble et une démonstration
   détaillée peuvent justifier deux angles. Si l’historique est partiel, donner la période réellement vérifiée.
3. Classer par intérêt immédiat, force de la preuve visuelle, nouveauté et date de péremption. Livrer, selon la
   demande, une sélection courte ou un lot prêt à tourner. Donner priorité aux stats hebdomadaires et contenus
   temporaires sur les tutoriels durables. Vérifier à nouveau les dates et les liens avant programmation.
4. Pour chaque idée, garder dans le projet l’accroche, la question du public, le geste, le résultat visible,
   la source datée et ses limites. Recalculer les chiffres. Distinguer une valeur affichée, une simulation
   arithmétique et un résultat réellement obtenu. Un écran « Unlimited » ne prouve aucun quota gratuit.

## Validation et autonomie

- Pour une nouvelle ouverture, partir du plan qui prouve la promesse. [Comparer les accroches](accroches.md)
  dans la langue du film, puis écrire la suite autour de la meilleure. En mode accompagné, recommander une
  piste avec son premier plan et sa résolution. En autonomie, trancher dans le projet et poursuivre le montage.
- En conception accompagnée, proposer l’angle, les répliques numérotées puis le choix des prises. Faire écouter
  la maquette quand le timbre ou une prononciation reste à choisir. Montrer les plans clés ou un premier montage
  avant de multiplier un traitement encore incertain.
- Si l’utilisateur a validé, confié le montage complet ou demandé toute une série, poursuivre les étapes couvertes
  sans redemander les mêmes accords. Tester le pilote en interne et avancer sur les épisodes indépendants.
  Commencer directement en vertical si c’est le format demandé. Respecter les variantes explicitement demandées.
- Si une image doit être remplacée, chercher un autre plan réel qui démontre la même chose. Distinguer capture,
  aperçu inactif, données de démonstration et illustration autorisée. [Cas de capture](images.md).
  Signaler précisément le point restant à résoudre et continuer ce qui peut l’être.
- Un extrait de référence sert à comprendre le rythme et la mise en scène. Vérifier son usage promotionnel avant
  de réutiliser des pixels, une personne ou un son. À défaut, créer un geste original, des gants animés ou une
  interaction produit. Garder les justificatifs avec les sources privées. Vérifier toute restriction signalée.

## Contenu par marque

| Marque | Preuve à chercher | Précautions |
| --- | --- | --- |
| Farut | Dans la Web App, cadrer le chemin, le réglage puis son effet sur une carte, une équipe ou un solde. Pour un Short explicatif, viser 25 à 30 s sauf demande différente. | Flouter club et pseudo. Lire les exclusions locales avant capture. Ne pas promettre « seulement tes joueurs » si l’équipe contient des concepts. Indiquer l’indépendance vis-à-vis d’EA dans les légendes. |
| Vodmora | Commencer par une vraie action ou réaction et montrer le résultat du montage sur la même action. Pour un coach, figer le moment qui montre la cause, la confirmer si elle est ambiguë. | Statistiques tirées de la source autorisée ou du récapitulatif filmé. Séparer buts marqués et encaissés. Masquer compteur interne et statut de développement. Garder la méthode d’analyse confidentielle. Éviter les penalties isolés. Proposer une bobine numérotée quand il faut choisir les buts. |
| SpotXI | Une question de recrutement ou une statistique lisible. Montrer l’effectif, la période, le type de match et la carte ou commande qui mène à la réponse. | Distinguer données de démo et performance publique. Ne pas mélanger matchs amicaux et classement général. Respecter les noms masqués. |
| Peerbeta | Montrer un problème de test reproductible, l’action d’un testeur et le rapport qui aide le développeur. | Vérifier les sources officielles pour les politiques de plateforme, dates, catégories de comptes et versions concernées. Dater l’exemple, distinguer annonce et entrée en vigueur. Aucune promesse d’approbation. |

## Récit et formats longs

Un public et une idée principale. Rendre l’intérêt visible dès le premier plan. Donner à la voix le point
de vue du public, à l’image le geste et sa conséquence. Garder les sous-titres fidèles. Faire agir le titre
sur ce qui change. Laisser une respiration pour lire un prix, un libellé ou une différence. Revenir au pari
initial avant l’appel final dans la langue du film.

- Film par public, 40 à 60 s. Accroche, problème en quelques répliques, geste sur l’accent musical, preuve et URL.
  Les exemples `par-cible-vodmora` et `par-cible-farut` utilisent Breakdown et Footage.
- Explicatif, environ 2 min 30. Chapitres courts, problème puis résolution dans le même contexte.
  `examples/explicatif/layout4.py` calcule le minutage à partir de la voix.
- Reprises antérieures dans `~/Documents/Developer/Extracteur-Buts-Twitch/.data/films-cibles-2026-10-31/`
  et `~/farut/films/build/`. Pour les lancements et les mini-séries, voir [création](creation.md).
