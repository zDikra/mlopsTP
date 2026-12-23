import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict

app = FastAPI(title="API Fraude - Version lente")


class Transaction(BaseModel):
    model_config = ConfigDict(extra="forbid")

    montant: float = Field(gt=0, le=1_000_000)
    anciennete: int = Field(ge=0, le=600)
    freq_24h: int = Field(ge=0, le=500)
    nuit: int = Field(ge=0, le=1)


@app.get("/health")
def health():
    return {"statut": "ok"}


@app.post("/v1/predict")
def predict(t: Transaction):
    # Version volontairement lente :
    # le modele est recharge a chaque requete.
    modele = joblib.load("models/model.pkl")

    X = pd.DataFrame([t.model_dump()])
    probabilite = float(modele.predict_proba(X)[0, 1])

    return {
        "fraude": probabilite > 0.5,
        "probabilite": round(probabilite, 4)
    }
