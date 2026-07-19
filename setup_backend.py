import os
import json

base_dir = r"d:\Downloads\google_promptwars_04"

files = {
    ".gitignore": "node_modules/\ndist/\n.env\n.env.local\nfrontend/.env\nfrontend/.env.local\nbackend/.env\n__pycache__/\n",
    "README.md": "# StadiumIQ\n\nAI-powered multi-persona assistant for FIFA WC 2026.",
    "backend/runtime.txt": "3.11.9\n",
    "backend/Procfile": "web: uvicorn main:app --host 0.0.0.0 --port $PORT\n",
    "backend/requirements.txt": "fastapi==0.115.0\nuvicorn[standard]==0.30.6\npydantic==2.9.2\npython-dotenv==1.0.1\ngoogle-generativeai==0.8.3\nhttpx==0.27.2\npython-multipart==0.0.12\n",
    "backend/.env.example": "GEMINI_API_KEY=your_gemini_api_key_from_aistudio_google_com\nFRONTEND_URL=https://your-frontend.vercel.app\nPORT=8000\n",
    "backend/.env": "GEMINI_API_KEY=PASTE_YOUR_GEMINI_API_KEY_HERE\nFRONTEND_URL=http://localhost:5173\nPORT=8000\n",
    "backend/models/__init__.py": "",
    "backend/utils/__init__.py": "",
    "backend/routes/__init__.py": "",
    "backend/models/schemas.py": '''"""
Pydantic schemas for StadiumIQ API.
All inputs validated with Field constraints for security.
"""
from __future__ import annotations
from typing import Optional
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000, description="User message")
    language: str = Field(default="en", pattern="^(en|es|fr|ar|pt)$")
    stadium_id: Optional[str] = Field(default=None)
    user_role: str = Field(default="fan", pattern="^(fan|volunteer|staff)$")
    conversation_history: list[dict] = Field(default=[])

class ChatResponse(BaseModel):
    reply: str
    suggestions: list[str] = Field(default=[])
    language: str = Field(default="en")

class TransportRequest(BaseModel):
    stadium_id: str = Field(min_length=1, max_length=10)
    user_location: str = Field(min_length=1, max_length=200)
    arrival_time: str = Field(min_length=1, max_length=50)
    accessibility_needed: bool = Field(default=False)

class TransportResponse(BaseModel):
    mode: str
    estimated_time: str
    steps: list[str]
    parking_info: str
    accessibility_note: str = Field(default="")

class VolunteerBriefingRequest(BaseModel):
    role: str = Field(min_length=1, max_length=100)
    stadium_id: str = Field(min_length=1, max_length=10)
    shift_time: str = Field(min_length=1, max_length=50)
    language: str = Field(default="en", pattern="^(en|es|fr|ar|pt)$")

class VolunteerBriefingResponse(BaseModel):
    briefing: str
    role: str
    stadium_name: str
    shift_time: str

class IncidentRequest(BaseModel):
    incident_type: str = Field(min_length=1, max_length=100)
    location: str = Field(min_length=1, max_length=200)
    severity: str = Field(pattern="^(low|medium|high|critical)$")
    description: str = Field(min_length=1, max_length=1000)
    stadium_id: str = Field(min_length=1, max_length=10)

class IncidentResponse(BaseModel):
    incident_id: str
    status: str
    ai_response: str
    severity: str
    timestamp: str

class CrowdZone(BaseModel):
    density: float = Field(ge=0.0, le=1.0)
    status: str
    count_estimate: int = Field(ge=0)

class CrowdResponse(BaseModel):
    stadium_id: str
    stadium_name: str
    zones: dict[str, CrowdZone]
    overall_density: float = Field(ge=0.0, le=1.0)
    hotspots: list[str]
    recommended_gates: list[str]
    capacity: int = Field(ge=0)
''',
    "backend/utils/stadium_data.py": '''"""
FIFA World Cup 2026 stadium data.
All 16 host stadiums across USA, Canada, and Mexico.
"""
from __future__ import annotations
import random

STADIUMS: dict[str, dict] = {
    "s1": {"id":"s1","name":"MetLife Stadium","city":"New York/NJ","country":"USA","capacity":82500,"zones":["A","B","C","D","E"],"gates":["Gate 1","Gate 2","Gate 3","Gate 4"],"accessibility_entrances":["Gate 1 ADA","Gate 3 ADA"],"metro":"NJ Transit to Meadowlands Station","parking":"Lots A-H, $50/vehicle","medical_center":"Section 120","volunteer_center":"Gate 2 Level 1"},
    "s2": {"id":"s2","name":"AT&T Stadium","city":"Dallas","country":"USA","capacity":80000,"zones":["A","B","C","D"],"gates":["Gate A","Gate B","Gate C","Gate D"],"accessibility_entrances":["Gate A ADA","Gate C ADA"],"metro":"Trinity Railway Express + shuttle","parking":"AT&T Stadium lots, $40/vehicle","medical_center":"Section 210","volunteer_center":"Gate A Main Concourse"},
    "s3": {"id":"s3","name":"SoFi Stadium","city":"Los Angeles","country":"USA","capacity":70240,"zones":["A","B","C","D"],"gates":["Gate 1","Gate 2","Gate 3","Gate 4"],"accessibility_entrances":["Gate 2 ADA"],"metro":"Metro C Line to Hawthorne/Lennox","parking":"SoFi lots, $75/vehicle","medical_center":"Section 112","volunteer_center":"Gate 1 Plaza"},
    "s4": {"id":"s4","name":"Levi's Stadium","city":"San Francisco","country":"USA","capacity":68500,"zones":["A","B","C"],"gates":["Gate A","Gate B","Gate C"],"accessibility_entrances":["Gate B ADA"],"metro":"VTA Light Rail to Great America","parking":"Lots 1-5, $60/vehicle","medical_center":"Section 101","volunteer_center":"Gate B Level 2"},
    "s5": {"id":"s5","name":"Arrowhead Stadium","city":"Kansas City","country":"USA","capacity":76416,"zones":["A","B","C","D"],"gates":["Gate 1","Gate 2","Gate 3"],"accessibility_entrances":["Gate 1 ADA"],"metro":"KC Streetcar + shuttle","parking":"Truman Sports Complex, $35/vehicle","medical_center":"Section 118","volunteer_center":"Gate 3 Entrance"},
    "s6": {"id":"s6","name":"Mercedes-Benz Stadium","city":"Atlanta","country":"USA","capacity":71000,"zones":["A","B","C","D"],"gates":["Gate 1","Gate 2","Gate 3","Gate 4","Gate 5"],"accessibility_entrances":["Gate 1 ADA","Gate 5 ADA"],"metro":"MARTA to Vine City Station","parking":"State Farm Arena lots, $45/vehicle","medical_center":"Section 101","volunteer_center":"Gate 1 Welcome Center"},
    "s7": {"id":"s7","name":"Lincoln Financial Field","city":"Philadelphia","country":"USA","capacity":69796,"zones":["A","B","C","D"],"gates":["Gate A","Gate B","Gate C","Gate D"],"accessibility_entrances":["Gate A ADA"],"metro":"SEPTA Broad Street Line to AT&T Station","parking":"Sports Complex lots, $40/vehicle","medical_center":"Section 140","volunteer_center":"Gate C Level 1"},
    "s8": {"id":"s8","name":"Gillette Stadium","city":"Boston","country":"USA","capacity":65878,"zones":["A","B","C"],"gates":["Gate 1","Gate 2","Gate 3"],"accessibility_entrances":["Gate 2 ADA"],"metro":"Commuter Rail to Foxboro Station","parking":"Patriot Place lots, $50/vehicle","medical_center":"Section 101","volunteer_center":"Gate 1 Main Entrance"},
    "s9": {"id":"s9","name":"Hard Rock Stadium","city":"Miami","country":"USA","capacity":64767,"zones":["A","B","C","D"],"gates":["Gate 1","Gate 2","Gate 3","Gate 4"],"accessibility_entrances":["Gate 4 ADA"],"metro":"Broward County Transit + shuttle","parking":"Hard Rock lots, $55/vehicle","medical_center":"Section 201","volunteer_center":"Gate 2 Lobby"},
    "s10": {"id":"s10","name":"NRG Stadium","city":"Houston","country":"USA","capacity":72220,"zones":["A","B","C","D"],"gates":["Gate 1","Gate 2","Gate 3","Gate 4"],"accessibility_entrances":["Gate 3 ADA"],"metro":"METRORail Red Line to NRG Park","parking":"NRG lots, $40/vehicle","medical_center":"Section 130","volunteer_center":"Gate 4 Level 1"},
    "s11": {"id":"s11","name":"BC Place","city":"Vancouver","country":"Canada","capacity":54500,"zones":["A","B","C"],"gates":["Gate A","Gate B","Gate C"],"accessibility_entrances":["Gate A ADA"],"metro":"SkyTrain to Stadium-Chinatown","parking":"Pacific Centre lots, $30 CAD","medical_center":"Section 201","volunteer_center":"Gate B Main Floor"},
    "s12": {"id":"s12","name":"BMO Field","city":"Toronto","country":"Canada","capacity":45736,"zones":["A","B","C"],"gates":["Gate 1","Gate 2","Gate 3"],"accessibility_entrances":["Gate 2 ADA"],"metro":"TTC 509/511 streetcar to Exhibition","parking":"Exhibition Place, $25 CAD","medical_center":"Section 101","volunteer_center":"Gate 1 Administration"},
    "s13": {"id":"s13","name":"Estadio Azteca","city":"Mexico City","country":"Mexico","capacity":87523,"zones":["A","B","C","D","E"],"gates":["Gate 1","Gate 2","Gate 3","Gate 4","Gate 5","Gate 6"],"accessibility_entrances":["Gate 1 ADA","Gate 6 ADA"],"metro":"Metro Line 2 to Tasqueña + bus","parking":"Estadio Azteca lots, $80 MXN","medical_center":"Section 101","volunteer_center":"Gate 1 Ground Floor"},
    "s14": {"id":"s14","name":"Estadio BBVA","city":"Monterrey","country":"Mexico","capacity":53500,"zones":["A","B","C"],"gates":["Gate A","Gate B","Gate C"],"accessibility_entrances":["Gate A ADA"],"metro":"Metrorrey Line 2 to Guadalupe","parking":"BBVA lots, $60 MXN","medical_center":"Section 201","volunteer_center":"Gate B Main Entrance"},
    "s15": {"id":"s15","name":"Estadio Akron","city":"Guadalajara","country":"Mexico","capacity":49850,"zones":["A","B","C"],"gates":["Gate 1","Gate 2","Gate 3"],"accessibility_entrances":["Gate 1 ADA"],"metro":"SITEUR Tren Ligero + bus","parking":"Akron lots, $50 MXN","medical_center":"Section 101","volunteer_center":"Gate 2 Administration"},
    "s16": {"id":"s16","name":"Rose Bowl","city":"Pasadena","country":"USA","capacity":90888,"zones":["A","B","C","D","E"],"gates":["Gate A","Gate B","Gate C","Gate D","Gate E"],"accessibility_entrances":["Gate A ADA","Gate E ADA"],"metro":"Metro L Line to Memorial Park + shuttle","parking":"Rose Bowl lots, $50/vehicle","medical_center":"Section 1H","volunteer_center":"Gate H Administration"},
}

def get_stadium(stadium_id: str) -> dict:
    """Get stadium by ID. Raises ValueError if not found."""
    if stadium_id not in STADIUMS:
        raise ValueError(f"Stadium '{stadium_id}' not found. Valid IDs: {list(STADIUMS.keys())}")
    return STADIUMS[stadium_id]

def get_all_stadiums() -> list[dict]:
    """Return all stadiums as list."""
    return list(STADIUMS.values())

def get_crowd_data(stadium_id: str) -> dict:
    """
    Generate deterministic crowd density data for a stadium.
    Uses stadium_id hash as seed for consistent results.
    Returns zone densities, hotspots, and recommended gates.
    """
    stadium = get_stadium(stadium_id)
    rng = random.Random(hash(stadium_id) % 10000)

    zones_data = {}
    for zone in stadium["zones"]:
        density = round(rng.uniform(0.25, 0.98), 2)
        if density < 0.5:
            status = "low"
        elif density < 0.7:
            status = "medium"
        elif density < 0.85:
            status = "high"
        else:
            status = "critical"
        zones_data[zone] = {
            "density": density,
            "status": status,
            "count_estimate": int(density * stadium["capacity"] / len(stadium["zones"]))
        }

    overall = round(sum(z["density"] for z in zones_data.values()) / len(zones_data), 2)
    hotspots = [z for z, d in zones_data.items() if d["density"] > 0.8]
    low_zones = [z for z, d in zones_data.items() if d["density"] < 0.5]
    recommended_gates = [g for g in stadium["gates"] if any(lz in g for lz in low_zones)] or [stadium["gates"][0]]

    return {
        "stadium_id": stadium_id,
        "stadium_name": stadium["name"],
        "zones": zones_data,
        "overall_density": overall,
        "hotspots": hotspots,
        "recommended_gates": recommended_gates[:2],
        "capacity": stadium["capacity"],
    }
''',
    "backend/utils/gemini_client.py": '''"""
Google Gemini AI client for StadiumIQ.
Handles all AI generation with graceful fallbacks.
"""
from __future__ import annotations
import logging
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger("stadiumiq.gemini")

_api_key = os.environ.get("GEMINI_API_KEY", "")
if _api_key and _api_key != "PASTE_YOUR_GEMINI_API_KEY_HERE":
    genai.configure(api_key=_api_key)
    _model = genai.GenerativeModel("gemini-1.5-flash")
    _gemini_available = True
else:
    _model = None
    _gemini_available = False
    logger.warning("GEMINI_API_KEY not set — AI features will use fallback responses.")

def _safe_generate(prompt: str, fallback: str) -> str:
    """Call Gemini with fallback on any error."""
    if not _gemini_available or _model is None:
        return fallback
    try:
        response = _model.generate_content(prompt)
        return response.text
    except Exception as exc:
        logger.error("Gemini generation failed: %s", exc)
        return fallback

def chat_response(message: str, user_role: str, stadium_info: str, language: str, history: list[dict]) -> str:
    """Generate contextual chat response for fan/volunteer/staff."""
    role_context = {
        "fan": "You are StadiumIQ, a friendly FIFA World Cup 2026 stadium assistant for fans. Help with navigation, seating, food, transport, and stadium facilities. Keep responses concise and helpful.",
        "volunteer": "You are StadiumIQ, a FIFA WC 2026 volunteer support assistant. Help with duties, protocols, emergency procedures, and stadium operations. Be professional and clear.",
        "staff": "You are StadiumIQ, a FIFA WC 2026 stadium operations AI for staff. Provide operational guidance, crowd management advice, and incident response support. Be precise and actionable.",
    }
    context = role_context.get(user_role, role_context["fan"])
    history_text = "\\n".join([f"{h.get('role','user').title()}: {h.get('content','')}" for h in history[-6:]])
    prompt = f"""{context}
Stadium context: {stadium_info}
Language: Respond in {language} language.
Previous conversation:
{history_text}
User: {message}
Assistant:"""
    fallback_map = {
        "fan": "Welcome to the FIFA World Cup 2026! For immediate help, please visit the nearest Fan Services kiosk or ask any volunteer in a yellow vest.",
        "volunteer": "Please report to the volunteer coordination center for your assignment. Your supervisor will provide role-specific instructions.",
        "staff": "For operational queries, contact the stadium control room. All incidents should be logged through the incident management system.",
    }
    return _safe_generate(prompt, fallback_map.get(user_role, fallback_map["fan"]))

def generate_transport_advice(stadium: dict, user_location: str, arrival_time: str, accessibility: bool) -> str:
    """Generate transport recommendations for reaching a stadium."""
    prompt = f"""Generate transport advice for FIFA World Cup 2026 fan.
Stadium: {stadium['name']}, {stadium['city']}
Fan location: {user_location}
Desired arrival: {arrival_time}
Accessibility needed: {accessibility}
Available transport: {stadium.get('metro', 'Check local transport')}
Parking: {stadium.get('parking', 'Check stadium website')}

Provide: recommended transport mode, step-by-step directions, estimated time, parking alternative, accessibility note if needed.
Format as clear numbered steps. Be specific and practical."""
    fallback = f"To reach {stadium['name']}: Take {stadium.get('metro', 'local public transport')}. Parking available at {stadium.get('parking', 'stadium lots')}. Allow 90 minutes before kickoff."
    return _safe_generate(prompt, fallback)

def generate_volunteer_briefing(role: str, stadium: dict, shift_time: str, language: str) -> str:
    """Generate comprehensive volunteer role briefing."""
    prompt = f"""Generate a comprehensive volunteer briefing for FIFA World Cup 2026.

Role: {role}
Stadium: {stadium['name']}, {stadium['city']}, {stadium.get('country','USA')}
Shift: {shift_time}
Language: Write in {language}
Volunteer Center: {stadium.get('volunteer_center', 'Main Entrance')}

Include these sections with headers:
## Role Overview
## Key Responsibilities (5-7 bullet points)
## Stadium Layout & Key Locations
## Emergency Procedures
## Contact Escalation Chain
## Dos and Don'ts
## Important Reminders

Be specific, practical, and professional. This volunteer needs to feel confident and prepared."""
    fallback = f"""## Welcome to {stadium['name']} — {role} Briefing

## Role Overview
As a {role} at FIFA World Cup 2026, you are a crucial part of delivering a world-class experience.

## Key Responsibilities
- Report to {stadium.get('volunteer_center', 'volunteer center')} at {shift_time}
- Wear your volunteer uniform and ID badge at all times
- Assist fans with directions and information
- Report any incidents to your supervisor immediately
- Maintain a positive and professional demeanor

## Emergency Procedures
- Medical emergency: Call medical center at {stadium.get('medical_center', 'Section 101')}
- Evacuation: Follow posted evacuation routes and assist fans calmly
- Security concern: Contact security via radio channel 3

## Contact Escalation
Supervisor → Zone Coordinator → Stadium Operations Center"""
    return _safe_generate(prompt, fallback)

def generate_incident_response(incident_type: str, severity: str, location: str, description: str, stadium: dict) -> str:
    """Generate AI-powered incident response protocol."""
    prompt = f"""You are FIFA World Cup 2026 stadium operations AI. Generate immediate response protocol.

Incident Type: {incident_type}
Severity: {severity.upper()}
Location: {location} at {stadium['name']}
Description: {description}

Provide:
1. IMMEDIATE ACTIONS (first 5 minutes) — numbered list
2. WHO TO CONTACT — specific roles
3. CROWD MANAGEMENT STEPS — if needed
4. ESTIMATED RESOLUTION TIME
5. DOCUMENTATION REQUIRED

Be concise, actionable, and prioritize safety. Use clear headings."""
    severity_actions = {
        "critical": "EVACUATE AREA IMMEDIATELY. Contact security (Radio Ch.1), medical (Radio Ch.2), and stadium director. Do not allow fans near the area.",
        "high": "Secure the immediate area. Contact your supervisor and security team immediately via radio.",
        "medium": "Document the incident. Notify your zone coordinator and monitor the situation.",
        "low": "Log the incident in the system. Handle with available resources and notify supervisor at next check-in.",
    }
    fallback = f"INCIDENT RESPONSE — {severity.upper()}\\n{severity_actions.get(severity, severity_actions['medium'])}\\nLocation: {location}\\nType: {incident_type}\\nTimestamp: Logged."
    return _safe_generate(prompt, fallback)
''',
    "backend/routes/chat.py": '''"""Chat and stadium info routes for StadiumIQ."""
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
            except ValueError:
                pass
        reply = gemini_client.chat_response(
            message=req.message,
            user_role=req.user_role,
            stadium_info=stadium_info,
            language=req.language,
            history=req.conversation_history,
        )
        return ChatResponse(reply=reply, suggestions=SUGGESTIONS.get(req.user_role, SUGGESTIONS["fan"]), language=req.language)
    except Exception as exc:
        logger.error("Chat error: %s", exc)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Chat service temporarily unavailable.")

@router.get("/stadiums", status_code=status.HTTP_200_OK)
async def list_stadiums() -> list[dict]:
    """Return all FIFA WC 2026 host stadiums."""
    return [{"id": s["id"], "name": s["name"], "city": s["city"], "country": s["country"], "capacity": s["capacity"]} for s in stadium_data.get_all_stadiums()]
''',
    "backend/routes/crowd.py": '''"""Crowd density monitoring routes."""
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
''',
    "backend/routes/transport.py": '''"""Transport advice routes."""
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
        steps=ai_advice.split("\\n") if ai_advice else [f"Take {stadium['metro']} to the stadium."],
        parking_info=stadium.get("parking", "Check stadium website for parking"),
        accessibility_note=accessibility_note,
    )
''',
    "backend/routes/volunteer.py": '''"""Volunteer briefing and management routes."""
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
''',
    "backend/routes/incident.py": '''"""Incident reporting and management routes."""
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
''',
    "backend/main.py": '''"""
StadiumIQ — FIFA World Cup 2026 AI Stadium Assistant
FastAPI application entry point.
"""
from __future__ import annotations
import logging
import os
from contextlib import asynccontextmanager
from typing import AsyncGenerator
from dotenv import load_dotenv
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)-8s  %(name)s  %(message)s")
logger = logging.getLogger("stadiumiq")

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    logger.info("StadiumIQ backend starting — FIFA World Cup 2026")
    yield
    logger.info("StadiumIQ backend shutting down")

app = FastAPI(title="StadiumIQ API", description="AI-powered FIFA World Cup 2026 stadium assistant", version="1.0.0", lifespan=lifespan)

frontend_url = os.environ.get("FRONTEND_URL", "http://localhost:5173")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173", frontend_url], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

from routes.chat import router as chat_router
from routes.crowd import router as crowd_router
from routes.transport import router as transport_router
from routes.volunteer import router as volunteer_router
from routes.incident import router as incident_router

app.include_router(chat_router)
app.include_router(crowd_router)
app.include_router(transport_router)
app.include_router(volunteer_router)
app.include_router(incident_router)

@app.get("/", tags=["Health"])
async def health_check() -> dict:
    return {"status": "healthy", "service": "StadiumIQ API", "version": "1.0.0", "event": "FIFA World Cup 2026"}

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError) -> JSONResponse:
    logger.warning("ValueError at %s: %s", request.url.path, exc)
    return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, content={"detail": str(exc)})

@app.exception_handler(Exception)
async def generic_error_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.error("Unhandled error at %s: %s", request.url.path, exc, exc_info=True)
    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"detail": "Internal server error."})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")), reload=True)
'''
}

for path, content in files.items():
    full_path = os.path.join(base_dir, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

print("Backend files generated successfully!")
