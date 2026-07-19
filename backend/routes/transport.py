"""Transport advice routes."""
from __future__ import annotations
import logging
from fastapi import APIRouter, HTTPException, status
from models.schemas import TransportRequest, TransportResponse
from utils import gemini_client, stadium_data

logger = logging.getLogger("stadiumiq.transport")
router = APIRouter(prefix="/transport", tags=["Transport"])

@router.post("/advice", response_model=TransportResponse, status_code=status.HTTP_200_OK)
async def get_transport_advice(req: TransportRequest) -> TransportResponse:
    """Get AI-powered transport advice for reaching a stadium."""
    try:
        stadium = stadium_data.get_stadium(req.stadium_id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    ai_advice = gemini_client.generate_transport_advice(stadium, req.user_location, req.arrival_time, req.accessibility_needed)
    accessibility_note = f"ADA accessible entrances: {', '.join(stadium['accessibility_entrances'])}" if req.accessibility_needed else ""
    return TransportResponse(
        mode="Public Transit + Walking" if "metro" in stadium.get("metro", "").lower() or "rail" in stadium.get("metro", "").lower() else "Shuttle + Walking",
        estimated_time="45-90 minutes depending on location",
        steps=ai_advice.split("\n") if ai_advice else [f"Take {stadium['metro']} to the stadium."],
        parking_info=stadium.get("parking", "Check stadium website for parking"),
        accessibility_note=accessibility_note,
    )
