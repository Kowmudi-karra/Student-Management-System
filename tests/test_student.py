from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def setup_user():
    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "testuser2@example.com",
            "password": "123456"
        }
    )
    print("Register:", response.status_code, response.text)


def get_token():
    setup_user()

    response = client.post(
        "/auth/login",
        data={
            "username": "testuser2@example.com",
            "password": "123456"
        }
    )

    print("Login:", response.status_code, response.json())
    assert response.status_code == 200

    return response.json()["access_token"]


def test_get_students_with_token():
    token = get_token()

    response = client.get(
        "/students/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print("Students:", response.status_code)
    print(response.json())

    assert response.status_code == 200


def test_add_student():
    token = get_token()

    response = client.post(
        "/students/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "name": "Kowmudi",
            "age": 22,
            "email": "kowmudi@test.com",
            "course": "Python"
        }
    )

    print("Add Student:", response.status_code)
    print(response.json())

    assert response.status_code == 200


def test_get_student_by_id():
    token = get_token()

    create_response = client.post(
        "/students/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "name": "Ravi",
            "age": 21,
            "email": "ravi123@test.com",
            "course": "Java"
        }
    )

    assert create_response.status_code == 200

    student_id = create_response.json()["id"]

    response = client.get(
        f"/students/{student_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    print("Get Student:", response.status_code)
    print(response.json())

    assert response.status_code == 200
    assert response.json()["id"] == student_id
    assert response.json()["name"] == "Ravi"