from fastapi import FastAPI

app = FastAPI(
    title="CyberIncident Tracker",
    description="Cybersecurity incident management system",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "application": "CyberIncident Tracker",
        "message": "Welcome to CyberIncident Tracker"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy"
    }
