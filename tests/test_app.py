

from unittest.mock import Mock, patch

import pytest
import requests

from app.app import app, reading_list


@pytest.fixture
def client():
    app.config["TESTING"] = True
    reading_list.clear()

    with app.test_client() as client:
        yield client

    reading_list.clear()


# Test application home page
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["application"] == "BookFinder"

# Test application release identifier
def test_home_release_identifier(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["release"] == "blue"

# Test health endpoint
def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


# Test version endpoint
def test_version(client):
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json["version"] == "1.0.0"


# Test search with missing query
def test_search_without_query(client):
    response = client.get("/api/books/search")
    assert response.status_code == 400
    assert "error" in response.json


# Test adding a book
def test_add_book(client):
    response = client.post(
        "/api/reading-list",
        json={
            "book_id": "OL123W",
            "title": "Learning Python"
        }
    )
    assert response.status_code == 201


# Test viewing reading list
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


# Test updating reading status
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


# Test removing a book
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


# Test successful book search using a mock API response
@patch("app.app.requests.get")
def test_search_books_success(mock_get, client):
    mock_response = Mock()

    mock_response.json.return_value = {
        "docs": [
            {
                "key": "/works/OL123W",
                "title": "Learning Python",
                "author_name": ["Mark Lutz"],
                "first_publish_year": 2023
            }
        ]
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    response = client.get("/api/books/search?q=Python")

    assert response.status_code == 200
    assert response.json["query"] == "Python"
    assert len(response.json["results"]) == 1
    assert response.json["results"][0]["title"] == "Learning Python"
    assert response.json["results"][0]["authors"] == ["Mark Lutz"]

    mock_get.assert_called_once()


# Test external API failure using a mock
@patch(
    "app.app.requests.get",
    side_effect=requests.exceptions.Timeout
)
def test_search_external_api_timeout(mock_get, client):
    response = client.get("/api/books/search?q=Python")

    assert response.status_code == 502
    assert response.json["error"] == "External book service is unavailable"

    mock_get.assert_called_once()


# Lab 6: Reject malformed book identifiers before external requests
@pytest.mark.parametrize(
    ("book_id", "expected_status"),
    [
        ("OL123ABCW", 400),
        ("OL123W/other", 404),
        ("https://example.com", 404),
        ("OLW", 400),
        ("OL123", 400),
    ],
)
def test_get_book_rejects_invalid_identifier(book_id, expected_status, client):
    response = client.get(f"/api/books/{book_id}")

    assert response.status_code == expected_status
    if expected_status == 400:
        assert response.json["error"] == "Invalid book identifier"
