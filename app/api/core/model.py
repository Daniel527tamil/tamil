from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


# ----------------------------
# 👤 USER MODEL
# ----------------------------
@dataclass
class User:
    id: int
    name: str
    email: str
    created_at: datetime


# ----------------------------
# 🌍 FARM MODEL
# ----------------------------
@dataclass
class Farm:
    id: int
    user_id: int
    name: str
    location: str
    size_hectares: float
    created_at: datetime


# ----------------------------
# 🚁 DRONE MODEL
# ----------------------------
@dataclass
class Drone:
    id: str
    farm_id: int
    status: str
    battery_level: int
    last_mission: Optional[str]


# ----------------------------
# 🌾 CROP MODEL
# ----------------------------
@dataclass
class Crop:
    id: int
    farm_id: int
    crop_type: str
    health_status: str
    moisture_level: float
    last_inspection: datetime


# ----------------------------
# 🤖 AI COMMAND LOG MODEL
# ----------------------------
@dataclass
class AICommand:
    id: int
    farm_id: int
    command: str
    response: str
    timestamp: datetime


# ----------------------------
# 🌾 VISION RESULT MODEL
# ----------------------------
@dataclass
class VisionResult:
    id: int
    farm_id: int
    image_path: str
    disease_detected: str
    health_score: int
    timestamp: datetime


# ----------------------------
# 📡 DRONE MISSION MODEL
# ----------------------------
@dataclass
class DroneMission:
    id: int
    drone_id: str
    target_area: str
    status: str
    result: str
    timestamp: datetime