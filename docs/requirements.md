
# BookFinder – Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose
This document describes the functional, non-functional, interface, and operational requirements of BookFinder.

### 1.2 Product Scope
BookFinder allows users to search for books, view book information, and manage a personal reading list. It uses the Open Library Search API to retrieve book information.

### 1.3 Intended Users
- Students searching for educational books.
- Readers looking for books by title or author.
- People organizing their reading activities.

## 2. Functional Requirements

### FR-01: Search Books
Requirement: Users shall be able to search for books by title or author.

Acceptance Criteria:
- A valid search returns HTTP 200.
- Results contain book identifiers, titles, and available authors.
- An empty query returns HTTP 400.

Priority: Must.

### FR-02: View Book Information
Requirement: Users shall be able to retrieve information about a selected book.

Acceptance Criteria:
- A valid book identifier returns HTTP 200.
- The response includes available title, author, and publication information.
- An unknown identifier returns HTTP 404.

Priority: Must.

### FR-03: Add Books to Reading List
Requirement: Users shall be able to add a book to their reading list.

Acceptance Criteria:
- A valid request creates a reading-list entry.
- Successful creation returns HTTP 201.
- Invalid input returns HTTP 400.

Priority: Must.

### FR-04: View Reading List
Requirement: Users shall be able to view saved books.

Acceptance Criteria:
- The endpoint returns HTTP 200.
- The response contains a JSON array.
- An empty list returns an empty array.

Priority: Must.

### FR-05: Update Reading Status
Requirement: Users shall be able to update a book's reading status.

Acceptance Criteria:
- Supported statuses are To Read, Reading, and Completed.
- A valid update returns HTTP 200.
- An unsupported status returns HTTP 400.
- An unknown entry returns HTTP 404.

Priority: Must.

### FR-06: Remove Books
Requirement: Users shall be able to remove a book from their reading list.

Acceptance Criteria:
- Removing an existing entry returns HTTP 200.
- Removing a nonexistent entry returns HTTP 404.

Priority: Should.

## 3. Non-Functional Requirements

### NFR-01: Performance
Local reading-list requests should complete within 1 second under normal test conditions. External API requests must have a timeout of no more than 5 seconds.

Priority: Must.

### NFR-02: Reliability
External API failures must produce meaningful JSON error responses without crashing the application.

Priority: Must.

### NFR-03: Security
- Validate user input.
- Do not expose internal stack traces.
- Never commit passwords, tokens, or private credentials.

Priority: Must.

### NFR-04: Maintainability
Use organized application components, automated tests, and documented API behavior.

Priority: Should.

### NFR-05: Usability
Successful and unsuccessful API responses must use clear and consistent JSON structures.

Priority: Must.

### NFR-06: Privacy
The MVP will not collect user passwords or personal profiles. The initial reading list will be application-wide and will not provide individual user accounts.

Priority: Must.

## 4. Interface Requirements

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/books/search?q=python | Search books |
| GET | /api/books/{book_id} | View book information |
| POST | /api/reading-list | Add a book |
| GET | /api/reading-list | View reading list |
| PATCH | /api/reading-list/{book_id} | Update reading status |
| DELETE | /api/reading-list/{book_id} | Remove a book |
| GET | /health | Health check |
| GET | /version | Version information |

### Example successful JSON response

{
  "query": "python",
  "results": [
    {
      "id": "OL12345W",
      "title": "Learning Python",
      "author": "Mark Lutz"
    }
  ]
}

### Example error response

{
  "error": "Search query is required"
}

### HTTP Status Codes
- 200: Successful request.
- 201: Resource created.
- 400: Invalid request.
- 404: Resource not found.
- 500: Internal application error.
- 502: External service failure.
- 503: Application unavailable.

## 5. Operational Requirements

### OR-01: Health Check
GET /health must return HTTP 200 and JSON containing status: "ok" when the application is running.

### OR-02: Version Information
GET /version must return HTTP 200 and identify the application and its version.

### OR-03: Container Compatibility
The application must:
- Listen on 0.0.0.0.
- Use container port 5000.
- Return useful JSON responses.
- Run in Docker.

### OR-04: Logging and Configuration
The application must log important events and errors, use configuration rather than hardcoded secrets, and never log sensitive credentials.

## 6. External Dependencies

Service: Open Library Search API.

Endpoint: https://openlibrary.org/search.json

Purpose: Retrieve book information.

The application must handle timeouts, missing information, and external service failures.

## 7. MVP Limitations

The initial version excludes:
- User registration and login.
- Online purchases and payments.
- E-book downloads.
- Social networking.
- AI-powered recommendations.

## 8. Acceptance Summary

The MVP is accepted when:
1. Users can search for books.
2. Users can retrieve book information.
3. Users can add and remove books.
4. Users can update reading status.
5. API endpoints return valid JSON and appropriate HTTP status codes.
6. Automated tests cover success and error cases.
7. Health and version endpoints work.
8. The application runs in Docker on port 5000.
9. The application is ready for subsequent deployment and security laboratories.

