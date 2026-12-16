
# BookFinder – System Architecture

## 1. Architecture Overview

BookFinder is a Book Search and Reading Helper application. It allows users to search for books, retrieve book information, and manage a reading list.

The application will use Python Flask as its backend framework and the Open Library Search API as its external book data source.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    U["User / Browser / curl"]
    API["Flask Application"]
    SEARCH["Book Search API Route"]
    INFO["Book Information Route"]
    LIST["Reading List API Routes"]
    EXT["Open Library Search API"]
    DATA["Reading List Storage"]
    HEALTH["Health and Version Routes"]
    TEST["Automated Tests"]
    DOCKER["Docker Container"]
    CI["GitHub Actions"]
    ANSIBLE["Ansible Automation"]
    K8S["Kubernetes using Kind"]
    SEC["Semgrep and Trivy"]

    U --> API
    API --> SEARCH
    API --> INFO
    API --> LIST
    API --> HEALTH
    SEARCH --> EXT
    INFO --> EXT
    LIST --> DATA
    TEST --> API
    CI --> TEST
    CI --> SEC
    CI --> DOCKER
    ANSIBLE --> DOCKER
    DOCKER --> K8S
```

## 3. System Components

### 3.1 User / API Client

Users interact with BookFinder through a browser or curl commands by sending HTTP requests.

### 3.2 Flask Application

The Flask backend receives requests, validates input, executes application logic, and returns JSON responses.

### 3.3 Book Search Route

Receives a search query and retrieves matching books from the Open Library API.

### 3.4 Book Information Route

Provides information about a selected book using its identifier.

### 3.5 Reading List Component

Allows users to add books, view saved books, update reading status, and remove entries.

### 3.6 Reading List Storage

Stores reading-list entries. The initial MVP will use simple local application storage. Persistent storage can be considered as a future improvement.

### 3.7 Open Library API

Provides external book information, including titles, authors, and publication details when available.

### 3.8 Health and Version Routes

The health endpoint checks application availability. The version endpoint identifies the running application version.

### 3.9 Automated Tests

Automated tests verify application functionality, input validation, error handling, and health endpoints.

### 3.10 Docker Container

Packages the Flask application and dependencies into a container. The application will listen on 0.0.0.0 and container port 5000.

### 3.11 GitHub Actions

Automates testing, image building, security checks, and delivery workflows, subject to the instructor's selected GitHub workflow.

### 3.12 Ansible Automation

Ansible playbooks will automate container preparation, execution, and cleanup.

### 3.13 Kubernetes using Kind

Kind provides a local Kubernetes environment for application deployment and verification.

### 3.14 Security Tools

Semgrep checks source code, while Trivy scans project files and container images.

## 4. Data Flow

1. A user sends a book search request.
2. Flask receives and validates the request.
3. The search component contacts Open Library.
4. Open Library returns book information in JSON format.
5. Flask processes the response and returns JSON to the user.
6. Reading-list operations manage saved book entries.
7. Automated tests verify application behavior.
8. Deployment tools package and deploy the application.

## 5. External API Dependency

Service: Open Library Search API

Endpoint:
https://openlibrary.org/search.json

Purpose: Retrieve book information using search queries.

Potential risks:
- External API downtime.
- Network timeouts.
- Missing book information.
- Changes in API behavior.

Mitigation:
- Configure request timeouts.
- Handle external service errors.
- Validate API responses.
- Return meaningful JSON error messages.

## 6. Important Design Decisions

- Flask will be used as the backend framework.
- JSON will be the standard API response format.
- Open Library will provide external book data.
- The application will use a modular structure.
- Docker will provide a consistent execution environment.
- GitHub Actions will automate verification and delivery where assigned.
- Ansible will automate container management.
- Semgrep and Trivy will provide security checks.
- Kubernetes with Kind will support deployment testing.
- The application will listen on 0.0.0.0:5000.

## 7. Deployment Architecture

The same BookFinder application will be developed throughout the six laboratories.

The planned deployment process is:

1. Develop and test the application.
2. Build the Docker image.
3. Use Ansible to manage the container.
4. Run automated tests through the selected CI/CD workflow.
5. Perform blue-green deployment.
6. Deploy the application to Kubernetes using Kind.
7. Perform security scans using Semgrep and Trivy.
8. Verify the final application using HTTP requests.

