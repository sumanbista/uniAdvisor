from fastapi.testclient import TestClient

from backend.app.main import app


def test_health_endpoint_is_lightweight_and_ok() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_production_frontend_cors_preflight_is_allowed() -> None:
    origin = "https://ask-uniadvisor.vercel.app"

    with TestClient(app) as client:
        response = client.options(
            "/rag/ask",
            headers={
                "Origin": origin,
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type",
            },
        )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == origin
