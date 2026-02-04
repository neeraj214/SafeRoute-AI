from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, models, schemas, database, notifications
from .ml.eta_model import ETAPredictor
from .ml.anomaly_detector import AnomalyDetector
from geopy.distance import geodesic
import datetime

router = APIRouter()
eta_model = ETAPredictor()
anomaly_detector = AnomalyDetector()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)

@router.post("/config/", response_model=schemas.LocationConfig)
def set_config(config: schemas.LocationConfigCreate, db: Session = Depends(get_db)):
    return crud.create_location_config(db=db, config=config)

@router.post("/journey/start", response_model=schemas.JourneyLog)
def start_journey(journey: schemas.JourneyLogCreate, db: Session = Depends(get_db)):
    # Check if there is an active journey and close it? (Simplification: Just create new)
    return crud.create_journey(db=db, journey=journey)

@router.post("/journey/update")
def update_location(location: schemas.LocationUpdate, db: Session = Depends(get_db)):
    # 1. Log Location
    crud.log_location(db=db, location=location)
    
    # 2. Get Journey and Config
    journey = db.query(models.JourneyLog).filter(models.JourneyLog.id == location.journey_id).first()
    if not journey or journey.status != "IN_PROGRESS":
        return {"status": "Journey not active"}
        
    user_config = crud.get_location_config(db, journey.user_id)
    if not user_config:
        return {"status": "No config found"}

    # 3. Calculate Distances
    current_pos = (location.lat, location.lon)
    
    if journey.journey_type == "A_TO_B":
        target_pos = (user_config.end_lat, user_config.end_lon)
        target_name = user_config.end_name
    else:
        target_pos = (user_config.start_lat, user_config.start_lon)
        target_name = user_config.start_name
        
    distance_remaining_km = geodesic(current_pos, target_pos).km
    
    # 4. Check Geofence (Arrival)
    # config.geofence_radius is in meters, geodesic returns km
    if distance_remaining_km * 1000 <= user_config.geofence_radius:
        # ARRIVED
        crud.update_journey_status(db, journey.id, "COMPLETED")
        
        # Notify
        user = crud.get_user(db, journey.user_id)
        msg = f"{user.name} has safely arrived at {target_name}."
        notifications.send_push_notification(user.family_contact_token, "SafeRoute Alert", msg)
        
        return {
            "status": "ARRIVED",
            "message": msg
        }

    # 5. Predict ETA
    hour = location.timestamp.hour
    eta_minutes = eta_model.predict_eta(distance_remaining_km, location.speed, hour)
    
    # 6. Check Anomalies
    # Simple check: If ETA is increasing significantly or speed is weird
    is_anomaly = anomaly_detector.is_anomaly(location.speed, 0)
    if is_anomaly:
        print("Anomaly Detected!")
        # Trigger alert if needed
    
    return {
        "status": "IN_PROGRESS",
        "distance_remaining_km": round(distance_remaining_km, 2),
        "eta_minutes": round(eta_minutes, 1)
    }
