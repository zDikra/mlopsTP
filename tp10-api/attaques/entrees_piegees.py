import os
import requests
from dotenv import load_dotenv

load_dotenv()

CLE = os.getenv("API_KEY")

SERVEURS = [
    ("VULNERABLE", "http://localhost:8005/v1/predict", "admin", True),
    ("SECURISEE", "https://localhost:8444/v1/predict", CLE, "certs/client.pem"),
]

BASE = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1,
}

TESTS = [
    ("montant negatif", {"montant": -5}),
    ("montant texte", {"montant": "abc"}),
    ("anciennete negative", {"anciennete": -1}),
    ("frequence negative", {"freq_24h": -2}),
    ("nuit invalide", {"nuit": 3}),
    ("champ supplementaire", {"pays": "MA"}),
]

for nom, url, cle, certificat in SERVEURS:
    print(f"\n=== API {nom} ===")

    for description, modification in TESTS:
        donnees = {**BASE, **modification}

        try:
            reponse = requests.post(
                url,
                json=donnees,
                headers={"X-API-Key": cle},
                verify=certificat,
                timeout=15,
            )

            print(f"{description}: HTTP {reponse.status_code}")

        except requests.RequestException as erreur:
            print(f"{description}: {type(erreur).__name__}")
