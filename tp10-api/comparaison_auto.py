import subprocess
import sys
from pathlib import Path

import requests

SERVEURS = {
    "API optimisee - 1 worker": 8002,
    "API lente": 8003,
    "API optimisee - 2 workers": 8004,
}

rapport = ["# Comparaison des performances - TP 10", ""]

for nom, port in SERVEURS.items():
    url = f"http://127.0.0.1:{port}"

    print(f"\n=== {nom} ===")

    try:
        reponse = requests.get(
            f"{url}/health",
            timeout=5
        )
        reponse.raise_for_status()

    except requests.RequestException:
        message = f"{nom} : serveur indisponible"
        print(message)
        rapport.append(message)
        continue

    commande = [
        sys.executable,
        "tests/charge.py",
        f"{url}/v1/predict",
        "--n", "10",
        "--concurrence", "1"
    ]

    resultat = subprocess.run(
        commande,
        capture_output=True,
        text=True,
        timeout=120
    )

    sortie = resultat.stdout + resultat.stderr

    print(sortie)
    rapport.append(f"## {nom}\n")
    rapport.append(f"```text\n{sortie}\n```\n")

Path("COMPARAISON_PERFORMANCES.md").write_text(
    "\n".join(rapport),
    encoding="utf-8"
)

print("\nRapport : COMPARAISON_PERFORMANCES.md")
