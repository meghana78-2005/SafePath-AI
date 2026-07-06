import math
import random
import time
import pandas as pd
from datetime import datetime, timedelta

# Try importing google-genai, but handle missing package gracefully
try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

def get_gemini_client(api_key):
    """Initializes and returns the Google GenAI Client."""
    if not GENAI_AVAILABLE:
        return None
    if not api_key:
        return None
    try:
        return genai.Client(api_key=api_key)
    except Exception:
        return None

def haversine_distance(lat1, lon1, lat2, lon2):
    """Calculates the great-circle distance between two points in kilometers."""
    R = 6371.0  # Earth radius in kilometers
    
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2.0) ** 2 + \
        math.cos(phi1) * math.cos(phi2) * \
        math.sin(delta_lambda / 2.0) ** 2
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    
    return R * c

def generate_mock_telemetry(disaster_type="Flood"):
    """Generates mock historical sensor readings for charts."""
    now = datetime.now()
    data = []
    
    # 24 steps (last 12 hours, 30 min intervals)
    for i in range(24):
        t = now - timedelta(minutes=30 * (23 - i))
        
        if disaster_type == "Flood":
            # Normal: 1.5m, rising towards the end
            val = 1.2 + (i * 0.08) + random.uniform(-0.1, 0.1)
            metric_name = "Water Level (m)"
            threshold = 2.5
        elif disaster_type == "Earthquake":
            # Normal: 0.1 - 0.4 tremor index, spikes at the end
            val = 0.2 + (0.5 if i > 20 else 0) + (1.8 if i == 23 else 0) + random.uniform(-0.05, 0.05)
            metric_name = "Seismic Tremor (Richter Eqv)"
            threshold = 1.5
        elif disaster_type == "Fire":
            # Normal: 25C, rising to 45C at the end
            val = 24.0 + (i * 0.8 if i > 15 else 0) + random.uniform(-0.5, 0.5)
            metric_name = "Ambient Temp (°C)"
            threshold = 38.0
        else: # Cyclone / Wind
            val = 15.0 + (i * 3.5) + random.uniform(-2.0, 2.0)
            metric_name = "Wind Speed (km/h)"
            threshold = 70.0
            
        data.append({
            "Time": t.strftime("%H:%M"),
            metric_name: round(val, 2),
            "Safety Threshold": threshold
        })
        
    return pd.DataFrame(data), metric_name, threshold

def get_location_coordinates(location_query):
    """
    Simulates geocoding. 
    Returns latitude, longitude and standard city name.
    """
    query = location_query.lower().strip()
    
    # Pre-coded cities
    cities = {
        "austin": (30.2672, -97.7431, "Austin, Texas"),
        "san francisco": (37.7749, -122.4194, "San Francisco, California"),
        "miami": (25.7617, -80.1918, "Miami, Florida"),
        "mumbai": (19.0760, 72.8777, "Mumbai, India"),
        "tokyo": (35.6762, 139.6503, "Tokyo, Japan"),
        "london": (51.5074, -0.1278, "London, United Kingdom")
    }
    
    for key, coords in cities.items():
        if key in query:
            return coords
            
    # Fallback to a randomized coordinate with stable seed from query name
    random.seed(hash(query))
    lat = 30.0 + random.uniform(-10, 10)
    lon = -80.0 + random.uniform(-20, 20)
    return lat, lon, location_query.title()

def get_nearby_facilities(lat, lon, disaster_type="Flood"):
    """
    Generates a list of mock shelters, hospitals, and hazard zones around coordinates.
    """
    random.seed(int(lat * 1000 + lon * 1000))
    
    facilities = []
    
    # 3 Shelters
    shelter_names = [
        "Community Recreation Center",
        "Red Cross High School Shelter",
        "Grace Fellowship Hall"
    ]
    for i, name in enumerate(shelter_names):
        plat = lat + random.uniform(-0.02, 0.02)
        plon = lon + random.uniform(-0.02, 0.02)
        dist = haversine_distance(lat, lon, plat, plon)
        cap = random.randint(80, 500)
        occ = random.randint(30, cap)
        facilities.append({
            "name": name,
            "type": "Shelter",
            "lat": plat,
            "lon": plon,
            "distance_km": round(dist, 2),
            "capacity": f"{occ}/{cap} occupied",
            "status": "OPEN" if occ < cap else "FULL",
            "amenities": "Water, Food, First Aid, Power Generators" if i == 0 else "Water, Blankets, Pet-Friendly"
        })
        
    # 2 Hospitals
    hospital_names = [
        "City General Medical Center",
        "St. Jude Emergency Hospital"
    ]
    for i, name in enumerate(hospital_names):
        plat = lat + random.uniform(-0.03, 0.03)
        plon = lon + random.uniform(-0.03, 0.03)
        dist = haversine_distance(lat, lon, plat, plon)
        beds = random.randint(20, 150)
        occ_beds = random.randint(10, beds)
        facilities.append({
            "name": name,
            "type": "Hospital",
            "lat": plat,
            "lon": plon,
            "distance_km": round(dist, 2),
            "capacity": f"{beds - occ_beds} ICU beds free",
            "status": "OPERATIONAL" if occ_beds < beds else "CRITICAL LOAD",
            "amenities": "Trauma Care, Surgery, Oxygen Supply, Pharmacy"
        })
        
    # 2 Hazard Zones (e.g. Blocked road, Active Fire)
    hazard_types = {
        "Flood": ["Waterlogged Underpass", "River Overflow Hazard"],
        "Earthquake": ["Bridge Structural Damage", "Powerline Collapse Area"],
        "Fire": ["Active Forest Fire Front", "Smoke Inhalation Hazard Zone"],
        "Cyclone": ["High Wind Damage Zone", "Debris Accumulation Grid"]
    }
    hazards = hazard_types.get(disaster_type, ["General Hazard Zone", "Road Blockage"])
    for name in hazards:
        plat = lat + random.uniform(-0.015, 0.015)
        plon = lon + random.uniform(-0.015, 0.015)
        dist = haversine_distance(lat, lon, plat, plon)
        facilities.append({
            "name": name,
            "type": "Hazard",
            "lat": plat,
            "lon": plon,
            "distance_km": round(dist, 2),
            "capacity": "DANGER - AVOID",
            "status": "ACTIVE BLOCK",
            "amenities": "Police Blockade, High Danger"
        })
        
    return sorted(facilities, key=lambda x: x["distance_km"])

def get_offline_fallback_response(agent_name, prompt):
    """
    Returns realistic, well-formatted emergency advice offline or without API Key.
    """
    agent_name = agent_name.lower()
    
    # Parse city / disaster if possible from prompt
    disaster = "Flood"
    if "earthquake" in prompt.lower():
        disaster = "Earthquake"
    elif "fire" in prompt.lower():
        disaster = "Fire"
    elif "cyclone" in prompt.lower() or "hurricane" in prompt.lower():
        disaster = "Cyclone"
        
    location = "Local Area"
    if "austin" in prompt.lower():
        location = "Austin, Texas"
    elif "miami" in prompt.lower():
        location = "Miami, Florida"
    elif "san francisco" in prompt.lower():
        location = "San Francisco, California"
    elif "mumbai" in prompt.lower():
        location = "Mumbai, India"

    if "assessment" in agent_name:
        return f"""### Emergency Assessment: {disaster} in {location} (OFFLINE MODE)
**Status**: HIGH ALERT
**Immediate Danger Factors**:
1. **Physical Safety**: Structural hazards, rising water/smoke, or falling debris depending on exact location.
2. **Infrastructure Outage**: Cellular tower degradation risk, power outages expected within 2-4 hours.
3. **Emergency Access**: Main roads are likely congested or compromised.

**Recommended Action Level**: EVACUATE IMMEDIATELY to high ground / designated shelter if local authorities advise so. Do not wait for conditions to worsen.
*Note: This is simulated offline guidance. Keep listening to NOAA Weather Radio or local emergency channels.*"""

    elif "route" in agent_name:
        return f"""### Evacuation Route Advisory (OFFLINE MODE)
**Safe Escape Vector**:
* Avoid all low-lying bridges, structural underpasses, and narrow wooded routes.
* Head **North-East** away from local valley / coastal lines. 
* Proceed strictly on foot if highways are heavily gridlocked.

**Recommended Route Protocol**:
1. Check path visibility (turn back if smoke or water covers the road).
2. Carry water-resistant flashlights and emergency IDs.
3. Move in groups, helping elderly or injured neighbors first."""

    elif "shelter" in agent_name or "hospital" in agent_name:
        return f"""### Nearby Medical & Shelter Facilities (OFFLINE MODE)
Based on your simulated coordinates in {location}:
1. **Red Cross Regional Shelter** (~1.2 km away) - **OPEN** (Power Generator active, emergency rations available).
2. **City Recreation Gym Shelter** (~2.4 km away) - **OPEN** (Pet-friendly, blankets and medical triage team present).
3. **County Memorial Hospital** (~3.1 km away) - **OPERATIONAL** (ICU beds available, running on emergency power grid).

*Avoid the Riverfront Road leading to the southern shelter, as flooding/debris blockage is active.*"""

    elif "supply" in agent_name:
        return f"""### Emergency Supply Advisor: {disaster} Survival Kit (OFFLINE MODE)
Here is your tailored checklist for a **{disaster}** scenario:

- [ ] **Clean Water**: 1 gallon per person per day (minimum 3-day supply).
- [ ] **Non-Perishable Food**: Energy bars, canned beans, dried fruits (no-cook items).
- [ ] **First Aid Kit**: Bandages, antiseptic wipes, sterile gauze, pain relievers, prescription medications.
- [ ] **Emergency Power**: Fully charged power banks, extra batteries, hand-crank radio.
- [ ] **Sanitation**: Wet wipes, heavy-duty garbage bags, hand sanitizer.
- [ ] **Tools & Lighting**: Waterproof flashlight, multi-tool/swiss-knife, emergency whistle.
- [ ] **Important Documents**: Passports, IDs, insurance policy papers sealed in a waterproof plastic bag."""

    elif "translation" in agent_name:
        return f"""### Emergency Translation (OFFLINE MODE)
*The system is offline. Showing standard multi-language translation for:*
**"EVACUATE IMMEDIATELY. Go to the nearest safe shelter. Take only essentials."**

* **Spanish**: ¡EVACÚE INMEDIATAMENTE. Diríjase al refugio seguro más cercano. Lleve solo lo esencial!
* **Hindi**: तुरंत खाली करें। निकटतम सुरक्षित आश्रय स्थल पर जाएं। केवल आवश्यक सामान साथ लें।
* **French**: ÉVACUEZ IMMÉDIATEMENT. Rendez-vous au refuge le plus proche. Ne prenez que l'essentiel.
* **Vietnamese**: DI TẢN NGAY LẬP TỨC. Đi đến nơi trú ẩn an toàn gần nhất. Chỉ mang theo những vật dụng thiết yếu."""

    elif "alert" in agent_name:
        return f"""### Community Emergency Alert Broadcast Draft (OFFLINE MODE)
**SMS / Wireless Emergency Alert (WEA) - 90 characters**:
`SAFE-PATH ALERT: {disaster.upper()} in {location}. Evacuate immediately to local shelters. Avoid low areas.`

**Radio Broadcast Copy (30 seconds)**:
"Attention all residents in {location}. An active emergency warning is in effect due to {disaster.lower()} activity. Evacuation centers at the High School and Recreation Center are open. Do not drive through flooded roads or smoke-filled corridors. If trapped, call 911 immediately and signal from windows."

**Social Media Warning (X/Facebook)**:
"🚨 EMERGENCY ALERT: A severe {disaster.lower()} situation is unfolding in #{location.replace(', ', '')}. Emergency services are active. Head to designated safe shelters. Keep phone lines free for SOS calls. #SafePathAI" """

    elif "drone" in agent_name:
        return f"""### Drone Survey Analysis (OFFLINE MODE)
**Drone status**: Scout-1 flying over central coordinates.
**Camera Telemetry Feed**:
* Sector A-3 (Residential): Minor road debris, water depth ~15cm. Route passable on foot.
* Sector B-1 (Bridge Corridor): Structural concrete damage detected. High risk of collapse. **BLOCKED**.
* Sector C-5 (Near Hospital): High vehicle congestion. Evacuees advised to use detour via the northern alleyways."""
        
    else:
        return f"SafePath AI Agent [{agent_name}]: Received your query. Please stay calm, pack your emergency supplies, and follow instructions from local emergency personnel."
