import app as app_module
import pytest


@pytest.fixture
def client():
    app_module.notes.clear()
    app_module.next_id = 1

    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client


def test_get_notes_empty(client):
    response = client.get("/api/notes")

    assert response.status_code == 200
    assert response.json == []


def test_post_note(client):
    response = client.post(
        "/api/notes",
        json={"text": "Buy milk"}
    )

    assert response.status_code == 201
    assert response.json["text"] == "Buy milk"


def test_delete_note(client):
    response = client.post(
        "/api/notes",
        json={"text": "Buy milk"}
    )

    note_id = response.json["id"]

    response = client.delete(f"/api/notes/{note_id}")

    assert response.status_code == 204
    assert client.get("/api/notes").json == []


def test_delete_missing_note(client):
    response = client.delete("/api/notes/999")

    assert response.status_code == 404