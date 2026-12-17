

# BookFinder API Contract

## 1. Overview

BookFinder provides a REST API for searching books, viewing book information, and managing a personal reading list.

**Base URL (local):**

`http://localhost:5000`

**External data source:** Open Library API.

## 2. Health Check

Checks whether the application is running.

**Request:**

```bash
curl http://localhost:5000/health
```

**Successful response (200):**

```json
{
  "status": "ok"
}
```

## 3. Application Version

Returns the application name and version.

**Request:**

```bash
curl http://localhost:5000/version
```

**Successful response (200):**

```json
{
  "application": "BookFinder",
  "version": "1.0.0"
}
```

## 4. Search Books

Searches for books using a title or author name.

**Request:**

```bash
curl "http://localhost:5000/api/books/search?q=Python"
```

**Successful response (200):**

```json
{
  "query": "Python",
  "results": [
    {
      "id": "OL123W",
      "title": "Learning Python",
      "authors": [
        "Mark Lutz"
      ],
      "publication_year": 2023
    }
  ]
}
```

The example book result is illustrative. Actual results depend on Open Library.

**Invalid request (400):**

```bash
curl http://localhost:5000/api/books/search
```

Response:

```json
{
  "error": "Search query is required"
}
```

**External service failure (502):**

```json
{
  "error": "External book service is unavailable"
}
```

## 5. Get Book Details

Retrieves detailed information about a book using its Open Library work ID.

**Request:**

```bash
curl http://localhost:5000/api/books/OL82563W
```

**Successful response (200):**

```json
{
  "id": "OL82563W",
  "title": "Example Book",
  "description": "Book description",
  "publication_information": "Example publication date"
}
```

The example values are illustrative.

**Invalid book identifier (400):**

```json
{
  "error": "Invalid book identifier"
}
```

**Book not found (404):**

```json
{
  "error": "Book not found"
}
```

## 6. Add a Book to Reading List

Adds a book to the personal reading list.

**Request:**

```bash
curl -X POST http://localhost:5000/api/reading-list \
-H "Content-Type: application/json" \
-d '{"book_id":"OL123W","title":"Learning Python"}'
```

**Successful response (201):**

```json
{
  "book_id": "OL123W",
  "title": "Learning Python",
  "status": "To Read"
}
```

**Invalid request (400):**

```json
{
  "error": "book_id and title are required"
}
```

## 7. View Reading List

Returns all books currently stored in the reading list.

**Request:**

```bash
curl http://localhost:5000/api/reading-list
```

**Successful response (200):**

```json
[
  {
    "book_id": "OL123W",
    "title": "Learning Python",
    "status": "To Read"
  }
]
```

## 8. Update Reading Status

Updates the reading status of an existing book.

**Request:**

```bash
curl -X PATCH http://localhost:5000/api/reading-list/OL123W \
-H "Content-Type: application/json" \
-d '{"status":"Reading"}'
```

**Successful response (200):**

```json
{
  "book_id": "OL123W",
  "title": "Learning Python",
  "status": "Reading"
}
```

**Supported statuses:**

- To Read
- Reading
- Completed

**Invalid status (400):**

```json
{
  "error": "Status must be To Read, Reading, or Completed"
}
```

**Reading-list entry not found (404):**

```json
{
  "error": "Reading-list entry not found"
}
```

## 9. Remove a Book

Removes a book from the reading list.

**Request:**

```bash
curl -X DELETE http://localhost:5000/api/reading-list/OL123W
```

**Successful response (200):**

```json
{
  "message": "Book removed successfully"
}
```

## 10. Error Responses

| HTTP status | Meaning |
|---|---|
| 400 | Invalid input or book identifier |
| 404 | Book or reading-list entry not found |
| 502 | External book service unavailable |

## 11. Notes

- All API responses use JSON.
- Book search uses the Open Library Search API.
- Book details are retrieved from the Open Library Works API.
- External API requests use a 5-second timeout.
- External API errors are handled without crashing the application.
- The reading list is stored in memory and resets when the application restarts.
- The application listens on `0.0.0.0:5000` inside the container.
- The application version is currently `1.0.0`.


