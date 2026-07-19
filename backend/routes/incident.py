"""Incident reporting and management routes."""
from __future__ import annotations
import logging
import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException, status
from models.schemas import IncidentRequest, IncidentResponse
from utils import gemini_client, stadium_data

logger = logging.getLogger("stadiumiq.incident")
router = APIRouter(prefix="/incident", tags=["Incident"])

_incidents: list[dict] = []

@router.post("/report", response_model=IncidentResponse, status_code=status.HTTP_201_CREATED)
async def report_incident(req: IncidentRequest) -> IncidentResponse:
    """Log incident and get AI response protocol."""
    try:
        stadium = stadium_data.get_stadium(req.stadium_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    incident_id = str(uuid.uuid4())[:8].upper()
    ai_response = gemini_client.generate_incident_response(req.incident_type, req.severity, req.location, req.description, stadium)
    incident = {"id": incident_id, "type": req.incident_type, "location": req.location, "severity": req.severity, "description": req.description, "stadium_id": req.stadium_id, "stadium_name": stadium["name"], "status": "active", "ai_response": ai_response, "timestamp": datetime.now(timezone.utc).isoformat()}
    _incidents.append(incident)
    logger.info("Incident %s logged: %s at %s", incident_id, req.incident_type, req.location)
    return IncidentResponse(incident_id=incident_id, status="active", ai_response=ai_response, severity=req.severity, timestamp=incident["timestamp"])

@router.get("/active", status_code=status.HTTP_200_OK)
async def get_active_incidents() -> list[dict]:
    """Return last 10 active incidents."""
    return [i for i in _incidents[-10:] if i["status"] == "active"]

@router.post("/resolve/{incident_id}", status_code=status.HTTP_200_OK)
async def resolve_incident(incident_id: str) -> dict:
    """Mark an incident as resolved."""
    for incident in _incidents:
        if incident["id"] == incident_id:
            incident["status"] = "resolved"
            return {"success": True, "incident_id": incident_id, "status": "resolved"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Incident {incident_id} not found.")
