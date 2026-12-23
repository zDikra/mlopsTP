from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

TRANSACTION = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["modele_charge"] is True


def test_model_info():
    r = client.get("/v1/model-info")
    assert r.status_code == 200
    assert r.json()["version_modele"] == "1.0.0"


def test_prediction_valide():
    r = client.post("/v1/predict", json=TRANSACTION)
    assert r.status_code == 200
    assert r.json()["probabilite"] == 0.6738
    assert r.json()["fraude"] is True


def test_montant_invalide():
    r = client.post(
        "/v1/predict",
        json={**TRANSACTION, "montant": -5}
    )
    assert r.status_code == 422


def test_champ_interdit():
    r = client.post(
        "/v1/predict",
        json={**TRANSACTION, "pays": "MA"}
    )
    assert r.status_code == 422
