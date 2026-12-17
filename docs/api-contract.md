
# BookFinder API Contract

## 1. Overview

BookFinder provides a REST API for searching books and managing a personal reading list.

Base URL (local):

http://localhost:5000

External data source: Open Library API.

## 2. Health Check

**Request**

```bash
curl http://localhost:5000/health
```

**Successful response (200)**

```json
{
  "status": "ok"
}
```

## 3. Application Version

**Request**

```bash
curl http://localhost:5000/version
```

**Successful response (200)**

```json
{
  "application": "BookFinder",
  "version": "1.0.0"
}
```

## 4. Search Books

**Request**

```bash
curl "http://localhost:5000/api/books/search?q=Python"
```

**Successful response (200)**

```json
{
  "query": "Python",
  "results": [
    {
      "id": "OL123W",
      "title": "Learning Python",
      "authors": ["Mark Lutz"],
      "publication_year": 2023
    }
  ]
}
```

The example book result is illustrative; actual results depend on Open Library.

**Invalid request (400)**

```bash
curl http://localhost:5000/api/books/search
```

```json
{
  "error": "Search query is required"
}
```

**External service failure (502)**

```json
{
  "error": "External book service is unavailable"
}
```

## 5. Add a Book to Reading List

**Request**

```bash
curl -X POST http://localhost:5000/api/reading-list \
-H "Content-Type: application/json" \
-d '{"book_id":"OL123W","title":"Learning Python"}'
```

**Successful response (201)**

```json
{
  "book_id": "OL123W",
  "title": "Learning Python",
  "status": "To Read"
}
```

## 6. View Reading List

**Request**

```bash
curl http://localhost:5000/api/reading-list
```

**Successful response (200)**

```json
[
  {
    "book_id": "OL123W",
    "title": "Learning Python",
    "status": "To Read"
  }
]
```

## 7. Update Reading Status

**Request**

```bash
curl -X PATCH http://localhost:5000/api/reading-list/OL123W \
-H "Content-Type: application/json" \
-d '{"status":"Reading"}'
```

**Successful response (200)**

```json
{
  "book_id": "OL123W",
  "title": "Learning Python",
  "status": "Reading"
}
```

Supported statuses:

- To Read
- Reading
- Completed

## 8. Remove a Book

**Request**

```bash
curl -X DELETE http://localhost:5000/api/reading-list/OL123W
```

**Successful response (200)**

```json
{
  "message": "Book removed successfully"
}
```

## 9. Error Responses

| HTTP status | Meaning |
|---|---|
| 400 | Invalid input |
| 404 | Book or reading-list entry not found |
| 502 | External book service unavailable |

## 10. Notes

- All responses use JSON.
- Book search uses the Open Library API.
- External API requests have a 5-second timeout.
- The reading list is stored in memory and resets when the application restarts.
- The application listens on port 5000.
