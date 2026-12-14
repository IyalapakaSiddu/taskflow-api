from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from app.models.models import Priority


# ── Auth ─────────────────────────────────────────────────────────────────────
class UserCreate(BaseModel):
    name:     str
    email:    EmailStr
    password: str

class UserOut(BaseModel):
    id:         int
    name:       str
    email:      str
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type:   str = "bearer"

class LoginRequest(BaseModel):
    email:    EmailStr
    password: str


# ── Tasks ─────────────────────────────────────────────────────────────────────
class TaskCreate(BaseModel):
    title:       str
    description: Optional[str] = None
    priority:    Priority = Priority.MEDIUM

class TaskUpdate(BaseModel):
    title:       Optional[str]      = None
    description: Optional[str]      = None
    completed:   Optional[bool]     = None
    priority:    Optional[Priority] = None

class TaskOut(BaseModel):
    id:          int
    title:       str
    description: Optional[str]
    completed:   bool
    priority:    Priority
    owner_id:    int
    created_at:  datetime

    class Config:
        from_attributes = True


# ── Stats ─────────────────────────────────────────────────────────────────────
class TaskStats(BaseModel):
    total:     int
    completed: int
    pending:   int
    high:      int
    medium:    int
    low:       int
