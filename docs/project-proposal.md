
# BookFinder – Project Proposal

## 1. Project Name

BookFinder – Book Search and Reading Helper.

## 2. Intended Users

The intended users of BookFinder are:

- Students searching for educational and academic books.
- Readers looking for books by title or author.
- People who want to organize their personal reading activities.

## 3. Problem Statement

Readers often spend time searching different websites to find useful books and book information. They may also find it difficult to keep track of books they want to read, are currently reading, or have completed.

BookFinder aims to provide a simple application where users can search for books, view available information, and manage a reading list in one place.

## 4. Proposed Value

BookFinder will provide the following benefits:

- Faster book discovery through title and author searches.
- Access to book titles, authors, and publication information.
- A simple reading-list management system.
- The ability to track reading progress.
- A consistent JSON API that can be tested and deployed.

## 5. Main Application Features

The application will provide:

1. Search for books by title or author.
2. View information about a selected book.
3. Add books to a reading list.
4. View saved books.
5. Update reading status.
6. Remove books from the reading list.
7. Check application health and version.

## 6. Data and Data Sources

BookFinder will use the Open Library Search API to retrieve external book information.

API endpoint:

https://openlibrary.org/search.json

The application will retrieve available information such as:

- Book title.
- Author name.
- Publication year.
- Book identifier.

Reading-list information will be stored locally by the application in the initial MVP.

The application will not require a paid or authenticated external API.

## 7. Minimum Viable Product (MVP)

The first version of BookFinder will include:

- A Flask backend application.
- Book search functionality.
- Book information retrieval.
- Reading-list management.
- Reading status updates.
- JSON API responses.
- Health and version endpoints.
- Automated tests.
- Docker compatibility on port 5000.

## 8. Project Scope

### In Scope

- Searching books using the Open Library API.
- Retrieving available book information.
- Managing an application-wide reading list.
- Validating API requests.
- Handling external API failures.
- Running automated tests.
- Preparing the application for containerization and deployment.

### Out of Scope

The initial MVP will not include:

- User registration and login.
- Individual user profiles.
- Online book purchases.
- Payment functionality.
- E-book downloads.
- Social networking features.
- AI-powered book recommendations.

## 9. Proposed Technology

The planned technologies are:

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | Backend web framework |
| Open Library API | External book information |
| JSON | API response format |
| GitHub | Source code and version control |
| Docker | Application containerization |
| Ansible | Container automation |
| GitHub Actions | Planned CI/CD workflow, subject to course requirements |
| Kind / Kubernetes | Deployment testing |
| Semgrep | Source code security scanning |
| Trivy | Dependency and container security scanning |

## 10. Project Success Criteria

The project will be considered successful when:

1. Users can search for books.
2. Users can retrieve book information.
3. Users can manage a reading list.
4. Reading status can be updated.
5. API endpoints return appropriate HTTP status codes.
6. Automated tests verify the main application features.
7. Health and version endpoints work correctly.
8. The application runs in a Docker container on port 5000.
9. The application can be deployed and verified through the later course laboratories.

## 11. Conclusion

BookFinder is a small and practical application designed to simplify book discovery and reading-list management.

The project provides a suitable foundation for applying requirements engineering, software architecture, implementation, automated testing, containerization, CI/CD, deployment, and security practices throughout the Modern Software Engineering course.

