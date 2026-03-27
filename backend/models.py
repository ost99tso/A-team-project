# backend/models.py

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class LocationType(str, Enum):
  river = "river"
  lake = "lake"


class AmenityTag(str, Enum):
  shadow = "shadow"
  car_access = "car_access"
  kiosk = "kiosk"
  parking = "parking"
  swimming = "swimming"
  fishing = "fishing"
  camping = "camping"
  dog_friendly = "dog_friendly"


class LocationCreate(BaseModel):
  name: str = Field(..., min_length=1, description="Name of the river or lake")
  location_type: LocationType = Field(..., description="'river' or 'lake'")
  latitude: float = Field(..., ge=-90, le=90, description="Latitude in decimal degrees")
  longitude: float = Field(..., ge=-180, le=180, description="Longitude in decimal degrees")
  note: Optional[str] = Field(default=None, description="Free-text note about the spot")
  tags: List[AmenityTag] = Field(default=[], description="Amenity tags")
  image_url: Optional[str] = Field(default=None, description="URL or base64 data-URI of the photo")


class LocationUpdate(BaseModel):
  name: Optional[str] = Field(default=None, min_length=1)
  location_type: Optional[LocationType] = None
  latitude: Optional[float] = Field(default=None, ge=-90, le=90)
  longitude: Optional[float] = Field(default=None, ge=-180, le=180)
  note: Optional[str] = None
  tags: Optional[List[AmenityTag]] = None
  image_url: Optional[str] = None


class Location(BaseModel):
  id: int
  name: str
  location_type: LocationType
  latitude: float
  longitude: float
  note: Optional[str]
  tags: List[AmenityTag]
  image_url: Optional[str]
