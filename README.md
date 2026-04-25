# 🛡️ AI Fraud Shield: AtherX Pay Edition

**A high-fidelity, mission-critical financial defense command center for the UPI ecosystem.**

![AtherX Pay UI Mockup](https://raw.githubusercontent.com/placeholder/mockup.png)

## 💎 Project Overview
AI Fraud Shield is a professional-grade cybersecurity platform that fuses **160-point Machine Learning forensics** with **Behavioral Biometrics** and **Global Tactical Mapping**. Designed with a "Dribbble-shot" premium aesthetic, it features the **AtherX Pay** mobile simulator and a cinematic **AI Scam Interceptor** to stop financial crimes in real-time.

## 🚀 Key Features
*   **🧠 160-Point Forensic Engine**: Powered by XGBoost and SHAPley explainability, providing human-readable briefings for every AI decision.
*   **⚡ AI Scam Interceptor**: A dramatic, cinematic UI overlay that blurs the dashboard and pulses a "SCAM ALERT" when high-risk entities are detected.
*   **⌨️ Behavioral Biometrics**: Tracks keystroke dynamics (typing rhythm) to detect bot-operated devices or unauthorized users.
*   **🌍 Tactical Geospatial Intelligence**: A live Leaflet-powered map tracking threat origins from global hotspots (Lagos, St. Petersburg, Shenzhen).
*   **📱 AtherX Pay Terminal**: A high-end glassmorphism mobile simulator for live transaction injection and forensic testing.
*   **📊 Cross-Bank Consortium**: Visualizes fraud rings and cluster analysis using graph-based node-link diagrams.

## 🛠️ Tech Stack
*   **Frontend**: React (Vite), Recharts, Leaflet.js, Glassmorphism CSS.
*   **Backend**: FastAPI (Python), XGBoost, SHAP, Redis, Motor (MongoDB).
*   **Security**: IPStack, Numverify, Dark-Web Leak Intelligence.

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/fraud-shield.git
cd fraud-shield
```

### 2. Backend Setup
```bash
cd upi_fraud_shield
pip install -r requirements.txt
python main.py
```

### 3. Frontend Setup
```bash
npm install
npm run dev
```

### 4. Public Gateway (Optional)
To connect an online UPI app or external device:
```bash
npx localtunnel --port 8001
```

## 📡 API Integration
Your external apps can "beam" data directly into the dashboard:
**`POST /external_inject`**
```json
{
  "sender_name": "AtherX_User",
  "amount": 75000,
  "is_vpn": true,
  "gps_lat": 6.5244,
  "gps_long": 3.3792
}
```

## 🎨 Design Philosophy
The UI follows a **"War Room" Glassmorphism** aesthetic, utilizing a deep `#0f1115` palette with vibrant Indigo and Emerald gradients. Every micro-animation is tuned for professional, mission-critical situational awareness.

---
**Built for the Innovitus Hackathon 2026.** 🛡️🚀💎
