import base64
from fastapi.testclient import TestClient
from app.main import app
from app.config import get_settings

client = TestClient(app)


def test_health_unauthenticated():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_unauthenticated_fails():
    response = client.get("/api/clients")
    assert response.status_code == 401
    assert "WWW-Authenticate" in response.headers


def test_api_authenticated_invalid_credentials_fails():
    auth_header = base64.b64encode(b"wronguser:wrongpass").decode("utf-8")
    response = client.get("/api/clients", headers={"Authorization": f"Basic {auth_header}"})
    assert response.status_code == 401


def test_api_authenticated_valid_credentials_succeeds():
    settings = get_settings()
    credentials = f"{settings.API_BASIC_AUTH_USERNAME}:{settings.API_BASIC_AUTH_PASSWORD}".encode("utf-8")
    auth_header = base64.b64encode(credentials).decode("utf-8")
    response = client.get("/api/clients", headers={"Authorization": f"Basic {auth_header}"})
    assert response.status_code in (200, 404, 422)  # Route reached, not 401
