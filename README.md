<div align="center">

<img src="docs/banner.png" alt="SafePath AI Banner" width="100%"/>

# 🚨 SafePath AI

### Multi-Agent Emergency Response & Evacuation Assistant

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-API-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
[![Track](https://img.shields.io/badge/Track-Agents%20for%20Good-10b981?style=for-the-badge)](https://ai.google.dev)

**[Live Demo](#-getting-started) · [Architecture](#-system-architecture) · [Features](#-features) · [Installation](#-installation)**

</div>

---

## 🌍 Problem Statement

Every year, disasters claim thousands of lives — not just from the disaster itself, but from **confusion, lack of coordination, and poor information flow**. When floods, earthquakes, cyclones, fires, or road accidents strike, affected people face critical unknowns:

| ❓ Challenge | 💀 Impact |
|---|---|
| Where is the nearest safe shelter? | People remain in danger zones |
| Which roads are blocked? | Vehicles trapped or in danger |
| Where are hospitals and which have capacity? | Injured don't receive timely care |
| What emergency supplies do I need? | Families are underprepared |
| How do I contact emergency services? | Critical delays in response |
| How do I communicate in different languages? | Non-native speakers left behind |

**SafePath AI solves this** by deploying a coordinated team of specialized AI agents that work together to provide real-time emergency guidance, evacuation routing, shelter discovery, supply checklists, multilingual communication, and disaster telemetry alerts — all from a single, beautiful interface.

---

## 🤖 System Architecture

<div align="center">
<img src="docs/architecture.png" alt="SafePath AI Multi-Agent Architecture" width="85%"/>
</div>

### How the Agent Pipeline Works

```
User Emergency Input
        │
        ▼
┌───────────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR AGENT                         │
│         Coordinates all sub-agents, compiles unified          │
│                  emergency response report                    │
└───────────────────────────────────────────────────────────────┘
        │
        ├──────────────────────────────────────────┐
        │                                          │
        ▼                                          ▼
┌───────────────┐                        ┌───────────────────┐
│  Emergency    │                        │  Safe Route       │
│  Assessment   │──────────────────────▶│  Planner Agent    │
│  Agent        │  Assessment feeds      │                   │
│  🔍 Severity  │  into routing          │  🗺️ Evacuation    │
│  analysis     │                        │  vectors & paths  │
└───────────────┘                        └───────────────────┘
        │                                          │
        ▼                                          ▼
┌───────────────┐                        ┌───────────────────┐
│  Hospital &   │                        │  Emergency Supply │
│  Shelter      │                        │  Advisor Agent    │
│  Finder Agent │                        │                   │
│  🏥 Nearest   │                        │  🎒 Survival      │
│  facilities   │                        │  kit checklists   │
└───────────────┘                        └───────────────────┘
        │                                          │
        ▼                                          ▼
┌───────────────┐                        ┌───────────────────┐
│  Translation  │                        │  Community Alert  │
│  Agent        │                        │  Agent            │
│               │                        │                   │
│  🌍 6+ langs  │                        │  📢 SMS, Radio,   │
│  real-time    │                        │  Social Media     │
└───────────────┘                        └───────────────────┘
        │                                          │
        ▼                                          ▼
┌───────────────┐                        ┌───────────────────┐
│  Drone        │                        │  Predictive       │
│  Surveillance │                        │  Telemetry Agent  │
│  Agent        │                        │                   │
│  🚁 Aerial    │                        │  📈 Sensor        │
│  recon feeds  │                        │  anomaly alerts   │
└───────────────┘                        └───────────────────┘
```

---

## ✨ Features

<div align="center">
<img src="docs/features.png" alt="SafePath AI Features Overview" width="85%"/>
</div>

### Core Capabilities

| Feature | Description |
|---|---|
| 🎙️ **Voice SOS** | Speak your emergency. Browser speech recognition captures your SOS, agents respond, and TTS reads back evacuation instructions aloud. |
| 🗺️ **Live Geospatial Map** | Dark-themed Folium map with real-time markers for shelters (green), hospitals (blue), and hazard zones (orange). Drone flight paths drawn in purple. |
| 🚁 **Drone Dispatch Center** | Simulate drone reconnaissance flights over the disaster area. Receive AI-generated camera reconnaissance feeds describing what the drone sees. |
| 📈 **Predictive Telemetry** | Real-time sensor graphs for flood water levels, seismic tremor indices, ambient temperature (fire), and wind speeds (cyclone). Automated anomaly alerts when thresholds are crossed. |
| 📢 **Broadcast Center** | Generate emergency announcements in 3 formats: SMS (WEA, under 90 chars), Radio script (30-second read), and Social Media post with hashtags. |
| 🌍 **Multilingual Translation** | Instantly translate emergency alerts into Spanish, Hindi, French, Vietnamese, Japanese, and German. |
| 📴 **Offline Mode Simulator** | Full functionality without internet connection or API key. High-fidelity simulated intelligence for demonstrations and training. |
| 🧠 **Orchestrator Agent** | Pipelines all sub-agents automatically. Submit one emergency description and receive a complete, unified response report from all agents. |

---

## 📁 Project Structure

```
SafePath-AI/
├── app.py                  # Main Streamlit dashboard (UI, tabs, styling)
├── agents.py               # All specialized AI agents + Orchestrator
├── utils.py                # Helpers: coordinates, telemetry, mock data
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
├── README.md               # This file
└── docs/
    ├── banner.png          # Dashboard banner
    ├── architecture.png    # Agent architecture diagram
    └── features.png        # Feature overview grid
```

---

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/meghana78-2005/SafePath-AI.git
cd SafePath-AI
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Key

```bash
# Copy the example environment file
cp .env.example .env
```

Open `.env` in a text editor and add your Gemini API key:
```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

> 🔑 Get a **free** Gemini API Key from [Google AI Studio](https://aistudio.google.com/)

### Step 4: Run the Application
```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501** 🎉

---

## 💡 Usage Guide

### Quick Start (No API Key Required)

1. Launch the app with `streamlit run app.py`
2. In the **sidebar**, toggle **"Force Offline Mode Simulator"** ✅
3. Select a **Quick SOS Preset** (e.g., "Flood - Austin, Texas")
4. Click **"Generate Evacuation Plan"**
5. Explore all tabs: Map, Telemetry, and Broadcast

### With Google Gemini API

1. Add your `GEMINI_API_KEY` to the `.env` file
2. Enter it in the sidebar or it loads automatically
3. Type or **speak** a real emergency scenario
4. Watch the multi-agent pipeline generate a complete response

### Workflow Demo

```
1. 🎙️ Speak: "Heavy flooding in Austin Texas, roads blocked, need shelter"
       ↓
2. 🧠 Orchestrator analyzes and distributes to all agents
       ↓
3. 🔍 Assessment Agent → Severity: HIGH, Flood Stage: Critical
   🗺️ Route Agent     → Head North-East, avoid river underpasses
   🏥 Shelter Agent   → Red Cross Shelter 1.2km away, OPEN
   🎒 Supply Agent    → Water, Food, First Aid Kit checklist
       ↓
4. 🗺️ Map shows markers for shelters, hospitals, and hazard zones
5. 🚁 Dispatch drone → AI camera feed from affected area
6. 📈 Telemetry shows water rising past 2.5m threshold → DANGER
7. 📢 Generate SMS alert → Translate to Spanish, Hindi, French
8. 🔊 TTS reads the full evacuation plan aloud
```

---

## 🧪 Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Frontend** | Streamlit 1.x | Web dashboard with tabs, widgets, and custom CSS |
| **AI Engine** | Google Gemini 2.5 Flash (`google-genai`) | Multi-agent intelligence and response generation |
| **Mapping** | Folium + streamlit-folium | Interactive dark-theme geospatial maps |
| **Data** | pandas + numpy | Telemetry data simulation and processing |
| **Voice** | Web Speech API (browser-native) | Speech-to-text SOS + Text-to-speech narration |
| **Config** | python-dotenv | Secure API key management |
| **Style** | Custom CSS (Glassmorphism) | Premium dark UI with animations |

---

## 👥 Target Users

```
┌─────────────────────────────────────────────────┐
│                  CITIZENS                        │
│  • Real-time evacuation guidance                 │
│  • Nearest shelter and hospital info             │
│  • Survival kit checklists                       │
└─────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────┐
│           EMERGENCY RESPONSE TEAMS               │
│  • Coordinated multi-agent intelligence          │
│  • Drone reconnaissance simulation               │
│  • Resource allocation guidance                  │
└─────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────┐
│                    NGOs                          │
│  • Multi-language community alerts               │
│  • Broadcast in SMS, Radio, Social Media         │
└─────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────┐
│           GOVERNMENT AUTHORITIES                 │
│  • Predictive telemetry monitoring               │
│  • Early warning anomaly detection               │
│  • Incident audit logs per session               │
└─────────────────────────────────────────────────┘
```

---

## 🔮 Future Roadmap

- [ ] 📵 **True Offline AI** – On-device model inference (Gemma / llama.cpp)
- [ ] 🚁 **Real Drone Integration** – DJI SDK / ArduPilot telemetry feed
- [ ] 🎙️ **Fully Hands-Free Voice Mode** – End-to-end voice navigation
- [ ] 🛰️ **Live Satellite Updates** – Integration with Copernicus/Sentinel imagery
- [ ] 🔮 **Predictive Disaster Forecasting** – ML on historical climate data
- [ ] 🔥 **Firebase Real-Time DB** – Crowd-sourced incident reporting and sharing
- [ ] 📱 **Mobile App** – React Native or Flutter wrapper

---

## 🏆 Competition

**Google Gemini API Developer Competition**

> **Track: Agents for Good** — Building AI that protects and empowers communities in times of crisis.

---

## 👩‍💻 Author

**Meghana** ([@meghana78-2005](https://github.com/meghana78-2005))

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built with ❤️ to save lives using AI**

*SafePath AI — Because every second counts.*

</div>
