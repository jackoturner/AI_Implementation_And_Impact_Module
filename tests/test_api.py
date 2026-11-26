from fastapi.testclient import TestClient

from app.api.main import app


def test_health_check_reports_loaded_model():
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["status"] == "healthy"
    assert response_data["model_loaded"] is True


def test_predict_returns_sentiment_and_score():
    request_data = {
        "review_text": (
            "This game is fantastic. The controls are smooth "
            "and I would recommend it to my friends."
        )
    }

    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json=request_data,
        )

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["sentiment"] in {
        "negative",
        "neutral",
        "positive",
    }
    assert isinstance(
        response_data["decision_score"],
        float,
    )


def test_predict_rejects_short_review_text():
    with TestClient(app) as client:
        response = client.post(
            "/predict",
            json={"review_text": "bad"},
        )

    assert response.status_code == 422