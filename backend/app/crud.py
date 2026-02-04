from sqlalchemy.orm import Session
from . import models, schemas
import datetime

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(name=user.name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_location_config(db: Session, config: schemas.LocationConfigCreate):
    db_config = models.LocationConfig(**config.dict())
    db.add(db_config)
    db.commit()
    db.refresh(db_config)
    return db_config

def get_location_config(db: Session, user_id: int):
    return db.query(models.LocationConfig).filter(models.LocationConfig.user_id == user_id).first()

def create_journey(db: Session, journey: schemas.JourneyLogCreate):
    db_journey = models.JourneyLog(**journey.dict())
    db.add(db_journey)
    db.commit()
    db.refresh(db_journey)
    return db_journey

def update_journey_status(db: Session, journey_id: int, status: str):
    journey = db.query(models.JourneyLog).filter(models.JourneyLog.id == journey_id).first()
    if journey:
        journey.status = status
        if status == "COMPLETED":
            journey.end_time = datetime.datetime.utcnow()
        db.commit()
        db.refresh(journey)
    return journey

def log_location(db: Session, location: schemas.LocationUpdate):
    db_location = models.LocationHistory(
        journey_id=location.journey_id,
        lat=location.lat,
        lon=location.lon,
        speed=location.speed,
        timestamp=location.timestamp
    )
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    return db_location

def get_journey_history(db: Session, journey_id: int):
    return db.query(models.LocationHistory).filter(models.LocationHistory.journey_id == journey_id).all()
