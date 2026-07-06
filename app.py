import streamlit as st
import pandas as pd
import time
import os
import folium
from streamlit_folium import st_folium
from datetime import datetime
from dotenv import load_dotenv

# Import our custom agents and helpers
from agents import OrchestratorAgent, TranslationAgent, CommunityAlertAgent, DroneSurveillanceAgent
from utils import (
    get_location_coordinates, 
    get_nearby_facilities, 
    generate_mock_telemetry,
    GENAI_AVAILABLE
)

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="SafePath AI - Multi-Agent Emergency Response Assistant",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium CSS Styling
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Space+Grotesk:wght@400;700&display=swap');
    
    /* Global Styles */
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    .stApp {
        background-color: #0c0d12;
        color: #e2e8f0;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #121520;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Premium Glass Cards */
    .glass-card {
        background: rgba(30, 41, 59, 0.45);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 20px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .glass-card:hover {
        transform: translateY(-2px);
        border-color: rgba(255, 255, 255, 0.15);
    }
    
    /* Glowing Indicator */
    .pulse-dot {
        height: 12px;
        width: 12px;
        background-color: #10b981;
        border-radius: 50%;
        display: inline-block;
        box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
        animation: pulse 1.6s infinite;
        vertical-align: middle;
        margin-right: 8px;
    }
    
    .pulse-dot.danger {
        background-color: #ef4444;
        box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
    }
    
    @keyframes pulse {
        0% {
            transform: scale(0.95);
            box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
        }
        70% {
            transform: scale(1);
            box-shadow: 0 0 0 10px rgba(16, 185, 129, 0);
        }
        100% {
            transform: scale(0.95);
            box-shadow: 0 0 0 0 rgba(16, 185, 129, 0);
        }
    }
    
    /* Warning, Info, Evac Cards styles */
    .threat-card {
        border-left: 6px solid #ef4444 !important;
        background: rgba(239, 68, 68, 0.08) !important;
    }
    .route-card {
        border-left: 6px solid #3b82f6 !important;
        background: rgba(59, 130, 246, 0.08) !important;
    }
    .shelter-card {
        border-left: 6px solid #10b981 !important;
        background: rgba(16, 185, 129, 0.08) !important;
    }
    
    /* Status Badges */
    .status-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 9999px;
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .badge-critical { background-color: #ef4444; color: white; }
    .badge-high { background-color: #f97316; color: white; }
    .badge-medium { background-color: #eab308; color: black; }
    .badge-low { background-color: #3b82f6; color: white; }
    
    /* Custom buttons */
    .stButton>button {
        background: linear-gradient(135deg, #ff4b4b 0%, #d32f2f 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.3);
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #ff6b6b 0%, #e53935 100%);
        transform: translateY(-1px);
        box-shadow: 0 6px 20px rgba(255, 75, 75, 0.4);
    }
    
    /* Tabs custom styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #121520;
        padding: 8px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
        border-radius: 8px;
        color: #94a3b8;
        font-weight: 600;
        border: none;
        transition: all 0.2s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: white;
        background-color: rgba(255, 255, 255, 0.05);
    }
    .stTabs [aria-selected="true"] {
        background-color: #ff4b4b !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(255, 75, 75, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Helper function for text-to-speech
def speak_instructions(text):
    """Injects lightweight JS to read out text using browser speechSynthesis."""
    # Strip markdown markers for cleaner narration
    clean_text = text.replace("`", "").replace("*", "").replace("#", "").replace("[ ]", "").replace("[x]", "").replace("-", " ")
    clean_text = clean_text.replace("'", "\\'").replace('"', '\\"').replace("\n", " ")
    # Take first 500 characters to keep it brief and responsive
    clean_text = clean_text[:500] + "..." if len(clean_text) > 500 else clean_text
    
    st.components.v1.html(
        f"""
        <script>
            if ('speechSynthesis' in window) {{
                window.speechSynthesis.cancel();
                const utterance = new SpeechSynthesisUtterance("{clean_text}");
                utterance.rate = 1.0;
                utterance.pitch = 1.0;
                window.speechSynthesis.speak(utterance);
            }}
        </script>
        """,
        height=0,
        width=0
    )

# App Title & Subtitle Banner
col_title, col_status = st.columns([4, 1])
with col_title:
    st.markdown("""
    <div style='margin-bottom: 25px;'>
        <h1 style='font-size: 3rem; margin: 0; background: linear-gradient(135deg, #ff4b4b 0%, #ff8f00 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>SafePath AI</h1>
        <p style='font-size: 1.1rem; color: #94a3b8; margin: 5px 0 0 0;'>Multi-Agent Emergency Response & Evacuation Assistant</p>
    </div>
    """, unsafe_allow_html=True)

# Session State Initializations
if "active_incident" not in st.session_state:
    st.session_state.active_incident = None
if "incident_logs" not in st.session_state:
    st.session_state.incident_logs = []
if "drone_coords" not in st.session_state:
    st.session_state.drone_coords = []
if "drone_feed" not in st.session_state:
    st.session_state.drone_feed = ""
if "drone_status" not in st.session_state:
    st.session_state.drone_status = "Standby"
if "telemetry_data" not in st.session_state:
    st.session_state.telemetry_data = {}

# Sidebar Configuration Panel
st.sidebar.markdown("<h2 style='color:#ff4b4b; font-size: 1.5rem; margin-bottom: 20px;'>🛠️ Command Center</h2>", unsafe_allow_html=True)

# API Keys Configuration
api_key_input = st.sidebar.text_input(
    "Google Gemini API Key",
    value=os.getenv("GEMINI_API_KEY", ""),
    type="password",
    help="Get a key from Google AI Studio. Leave empty to simulate using Offline Mode."
)

# Offline Mode Simulator Toggle
offline_mode = st.sidebar.checkbox(
    "Force Offline Mode Simulator",
    value=False,
    help="Bypasses Gemini API calls and uses local offline models/checklists to demonstrate functionality without internet."
)

st.sidebar.markdown("---")

# Quick SOS Trigger Panel
st.sidebar.markdown("### 🚨 Quick SOS Triggers")
preset_scenario = st.sidebar.selectbox(
    "Select Presets",
    [
        "None",
        "Flood - Austin, Texas",
        "Earthquake - San Francisco, California",
        "Cyclone - Miami, Florida",
        "Forest Fire - Tokyo, Japan"
    ]
)

# Render Status Indicator in top right
with col_status:
    mode_text = "OFFLINE SIMULATION" if (offline_mode or not api_key_input) else "ONLINE (GEMINI)"
    dot_class = "danger" if (offline_mode or not api_key_input) else ""
    st.markdown(f"""
    <div style='text-align: right; padding-top: 15px;'>
        <div class='status-badge' style='background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); padding: 8px 12px;'>
            <span class='pulse-dot {dot_class}'></span>
            <strong style='color:#e2e8f0;'>{mode_text}</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Main Dashboard Navigation Tabs
tab_incident, tab_map, tab_telemetry, tab_broadcast = st.tabs([
    "🚨 Incident Center", 
    "🗺️ Evacuation & Drone Ops", 
    "📈 Predictive Telemetry", 
    "📢 Broadcast & Translate"
])

# Create orchestrator and other sub-agents
orchestrator = OrchestratorAgent()

# ----------------- TAB 1: INCIDENT CENTER -----------------
with tab_incident:
    st.markdown("""
    <div class='glass-card'>
        <h3>🚨 Incident Command Desk</h3>
        <p style='color: #94a3b8;'>Describe the emergency incident location and conditions below. The Coordinator Agent will automatically delegate tasks to assessment, routing, shelter, and supply advisors.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Input incident scenario
    custom_scenario = ""
    if preset_scenario != "None":
        if preset_scenario == "Flood - Austin, Texas":
            custom_scenario = "Severe flooding in downtown Austin, Texas near the Colorado River. Water level rising fast, local roads blocked, citizens seeking dry ground and shelter."
        elif preset_scenario == "Earthquake - San Francisco, California":
            custom_scenario = "Magnitude 6.8 earthquake in San Francisco. Bridge structural damage reported near downtown. Structural debris blocking main routes, need medical shelter info."
        elif preset_scenario == "Cyclone - Miami, Florida":
            custom_scenario = "Category 4 Cyclone approaching Miami, Florida. Extremely high wind speeds, heavy rain storm surge. Evacuations required away from the coast."
        elif preset_scenario == "Forest Fire - Tokyo, Japan":
            custom_scenario = "Rapidly spreading brush fire near Tokyo outer suburbs. Smoke inhalation hazard, dry wind blowing fire south. Residents require safe escape vectors."
            
    scenario_input = st.text_area(
        "Enter Emergency Details (Location, Hazard, Population Needs):",
        value=custom_scenario,
        placeholder="Type here, e.g. Flash flooding in Austin, TX near 5th St, roads are impassable...",
        height=100
    )
    
    col_btn_mic, col_btn_go = st.columns([3, 1])
    
    with col_btn_mic:
        # Browser-based speech-to-text SOS recorder
        st.markdown("""
        <div style="background: rgba(255,255,255,0.02); padding: 8px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.05); display: flex; align-items: center; gap: 10px;">
            <button id="start-record-btn" onclick="startDictation()" style="background:#ef4444; border:none; padding:8px 16px; border-radius:6px; color:white; font-weight:bold; cursor:pointer;">
                🎙️ Click to Speak SOS
            </button>
            <span id="speech-status" style="font-size: 13px; color: #ffc107;">Ready</span>
        </div>
        
        <script>
            function startDictation() {
                if (window.hasOwnProperty('webkitSpeechRecognition')) {
                    var recognition = new webkitSpeechRecognition();
                    recognition.continuous = false;
                    recognition.interimResults = false;
                    recognition.lang = "en-US";
                    recognition.start();
                    
                    document.getElementById('speech-status').innerText = "Listening... Speak clearly.";
                    document.getElementById('start-record-btn').style.background = "#b91c1c";
                    
                    recognition.onresult = function(e) {
                        var text = e.results[0][0].transcript;
                        document.getElementById('speech-status').innerText = "Success: " + text;
                        document.getElementById('start-record-btn').style.background = "#ef4444";
                        
                        // Find streamlit text area and inject value
                        // Find the text area element in Streamlit
                        const textAreas = window.parent.document.querySelectorAll('textarea');
                        if (textAreas.length > 0) {
                            textAreas[0].value = text;
                            textAreas[0].dispatchEvent(new Event('input', { bubbles: true }));
                        }
                    };
                    
                    recognition.onerror = function(e) {
                        document.getElementById('speech-status').innerText = "Speech Error: " + e.error;
                        document.getElementById('start-record-btn').style.background = "#ef4444";
                    }
                } else {
                    document.getElementById('speech-status').innerText = "Speech API not supported in browser.";
                }
            }
        </script>
        """, unsafe_allow_html=True)
        
    with col_btn_go:
        submit_btn = st.button("Generate Evacuation Plan", use_container_width=True)
        
    if submit_btn and scenario_input:
        with st.spinner("🚨 Contacting Multi-Agent Command... assessment in progress..."):
            # Determine incident type for coordinates and telemetry
            disaster_type = "Flood"
            for term in ["earthquake", "shake", "tremor"]:
                if term in scenario_input.lower(): disaster_type = "Earthquake"
            for term in ["fire", "smoke", "blaze"]:
                if term in scenario_input.lower(): disaster_type = "Fire"
            for term in ["cyclone", "hurricane", "wind"]:
                if term in scenario_input.lower(): disaster_type = "Cyclone"
                
            # Geocode coordinate simulation
            lat, lon, parsed_city = get_location_coordinates(scenario_input)
            
            st.session_state.active_incident = {
                "scenario": scenario_input,
                "city": parsed_city,
                "disaster_type": disaster_type,
                "lat": lat,
                "lon": lon,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Execute coordinator agent response
            response = orchestrator.coordinate_response(
                scenario_input, 
                api_key=api_key_input, 
                offline=offline_mode
            )
            st.session_state.active_incident["report"] = response
            
            # Add to audit log
            st.session_state.incident_logs.append({
                "time": st.session_state.active_incident["time"],
                "location": parsed_city,
                "type": disaster_type,
                "description": scenario_input
            })
            
    # Render Active Response Plan
    if st.session_state.active_incident:
        inc = st.session_state.active_incident
        
        st.markdown("---")
        st.markdown(f"## 🚨 Active Incident Operations: **{inc['city']}** ({inc['disaster_type']})")
        st.caption(f"Dispatched: {inc['time']}")
        
        # Audio Narration Button
        if st.button("🔊 Read Evacuation Guide Aloud"):
            speak_instructions(inc["report"])
            st.success("Reading guidelines aloud via text-to-speech...")
            
        # Display the response using custom card columns
        report_text = inc["report"]
        
        # Split report by main headers if formatted properly, or print
        st.markdown(f"""
        <div class="glass-card">
            {report_text}
        </div>
        """, unsafe_allow_html=True)
        
    else:
        st.info("👈 Enter details or click a 'Quick SOS Preset' in the sidebar, then press 'Generate Evacuation Plan' to start.")

# ----------------- TAB 2: EVACUATION & DRONE OPS -----------------
with tab_map:
    st.markdown("""
    <div class='glass-card'>
        <h3>🗺️ Evacuation Map & Drone Surveillance Center</h3>
        <p style='color: #94a3b8;'>Monitor nearby shelters, hospitals, and designated active hazard zones. Deploy automated camera drones to scout road blockages.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.active_incident:
        inc = st.session_state.active_incident
        lat, lon = inc["lat"], inc["lon"]
        disaster = inc["disaster_type"]
        
        # Grid layout: Map on the left, Drone dispatch on the right
        col_map, col_drone = st.columns([3, 2])
        
        # Fetch facilities nearby
        facilities = get_nearby_facilities(lat, lon, disaster)
        
        with col_map:
            st.markdown("#### Live Geospatial Operations Map")
            
            # Create interactive folium map using dark tiles for premium style
            m = folium.Map(location=[lat, lon], zoom_start=14, tiles='CartoDB dark_matter')
            
            # Add incident marker
            folium.Marker(
                [lat, lon],
                popup="🚨 ACTIVE INCIDENT ZONE",
                icon=folium.Icon(color="red", icon="warning-sign")
            ).add_to(m)
            
            # Draw a circle showing hazard perimeter
            folium.Circle(
                location=[lat, lon],
                radius=1000,
                color="#ef4444",
                fill=True,
                fill_color="#ef4444",
                fill_opacity=0.1
            ).add_to(m)
            
            # Plot shelters and hospitals
            for f in facilities:
                icon_color = "green" if f["type"] == "Shelter" else ("blue" if f["type"] == "Hospital" else "orange")
                icon_glyph = "home" if f["type"] == "Shelter" else ("plus" if f["type"] == "Hospital" else "remove")
                
                folium.Marker(
                    [f["lat"], f["lon"]],
                    popup=f"<strong>{f['name']}</strong><br>Type: {f['type']}<br>Distance: {f['distance_km']} km<br>Status: {f['status']}",
                    icon=folium.Icon(color=icon_color, icon=icon_glyph)
                ).add_to(m)
                
            # If drone coordinates exist, draw drone location and path
            if len(st.session_state.drone_coords) > 0:
                # Last coordinate is the current drone position
                drone_now = st.session_state.drone_coords[-1]
                folium.Marker(
                    drone_now,
                    popup="🚁 Drone Scout-1 (Active)",
                    icon=folium.Icon(color="purple", icon="plane")
                ).add_to(m)
                
                # Draw flight path line
                folium.PolyLine(
                    st.session_state.drone_coords,
                    color="#a855f7",
                    weight=3,
                    opacity=0.8
                ).add_to(m)
            
            # Display Folium map
            st_folium(m, height=450, width=700)
            
        with col_drone:
            st.markdown("#### 🚁 Drone Scout-1 Controls")
            
            # Status card
            battery = 94 if st.session_state.drone_status == "Scouting" else 100
            st.markdown(f"""
            <div class='glass-card' style='background: rgba(168, 85, 247, 0.08); border-color: rgba(168, 85, 247, 0.2);'>
                <p style='margin:0; font-size:12px; text-transform:uppercase; color:#c084fc;'>Active System Feed</p>
                <h4 style='margin: 5px 0 0 0;'>Drone Scout Status: <strong>{st.session_state.drone_status}</strong></h4>
                <div style='margin-top:10px;'>
                    <span style='margin-right:15px;'>🔋 Battery: <strong>{battery}%</strong></span>
                    <span>📡 Link Strength: <strong>98%</strong></span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            btn_drone = st.button("🛰️ Dispatch Drone Survey", use_container_width=True)
            
            if btn_drone:
                st.session_state.drone_status = "Scouting"
                st.session_state.drone_coords = []
                st.session_state.drone_feed = "Launching drone from base..."
                
                # Simulate incremental flight path towards the incident
                progress_bar = st.progress(0)
                status_placeholder = st.empty()
                
                # Predefined steps towards incident
                for i in range(5):
                    pct = (i + 1) * 20
                    progress_bar.progress(pct)
                    
                    # Incremental coords moving closer
                    step_lat = lat + (0.015 - (i * 0.003))
                    step_lon = lon + (-0.015 + (i * 0.003))
                    st.session_state.drone_coords.append((step_lat, step_lon))
                    
                    status_placeholder.text(f"Scouting Path - Sector {i+1}/5 Analyzed...")
                    time.sleep(0.5)
                
                # Call Drone Surveillance Agent via Gemini
                drone_agent = DroneSurveillanceAgent()
                scout_feed = drone_agent.run(
                    f"Describe real-time damage and roads near coordinates: {lat}, {lon} for {disaster} disaster.",
                    api_key=api_key_input,
                    offline=offline_mode
                )
                
                st.session_state.drone_feed = scout_feed
                st.session_state.drone_status = "Standby (Data Collected)"
                st.rerun()
                
            if st.session_state.drone_feed:
                st.markdown("##### Real-Time Aerial Reconnaissance Feed")
                st.info(st.session_state.drone_feed)
                
        # Hospital & Shelter Table
        st.markdown("#### Shelter & Hospital Directory")
        st.dataframe(
            pd.DataFrame([
                {
                    "Name": f["name"],
                    "Category": f["type"],
                    "Distance (km)": f["distance_km"],
                    "Capacity/Availability": f["capacity"],
                    "Operations Status": f["status"],
                    "Resources Provided": f["amenities"]
                } for f in facilities
            ]),
            use_container_width=True
        )
        
    else:
        st.info("🚨 Please input an active incident in the 'Incident Center' to load map operations.")

# ----------------- TAB 3: PREDICTIVE TELEMETRY -----------------
with tab_telemetry:
    st.markdown("""
    <div class='glass-card'>
        <h3>📈 Anomaly Telemetry Dashboard</h3>
        <p style='color: #94a3b8;'>Real-time AI telemetry feed. Monitored environmental sensors raise early-warning triggers if thresholds are crossed.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col_sel, col_empty = st.columns([2, 2])
    with col_sel:
        monitored_disaster = st.selectbox(
            "Select Telemetry Sensor Array",
            ["Flood Sensors (River gauges)", "Earthquake Sensors (Seismometers)", "Wildfire Thermal Sensors", "Cyclone Wind Telemetry"]
        )
        
    disaster_mapping = {
        "Flood Sensors (River gauges)": "Flood",
        "Earthquake Sensors (Seismometers)": "Earthquake",
        "Wildfire Thermal Sensors": "Fire",
        "Cyclone Wind Telemetry": "Cyclone"
    }
    
    disaster_key = disaster_mapping[monitored_disaster]
    df_telemetry, metric_name, threshold = generate_mock_telemetry(disaster_key)
    
    # Highlight current reading (last row)
    current_val = df_telemetry.iloc[-1][metric_name]
    
    col_stat1, col_stat2 = st.columns([1, 2])
    with col_stat1:
        is_danger = current_val >= threshold
        status_text = "DANGER - EXCEEDS SAFETY LIMIT" if is_danger else "NORMAL OPERATIONAL LEVELS"
        text_color = "#ef4444" if is_danger else "#10b981"
        st.markdown(f"""
        <div class='glass-card' style='text-align: center; border-color: {text_color}; background: rgba(0,0,0,0.2);'>
            <p style='margin:0; font-size:12px; color:#94a3b8;'>Current Reading ({metric_name})</p>
            <h1 style='color: {text_color}; font-size: 2.8rem; margin: 10px 0;'>{current_val}</h1>
            <p style='margin:0; font-size:13px; font-weight:bold; color: {text_color};'>{status_text}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Immediate evacuation advice based on sensor anomaly
        if is_danger:
            st.markdown(f"""
            <div style='background: rgba(239,68,68,0.1); border: 1px solid #ef4444; border-radius: 8px; padding: 12px; font-size: 13px; color: #fecaca;'>
                <strong>⚠️ Threshold Alarm Tripped:</strong> Sensory metrics indicate imminent hazard. The Predictive Telemetry Agent recommends initiating local safety protocols.
            </div>
            """, unsafe_allow_html=True)
            
    with col_stat2:
        st.markdown(f"#### 24-Hour Telemetry Graph (Current Level vs. safety limit: {threshold})")
        # Line chart showing history and safety limit line
        st.line_chart(df_telemetry.set_index("Time"), y=[metric_name, "Safety Threshold"])

# ----------------- TAB 4: BROADCAST & TRANSLATE -----------------
with tab_broadcast:
    st.markdown("""
    <div class='glass-card'>
        <h3>📢 Multilingual Broadcast Center</h3>
        <p style='color: #94a3b8;'>Generate high-impact, verified alerts across multiple channels (SMS, Radio, and Social Media) and instantly translate them for local and non-English speaking communities.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col_tr_in, col_tr_out = st.columns([1, 1])
    
    with col_tr_in:
        st.markdown("#### 1. Generate Emergency Announcement")
        
        announcement_scenario = st.text_area(
            "Draft Message Prompt / Context:",
            value=st.session_state.active_incident["scenario"] if st.session_state.active_incident else "Heavy rain flooding in local sectors.",
            height=80
        )
        
        btn_alert = st.button("Generate Channel Alerts", use_container_width=True)
        
        alerts_output = ""
        if btn_alert:
            with st.spinner("Drafting broadcast campaigns..."):
                alert_agent = CommunityAlertAgent()
                alerts_output = alert_agent.run(
                    announcement_scenario,
                    api_key=api_key_input,
                    offline=offline_mode
                )
                st.session_state.drafted_alerts = alerts_output
                
        if "drafted_alerts" in st.session_state:
            st.markdown("##### Channels Generated:")
            st.markdown(st.session_state.drafted_alerts)
            
    with col_tr_out:
        st.markdown("#### 2. Local Language Translation")
        
        target_lang = st.selectbox(
            "Translate Alert into Language:",
            ["Spanish", "Hindi", "French", "Vietnamese", "Japanese", "German"]
        )
        
        text_to_translate = st.text_area(
            "Text to Translate:",
            value=st.session_state.get("drafted_alerts", "EVACUATE IMMEDIATELY. Go to the nearest safe shelter."),
            height=130
        )
        
        btn_translate = st.button("🔊 Translate & Speak Alert", use_container_width=True)
        
        if btn_translate:
            with st.spinner(f"Translating to {target_lang}..."):
                trans_agent = TranslationAgent()
                translation_result = trans_agent.run(
                    f"Translate the following text into {target_lang}:\n\n{text_to_translate}",
                    api_key=api_key_input,
                    offline=offline_mode
                )
                st.session_state.translated_result = translation_result
                
        if "translated_result" in st.session_state:
            st.markdown(f"##### Translated Copy ({target_lang}):")
            st.info(st.session_state.translated_result)
            
            if st.button("🔊 Read Translation Aloud"):
                speak_instructions(st.session_state.translated_result)

# Audit Log at Footer
st.markdown("---")
st.markdown("### 📋 Emergency Dispatch Logs (Session)")
if len(st.session_state.incident_logs) > 0:
    st.dataframe(pd.DataFrame(st.session_state.incident_logs), use_container_width=True)
else:
    st.caption("No active alerts generated in this session yet.")
