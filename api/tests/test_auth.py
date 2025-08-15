from fastapi.testclient import TestClient
from app.main import app

c = TestClient(app, headers={"host": "platform.localhost"})

def test_login_and_me():
    r = c.post("/api/auth/login", json={"username":"admin","password":"admin123"})
    assert r.status_code == 200

    c.cookies.set("session", r.cookies.get("session"), domain="platform.localhost")

    me = c.get("/api/auth/me")
    assert me.status_code == 200
