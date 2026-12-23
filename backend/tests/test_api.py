from fastapi.testclient import TestClient

from app.main import app


def get_client():
    return TestClient(app)


def test_health_ok():
    client = get_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"ok": True}


def test_search_vehicles_empty():
    client = get_client()
    r = client.get("/vehicles")
    assert r.status_code == 200
    assert r.json() == []


def test_reviews_empty_for_unknown_vehicle():
    client = get_client()
    r = client.get("/vehicles/999999/reviews")
    # Endpoint returns [] when no reviews (and vehicle may not exist in test DB)
    assert r.status_code == 200
    assert r.json() == []

