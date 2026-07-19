"""Crowd density monitoring routes."""
from __future__ import annotations
import logging
from fastapi import APIRouter, HTTPException, status
from models.schemas import CrowdResponse
from utils import stadium_data

logger = logging.getLogger("stadiumiq.crowd")
router = APIRouter(prefix="/crowd", tags=["Crowd"])

@router.get("/{stadium_id}", response_model=CrowdResponse, status_code=status.HTTP_200_OK)
async def get_crowd(stadium_id: str) -> CrowdResponse:
    """Get crowd density data for a stadium."""
    try:
        data = stadium_data.get_crowd_data(stadium_id)
        return CrowdResponse(**data)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))

@router.get("/", status_code=status.HTTP_200_OK)
async def get_all_crowd() -> list[dict]:
    """Get crowd summary for all stadiums."""
    results = []
    for s in stadium_data.get_all_stadiums():
        data = stadium_data.get_crowd_data(s["id"])
        results.append({"stadium_id": s["id"], "name": s["name"], "overall_density": data["overall_density"], "hotspots": data["hotspots"]})
    return results
