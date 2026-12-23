import requests

CLES_TEST = [
    "123456",
    "password",
    "admin",
    "test",
    "secret",
    "apikey"
]

SERVEURS = [
    ("API vulnerable", "http://localhost:8005/v1/predict", False),
    ("API securisee", "https://localhost:8444/v1/predict", "certs/client.pem")
]

DONNEES = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}

for nom, url, certificat in SERVEURS:
    print(f"\n=== {nom} ===")
    trouvee = False

    for cle in CLES_TEST:
        try:
            reponse = requests.post(
                url,
                json=DONNEES,
                headers={"X-API-Key": cle},
                verify=certificat,
                timeout=10
            )

            if reponse.status_code == 200:
                print(f"Cle acceptee : {cle}")
                trouvee = True
                break
            else:
                print(f"Cle testee : {cle} -> HTTP {reponse.status_code}")

        except requests.RequestException as erreur:
            print(f"Erreur de connexion : {type(erreur).__name__}")
            break

    if not trouvee:
        print("Aucune cle du dictionnaire acceptee.")
