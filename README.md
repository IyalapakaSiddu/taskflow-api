# TaskFlow API — Python + FastAPI

A production-ready REST API for task management with JWT authentication, built with FastAPI and SQLAlchemy.

## Tech Stack

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python) ![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green?style=for-the-badge) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite)

## Features

- JWT register / login with bcrypt password hashing
- Full CRUD for tasks with priority levels (low / medium / high)
- Filter tasks by completion status and priority
- Task statistics endpoint (total, completed, pending, by priority)
- Pydantic v2 request/response validation
- Auto-generated Swagger UI docs at `/docs`
- SQLAlchemy ORM with SQLite (swap to PostgreSQL in one line)

## Project Structure

```
taskapi/
├── app/
│   ├── main.py              # FastAPI app, CORS, router registration
│   ├── core/
│   │   └── security.py      # JWT creation, bcrypt, get_current_user dependency
│   ├── db/
│   │   └── database.py      # SQLAlchemy engine, session, get_db dependency
│   ├── models/
│   │   └── models.py        # SQLAlchemy ORM models (User, Task)
│   ├── schemas/
│   │   └── schemas.py       # Pydantic schemas for validation
│   └── routers/
│       ├── auth.py          # POST /api/auth/register, /api/auth/login
│       └── tasks.py         # GET/POST/PUT/DELETE /api/tasks
└── requirements.txt
```

## API Endpoints

| Method | Route | Auth | Description |
|--------|-------|------|-------------|
| POST | /api/auth/register | ❌ | Register new user |
| POST | /api/auth/login | ❌ | Login, returns JWT |
| GET | /api/tasks | ✅ | List tasks (filterable) |
| POST | /api/tasks | ✅ | Create task |
| PUT | /api/tasks/{id} | ✅ | Update task |
| DELETE | /api/tasks/{id} | ✅ | Delete task |
| GET | /api/tasks/stats | ✅ | Task statistics |

## Quick Start

```bash
git clone https://github.com/IyalapakaSiddu/taskflow-api.git
cd taskflow-api
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs for the interactive Swagger UI.
