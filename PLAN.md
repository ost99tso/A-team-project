# Tabnine Demo Project — Plan

## Overview

A minimal Python project designed to showcase Tabnine's **chat** and **agent** capabilities
in a realistic but simple full-stack context. The goal is a working skeleton that a developer
can use as a live demo surface: write code, ask questions, let the agent fix bugs and add features.

---

## Project Structure

```
A-team-project/
├── PLAN.md                  ← this file
├── README.md
├── backend/
│   ├── main.py              ← FastAPI app (3–5 endpoints)
│   ├── models.py            ← Pydantic data models
│   └── requirements.txt
├── frontend/
│   └── index.html           ← Single-page vanilla HTML/JS UI
└── docs/
    └── api.md               ← Short API reference
```

---

## What Gets Built

### Backend (`backend/`)

A **FastAPI** app with a small in-memory task list:

| Endpoint | Method | Description |
|---|---|---|
| `/tasks` | GET | Return all tasks |
| `/tasks` | POST | Create a new task |
| `/tasks/{id}` | PUT | Update a task (mark done) |
| `/tasks/{id}` | DELETE | Delete a task |
| `/health` | GET | Health check |

- Single file (`main.py`) + one models file (`models.py`)
- In-memory list (no database) — zero infrastructure required
- Auto-generated docs at `/docs` (Swagger UI via FastAPI)

### Frontend (`frontend/`)

A **single `index.html`** file with inline CSS and vanilla JS:

- Fetches tasks from the backend on load
- Form to add a new task
- Buttons to mark done / delete
- No build step, no framework, no npm

### Docs (`docs/`)

- `api.md` — one-page description of each endpoint with example `curl` commands

---

## Implementation Steps

1. **Scaffold** — create directory structure and placeholder files
2. **Backend** — implement `models.py` then `main.py`
3. **Frontend** — implement `index.html` (fetch + render loop)
4. **Docs** — write `api.md` with curl examples
5. **README** — add run instructions (`uvicorn backend.main:app --reload`)

---

## Demo Scenarios

### Chat demos (questions → answers)
- "What does the `PUT /tasks/{id}` endpoint do?"
- "How would I add due-date support to the Task model?"
- "Explain the CORS configuration in `main.py`."

### Agent demos (instruct → code change)
- "Add a `priority` field (high / medium / low) to the Task model and update all endpoints."
- "Write a pytest test for the POST /tasks endpoint."
- "Add input validation: task title must not be empty."
- "Generate a `docker-compose.yml` to run this app."

---

## Dependencies

| Package | Reason |
|---|---|
| `fastapi` | Lightweight, auto-docs, zero boilerplate |
| `uvicorn` | ASGI server to run FastAPI locally |
| `pydantic` | Comes with FastAPI; used for request/response models |

No database, no auth, no message queue — intentionally minimal.

---

## Running the Demo

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
# Open http://localhost:8000/docs  (API explorer)
# Open frontend/index.html in a browser
```

---

## Success Criteria

- A developer with no context can clone the repo and run it in under 2 minutes.
- Every Tabnine chat/agent scenario above produces a useful, correct result.
- The codebase is small enough to read in 5 minutes — no magic, no hidden complexity.
