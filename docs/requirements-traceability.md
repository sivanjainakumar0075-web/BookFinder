
# BookFinder – Requirements Traceability Matrix

## 1. Introduction

This document maps the BookFinder project requirements to their planned application components, verification methods, and course laboratory milestones.

The traceability matrix ensures that every important requirement is implemented and verified throughout the six laboratory assignments.

## 2. Functional Requirements Traceability

| Requirement ID | Requirement | Planned Component | Test / Evidence | Lab |
|---|---|---|---|---|
| FR-01 | Search books by title or author | Book Search API Route | Search API test and curl response | Lab 2 |
| FR-02 | View book information | Book Information Route | Valid and invalid book lookup tests | Lab 2 |
| FR-03 | Add books to reading list | Reading List API | Creation test returning HTTP 201 | Lab 2 |
| FR-04 | View reading list | Reading List API | Test returning saved books as JSON | Lab 2 |
| FR-05 | Update reading status | Reading List API | Status update and invalid status tests | Lab 2 |
| FR-06 | Remove books | Reading List API | Deletion test and HTTP response | Lab 2 |

## 3. Non-Functional Requirements Traceability

| Requirement ID | Requirement | Planned Component / Design | Test / Evidence | Lab |
|---|---|---|---|---|
| NFR-01 | Performance | Flask API and external API timeout configuration | Measure API response time | Lab 2 |
| NFR-02 | Reliability | Error handling and external API integration | Simulate external API failure | Lab 2 |
| NFR-03 | Security | Input validation and security scanning | Semgrep and Trivy scan reports | Lab 6 |
| NFR-04 | Maintainability | Modular application structure and documentation | Code review and test organization | Labs 1–2 |
| NFR-05 | Usability | Consistent JSON response format | API response verification | Lab 2 |
| NFR-06 | Privacy | No personal accounts in MVP | Review application data collection | Lab 2 |

## 4. Operational Requirements Traceability

| Requirement ID | Requirement | Planned Component | Test / Evidence | Lab |
|---|---|---|---|---|
| OR-01 | Health check | GET /health | curl request returns HTTP 200 | Labs 2–5 |
| OR-02 | Version information | GET /version | Version response verification | Labs 2 and 4 |
| OR-03 | Container compatibility | Dockerfile and Flask application | Docker container test on port 5000 | Labs 2–3 |
| OR-04 | Logging and configuration | Application configuration and logging | Review logs and configuration | Labs 2–3 |

## 5. Deployment and Security Traceability

| Requirement | Planned Component | Test / Evidence | Lab |
|---|---|---|---|
| Automated testing | GitHub Actions workflow | Successful automated test run | Lab 4 |
| Container management | Ansible playbooks | Container creation and cleanup | Lab 3 |
| Blue-green deployment | Two application containers and traffic switch | Active version check and rollback | Lab 4 |
| Kubernetes deployment | Kind, Pod, Deployment and Service | Pod readiness and curl response | Lab 5 |
| Source code security | Semgrep | Security scan report and gate result | Lab 6 |
| Container security | Trivy | Image scan report and gate result | Lab 6 |

## 6. Verification Strategy

The requirements will be verified using:

1. Unit tests for application functionality.
2. API tests for HTTP status codes and JSON responses.
3. curl commands for endpoint verification.
4. Docker smoke tests for container execution.
5. GitHub Actions workflow results.
6. Ansible execution results.
7. Kubernetes deployment and health checks.
8. Semgrep and Trivy security scan reports.

## 7. Conclusion

This traceability matrix connects the BookFinder requirements to implementation components, testing evidence, and laboratory milestones.

It will be updated as development progresses so that every requirement can be verified before the final project demonstration.

