import os

import pytest
from fastapi.testclient import TestClient

import api.main_securisee as securite

client = TestClient(securite.app)

TRANSACTION = {
    "montant": 1800,
    "anciennete": 30,
    "freq_24h": 4,
    "nuit": 1
}


@pytest.fixture(autouse=True)
def nettoyer_limiteur():
    with securite.verrou:
        securite.historique.clear()

    yield

    with securite.verrou:
        securite.historique.clear()


def test_sans_cle():
    r = client.post("/v1/predict", json=TRANSACTION)
    assert r.status_code == 401


def test_mauvaise_cle():
    r = client.post(
        "/v1/predict",
        json=TRANSACTION,
        headers={"X-API-Key": "mauvaise_cle"}
    )
    assert r.status_code == 401


def test_bonne_cle():
    cle = os.environ["API_KEY"]

    r = client.post(
        "/v1/predict",
        json=TRANSACTION,
        headers={"X-API-Key": cle}
    )

    assert r.status_code == 200
    assert r.json()["probabilite"] == 0.6738


def test_donnees_invalides():
    cle = os.environ["API_KEY"]

    r = client.post(
        "/v1/predict",
        json={**TRANSACTION, "montant": -5},
        headers={"X-API-Key": cle}
    )

    assert r.status_code == 422


def test_limitation_requetes(monkeypatch):
    cle = os.environ["API_KEY"]
    monkeypatch.setattr(securite, "LIMITE_PAR_MINUTE", 2)

    entetes = {"X-API-Key": cle}

    codes = [
        client.get("/v1/model-info", headers=entetes).status_code
        for _ in range(3)
    ]

    assert codes == [200, 200, 429]
