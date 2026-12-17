# BookFinder – Future Labs Development Plan

## 1. Introduction

BookFinder is a web-based application designed to help users search for books, view book information, and manage their personal reading lists.

The project will be developed further throughout Labs 3, 4, 5, and 6. Each laboratory will introduce additional DevOps, deployment, automation, and security practices while maintaining the existing application functionality and API structure.

## 2. Lab 3 – Infrastructure Automation with Ansible and Docker

The objective of Lab 3 is to automate the deployment of BookFinder using Ansible and Docker.

Planned activities:

- Use Ansible playbooks to automate application deployment.
- Build and configure the BookFinder Docker image.
- Run the application inside a Docker container.
- Configure container networking and application ports.
- Verify that the application is running successfully.
- Test the health and version endpoints.

Expected result:

BookFinder will be deployed automatically using Ansible and Docker instead of relying on manual deployment steps.

## 3. Lab 4 – CI/CD Pipeline and Blue-Green Deployment

The objective of Lab 4 is to implement continuous integration and continuous delivery for BookFinder.

Planned activities:

- Create an automated CI/CD pipeline using GitHub Actions.
- Run automated application tests during the build process.
- Build Docker images for application releases.
- Use versioned Docker images for deployment.
- Implement blue-green deployment.
- Verify application availability after deployment.
- Prepare a rollback strategy if deployment fails.

Expected result:

BookFinder will support automated testing, building, deployment, and safer application updates.

## 4. Lab 5 – Kubernetes Deployment with Kind

The objective of Lab 5 is to deploy BookFinder using Kubernetes in a local Kind cluster.

Planned activities:

- Create a local Kubernetes cluster using Kind.
- Prepare Kubernetes Deployment and Service configuration files.
- Deploy the BookFinder Docker image.
- Configure application replicas and container ports.
- Configure readiness and health checks.
- Expose the application through a Kubernetes Service.
- Verify the application endpoints.

Expected result:

BookFinder will run inside a Kubernetes environment and demonstrate container orchestration and service availability.

## 5. Lab 6 – Application Security and Security Gates

The objective of Lab 6 is to improve the security of BookFinder throughout the development and deployment process.

Planned activities:

- Use Semgrep for static application code analysis.
- Use Trivy to scan Docker images and dependencies.
- Identify security vulnerabilities and configuration problems.
- Review and fix detected security issues.
- Integrate security checks into the CI/CD pipeline.
- Prevent deployment when serious security policy violations are detected.

Expected result:

BookFinder will include automated security checks and improved protection against software vulnerabilities.

## 6. Conclusion

The BookFinder project will evolve from a basic Flask application into an automated, containerized, orchestrated, and security-tested software solution.

The project will maintain its existing REST API contract and core functionality throughout Labs 3–6. This approach will demonstrate the practical application of software engineering, DevOps automation, continuous delivery, Kubernetes, and application security.
