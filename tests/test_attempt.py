from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

student_token = None
attempt_id = None
exam_id = 1   # assuming created in test_exam


def login_student():
    global student_token

    response = client.post("/api/v1/auth/login", json={
        "email": "student1@gmail.com",
        "password": "123456"
    })

    student_token = response.json()["access_token"]


def test_start_attempt():
    global attempt_id
    login_student()

    response = client.post(
        "/api/v1/attempts/start",
        json={
            "student_id": 1,
            "exam_id": exam_id
        },
        headers={"Authorization": f"Bearer {student_token}"}
    )

    assert response.status_code == 200
    attempt_id = response.json()["attempt"]["id"]


def test_submit_attempt():
    response = client.post(
        "/api/v1/attempts/submit",
        json={
            "attempt_id": attempt_id,
            "answers": {
                "1": "A",
                "2": "A",
                "3": "A",
                "4": "A",
                "5": "A"
            }
        },
        headers={"Authorization": f"Bearer {student_token}"}
    )

    assert response.status_code == 200


def test_get_attempt():
    response = client.get(
        f"/api/v1/attempts/{attempt_id}",
        headers={"Authorization": f"Bearer {student_token}"}
    )

    assert response.status_code == 200