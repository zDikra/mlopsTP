# Fiche modele - detection-fraude (foret du TP 3)

## Usage prevu
Signaler une transaction suspecte pour verification humaine.
Fournir une explication comprehensible de la decision.

## Usages exclus
Blocage definitif sans revue humaine.
Octroi de credit ou evaluation de solvabilite.

## Donnees
Dataset transactions.csv : 5 000 transactions.
Variables : montant, anciennete, freq_24h, nuit.
Variable cible : fraude.
Donnees versionnees avec DVC.

## Performances
F1-score : 0.8636
Precision : 0.8769
Rappel : 0.8507

## Explicabilite
SHAP pour expliquer les decisions individuelles.
Importance par permutation, PDP et ICE pour l'analyse globale.

Importance SHAP globale :
- montant : 0.1155
- anciennete : 0.0578
- nuit : 0.0572
- freq_24h : 0.0555

## Equite
Groupes A/B fictifs pour l'exercice.

Taux de fausses alertes :
- Groupe A : 1.08 %
- Groupe B : 2.13 %

Ecart : 1.05 point de pourcentage.
L'anciennete peut agir comme variable proxy.

## Alternatives interpretables
Regression logistique avec log(montant) : F1 = 0.8593.
Explainable Boosting Machine : F1 = 0.8538.

## Limites connues
- Risque de fausses alertes sur des transactions legitimes.
- Differences de performances possibles selon les populations.
- Explications LIME sensibles aux tirages aleatoires.
- Necessite de surveiller les changements de distribution des donnees.
- Les explications et les contrefactuels ne garantissent pas une causalite.
- Validation humaine necessaire avant toute decision definitive.

## Revue
Revue du modele prevue dans 6 mois.
