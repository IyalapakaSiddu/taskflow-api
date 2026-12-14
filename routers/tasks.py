from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from app.db.database import get_db
from app.models.models import Task, User, Priority
from app.schemas.schemas import TaskCreate, TaskUpdate, TaskOut, TaskStats
from app.core.security import get_current_user

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])


@router.get("/", response_model=List[TaskOut])
def get_tasks(
    completed: Optional[bool]     = Query(None),
    priority:  Optional[Priority] = Query(None),
    db:        Session             = Depends(get_db),
    user:      User                = Depends(get_current_user)
):
    """List tasks with optional filters — only returns current user's tasks."""
    q = db.query(Task).filter(Task.owner_id == user.id)
    if completed is not None: q = q.filter(Task.completed == completed)
    if priority  is not None: q = q.filter(Task.priority  == priority)
    return q.order_by(Task.created_at.desc()).all()


@router.post("/", response_model=TaskOut, status_code=201)
def create_task(
    payload: TaskCreate,
    db:      Session = Depends(get_db),
    user:    User    = Depends(get_current_user)
):
    task = Task(**payload.model_dump(), owner_id=user.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@router.put("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    db:      Session = Depends(get_db),
    user:    User    = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    db:      Session = Depends(get_db),
    user:    User    = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()


@router.get("/stats", response_model=TaskStats)
def get_stats(
    db:   Session = Depends(get_db),
    user: User    = Depends(get_current_user)
):
    """Aggregated task statistics for the current user."""
    tasks = db.query(Task).filter(Task.owner_id == user.id).all()
    return TaskStats(
        total     = len(tasks),
        completed = sum(1 for t in tasks if t.completed),
        pending   = sum(1 for t in tasks if not t.completed),
        high      = sum(1 for t in tasks if t.priority == Priority.HIGH),
        medium    = sum(1 for t in tasks if t.priority == Priority.MEDIUM),
        low       = sum(1 for t in tasks if t.priority == Priority.LOW),
    )
