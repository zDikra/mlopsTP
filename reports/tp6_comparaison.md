# TP 6 - Comparaison des modeles AutoML

| Critere | Manuel TP 3 | H2O AutoML | FLAML |
|---|---|---|---|
| F1 sur le jeu test | 0.8669 | 0.8623 | 0.8359 |
| Modele retenu | Random Forest 300 arbres | Stacked Ensemble | LightGBM |
| Latence mediane | Non mesuree | 519.7 ms | 7.1 ms |
| Latence p95 | Non mesuree | 567.2 ms | 8.5 ms |
| Taille du modele | 7.77 Mo | 5.11 Mo | 43.1 Ko |
| Dependances en production | Python | Python + Java + serveur H2O | Python |
| Explicabilite | Importance des variables | Complexe (ensemble de modeles) | Importance des variables |

## Analyse et interpretation

Le modele manuel du TP 3 obtient le meilleur F1-score (0.8669).

H2O AutoML atteint 0.8623 avec un Stacked Ensemble, contre 0.8359 pour FLAML avec LightGBM.

FLAML est environ 73 fois plus rapide que H2O selon les mesures initiales (7.1 ms contre 519.7 ms).

Le modele FLAML occupe seulement 43.1 Ko, contre 5.11 Mo pour H2O.

La simulation de panne montre que H2O depend du serveur Java. Apres son redemarrage, le service MLflow a retourne une erreur HTTP 400 car le modele n'etait plus present en memoire.

Le redemarrage de l'API H2O a permis de recharger le modele et de restaurer les predictions.

FLAML offre une architecture de deploiement plus simple, sans serveur H2O.
