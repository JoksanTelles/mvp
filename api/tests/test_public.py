from fastapi.testclient import TestClient
from app.main import app

c = TestClient(app)

def test_home_platform_ok():
    r = c.get("/", headers={"host":"platform.localhost"})
    assert r.status_code == 200
    assert "<title>Crea sitios con tu dominio" in r.text

def test_home_pagina_uno_ok():
    r = c.get("/", headers={"host":"pagina-uno.localhost"})
    assert r.status_code == 200
    assert "<title>Página Uno" in r.text

def test_features_products_ok():
    r = c.get("/features/products", headers={"host":"platform.localhost"})
    assert r.status_code == 200
    assert "Checkout simple" in r.text
