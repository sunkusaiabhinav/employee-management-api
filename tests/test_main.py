
from fastapi.testclient import TestClient
from app.main import app, employees

client = TestClient(app)


def setup_function():
    employees.clear()


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Employee Management API"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_employee():
    payload = {
        "id": 1,
        "name": "Abhinav",
        "department": "Engineering",
        "salary": 50000
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 200
    assert response.json()["employee"]["name"] == "Abhinav"


def test_get_employees():
    payload = {
        "id": 1,
        "name": "Abhinav",
        "department": "Engineering",
        "salary": 50000
    }

    client.post("/employees", json=payload)

    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_employee_not_found():
    response = client.get("/employees/999")

    assert response.status_code == 404
