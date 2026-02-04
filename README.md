# SafeRoute AI - Journey Tracking & Auto-Notification Agent

## 📌 Project Overview
SafeRoute AI is an intelligent application designed to track a user's journey between two predefined locations (e.g., Home and College) and automatically notify family members upon arrival or departure. It uses **Geofencing**, **Finite State Machines**, and **AI/ML** to predict ETAs and detect anomalies.

## 🏗 System Architecture

```mermaid
graph TD
    User[User (Android App)] -->|GPS Updates| API[FastAPI Backend]
    API -->|Store Data| DB[(SQLite Database)]
    API -->|Predict ETA| ML[ML Engine (RandomForest)]
    API -->|Detect Anomaly| AD[Anomaly Detector (IsolationForest)]
    API -->|Push Notification| FCM[Firebase Cloud Messaging]
    FCM -->|Notify| Family[Family Member]
    
    subgraph "Android App"
        GPS[GPS Service]
        FSM[Journey State Machine]
        UI[User Interface]
    end
    
    subgraph "Backend AI Engine"
        ML
        AD
    end
```

## 🚀 Technology Stack
- **Mobile:** Android (Kotlin), Location Services, Retrofit.
- **Backend:** Python (FastAPI), SQLAlchemy, Pydantic.
- **Database:** SQLite (Lightweight, File-based).
- **AI/ML:** scikit-learn (RandomForest for ETA, IsolationForest for Anomalies), Pandas.
- **Notifications:** Firebase Cloud Messaging (FCM).

## 📂 Project Structure
```
SafeRoute AI/
├── backend/
│   ├── app/
│   │   ├── main.py          # Entry point
│   │   ├── models.py        # Database Models
│   │   ├── schemas.py       # Pydantic Schemas
│   │   ├── crud.py          # Database Operations
│   │   ├── api.py           # API Endpoints
│   │   └── ml/              # AI/ML Components
│   │       ├── eta_model.py
│   │       └── anomaly_detector.py
│   └── requirements.txt
├── android_logic_reference/ # Kotlin Reference Implementations
│   ├── LocationService.kt
│   ├── JourneyStateEngine.kt
│   └── ApiService.kt
└── README.md
```

## ⚙️ Setup Instructions (Backend)

1. **Install Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Run Server**
   ```bash
   uvicorn app.main:app --reload
   ```
   Server will start at `http://127.0.0.1:8000`.

3. **API Documentation**
   Open `http://127.0.0.1:8000/docs` for interactive Swagger UI.

## 🧠 AI/ML Logic

### 1. ETA Prediction
- **Model:** Random Forest Regressor.
- **Features:** Distance remaining (km), Current Speed (km/h), Time of day (Hour).
- **Training:** The system automatically trains a model on synthetic data if no model is found. As more users use it, real data can be used to retrain.

### 2. Anomaly Detection
- **Model:** Isolation Forest.
- **Logic:** Detects deviations in speed patterns or unexpected stops.
- **Action:** If an anomaly is detected (e.g., speed > 120km/h or weird stops), the system flags it.

## 📱 Android Logic (Reference)
The `android_logic_reference` folder contains the core logic for the Android app:
- **JourneyStateEngine.kt:** Implements the Finite State Machine (IDLE -> TRAVELING -> ARRIVED).
- **LocationService.kt:** Handles background GPS updates and battery optimization.

## 🛡 Privacy & Constraints
- **Offline Capable:** The Android app can cache locations if the network is lost (logic to be implemented in app).
- **Free-Only:** Uses OpenStreetMap/Geopy for distances (no Google Maps API cost) and Firebase (Free Tier).

## 🧪 Testing the System

A `test_client.py` script is included to simulate a full journey flow (User creation -> Start Journey -> Move -> Arrive).

1. Ensure server is running:
   ```bash
   python -m uvicorn backend.app.main:app --reload
   ```
2. Run the test client:
   ```bash
   python test_client.py
   ```
   You should see the output showing journey updates and final "ARRIVED" status with a mock notification.
