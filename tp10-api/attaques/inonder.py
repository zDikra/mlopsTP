import os
from collections import Counter
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

CLE = os.getenv("API_KEY")
if not CLE:
    raise SystemExit("API_KEY manquante.")

URL = "https://localhost:8444/v1/predict"

DONNEES = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

resultats = Counter()

with requests.Session() as session:
    session.headers.update({"X-API-Key": CLE})

    for i in range(70):
        try:
            r = session.post(
                URL,
                json=DONNEES,
                verify="certs/client.pem",
                timeout=10
            )
            resultats[r.status_code] += 1
            print(f"Requete {i + 1}/70 : HTTP {r.status_code}")

        except requests.RequestException as e:
            resultats["erreur_connexion"] += 1
            print(f"Requete {i + 1}/70 : erreur {type(e).__name__}")

print("\n=== BILAN ===")
for code, nombre in sorted(resultats.items(), key=lambda x: str(x[0])):
    print(f"HTTP {code} : {nombre}")
