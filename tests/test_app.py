
import pytest
from app.app import app, reading_list


@pytest.fixture
def client():
    app.config["TESTING"] = True
    reading_list.clear()

    with app.test_client() as client:
        yield client

    reading_list.clear()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["application"] == "BookFinder"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_version(client):
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json["version"] == "1.0.0"


def test_search_without_query(client):
    response = client.get("/api/books/search")
    assert response.status_code == 400


def test_add_book(client):
    response = client.post(
        "/api/reading-list",
        json={
            "book_id": "OL123W",
            "title": "Learning Python"
        }
    )
    assert response.status_code == 201


def test_view_reading_list(client):
    client.post(
        "/api/reading-list",
        json={
            "book_id": "OL123W",
            "title": "Learning Python"
        }
    )

    response = client.get("/api/reading-list")
    assert response.status_code == 200
    assert len(response.json) == 1


def test_update_reading_status(client):
    client.post(
        "/api/reading-list",
        json={
            "book_id": "OL123W",
            "title": "Learning Python"
        }
    )

    response = client.patch(
        "/api/reading-list/OL123W",
        json={"status": "Reading"}
    )

    assert response.status_code == 200
    assert response.json["status"] == "Reading"


def test_remove_book(client):
    client.post(
        "/api/reading-list",
        json={
            "book_id": "OL123W",
            "title": "Learning Python"
        }
    )

    response = client.delete("/api/reading-list/OL123W")
    assert response.status_code == 200

