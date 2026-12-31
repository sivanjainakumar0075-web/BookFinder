
import logging
import os
import re

import requests
from flask import Flask, jsonify, request

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

OPEN_LIBRARY_URL = "https://openlibrary.org"
API_TIMEOUT = 5
APP_VERSION = os.environ.get("APP_VERSION", "1.0.0")
APP_RELEASE = os.environ.get("APP_RELEASE", "blue")
# Initial application-wide reading list
reading_list = {}

SUPPORTED_STATUSES = ["To Read", "Reading", "Completed"]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "BookFinder",
        "message": "Welcome to BookFinder API",
        "version": APP_VERSION,
        "release": APP_RELEASE
    }), 200


@app.route("/api/books/search", methods=["GET"])
def search_books():
    query = request.args.get("q", "").strip()

    if not query:
        return jsonify({"error": "Search query is required"}), 400

    try:
        response = requests.get(
            f"{OPEN_LIBRARY_URL}/search.json",
            params={"q": query, "limit": 10},
            timeout=API_TIMEOUT
        )
        response.raise_for_status()
        data = response.json()

        results = []
        for book in data.get("docs", []):
            results.append({
                "id": book.get("key", "").split("/")[-1],
                "title": book.get("title"),
                "authors": book.get("author_name", []),
                "publication_year": book.get("first_publish_year")
            })

        return jsonify({
            "query": query,
            "results": results
        }), 200

    except requests.RequestException:
        logger.exception("Open Library search failed")
        return jsonify({
            "error": "External book service is unavailable"
        }), 502


@app.route("/api/books/<book_id>", methods=["GET"])
def get_book(book_id):
    if not re.fullmatch(r"OL[0-9]+W", book_id):
        return jsonify({"error": "Invalid book identifier"}), 400

    try:
        # Fixed Open Library host; book_id is validated against OL<digits>W.
        response = requests.get(  # nosemgrep: python.flask.security.injection.ssrf-requests.ssrf-requests
            f"{OPEN_LIBRARY_URL}/works/{book_id}.json",
            timeout=API_TIMEOUT
        )

        if response.status_code == 404:
            return jsonify({"error": "Book not found"}), 404

        response.raise_for_status()
        book = response.json()

        return jsonify({
            "id": book_id,
            "title": book.get("title"),
            "description": book.get("description"),
            "publication_information": book.get("first_publish_date")
        }), 200

    except requests.RequestException:
        logger.exception("Book information request failed")
        return jsonify({
            "error": "External book service is unavailable"
        }), 502


@app.route("/api/reading-list", methods=["POST"])
def add_book():
    data = request.get_json(silent=True) or {}

    book_id = data.get("book_id")
    title = data.get("title")

    if not book_id or not title:
        return jsonify({
            "error": "book_id and title are required"
        }), 400

    if book_id in reading_list:
        return jsonify({
            "error": "Book already exists in reading list"
        }), 400

    reading_list[book_id] = {
        "book_id": book_id,
        "title": title,
        "status": "To Read"
    }

    return jsonify(reading_list[book_id]), 201


@app.route("/api/reading-list", methods=["GET"])
def get_reading_list():
    return jsonify(list(reading_list.values())), 200


@app.route("/api/reading-list/<book_id>", methods=["PATCH"])
def update_reading_status(book_id):
    if book_id not in reading_list:
        return jsonify({"error": "Reading-list entry not found"}), 404

    data = request.get_json(silent=True) or {}
    status = data.get("status")

    if status not in SUPPORTED_STATUSES:
        return jsonify({
            "error": "Status must be To Read, Reading, or Completed"
        }), 400

    reading_list[book_id]["status"] = status

    return jsonify(reading_list[book_id]), 200


@app.route("/api/reading-list/<book_id>", methods=["DELETE"])
def remove_book(book_id):
    if book_id not in reading_list:
        return jsonify({"error": "Reading-list entry not found"}), 404

    del reading_list[book_id]

    return jsonify({
        "message": "Book removed successfully"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/version", methods=["GET"])
def version():
    return jsonify({
        "application": "BookFinder",
        "version": APP_VERSION
    }), 200


if __name__ == "__main__":
    # Required inside Docker/Kubernetes so the container network can reach Flask.
    app.run(  # nosemgrep: python.flask.security.audit.app-run-param-config.avoid_app_run_with_bad_host
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "5000")),
        debug=False
    )
