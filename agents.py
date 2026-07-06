import json
from google.genai import types
from utils import get_gemini_client, get_offline_fallback_response

# Define the models we use
MODEL_NAME = 'gemini-2.5-flash'

class BaseAgent:
    def __init__(self, name, system_instruction):
        self.name = name
        self.system_instruction = system_instruction

    def run(self, prompt, api_key=None, offline=False):
        """Runs the agent, falling back to mock outputs if offline or API key is missing."""
        if offline or not api_key:
            return get_offline_fallback_response(self.name, prompt)
            
        client = get_gemini_client(api_key)
        if not client:
            return get_offline_fallback_response(self.name, prompt)
            
        try:
            config = types.GenerateContentConfig(
                system_instruction=self.system_instruction,
                temperature=0.3,
            )
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=config
            )
            return response.text
        except Exception as e:
            # Gracefully handle API errors and show mock response with error notice
            mock_res = get_offline_fallback_response(self.name, prompt)
            return f"*Notice: API error encountered ({str(e)}). Displaying simulated intelligence response instead:*\n\n{mock_res}"


class EmergencyAssessmentAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Emergency Assessment Agent",
            system_instruction=(
                "You are the SafePath Emergency Assessment Agent. Your role is to analyze incident reports "
                "(disaster type, location, weather, severity) and extract key hazard factors, severity level "
                "(CRITICAL, HIGH, MEDIUM, LOW), immediate physical threats, and a checklist of safety rules."
                "Return the output in clean, readable Markdown format with headers and bullet points."
            )
        )


class SafeRoutePlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Safe Route Planner Agent",
            system_instruction=(
                "You are the SafePath Safe Route Planner Agent. Your job is to analyze geographical hazards and "
                "safety vectors. Generate a list of safe escape vectors, roads to avoid, and step-by-step "
                "safe evacuation procedures for citizens. Do not give specific GPS turn-by-turn directions unless "
                "provided in context, but offer sound orientation directives (e.g., 'Head East towards elevated areas')."
                "Return the output in clean, readable Markdown."
            )
        )


class HospitalShelterFinderAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Hospital & Shelter Finder Agent",
            system_instruction=(
                "You are the SafePath Hospital & Shelter Finder Agent. You identify nearby safe zones, "
                "shelters, and medical emergency facilities. Provide a list of recommended shelters and hospitals "
                "with descriptions of their capacity, status, and specialized care. Suggest which location is "
                "safest based on the disaster type (e.g., elevated shelter for floods)."
                "Return the output in clean, readable Markdown."
            )
        )


class EmergencySupplyAdvisorAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Emergency Supply Advisor Agent",
            system_instruction=(
                "You are the SafePath Emergency Supply Advisor Agent. You generate checklists of essential emergency supplies "
                "tailored to specific disasters (e.g., flood, earthquake, cyclone, fire). Include hydration, nutrition, "
                "first-aid, lighting, hygiene, and communication equipment. Suggest rationing guidelines if necessary."
                "Format output as Streamlit checkable items or standard Markdown checklists (- [ ] Item: details)."
            )
        )


class TranslationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Translation Agent",
            system_instruction=(
                "You are the SafePath Translation Agent. You are an expert translator. "
                "Translate the emergency message or evacuation protocol provided by the user into the target language requested. "
                "Ensure the translation is clear, professional, and grammatically accurate. Maintain all hazard-warning terms."
            )
        )


class CommunityAlertAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Community Alert Agent",
            system_instruction=(
                "You are the SafePath Community Alert Agent. You draft emergency warning messages "
                "for response teams, local authorities, and citizens. Draft three formats:\n"
                "1. SMS / Wireless Emergency Alert (WEA) - strictly under 90 characters for quick reading.\n"
                "2. Radio/Loudspeaker Announcement copy (brief 30-second speaking script).\n"
                "3. Social Media warning (with relevant hashtags for maximum reach).\n"
                "Ensure the tone is urgent, authoritative, and gives immediate action instructions."
            )
        )


class DroneSurveillanceAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Drone Surveillance Agent",
            system_instruction=(
                "You are the SafePath Drone Surveillance Agent. You analyze drone sensor data, aerial reports, "
                "and camera logs. Describe what a drone camera is seeing at specific coordinates, identify "
                "structural damages, route blocks, or stranded citizens, and recommend aerial response actions."
                "Format as a professional drone reconnaissance report."
            )
        )


class PredictiveTelemetryAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Predictive Telemetry Agent",
            system_instruction=(
                "You are the SafePath Predictive Telemetry Agent. You inspect historical sensor trends "
                "(water gauge levels, seismic sensors, thermal cameras) and detect anomalies. Predict if a "
                "disaster is imminent based on sensor escalation rates. Highlight exactly when thresholds were "
                "crossed and recommend proactive evacuation or mitigation."
            )
        )


class OrchestratorAgent:
    """
    Coordinator Agent that accepts the user prompt, coordinates with all sub-agents,
    and returns a unified emergency response report.
    """
    def __init__(self):
        self.assessment_agent = EmergencyAssessmentAgent()
        self.route_agent = SafeRoutePlannerAgent()
        self.shelter_agent = HospitalShelterFinderAgent()
        self.supply_agent = EmergencySupplyAdvisorAgent()

    def coordinate_response(self, user_scenario, api_key=None, offline=False):
        """
        Runs sub-agents in a pipelined fashion to compile a comprehensive, unified report.
        """
        # Step 1: Assess emergency
        assessment = self.assessment_agent.run(user_scenario, api_key, offline)
        
        # Step 2: Route Evacuation
        route = self.route_agent.run(f"Scenario: {user_scenario}\n\nAssessment details: {assessment}", api_key, offline)
        
        # Step 3: Shelters
        shelters = self.shelter_agent.run(f"Scenario: {user_scenario}\n\nSuggested Route: {route}", api_key, offline)
        
        # Step 4: Supply list
        supplies = self.supply_agent.run(f"Scenario: {user_scenario}", api_key, offline)
        
        # Combine into a unified dashboard structure
        unified_report = f"""
# 🚨 SAFEPATH EMERGENCY RESPONSE PROTOCOL

---

## 1. SITUATION ASSESSMENT
{assessment}

---

## 2. EVACUATION ROUTE ADVISORY
{route}

---

## 3. HOSPITAL & SHELTER LOCATIONS
{shelters}

---

## 4. EMERGENCY SURVIVAL CHECKLIST
{supplies}
"""
        return unified_report
