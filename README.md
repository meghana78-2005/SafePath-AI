# 🚨 SafePath AI – Multi-Agent Emergency Response Assistant

> **Track: Agents for Good** | Built with Google Gemini API + Python + Streamlit

SafePath AI is an intelligent, multi-agent disaster response system that helps citizens, NGOs, emergency response teams, and government authorities navigate emergencies in real time. It uses specialized AI agents powered by Google Gemini to provide coordinated evacuation guidance, shelter locations, supply checklists, drone surveillance, predictive telemetry alerts, and multilingual broadcast capabilities.

---

## 🎯 Problem Statement

When floods, earthquakes, cyclones, fires, or road accidents happen, people often don't know:
- Where the nearest safe shelter is
- Which roads are blocked
- Where hospitals are available
- What emergency supplies are needed
- How to contact emergency services
- How to communicate in different languages

## 💡 Our Solution

SafePath AI deploys a **multi-agent AI pipeline** where each specialist agent handles a critical slice of the emergency response:

| Agent | Role |
|---|---|
| 🧠 **Orchestrator Agent** | Coordinates all agents and generates a unified emergency response plan |
| 🔍 **Emergency Assessment Agent** | Evaluates incident reports and determines severity levels |
| 🗺️ **Safe Route Planner Agent** | Generates safe evacuation vectors and road hazard warnings |
| 🏥 **Hospital & Shelter Finder Agent** | Locates nearby shelters, hospitals, and safe zones |
| 🎒 **Emergency Supply Advisor Agent** | Generates disaster-specific survival kit checklists |
| 🌍 **Translation Agent** | Translates emergency instructions into multiple languages |
| 📢 **Community Alert Agent** | Drafts SMS, radio, and social media emergency broadcasts |
| 🚁 **Drone Surveillance Agent** | Simulates aerial reconnaissance reports from drone camera feeds |
| 📈 **Predictive Telemetry Agent** | Analyzes sensor data (water, seismic, thermal, wind) and raises early alerts |

---

## ✨ Features

- **🎙️ Voice SOS** – Speak your emergency via Web Speech API; responses read aloud via TTS
- **🗺️ Interactive Dark Map** – Folium geospatial map with shelter, hospital, and hazard markers
- **🚁 Drone Dispatch Simulator** – Simulate drone flight paths and receive AI camera reconnaissance feeds
- **📈 Predictive Telemetry** – Live sensor anomaly detection across flood, seismic, thermal, and wind arrays
- **📢 Multilingual Broadcast** – Generate and translate emergency alerts into 6+ languages
- **📴 Offline Mode Simulator** – Works without internet/API key using high-fidelity simulated intelligence
- **🕶️ Premium Dark UI** – Glassmorphism design with micro-animations, custom fonts, and pulsing status indicators

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python 3.11+** | Core backend |
| **Streamlit** | Web dashboard UI |
| **Google Gemini API (`google-genai`)** | Multi-agent AI intelligence |
| **Folium + streamlit-folium** | Interactive geospatial maps |
| **pandas / numpy** | Data processing & telemetry simulation |
| **python-dotenv** | Secure API key management |

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/meghana78-2005/safepath-ai.git
cd safepath-ai
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API Key
```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```
> Get your free API key from [Google AI Studio](https://aistudio.google.com/)

### 4. Run the App
```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501**

> **No API key?** Toggle **"Force Offline Mode Simulator"** in the sidebar to explore all features with built-in simulated intelligence.

---

## 📸 Screenshots

![SafePath AI Dashboard](./docs/dashboard.png)

---

## 🤝 Target Users

- 🏘️ **Citizens** – Receive real-time evacuation guidance
- 🚒 **Emergency Response Teams** – Coordinate resources efficiently
- 🌐 **NGOs** – Broadcast multilingual community alerts
- 🏛️ **Government Authorities** – Monitor disaster telemetry and coordinate response

---

## 🔮 Future Roadmap

- [ ] Offline AI mode (on-device model inference)
- [ ] Real drone integration via drone SDK APIs
- [ ] Voice assistant (fully hands-free operation)
- [ ] Live satellite imagery updates
- [ ] Predictive disaster alerts using historical climate data
- [ ] Real Firebase integration for crowd-sourced alert sharing

---

## 👩‍💻 Built For

**Google Gemini API Developer Competition** – *Agents for Good Track*

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
