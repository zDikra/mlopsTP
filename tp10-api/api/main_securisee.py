import logging
import os
import secrets
import time
import uuid
from collections import defaultdict, deque
from threading import Lock

import joblib
import pandas as pd
from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, ConfigDict, Field

load_dotenv()

CLE_ATTENDUE = os.getenv("API_KEY")

if not CLE_ATTENDUE:
    raise RuntimeError("API_KEY manquante dans .env ou l'environnement")

VERSION_MODELE = "1.0.0"
LIMITE_PAR_MINUTE = 60

logging.basicConfig(level=logging.INFO)
journal = logging.getLogger("fraude-api-securisee")

modele = joblib.load("models/model.pkl")

app = FastAPI(
    title="API de fraude securisee",
    version=VERSION_MODELE
)

schema_cle = APIKeyHeader(name="X-API-Key", auto_error=False)

historique = defaultdict(deque)
verrou = Lock()


def verifier_cle(cle: str | None = Security(schema_cle)):
    if cle is None or not secrets.compare_digest(
        cle, CLE_ATTENDUE
    ):
        raise HTTPException(
            status_code=401,
            detail="Authentification requise"
        )

    maintenant = time.monotonic()

    with verrou:
        appels = historique[cle]

        while appels and maintenant - appels[0] >= 60:
            appels.popleft()

        if len(appels) >= LIMITE_PAR_MINUTE:
            raise HTTPException(
                status_code=429,
                detail="Limite de requetes depassee"
            )

        appels.append(maintenant)

    return True


class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    montant: float = Field(gt=0, le=1_000_000)
    anciennete: int = Field(ge=0, le=600)
    freq_24h: int = Field(ge=0, le=500)
    nuit: int = Field(ge=0, le=1)


class Prediction(BaseModel):
    fraude: bool
    probabilite: float
    version_modele: str
    id_requete: str


@app.get("/health")
def health():
    return {"statut": "ok"}


@app.get("/v1/model-info")
def model_info(_: bool = Depends(verifier_cle)):
    return {
        "version_modele": VERSION_MODELE,
        "variables": list(modele.feature_names_in_)
    }


@app.post("/v1/predict", response_model=Prediction)
def predict(t: Transaction, _: bool = Depends(verifier_cle)):
    debut = time.perf_counter()

    X = pd.DataFrame([t.model_dump()])
    probabilite = float(modele.predict_proba(X)[0, 1])
    rid = uuid.uuid4().hex[:8]

    duree = (time.perf_counter() - debut) * 1000

    journal.info(
        "prediction id=%s duree_ms=%.1f",
        rid,
        duree
    )

    return Prediction(
        fraude=probabilite > 0.5,
        probabilite=round(probabilite, 4),
        version_modele=VERSION_MODELE,
        id_requete=rid
    )
