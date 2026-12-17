# BookFinder

Modern Software Engineering course project - Book Search and Reading Helper.

## 1. Project Overview

BookFinder is a web-based application that allows users to search for books, view book information, and manage a personal reading list.

The application uses the Open Library API to retrieve book information.

The project is developed using Python and Flask and follows software engineering and DevOps practices.

## 2. Technologies Used

- Python
- Flask
- Requests
- Pytest
- Docker
- GitHub Actions
- Open Library API
- Git and GitHub

## 3. Main Features

- Search books by title or author.
- View book information.
- Add books to a reading list.
- View the reading list.
- Update reading status.
- Remove books from the reading list.
- Validate API requests.
- Handle external API failures.
- Provide application health and version information.

## 4. Project Structure

```text
BookFinder/
├── app/
│   ├── README.md
│   └── app.py
├── docs/
│   ├── project-proposal.md
│   ├── requirements.md
│   ├── architecture.md
│   ├── requirements-traceability.md
│   ├── sdlc-plan.md
│   ├── api-contract.md
│   └── future-labs-plan.md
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

### Step 1: Clone the repository

```bash
git clone https://github.com/sivanjainakumar0075-web/BookFinder.git
```

### Step 2: Open the project folder

```bash
cd BookFinder
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Start the application

```bash
python app/app.py
```

### Step 5: Open the application

Open the following address in your browser:

`http://localhost:5000`

## 6. Docker Instructions

To build and run BookFinder using Docker, follow these steps.

### Step 1: Build the Docker image

```bash
docker build -t bookfinder:latest .
```

### Step 2: Run the Docker container

```bash
docker run -d -p 5000:5000 --name bookfinder bookfinder:latest
```

### Step 3: Check application health

```bash
curl http://localhost:5000/health
```

### Step 4: Check application version

```bash
curl http://localhost:5000/version
```

### Step 5: Stop the container

```bash
docker stop bookfinder
```

## 7. API Endpoints

The BookFinder application provides the following REST API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health check |
| GET | `/version` | Application version |
| GET | `/api/books/search?q=Harry%20Potter` | Search books |
| GET | `/api/books/OL82563W` | Get book details |
| POST | `/api/reading-list` | Add a book |
| GET | `/api/reading-list` | View reading list |
| PATCH | `/api/reading-list/OL82563W` | Update reading status |
| DELETE | `/api/reading-list/OL82563W` | Remove a book |

For detailed API requests, example responses, and error codes, see `docs/api-contract.md`.

## 8. Testing Results

The BookFinder application was tested using Pytest and GitHub Actions.

### Python Unit Tests

- Total tests executed: 10
- Tests passed: 10
- Tests failed: 0

The tests cover:

1. Application home endpoint.
2. Health endpoint.
3. Version endpoint.
4. Search input validation.
5. Adding a book.
6. Viewing the reading list.
7. Updating reading status.
8. Removing a book.
9. Successful book search using a mocked API response.
10. External API timeout handling using a mock.

### Docker Tests

- Docker image build: Successful.
- Docker container startup: Successful.
- Health endpoint test: Passed.
- Version endpoint test: Passed.

All 10 Python unit tests passed, and the Docker build and container verification completed successfully through GitHub Actions.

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

External API requests use a timeout to prevent the application from waiting indefinitely for a response.

## 11. Project Documentation

The project documentation is available in the `docs/` folder.

The documentation includes:

- `project-proposal.md` – Project overview, objectives and scope.
- `requirements.md` – Functional and non-functional requirements.
- `architecture.md` – Application architecture and design.
- `requirements-traceability.md` – Requirements traceability.
- `sdlc-plan.md` – Software development life cycle plan.
- `api-contract.md` – REST API endpoints, requests, responses and error codes.
- `future-labs-plan.md` – Planned development and improvements for Labs 3, 4, 5 and 6.

These documents describe the planning, requirements, architecture, API design and future development of the BookFinder application.

## 12. Future Development

BookFinder will be extended through the following laboratory assignments:

- **Lab 3:** Infrastructure automation using Ansible and Docker.
- **Lab 4:** Continuous integration and delivery with blue-green deployment.
- **Lab 5:** Kubernetes deployment using Kind.
- **Lab 6:** Application security analysis using Semgrep and Trivy.

The application will maintain its existing REST API contract and core functionality throughout these future development stages.

## 13. Project Limitations

- The reading list is stored in memory and resets when the application restarts.
- User authentication and profiles are not included.
- Book information depends on the availability of the Open Library API.
- The application is currently designed as a minimum viable product.

## 14. Project Conclusion

BookFinder demonstrates the practical application of software engineering principles through the development of a book search and reading-list application.

The project includes requirements documentation, system architecture, REST API implementation, automated testing, Docker containerization, and continuous integration.

Future laboratory assignments will extend the application with infrastructure automation, CI/CD deployment, Kubernetes orchestration, and security testing.


## 15. Lab 3: Build and Run BookFinder with Ansible and Docker

### Environment
- Operating System: Windows with WSL 2 (Ubuntu)
- Docker Engine: 29.1.3
- Ansible Core: 2.20.1
- Docker image: `bookfinder:1.0.0`
- Container name: `ansible_jbsivan_bookfinder`
- Host port: 5000
- Container port: 5000

### Ansible Files
- `ansible/inventory/local.ini` - Local Ubuntu inventory.
- `ansible/playbooks/deploy.yml` - Builds the Docker image and starts the BookFinder container.
- `ansible/playbooks/cleanup.yml` - Stops and removes the BookFinder container.

### Commands Used

Check deployment syntax:

```bash
ansible-playbook -i ansible/inventory/local.ini ansible/playbooks/deploy.yml --syntax-check


Press **Enter**.

### Step 2 — Add the remaining text

Copy and paste this into the same terminal:

```text
Deploy the application:

`ansible-playbook -i ansible/inventory/local.ini ansible/playbooks/deploy.yml`

Check the running container:

`docker ps`

Verify the application:

`curl http://127.0.0.1:5000/`
`curl http://127.0.0.1:5000/health`
`curl http://127.0.0.1:5000/version`

Test redeployment:

`ansible-playbook -i ansible/inventory/local.ini ansible/playbooks/deploy.yml`

The second deployment completed with `changed=0`, confirming idempotent behavior.

Clean up the container:

`ansible-playbook -i ansible/inventory/local.ini ansible/playbooks/cleanup.yml`

### Results

- Docker image built successfully.
- BookFinder container started successfully.
- Home, health and version endpoints returned successful responses.
- Repeated deployment did not create duplicate containers.
- Cleanup playbook successfully stopped and removed the container.
- Final deployment was successful, and the health endpoint returned `{"status":"ok"}`.

**Note:** This laboratory was completed using a local Ubuntu environment inside WSL 2. Port 5000 was selected for local testing, not a shared course runner.

