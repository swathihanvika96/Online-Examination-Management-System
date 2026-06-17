from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_register():
    response = client.post("/api/v1/auth/register", json={
        "name": "Test User",
        "email": "user1@gmail.com",
        "password": "123456"
    })

    assert response.status_code == 200


def test_login_student():
    response = client.post("/api/v1/auth/login", json={
        "email": "user1@gmail.com",
        "password": "123456"
    })

    assert response.status_code == 200
    assert "access_token" in response.json()