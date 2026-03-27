# README.md

# 🌊 European Rivers & Lakes

A Tabnine demo app — a map-based guide to swimming spots across Europe.
Add rivers and lakes with GPS coordinates, photos, notes, and amenity tags.

```
backend/   FastAPI REST API (in-memory, no database)
frontend/  Single-page HTML/JS app with Leaflet map
docs/      API reference with curl examples
```

---

## Quick Start

**1. Start the backend**

```bash
cd backend
python3 -m pip install -r requirements.txt
python3 -m uvicorn main:app --reload
```

API running at `http://localhost:8000` · Swagger UI at `http://localhost:8000/docs`

**2. Open the frontend**

```bash
open ../frontend/index.html   # macOS
# or double-click frontend/index.html
```

No build step, no npm, no Docker.

---

## Features

- **Interactive map** (OpenStreetMap via Leaflet) — 6 pre-loaded European spots
- **Sidebar list** with photo thumbnails, type badge, coordinates, note, and tags
- **Click any card** → map flies to the spot and opens a popup
- **Click anywhere on the map** → opens the add-spot form pre-filled with those coordinates
- **Add spot form** — name, type (river / lake), lat/lon, note, image URL (with live preview), amenity tags
- **Filter** by type or amenity tag in real time
- **Delete** any spot

### Amenity Tags

| Tag | Meaning |
|---|---|
| 🌳 Shadow | Shaded area |
| 🚗 Car access | Driveable road to the spot |
| 🏪 Kiosk | Snack bar or shop nearby |
| 🅿️ Parking | Dedicated parking |
| 🏊 Swimming | Swimming allowed |
| 🎣 Fishing | Fishing spot |
| ⛺ Camping | Camping nearby |
| 🐕 Dog friendly | Dogs welcome |

---

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Liveness check |
| `GET` | `/tags` | List all amenity tags |
| `GET` | `/locations` | List locations (filterable) |
| `GET` | `/locations/{id}` | Get one location |
| `POST` | `/locations` | Add a new location |
| `PUT` | `/locations/{id}` | Update a location |
| `DELETE` | `/locations/{id}` | Delete a location |

See [`docs/api.md`](docs/api.md) for full details and curl examples.

---

## Tabnine Demo Scenarios

### Chat
- *"What does the `location_type` field accept and why is it an enum?"*
- *"How would I persist locations to a SQLite database instead of memory?"*
- *"Explain how the Leaflet map marker click syncs with the sidebar card."*

### Agent
- *"Add a `country` field to the Location model and update all endpoints and the frontend card."*
- *"Write pytest tests for `GET /locations` filtering by `location_type` and `tag`."*
- *"Add a search bar to the sidebar that filters locations by name in real time."*
- *"Generate a `docker-compose.yml` to serve both the backend and frontend."*
