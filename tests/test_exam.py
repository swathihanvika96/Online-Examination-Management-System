from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

admin_token = None
exam_id = None


def login_admin():
    global admin_token

    response = client.post("/api/v1/auth/login", json={
        "email": "admin@gmail.com",
        "password": "admin123"
    })

    admin_token = response.json()["access_token"]


def test_create_exam():
    global exam_id
    login_admin()

    response = client.post(
        "/api/v1/exams/",
        json={
            "title": "Python Test",
            "category": "python",
            "duration": 30,
            "is_active": True
        },
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 200
    exam_id = response.json()["exam"]["id"]


def test_get_exams():
    response = client.get(
        "/api/v1/exams/",
        headers={"Authorization": f"Bearer {admin_token}"}
    )

    assert response.status_code == 200


def test_create_questions():
    for i in range(5):
        response = client.post(
            "/api/v1/questions/",
            json={
                "exam_id": exam_id,
                "question_text": f"Q{i}",
                "option_a": "A",
                "option_b": "B",
                "option_c": "C",
                "option_d": "D",
                "correct_answer": "A"
            },
            headers={"Authorization": f"Bearer {admin_token}"}
        )

        assert response.status_code == 200