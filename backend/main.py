from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager

from backend.database import (
    initialize_database,
    get_connection
)

from backend.models import IncidentCreate, IncidentUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="CyberIncident Tracker",
    description="Cybersecurity incident management system",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def root():
    return {
        "application": "CyberIncident Tracker",
        "message": "Welcome to CyberIncident Tracker"
    }


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/incidents", status_code=201)
def create_incident(incident: IncidentCreate):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO incidents
            (title, description, category, severity)
            VALUES (?, ?, ?, ?)
        """, (
            incident.title,
            incident.description,
            incident.category,
            incident.severity
        ))

        connection.commit()

        return {
            "message": "Incident created successfully",
            "id": cursor.lastrowid
        }
    finally:
        connection.close()


@app.get("/api/incidents")
def get_incidents():
    connection = get_connection()

    try:
        incidents = connection.execute("""
            SELECT * FROM incidents
            ORDER BY id DESC
        """).fetchall()

        return [dict(incident) for incident in incidents]
    finally:
        connection.close()


@app.get("/api/incidents/{incident_id}")
def get_incident(incident_id: int):
    connection = get_connection()

    try:
        incident = connection.execute("""
            SELECT * FROM incidents WHERE id = ?
        """, (incident_id,)).fetchone()

        if incident is None:
            raise HTTPException(
                status_code=404,
                detail="Incident not found"
            )

        return dict(incident)
    finally:
        connection.close()


@app.patch("/api/incidents/{incident_id}")
def update_incident(
    incident_id: int,
    incident: IncidentUpdate
):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            UPDATE incidents
            SET status = ?
            WHERE id = ?
        """, (incident.status, incident_id))

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Incident not found"
            )

        connection.commit()

        return {
            "message": "Incident updated successfully"
        }
    finally:
        connection.close()
