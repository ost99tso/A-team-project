# backend/main.py

from typing import List, Optional
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from models import Location, LocationCreate, LocationUpdate, LocationType, AmenityTag

app = FastAPI(
  title="European Rivers & Lakes",
  description="A guide to swimming spots — rivers and lakes across Europe.",
  version="1.0.0",
)

app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],
  allow_methods=["*"],
  allow_headers=["*"],
)

# Serve the frontend directory at /app
_frontend_dir = Path(__file__).parent.parent / "frontend"
app.mount("/app", StaticFiles(directory=str(_frontend_dir), html=True), name="frontend")

@app.get("/", include_in_schema=False)
def root_redirect():
  return FileResponse(str(_frontend_dir / "index.html"))

# ---------------------------------------------------------------------------
# Seed data
# ---------------------------------------------------------------------------
_seed: List[dict] = [
  {
    "id": 1, "name": "Lake Bled", "location_type": LocationType.lake,
    "latitude": 46.3627, "longitude": 14.0944,
    "note": "Iconic Slovenian alpine lake with an island church. Clear turquoise water.",
    "tags": [AmenityTag.shadow, AmenityTag.car_access, AmenityTag.kiosk,
              AmenityTag.swimming, AmenityTag.parking],
    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b5/Lake_Bled%2C_Slovenia_%2836906925640%29.jpg/1280px-Lake_Bled%2C_Slovenia_%2836906925640%29.jpg",
  },
  {
    "id": 2, "name": "Plitvice Lakes", "location_type": LocationType.lake,
    "latitude": 44.8654, "longitude": 15.5820,
    "note": "UNESCO-listed cascade lakes in Croatia. Swimming not allowed but breathtaking.",
    "tags": [AmenityTag.shadow, AmenityTag.car_access, AmenityTag.kiosk, AmenityTag.parking],
    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/60/Plitvice_lakes_-_panoramio.jpg/1280px-Plitvice_lakes_-_panoramio.jpg",
  },
  {
    "id": 3, "name": "River Soča", "location_type": LocationType.river,
    "latitude": 46.1673, "longitude": 13.7703,
    "note": "Emerald-green alpine river in Slovenia. Popular for kayaking and wild swimming.",
    "tags": [AmenityTag.shadow, AmenityTag.car_access, AmenityTag.swimming, AmenityTag.fishing],
    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/27/So%C4%8Da_River_Bovec.jpg/1280px-So%C4%8Da_River_Bovec.jpg",
  },
  {
    "id": 4, "name": "Lac d'Annecy", "location_type": LocationType.lake,
    "latitude": 45.8680, "longitude": 6.1670,
    "note": "One of Europe's cleanest lakes, in the French Alps. Great beaches and facilities.",
    "tags": [AmenityTag.shadow, AmenityTag.car_access, AmenityTag.kiosk,
              AmenityTag.swimming, AmenityTag.parking, AmenityTag.dog_friendly],
    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/57/Lac_d%27Annecy_vu_du_col_de_la_Forclaz.jpg/1280px-Lac_d%27Annecy_vu_du_col_de_la_Forclaz.jpg",
  },
  {
    "id": 5, "name": "River Verzasca", "location_type": LocationType.river,
    "latitude": 46.2518, "longitude": 8.8220,
    "note": "Crystal-clear river in Ticino, Switzerland. Famous cliff jumping at Lavertezzo.",
    "tags": [AmenityTag.shadow, AmenityTag.car_access, AmenityTag.swimming, AmenityTag.camping],
    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/Verzasca_river_Lavertezzo.jpg/1280px-Verzasca_river_Lavertezzo.jpg",
  },
  {
    "id": 6, "name": "Lake Bohinj", "location_type": LocationType.lake,
    "latitude": 46.2833, "longitude": 13.8833,
    "note": "Largest permanent lake in Slovenia, quieter than Bled. Excellent for camping.",
    "tags": [AmenityTag.shadow, AmenityTag.car_access, AmenityTag.swimming,
              AmenityTag.camping, AmenityTag.fishing, AmenityTag.dog_friendly],
    "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Bohinjsko_jezero_01.jpg/1280px-Bohinjsko_jezero_01.jpg",
  },
]

locations: List[Location] = [Location(**spot) for spot in _seed]
next_id: int = len(_seed) + 1


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/health", tags=["meta"])
def health_check():
  """Liveness check."""
  return {"status": "ok"}


@app.get("/tags", tags=["meta"])
def list_tags():
  """Return all valid amenity tags."""
  return [tag.value for tag in AmenityTag]


@app.get("/locations", response_model=List[Location], tags=["locations"])
def list_locations(
  location_type: Optional[LocationType] = None,
  tag: Optional[AmenityTag] = None,
):
  """
  Return all locations.
  Optionally filter by `location_type` (river | lake) and/or `tag`.
  """
  result = locations
  if location_type:
    result = [loc for loc in result if loc.location_type == location_type]
  if tag:
    result = [loc for loc in result if tag in loc.tags]
  return result


@app.get("/locations/{location_id}", response_model=Location, tags=["locations"])
def get_location(location_id: int):
  """Return a single location by ID."""
  for location in locations:
    if location.id == location_id:
      return location
  raise HTTPException(status_code=404, detail=f"Location {location_id} not found")


@app.post("/locations", response_model=Location, status_code=201, tags=["locations"])
def create_location(payload: LocationCreate):
  """Add a new river or lake."""
  global next_id
  new_location = Location(id=next_id, **payload.model_dump())
  locations.append(new_location)
  next_id += 1
  return new_location


@app.put("/locations/{location_id}", response_model=Location, tags=["locations"])
def update_location(location_id: int, payload: LocationUpdate):
  """Update any field of an existing location."""
  for index, location in enumerate(locations):
    if location.id == location_id:
      updated_location = location.model_copy(
        update={
          key: value
          for key, value in payload.model_dump().items()
          if value is not None
        }
      )
      locations[index] = updated_location
      return updated_location
  raise HTTPException(status_code=404, detail=f"Location {location_id} not found")


@app.delete("/locations/{location_id}", status_code=204, tags=["locations"])
def delete_location(location_id: int):
  """Delete a location by ID."""
  for index, location in enumerate(locations):
    if location.id == location_id:
      locations.pop(index)
      return
  raise HTTPException(status_code=404, detail=f"Location {location_id} not found")
