from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

admin_token = None


def login_admin():
    global admin_token

    response = client.post("/api/v1/auth/login", json={
        "email": "admin@gmail.com",
        "password": "admin123"
    })

    admin_token = response.json()["access_token"]


def test_create_student():
    login_admin()

    response = client.post(
        "/api/v1/students/",
        json={
            "name": "Student One",
            "email": "student1@gmail.com",
            "password": "123456"
        },
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 200


def test_get_students():
    response = client.get(
        "/api/v1/students/",
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 200