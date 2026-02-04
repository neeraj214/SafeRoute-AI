# 🛡️ SafeRoute AI
### Intelligent Journey Tracking & Auto-Notification Agent

![Project Status](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)
![Python](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Kotlin](https://img.shields.io/badge/Mobile-Android%20(Kotlin)-3DDC84?style=for-the-badge&logo=android&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

**SafeRoute AI** is a privacy-first, offline-capable safety application designed to track a user's journey between predefined locations (e.g., Home ↔ College) and automatically notify family members upon arrival, departure, or anomaly detection.

---

## 🚧 Current Project Status

| Component | Status | Description |
|-----------|--------|-------------|
| **Backend API** | ✅ Completed | FastAPI server with User, Journey, and Config endpoints is fully functional. |
| **Database** | ✅ Completed | SQLite integration with SQLAlchemy ORM is ready. |
| **AI Engine** | ⚠️ Prototype | Random Forest (ETA) and Isolation Forest (Anomaly) models are implemented but need real-world training data. |
| **Mobile App** | 🔄 In Progress | Core logic (FSM, Location Service) is written in Kotlin, but the full Android Studio project is not yet created. |
| **Notifications** | 🔄 Simulation | Notification logic exists but currently prints to console/logs (needs Firebase integration). |

---

## 🏗 System Architecture

The system follows a client-server architecture where the Android app handles local state and location tracking, while the backend processes data for AI predictions and notifications.

```mermaid
graph TD
    User[User (Android App)] -->|GPS Updates (Background)| API[FastAPI Backend]
    API -->|Store Data| DB[(SQLite Database)]
    API -->|Predict ETA| ML[ML Engine (RandomForest)]
    API -->|Detect Anomaly| AD[Anomaly Detector (IsolationForest)]
    API -->|Trigger Alert| FCM[Firebase Cloud Messaging]
    FCM -->|Push Notification| Family[Family Member]
    
    subgraph "Android Logic (Local)"
        GPS[GPS Service] --> FSM[Finite State Machine]
        FSM -->|State Change| API
    end
```

## 🚀 Key Features

### 1. 📍 Smart Geofencing
- Automatically detects when a user enters or leaves **Start (A)** or **End (B)** locations.
- Uses a **Finite State Machine (FSM)** to manage journey states (`IDLE` → `TRAVELING` → `ARRIVED`) reliably, preventing false alerts from GPS jitter.

### 2. 🧠 AI-Powered Insights
- **ETA Prediction:** Uses a Random Forest Regressor to estimate arrival time based on distance, speed, and time of day.
- **Anomaly Detection:** Uses Isolation Forest to flag unusual behavior (e.g., unexpected stops, route deviations, or high speeds).

### 3. 🔋 Battery & Privacy Optimized
- **Passive Tracking:** Intelligent GPS polling intervals based on movement state.
- **Offline First:** Designed to cache location data when the network is unavailable.
- **Free-Tier Friendly:** Built using open-source libraries (OpenStreetMap, scikit-learn) to avoid API costs.

---

## 📂 Project Structure

```
SafeRoute-AI/
├── backend/                  # Python FastAPI Server
│   ├── app/
│   │   ├── main.py           # Application Entry Point
│   │   ├── api.py            # REST API Endpoints
│   │   ├── ml/               # Machine Learning Models (ETA, Anomaly)
│   │   └── ...               # Models, Schemas, CRUD
│   └── requirements.txt      # Backend Dependencies
├── android_logic_reference/  # Kotlin Code Snippets for Android
│   ├── JourneyStateEngine.kt # Core FSM Logic
│   ├── LocationService.kt    # Background Service Logic
│   └── ApiService.kt         # Retrofit API Interface
├── test_client.py            # Simulation Script for Testing
└── README.md                 # Project Documentation
```

---

## 🛠️ Getting Started

### Prerequisites
- Python 3.9+
- Android Studio (for mobile app development)

### 1. Backend Setup
1.  **Navigate to the project directory:**
    ```bash
    cd backend
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the server:**
    ```bash
    uvicorn app.main:app --reload --port 8001
    ```
    *The API will be available at `http://127.0.0.1:8001`*

### 2. Testing the Logic
We have included a simulation script to test the entire backend flow without needing the Android app.
```bash
python test_client.py
```
This script simulates a user creating a profile, starting a journey, moving towards the destination, and triggering an arrival notification.

### 3. API Documentation
Once the server is running, visit **[http://127.0.0.1:8001/docs](http://127.0.0.1:8001/docs)** for the interactive Swagger UI.

---

## 🔮 Roadmap

- [x] **Phase 1: Core Backend & Logic** (Done)
  - API design, Database setup, Basic ML models, FSM Logic.
- [ ] **Phase 2: Android App Implementation** (Next)
  - Create Android Studio project.
  - Integrate Map View (Google Maps or OSM).
  - Implement Background Service with `JourneyStateEngine`.
- [ ] **Phase 3: Integration**
  - Connect App to Backend.
  - Setup Firebase Cloud Messaging (FCM).
- [ ] **Phase 4: Polish**
  - UI/UX Improvements.
  - Real-world testing & ML model retraining.

---

## 🤝 Contributing
Contributions are welcome! Please fork the repository and submit a Pull Request.

## 📄 License
This project is open-source and available under the **MIT License**.
