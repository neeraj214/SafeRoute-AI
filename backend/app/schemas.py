from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    name: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    family_contact_token: Optional[str] = None
    
    class Config:
        orm_mode = True

# Location Config Schemas
class LocationConfigBase(BaseModel):
    start_lat: float
    start_lon: float
    start_name: str
    end_lat: float
    end_lon: float
    end_name: str
    geofence_radius: float

class LocationConfigCreate(LocationConfigBase):
    user_id: int

class LocationConfig(LocationConfigBase):
    id: int
    user_id: int
    
    class Config:
        orm_mode = True

# Journey Schemas
class JourneyLogBase(BaseModel):
    journey_type: str
    status: str = "IN_PROGRESS"

class JourneyLogCreate(JourneyLogBase):
    user_id: int

class JourneyLog(JourneyLogBase):
    id: int
    start_time: datetime
    end_time: Optional[datetime] = None
    
    class Config:
        orm_mode = True

# Location Update Schema (from Mobile)
class LocationUpdate(BaseModel):
    lat: float
    lon: float
    speed: float
    timestamp: datetime
    journey_id: int
