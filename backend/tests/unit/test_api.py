from fastapi.testclient import TestClient

from src.api.main import app


def test_health_endpoint():
    response = TestClient(app).get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_unknown_meeting_returns_404():
    response = TestClient(app).get("/api/v1/meetings/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404


def test_upload_queues_meeting_and_returns_accepted(monkeypatch):
    from src.api.v1.endpoints.meetings import meeting_pipeline

    monkeypatch.setattr(meeting_pipeline, "run", lambda meeting_id: None)
    response = TestClient(app).post(
        "/api/v1/meetings/analyze",
        data={"language": "fa", "glossary": "هوش مصنوعی"},
        files={"file": ("api-test.wav", b"test-audio-bytes", "audio/wav")},
    )
    assert response.status_code == 202
    payload = response.json()["meeting"]
    assert payload["status"] == "queued"
    meeting_id = payload["id"]
    assert TestClient(app).get(f"/api/v1/meetings/{meeting_id}").status_code == 200
    assert TestClient(app).delete(f"/api/v1/meetings/{meeting_id}").status_code == 204
