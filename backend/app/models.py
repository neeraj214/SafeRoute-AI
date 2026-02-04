from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    family_contact_token = Column(String, nullable=True) # FCM Token
    
    config = relationship("LocationConfig", back_populates="user", uselist=False)
    journeys = relationship("JourneyLog", back_populates="user")

class LocationConfig(Base):
    __tablename__ = "location_configs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    start_lat = Column(Float)
    start_lon = Column(Float)
    start_name = Column(String, default="Home")
    
    end_lat = Column(Float)
    end_lon = Column(Float)
    end_name = Column(String, default="College")
    
    geofence_radius = Column(Float, default=100.0) # Meters

    user = relationship("User", back_populates="config")

class JourneyLog(Base):
    __tablename__ = "journey_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    start_time = Column(DateTime, default=datetime.datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    
    status = Column(String, default="IN_PROGRESS") # IN_PROGRESS, COMPLETED, ABORTED
    journey_type = Column(String) # A_TO_B, B_TO_A
    
    locations = relationship("LocationHistory", back_populates="journey")
    user = relationship("User", back_populates="journeys")

class LocationHistory(Base):
    __tablename__ = "location_history"

    id = Column(Integer, primary_key=True, index=True)
    journey_id = Column(Integer, ForeignKey("journey_logs.id"))
    
    lat = Column(Float)
    lon = Column(Float)
    speed = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    
    journey = relationship("JourneyLog", back_populates="locations")
