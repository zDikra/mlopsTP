# TP 6 - Reponses aux questions du compte rendu

## Question 1 - Stacked Ensemble et explicabilite

Un Stacked Ensemble combine les predictions de plusieurs modeles de base a l'aide d'un meta-modele.

Cette approche peut ameliorer les performances, mais elle rend les decisions plus difficiles a expliquer. Pour justifier le blocage d'une carte bancaire, il faut analyser les contributions de plusieurs modeles plutot que celles d'un seul.

Dans notre experience, H2O a obtenu un F1-score de 0.8623.

## Question 2 - Reproductibilite

Le parametre max_models=10 fixe le nombre de modeles de base a entrainer. Le parametre seed=42 permet de controler les operations aleatoires.

Deep Learning a ete exclu car son entrainement n'est pas reproductible par defaut dans cette configuration.

Avec max_runtime_secs=60, les resultats dependraient davantage de la vitesse de la machine et de sa charge. Deux executions pourraient tester des nombres de modeles differents.

## Question 3 - Latence H2O et FLAML

La latence mediane mesuree est de 519.7 ms pour H2O et de 7.1 ms pour FLAML.

H2O utilise un serveur Java externe, des conversions de donnees et un Stacked Ensemble plus complexe.

FLAML utilise ici un modele LightGBM charge directement dans le processus Python.

Pour autoriser un paiement en temps reel, FLAML serait preferable en termes de latence, sous reserve que ses performances de detection satisfassent les exigences metier.

## Question 4 - Panne H2O

Apres le redemarrage du serveur H2O, notre API a renvoye une erreur HTTP 400 de type H2OKeyNotFoundArgumentException.

Le modele avait disparu de la memoire du serveur Java, alors que l'API MLflow fonctionnait encore.

Pour detecter automatiquement cette panne, on pourrait utiliser des tests periodiques de prediction, surveiller les erreurs HTTP, les temps de reponse et declencher une alerte.

## Question 5 - Choix du modele en production

Le modele manuel du TP 3 possede le meilleur F1-score (0.8669), suivi de H2O (0.8623) et FLAML (0.8359).

Le choix final doit egalement prendre en compte la latence, la fiabilite, les couts, les dependances, la maintenance et l'explicabilite.

FLAML constitue un candidat interessant pour un systeme temps reel grace a sa faible latence et a son architecture plus simple. Il faudrait cependant valider le taux de fraudes non detectees avant un deploiement reel.

## Question 6 - Reconstruction du modele H2O

Pour reconstruire le modele dans deux ans, il faut conserver :

- Le script h2o_automl.py et sa configuration.
- Le jeu de donnees versionne.
- Le decoupage train/test et la graine 42.
- Les versions exactes de H2O, Java, Python et des dependances.
- Les parametres AutoML et les metriques.
- Les artefacts du modele et les informations du registre MLflow.

Ces elements assurent la tracabilite et facilitent la reproductibilite du modele.
