# CyberIncident Tracker

![Verified Tests](https://img.shields.io/badge/Verified_Tests-12%2F12_passed-brightgreen)
![GitLab CI](https://img.shields.io/badge/GitLab_CI-4%2F4_jobs_passed-brightgreen)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Kubernetes](https://img.shields.io/badge/Kubernetes-Deployed-blue)
![React](https://img.shields.io/badge/Frontend-React-61DAFB)
![Python](https://img.shields.io/badge/Backend-Python-3776AB)

A containerized cybersecurity incident management application designed to demonstrate full-stack development, secure programming practices, container orchestration and DevOps automation.

The application provides a centralized platform for recording, monitoring, classifying and managing simulated cybersecurity incidents through both a graphical user interface (GUI) and a command-line interface (CLI).

## Features

- Interactive React dashboard with real-time statistics upon data refresh
- Incident reporting and severity classification
- Incident search and filtering
- Incident lifecycle management: Open, Investigating and Resolved
- Python command-line interface
- RESTful API with FastAPI
- Persistent SQLite database
- Input validation and parameterized SQL queries
- Docker containerization
- Kubernetes orchestration, health probes and persistent storage
- Automated testing and container builds through GitLab CI

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, JavaScript, HTML, CSS, Vite |
| Backend | Python, FastAPI, Uvicorn |
| Database | SQLite |
| CLI | Python, argparse, Requests |
| Web Server | Nginx |
| Containerization | Docker, Docker Compose |
| Orchestration | Kubernetes, Minikube |
| DevOps | GitLab CI |
| Testing | Pytest, Oxlint |
| Development Environment | Kali Linux, VirtualBox |
| Version Control | Git, GitLab |

## Application Screenshots

### React Dashboard

The graphical interface provides incident statistics, severity indicators, search functionality and incident status management.

![React Dashboard](docs/screenshots/dashboard.png)

### Command-Line Interface

The Python CLI communicates with the same REST API as the graphical interface, allowing incidents to be managed directly from a terminal.

![Command-Line Interface](docs/screenshots/cli.png)

### Kubernetes Deployment

The frontend and backend run as separate Kubernetes deployments with internal services, health probes and persistent database storage.

![Kubernetes Deployment](docs/screenshots/kubernetes.png)

### GitLab Continuous Integration

The automated pipeline validates the backend, checks frontend code quality and builds the application and its Docker images.

![GitLab Pipeline](docs/screenshots/pipeline.png)

## System Architecture

```mermaid
flowchart TD
    User[User] --> GUI[React GUI]
    User --> CLI[Python CLI]
    GUI --> Nginx[Nginx Reverse Proxy]
    Nginx --> API[FastAPI REST API]
    CLI --> API
    API --> DB[(SQLite Database)]
    DB --- PVC[Persistent Volume Claim]
```

The application follows a layered architecture that separates the presentation layer, application logic and data persistence. Both user interfaces communicate with a shared REST API, ensuring consistent access to incident records.

## Installation

### Prerequisites

- Git
- Python 3.13
- Docker
- Docker Compose
- Kubernetes CLI (kubectl)
- Minikube

### Clone the Repository

```bash
git clone https://gitlab.com/student-group3651649/cyberincidenttracker.git
cd cyberincidenttracker
```

### Run with Docker Compose

```bash
docker compose up --build -d
docker compose ps
```

Access the application:

- Dashboard: http://localhost:8080
- API documentation: http://localhost:8000/docs
- API health check: http://localhost:8000/api/health

Stop the application:

```bash
docker compose down
```

Incident records are preserved in a Docker named volume.

## Kubernetes Deployment

Stop Docker Compose before starting the Kubernetes deployment to avoid port conflicts.

```bash
docker compose down
minikube start --driver=docker --cpus=2 --memory=4096
```

Build the application images:

```bash
docker compose build
```

Load the images into Minikube:

```bash
minikube image load cyberincident-backend:1.0
minikube image load cyberincident-frontend:1.0
```

Deploy the application:

```bash
kubectl apply -f k8s/
kubectl rollout status deployment/backend
kubectl rollout status deployment/frontend
```

Verify the deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
kubectl get pvc
```

Expose the frontend and backend using separate terminals:

```bash
kubectl port-forward service/frontend 8080:80
```

```bash
kubectl port-forward service/backend 8000:8000
```

The application is available at http://localhost:8080.

The Kubernetes deployment uses a Persistent Volume Claim to preserve SQLite records across backend pod replacements.

## Command-Line Interface

Create a Python virtual environment and install the dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
```

Check API availability:

```bash
python cli.py health
```

List incidents:

```bash
python cli.py list
```

Create an incident:

```bash
python cli.py add \
  --title "Suspicious email attachment" \
  --description "Simulated phishing incident" \
  --category "Phishing" \
  --severity "High"
```

View incident details:

```bash
python cli.py view 1
```

Update incident status:

```bash
python cli.py update 1 --status Investigating
```

## REST API

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Check API availability |
| GET | /api/incidents | Retrieve all incidents |
| GET | /api/incidents/{id} | Retrieve a specific incident |
| POST | /api/incidents | Create an incident |
| PATCH | /api/incidents/{id} | Update incident status |

Interactive API documentation is available through FastAPI Swagger UI at http://localhost:8000/docs.

## Automated Testing

Run the backend test suite:

```bash
python -m pytest tests/ -v
```

The project includes 12 automated tests covering:

- API availability
- Empty database handling
- Incident creation and retrieval
- Incident status updates
- Invalid severity and status values
- Missing incident handling
- Required field validation
- SQL injection input handling

All 12 automated backend tests passed during local and GitLab CI execution.

## DevOps Pipeline

```mermaid
flowchart TD
    Push[Git Push] --> Tests[Backend Tests]
    Push --> Lint[Frontend Lint]
    Tests --> Build[Build Stage]
    Lint --> Build
    Build --> React[React Production Build]
    Build --> Docker[Docker Image Builds]
    React --> Success[Pipeline Passed]
    Docker --> Success
```

The GitLab CI pipeline consists of four automated jobs:

| Job | Purpose |
|---|---|
| backend-tests | Execute automated API and security regression tests |
| frontend-lint | Validate frontend code quality |
| frontend-build | Generate production frontend artifacts |
| docker-build | Build frontend and backend Docker images |

All four pipeline jobs successfully passed.

The pipeline automates continuous integration and container builds. Kubernetes deployment is performed manually.

## Security and Reliability

- Parameterized SQL queries
- Server-side input validation
- Restricted incident severity and status values
- Nginx security headers
- Kubernetes readiness and liveness probes
- Container resource limits
- Persistent database storage
- Automated backend pod replacement
- Automated security regression testing

## Project Structure

```text
CyberIncidentTracker/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   ├── nginx.conf
│   └── Dockerfile
├── k8s/
│   ├── backend-deployment.yaml
│   ├── backend-service.yaml
│   ├── frontend-deployment.yaml
│   ├── frontend-service.yaml
│   └── pvc.yaml
├── tests/
│   └── test_api.py
├── docs/
│   └── screenshots/
├── cli.py
├── compose.yaml
├── .gitlab-ci.yml
└── README.md
```

## Future Improvements

- User authentication and role-based access control
- Incident audit logging
- Incident reporting and export functionality
- Database backup and recovery procedures
- Container registry integration
- Automated Kubernetes deployment
- Expanded frontend and integration testing

## Disclaimer

This project is an educational cybersecurity software development prototype. All demonstrated incidents are fictional. The application is intended for local development and demonstration, not production use or the storage of sensitive investigative information.

## Author

Sarah St-Fleur

Cybersecurity student at Carleton University

Developed as a personal project to strengthen practical skills in cybersecurity software development, full-stack engineering, containerization and DevOps.
