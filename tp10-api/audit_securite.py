from pathlib import Path
import subprocess

racine = Path.cwd()

def verifier(condition, description):
    statut = "OK" if condition else "A CORRIGER"
    print(f"[{statut}] {description}")
    return condition

gitignore = (racine / ".gitignore").read_text(encoding="utf-8-sig")
dockerignore = (racine / ".dockerignore").read_text(encoding="utf-8-sig")
dockerfile = (racine / "Dockerfile").read_text(encoding="utf-8-sig")
dockerfile_mauvais = (racine / "Dockerfile.mauvais").read_text(encoding="utf-8-sig")

resultats = []

resultats.append(verifier(".env" in gitignore.splitlines(),
                           ".env exclu de Git"))
resultats.append(verifier("certs/" in gitignore.splitlines(),
                           "Certificats exclus de Git"))
resultats.append(verifier(".env" in dockerignore.splitlines(),
                           ".env exclu de Docker"))
resultats.append(verifier("certs/" in dockerignore.splitlines(),
                           "Certificats exclus de Docker"))
resultats.append(verifier("USER app" in dockerfile,
                           "Docker utilise un utilisateur non privilegie"))
resultats.append(verifier("ENV API_KEY=" not in dockerfile,
                           "Dockerfile securise sans cle integree"))
resultats.append(verifier("ENV API_KEY=" in dockerfile_mauvais,
                           "Dockerfile volontairement vulnerable"))
resultats.append(verifier((racine / "certs/client.pem").exists(),
                           "Certificat client present"))
resultats.append(verifier((racine / "certs/server.pem").exists(),
                           "Certificat serveur present"))
resultats.append(verifier((racine / "certs/server.key").exists(),
                           "Cle privee TLS presente"))

print(f"\nBILAN : {sum(resultats)}/{len(resultats)} verifications reussies")
