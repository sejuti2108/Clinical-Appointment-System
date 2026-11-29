import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app(":memory:")
    app.config["TESTING"] = True
    return app.test_client()


def test_home_page_loads(client):
    res = client.get("/")
    assert res.status_code == 200


def test_api_register_patient(client):
    res = client.post("/api/patients", json={"name": "Rina", "phone": "01711111111"})
    assert res.status_code == 201
    assert res.get_json()["id"] is not None


def test_api_duplicate_patient_returns_400(client):
    client.post("/api/patients", json={"name": "Rina", "phone": "01711111111"})
    res = client.post("/api/patients", json={"name": "X", "phone": "01711111111"})
    assert res.status_code == 400


def test_api_book_appointment(client):
    res = client.post(
        "/api/appointments",
        json={"patient_id": 1, "doctor_id": 1, "slot": "2026-12-01 10:00"},
    )
    assert res.status_code == 201


def test_api_double_booking_returns_400(client):
    body = {"patient_id": 1, "doctor_id": 1, "slot": "2026-12-01 10:00"}
    client.post("/api/appointments", json=body)
    res = client.post("/api/appointments", json=body)
    assert res.status_code == 400


def test_swagger_docs_available(client):
    res = client.get("/apidocs/")
    assert res.status_code == 200