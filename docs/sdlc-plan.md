
# BookFinder – Software Development Life Cycle (SDLC) Plan

## 1. Introduction

This document describes the planned Software Development Life Cycle (SDLC) for the BookFinder application.

The project will be developed incrementally through six laboratory assignments in the Modern Software Engineering course.

The SDLC plan covers discovery, planning, architecture, implementation, testing, security, deployment, and maintenance.

## 2. Discovery and Planning

### Planned Activities

- Identify the target users and their needs.
- Define the problem that BookFinder will solve.
- Establish the minimum viable product (MVP).
- Prepare functional and non-functional requirements.
- Research the Open Library Search API.
- Identify project limitations and external dependencies.

### Expected Evidence

- Project proposal.
- Software Requirements Specification.
- Requirements traceability matrix.

### Risks and Mitigation

Risk: The external book API may be unavailable or provide incomplete information.

Mitigation: Use request timeouts, validate API responses, and provide meaningful error messages.

Milestone: Approval of the project scope and requirements.

## 3. Architecture and Design

### Planned Activities

- Design the system architecture.
- Identify application components and their responsibilities.
- Define API routes and JSON response structures.
- Design the data flow between Flask and Open Library.
- Plan application configuration and error handling.
- Prepare the deployment architecture.

### Expected Evidence

- System architecture diagram.
- API interface documentation.
- Architecture design decisions.

### Risks and Mitigation

Risk: Poor architecture may make the application difficult to maintain.

Mitigation: Use modular components and keep application responsibilities clearly separated.

Milestone: Completion and review of the architecture design.

## 4. Implementation

### Planned Activities

- Create the Flask application.
- Implement book search functionality.
- Integrate the Open Library API.
- Implement book information retrieval.
- Implement reading-list operations.
- Add health and version endpoints.
- Organize source code and configuration files.
- Maintain changes using GitHub.

### Expected Evidence

- Application source code.
- API endpoint implementations.
- JSON responses.
- GitHub commit history.

### Risks and Mitigation

Risk: Integration problems or incorrect API responses may affect development.

Mitigation: Implement features incrementally and test each endpoint during development.

Milestone: Completion of the BookFinder MVP.

## 5. Verification and Testing

### Planned Activities

- Write automated unit tests.
- Test API endpoints.
- Verify HTTP status codes.
- Test successful and unsuccessful requests.
- Test external API failure handling.
- Test health and version endpoints.
- Verify Docker container execution.
- Check application response times.

### Expected Evidence

- Automated test results.
- API test results.
- curl command outputs.
- Docker smoke-test results.

### Risks and Mitigation

Risk: Undetected errors may affect the final application.

Mitigation: Run automated tests regularly and fix identified defects before deployment.

Milestone: Successful application testing.

## 6. Security

### Planned Activities

- Validate user input.
- Avoid exposing sensitive information.
- Keep credentials out of the GitHub repository.
- Configure appropriate application logging.
- Integrate Semgrep source-code scanning.
- Integrate Trivy filesystem and container-image scanning.
- Configure security gates in the CI/CD pipeline.
- Document approved security exceptions.

### Expected Evidence

- Semgrep scan results.
- Trivy scan results.
- Security pipeline execution results.
- Documented security decisions.

### Risks and Mitigation

Risk: Vulnerabilities or exposed credentials may compromise the application.

Mitigation: Apply security scanning, protect credentials, investigate findings, and prevent failed security gates from promoting candidate images.

Milestone: Successful security verification.

## 7. Delivery and Deployment

### Planned Activities

- Create a Dockerfile.
- Build and run the application container.
- Prepare Ansible inventory and playbooks.
- Configure GitHub Actions workflows if the GitHub stream is assigned.
- Run automated tests before deployment.
- Implement blue-green deployment.
- Verify traffic switching and rollback.
- Create a Kind Kubernetes cluster.
- Deploy the application using Kubernetes.
- Verify application availability on the assigned shared runner VM.

### Expected Evidence

- Docker build and container execution.
- Ansible execution results.
- GitHub Actions workflow results.
- Blue-green deployment and rollback evidence.
- Kubernetes Pod and Service status.
- Successful curl responses.

### Risks and Mitigation

Risk: Deployment failures, incorrect port assignments, or runner availability problems.

Mitigation: Test locally first, obtain the instructor's assigned host port, use the correct platform runner, and maintain a rollback procedure.

Milestone: Successful deployment and final runner-side verification.

## 8. Operations and Maintenance

### Planned Activities

- Monitor application health.
- Verify the active application version.
- Review application logs.
- Investigate reported errors.
- Maintain application documentation.
- Fix defects and improve existing functionality.
- Keep a cleanup procedure available.
- Plan future improvements.

### Expected Evidence

- Health-check responses.
- Version endpoint responses.
- Application logs.
- Deployment verification.
- Maintenance and improvement notes.

### Risks and Mitigation

Risk: External API changes or future application defects may affect availability.

Mitigation: Monitor application behavior, handle external failures, update dependencies when necessary, and maintain testing and rollback procedures.

Milestone: Stable application operation and completed project demonstration.

## 9. Project Milestones

| Milestone | Planned Deliverable | Course Lab |
|---|---|---|
| M1 | Project proposal, requirements, architecture and SDLC plan | Lab 1 |
| M2 | Working BookFinder application and automated tests | Lab 2 |
| M3 | Docker container and Ansible automation | Lab 3 |
| M4 | GitHub Actions CI/CD and blue-green deployment | Lab 4 |
| M5 | Kubernetes deployment using Kind | Lab 5 |
| M6 | Semgrep and Trivy security integration | Lab 6 |
| M7 | Final presentation and live demonstration | Final delivery |

## 10. Development Approach

BookFinder will follow an incremental development approach.

Each laboratory will extend the same application rather than creating a separate project.

Requirements and architecture will be reviewed before implementation. New features will be developed and tested in small steps.

GitHub will be used for source-code management and version history. The selected CI/CD platform will be used for automated verification and deployment.

## 11. Conclusion

This SDLC plan provides a structured approach for developing BookFinder from initial requirements to final deployment.

By following these phases, the project aims to deliver a functional, testable, maintainable, and secure application that meets the objectives of the Modern Software Engineering course.
