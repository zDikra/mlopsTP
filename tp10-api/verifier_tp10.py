from pathlib import Path
import subprocess
import sys
from datetime import datetime

racine = Path.cwd()
rapport = racine / "rapport_validation_tp10.txt"

fichiers = [
    "appel.py",
    "flask_app.py",
    "fastapi_app.py",
    "api/main.py",
    "api/main_lent.py",
    "api/main_securisee.py",
    "api/brouillon.py",
    "tests/test_api.py",
    "tests/test_securite.py",
    "tests/charge.py",
    "attaques/deviner_cle.py",
    "attaques/entrees_piegees.py",
    "attaques/inonder.py",
    "Dockerfile",
    "Dockerfile.mauvais",
    "requirements.txt",
]

lignes = [
    "RAPPORT DE VALIDATION - TP10 MLOPS",
    f"Date : {datetime.now().isoformat(timespec='seconds')}",
    "",
    "=== FICHIERS ===",
]

for nom in fichiers:
    existe = (racine / nom).is_file()
    lignes.append(f"{'OK' if existe else 'MANQUANT'} : {nom}")

lignes.append("\n=== TESTS PYTEST ===")

commande = [
    sys.executable, "-m", "pytest",
    "tests/test_api.py",
    "tests/test_securite.py",
    "-q",
]

resultat = subprocess.run(
    commande,
    cwd=racine,
    text=True,
    capture_output=True,
    timeout=180,
)

lignes.append(resultat.stdout)
lignes.append(resultat.stderr)
lignes.append(f"Code de sortie : {resultat.returncode}")

lignes.append("\n=== COMPILATION PYTHON ===")

for dossier in ("api", "tests", "attaques"):
    for fichier in (racine / dossier).glob("*.py"):
        resultat = subprocess.run(
            [sys.executable, "-m", "py_compile", str(fichier)],
            capture_output=True,
            text=True,
        )
        lignes.append(
            f"{'OK' if resultat.returncode == 0 else 'ERREUR'} : "
            f"{fichier.relative_to(racine)}"
        )
        if resultat.stderr:
            lignes.append(resultat.stderr)

rapport.write_text("\n".join(lignes), encoding="utf-8")

print("\n".join(lignes))
print(f"\nRapport cree : {rapport}")
