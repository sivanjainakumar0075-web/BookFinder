# BookFinder API Contract

## 1. Overview

BookFinder provides a REST API for searching books, viewing book information, and managing a personal reading list.

**Base URL (local):**

`http://localhost:5000`

**External data source:** Open Library API.

The application uses JSON for API requests and responses.

## 2. Application Home

Returns basic information about the BookFinder application.

**Request:**

```bash
curl http://localhost:5000/
```

**Successful response (200):**

```json
{
  "application": "BookFinder",
  "message": "Welcome to BookFinder API",
  "version": "1.0.0"
}
```

## 3. Health Check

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

## 4. Application Version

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

## 5. Search Books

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

*Note: The example book result is illustrative. Actual results depend on Open Library.*

**Invalid request (400):**

```bash
curl http://localhost:5000/api/books/search
```

**Response:**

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

## 6. Get Book Details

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

*Note: The example values are illustrative. Actual information depends on Open Library.*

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

**External service failure (502):**

```json
{
  "error": "External book service is unavailable"
}
```

## 7. Add a Book to Reading List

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

**Duplicate book (400):**

```json
{
  "error": "Book already exists in reading list"
}
```

## 8. View Reading List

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

## 9. Update Reading Status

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

## 10. Remove a Book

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

**Reading-list entry not found (404):**

```json
{
  "error": "Reading-list entry not found"
}
```

## 11. Error Responses

The application returns appropriate HTTP status codes when requests succeed or errors occur.

| HTTP status | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Book successfully added |
| 400 | Invalid input, invalid book identifier, or duplicate book |
| 404 | Book or reading-list entry not found |
| 502 | External book service unavailable |

## 12. Notes

- All API endpoint responses use JSON.
- Book search uses the Open Library Search API.
- Book details are retrieved from the Open Library Works API.
- External API requests use a 5-second timeout.
- External API request failures are handled without crashing the application.
- The reading list is stored in memory and resets when the application restarts.
- The application listens on `0.0.0.0:5000` inside the container.
- The application version is currently `1.0.0`.


