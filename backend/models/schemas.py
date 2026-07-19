"""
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
    conversation_history: list[dict] = Field(default_factory=list)

class ChatResponse(BaseModel):
    reply: str
    suggestions: list[str] = Field(default_factory=list)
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
