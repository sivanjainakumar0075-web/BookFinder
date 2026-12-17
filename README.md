# BookFinder
Modern Software Engineering course project - Book Search and Reading Helper.

## 1. Project Overview
BookFinder is a web-based application that allows users to search for books, view book information, and manage a personal reading list.
The application uses the Open Library API to retrieve book information.

## 2. Technologies Used

- Python
- Flask
- Requests
- Pytest
- Docker
- GitHub Actions
- Open Library API

## 3. Main Features

- Search books by title or author.
- View book information.
- Add books to a reading list.
- View the reading list.
- Update reading status.
- Remove books from the reading list.

## 4. Project Structure

```text
BookFinder/
├── app/
│   └── app.py
├── docs/
├── tests/
│   └── test_app.py
├── .github/
│   └── workflows/
│       └── docker.yml
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```


## 5. Installation

To install and run BookFinder locally, follow these steps.

1. Clone the repository:

```bash
git clone https://github.com/sivanjainakumar0075-web/BookFinder.git
```

2. Open the project folder:

```bash
cd BookFinder
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python app/app.py
```

5. Open the application in your browser:

`http://localhost:5000`


## 6. Docker Instructions

To build and run BookFinder using Docker, follow these steps.

1. Build the Docker image:

```bash
docker build -t bookfinder:latest .
```

2. Run the Docker container:

```bash
docker run -d -p 5000:5000 --name bookfinder bookfinder:latest
```

3. Check the application health:

```bash
curl http://localhost:5000/health
```

4. Stop the container:

```bash
docker stop bookfinder
```

## 7. API Endpoints

The BookFinder application provides the following API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application information |
| GET | /health | Health check |
| GET | /version | Application version |
| GET | /api/books/search?q=Harry Potter | Search books |
| GET | /api/books/OL82563W | Get book details |
| POST | /api/reading-list | Add a book |
| GET | /api/reading-list | View reading list |
| PATCH | /api/reading-list/OL82563W | Update reading status |
| DELETE | /api/reading-list/OL82563W | Remove a book |

## 8. Testing Results

The BookFinder application was tested using Pytest and GitHub Actions.

### Python Unit Tests

- Total tests executed: 8
- Tests passed: 8
- Tests failed: 0

### Docker Tests

- Docker image build: Successful
- Docker container startup: Successful
- Health endpoint test: Passed
- Version endpoint test: Passed
  
All automated tests completed successfully.

## 9. Continuous Integration

BookFinder uses GitHub Actions for continuous integration.

The automated workflow is stored in:

`.github/workflows/docker.yml`

The workflow performs the following tasks:

1. Checks out the project repository.
2. Builds the Docker image.
3. Starts the Docker container.
4. Tests the application health endpoint.
5. Tests the application version endpoint.
6. Stops the Docker container.

The workflow was executed successfully on the main branch.

**Result:** All workflow steps passed.

## 10. External API

BookFinder uses the Open Library API to retrieve book information.

API URL:

[Open Library Search API](https://openlibrary.org/search.json)

The application uses this API to:

- Search for books by title or author.
- Retrieve book titles.
- Retrieve author names.
- Retrieve publication years.
- Display book information to users.
  
The application sends HTTP requests to the Open Library service using the Python Requests library.

## 11. Project Documentation

The project documentation is available in the `docs/` folder.

The documentation includes:

- `project-proposal.md` – Project overview, objectives and scope.
- `requirements.md` – Functional and non-functional requirements.
- `architecture.md` – Application architecture and design.
- `requirements-traceability.md` – Requirements traceability.
- `sdlc-plan.md` – Software development life cycle plan.
  
These documents describe the planning, requirements and design of the BookFinder application.
