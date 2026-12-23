# TP 10 - API REST de detection de fraude

## Objectif
Construire, tester, comparer et securiser une API REST de prediction de fraude.

## Technologies
Python, Flask, FastAPI, Pydantic, scikit-learn, Pytest, HTTPS et Docker.

## Resultats
- API Flask et FastAPI : fonctionnelles.
- API REST versionnee : fonctionnelle.
- Prediction de reference : 0.6738.
- Validation HTTP : 422, 404 et 405 verifies.
- Tests automatises : 10 tests reussis.
- Compilation des scripts Python : reussie.
- HTTPS : serveur demarre avec certificat local.
- Rate limiting : 54 requetes acceptees, 16 bloquees.
- API lente : 0.47 requete/seconde observee.

## Limites et travaux restants
- Finaliser la comparaison des performances.
- Verifier les demonstrations de securite restantes.
- Docker Desktop est bloque par DockerDesktop/Wsl/ExecError.
- Les images Docker ne sont pas encore construites ni testees.

## Conclusion
Les fonctionnalites principales et les tests automatises sont valides.
La partie Docker reste a finaliser.
