# docs/api.md

# European Rivers & Lakes — API Reference

Base URL: `http://localhost:8000`

Interactive Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Meta

### `GET /health`
```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

### `GET /tags`
Returns the list of valid amenity tag values.
```bash
curl http://localhost:8000/tags
# ["shadow","car_access","kiosk","parking","swimming","fishing","camping","dog_friendly"]
```

---

## Locations

### `GET /locations`

Return all locations. Supports optional query filters.

| Query param     | Values              | Description              |
|-----------------|---------------------|--------------------------|
| `location_type` | `river` \| `lake`   | Filter by type           |
| `tag`           | any `AmenityTag`    | Filter by amenity tag    |

```bash
# All locations
curl http://localhost:8000/locations

# Only lakes
curl "http://localhost:8000/locations?location_type=lake"

# Spots with car access
curl "http://localhost:8000/locations?tag=car_access"

# Lakes with swimming
curl "http://localhost:8000/locations?location_type=lake&tag=swimming"
```

**Response `200`**
```json
[
  {
    "id": 1,
    "name": "Lake Bled",
    "location_type": "lake",
    "latitude": 46.3627,
    "longitude": 14.0944,
    "note": "Iconic Slovenian alpine lake with an island church.",
    "tags": ["shadow", "car_access", "kiosk", "swimming", "parking"],
    "image_url": "https://..."
  }
]
```

---

### `GET /locations/{id}`

Return a single location by ID.

```bash
curl http://localhost:8000/locations/1
```

**Response `404`** if not found.

---

### `POST /locations`

Add a new river or lake.

```bash
curl -X POST http://localhost:8000/locations 
  -H "Content-Type: application/json" 
  -d '{
    "name": "River Krka",
    "location_type": "river",
    "latitude": 45.8355,
    "longitude": 15.6215,
    "note": "Beautiful river in Croatia with natural pools.",
    "tags": ["shadow", "swimming", "car_access"],
    "image_url": "https://example.com/krka.jpg"
  }'
```

**Body fields**

| Field           | Type          | Required | Description                              |
|-----------------|---------------|----------|------------------------------------------|
| `name`          | string        | ✅        | Display name                             |
| `location_type` | `river`/`lake`| ✅        | Type of water body                       |
| `latitude`      | float         | ✅        | Decimal degrees, −90 to 90              |
| `longitude`     | float         | ✅        | Decimal degrees, −180 to 180            |
| `note`          | string        | ❌        | Free-text description                    |
| `tags`          | string[]      | ❌        | Array of amenity tags (see `/tags`)      |
| `image_url`     | string        | ❌        | Photo URL or base64 data-URI             |

**Response `201`** — the created location object.
**Response `422`** — validation error.

---

### `PUT /locations/{id}`

Update any field of an existing location (all body fields optional).

```bash
# Mark a river as having a kiosk now
curl -X PUT http://localhost:8000/locations/3 
  -H "Content-Type: application/json" 
  -d '{"tags": ["shadow", "car_access", "swimming", "fishing", "kiosk"]}'
```

**Response `200`** — updated object.
**Response `404`** — not found.

---

### `DELETE /locations/{id}`

```bash
curl -X DELETE http://localhost:8000/locations/3
```

**Response `204`** — no content.
**Response `404`** — not found.

---

## Amenity Tags

| Tag value     | Meaning              |
|---------------|----------------------|
| `shadow`      | 🌳 Shade available   |
| `car_access`  | 🚗 Driveable access  |
| `kiosk`       | 🏪 Kiosk / snack bar |
| `parking`     | 🅿️ Parking lot       |
| `swimming`    | 🏊 Swimming allowed  |
| `fishing`     | 🎣 Fishing spot      |
| `camping`     | ⛺ Camping nearby    |
| `dog_friendly`| 🐕 Dogs welcome      |
