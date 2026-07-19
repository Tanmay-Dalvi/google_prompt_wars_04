"""Chat and stadium info routes for StadiumIQ."""
from __future__ import annotations
import logging
from fastapi import APIRouter, HTTPException, status
from models.schemas import ChatRequest, ChatResponse
from utils import gemini_client, stadium_data

logger = logging.getLogger("stadiumiq.chat")
router = APIRouter(prefix="/chat", tags=["Chat"])

SUGGESTIONS = {
    "fan": ["Where is my seat?", "What food is available?", "How do I reach the stadium?"],
    "volunteer": ["What are my duties today?", "Where is the briefing room?", "Emergency procedures?"],
    "staff": ["Current crowd levels?", "Any active incidents?", "Transport status update?"],
}

@router.post("/message", response_model=ChatResponse, status_code=status.HTTP_200_OK)
async def send_message(req: ChatRequest) -> ChatResponse:
    """Send message to AI assistant and get contextual response."""
    try:
        stadium_info = "No specific stadium selected."
        if req.stadium_id:
            try:
                stadium = stadium_data.get_stadium(req.stadium_id)
                stadium_info = f"{stadium['name']} in {stadium['city']}. Gates: {', '.join(stadium['gates'])}. ADA: {', '.join(stadium['accessibility_entrances'])}."
            except ValueError as exc:
                logger.warning("Unknown stadium in chat request: %s", exc)
        reply = gemini_client.chat_response(
            message=req.message,
            user_role=req.user_role,
            stadium_info=stadium_info,
            language=req.language,
            history=req.conversation_history,
        )
        return ChatResponse(
            reply=reply.strip(),
            suggestions=SUGGESTIONS.get(req.user_role, SUGGESTIONS["fan"]),
            language=req.language,
        )
    except Exception as exc:
        logger.error("Chat error: %s", exc)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Chat service temporarily unavailable.")

@router.get("/stadiums", status_code=status.HTTP_200_OK)
async def list_stadiums() -> list[dict]:
    """Return all FIFA WC 2026 host stadiums."""
    return [
        {
            "id": s["id"],
            "name": s["name"],
            "city": s["city"],
            "country": s["country"],
            "capacity": s["capacity"],
            "gates": s["gates"],
            "accessibility_entrances": s["accessibility_entrances"],
            "medical_center": s["medical_center"],
            "volunteer_center": s["volunteer_center"],
        }
        for s in stadium_data.get_all_stadiums()
    ]
