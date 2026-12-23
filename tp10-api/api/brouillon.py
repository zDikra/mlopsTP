import joblib
import pandas as pd
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API volontairement vulnerable - TP10")

modele = joblib.load("models/model.pkl")

CLE_FAIBLE = "admin"


@app.get("/health")
def health():
    return {"statut": "ok", "version": "vulnerable"}


@app.post("/v1/predict")
def predict(
    donnees: dict,
    x_api_key: str | None = Header(default=None)
):
    if x_api_key != CLE_FAIBLE:
        raise HTTPException(
            status_code=401,
            detail="Cle API incorrecte"
        )

    X = pd.DataFrame([donnees])[
        ["montant", "anciennete", "freq_24h", "nuit"]
    ]

    probabilite = float(modele.predict_proba(X)[0, 1])

    return {
        "fraude": probabilite > 0.5,
        "probabilite": round(probabilite, 4)
    }
