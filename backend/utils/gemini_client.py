"""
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
    history_text = "\n".join([f"{h.get('role','user').title()}: {h.get('content','')}" for h in history[-6:]])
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
    fallback = f"INCIDENT RESPONSE — {severity.upper()}\n{severity_actions.get(severity, severity_actions['medium'])}\nLocation: {location}\nType: {incident_type}\nTimestamp: Logged."
    return _safe_generate(prompt, fallback)
