"""Volunteer briefing and management routes."""
from __future__ import annotations
import logging
from fastapi import APIRouter, HTTPException, status
from models.schemas import VolunteerBriefingRequest, VolunteerBriefingResponse
from utils import gemini_client, stadium_data

logger = logging.getLogger("stadiumiq.volunteer")
router = APIRouter(prefix="/volunteer", tags=["Volunteer"])

VOLUNTEER_ROLES = ["Gate Marshal","Fan Services","Accessibility Assistant","Medical Support","Transport Coordinator","Media Liaison","Security Support","Food & Beverage"]

@router.post("/briefing", response_model=VolunteerBriefingResponse, status_code=status.HTTP_200_OK)
async def get_briefing(req: VolunteerBriefingRequest) -> VolunteerBriefingResponse:
    """Generate AI-powered volunteer role briefing."""
    try:
        stadium = stadium_data.get_stadium(req.stadium_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    briefing = gemini_client.generate_volunteer_briefing(req.role, stadium, req.shift_time, req.language)
    return VolunteerBriefingResponse(briefing=briefing, role=req.role, stadium_name=stadium["name"], shift_time=req.shift_time)

@router.get("/roles", status_code=status.HTTP_200_OK)
async def get_roles() -> list[str]:
    """Return available volunteer roles."""
    return VOLUNTEER_ROLES
