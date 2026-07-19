"""
FIFA World Cup 2026 stadium data.
All 16 host stadiums across USA, Canada, and Mexico.
"""
from __future__ import annotations
import hashlib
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
    seed = int(hashlib.sha256(stadium_id.encode("utf-8")).hexdigest()[:8], 16)
    rng = random.Random(seed)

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
